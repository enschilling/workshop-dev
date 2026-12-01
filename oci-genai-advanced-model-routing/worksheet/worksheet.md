# Learner Worksheet

Keep participant aliases only. Do not enter private URLs, keys, user names, cloud resource IDs or raw logs. Mark each result **live observed**, **supplied example**, **synthetic** or **incomplete**.

Click **Expand All Tasks**, then copy the tables and prompts into your own notes so you can fill them in as you go. Label monthly estimates **projection**.

## Environment and deployment

- Source/config revision:
- Image digests:
- Runtime and OCI identity type:
- Required modes available:
- Evidence of a real signed inference call:
- Cleanup owner and retention plan:

## Business evidence

| Check | Result | Evidence origin / source |
| --- | --- | --- |
| Shipment arrival day | | |
| East demand and stock gap | | |
| West remaining stock | | |
| Donor quantity/commitments | | |
| Transfer arrival and freight | | |
| Policy ID/version and citation | | |
| Recommendation rather than execution | | |

Keep a separate comparison for each case and hold tool access constant. Normal bridge and recovery results belong in different groups.

## Routing comparison

| Case/run | Policy | Decision source/tier | Actual model | Tool/model calls | Fallbacks | Latency | Quality pass? |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| Routine | | | | | | | |
| Spanish (optional) | | | | | | | |
| Bridge baseline | | | | | | | |
| Bridge trained | | | | | | | |
| Bridge Switchyard | | | | | | | |
| Recovery Switchyard | | | | | | | |

## Lab 4 threshold experiment

- Next model after the same failed read at 0.30 and at 0.50:
- My live threshold, run ID, model after the error and retry outcome:
- Critical checks, elapsed time and individual run cost:

## Optional Lab 4 inventory comparison

Record the same location, SKU and available quantity for both routes. Mark whether you ran the comparison or used the supplied WEST replay.

| Metric | Local Qwen3-1.7B | OCI GPT-OSS-20B |
| --- | --- | --- |
| Answer matches stock? | | |
| Latency (seconds) | | |
| Inference (USD) | | |
| Active VM compute (USD) | | |
| Total (USD) | | |

Which route would you choose for an interactive update? Keep these values separate from the guided policy comparison below.

## Cost and projection

Use a copy of the table for each case. For a combined result, use the same workload mix for every policy. Divide the sum of costs by the sum of passing tasks.

| Metric | Fixed baseline | Trained | Switchyard | Notes / coverage |
| --- | ---: | ---: | ---: | --- |
| Attempted / successful tasks | | | | |
| Total attributable model cost | | | | |
| Known / unknown-cost attempts | | | | |
| Cost per passing task | | | | |
| Mean end-to-end latency across all attempted tasks | | | | |
| Price-source date / region | | | | |
| Projected monthly model cost | | | | |
| Projected monthly savings or increase vs fixed baseline | | | | |

- Compared with fixed and trained routing, what did any Switchyard premium buy in pass rate or time saved?
- Largest single-call charge, its model, and what changed in the evidence after that call:
- Difference and percentage, or why they are undefined/partial:
- Monthly task volume and workload mix:
- Included costs, excluded costs and extra experiment costs:
- Why the projection may differ from an invoice:
- Retail freight cost (separate from inference spend):

## Optional custom question

- My question and routing policy:
- Observed route, tools used and model cost:
- Which claims did the evidence support? What still needs human review?

## Distinct business cases

- LiteLLM: which valid request succeeded and which registered-disallowed model request was denied under the same scoped credential?
- LiteLLM: which fallback/recovery and complete/partial ledger checks were observed?
- Switchyard: what tool history was available, what model was selected, and why?
- Switchyard: compared with fixed/trained modes, did quality, latency or cost per success improve after routing overhead?
- Evidence origin, sample size and limitations for each claim:

## Governance and exit ticket

- Registered forbidden group and observed authorization outcome:
- Evidence exported and reviewed:
- App sign-out, SSH disconnect and reservation cleanup owner:
- Event-key revocation owner:

Explain: where OCI signing occurs; why the business answer is feasible; what the router actually decided; and what further evidence is needed before claiming savings.
