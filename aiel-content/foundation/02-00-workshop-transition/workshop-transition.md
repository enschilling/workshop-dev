# Workshop 2: Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

## Introduction

Workshop 1 produced `AIEL_PUMP_LAPS` in your own Lakehouse schema. You also inspected the Asterion app’s built-in database agent. In Workshop 2, you use AIDP’s visual builder to turn that prepared data into a callable agent. Its SQL tool reads your exact view through the external catalog. Its document tool uses a 26ai-backed knowledge base to retrieve engineering passages. Your flow combines those results with simulation and requirements rows. [AIDP agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

Estimated Time: 3 minutes during the scheduled break, outside the 75 minutes of Workshop 2.

### Objectives

- Locate the catalog, schema, and view that your agent will query.
- Check that you can resume in the same Sandbox and Workbench workspace.

### Prerequisites

Complete Workshop 1. Keep the catalog, learner schema, view name, and any telemetry recovery notes available in your private workspace. Use the same Sandbox reservation and learner identity.

## Task 1: Confirm the saved view

1. Reopen your private `checkpoint.json`. Match `learner_id` to your assignment, `case_id` to `ASTERION-R1` and `completed` to the saved `F1` step. Confirm `foundation.schema` is the owner you verified and `foundation.view` is `AIEL_PUMP_LAPS`. If the file is missing, use your private notes and [repeat the save step](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-6-find-your-view-in-aidp). If it belongs to someone else, stop and ask for your own workspace.
2. Return to the Workbench tab from Workshop 1 and confirm that your assigned workspace is selected. If you closed it, use the [illustrated Workbench sign-in and catalog steps](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-6-find-your-view-in-aidp) to reopen it from the same Sandbox.
3. Open **Data → Master catalog**. Select the external catalog from your notes and the schema from the file. Click **Tables** and find `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS`.
4. If the view is missing, ask the facilitator to refresh the catalog. If the view was never created, return to [Workshop 1’s view creation step](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-3-save-and-check-your-telemetry-view). Carry forward any recovery notes.

## Task 2: Open the agent lab

Keep the catalog name and the owner’s result `01 | 46 | 138 | 125 | 13` beside your checkpoint. The catalog listing confirms discovery. To verify read access, continue to [Workshop 2 Lab 1](../02-01-build-agent-flow/build-agent-flow.md) and test the lap with your own flow.

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
