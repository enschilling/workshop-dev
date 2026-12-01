# Keep Shelves Stocked: Build an Intelligent Retail Supply Chain Assistant

## Introduction

Harbor Retail operates stores and a distribution center. Shipment SH-204 is delayed, and East could run out of SKU TRAIL-750. Your assistant must combine stock, demand, arrival dates and supplier policy to recommend an affordable bridge. You will inspect the evidence, watch model selection and measure its cost.

**Estimated Workshop Time:** 90 minutes, including five minutes for questions and recovery.

### Objectives

- Connect to your assigned VM and verify identity-based inference on the prepared deployment.
- Ground a recommendation using policy retrieval and read-only retail tools.
- Compare **Fixed capable baseline**, **Trained routing** and **NVIDIA Switchyard** through LiteLLM.
- Evaluate answer quality alongside latency, complete model cost and projected workload cost.
- Check model access restrictions and explain a feasible retail recommendation.

### Prerequisites

- Basic familiarity with HTTP, containers and command-line commands.
- Your assigned VM connection, application URL, login and prepared deployment bundle.
- A ready individual LiveLabs reservation, a browser and an SSH terminal on your computer.

No personal model-vendor API key is required. The gateway signs OCI calls with the VM's instance principal.

## Task 1: Explore the business problem

1. Follow the request path in the diagram: browser → backend → retail tools and LiteLLM → OCI Generative AI. Recorded model/tool events populate the dashboard.

    ![Retail assistant architecture](images/architecture.svg)

1. Consider the question that anchors the workshop:

    > Shipment SH-204 for SKU TRAIL-750 is delayed until day 6. Which stores risk stockouts, and can we bridge the gap for no more than $100 in incremental freight?

1. List the facts needed before answering: available quantities, daily demand, arrival dates, donor stock, supplier terms and freight. A confident response without those facts is incomplete.

## Task 2: Understand the three routing policies

| Policy | What selects the model? | What you investigate |
| --- | --- | --- |
| Fixed capable baseline | A fixed capable model | A consistent comparison point |
| Trained routing | A classifier trained on historical outcomes | Its actual choices and the quality/cost result |
| NVIDIA Switchyard | Recent tool/agent history | Whether tool results change the next model choice |

LiteLLM provides the common model interface. A routing decision determines model selection; it does not establish that the answer is correct or authorize a stock transfer.

All retail data is fictional. The app uses lexical policy retrieval and read-only shipment, inventory, demand and bridge-option tools. It recommends actions only.

## Task 3: Open your worksheet

1. Open **Learner Worksheet** in the navigation. Choose **Expand All Tasks** and copy the tables into your own notes. Use your copy throughout the six labs to record business facts, run IDs, routing decisions, quality and costs.

1. Label your evidence: **live observed** for your own requests, **supplied example** for screenshots/recordings, **synthetic** for teaching data and **projection** for estimated future workload cost. Mark any unfinished checkpoint **incomplete**. Screenshot values will differ from your runs.

## Completion checkpoint

Explain where OCI signing occurs and why the browser does not need a user OCI API key. Identify the evidence needed for the stockout question, then continue to Lab 1.
