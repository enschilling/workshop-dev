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

1. Select **Routine supplier question** and **Trained routing**. Click **Run request** for the stored question:

    > What information should Harbor Retail confirm before recommending an expedited shipment? Answer in two sentences.

1. Watch **Live trace** while the request is running. It should show request accepted, tool/retrieval events if needed, routing decision, model call started, usage/cost finalized, and request completed. Pending cost stays pending until usage is known.

1. Record the requested group, tier, decision source, selected deployment, retries/fallbacks and elapsed time. Route confidence may be absent for rules; it must not be fabricated. Confirm the frontend updates before the entire multi-call task completes.

## Task 2: Compare retail request types

1. Inspect the supplied routine and multilingual traces, then use the bridge run from Lab 3. Run only the live cases assigned by the facilitator within the event budget; supplied traces remain labeled separately:

    | Case | Prompt or input | What to examine |
    | --- | --- | --- |
    | Routine | Two-sentence shipment-policy question | Lower-cost route is plausible, not a required model brand |
    | Multilingual | `Resume en español el mensaje del proveedor: el envío SH-204 llegará el día 6.` | Actual chosen tier and human assessment of the Spanish answer |
    | Constrained decision | Repeat the grounded $100 bridge question from Lab 3 | Tool results, reasoning/cost choice, correct recommendation |

1. The blog-style policy applies a trained historical-outcome decision process; this retail adaptation does not implement the original full vision/language capability portfolio. It may choose the same route for several calls. Explain the actual criterion from the trace instead of forcing an expected tier.

1. **Optional facilitator demo:** a prepared invoice image illustrates vision capability routing. This draft does not include an invoice image or validated extraction case; omit the demo until the facilitator supplies a licensed fictional fixture and expected fields. Do not upload a real customer invoice.

## Task 3: Hold the prompt constant and change policy

1. Reuse the complete **Trained routing** bridge run from Lab 3 when its settings match. Run the same case under **Fixed capable baseline**, then under **NVIDIA Switchyard** in Task 4, with the same dataset, tools, output cap and rubric. Preserve all three run IDs. The baseline uses a specified capable model; normal fallback behavior must be recorded, not hidden.

1. Check the recommendation before comparing cost. Did all compared runs retrieve the same policy revision, preserve the $100 cap and recommend a feasible bridge? A cheaper wrong answer is not a successful decision.

1. Inspect the trained decision trace and artifact provenance. Historical portfolio probabilities are not calibrated for this OCI pair or retail quality. The UI intentionally does not expose a threshold slider.

## Task 4: Verify Switchyard behavior

1. Select **NVIDIA Switchyard** and confirm the pinned integration/configuration, successful OCI/tool/usage qualification and efficient/capable model mapping. This is a required core mode. If unavailable, record an incomplete checkpoint and a release blocker; do not count another routing policy as Switchyard.

1. Run the same bridge task and inspect whether recent tool results affect efficient/capable model selection. Then select **Read failure & recovery** or inspect the facilitator's separately recorded matched recovery case: one controlled read-only inventory tool failure followed by a successful retry. Confirm the selected integration actually recognizes the retail tool-result signals. A recoverable tool failure is not fixed merely by choosing a stronger model. Compare with the same failure schedule under the other policies and keep the decision rationale and extra calls visible.

1. Inspect native evidence and the declared threshold 0.3/window 8. These pedagogical parameters let a single controlled error exceed the confidence threshold; they are not calibrated production settings. Normal multi-tool history can also select the capable model.

1. Confirm the mode invokes one routing decision path. Do not let a trained router silently reroute a Switchyard-selected model. Capture judge or other routing-model calls in the ledger when used.

## Troubleshooting

- Unexpected model: check final deployment and fallback evidence before diagnosing the classifier.
- No live updates: compare backend timestamps with UI arrival; a final transcript is not real-time visibility.
- Switchyard unavailable or unsupported tool signals: the core integration checkpoint is incomplete. Use clearly labeled evidence to discuss it; do not install a new routing stack during class or assert that it worked.

## Completion checkpoint and recap

Keep a matched three-policy comparison (baseline, trained and Switchyard), labeling live versus supplied runs. Explain the gateway-control evidence separately from Switchyard's selection behavior, quality and economics. Continue to Lab 5.

## Acknowledgements

- **Last Updated By/Date:** Workshop development team, November 29, 2026
