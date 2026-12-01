"""Validate the paired run and write a maintainer report from its per-call evidence."""
import collections
import json
import math
import re
import statistics
from pathlib import Path

here = Path(__file__).resolve().parent
rows = [json.loads(line) for line in (here / "results.jsonl").read_text().splitlines() if line.startswith("{")]
meta = rows[0]
assert meta["kind"] == "setup"
assert rows[-1]["guided_after"] == meta["guided_before"] and rows[-1]["matched"]
trials = [r for r in rows if r["kind"] == "trial"]
assert collections.Counter((r["case"], r["repeat"], r["model"]) for r in trials) == {
    (i, j, m): 1 for i in range(12) for j in [1, 2] for m in ["qwen", "20b"]}
for i in range(12):
    assert len({(str(r["record"]), r["expected"]) for r in trials if r["case"] == i}) == 1
assert all(r["passed"] == (r["answer"] == r["expected"]) for r in trials)
labels = {"qwen":"Qwen3-1.7B Q8_0", "20b":"OCI GPT-OSS-20B"}
header = ["# One-line inventory pilot", "",
          "These are measured results from a maintainer-only experiment on the workshop VM. Each row summarizes 24 scored calls.", "",
          "| Model | Passes | Mean latency | Median | P95¹ | Model fees | VM time cost | Total | USD per pass |",
          "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
details = []
content_scores = []
for model, label in labels.items():
    runs = [r for r in trials if r["model"] == model]
    warm = next(r for r in rows if r["kind"] == "warmup" and r["model"] == model)
    passed = sum(r["passed"] for r in runs)
    times = sorted(r["seconds"] for r in runs)
    fees = sum(r["api_usd"] for r in runs)
    compute = sum(r["vm_usd"] for r in runs)
    # Rescore only the allowed presentation variants. Everything else must match.
    def normalize(line):
        return re.sub(r"\b1 unit available$", "1 units available", line.removesuffix("."))
    content_passes = sum(normalize(r["answer"]) == normalize(r["expected"]) for r in runs)
    content_scores.append(f"| {label} | {content_passes}/24 | ${(compute+fees)/content_passes:.8f} |" if content_passes else f"| {label} | 0/24 | undefined |")
    per_pass = f"${(fees+compute)/passed:.8f}" if passed else "undefined"
    header.append(f"| {label} | {passed}/24 | {statistics.mean(times):.3f} s | {statistics.median(times):.3f} s | {times[math.ceil(.95*len(times))-1]:.3f} s | ${fees:.8f} | ${compute:.8f} | ${fees+compute:.8f} | {per_pass} |")
    details.append(f"- {label} used {sum(r['input_tokens'] for r in runs):,} input and {sum(r['output_tokens'] for r in runs):,} output tokens. Its unscored warm-up call took {warm['seconds']:.3f} s and cost ${warm['api_usd']+warm['vm_usd']:.8f} including compute.")
    for r in runs:
        if not r["passed"]:
            details.append(f"  - Case {r['case']}, round {r['repeat']}: expected `{r['expected']}`, received `{r['answer']}`.")
report = header + ["", "¹ Nearest-rank P95 across the 24 calls, including failures.", "",
    "## What a learner would read", "",
    "After scoring the predefined exact template, we rescored the same saved answers allowing an optional final period and the singular ‘1 unit’. Every other character, including the SKU, location and count, must still match. Qwen dropped the final period eight times and used the singular four times. Both models produced the correct inventory facts in every scored response.", "",
    "| Model | Content-correct one-line updates | USD per content-correct update |", "|---|---:|---:|", *content_scores, "",
    "## Workload and scoring", "",
    "The input is one successful inventory row. Both models must return the location, SKU and available quantity (on hand minus committed) on one line in the specified format. The grader compares the entire response after trimming outer whitespace. The 12 distinct cases comprise the three workshop rows and nine synthetic variations, including zero stock, fully committed stock, a one-unit remainder and larger counts. The fixed template uses ‘units’ for every quantity.",
    "", "Both arms used identical message content, temperature zero and a 256-token output limit. Each model received one unscored warm-up. All scored calls were sequential on the same VM, with seeded case order and model order reversed for each case in round two. The clock covers the full synchronous completion, including the network for OCI. Qwen used one CPU thread and disabled thinking. OCI used its deployed default reasoning configuration. This measures the two serving configurations with warmed clients and model weights. Repeated outputs on the same 12 inputs give limited evidence of generalization.", "",
    "## Cost basis", "",
    "The VM has one Ampere A1 OCPU and 8 GB. At USD 0.01 per OCPU-hour and USD 0.0015 per GB-hour the full shape costs USD 0.022/hour. Each arm receives that entire rate for every second its requests occupy, including time spent waiting for OCI. Add the measured token fees for all scored calls, then divide by the number of passing calls. OCI GPT-OSS-20B uses USD 0.07 per million input tokens and USD 0.30 per million output tokens. Local inference has zero API fee. These figures use list rates before credits or discounts. [Oracle Ampere pricing](https://www.oracle.com/cloud/compute/arm/) · [Oracle price list](https://www.oracle.com/apac/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf)", "",
    "An always-running VM costs USD 0.528 per 24 hours in compute. Active request time allocates a share of that existing bill. It excludes idle time, installation, model loading, boot volume and storage charges. For a dedicated reservation, allocate its full uptime across the tasks it actually serves. The warm-ups are itemized below.", "",
    "## Evidence", "", "Qwen used the publisher's Q8_0 weights at revision `90862c4b9d2787eaed51d12237eafdfe7c5f6077` (verified SHA-256 `061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a`) and the ARM64 llama.cpp server image at digest `sha256:01f079003282151449ae212b690633a1493c892d1828e69f5cf6adbb4e76e2ef`. The pilot server binds to VM loopback port 18087.", "", *details, "",
    "The benchmark called local llama.cpp and OCI through a standalone LiteLLM client with the VM instance principal. It bypassed the workshop run API. Read-only fingerprints of guided runs, attempts and events matched before and after. [Per-call evidence](results.jsonl) · [Benchmark](benchmark.py) · [Official Qwen weights](https://huggingface.co/Qwen/Qwen3-1.7B-GGUF)", ""]
(here/"inventory-pilot.md").write_text("\n".join(report), encoding="utf-8")
print("\n".join(header[-4:]+details)[:2400])
