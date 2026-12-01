"""Four-model serving and metering for the optional portfolio exercise."""
import asyncio
import contextvars
from copy import deepcopy
import json
import os
import re
import secrets
import sqlite3
import time
from pathlib import Path
from decimal import Decimal, InvalidOperation

from fastapi import HTTPException, Request
from fastapi.responses import RedirectResponse
from litellm import Router
from litellm.integrations.custom_logger import CustomLogger
from switchyard.libsy import CustomClassifierConfig, LlmClassifierConfig, LlmResponse, Step, algorithms
from switchyard_litellm.plugins.switchyard_routing_plugin import _request

from .gateway import RefreshingSigner

MODELS = {
    "stock": "openai/qwen3-1.7b",
    "language": "oci/google.gemini-2.5-flash-lite",
    "extract": "oci/openai.gpt-oss-20b",
    "plan": "oci/openai.gpt-oss-120b",
}
CASES = ("stock", "language", "extract", "plan")
POLICIES = ("rules", "switchyard", "fixed")
TRACE = contextvars.ContextVar("portfolio_trace")
CARD = """Choose the answer model group for the user's work.
stock: a single inventory row and a one-line available-stock update.
language: drafting or translating a short supplier message.
extract: converting source facts into a structured record.
plan: evaluating alternatives against constraints or resolving an exception.
A JSON output requirement alone does not turn planning into extraction.
Return a JSON object with one key target and one of stock, language, extract, plan."""


def rule(prompt):
    text = prompt.casefold()
    if any(word in text for word in ("freight cap", "feasible", "alternatives")):
        return "plan", "The request weighs transfer options against constraints."
    if any(word in text for word in ("spanish", "español", "translate")):
        return "language", "The request asks for supplier communication in another language."
    if any(word in text for word in ("json", "structured record")):
        return "extract", "The request asks for a structured shipment record."
    if "available" in text and "units" in text:
        return "stock", "The request asks for a one-line stock balance."
    return "plan", "The rules default to the planning model for an unrecognized request."


def task(case, variant, tools, participant):
    # Both policies see exactly the same evidence and user request.
    shipment = tools.execute("get_shipment", {"shipment_id": "SH-204"}, participant)
    if case == "stock":
        row = tools.execute("get_inventory", {"sku": shipment["sku"]}, participant)["rows"][variant]
        n = int(row["on_hand_units"]) - int(row["committed_units"])
        expected = f"{row['location']} {row['sku']}: {n} units available."
        prompt = ("Report available units as a single line using exactly "
                  "'<LOCATION> <SKU>: <N> units available.' Subtract committed from on hand. "
                  f"Location {row['location']}, SKU {row['sku']}, on hand {row['on_hand_units']}, committed {row['committed_units']}.")
    elif case == "language":
        day = shipment["revised_arrival_start_day"]
        prompt = ("Write a short supplier message in Spanish." if not variant else "Translate this arrival update into Spanish for our supplier.")
        prompt += f" State that shipment SH-204 will arrive on day {day}. Keep the shipment ID and use digits for the day."
        if variant == 2:
            prompt = f"Redacta un aviso breve en castellano para el proveedor: el envío SH-204 llegará el día {day}. Conserva el identificador y usa dígitos."
        expected = day
    elif case == "extract":
        key = ("units", "revised_arrival_start_day", "original_arrival_start_day")[variant]
        expected = {k: shipment[k] for k in ("shipment_id", "sku", key)}
        prompt = f"Extract a structured record. Return only JSON with keys shipment_id, sku and {key}. Source: {json.dumps(shipment)}"
        if variant == 2:
            prompt = f"Convert the dispatch note into a machine-readable object with exactly these fields: shipment_id, sku, {key}. Use double quotes and preserve the source value types. Dispatch note: {json.dumps(shipment)}"
    else:
        cap = (100, 75, 65)[variant]
        options = tools.rows("bridge-options.csv")
        expected = {"source": "DC", "units": 60, "freight_usd": 60}
        prompt = (f"Choose the lowest-cost feasible transfer to East for 60 units arriving by day 2 under a freight cap of ${cap}. "
                  "All donors have sufficient uncommitted stock. Return only JSON with source, units and freight_usd. "
                  f"Alternatives: {json.dumps(options)}")
        if variant == 2:
            prompt = (f"Which donor should cover the 60-unit gap at East by day 2? Choose the least expensive transfer under ${cap}. "
                      "Every donor can spare the stock. Give only an object with source, units and freight_usd. "
                      f"Quotes: {json.dumps(options)}")
    return prompt, expected


def check(case, answer, expected):
    if case == "stock":
        return answer.strip() == expected
    if case == "language":
        answer = re.sub(r"[*_`]", "", answer)
        return bool("SH-204" in answer and re.search(rf"\bd[ií]a\s+{expected}\b", answer, re.I)
                    and re.search(r"lleg|arrib|entreg|recib", answer, re.I))
    try:
        result = json.loads(answer.strip())
        if case == "plan" and isinstance(result, dict):
            # These price quotes are text in the fixture. The prompt accepts equivalent quantities.
            for key in ("units", "freight_usd"):
                if isinstance(result.get(key), str):
                    result[key] = Decimal(result[key])
        return result == expected
    except (ValueError, InvalidOperation):
        return False


class PortfolioPolicy(CustomLogger):
    def __init__(self, pilot, policy):
        super().__init__()
        self.pilot = pilot
        self.policy = policy

    async def run(self, context):
        run = TRACE.get()
        if set(context.candidate_models) != set(MODELS.values()):
            raise ValueError("The eligible pool must contain all four configured models")
        if self.policy == "switchyard":
            selected, reason = await self.pilot.classify(context.structured_messages)
        elif self.policy == "rules":
            role, reason = rule(context.structured_messages[-1]["content"])
            selected = MODELS[role]
        else:
            selected, reason = MODELS["plan"], "Fixed planning-model comparison."
        if selected not in context.candidate_models:
            raise ValueError("Selected model is outside the portfolio")
        run.update(selected=selected, reason=reason)
        context.candidate_models = [selected]
        return context


class Portfolio:
    def __init__(self, config, budget):
        import oci
        signer = RefreshingSigner(oci.auth.signers.InstancePrincipalsSecurityTokenSigner())
        common = dict(config["models"]["efficient"]["litellm_params"], oci_signer=signer)
        self.hourly = config["inventory_summary_vm_usd_hour"]
        self.limit = config.get("max_daily_model_usd", 2)
        self.budget = budget
        self.rates = {"stock": (0, 0), "language": (.10, .40)}
        for role, tier in (("extract", "efficient"), ("plan", "capable")):
            entry = config["models"][tier]
            if entry["litellm_params"]["model"] != MODELS[role]:
                raise ValueError("Portfolio GPT model must match its configured price")
            rates = entry["price_per_million"]
            self.rates[role] = (rates["input"], rates["output"])
        deployments = []
        for role, name in MODELS.items():
            params = dict(common, model=name)
            if role == "stock":
                params = dict(model=name, api_base="http://127.0.0.1:18087/v1", api_key="local",
                              extra_body={"chat_template_kwargs":{"enable_thinking":False}})
            deployments.append(dict(model_name="portfolio", litellm_params=params, model_info={"id":role}))
        options = dict(num_retries=0, timeout=90, disable_cooldowns=True)
        self.routers = {p: Router(model_list=deployments, plugins=[PortfolioPolicy(self, p)], **options) for p in POLICIES}
        self.judge = Router(model_list=[dict(model_name="judge",litellm_params=dict(common,model=MODELS["language"]),
                                             model_info={"id":"language"} )], **options)
        schema = {"type":"object","properties":{"target":{"type":"string","enum":list(MODELS)}},
                  "required":["target"],"additionalProperties":False}
        self.algorithm = algorithms.llm_classifier(LlmClassifierConfig.custom(
            default_target="plan", config=CustomClassifierConfig(CARD, schema, "/target", max_output_tokens=128)))
        self.groups = {role:[name] for role,name in MODELS.items()}
        self.groups.update(any=list(MODELS.values()), judge=[MODELS["language"]])

    async def request(self, router, alias, messages, max_tokens, **kwargs):
        run = TRACE.get()
        reservation = secrets.token_hex(16)
        tokens_bound = len(json.dumps(messages).encode()) + 2048
        self.budget.reserve(reservation, (tokens_bound*.15 + max_tokens*.60)/1e6, self.limit)
        start = time.monotonic()
        current = {"kind":alias,"status":"pending","model":MODELS["language"] if alias=="judge" else None,"model_usd":None}
        if alias == "portfolio":
            # A classifier call happens before dispatch and has its own entry.
            run["answer_attempt"] = current
        else:
            run["calls"].append(current)
        try:
            response = await router.acompletion(model=alias,messages=messages,max_tokens=max_tokens,**kwargs)
            role = response._hidden_params.get("model_id")
            if role not in MODELS or (alias=="portfolio" and MODELS[role] != run["selected"]):
                raise ValueError("Provider deployment did not match the routing decision")
            usage = response.usage
            if usage is None or usage.prompt_tokens is None or usage.completion_tokens is None:
                raise ValueError("Provider usage unavailable")
            out = usage.completion_tokens
            if role=="language" and usage.total_tokens is not None:
                out = max(out, usage.total_tokens-usage.prompt_tokens)
            input_rate, output_rate = self.rates[role]
            fee = (usage.prompt_tokens*input_rate + out*output_rate)/1e6
            self.budget.settle(reservation, fee)
            current.update(status="completed",model=MODELS[role],input_tokens=usage.prompt_tokens,output_tokens=out,model_usd=fee)
            return response.choices[0].message.content or ""
        except Exception as exc:
            current.update(status="failed",error=type(exc).__name__)
            raise
        finally:
            current["seconds"] = round(time.monotonic()-start,3)
            if alias=="portfolio":
                current["model"] = current["model"] or run.get("selected")
                current["seconds"] = round(max(0,current["seconds"]-sum(c["seconds"] for c in run["calls"])),3)
                run["calls"].append(run.pop("answer_attempt"))

    async def classify(self, messages):
        verdict = None
        async for step in self.algorithm.run_stream(_request(messages), self.groups):
            if isinstance(step, Step.CallModel):
                call = step.call
                req = call.request
                if call.models != [MODELS["language"]]:
                    raise ValueError("Unexpected classifier model")
                judge_messages = [{"role":m["role"],"content":"\n".join(b["text"] for b in m["content"])}
                                  for m in [*req["instructions"], *req["messages"]]]
                async def consult():
                    nonlocal verdict
                    verdict = await self.request(self.judge,"judge",judge_messages,req["output"]["max_output_tokens"],
                                                 response_format=req["output"]["response_format"])
                    return LlmResponse.Agg({"model":MODELS["language"],"outputs":[{"role":"assistant",
                        "content":[{"type":"text","text":verdict}],"stop_reason":"end_turn"}]})
                await call.respond(consult())
            elif isinstance(step, Step.Done):
                selected = step.outcome.selected_model_ids[0]
                try:
                    target = json.loads(verdict)["target"]
                except (TypeError, KeyError, ValueError):
                    target = None
                reason = f"Switchyard classifier verdict: {target}." if target in MODELS and MODELS[target]==selected else "Switchyard used its configured planning default."
                return selected, reason
        raise ValueError("No Switchyard outcome")

    async def execute(self, policy, case, prompt, expected, progress=None):
        run = dict(policy=policy,case=case,prompt=prompt,candidates=list(MODELS.values()),calls=[],passed=False)
        if progress is not None:
            progress.update(run)
            run = progress
        token = TRACE.set(run)
        start = time.monotonic()
        try:
            answer = await self.request(self.routers[policy],"portfolio",[{"role":"user","content":prompt}],768)
            run.update(answer=answer,passed=check(case,answer,expected),status="completed",rubric=2)
        except Exception as exc:
            run.update(status="failed",error=type(exc).__name__)
        finally:
            TRACE.reset(token)
        run["seconds"] = round(time.monotonic()-start,3)
        run["vm_usd"] = run["seconds"] * self.hourly / 3600
        known = run["calls"] and all(c["model_usd"] is not None for c in run["calls"])
        run["total_usd"] = run["vm_usd"] + sum(c["model_usd"] for c in run["calls"]) if known else None
        return run


def install(app, identity, tools, config, budget, tasks):
    # Construct live clients only when a learner first requests the experiment.
    pilot = None
    active = {}
    db_path = Path(budget.path).with_name("portfolio.sqlite")
    def connect():
        return sqlite3.connect(db_path,timeout=10)
    with connect() as db:
        db.execute("CREATE TABLE IF NOT EXISTS trials(id INTEGER PRIMARY KEY, participant TEXT, result TEXT)")
    @app.get("/portfolio")
    def page():
        return RedirectResponse("/?scenario=portfolio")
    @app.get("/api/portfolio")
    async def history(req:Request):
        user = identity(req)
        with connect() as db:
            rows = db.execute("SELECT result FROM trials WHERE participant=? ORDER BY id DESC LIMIT 100",(user,)).fetchall()
        current = deepcopy(active.get(user))
        if current:
            answer = current.pop("answer_attempt", None)
            if answer and current.get("selected"):
                current["calls"].append(dict(answer, model=current["selected"]))
        return {"active":user in active,"current":current,"runs":[json.loads(r[0]) for r in rows]}
    @app.post("/api/portfolio",status_code=202)
    async def submit(req:Request):
        nonlocal pilot
        user=identity(req)
        body=await req.json()
        if not isinstance(body,dict) or set(body)!={"case","policy","variant"} or body["case"] not in CASES or body["policy"] not in POLICIES or type(body["variant"]) is not int or body["variant"] not in (0,1,2):
            raise HTTPException(400,"Choose a supplied case, policy and variant")
        if user in active: raise HTTPException(409,"A portfolio run is active")
        if pilot is None: pilot=Portfolio(config,budget)
        prompt,expected=task(body["case"],body["variant"],tools,user)
        async def run():
            try:
                result=await pilot.execute(body["policy"],body["case"],prompt,expected,active[user])
                result["variant"]=body["variant"]
                with connect() as db:
                    db.execute("INSERT INTO trials(participant,result) VALUES(?,?)",(user,json.dumps(result)))
            finally:
                active.pop(user, None)
        active[user] = dict(variant=body["variant"], case=body["case"], policy=body["policy"], calls=[], status="running")
        future=asyncio.create_task(run())
        tasks.add(future)
        future.add_done_callback(tasks.discard)
        return {"active":True}
