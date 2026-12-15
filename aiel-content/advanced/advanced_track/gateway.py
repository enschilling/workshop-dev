"""Participant-local OpenAI-compatible gateway with a LiteLLM routing plugin."""
from contextlib import closing
from contextvars import ContextVar
from difflib import SequenceMatcher
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import sqlite3
import time
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request
import litellm
from litellm import Router
from litellm.integrations.custom_logger import CustomLogger

litellm.turn_off_message_logging = True
litellm.suppress_debug_info = True
CURRENT = ContextVar("asterion_route")
APP = "asterion"
BASELINE = "asterion-baseline"
TOOL_ROUTE = "oci-review-tools"


def read_policy(path):
    policy = json.loads(path.read_text(encoding="utf-8"))
    examples = policy["lookup_examples"]
    if (policy["tool_route"] != TOOL_ROUTE or not 0 <= policy["lookup_threshold"] <= 1
            or not isinstance(examples, list) or not examples
            or not all(isinstance(x, str) and x.strip() for x in examples)):
        raise ValueError("Invalid routing policy")
    snapshot = {k: policy[k] for k in ("tool_route", "lookup_threshold", "lookup_examples")}
    snapshot["revision"] = hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()[:16]
    return snapshot


class Policy(CustomLogger):
    def __init__(self, model_ids):
        super().__init__()
        self.model_ids = model_ids

    async def run(self, context):
        state = CURRENT.get()
        policy = state["policy"]
        latest = next(m["content"] for m in reversed(context.structured_messages) if m["role"] == "user")
        text = re.sub(r"[^a-z0-9 ]", "", latest.lower()) if isinstance(latest, str) else ""
        score = max(SequenceMatcher(None, text, example.lower()).ratio() for example in policy["lookup_examples"])
        lookup = (not state["needed"] and not state["fallback"] and context.candidate_models
                  and state["requested_group"] == APP and score >= policy["lookup_threshold"])
        role = "fallback" if state["fallback"] else "efficient" if lookup else "capable"
        model = self.model_ids[role]
        if model not in context.candidate_models:
            raise ValueError("Route cannot satisfy the request")
        context.candidate_models = [model]
        state.update(selection=role, lookup_score=round(score, 3))
        return context


class RefreshingSigner:
    def __init__(self, signer):
        self.signer = signer

    def __deepcopy__(self, memo):
        return self

    def do_request_sign(self, request, enforce_content_headers=True):
        return self.signer(request, enforce_content_headers=enforce_content_headers)


class Attempts(CustomLogger):
    def __init__(self, signer):
        super().__init__()
        self.signer = signer

    async def async_pre_call_deployment_hook(self, kwargs, call_type):
        state = CURRENT.get(None)
        if state is None:
            return None
        state["attempts"][-1]["deployment_model"] = kwargs["model"]
        if self.signer:
            kwargs["oci_signer"] = self.signer
            return kwargs
        return None


def estimate(usage, rates, needs_image):
    if not rates or (needs_image and not rates.get("images_in_prompt_tokens")):
        return None
    values = usage.get("prompt_tokens"), usage.get("completion_tokens")
    if any(value is None for value in values):
        return None
    return (values[0] * rates["input"] + values[1] * rates["output"]) / 1_000_000


def create_app(models_path=None, policy_path=None, trace_path=None, token=None):
    models = json.loads(Path(models_path or os.environ["AIEL_MODELS"]).read_text())
    policy_path = Path(policy_path or os.environ["AIEL_POLICY"])
    trace_path = Path(trace_path or os.environ.get("AIEL_TRACE_DB", "state/gateway.sqlite"))
    token = token or os.environ["AIEL_GATEWAY_KEY"]
    if not token:
        raise ValueError("Gateway credential required")
    model_ids = {role: entry["params"]["model"] for role, entry in models.items()}
    if len(set(model_ids.values())) != 3 or any(not m.startswith("oci/") for m in model_ids.values()):
        raise ValueError("Configure three distinct OCI on-demand deployments")
    if any(not {"image", "tools"}.issubset(models[role]["capabilities"]) for role in ("capable", "fallback")):
        raise ValueError("Capable and fallback need image and tool support")
    signer = None
    if os.environ.get("AIEL_OCI_AUTH", "instance_principal") == "instance_principal":
        from oci.auth.signers import InstancePrincipalsSecurityTokenSigner
        signer = RefreshingSigner(InstancePrincipalsSecurityTokenSigner())
    trace_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(trace_path, isolation_level=None)) as db:
        db.execute("CREATE TABLE IF NOT EXISTS traces (id TEXT PRIMARY KEY, data TEXT NOT NULL)")
    litellm.callbacks.append(Attempts(signer))
    groups = {
        APP: ["capable", "efficient"], BASELINE: ["capable"], TOOL_ROUTE: ["capable"],
        "internal-recovery": ["fallback"],
    }
    router = Router(
        model_list=[{"model_name": group, "litellm_params": models[role]["params"]}
                    for group, roles in groups.items() for role in roles],
        plugins=[Policy(model_ids)], num_retries=0, timeout=60, allowed_fails=100,
    )
    app = FastAPI()

    def authenticate(request):
        supplied = request.headers.get("authorization", "").removeprefix("Bearer ")
        if not hmac.compare_digest(supplied.encode(), token.encode()):
            raise HTTPException(401)

    @app.get("/policy")
    def policy(request: Request):
        authenticate(request)
        return read_policy(policy_path)

    @app.get("/traces/{trace_id}")
    def trace(trace_id: str, request: Request):
        authenticate(request)
        with closing(sqlite3.connect(trace_path, isolation_level=None)) as db:
            row = db.execute("SELECT data FROM traces WHERE id=?", (trace_id,)).fetchone()
        if not row:
            raise HTTPException(404)
        return json.loads(row[0])

    @app.post("/v1/chat/completions")
    async def complete(request: Request):
        authenticate(request)
        if len(await request.body()) > 2_000_000:
            raise HTTPException(413)
        body = await request.json()
        group, messages = body.get("model"), body.get("messages")
        if group not in (APP, BASELINE, TOOL_ROUTE) or not messages:
            raise HTTPException(400, "Unknown group or missing messages")
        metadata = body.get("metadata") or {}
        policy = read_policy(policy_path)
        if metadata.get("policy_revision") not in (None, policy["revision"]):
            raise HTTPException(409, "Restore the saved policy revision")
        image = any(isinstance(m.get("content"), list) and any(p.get("type") == "image_url" for p in m["content"]) for m in messages)
        tools = body.get("tools")
        needed = ({"image"} if image else set()) | ({"tools"} if tools or any(m.get("role") == "tool" for m in messages) else set())
        expected = metadata.get("expected_model")
        if expected and (group != TOOL_ROUTE or expected != model_ids["capable"]):
            raise HTTPException(409, "Fixed comparison model unavailable")
        state = {"policy": policy, "requested_group": group, "needed": needed, "attempts": []}
        current = CURRENT.set(state)
        started = time.monotonic()
        trace_id = uuid4().hex
        try:
            for target in ([group] if expected else [group, "internal-recovery"]):
                state["fallback"] = target == "internal-recovery"
                attempt = {"group": target}
                state["attempts"].append(attempt)
                begin = time.monotonic()
                try:
                    if metadata.get("fallback_drill") and not state["fallback"]:
                        attempt.update(status="injected_before_dispatch", estimated_usd=0)
                        continue
                    result = await router.acompletion(
                        model=target, messages=messages, tools=tools or None, temperature=body.get("temperature", 0),
                        max_tokens=min(int(body.get("max_tokens", 1200)), 1200), num_retries=0,
                    )
                    serving = attempt["deployment_model"]
                    usage = result.usage.model_dump() if result.usage else {}
                    if serving.startswith("oci/google.gemini-") and all(usage.get(k) is not None for k in ("total_tokens", "prompt_tokens", "completion_tokens")):
                        usage["completion_tokens"] = max(usage["completion_tokens"], usage["total_tokens"] - usage["prompt_tokens"])
                    rate = models[state["selection"]].get("rates")
                    attempt.update(status="completed", usage=usage, rate=rate, estimated_usd=estimate(usage, rate, image))
                    break
                except Exception as error:
                    attempt.update(status="failed", error_type=type(error).__name__, estimated_usd=None)
                finally:
                    attempt["elapsed_ms"] = round((time.monotonic() - begin) * 1000)
            else:
                result, serving = None, None
            attempts = state["attempts"]
            costs = [a["estimated_usd"] for a in attempts]
            record = {
                "id": trace_id, "requested_group": group, "selected_group": attempts[-1]["group"],
                "policy_revision": policy["revision"], "serving_model": serving,
                "provider_response_model": result.model if result else None, "lookup_score": state.get("lookup_score"),
                "attempts": attempts, "elapsed_ms": round((time.monotonic() - started) * 1000),
                "estimated_usd": sum(costs) if all(c is not None for c in costs) else None,
            }
            with closing(sqlite3.connect(trace_path, isolation_level=None)) as db:
                db.execute("INSERT INTO traces VALUES (?, ?)", (trace_id, json.dumps(record)))
            if result is None:
                raise HTTPException(502, {"trace_id": trace_id, "message": "No provider attempt completed"})
            return {**result.model_dump(), "model": serving, "trace_id": trace_id}
        finally:
            CURRENT.reset(current)

    return app
