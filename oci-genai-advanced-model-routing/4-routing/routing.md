# Lab 4: Observe and Compare Model Routing

## Introduction

Watch the model selected on every call. Keep retrieval and tool access constant while comparing policies. A route describes how a model was selected; it is not an answer-quality grade.

**Estimated Time:** 15 minutes

### Objectives

- Distinguish requested policy/group, selected tier and final deployment.
- Inspect routing reasons, tool turns and fallbacks as live events.
- Verify the distinct roles of LiteLLM and the required Switchyard comparison.

### Prerequisites

- Lab 3 complete; the facilitator has frozen the model portfolio and gateway configuration.
- Fixed baseline, trained and Switchyard modes have the same business tools/data snapshot; each integration is prequalified.

## Task 1: Read a live routing trace

1. Select **Trained routing**. Submit the short policy question:

    > What information should Harbor Retail confirm before recommending an expedited shipment? Answer in two sentences.

1. Watch **Live trace** while the request is running. It should show request accepted, tool/retrieval events if needed, routing decision, model call started, usage/cost finalized, and request completed. Pending cost stays pending until usage is known.

1. Record the requested group, tier, decision source, selected deployment, retries/fallbacks and elapsed time. Route confidence may be absent for rules; it must not be fabricated. Confirm the frontend updates before the entire multi-call task completes.

## Task 2: Compare retail request types

1. Inspect the supplied routine and multilingual traces, then use the bridge run from Lab 3. Run only the live cases assigned by the facilitator within the event budget; supplied traces remain labeled separately:

    | Case | Prompt or input | What to examine |
    | --- | --- | --- |
    | Routine | Two-sentence shipment-policy question | Lower-cost route is plausible, not a required model brand |
    | Multilingual | `Resume en español el mensaje del proveedor: el envío SH-204 llegará el día 6.` | Language rule/model compatibility and a Spanish answer |
    | Constrained decision | Repeat the grounded $100 bridge question from Lab 3 | Tool results, reasoning/cost choice, correct recommendation |

1. The blog-style policy applies capability rules and a trained decision process. It may choose the same route for several calls. Explain the actual criterion from the trace instead of forcing an expected tier.

1. **Optional facilitator demo:** a prepared invoice image illustrates vision capability routing. This draft does not include an invoice image or validated extraction case; omit the demo until the facilitator supplies a licensed fictional fixture and expected fields. Do not upload a real customer invoice.

## Task 3: Hold the prompt constant and change policy

1. Reuse the complete **Trained routing** bridge run from Lab 3 when its settings match. Run the same case under **Fixed baseline**, then under **Switchyard comparison** in Task 4, with the same dataset, tools, output cap and rubric. Preserve all three run IDs. The baseline uses a specified capable model; normal fallback behavior must be recorded, not hidden.

1. Check the recommendation before comparing cost. Did all compared runs retrieve the same policy revision, preserve the $100 cap and recommend a feasible bridge? A cheaper wrong answer is not a successful decision.

1. If the trained-mode quality bar is exposed, inspect its recorded value and predicted probabilities. Changing it is a decision-policy experiment, not a correctness guarantee. Rules/code/capability checks may bypass the ladder. If no route clears the bar, record the configured behavior rather than assuming the request is refused.

## Task 4: Verify Switchyard behavior

1. Select **Switchyard comparison** and confirm the pinned integration/configuration, successful OCI/tool/usage qualification and efficient/capable model mapping. This is a required core mode. If unavailable, record an incomplete checkpoint and a release blocker; do not count another routing policy as Switchyard.

1. Run the same bridge task and inspect whether recent tool results affect efficient/capable model selection. Then inspect the facilitator's separately recorded matched recovery case: one controlled read-only inventory tool failure followed by a successful retry. Confirm the selected integration actually recognizes the retail tool-result signals. A recoverable tool failure is not fixed merely by choosing a stronger model. Compare with the same failure schedule under the other policies and keep the decision rationale and extra calls visible.

1. Confirm the mode invokes one routing decision path. Do not let a trained router silently reroute a Switchyard-selected model. Capture judge or other routing-model calls in the ledger when used.

## Troubleshooting

- Unexpected model: check final deployment and fallback evidence before diagnosing the classifier.
- No live updates: compare backend timestamps with UI arrival; a final transcript is not real-time visibility.
- Switchyard unavailable or unsupported tool signals: the core integration checkpoint is incomplete. Use clearly labeled evidence to discuss it; do not install a new routing stack during class or assert that it worked.

## Completion checkpoint and recap

Keep a matched three-policy comparison (baseline, trained and Switchyard), labeling live versus supplied runs. Explain the gateway-control evidence separately from Switchyard's selection behavior, quality and economics. Continue to Lab 5.

## Acknowledgements

- **Last Updated By/Date:** Workshop development team, November 29, 2026
