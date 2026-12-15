"""A fresh A2 process executes the model-requested simulation and checks the gateway trace."""
import argparse
import csv
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CASE = "ASTERION-R1"
QUESTION = "Which Asterion design should advance for sourcing, and why?"
TOOL = {
    "type": "function",
    "function": {
        "name": "lookup_simulations",
        "description": "Read the Asterion engineering simulations for candidate designs.",
        "parameters": {
            "type": "object",
            "properties": {"case_id": {"type": "string", "enum": [CASE]}},
            "required": ["case_id"],
            "additionalProperties": False,
        },
    },
}
SETTINGS = {"temperature": 0, "max_tokens": 1200}


def fixture_simulations(case_id):
    if case_id != CASE:
        raise ValueError("Unknown engineering case")
    with (ROOT.parent / "shared/engineering/simulations.csv").open(newline="") as source:
        return list(csv.DictReader(source))


class Gateway:
    def __init__(self, base=None, key=None):
        self.base = (base or os.environ["AIEL_GATEWAY_URL"]).rstrip("/").removesuffix("/v1")
        self.key = key or os.environ["AIEL_GATEWAY_KEY"]

    def request(self, path, body=None):
        request = Request(
            self.base + path,
            None if body is None else json.dumps(body).encode(),
            {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json"},
        )
        with urlopen(request, timeout=150) as response:
            return json.load(response)

    def complete(self, model, messages, *, tools=None, revision=None, expected_model=None, drill=False):
        body = {"model": model, "messages": messages, **SETTINGS}
        if tools:
            body["tools"] = tools
        body["metadata"] = {"policy_revision": revision, "expected_model": expected_model, "fallback_drill": drill}
        result = self.request("/v1/chat/completions", body)
        trace = self.request("/traces/" + result["trace_id"])
        if trace["requested_group"] != model or result["model"] != trace["serving_model"]:
            raise RuntimeError("Response and gateway trace disagree")
        if revision and trace["policy_revision"] != revision:
            raise RuntimeError("Gateway policy differs from saved A1 revision")
        if expected_model and trace["serving_model"] != expected_model:
            raise RuntimeError("Serving model changed")
        return result["choices"][0]["message"], trace


def load_checkpoint(path):
    path = Path(path)
    handoff = json.loads(path.read_text(encoding="utf-8"))["advanced"]
    policy = json.loads((path.parent / handoff["policy_file"]).read_text(encoding="utf-8"))
    if policy["revision"] != handoff["policy_revision"] or policy["tool_route"] != handoff["tool_route"]:
        raise ValueError("Saved policy and handoff disagree")
    return handoff


def round_trip(gateway, handoff, execute, context="Filter out designs above 100% of the limit before comparing added mass."):
    messages = [
        {"role": "system", "content": "Call lookup_simulations once before recommending a design. Cite source IDs. " + context},
        {"role": "user", "content": QUESTION},
    ]
    route, revision = handoff["tool_route"], handoff["policy_revision"]
    reply, first = gateway.complete(route, messages, tools=[TOOL], revision=revision)
    calls = reply.get("tool_calls") or []
    if len(calls) != 1 or calls[0]["function"]["name"] != TOOL["function"]["name"]:
        raise RuntimeError("Expected exactly one model-requested simulation tool call")
    call = calls[0]
    args = json.loads(call["function"]["arguments"])
    if args != {"case_id": CASE} or not call.get("id"):
        raise ValueError("Invalid tool-call ID or simulation scope")
    rows = execute(**args)
    if not rows:
        raise RuntimeError("Simulation records missing")
    messages.extend([
        {"role": "assistant", "content": reply.get("content"), "tool_calls": calls},
        {"role": "tool", "tool_call_id": call["id"], "content": json.dumps(rows)},
    ])
    answer, second = gateway.complete(route, messages, tools=[TOOL], revision=revision)
    if not answer.get("content") or answer.get("tool_calls"):
        raise RuntimeError("Expected an answer after the tool output")
    return {"answer": answer["content"], "tool_call_id": call["id"], "simulation_rows": rows, "traces": [first, second]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", type=Path)
    args = parser.parse_args()
    result = round_trip(Gateway(), load_checkpoint(args.checkpoint), fixture_simulations)
    evidence = json.dumps(result, indent=2) + "\n"
    args.checkpoint.with_name("route-check.json").write_text(evidence, encoding="utf-8")
    print(evidence)


if __name__ == "__main__":
    main()
