# AI Builders Foundation

## Introduction

Welcome to AI Experience Live. We’re glad you’re here. Oracle brings AI Experience to cities around the world so builders can try the technology hands-on and compare approaches with other teams. Today, we’ll work through one case together: an engineering review for Asterion Racing. [Oracle AI Experience](https://www.oracle.com/artificial-intelligence/ai-experience/) · [Oracle AI Experience in Europe](https://www.oracle.com/europe/artificial-intelligence/ai-experience/)

Both Asterion Racing cars reduced power. Engineering has one week to respond. You’ll use the Asterion Racing app to investigate the fuel-pump evidence, recommend a design for sourcing and identify the checks required before release. Finally, you’ll check which results the crew has actually recorded.

Use one assigned Sandbox throughout the day. The Lakehouse view you create in Workshop 1 stays in your schema for Workshop 2.

Estimated Time: 5 minutes for the overview and access check during the welcome. The three 75-minute workshops total 225 minutes, including the closing activity. Allow 230 minutes with the welcome, plus event breaks.

### Objectives

- Identify what you will build in each workshop and what you will carry into Tech Trek.
- Open the assigned Sandbox and locate the Lakehouse, Workbench, and your private workspace.

### Prerequisites

Basic SQL familiarity. Have your assigned LiveLabs Sandbox details ready.

## One engineering case across the builder tracks

In Foundation, the Asterion Racing app takes you from the race dashboard to Oracle Autonomous AI Lakehouse. You prepare the telemetry and save a queryable view. Then you use Oracle AI Data Platform (AIDP) to build a visual agent flow. Its SQL tool reads your exact Lakehouse view through the external catalog, and its document tool uses an AIDP knowledge base backed by 26ai Vector Search. The flow ties the lap, simulation comparison, and current test plan together. [AIDP agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

Both tracks use case `ASTERION-R1`, the supplied observation for car `01` on lap 46, the same three simulations and the same engineering documents. Foundation adds eight synthetic laps to test the data transformation. The Advanced team builds a Python agent that saves an engineering review, then uses LiteLLM to measure model routing in its own app. You can compare sourcing decisions and plan citations across tracks. Stay in your assigned Foundation app and Sandbox.

## Today's agenda

| Event | What you will do |
| --- | --- |
| Welcome and Sandbox access | Open Asterion Racing and locate the Lakehouse, AIDP Workbench and private Python workspace. |
| Workshop 1 · 75 minutes | **Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse.** Preview the finished agent, open the Asterion dashboard, transform Iceberg telemetry, save `AIEL_PUMP_LAPS` in your schema, and use SQL and report evidence to recommend a design. |
| Break and workshop transition | Keep the same reservation. Use the [Workshop 2 divider](../02-00-workshop-transition/workshop-transition.md) to confirm your view is visible in AIDP. |
| Workshop 2 · 75 minutes | **Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform.** Build a four-tool flow, trace its evidence, and compare the prepared ontology and Deep Insights results against SQL. Deploy the flow, reopen it, and verify the saved endpoint. |
| Workshop 3 · Tech Trek · 75 minutes | **Extend Your AI Solution with Enterprise Data and OpenAI.** Choose a Lakehouse view or a read-only AIDP tool. Verify missing and failed checks and test a late result. [Enter the guided challenge](../03-00-workshop-transition/workshop-transition.md). |
| End-of-day recap · included in Workshop 3 | Review the evidence from all three workshops and confirm what you saved. |

Follow the event agenda for local start times and breaks.

## Get started

1. Open **View Login Info** for your assigned LiveLabs Sandbox. If you need help accessing it, follow the [LiveLabs sign-in guide](https://livelabs.oracle.com/cdn/common/labs/cloud-login/cloud-login-livelabs2.md).
2. Under the Asterion Racing entry, click **Open Link**. Check that you can see **AI Lakehouse Workflow** and **Open Operations Dashboard**. Keep the app open. Leave the reservation active through the end of the day.
3. Return to **View Login Info**. Locate the assigned OCI region, compartment, Lakehouse database, database login, learner schema and Workbench workspace. Find the external catalog name and the assigned AI profiles in your reservation details or facilitator instructions.
4. Open the assigned private Python workspace. Locate the facilitator-provided `handoff.py`, your learner ID and the private path for `checkpoint.json`. You’ll use the same file to save your view in Workshop 1 and your flow and endpoint in Workshop 2.

## Check your work

You can open Asterion Racing, identify your assigned schema and find your private workspace. Start the [Workshop 1 introduction and finished-agent preview](../01-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- AI Experience Live workshop team, Oracle LiveLabs and the Asterion Racing LiveStack contributors.
