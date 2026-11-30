# Lab 4: Observe and Compare Model Routing

## Introduction

Watch the selected model on every call. Hold the case, tools and data constant while comparing policies. A route explains model selection; answer quality requires its own assessment.

**Estimated Time:** 15 minutes

### Objectives

- Compare fixed, trained and Switchyard selection through the same gateway.
- Inspect how recent tool results influence a Switchyard decision.
- Retain complete matched runs for the cost comparison.

### Prerequisites

- Your grounded **Trained routing** bridge run from Lab 3.
- The same model pair, tools and dataset for every comparison policy.

## Task 1: Read a routing event

1. Select your completed routine request from **Recent runs**. Open **Inspect event** on **Model routing decision**. Find the policy/engine and `selected_model`.

1. Compare the responsibilities:

    | Component | Role in this workshop |
    | --- | --- |
    | LiteLLM | Common OCI model interface and routing integration |
    | App gateway | Participant/model access checks and usage accounting |
    | Trained policy | Selection using historical-outcome classifier predictions |
    | NVIDIA NeMo Switchyard | Selection using recent agent/tool history |

1. Do not interpret a classifier probability or routing confidence as a guarantee that the business answer is correct. The trained artifact uses historical outcomes and is not calibrated to this retail model pair.

## Task 2: Compare all three policies on the bridge case

1. Select **Delayed shipment · SH-204**, leave tools enabled and reuse your Lab 3 **Trained routing** run. Run the same case once under **Fixed capable baseline**, then once under **NVIDIA Switchyard**.

1. Keep the settings and sample counts matched. The economics table abbreviates the policies as `baseline`, `trained` and `switchyard`. Retain all three run IDs in **Learner Worksheet**.

1. For each run, verify all five source tools completed and review the recommendation against the quantity, arrival, freight and citation checks from Lab 3. A cheaper incorrect answer is not a successful task.

1. Compare selected models, number of calls and elapsed time. A policy may use the same model for several turns; report what actually happened.

## Task 3: Inspect a controlled tool failure

1. Select **Read failure & recovery** and **NVIDIA Switchyard**. Run the case, or select its supplied example in **Recent runs** if directed by your instructor. This case returns one controlled inventory-read error before a successful retry.

1. After the trace finishes, find the failed **get_inventory** tool result and the next **Model routing decision**. Expand **Inspect event**, then click inside the JSON to bring the details into view.

    ![Native Switchyard decision after a tool error](images/switchyard-decision.jpg)

1. Look for `engine: NVIDIA NeMo Switchyard`, `algorithm: stage_router`, the actual selected model and the native `evidence` fields. In the example, dimension evidence has confidence about 0.462 against threshold 0.3. The workshop uses threshold 0.3 and history window 8 to illustrate the behavior; these are not optimized production settings.

1. Confirm that the read was retried successfully and source evidence was obtained before the final answer. Choosing a stronger model alone does not repair an unavailable tool.

1. Keep this recovery case separate from the normal bridge comparison. To compare recovery economics as well, run the same failure case under the other two policies and balance the counts. Return to **Delayed shipment · SH-204** for Lab 5.

## Task 4: Discuss the selection tradeoff

1. Explain which tool history was available when Switchyard selected its model, and whether the resulting full task was cheaper, faster and correct enough for the scenario.

1. Optional: select **Supplier message · Español** to inspect a different request type. Human language review is required; do not add it to the bridge aggregate.

## Troubleshooting

- Unexpected tier: inspect the actual decision and any fallback before diagnosing the classifier.
- History is still replaying: wait for the event count to settle before expanding an event; new events can move the trace scroll position.
- Rate limit: allow the gateway limit to clear before retrying. Retain the failed run and report its effect on sample counts and costs.

## Completion checkpoint and recap

Keep the normal bridge triplet, the quality review and the observed Switchyard recovery decision in **Learner Worksheet**. Explain gateway controls separately from model-selection behavior. Continue to Lab 5.
