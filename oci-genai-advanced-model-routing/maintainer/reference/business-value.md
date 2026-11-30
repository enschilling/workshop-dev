# Business Value and Verification

> Current implementation: see [runtime status](../../runtime/README.md). The source implements app/dashboard, embedded LiteLLM and native Switchyard. VM instance-principal inference and forced refresh passed on the pilot. Database/vector retrieval and full event-release gates remain open. The requirements below describe the full event target; the linked validation record identifies the completed pilot scope.


## Required technology scope

Both **LiteLLM** and **NVIDIA NeMo Switchyard** are core workshop technologies. The retail scenario demonstrates their roles; the directory name describes the technology scope. A successful install alone does not verify either business case. Pilot integration and small measured task samples are recorded; repeated quality/business-benefit evaluation remains an event gate.

LiteLLM is the shared gateway for all modes. Switchyard is one model-selection policy used through the selected pinned gateway integration. The blog-style classifier is a separate comparison policy. Do not put two independent selection policies in sequence for one call or attribute gateway controls to Switchyard.

## Distinct, testable business cases

| Technology | Business hypothesis | Verification | Measures and honest limits |
| --- | --- | --- | --- |
| LiteLLM | Retail applications can consume approved OCI models through one controlled endpoint, reducing duplicated connection/governance work | Same valid scoped credential succeeds on approved inference and is denied a registered disallowed group; inspect workload signing and browser secret boundary | Permission results, identity evidence and number of app-side provider integrations; engineering-time savings need separate measured effort data |
| LiteLLM | Central fallback and accounting improve operating visibility and recovery | Inspect a controlled deployment-failure/recovery trace, all attempts in the ledger, and unknown-usage handling | Successful/failed tasks, recovery latency, fallback count, usage coverage and cost reconciliation; no availability or billing guarantee |
| Switchyard | Model choice informed by agent tool history can improve economics or recovery without unacceptable decision-quality loss | Compare fixed, trained and Switchyard modes on identical normal and recovery tasks, including every routing/judge call | Quality, end-to-end latency, total task-model cost, attempts and cost per success; cheaper individual calls are insufficient |
| Switchyard | Operators can explain when the agent used an efficient versus capable model | Retain the actual available tool trajectory, decision source, candidate mapping, selected model and rationale | Observed behavior rather than a forced expected model; custom retail-tool signal compatibility must be demonstrated |

## Three comparison modes

| Mode | Gateway | Policy engine | Purpose |
| --- | --- | --- | --- |
| Fixed baseline | LiteLLM | Fixed named capable model | Comparable stronger-model baseline with declared fallback behavior |
| Trained routing | LiteLLM | Blog-style rules/classifier | Request-based routing benchmark |
| Switchyard comparison | LiteLLM | Pinned Switchyard integration | Agent-trajectory-aware routing benchmark |

Using the same gateway holds access controls and telemetry broadly constant, allowing the experiment to focus on selection policy. Hold model pool/capability eligibility constant where supported. If an engine only supports an efficient/capable pair while another uses a larger portfolio, disclose that and add a common-pool comparison; otherwise the difference confounds policy and portfolio. Preserve native algorithm constraints instead of silently adapting the experiment to favor an engine.

## Frozen business cases

The file `files/scenario/routing-business-cases.json` defines the normal and recovery workload contracts. The recovery case injects one deterministic read-only inventory-tool error at the same point under every policy, followed by a successful result on the next allowed attempt. It does not disrupt shared OCI services or alter real inventory.

The integration must actually recognize the provided retail tool-result signals. An error string or a model claiming to escalate is not proof that Switchyard used the trajectory. Capture the selected engine's observed reason/state signals. If its supported integration cannot represent the test, record a release blocker and revisit the implementation explicitly rather than faking escalation.

A stronger model cannot repair an unavailable database by reasoning harder. Require bounded retry, refreshed evidence and a correct final recommendation, or an honest failure when recovery is unavailable. Repeated work, retry overhead and failed tasks remain in the ledger.

## Pilot experiment and reproducibility

1. Freeze source/dependencies, router config, model candidates, prices/region/date, tools, data snapshot, output cap, timeout/retry policy and answer rubric.
2. Prepare a small repeated benchmark before class. A starting pilot design is three case families, three repetitions and three modes (27 task runs, each possibly making multiple model/tool calls). Approve the concrete cost first. This is a planning sample, not statistical proof of a general advantage.
3. Apply the same seeded tool-failure schedule to every recovery trial. Rotate mode order and record cache/warmup conditions. Preserve unsuccessful attempts instead of rerunning until results look favorable.
4. Judge outputs using the same rubric, with a reviewer blind to the routing mode where practicable. Record any grading-model cost separately from ordinary serving projections.
5. Export the full attempt ledger and a per-case aggregate for quality, latency, usage coverage and cost. Check results against the gateway and available provider accounting. Missing usage blocks a complete-cost claim.
6. During class, inspect the recorded benchmark and perform one matched live bridge case across the three modes, reusing Lab 3's trained run only when its settings match. Clearly label live versus recorded evidence.

## Acceptance and decision

Declare quality/latency targets before running the benchmark. At minimum, every successful bridge answer must satisfy the critical quantity, timing, freight-cap and citation checks. Unauthorized requests must be denied without generating an accepted answer. The gateway must preserve trace/cost coverage and disclose unknown values.

Switchyard business value is supported for a tested workload only when a measured improvement in cost per successful task or latency meets the declared quality target after routing overhead. If it costs more, gives no meaningful improvement, or reduces quality, publish that result and its limitations. It can still be an instructive comparison; there is no requirement to manufacture savings.

Integration failure blocks event release of the agreed two-technology core. A measured no-benefit result does not invalidate an honestly taught evaluation, but the workshop must not market an optimization advantage unsupported by its evidence. Retain model/config revisions, workload assumptions and limitations beside every business claim.

## Dashboard and projection

Show fixed/trained/Switchyard quality and full-task costs side by side, plus separate gateway-control evidence. Monthly projections use the representative workload mix and measured complete-cost means with explicit volume/pricing assumptions. Keep freight, inference, experiment and infrastructure costs separate. The existing synthetic arithmetic example teaches formulas only; it is not evidence of savings from LiteLLM or Switchyard.
