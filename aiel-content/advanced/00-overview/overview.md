# AI Builders Advanced — Overview and Highlights

## Introduction

Welcome to AI Experience Live. We’re glad you’re here. Oracle brings AI Experience to cities around the world so builders can try the technology hands-on and compare approaches with other teams. Today, we’ll work through one case together: an engineering review for Asterion Racing. [Oracle AI Experience](https://www.oracle.com/artificial-intelligence/ai-experience/) · [Oracle AI Experience in Europe](https://www.oracle.com/europe/artificial-intelligence/ai-experience/)

Both Asterion Racing cars reduced power. Engineering has one week to respond. Start with the [Asterion case briefing](briefing/index.html). Which fuel-pump design should the team source, and what must the crew check before release?

You’ll build a Python agent to save an engineering review, measure how routing affects its answers and cost, then use OpenAI coding assistance to help the next engineer verify the review.

Use one assigned Sandbox throughout the day. Keep your app link, saved review link, and LiteLLM trace IDs.

Estimated Time: 5 minutes for the overview and access check during the welcome. The three 75-minute workshops total 225 minutes, including the five-minute closing activity. Allow 230 minutes with this welcome, plus event breaks.

### Objectives

- Trace the saved decision from the Python agent to a routing comparison and a tested change to the review.
- Open the assigned Sandbox and locate the learner app and Python workspace.

### Prerequisites

This track is for developers, engineers and data scientists comfortable with Python and a terminal. You will edit a small JavaScript function in Tech Trek. Have your assigned LiveLabs Sandbox details ready.

## One engineering case, two ways to build

A colleague in Foundation prepares a telemetry view in Oracle Autonomous AI Lakehouse, builds a visual agent in Oracle AI Data Platform (AIDP) and checks which test results the crew recorded. In Advanced, you use a separate app with the same observed lap, simulations and engineering documents. Your Sandbox already has the case data. You can start here without completing Foundation. [AIDP agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

**Workshop 1 begins at the engineering desk.** A colleague asks which design to source. The OCI Generative AI project gives the app managed search over published engineering PDFs. The structured store turns a question into SQL for a governed view. The app validates the SQL and calls a bounded database tool. Oracle AI Database 26ai supplies the simulation rows. Find the sourcing rule in SPEC-B and the measurements in SIM-A, SIM-B and SIM-C. [OCI Generative AI vector stores](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-vector-store.htm)

**Now build the agent that owns the review.** The agent needs to remember a learner's decision and check the plan in force when the review is reopened. Python queries the same simulation rows directly and searches vectors in 26ai with learner, case and version filters. The managed index and the database vectors come from the same published PDFs. They have separate ingestion steps. Memory supplies the chosen design. The graph connects the design to its bracket and test plan. Only the current plan supplies the required inspections. [Oracle AI Database 26ai feature highlights](https://docs.oracle.com/en/database/oracle/oracle-database/26/nfcoa/intro_feature_highlights.html)

**Workshop 2 returns to the engineering desk.** Keep the chart, managed evidence sources and three questions fixed. Change only the LiteLLM policy for text requests. Check the serving deployment and the quality of each answer. The vision and agent tool routes stay fixed. Both workshops use on-demand OCI Generative AI through the gateway. Finish by reopening your saved review with the agent.

## Today's agenda

| Event | What you will do |
| --- | --- |
| Welcome and Sandbox access | Open your reservation and locate the finished app, Python workspace, and LiteLLM UI. |
| Workshop 1 · 75 minutes | **Build AI Agents in Python with Oracle AI Database for RAG and Memory.** Verify managed evidence, then build the agent journey with vector retrieval, SQL tools, a graph, and durable recall. Save your review. |
| Break and workshop transition | Keep your reservation open. Use the [Workshop 2 divider](../02-00-workshop-transition/workshop-transition.md). |
| Workshop 2 · 75 minutes | **Optimize AI Inference Cost and Performance with LiteLLM on OCI.** Compare three policies for the same app, verify fallback and the tool route, then reopen the live review. |
| Break and Tech Trek transition | Keep your saved review, route profile and tool trace. The [Tech Trek divider](../03-00-tech-trek/tech-trek.md) starts the final block. |
| Workshop 3 · 75 minutes | **Engineer Your AI Solution for Enterprise Deployment with OpenAI.** Choose source links or a missing-plan alert. Review the code, test the feature and compare inference calls. Finish with a partner demo and the End-of-Day Recap. |

Follow the event agenda for local start times and breaks. After trying the exercises, use the [Advanced evidence reference](files/asterion-evidence.pdf) to check your answers.

## Get started

1. Open **View Login Info** for your assigned LiveLabs Sandbox. If you need help accessing it, follow the [LiveLabs sign-in guide](https://livelabs.oracle.com/cdn/common/labs/cloud-login/cloud-login-livelabs2.md).
2. Locate the **Finished reference app**, **LiteLLM UI**, **Launch configuration**, and **Python workspace**. Use the same provisioned Python environment throughout. Locate the **Tech Trek workspace**, **Tech Trek preview** and event OpenAI coding access.
3. If you are joining only for the Guided Challenge, open the [Workshop 3 divider](../03-00-tech-trek/tech-trek.md) and follow the prepared entry.

## Check your work

You can open the assigned workspace and identify where to find your review and model traces. For the full track, start [Workshop 1 Lab 1](../01-01-verify-enterprise-evidence/verify-enterprise-evidence.md).

## Acknowledgements

The track adapts the sample-app and model comparison exercises from [WMS 12107, The Economics of AI: Why Model Routing Matters](https://oracle-livelabs.github.io/oci/oci-model-optimize-enterprise-ai/workshops/sandbox/index.html).

The agent journey and notebook adapt the WMS 12118 Zero to Hero Chat design and Python agent exercises.
