# Workshop 1 Lab 1: Benchmark Inference

## Introduction

In **Optimize AI Inference Cost and Performance with LiteLLM on OCI**, you compare a fixed OCI Generative AI deployment with a routing policy in the Asterion design-review app. You will keep the evidence and generation settings fixed, measure each completed request, and carry a tested tool route into Workshop 2.

Estimated Time: 18 minutes of the 75-minute workshop

### Objectives

- Find the model serving a request in the LiteLLM gateway trace.
- Record answer quality, end-to-end latency, and estimated inference cost for three fixed-model requests.

### Prerequisites

Open your assigned Sandbox. Use its **Finished reference app**, **Learner app**, and **Python workspace**. Keep the reservation through Workshop 2 and Tech Trek. The workspace has the learner gateway, model access, and the extracted Asterion project. If the project needs restoring, download the [Asterion Python lab files](files/asterion-python.zip) and extract them in the workspace supplied by the facilitator. Use the provisioned Python environment.

## Task 1: Explore the finished app

Spend the first five minutes in the **Finished reference app**.

1. Select the pump temperature chart request and click **Send**.
2. Expand **Gateway trace**. Find `serving_model`, `selected_group`, and `policy_revision`. The serving model identifies the deployment that handled the request.
3. Compare **Client latency** with the gateway trace's `elapsed_ms`. Note where the app shows **Estimated inference cost**.

![Asterion pump temperature at lap 46](images/pump-lap-46.png)

## Task 2: Run the fixed-model baseline

1. Open the **Learner app**. Select **Baseline**. The baseline fixes all requests to the same capable deployment.
2. Submit each prepared request once. Use a fresh request for each case.

    | Request | Quality check |
    | --- | --- |
    | Interpret the pump chart | Reports 138 °C at lap 46 against the 125 °C limit. |
    | Look up added mass for B | Reports +0.4 kg. |
    | Recommend a design | Excludes A at 112%. B and C qualify. Recommends B at +0.4 kg over C at +1.1 kg. |

3. For each case, keep the answer, trace ID, `serving_model`, client latency, and estimated USD. Give an answer one quality point if it meets the full check in the table. The client may show **Unknown** for unavailable usage, rates, or image accounting.

    To capture the same baseline through the terminal, run the following from the extracted project root. Use the same measurement method in Lab 2. The terminal saves responses and traces under `state/baseline.json`.

    ```bash
    <copy>python -m advanced_track.lab1 baseline</copy>
    ```

4. Verify the same model served all three completed requests.

Continue to [Lab 2](../01-02-edit-routing-policy/edit-routing-policy.md).

## Acknowledgements

- The sample-app workflow is adapted from WMS 12107 by Julien Lehmann and Yanir Shahak, Oracle LiveLabs.
