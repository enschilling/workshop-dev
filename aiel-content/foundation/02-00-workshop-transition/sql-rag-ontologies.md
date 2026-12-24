# Workshop 2 · SQL, RAG, and Ontologies

## Introduction

The crew chief wants to know why Design B should advance and whether a mechanic can fit a kit today. In Workshop 1, you checked the evidence as the owner of a Lakehouse view. Now you will give an agent in Oracle AI Data Platform (AIDP) a way to read the same measurements. You will check its reasoning against the documents and a map of the engineering requirements.

Estimated Time: 3 minutes

Complete this transition during the scheduled break. It falls outside the 75 minutes of Workshop 2.

### Objectives

- Match the saved learner, schema and view to your assigned Workbench workspace.
- Locate the three data sources and prepare a known lap result for the first agent test.

### Prerequisites

Keep your LiveLabs Sandbox and private Python workspace open. Bring your assigned external catalog name, saved owner, view and lap result from [Workshop 1 Lab 3](../01-03-recommend-design/recommend-design.md). If you joined here, ask the facilitator for your assigned prepared view, its owner, the external catalog and your own checkpoint. Record which data came prepared.

## Task 1: Confirm the saved view

The private checkpoint tells you *which* object the agent should read. A table with the same name in another schema can hold different data.

1. Open `checkpoint.json` in your private workspace editor. Check that `learner_id` matches your assignment, `case_id` is `ASTERION-R1` and `completed` includes `F1`.
2. Under `foundation`, compare `schema` with the owner you verified and confirm `view` is `AIEL_PUMP_LAPS`. Keep the script and checkpoint paths in your private notes. You will use them again when you deploy.
3. Open the assigned **Workbench** link from **View Login Info**. Select your workspace, then **Data → Master catalog**. If you need the Console route, use the [navigation help](#open-workbench-from-the-console) below.

    ![Master catalog and workspace selector](../01-01-prepare-lakehouse-data/images/aidp-master-catalog-navigation.png)

4. Open the **External catalog** connected to your Lakehouse. Under **Schemas**, choose the owner from the checkpoint, then **Tables**. The Iceberg catalog from Workshop 1 served the source data. This external database catalog lets an AIDP reader query the saved view.

    ![Tables on the selected schema](../01-01-prepare-lakehouse-data/images/aidp-schema-tables.png)

5. Locate `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS`. Record the catalog and owner in the breadcrumb alongside your expected row. Keep this page open for Lab 1.

### Open Workbench from the Console

Use this route only if you have no direct Workbench link. If you already found all three objects, continue to the expected result below.

1. Open the OCI Console from **View Login Info**. Check the **Region** in the header. Open the navigation menu and select **Analytics & AI → AI Data Platform**. Two entries can have similar names. Look for the **AI Data Platform instances** heading. If you see **Analytics Instances**, return to the menu and choose the other entry.

    ![OCI Analytics and AI menu with AI Data Platform Workbench highlighted](../01-01-prepare-lakehouse-data/images/oci-ai-data-platform-menu.png)

2. On the AI Data Platform list page, open the **Compartment** selector under **List scope** or in the list filters. Select the compartment from your LiveLabs reservation.

    ![Compartment selector under List scope on the AI Data Platform list page](../01-01-prepare-lakehouse-data/images/aidp-compartment-filter.png)

3. Find the assigned platform by name and confirm **Active**. Open the row’s **Actions → View Details**. Click **Go To**. Keep the Console tab open. If Workbench opens a separate Oracle Cloud Sign In tab, complete sign-in with the same account and return to Workbench.
4. Select the assigned workspace, then **Data → Master catalog**. Complete steps 4 and 5 above.

**Expected result:** The checkpoint and catalog point to the same owner. You can locate all three objects. The first agent query will establish whether the catalog reader has access.

**If needed:** If the file belongs to someone else, close it and request your own workspace. For a missing file, use your verified notes to [save F1](../01-03-recommend-design/recommend-design.md#task-3-save-your-workshop-2-handoff). If the view exists in SQL Worksheet but is missing from Workbench, ask the facilitator to refresh the external catalog. If you never created it, return to [save your telemetry view](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view).

## Task 2: Prepare a comparison

Check the owner’s result now so you can detect a wrong schema or filter in the agent’s response.

1. In your private notes, record the owner’s result for case `ASTERION-R1`, car `01`, lap `46`. The reference row is `01 | 46 | 138 | 125 | 13` for car, lap, pump temperature, limit and excess in °C. Mark whether you used the full nine laps or the one-row recovery view.
2. Leave room beside the owner’s result for the agent tool’s result. Locate your assigned AI Compute, model choices and engineering knowledge base in the reservation instructions.

**Expected result:** You have a known measurement to test independently. The next 75 minutes include 35 minutes to build the flow, 25 to challenge its answers and 15 to deploy and reopen it.

**If needed:** Ask the facilitator for any missing assignment before selecting compute or a knowledge base.

## Completion check

Point to the external catalog, your own schema and the lap row you expect the first tool to return. Keep Workbench open.

[Next: Workshop 2 · Lab 1: Build the Agent Flow](../02-01-build-agent-flow/build-agent-flow.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs.
