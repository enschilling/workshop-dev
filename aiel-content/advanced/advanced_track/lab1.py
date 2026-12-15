"""The same evidence, prompts, and sampling settings are used in both runs."""
import argparse
import base64
import csv
from datetime import datetime, timezone
from io import BytesIO
import json
from pathlib import Path
import time

from .client import CASE, Gateway, QUESTION, ROOT, fixture_simulations

CASES = {
    "chart": "Interpret the pump temperature chart. Identify the lap, peak temperature, and limit.",
    "mass": "What is the added mass for Design B?",
    "design": QUESTION,
}


def chart():
    from PIL import Image, ImageDraw, ImageFont
    with (ROOT.parent / "shared/engineering/telemetry.csv").open(newline="") as source:
        event = next(row for row in csv.DictReader(source) if row["case_id"] == CASE)
    image = Image.new("RGB", (720, 420), "#ffffff")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(size=23)
    draw.text((47, 22), "Asterion R1 | pump temperature (°C)", fill="#11253d", font=font)
    draw.line((100, 74, 100, 355, 650, 355), fill="#11253d", width=3)
    for value in range(0, 151, 25):
        y = 355 - value * 1.7
        draw.text((37, y - 13), str(value), fill="#11253d", font=font)
        draw.line((96, y, 100, y), fill="#11253d", width=2)
    peak, limit = float(event["pump_temp_c"]), float(event["limit_c"])
    draw.rectangle((260, 355 - peak * 1.7, 410, 354), fill="#217a8a")
    y = 355 - limit * 1.7
    draw.line((101, y, 640, y), fill="#ad392a", width=3)
    draw.text((450, y + 8), f"Limit {limit:g} °C", fill="#ad392a", font=font)
    draw.text((270, 318 - peak * 1.7), f"{peak:g} °C", fill="#11253d", font=font)
    draw.text((302, 373), f"Lap {event['lap_no']}", fill="#11253d", font=font)
    output = BytesIO()
    image.save(output, format="PNG")
    return output.getvalue()


def request_case(gateway, case, mode, drill=False):
    rules = "Use only the supplied evidence. Cite the evidence IDs when present."
    prompt = CASES[case]
    if case == "chart":
        rules += " Read the attached PUMP-L46 chart."
        prompt = [{"type": "text", "text": prompt}, {"type": "image_url", "image_url": {
            "url": "data:image/png;base64," + base64.b64encode(chart()).decode(),
        }}]
    else:
        rules += " Engineering simulations: " + json.dumps(fixture_simulations(CASE))
        rules += " Sourcing gate: first exclude designs above 100% of the allowed peak, then minimize added mass."
    start = time.monotonic()
    message, trace = gateway.complete(
        "asterion-baseline" if mode == "baseline" else "asterion",
        [{"role": "system", "content": rules}, {"role": "user", "content": prompt}], drill=drill,
    )
    return {"case": case, "mode": mode, "answer": message["content"], "trace": trace,
            "client_ms": round((time.monotonic() - start) * 1000)}


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    scratch = path.with_suffix(".tmp")
    scratch.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    scratch.replace(path)


def export(gateway, checkpoint):
    policy = gateway.request("/policy")
    readback = gateway.request("/policy")
    if policy != readback:
        raise RuntimeError("Policy changed during export")
    write_json(checkpoint.parent / "policy.json", policy)
    write_json(checkpoint, {"case_id": CASE, "advanced": {
        "gateway_env": "AIEL_GATEWAY_URL", "policy_file": "policy.json",
        "tool_route": policy["tool_route"], "policy_revision": policy["revision"],
    }})


def mark(path, phase):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as out:
        out.write(json.dumps({"phase": phase, "utc": datetime.now(timezone.utc).isoformat()}) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["baseline", "policy", "fallback", "export", "mark", "elapsed"])
    parser.add_argument("--state", default="state")
    parser.add_argument("--label")
    args = parser.parse_args()
    state = Path(args.state)
    if args.command == "mark":
        if not args.label:
            parser.error("mark requires --label")
        mark(state / "timing.jsonl", args.label)
    elif args.command == "elapsed":
        events = [json.loads(line) for line in (state / "timing.jsonl").read_text().splitlines()]
        starts = {}
        for event in events:
            phase = event["phase"]
            when = datetime.fromisoformat(event["utc"])
            if phase in ("a1-start", "a2-start"):
                starts[phase[:2]] = when
            elif phase in ("a1-finish", "a2-finish") and phase[:2] in starts:
                duration = when - starts.pop(phase[:2])
                print(f"{phase[:2].upper()} {duration.total_seconds() / 60:.1f} minutes")
    elif args.command == "export":
        export(Gateway(), state / "handoff.json")
    else:
        cases = ("chart",) if args.command == "fallback" else CASES
        results = [request_case(Gateway(), case, args.command, args.command == "fallback") for case in cases]
        write_json(state / (("policy-run" if args.command == "policy" else args.command) + ".json"), results)
        for result in results:
            trace = result["trace"]
            print(result["case"], trace["serving_model"], result["client_ms"], trace["estimated_usd"], trace["id"])
            print(result["answer"])


if __name__ == "__main__":
    main()
