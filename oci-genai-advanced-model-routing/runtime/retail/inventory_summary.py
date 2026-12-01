"""Participant-scoped, live inventory summaries outside the guided run ledger."""
import asyncio
import json
import logging
import math
import os
import re
import secrets
import time
from pathlib import Path

import httpx
from fastapi import HTTPException, Request

QWEN = "Qwen3-1.7B"
OCI = "GPT-OSS-20B"
ROUTES = {"both": (QWEN, OCI), "qwen": (QWEN,), "20b": (OCI,)}
PROMPT = ("Write a one-line inventory update using exactly this format: "
          "<LOCATION> <SKU>: <N> units available. "
          "Available units = on_hand_units minus committed_units. "
          "Use digits, keep the identifiers unchanged, and output only the update.")


def configuration(settings):
    path = os.getenv("RETAIL_MODEL_CONFIG")
    if not path or settings.mode != "live":
        return None
    conf = json.loads(Path(path).read_text())
    rate = conf.get("inventory_summary_vm_usd_hour")
    if not isinstance(rate, (int, float)) or not math.isfinite(rate) or rate <= 0:
        return None
    model = conf["models"]["efficient"]
    if conf.get("oci_auth") != "instance_principal" or model["litellm_params"]["model"] != "oci/openai.gpt-oss-20b":
        return None
    return conf


def install(app, identity, store, tools, config, tasks):
    latest = {}
    signer = None

    def call_oci(options):
        nonlocal signer
        import litellm
        import oci
        from .gateway import RefreshingSigner
        if signer is None:
            signer = RefreshingSigner(oci.auth.signers.InstancePrincipalsSecurityTokenSigner())
        return litellm.completion(**config["models"]["efficient"]["litellm_params"], **options,
                                  oci_signer=signer, num_retries=0, timeout=90).model_dump()

    async def run_route(arm, messages, expected, hourly):
        model = arm["model"]
        arm["status"] = "running"
        started = time.monotonic()
        fee = 0.0 if model == QWEN else None
        try:
            options = dict(messages=messages, temperature=0, max_tokens=256)
            if model == QWEN:
                async with httpx.AsyncClient(timeout=90, trust_env=False) as client:
                    resp = await client.post("http://127.0.0.1:18087/v1/chat/completions",
                        json=dict(**options, model="qwen3-1.7b", chat_template_kwargs={"enable_thinking": False}))
                    data = resp.raise_for_status().json()
            else:
                rates = config["models"]["efficient"]["price_per_million"]
                reservation = secrets.token_hex(12)
                # Input is bounded to a fixed prompt and one approved inventory row.
                limit = (2048*rates["input"] + 256*rates["output"])/1e6
                store.reserve(reservation, limit, config.get("max_daily_model_usd", 2))
                data = await asyncio.to_thread(call_oci, options)
                usage = data.get("usage") or {}
                if usage.get("prompt_tokens") is not None and usage.get("completion_tokens") is not None:
                    fee = (usage["prompt_tokens"]*rates["input"] + usage["completion_tokens"]*rates["output"])/1e6
                    store.settle(reservation, fee)
            answer = (data["choices"][0]["message"]["content"] or "").strip()
            arm.update(status="completed", answer=answer, correct=bool(re.fullmatch(expected, answer)))
        except Exception as exc:
            logging.getLogger(__name__).warning("Inventory summary %s failed (%s)", model, type(exc).__name__)
            arm.update(status="failed", message="Route unavailable or allowance reached. Check this service before retrying.")
        finally:
            elapsed = time.monotonic() - started
            compute = elapsed * hourly / 3600
            arm.update(seconds=elapsed, vm_usd=compute, inference_usd=fee,
                       total_usd=compute+fee if fee is not None else None)

    async def run(snapshot, messages, expected):
        try:
            for arm in snapshot["routes"]:
                await run_route(arm, messages, expected, snapshot["vm_usd_hour"])
        finally:
            snapshot["active"] = False

    @app.get("/api/inventory-summary")
    async def current(req: Request):
        return {"comparison": latest.get(identity(req))}

    @app.post("/api/inventory-summary", status_code=202)
    async def submit(req: Request):
        participant = identity(req)
        if not config:
            raise HTTPException(503, "Inventory summary is unavailable in this environment")
        body = await req.json()
        if (not isinstance(body, dict) or set(body) != {"location","route"}
                or body["location"] not in ("EAST","WEST","DC") or body["route"] not in tuple(ROUTES)):
            raise HTTPException(400, "Select a supplied location and route")
        if latest.get(participant, {}).get("active"):
            raise HTTPException(409, "An inventory summary is already running")
        result = tools.execute("get_inventory", {"sku":"TRAIL-750"}, participant)
        row = next((r for r in result["rows"] if r["location"] == body["location"]), None)
        if row is None:
            raise HTTPException(404, "The inventory read returned no matching stock")
        record = dict(location=row["location"], sku=row["sku"], on_hand_units=int(row["on_hand_units"]),
                      committed_units=int(row["committed_units"]))
        available = record["on_hand_units"] - record["committed_units"]
        expected = re.escape(f"{row['location']} {row['sku']}: {available} ") + r"units? available\.?"
        messages = [{"role":"system","content":PROMPT},{"role":"user","content":json.dumps(record)}]
        snapshot = dict(active=True, stock=record, snapshot=row["snapshot"], vm_usd_hour=config["inventory_summary_vm_usd_hour"],
                        routes=[{"model":m, "status":"queued"} for m in ROUTES[body["route"]]])
        latest[participant] = snapshot
        task = asyncio.create_task(run(snapshot, messages, expected))
        tasks.add(task)
        task.add_done_callback(tasks.discard)
        return {"comparison":snapshot}
