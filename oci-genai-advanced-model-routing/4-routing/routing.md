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

1. Open the **Recent runs** card and select your completed routine request. Open **Live trace**, then **Inspect event** on **Model routing decision**. Find the policy/engine and `selected_model`.

1. Close **Live trace**, then open the **Model flight path** card. Each numbered button represents one recorded routing decision. Select **1** and match the model ID beneath the map to `selected_model` in the trace. The first distinct model seen in a run takes the upper orbit. A second distinct model takes the lower orbit. Repeated selections light the same orbit. Read **After this selection** and check the answer in **Recommendation & evidence**. The routine question needs no inventory lookup and requires human review. In Task 3 you will use the same controls to inspect a failed read and its retry.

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

1. Keep the settings and sample counts matched. The economics table abbreviates the policies as `baseline`, `trained` and `switchyard`. For each run, open **Recommendation & evidence** and choose **Export run JSON ↗**. Record the `id` from the `run` section in your worksheet.

1. For each run, verify all five source tools completed and review the recommendation against the quantity, arrival, freight and citation checks from Lab 3. A cheaper incorrect answer is not a successful task.

1. Compare selected models, number of calls and elapsed time. A policy may use the same model for several turns; report what actually happened.

## Task 3: Inspect a controlled tool failure

1. Select **Read failure & recovery** and **NVIDIA Switchyard**. Run the case, or select its supplied example in **Recent runs** if directed by your instructor. This case returns one controlled inventory-read error before a successful retry.

1. After the trace finishes, find the failed **get_inventory** tool result and the next **Model routing decision**. Expand **Inspect event**, then click inside the JSON to bring the details into view.

1. In **Model flight path**, choose **Replay path** or step through the numbered decisions. Find the first selection after the inventory error. Which model did Switchyard choose before the error, and which did it choose next? Replay uses stored events and incurs no additional model cost.

    ![Switchyard recovery replay. Call 1 on GPT-OSS-20B encounters a failed inventory read. Call 2 on GPT-OSS-120B retries successfully. The cost staircase reaches $0.00224506 at call 8.](images/switchyard-inventory-recovery.gif)

    This replay pairs **Model flight path** with **Cost by model call** at each of the eight recorded decisions. Watch the first two calls for the retry, then follow the subtotal as GPT-OSS-120B gathers the remaining evidence.

1. Follow **Inventory** in **Evidence collected** as it moves from **Read failed** to **Recovered**. The five stations show which sources have returned data through the selected step. Select a lit station to jump to its most recent read at that point. Can you find a decision where the model stayed the same but the evidence changed?

    ![Recorded recovery run, decision 2 of 8. After get_inventory returned an error, Switchyard selected GPT-OSS-120B. The highlighted lower orbit and selected button identify the decision.](images/recovery-flight-path.png)

    In the pictured run, decision 1 selected GPT-OSS-20B. Decision 2 selected GPT-OSS-120B, which stayed selected for the remaining six decisions. Read your own trace to see whether you observed the same sequence.

1. Compare the map readout with the expanded event.

    ![Native Switchyard decision after a tool error](images/switchyard-decision.jpg)

1. Look for `engine: NVIDIA NeMo Switchyard`, `algorithm: stage_router`, the actual selected model and the native `evidence` fields. In the example, dimension evidence has confidence about 0.462 against threshold 0.3. The workshop uses threshold 0.3 and history window 8 to illustrate the behavior; these are not optimized production settings.

1. Confirm that the read was retried successfully and source evidence was obtained before the final answer. Choosing a stronger model alone does not repair an unavailable tool.

1. Keep this recovery case separate from the normal bridge comparison. To compare recovery economics as well, run the same failure case under the other two policies and balance the counts. Return to **Delayed shipment · SH-204** for Lab 5.

## Task 4: Discuss the selection tradeoff

1. Explain which tool history was available when Switchyard selected its model, and whether the resulting full task was cheaper, faster and correct enough for the scenario.

    ![Eight decisions in the recorded recovery example. The first chose GPT-OSS-20B. Following the inventory error, seven chose GPT-OSS-120B. The eight attempts cost an estimated $0.00224506.](images/recovery-decisions.svg)

    Compare your decision sequence with this recorded example. Use **Policy economics** in Lab 5 to find out how the full run compares with a matched baseline.

1. Optional: select **Supplier message · Español** to inspect a different request type. Human language review is required; do not add it to the bridge aggregate.

## Troubleshooting

- Unexpected tier: inspect the actual decision and any fallback before diagnosing the classifier.
- History is still loading: wait for the event count to settle before comparing the final decision and cost. Close a detail panel to pause its replay and return to the overview.
- Rate limit: allow the gateway limit to clear before retrying. Retain the failed run and report its effect on sample counts and costs.

## Completion checkpoint and recap

Keep the normal bridge triplet, the quality review and the observed Switchyard recovery decision in **Learner Worksheet**. Explain gateway controls separately from model-selection behavior. Continue to Lab 5.
