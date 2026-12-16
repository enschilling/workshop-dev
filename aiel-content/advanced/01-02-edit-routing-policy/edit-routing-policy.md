# Workshop 1 Lab 2: Edit the LiteLLM Routing Policy

## Introduction

Change the learner gateway's policy so the efficient model handles the added-mass lookup. The rule runs in the LiteLLM router. The application sends the same case payloads to the policy group.

Estimated Time: 34 minutes

### Objectives

- Edit the LiteLLM policy and verify which deployment handled each request.
- Compare the baseline and routed answers against the same quality rubric, latency measure, and price basis.

### Prerequisites

Complete Lab 1 and keep the three baseline results. Use the same learner gateway and Python workspace.

## Task 1: Edit the learner policy

1. In the Sandbox workspace, open `state/active-policy.json`. Find `lookup_examples`, `lookup_threshold`, and `tool_route`.
2. Add `What is the added mass for Design B?` to the `lookup_examples` array. Keep JSON quoting and separators valid. The starter threshold requires an exact match. Keep the threshold fixed for this first comparison.
3. Save the file. LiteLLM reads the active policy on the next gateway request. Requests carrying images or tool calls require a compatible model. The saved tool route uses the capable group.

## Task 2: Repeat the three requests

1. In the learner app, select **Policy**. Run the chart, added-mass lookup, and design recommendation again. If you used the terminal for the baseline, use the terminal again.

    ```bash
    <copy>python -m advanced_track.lab1 policy</copy>
    ```

    The terminal saves results to `state/policy-run.json` in your workspace.

2. Compare the gateway traces. The mass lookup should now show the efficient deployment. The chart should show a vision-capable deployment. The design recommendation should still show the capable deployment.
3. Verify that the three policy runs share a revision. If you want to see the effect of another rule change, try a different example or threshold and repeat the lookup. Keep that experiment separate from the matched three-case comparison.

## Task 3: Compare the results

Keep the prompts, evidence, and generation settings fixed. Use the [same rubric as the baseline](../01-01-benchmark-inference/benchmark-inference.md#task-2-run-the-fixed-model-baseline).

| Request | Baseline quality / latency / est. USD | Policy quality / latency / est. USD | Model and trace IDs |
| --- | --- | --- | --- |
| Pump chart | | | |
| Added mass | | | |
| Design recommendation | | | |

Use the rate that applies to each serving model and its reported input and output usage. If a case includes chargeable retries, count their reported usage in the estimate. Keep missing data marked **Unknown**. Explain one routing choice you would keep based on quality, latency, and estimated cost.

Continue to [Lab 3](../01-03-verify-fallback/verify-fallback.md).

## Acknowledgements

- The routing exercise is adapted from WMS 12107 by Julien Lehmann and Yanir Shahak, Oracle LiveLabs.
