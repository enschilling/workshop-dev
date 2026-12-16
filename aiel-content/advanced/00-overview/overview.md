# AI Builders Advanced

## Introduction

Welcome to AI Experience Live. We’re glad you’re here. Oracle brings AI Experience to cities around the world so builders can try the technology hands-on and compare approaches with other teams. Today, we’ll work through one case together: an engineering review for Asterion Racing. [Oracle AI Experience](https://www.oracle.com/artificial-intelligence/ai-experience/) · [Oracle AI Experience in Europe](https://www.oracle.com/europe/artificial-intelligence/ai-experience/)

Asterion Racing needs to explain an overheated fuel pump, recommend a design for sourcing, and verify which checks each kit requires. Across two workshops, you will measure how model routing affects the review, then build a Python agent that can retrieve evidence and reopen the decision in a fresh session.

Use one assigned Sandbox throughout the day. Carry the tested LiteLLM tool-route evidence from Workshop 1 into the Python agent exercise in Workshop 2.

Estimated Time: 5 minutes for the overview and access check during the welcome. Each workshop runs 75 minutes.

### Objectives

- Identify what both workshops produce and what to bring to Tech Trek.
- Open the assigned Sandbox and locate the learner app and Python workspace.

### Prerequisites

Basic Python and terminal familiarity. Have your assigned LiveLabs Sandbox details ready.

## One engineering case, two ways to build

Imagine two engineering teams reviewing the same Asterion case. The Foundation team prepares telemetry in Oracle Autonomous AI Lakehouse and ships an AIDP visual flow that combines SQL, document retrieval, and an ontology. Your team works on the hosted app and then builds an agent in Python. Both teams use the same simulation, report, specification, and test-plan identifiers so you can compare their decisions and citations. [AIDP agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

In Workshop 1, OCI Generative AI gives the hosted review app managed PDF ingestion and search. Its structured semantic store describes the governed simulation view for natural-language-to-SQL, and Oracle AI Database supplies the rows. With the evidence path fixed, you can measure how LiteLLM’s model selection affects quality, latency, and cost. [OCI Generative AI vector stores](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-vector-store.htm)

In Workshop 2, the Python team owns the evidence queries and the review state. The agent uses Oracle AI Database 26ai for document vectors, simulation SQL, and durable decision memory. The LiteLLM route still provides OCI model inference. When the agent reopens a review, memory supplies the selected design and the current test plan supplies the required checks. [Oracle AI Database 26ai feature highlights](https://docs.oracle.com/en/database/oracle/oracle-database/26/nfcoa/intro_feature_highlights.html)

## Today's agenda

| Event | What you will do |
| --- | --- |
| Welcome and Sandbox access | Open the assigned reservation and locate the reference app, learner app, and Python workspace. |
| Workshop 1 · 75 minutes | **Optimize AI Inference Cost and Performance with LiteLLM on OCI.** Verify the Terraform-provisioned report store, create the structured semantic store, and launch the Asterion app. Compare three LiteLLM configurations for quality, latency, and estimated cost. Verify the tool route for the next workshop. |
| Break and workshop transition | Keep the reservation and workspace open. Use the [Workshop 2 divider](../02-00-workshop-transition/workshop-transition.md) to check the saved route before you resume. |
| Workshop 2 · 75 minutes | **Build AI Agents in Python with Oracle AI Database for RAG and Memory.** Use Oracle AI Database 26ai vector search and a SQL tool to ground a decision. Compare recall on and off, then reopen the saved review and verify the current plan. |
| Tech Trek | Bring your tested route and authenticated Asterion review from the workshops. Follow the facilitator's instructions for the event. |
| End-of-day recap | Compare what the route, retrieved evidence, and memory each contributed. Check the work you will take away. |

Follow the event agenda for local start times and breaks.

## Get started

1. Open **View Login Info** for your assigned LiveLabs Sandbox. If you need help accessing it, follow the [LiveLabs sign-in guide](https://livelabs.oracle.com/cdn/common/labs/cloud-login/cloud-login-livelabs2.md).
2. Locate the **Finished reference app**, **LiteLLM UI**, **Launch configuration**, and **Python workspace**. Use the provisioned Python environment for both workshops.
3. Start [Workshop 1 Lab 1](../01-01-benchmark-inference/benchmark-inference.md).

## Acknowledgements

The track adapts the sample-app and model comparison exercises from [WMS 12107, The Economics of AI: Why Model Routing Matters](https://oracle-livelabs.github.io/oci/oci-model-optimize-enterprise-ai/workshops/sandbox/index.html).
