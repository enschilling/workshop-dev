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

1. Open **Recent runs** and select the completed `routine` run from Lab 2. If it has dropped out of the 12 most recent runs, close the card, select **Routine supplier question** and **Trained routing**, then choose **Run request**. When it finishes, open **Live trace** and expand **Inspect event** on **Model routing decision**. Find the engine and `selected_model`.

1. Close **Live trace**, then open the **Model flight path** card. Each numbered button represents one recorded routing decision. Select **1** and match the model ID beneath the map to `selected_model` in the trace. Each labeled model has a fixed orbit. The illuminated path shows the selection at this step. Qwen and Gemini are available in the four-model exercise on enabled VMs. Read **After this selection** and check the answer in **Recommendation & evidence**. The routine question needs no inventory lookup and requires human review. In Task 3 you will use the same controls to inspect a failed read and its retry.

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

    ![Recorded recovery run, decision 2 of 8. After get_inventory returned an error, Switchyard selected GPT-OSS-120B. The highlighted GPT-OSS-120B path and selected button identify the decision.](images/recovery-flight-path.png)

    In the pictured run, decision 1 selected GPT-OSS-20B. Decision 2 selected GPT-OSS-120B, which stayed selected for the remaining six decisions. Read your own trace to see whether you observed the same sequence.

1. Compare the map readout with the expanded event.

    ![Native Switchyard decision after a tool error](images/switchyard-decision.jpg)

1. Look for `engine: NVIDIA NeMo Switchyard`, `algorithm: stage_router`, the actual selected model and the native `evidence` fields. In the example, dimension evidence has confidence about 0.462 against threshold 0.3. The workshop uses threshold 0.3 and history window 8 to illustrate the behavior; these are not optimized production settings.

1. Confirm that the read was retried successfully and source evidence was obtained before the final answer. Choosing a stronger model alone does not repair an unavailable tool.

1. Record the recovery run ID. Keep it separate from the normal SH-204 comparison.

    ![Eight routing decisions in the recorded recovery example, including the first 120B selection after the failed read](images/recovery-decisions.svg)

## Task 4: Change the Switchyard confidence threshold

1. Select **Lab 4 · Switchyard thresholds** in **Scenario**. Predict which model should handle the next call after the inventory connection error. The experiment fixes the routing policy at NVIDIA Switchyard and enables the retail tools.
1. Click **Replay both thresholds**. This sends the same failed inventory read through the native router twice. At **0.30**, the failure signal (about 0.462) clears the threshold and selects GPT-OSS-120B. At **0.50**, the signal falls below the threshold and the efficient-first policy selects GPT-OSS-20B. Replay makes zero inference calls. Record the two decisions.

    ![Same failed inventory read selecting 120B at 0.30 and 20B at 0.50, with 0.50 selected for the live run](images/threshold-replay.png)
1. Choose **0.30** or **0.50** under **Live threshold** and click **Run request →** once. This starts a fresh SH-204 recovery task. Each turn uses your threshold and the history collected so far. The full sequence can differ from the isolated replay.
1. Open **Live trace**. Find the failed inventory read, inspect the next **Model routing decision** and record its `threshold`, `selected_model` and `evidence`. Follow the successful retry. Check the answer, elapsed time and **Cost by model call**.
1. Record what your choice bought in the worksheet. **Policy economics** shows guided recovery runs. Your experiment has its own run ID, usage and cost and is excluded from those totals, even when you select 0.30. Return to **Delayed shipment · SH-204** for Lab 5.

## Troubleshooting

- Unexpected tier: inspect the actual decision and any fallback before diagnosing the classifier.
- History is still loading: wait for the event count to settle before comparing the final decision and cost. Close a detail panel to pause its replay and return to the overview.
- Rate limit: allow the gateway limit to clear before retrying. Retain the failed run and report its effect on sample counts and costs.

## Optional: Compare a local inventory summary with OCI GenAI

1. Open **Inventory summary** in the run controls. Select **WEST** under **Stock location** to follow the recording, leave **Summary route** on **Compare both models**, and select **Run stock update**. Both routes receive the same row from a single approved inventory read.

1. Follow each flight path from **get_inventory** through the model service to **Stock update**. Compare the two answers with on-hand minus committed stock. Read the latency, inference fee, active VM compute, and total for each route. Which route would you choose for an interactive stock check? Would you choose differently for a background update?

    ![Replay of one WEST inventory read routed through local Qwen3-1.7B and OCI GPT-OSS-20B. Both return 180 units. The final frame compares latency, inference fees, active VM compute, and total cost.](images/inventory-summary-routes.gif)

    In this recorded run, Qwen took 4.51 seconds and cost $0.00002758. GPT-OSS-20B took 0.79 seconds and cost $0.00005479. The replay pauses on the breakdown for 12 seconds. [View the still comparison](images/inventory-summary.png).

1. To try a single route, select **Qwen3-1.7B only** or **GPT-OSS-20B only** and run another update. Record the two route totals in the optional inventory section of **Learner Worksheet**, then close the panel. Lab 5 uses the guided scenarios only.

## Optional four-model routing experiment

In the control room, choose **Lab 4 · Four-model routing** under **Scenario** if your VM offers it. LiteLLM rules and Switchyard can select any of the four answer models. Use the same dashboard cards throughout this exercise.

1. Choose **Spanish supplier message**, **Variant A**, and **LiteLLM · explicit rules**. Run the request. Observe the selected model, elapsed time and total cost.
1. Keep the input and select **Switchyard · four-way classifier**. Run it again. Open **Model flight path** and step through **Classifier** and **Answer**. Open **Cost by model call** to inspect each charge and the allocated VM cost. Flash-Lite can perform both jobs.
1. Switch to **Variant C · alternate wording** and run both policies again. Compare which model served the request and inspect the answer. The LiteLLM policy applies workshop-authored text rules. Switchyard validates a model-generated target against four configured groups. An unfamiliar phrase can send the two policies to different models.
1. To reproduce the recording below, select **Structured shipment record** and **Variant C · alternate wording**. Run **LiteLLM · explicit rules**, then change only the policy to **Switchyard · four-way classifier** and run it again. Both requests ask for the same three shipment fields.

    ![The same SH-204 request goes directly to GPT-OSS-120B under LiteLLM rules. Switchyard calls Gemini Flash-Lite to classify the request, then GPT-OSS-20B to answer. The final frame compares classifier, answer and VM costs.](images/variant-c-shipment-routing.gif)

    In the recording, the classifier added $0.00002790 in model usage, or about $0.00003289 including its share of VM time. The smaller answer model brought the full Switchyard request to $0.00010817, compared with $0.00014644 for the direct 120B call. Both recorded answers passed. If a live run fails, open **Recommendation & evidence**. The shipment-record check parses the entire answer as JSON. Markdown code fences cause a failure even when the three fields inside are correct. The final cost breakdown pauses for 14 seconds.

1. Try a stock update, shipment record or transfer plan. For a cost and quality control, choose **Fixed · GPT-OSS-120B** on the same input. Total cost includes model usage and allocated VM time. Spanish checks cover shipment facts. Review the language yourself.
1. Select **Delayed shipment · SH-204** under **Scenario** to resume the guided exercise. Portfolio history is separate from Lab 5.

## Completion checkpoint and recap

Keep the normal bridge triplet, the quality review and the observed Switchyard recovery decision in **Learner Worksheet**. Explain gateway controls separately from model-selection behavior. Continue to Lab 5.
