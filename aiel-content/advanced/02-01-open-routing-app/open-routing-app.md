# Workshop 2 Lab 1 — Open Asterion and Measure the Baseline

## Introduction

In **Optimize AI Inference Cost and Performance with LiteLLM on OCI**, you change model deployment policy for requests from the same Asterion app. The managed PDF and governed SQL paths remain fixed during the routing experiment.

Estimated Time: 15 minutes.

### Objectives

- Complete a fixed-model baseline for the three prepared Asterion cases.

### Prerequisites

Your launched Asterion app and access to your reservation LiteLLM UI and Logs.

## Task 1: Explore the finished routing view

1. Spend five minutes with the facilitator’s **Finished reference app** in a session that has activated **Memory**. Select **Model routing** and run the chart and sourcing prompts. Inspect **Evidence** and **Execution trace**.
2. Return to your original Asterion tab from Workshop 1. If you paused at **Session**, finish that run and click **Activate Memory** in stage 7. Select **Model routing**. Keep the same app, Enterprise AI project, semantic store, and unstructured vector store for the rest of the workshop.

![Fuel pump temperature at lap 46, with the 125 °C limit](images/pump-lap-46.png)

## Task 2: Record a fixed-model baseline

1. In LiteLLM **Model Management**, check that the capable deployment's `order` is 1 and the efficient deployment's is 2 in `asterion-text`. Keep `asterion-vision` and `oci-review-tools` on their fixed deployments.
2. Label this run **Fixed baseline**. Send **Pump chart**, **Design B mass lookup**, and **Sourcing recommendation**. Open **Execution trace** for each answer. In **Logs**, match its gateway call ID and deployment ID to the upstream OCI model.
3. Verify both text cases used the capable deployment. Record the answer, app latency, and estimated inference cost or mark the estimate unavailable. Record whether a request was retried. Repeat the baseline after recovery if the primary was unavailable.

## Check your work

Both text requests resolve to the capable deployment and the chart uses the vision deployment.

Continue to [Lab 2](../02-02-compare-routing/compare-routing.md).

## Acknowledgements

This lab adapts WMS 12107 reference app and inference benchmark.
