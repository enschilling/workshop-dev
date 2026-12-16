# AI Builders Foundation

## Introduction

Welcome to AI Experience Live. We’re glad you’re here. Oracle brings AI Experience to cities around the world so builders can try the technology hands-on and compare approaches with other teams. Today, we’ll work through one case together: an engineering review for Asterion Racing. [Oracle AI Experience](https://www.oracle.com/artificial-intelligence/ai-experience/) · [Oracle AI Experience in Europe](https://www.oracle.com/europe/artificial-intelligence/ai-experience/)

Asterion Racing needs to investigate an overheated fuel pump and decide which design to source. In Workshop 1, you turn Iceberg telemetry into a SQL view and compare design evidence. In Workshop 2, you build an agent that queries that exact view, explains the sourcing decision, and cites the current test plan.

Use one assigned Sandbox throughout the day. The Lakehouse view you create in Workshop 1 stays in your schema for Workshop 2.

Estimated Time: 5 minutes for the overview and access check during the welcome. Each workshop runs 75 minutes.

### Objectives

- Identify what you will build in each workshop and what you will carry into Tech Trek.
- Open the assigned Sandbox and locate the Lakehouse, Workbench, and your private workspace.

### Prerequisites

Basic SQL familiarity. Have your assigned LiveLabs Sandbox details ready.

## One engineering case across the builder tracks

In Foundation, you start with Oracle Autonomous AI Lakehouse, where you prepare the telemetry and save a queryable view. Then you use Oracle AI Data Platform (AIDP) to build a visual agent flow. Its SQL tool reads your exact Lakehouse view through the external catalog, and its document tool uses an AIDP knowledge base backed by 26ai Vector Search. The flow ties the lap, simulation comparison, and current test plan together. [AIDP agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

The Advanced team works with the same Asterion evidence. They run a hosted review app to measure model routing and then build a Python agent that controls evidence retrieval and durable review state directly. Both teams can explain why Design B advances for sourcing and point to the current test plan for the required checks.

## Today's agenda

| Event | What you will do |
| --- | --- |
| Welcome and Sandbox access | Open the assigned reservation and locate the Lakehouse and Oracle AI Data Platform (AIDP) Workbench. |
| Workshop 1 · 75 minutes | **Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse.** Preview the finished agent, transform Iceberg telemetry, save `AIEL_PUMP_LAPS` in your schema, and use SQL and report evidence to recommend a design. |
| Break and workshop transition | Keep the same reservation. Use the [Workshop 2 divider](../02-00-workshop-transition/workshop-transition.md) to confirm your view is visible in AIDP. |
| Workshop 2 · 75 minutes | **Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform.** Build a four-tool flow, trace its evidence, and compare the prepared ontology and Deep Insights results against SQL. Deploy the flow, reopen it, and verify the saved endpoint. |
| Tech Trek | Bring the editable flow link and the deployed endpoint you verified. Follow the facilitator's event instructions. |
| End-of-day recap | Review the lap, sourcing decision, and test-plan evidence, and confirm what you saved. |

Follow the event agenda for local start times and breaks.

## Get started

1. Open **View Login Info** for your assigned LiveLabs Sandbox. If you need help accessing it, follow the [LiveLabs sign-in guide](https://livelabs.oracle.com/cdn/common/labs/cloud-login/cloud-login-livelabs2.md).
2. Confirm you can open the Lakehouse and locate your assigned database login, Workbench workspace, and private workspace.
3. Start [Workshop 1 Lab 1](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
