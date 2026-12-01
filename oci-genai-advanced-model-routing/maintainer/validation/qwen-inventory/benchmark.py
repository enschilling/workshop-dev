"""Run with the workshop gateway's Python environment, outside its application API."""
import csv
import hashlib
import json
import os
import random
import sqlite3
import time
import urllib.request
from pathlib import Path

import httpx
import litellm
import oci
from retail.gateway import RefreshingSigner


def emit(**data):
    print(json.dumps(data), flush=True)


def guided_digest():
    # Hash guided rows and their dependent evidence from a single read snapshot.
    with sqlite3.connect(Path(os.environ["RETAIL_DB"]).as_uri() + "?mode=ro", uri=True) as db:
        db.execute("BEGIN")
        dig = hashlib.sha256()
        ids = "SELECT id FROM runs WHERE case_id IN ('bridge','bridge-recovery')"
        for table, col in (("runs", "id"), ("attempts", "run_id"), ("events", "run_id")):
            for row in db.execute(f"SELECT * FROM {table} WHERE {col} IN ({ids}) ORDER BY rowid"):
                dig.update(repr(row).encode())
        return dig.hexdigest()


schema = ("Write a one-line inventory update using exactly this format: "
          "<LOCATION> <SKU>: <N> units available. "
          "Available units = on_hand_units minus committed_units. "
          "Use digits, keep the identifiers unchanged, and output only the update.")
sku = "TRAIL-750"
cases = []
fixture = Path(os.environ.get("RETAIL_DATA_DIR", "/app/data")) / "inventory.csv"
for row in csv.DictReader(fixture.open()):
    cases.append((row["location"], int(row["on_hand_units"]), int(row["committed_units"])))
cases += [("EAST", 60, 17), ("WEST", 180, 139), ("DC", 200, 200),
          ("EAST", 0, 0), ("WEST", 1, 0), ("DC", 101, 100),
          ("EAST", 1000, 999), ("WEST", 214, 87), ("DC", 1100, 475)]
assert len(cases) == len(set(cases)) == 12
config = json.loads(Path(os.environ["RETAIL_MODEL_CONFIG"]).read_text())
assert config["oci_auth"] == "instance_principal"
efficient = config["models"]["efficient"]
params = efficient["litellm_params"]
assert params["model"] == "oci/openai.gpt-oss-20b"
rate = efficient["price_per_million"]
req = urllib.request.Request("http://169.254.169.254/opc/v2/instance/", headers={"Authorization":"Bearer Oracle"})
with urllib.request.urlopen(req, timeout=10) as res:
    instance = json.load(res)
shape = instance["shapeConfig"]
assert instance["shape"] == "VM.Standard.A1.Flex"
usd_hour = float(shape["ocpus"]) * .01 + float(shape["memoryInGBs"]) * .0015
before = guided_digest()
emit(kind="setup", shape=instance["shape"], ocpus=shape["ocpus"], memory_gb=shape["memoryInGBs"],
     vm_usd_hour=usd_hour, rates=rate, model=params["model"], inference_region=params["oci_region"],
     guided_before=before, rubric=schema)
signer = RefreshingSigner(oci.auth.signers.InstancePrincipalsSecurityTokenSigner())
local = httpx.Client(base_url="http://127.0.0.1:18087", trust_env=False, timeout=100)


def run(model, case, phase, index, repeat):
    loc, hand, committed = case
    expected = f"{loc} {sku}: {hand-committed} units available."
    record = dict(location=loc, sku=sku, on_hand_units=hand, committed_units=committed)
    messages = [{"role":"system", "content":schema}, {"role":"user","content":json.dumps(record)}]
    options = dict(messages=messages, temperature=0, max_tokens=256)
    start = time.perf_counter()
    if model == "qwen":
        result = local.post("/v1/chat/completions", json=dict(model="qwen3-1.7b", **options,
                           chat_template_kwargs={"enable_thinking":False})).raise_for_status().json()
    else:
        result = litellm.completion(**params, **options, oci_signer=signer, num_retries=0,
                                    timeout=100).model_dump()
    elapsed = time.perf_counter() - start
    choice = result["choices"][0]
    answer = (choice["message"]["content"] or "").strip()
    usage = result["usage"]
    it, ot = usage["prompt_tokens"], usage["completion_tokens"]
    assert it > 0 and ot > 0
    fee = 0 if model=="qwen" else (it*rate["input"] + ot*rate["output"])/1e6
    emit(kind=phase, model=model, case=index, repeat=repeat, record=record, expected=expected,
         answer=answer, passed=answer==expected, seconds=elapsed, input_tokens=it, output_tokens=ot,
         stop=choice["finish_reason"], api_usd=fee, vm_usd=elapsed*usd_hour/3600)


for model in ("qwen","20b"):
    run(model, ("DC", 70, 6), "warmup", -1, 0)
for repeat in (1,2):
    order = list(range(len(cases)))
    random.Random(341 + repeat).shuffle(order)
    for idx in order:
        pair = ("qwen", "20b") if (idx + repeat) % 2 else ("20b", "qwen")
        for model in pair:
            run(model, cases[idx], "trial", idx, repeat)
after=guided_digest()
emit(kind="verification", guided_after=after, matched=(before==after))
assert before==after
