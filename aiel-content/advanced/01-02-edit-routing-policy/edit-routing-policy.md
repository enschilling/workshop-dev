# Workshop 1 Lab 2: Edit the LiteLLM Routing Policy

## Introduction

In WMS 12107, the sample app shows why an image request and a bounded text request can benefit from different deployments. Here you edit the policy in LiteLLM and also test a text-only design decision. The choice depends on the capability the task requires and whether the prompt matches the lookup rule.

Estimated Time: 34 minutes

### Objectives

- Change an example in the LiteLLM policy and verify the effective model in the gateway trace.
- Compare equivalent tasks by answer quality, end-to-end latency, and estimated inference cost.

### Prerequisites

Complete Lab 1 and keep the three baseline results. Use the same learner gateway and Python workspace.

## Task 1: Edit the learner policy

1. In the Sandbox workspace, open `state/active-policy.json`. Find `lookup_examples`, `lookup_threshold`, and `tool_route`.
2. Add the exact mass question as the third string in `lookup_examples`. Keep the existing threshold at `1`.

    ```json
    "lookup_examples": [
      "how much added mass",
      "what is the extra weight",
      "What is the added mass for Design B?"
    ]
    ```

3. Save the file. On the next request, the gateway reads the new policy. It scores the request against the example phrases after normalizing case, spacing, and punctuation. A threshold of `1` requires an exact match after normalization.
4. Predict the model role for each request. Image input and tool calling have a capability requirement. The ordinary text route moves to the efficient deployment only when the lookup rule matches. A text request that misses the lookup rule uses the capable deployment. The dedicated tool group uses a tool-capable deployment for both turns of the tool exchange.

## Task 2: Repeat the same three requests

1. In the learner app, choose **Policy**. Repeat the chart, mass lookup, and sourcing recommendation in the baseline order. If you used the terminal for your baseline, use the terminal here as well.

    ```bash
    <copy>
    python -m advanced_track.lab1 policy
    </copy>
    ```

    Terminal results are saved to `state/policy-run.json`.

2. Open the traces and record the requested group, actual serving model, and policy revision. Verify that all three policy requests share a revision and that the added-mass lookup has a `lookup_score` of `1`.

    | Request | Expected policy behavior |
    | --- | --- |
    | Pump chart | Uses the vision-capable deployment because the payload includes an image. |
    | Added mass | Uses the efficient deployment because the text matches the new example. |
    | Sourcing recommendation | Uses the capable deployment because this text does not match the lookup rule. |

3. If the mass lookup stayed on the capable deployment, first check the revision and `lookup_score`. If the score is `1`, inspect `attempts` for a failed efficient deployment and a completed fallback. Record the observed outcome with the comparison.

## Task 3: Compare the economics of a completed request

1. Apply the [baseline evidence checks](../01-01-benchmark-inference/benchmark-inference.md#task-2-run-the-fixed-model-baseline) to each routed answer. Record the same latency measure in both modes.

    | Case | Baseline pass or fail / client ms / est. USD | Policy pass or fail / client ms / est. USD | Actual models and trace IDs |
    | --- | --- | --- | --- |
    | Pump chart | | | |
    | Added mass | | | |
    | Sourcing recommendation | | | |

2. For the mass lookup, open `attempts` in both traces. Find `usage.prompt_tokens`, `usage.completion_tokens`, `rate`, and `estimated_usd`. Record the rate date and region supplied for your reservation. With rates in USD per million tokens, the estimate for one model call is:

    ```text
    (input tokens × input rate + output tokens × output rate) ÷ 1,000,000
    ```

3. Compare per-request totals. Include any chargeable attempts. If usage or a rate is missing, keep the affected total unknown. Use baseline cost minus policy cost for the signed difference and label a negative difference as an increase. The exercise estimates model inference spend.
4. Decide whether you would keep the efficient route for Asterion's mass lookups. Use the evidence check first, then compare latency and cost. State what you would measure again before projecting savings for a workload. Keep the controlled fallback in Lab 3 separate from the matched normal requests.

Continue to [Lab 3](../01-03-verify-fallback/verify-fallback.md).

## Acknowledgements

- The routing exercise is adapted from WMS 12107 by Julien Lehmann and Yanir Shahak, Oracle LiveLabs.
