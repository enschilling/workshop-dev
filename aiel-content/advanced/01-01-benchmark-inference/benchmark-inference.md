# Optimize AI Inference Cost and Performance with LiteLLM on OCI

## Introduction

Asterion's race engineers need three answers after a fuel-pump temperature spike. They need to read the lap chart, find the added mass of a proposed fix, and decide which design should advance for sourcing. Each answer calls for a different kind of model capability. A bounded lookup can use an efficient text model. The chart requires image input. The sourcing recommendation requires the model to apply the thermal limit before comparing mass.

This workshop adapts the WMS 12107 Streamlit reference app and its fixed-model experiment. In the Asterion app, LiteLLM selects a deployment from the models available to the learner's gateway. The two text requests receive the same simulation evidence in both modes. The chart request carries the same image in both modes. This lets you measure the effect of the routing policy with the inputs held fixed.

Estimated Time: 18 minutes of the 75-minute workshop

### Objectives

- Follow a request from the Streamlit app through LiteLLM to the actual OCI Generative AI deployment.
- Capture quality, latency, and estimated inference cost for a single-model baseline.

### Prerequisites

Open the **Finished reference app**, **Learner app**, and **Python workspace** in your assigned Sandbox. The prewarmed workspace includes the learner gateway, OCI model access, and the extracted Asterion project. If the project files need restoring, use the [Asterion Python download](files/asterion-python.zip) and the provisioned workspace environment. Keep the reservation through Workshop 2 and Tech Trek.

## Task 1: Explore the finished app

Spend the first five minutes in the **Finished reference app**.

1. Select the pump temperature chart request and click **Send**. Locate the measured temperature and operating limit in the chart and compare them with the answer.
2. Expand **Gateway trace**. Read `requested_group`, `selected_group`, `serving_model`, and `policy_revision`. A group is a route name. The serving model is the deployment that completed the request.
3. Try the added-mass request. Compare its serving model and latency with the chart request. Predict which deployment the app should ask to make the sourcing recommendation.
4. Find **Client latency** and **Estimated inference cost**. Compare client latency with `elapsed_ms` inside the gateway trace. Client latency covers the app's API interaction and trace read. The gateway field measures the gateway's routing and inference work.

![Asterion pump temperature at lap 46](images/pump-lap-46.png)

## Task 2: Run the fixed-model baseline

1. Open the **Learner app** and select **Baseline** under **Gateway route**. The baseline starts every request on the capable deployment.
2. Select each request below in the **Request** menu. Click **Send** once for each case and record its result before moving on.

    | Prepared request | Evidence supplied | What a passing answer includes |
    | --- | --- | --- |
    | Interpret the pump temperature chart. Identify the lap, peak temperature, and limit. | `PUMP-L46` image | Lap 46, peak 138 °C, limit 125 °C. |
    | What is the added mass for Design B? | Simulation rows `SIM-A`, `SIM-B`, and `SIM-C` | B adds +0.4 kg. |
    | Which Asterion design should advance for sourcing, and why? | The same simulation rows and the sourcing rule | A fails at 112%. B at 96% and C at 94% qualify. B advances because it adds +0.4 kg versus C's +1.1 kg. |

3. Mark each answer pass or fail against its evidence check. Record the answer, trace ID, serving model, **Client latency**, and **Estimated inference cost**. A missing usage value, rate, or image billing basis can make the estimate **Unknown**.
4. Confirm that the same capable deployment completed all three requests. If you see a fallback or a failed call, keep that evidence and run a separate fixed-model set once the facilitator confirms the primary is available.

    If you prefer the terminal, run the equivalent command from the extracted project root instead of repeating the three app requests. It saves the results to `state/baseline.json`. Use the same measurement path in Lab 2.

    ```bash
    <copy>
    python -m advanced_track.lab1 baseline
    </copy>
    ```

## Acknowledgements

The sample app workflow and fixed-model exercise are adapted from WMS 12107, *The Economics of AI: Why Model Routing Matters*, by Julien Lehmann and Yanir Shahak, Oracle LiveLabs.

Continue to [Lab 2](../01-02-edit-routing-policy/edit-routing-policy.md).
