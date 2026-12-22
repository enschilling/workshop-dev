# Workshop 1 · Lab 3: Investigate Engineering Evidence and Recommend a Design

## Introduction

The pump exceeded its limit. What does the engineering report establish, and which design should the team source? Check the evidence behind the Asterion app’s answers, then prepare your view for the agent you’ll build in Workshop 2.

Estimated Time: 35 minutes

### Objectives

- Match the supplied observation to an engineering passage.
- Use Select AI and simulation IDs to justify a sourcing recommendation.
- Verify the revised part and required checks against the current test plan.
- Save your schema and view and locate them in the AIDP external catalog.

### Prerequisites

Keep your [Lab 2 view](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view), worksheet and Asterion app open. Use the assigned Select AI profile, private Python workspace, checkpoint writer and AIDP Workbench in the same reservation. Bring any recovery notes.

## Task 1: Find the report evidence

Allow eight minutes. A SQL row identifies what the sensor recorded. Compare it with the report so your recommendation distinguishes an observation from a proposed cause.

1. Return to Asterion and choose **Serve AI → Engineering evidence**. The self-contained app searches a local summary of the supplied report by keyword. You’ll test retrieval over the full PDFs in Workshop 2.
2. In **Search engineering evidence**, enter this phrase.

    ```text
    <copy>Fuel-pump temperature, pressure and flow at lap 46</copy>
    ```

3. Under **Matching engineering passages**, expand **ENG-RPT-01**. Cross-check the summary against the [engineering report](../02-02-validate-evidence/files/ENG-RPT-01.pdf).
4. Match the passage to the supplied row. Check **138 °C**, **125 °C**, **3.2 bar** and **74 L/h**. In your private notes, record the report ID and one observation that needs investigation. What additional physical evidence would establish a mechanical cause?
5. Write one sentence the report supports. For example, “On lap 46, the pump on car 01 reached 138 °C against its 125 °C limit, with pressure at 3.2 bar and flow at 74 L/h.” Check whether the report identifies a mechanical cause before making a stronger claim.

**Expected result:** Your note names `ENG-RPT-01` and matches the supplied observation. You can explain why measurements occurring together leave the cause open.

**If needed:** If the search is unavailable or still returns no matching passages, open the [prepared report](../02-02-validate-evidence/files/ENG-RPT-01.pdf). Record that you used the PDF and keep the search check pending.

## Task 2: Compare the simulated designs

Allow 17 minutes, including five with the database agent. First decide which simulated design qualifies for sourcing. Then check which part and inspections the decision requires. Those questions draw on different records.

### Compare three simulations with Select AI

1. In Asterion, choose **Serve AI → Ask Your Data**. Check that the assigned **Oracle AI profile** shows **Enabled**. The app uses `AIEL_PROFILE` for the simulations. Click the suggested question beginning **Using AIEL_SIMS**. Confirm the **Question** box asks for all three designs, their peak percentages, added masses and source IDs.
2. In **Action**, select **Run SQL** and click **Submit question**. When the response arrives, scroll to **Generated SQL**. Find `AIEL_SIMS`, the comparison to 100 and the ordering by added mass. Here, 100 means **100% of the pump limit**. A value of exactly 100 qualifies. A design at 112% exceeds the limit even if it adds no mass.
3. In **Query results**, look for all three source IDs. If the query removes the over-limit design or returns coolant temperatures, replace the question below the suggestions with this request and submit again.

    ```text
    <copy>Show every row in AIEL_SIMS with design, peak_pct, added_kg and source_id. Use CASE to label peak_pct <= 100 as eligible. Sort eligible designs first, then by added_kg ascending and design. Keep the over-limit row visible.</copy>
    ```

4. Compare the returned values with this table. If the profile is unavailable or the SQL still differs, run the [reviewed comparison](../01-01-prepare-lakehouse-data/sql-reference.md#verify-the-engineering-evidence) in SQL Worksheet. Record that you used supplied SQL.

    | Source | Peak as % of limit | Added mass | Eligible? |
    | --- | ---: | ---: | --- |
    | SIM-A | 112% | 0 kg | No |
    | SIM-B | 96% | 0.4 kg | Yes |
    | SIM-C | 94% | 1.1 kg | Yes |

5. Check your choice before opening the specification. Exclude designs above 100%, then rank the remaining choices by added mass. Write the two qualifying masses and calculate the difference in kilograms.
6. Open [SPEC-B](../02-02-validate-evidence/files/SPEC-B.pdf). Find the selection rule and `EC-204`. Explain to a partner why A is excluded and why B advances even though C runs cooler. Both B and C qualify, and B adds **0.7 kg less**. Record the three simulation IDs and B’s sourcing approval.

### Inspect the Asterion database agent

7. In Asterion, select **Serve AI → Racing Operations Agents**. Verify **Oracle database agent team → Foundation requirements** and check that `AIEL_FOUNDATION_TEAM` shows **Enabled**.
8. Read the question about the revised bracket and physical checks, then click **Run operations team**. Wait for the database agent to query the requirements and record its tool call.
9. Below **Response**, find **Registered tool calls**. Locate `AIEL_FOUNDATION_REQUIREMENTS` and read the **Evidence** column. Compare the part with SPEC-B and the checks with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf).
10. Verify that the revised mounting bracket is `BRACKET-B`. Each completed kit requires **mounting inspection** and **leak test**. These are requirements. Only a recorded result can show that a test passed, and engineering authorizes release.
11. Add a sourcing recommendation to your note. Include the rejected option and reason, the mass advantage of your choice, the approval reference, the revised part and the two checks still needed. Ask a partner what they would need to see before fitting a specific kit.

**Expected result:** Your recommendation cites `SIM-A`, `SIM-B` and `SIM-C`. It links Design B’s sourcing approval to `EC-204` in `SPEC-B` and its physical checks to `TP-B-01`. An inspection requirement alone leaves kit readiness unknown.

**If needed:** If the team is unavailable or its trace is missing, use the [requirements query](../01-01-prepare-lakehouse-data/sql-reference.md#check-the-requirements). Mark the live call unverified. If the SQL and the plan disagree, keep both references and ask the facilitator to check their versions before relying on the answer.

## Task 3: Find your view in AIDP

Allow ten minutes. Record the exact view your next agent should read. The checkpoint stores its identity. The catalog lets you find it. You’ll test the catalog reader’s access separately in Workshop 2.

### Save your Workshop 1 checkpoint

1. Return to SQL Worksheet. Replace the previous SQL with this block and click **Run Script** as the assigned user. Copy the **view owner** and the lap result into your private notes. Expect one owned view and one reading, `01 | 46 | 138 | 125 | 13`.

    ```sql
    <copy>SELECT USER AS view_owner, view_name
    FROM user_views WHERE view_name = 'AIEL_PUMP_LAPS';

    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM aiel_pump_laps
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

2. Confirm that both queries returned exactly one row before saving. Open the reservation’s private Python workspace. If `checkpoint.json` already exists, verify it belongs to your learner ID and case before proceeding. If the file already contains the correct `F1` entry, skip the write and check it in step 4.
3. In the private workspace, open a terminal. Copy the command into a private scratch note first. Replace `HANDOFF_SCRIPT_PATH` with the assigned path to `handoff.py`, `PRIVATE_CHECKPOINT_PATH` with your full path to `checkpoint.json`, `LEARNER_ID` with the ID from your assignment and `VIEW_OWNER` with the exact schema from step 1. Keep the quotes, `F1` and the view name unchanged. Run the completed command once.

    ```bash
    <copy>python "HANDOFF_SCRIPT_PATH" "PRIVATE_CHECKPOINT_PATH" "LEARNER_ID" F1 "schema=VIEW_OWNER" view=AIEL_PUMP_LAPS</copy>
    ```

4. For a new save, look for **Saved F1**. Open the saved file in your workspace editor. Match `learner_id` to your assignment and `case_id` to `ASTERION-R1`. Check that `completed` includes `F1` and that `foundation.schema` and `foundation.view` match your owner and view. Keep passwords, tokens and keys out of this file.

### Locate the view in Workbench

5. Return to **View Login Info** and locate your assigned Workbench, workspace and external catalog. The Iceberg catalog used to load the source and the AIDP external database catalog have different roles. Select the latter for your agent.
6. Open the OCI Console from **View Login Info**. Check the **Region** in the header. Open the navigation menu and select **Analytics & AI → AI Data Platform**. Two entries can have similar names. Look for the **AI Data Platform instances** heading. If you see **Analytics Instances**, return to the menu and choose the other entry. A direct Workbench link takes you to step 9.

    ![OCI Analytics and AI menu with AI Data Platform Workbench highlighted](../01-01-prepare-lakehouse-data/images/oci-ai-data-platform-menu.png)

7. On the AI Data Platform list page, open the **Compartment** selector under **List scope** or in the list filters. Select the compartment from your LiveLabs reservation.

    ![Compartment selector under List scope on the AI Data Platform list page](../01-01-prepare-lakehouse-data/images/aidp-compartment-filter.png)

8. Find the assigned platform by name and confirm **Active**. Open the row’s **Actions → View Details**. Click **Go To**. Keep the Console tab open. If Workbench opens a separate Oracle Cloud Sign In tab, complete sign-in with the same account and return to Workbench.
9. In the left pane, click **Select workspace** and choose the workspace from **View Login Info**. Verify its name. Select **Data → Master catalog**. If you are inside another submenu, click **Back to main navigation** first.

    ![Workbench left navigation showing Master catalog and the workspace selector](../01-01-prepare-lakehouse-data/images/aidp-master-catalog-navigation.png)

10. Select your **External catalog → Schemas → saved schema → Tables**. Workbench lists the telemetry view under **Tables** alongside the source tables. Check the schema in the breadcrumb before comparing names.

    ![Tables link on the Workbench schema page](../01-01-prepare-lakehouse-data/images/aidp-schema-tables.png)

11. In **Tables**, find `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS` and confirm the catalog and schema in the breadcrumb. Record the catalog name next to the saved schema, view and row from step 1. See [Oracle AIDP external catalog navigation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html).

**Expected result:** The checkpoint identifies `F1` and your view. The Workbench breadcrumb shows the assigned external catalog and that same schema. Your notes include the owner’s lap-46 result to compare with `get_pump_lap`.

**If needed:** If the writer is missing, the checkpoint belongs to another learner or any values differ, stop the save. Keep the verified values in private notes and ask the facilitator to restore your own file before Workshop 2. If the view is absent from the catalog, recheck the owner in step 1. For a missing owner result, revisit [Lab 2](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view). If the owner query succeeds, ask the facilitator to refresh the catalog, then reopen the same schema.

## Completion check

Explain why B advances for sourcing and name the two checks still required on each completed kit. Point to the simulation rows and the plan that support your answer.

Keep the Workbench tab open and retain your case, catalog, schema, view, checkpoint path and recovery notes. Explain which checks you completed as owner, which objects you located in Workbench and which reader check still depends on the first SQL tool in Workshop 2.

[Next: Workshop 2 · SQL, RAG, and Ontologies](../02-00-workshop-transition/sql-rag-ontologies.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
