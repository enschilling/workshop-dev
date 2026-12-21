# Workshop 2 Lab 2 — Compare Three LiteLLM Configurations

## Introduction

Use the LiteLLM Web UI to change deployment priority and weights for the same Asterion requests.

Estimated Time: 40 minutes.

### Objectives

- Change LiteLLM deployment priority and weights and measure how both affect serving identity.

### Prerequisites

The fixed baseline from Lab 1, the Asterion app, and the reservation's LiteLLM UI.

## Task 1: Try efficient-first

1. In **Model Management**, open the database-backed `asterion-text-capable` deployment. Scroll to **Model Settings**, click **Edit Settings**, then open **LiteLLM Params** and set `order` to `2`. Keep the provider and authentication fields supplied for the reservation.
2. Edit `asterion-text-efficient` and set `order` to `1`. Save both deployments before making requests. Verify the saved orders in the model details.
3. Change the app run label to **Efficient first**, then repeat the same three app cases. Look for the efficient deployment on the two text cases and the same vision deployment on the chart case. Check each against the engineering evidence. For sourcing, verify that the answer filters designs for eligibility before comparing added mass.

## Task 2: Try weighted traffic

1. In the same deployment editor, set both text deployments to `order: 1`. Set `weight: 1` on the capable deployment and `weight: 3` on the efficient deployment. Keep the gateway on `simple-shuffle`. The weights apply across deployments with equal priority.
2. Label the run **Weighted 1:3**, run all three cases, and repeat the mass lookup at least six times and count which deployment served each request. Record what you observe. The weights describe traffic allocation over many requests. This small sample can differ from the target proportions.
3. Run the sourcing recommendation again. Use the serving deployment and evidence check when deciding which policy you would retain. Keep the two capability-specific groups untouched during the experiment.

[LiteLLM model management](https://docs.litellm.ai/docs/proxy/model_management) · [LiteLLM deployment order and weights](https://docs.litellm.ai/docs/routing#deployment-ordering-priority)

## Task 3: Evaluate the results

| Case | Passing answer |
| --- | --- |
| Pump chart | 138 °C at lap 46 against a 125 °C limit |
| Design B mass lookup | B adds +0.4 kg |
| Sourcing recommendation | A fails at 112%. B and C qualify, and B is lighter at +0.4 kg versus +1.1 kg for C |

Use the [Advanced evidence reference](../00-overview/files/asterion-evidence.pdf) to check disputed answers. Keep the original chart and prompts fixed. Compare answer quality, app latency, and available cost across the three runs. Check serving deployment IDs in LiteLLM Logs. Keep retries with the original request. Mark cost unknown when usage, applicable pricing, or the price of an attempt cannot be verified.

## Check your work

Your private results identify the serving model, answer quality and latency for all three configurations, with available cost estimates.

Continue to [Lab 3](../02-03-review-routing/review-routing.md).

## Acknowledgements

This lab adapts WMS 12107 model routing exercises.
