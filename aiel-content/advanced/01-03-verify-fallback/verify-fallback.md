# Workshop 1 Lab 3: Compare Three LiteLLM Routing Configurations

## Introduction

Use LiteLLM's Web UI to change the order and weights of the two deployments behind `asterion-text`. Keep the application, prompts, evidence, and generation settings fixed. The image request uses a vision group and the cross-workshop tool check uses its own tool-capable group.

**Estimated time** | 35 minutes

## Task 1: Measure the capable-first baseline

1. In LiteLLM **Model Management**, open the details of the two `asterion-text` deployments. Check their IDs so you can distinguish the capable and efficient entries.
2. Verify that the capable deployment has `order: 1` and the efficient deployment has `order: 2` under LiteLLM parameters. Lower order takes priority.
3. In your app, run **Pump chart**, **Design B mass lookup**, and **Sourcing recommendation**. Record each answer, call ID, deployment ID, application latency, and available inference estimate. In LiteLLM **Logs**, match your gateway call IDs to the actual OCI deployment.
4. Verify both text answers came from the capable deployment. If recovery occurred, record it separately and rerun the baseline when the capable deployment is available.

## Task 2: Try efficient-first

1. In **Model Management**, open the database-backed `asterion-text-capable` deployment. Scroll to **Model Settings**, click **Edit Settings**, then open **LiteLLM Params** and set `order` to `2`. Keep the provider and authentication fields supplied for the reservation.
2. Edit `asterion-text-efficient` and set `order` to `1`. Save both deployments before making requests. Verify the saved orders in the model details.
3. Repeat the same three app cases. Look for the efficient deployment on the two text cases and the same vision deployment on the chart case. Check each against the engineering evidence. For sourcing, verify that the answer filters designs for eligibility before comparing added mass.

## Task 3: Try weighted traffic

1. In the same deployment editor, set both text deployments to `order: 1`. Set `weight: 1` on the capable deployment and `weight: 3` on the efficient deployment. Keep the gateway on `simple-shuffle`. The weights apply across deployments with equal priority.
2. Repeat the mass lookup at least six times and count which deployment served each request. Record what you observe. The weights describe traffic allocation over many requests. This small sample can differ from the target proportions.
3. Run the sourcing recommendation again. Use the serving deployment and evidence check when deciding which policy you would retain. Keep the two capability-specific groups untouched during the experiment.

[LiteLLM model management](https://docs.litellm.ai/docs/proxy/model_management) · [LiteLLM deployment order and weights](https://docs.litellm.ai/docs/routing#deployment-ordering-priority)

## Task 4: Compare results and save the route

| Case | Passing answer |
| --- | --- |
| Pump chart | 138 °C at lap 46 against a 125 °C limit |
| Design B mass lookup | B adds +0.4 kg |
| Sourcing recommendation | A fails at 112%. B and C qualify, and B is lighter at +0.4 kg versus +1.1 kg for C |

1. Compare latency, answer quality, and the estimated model cost per request. Use the same case and app latency measure each time. Keep retry or recovery evidence with the request. Mark cost unknown when usage, the applied price, or the charge for an attempt cannot be verified. Explain whether your smaller-model savings justify the observed answer quality.
2. Record your final `order` and `weight` values and matching call IDs in private reservation notes. Keep the models and their role mappings available for the next workshop.
3. From a fresh workspace process with the assigned scoped gateway key, verify the dedicated tool route.

    ```bash
    <copy>
    python check_tool_route.py
    </copy>
    ```

4. Open `state/launch-route-check.json`. Verify that the model requested the simulation tool, the tool returned three rows, and the next model turn used them to recommend B. Match both call IDs and deployment IDs to LiteLLM logs. Keep this evidence with your private routing notes for Workshop 2.

Continue to [Workshop 2 Lab 1](../02-01-ground-python-agent/ground-python-agent.md).
