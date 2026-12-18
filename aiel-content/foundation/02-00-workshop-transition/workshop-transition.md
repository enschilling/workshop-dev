# Workshop 2: Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

## Introduction

Workshop 1 produced `AIEL_PUMP_LAPS` in your own Lakehouse schema. In Workshop 2, you use AIDP’s visual builder to turn that prepared data into a callable agent. Its SQL tool reads your exact view through the external catalog. Its document tool uses a 26ai-backed knowledge base to retrieve engineering passages. Your flow combines those results with simulation and requirements rows. [AIDP agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

Estimated Time: 3 minutes during the workshop transition.

### Objectives

- Locate the catalog, schema, and view that your agent will query.
- Check that you can resume in the same Sandbox and Workbench workspace.

### Prerequisites

Complete Workshop 1. Keep the catalog, learner schema, view name, and any telemetry recovery notes available in your private workspace. Use the same Sandbox reservation and learner identity.

## Task 1: Confirm the saved view

1. Return to the Workbench tab from Workshop 1 and confirm that your assigned workspace is selected. If you closed it, use the [illustrated Workbench sign-in and catalog steps](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-6-find-your-view-in-aidp) to reopen it from the same Sandbox.
2. Open **Master catalog**. Select the external catalog and schema you recorded, then click **Tables** and find `AIEL_PUMP_LAPS`.
3. If the view is missing, ask the facilitator to refresh the catalog. If the view was never created, return to [Workshop 1’s view creation step](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-3-save-and-check-your-telemetry-view). Carry forward any recovery notes.

## Task 2: Open the agent lab

When your view is visible, continue to [Workshop 2 Lab 1](../02-01-build-agent-flow/build-agent-flow.md) and test the lap with your own flow.

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
