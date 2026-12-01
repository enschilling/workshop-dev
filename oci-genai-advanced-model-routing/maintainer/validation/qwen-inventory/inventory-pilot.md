# One-line inventory pilot

These are measured results from a maintainer-only experiment on the workshop VM. Each row summarizes 24 scored calls.

| Model | Passes | Mean latency | Median | P95¹ | Model fees | VM time cost | Total | USD per pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B Q8_0 | 12/24 | 3.771 s | 3.760 s | 4.408 s | $0.00000000 | $0.00055305 | $0.00055305 | $0.00004609 |
| OCI GPT-OSS-20B | 24/24 | 0.674 s | 0.660 s | 0.908 s | $0.00129930 | $0.00009893 | $0.00139823 | $0.00005826 |

¹ Nearest-rank P95 across the 24 calls, including failures.

## What a learner would read

After scoring the predefined exact template, we rescored the same saved answers allowing an optional final period and the singular ‘1 unit’. Every other character, including the SKU, location and count, must still match. Qwen dropped the final period eight times and used the singular four times. Both models produced the correct inventory facts in every scored response.

| Model | Content-correct one-line updates | USD per content-correct update |
|---|---:|---:|
| Qwen3-1.7B Q8_0 | 24/24 | $0.00002304 |
| OCI GPT-OSS-20B | 24/24 | $0.00005826 |

## Workload and scoring

The input is one successful inventory row. Both models must return the location, SKU and available quantity (on hand minus committed) on one line in the specified format. The grader compares the entire response after trimming outer whitespace. The 12 distinct cases comprise the three workshop rows and nine synthetic variations, including zero stock, fully committed stock, a one-unit remainder and larger counts. The fixed template uses ‘units’ for every quantity.

Both arms used identical message content, temperature zero and a 256-token output limit. Each model received one unscored warm-up. All scored calls were sequential on the same VM, with seeded case order and model order reversed for each case in round two. The clock covers the full synchronous completion, including the network for OCI. Qwen used one CPU thread and disabled thinking. OCI used its deployed default reasoning configuration. This measures the two serving configurations with warmed clients and model weights. Repeated outputs on the same 12 inputs give limited evidence of generalization.

## Cost basis

The VM has one Ampere A1 OCPU and 8 GB. At USD 0.01 per OCPU-hour and USD 0.0015 per GB-hour the full shape costs USD 0.022/hour. Each arm receives that entire rate for every second its requests occupy, including time spent waiting for OCI. Add the measured token fees for all scored calls, then divide by the number of passing calls. OCI GPT-OSS-20B uses USD 0.07 per million input tokens and USD 0.30 per million output tokens. Local inference has zero API fee. These figures use list rates before credits or discounts. [Oracle Ampere pricing](https://www.oracle.com/cloud/compute/arm/) · [Oracle price list](https://www.oracle.com/apac/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf)

An always-running VM costs USD 0.528 per 24 hours in compute. Active request time allocates a share of that existing bill. It excludes idle time, installation, model loading, boot volume and storage charges. For a dedicated reservation, allocate its full uptime across the tasks it actually serves. The warm-ups are itemized below.

## Evidence

Qwen used the publisher's Q8_0 weights at revision `90862c4b9d2787eaed51d12237eafdfe7c5f6077` (verified SHA-256 `061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a`) and the ARM64 llama.cpp server image at digest `sha256:01f079003282151449ae212b690633a1493c892d1828e69f5cf6adbb4e76e2ef`. The pilot server binds to VM loopback port 18087.

- Qwen3-1.7B Q8_0 used 2,376 input and 358 output tokens. Its unscored warm-up call took 5.599 s and cost $0.00003422 including compute.
  - Case 4, round 1: expected `WEST TRAIL-750: 41 units available.`, received `WEST TRAIL-750: 41 units available`.
  - Case 10, round 1: expected `WEST TRAIL-750: 127 units available.`, received `WEST TRAIL-750: 127 units available`.
  - Case 8, round 1: expected `DC TRAIL-750: 1 units available.`, received `DC TRAIL-750: 1 unit available.`.
  - Case 11, round 1: expected `DC TRAIL-750: 625 units available.`, received `DC TRAIL-750: 625 units available`.
  - Case 9, round 1: expected `EAST TRAIL-750: 1 units available.`, received `EAST TRAIL-750: 1 unit available.`.
  - Case 3, round 1: expected `EAST TRAIL-750: 43 units available.`, received `EAST TRAIL-750: 43 units available`.
  - Case 8, round 2: expected `DC TRAIL-750: 1 units available.`, received `DC TRAIL-750: 1 unit available.`.
  - Case 11, round 2: expected `DC TRAIL-750: 625 units available.`, received `DC TRAIL-750: 625 units available`.
  - Case 9, round 2: expected `EAST TRAIL-750: 1 units available.`, received `EAST TRAIL-750: 1 unit available.`.
  - Case 4, round 2: expected `WEST TRAIL-750: 41 units available.`, received `WEST TRAIL-750: 41 units available`.
  - Case 10, round 2: expected `WEST TRAIL-750: 127 units available.`, received `WEST TRAIL-750: 127 units available`.
  - Case 3, round 2: expected `EAST TRAIL-750: 43 units available.`, received `EAST TRAIL-750: 43 units available`.
- OCI GPT-OSS-20B used 3,660 input and 3,477 output tokens. Its unscored warm-up call took 0.596 s and cost $0.00005328 including compute.

The benchmark called local llama.cpp and OCI through a standalone LiteLLM client with the VM instance principal. It bypassed the workshop run API. Read-only fingerprints of guided runs, attempts and events matched before and after. [Per-call evidence](results.jsonl) · [Benchmark](benchmark.py) · [Official Qwen weights](https://huggingface.co/Qwen/Qwen3-1.7B-GGUF)
