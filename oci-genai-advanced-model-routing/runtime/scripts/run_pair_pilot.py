"""Run an isolated, live model-pair pilot with the workshop app and grader."""
import argparse
import asyncio
import copy
import json
import os
import secrets
from collections import deque
from statistics import median
from html import escape
from fastapi.responses import HTMLResponse
import sys
import time
from pathlib import Path

import uvicorn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
PRICE_SOURCE = "https://www.oracle.com/cloud/price-list/"
GEMINI = {
    "capable": ("google.gemini-2.5-flash", 0.30, 2.50),
    "efficient": ("google.gemini-2.5-flash-lite", 0.10, 0.40),
}


async def main(args):
    source = json.loads(args.config.read_text())
    if source.get("oci_auth") not in {"operator_api_key", "instance_principal"}:
        raise ValueError("Supply a live OCI config")
    config = copy.deepcopy(source)
    if args.pair in {"gemini", "mixed"}:
        for role, (model, price_in, price_out) in GEMINI.items():
            if args.pair == "mixed" and role == "capable":
                continue
            entry = config["models"][role]
            entry["litellm_params"]["model"] = "oci/" + model
            entry["price_per_million"] = {"input": price_in, "output": price_out}
            entry["price_source"] = PRICE_SOURCE
    target = args.pilot_dir.resolve()
    target.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Each invocation owns its files and allowance, and never opens the learner DB.
    work = target / (args.pair + "-" + secrets.token_hex(6))
    work.mkdir(mode=0o700)
    config["max_daily_model_usd"] = min(0.75, config.get("max_daily_model_usd", 0.75))
    models = work / "models.json"
    models.write_text(json.dumps(config))
    credentials = json.loads((args.credentials / "gateway-keys.json").read_text())
    bench_user = "benchmark-" + secrets.token_hex(6)
    credentials.append({"participant": bench_user, "token": secrets.token_urlsafe(36),
                        "models": ["retail-baseline", "retail-auto", "retail-stage", "retail-recovery"]})
    keys = work / "gateway-keys.json"
    keys.touch(mode=0o600)
    keys.write_text(json.dumps(credentials))
    os.environ.update(RETAIL_DB=str(work/"pilot.sqlite"), RETAIL_MODEL_CONFIG=str(models),
                      RETAIL_AUTH_FILE=str(args.credentials/"users.json"), RETAIL_GATEWAY_KEYS=str(keys),
                      RETAIL_DATA_DIR=str(args.data), RETAIL_MODE="live", RETAIL_SECURE_COOKIE="0",
                      RETAIL_IDENTITY=config["oci_auth"], RETAIL_GATEWAY_URL=f"http://127.0.0.1:{args.port+1}")
    from retail.app import create_app
    from retail.gateway import create_app as create_gateway
    from retail.runner import MODES, Runner
    from retail.tools import Tools

    app = create_app(session_cookie=f"retail_pilot_{args.pair}_{args.port}")
    model_names = [config["models"][role]["litellm_params"]["model"].split("/", 1)[-1]
                   for role in ("efficient", "capable")]

    @app.get("/pilot", response_class=HTMLResponse)
    def results_page():
        # This endpoint contains aggregate benchmark results for fictional shared fixtures only.
        path = work / "results.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
        table = []
        for policy in ("fixed-efficient", "baseline", "trained", "switchyard"):
            group = [r for r in rows if r["policy"] == policy]
            if not group:
                continue
            passes = sum(r["passed"] for r in group)
            fees = [r["economics"]["total_model_cost_usd"] for r in group]
            complete = all(f is not None for f in fees)
            cost = f"${sum(fees) / passes:.6f}" if complete and passes else "Unavailable"
            table.append(f"<tr><th>{policy}</th><td>{passes}/{len(group)}</td><td>{median(r['seconds'] for r in group):.1f} s</td><td>{cost}</td></tr>")
        return ("<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
                "<title>Model-pair pilot | Harbor Retail</title><link rel=stylesheet href='/static/app.css'>"
                "<main class=overview><h1>Model-pair pilot</h1><p>" + escape(" → ".join(model_names)) +
                "</p><p>SH-204 and inventory-read recovery. Each policy sees the same cases. "
                "Cost per pass includes model usage for every measured task. Latency is the median over all tasks.</p>"
                "<table><thead><tr><th>Policy</th><th>Passed</th><th>Median latency</th><th>Model USD / pass</th></tr></thead>"
                "<tbody>" + "".join(table) + "</tbody></table><p><a href='/'>Open this pair in the routing control room</a></p></main></html>")

    gateway = create_gateway()
    servers = [uvicorn.Server(uvicorn.Config(api, host="127.0.0.1", port=port,
                                              access_log=False, log_level="warning"))
               for api, port in [(app, args.port), (gateway, args.port + 1)]]
    pending = [asyncio.create_task(s.serve()) for s in servers]
    while not all(s.started for s in servers):
        if any(task.done() for task in pending):
            raise RuntimeError("Pilot server could not start")
        await asyncio.sleep(.1)
    print(f"Pilot {args.pair} at http://127.0.0.1:{args.port} using {work.name}", flush=True)
    try:
        if args.rounds:
            store = app.state.store
            runner = Runner(app.state.settings, store, Tools(args.data))
            arms = ["fixed-efficient", "baseline", "trained", "switchyard"]
            # The server allowlist excludes retail-recovery for learner identities.
            # Resolve the efficient control inside the benchmark runner only.
            recent_attempts = deque()
            for repeat in range(args.rounds):
                for idx, case in enumerate(["bridge", "bridge-recovery"]):
                    offset = (repeat + idx) % len(arms)
                    for arm in arms[offset:] + arms[:offset]:
                        # Leave room for the full eight-turn task and one fallback per turn
                        # within the gateway's 30 requests per participant per minute.
                        while len(recent_attempts) > 14:
                            wait = 61 - (time.monotonic() - recent_attempts[0])
                            if wait > 0:
                                await asyncio.sleep(wait)
                            while recent_attempts and time.monotonic() - recent_attempts[0] >= 60:
                                recent_attempts.popleft()
                        rid = store.create(bench_user, case, arm)
                        start = time.monotonic()
                        await runner.run(rid, bench_user, case, arm, model_group=(
                            "retail-recovery" if arm == "fixed-efficient" else MODES[arm]))
                        recent_attempts.extend([time.monotonic()] * len(store.attempts(rid)))
                        row = store.get(rid)
                        events = store.events(rid)
                        record = dict(pair=args.pair, case=case, policy=arm, repeat=repeat+1,
                                      status=row["status"], passed=bool(json.loads(row["verdict"] or "{}").get("passed")),
                                      seconds=round(time.monotonic()-start,3), economics=store.economics(rid),
                                      models=[x["model"] for x in store.attempts(rid)],
                                      errors=[x.get("error_type") for x in events if x["type"]=="model_failed"])
                        with (work/"results.jsonl").open("a") as f:
                            print(json.dumps(record), file=f)
                        print(json.dumps(record), flush=True)
        if args.serve:
            await asyncio.gather(*pending)
    finally:
        for server in servers:
            server.should_exit = True
        await asyncio.gather(*pending)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config", type=Path, required=True)
    p.add_argument("--credentials", type=Path, required=True)
    p.add_argument("--pilot-dir", type=Path, required=True)
    p.add_argument("--data", type=Path, default=ROOT.parent/"files/scenario")
    p.add_argument("--pair", choices=["original", "gemini", "mixed"], required=True)
    p.add_argument("--port", type=int, required=True)
    p.add_argument("--rounds", type=int, choices=range(0,4), default=1)
    p.add_argument("--serve", action="store_true")
    asyncio.run(main(p.parse_args()))
