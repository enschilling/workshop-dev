# Workshop 1 Lab 3: Investigate Engineering Evidence and Recommend a Design

## Introduction

The pump exceeded its limit. What does the engineering report establish, and which design should the team source? Check the evidence behind the Asterion app’s answers, then prepare your view for the agent you’ll build in Workshop 2.

Estimated Time: 35 minutes of Workshop 1.

### Objectives

- Match the supplied observation to an engineering passage.
- Use Select AI and simulation IDs to justify a sourcing recommendation.
- Verify the revised part and required checks against the current test plan.
- Save your schema and view and locate them in the AIDP external catalog.

### Prerequisites

Keep your [Lab 2 view](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view), worksheet and Asterion app open. Use the assigned Select AI profile, private Python workspace, checkpoint writer and AIDP Workbench in the same reservation. Bring any recovery notes.

## Task 1: Find the report evidence

**8 minutes**

1. Return to Asterion. Expand **Serve AI** and select **Semantic & Visual Discovery**. Under **Watched cooling designs**, select **Search Foundation engineering evidence**.
2. In **Semantic search**, enter the phrase below. Wait for the results to refresh.

    ```text
    <copy>Fuel-pump temperature, pressure and flow at lap 46</copy>
    ```

3. Scroll past the cooling-design table to **Matching engineering passages**. Click the section labeled **ENG-RPT-01**. If you see only the coolant report `ER-101`, verify the Foundation checkbox, clear the search and try again.
4. Match the passage to the supplied row. Check **138 °C**, **125 °C**, **3.2 bar** and **74 L/h**. In your private notes, record the report ID and one observation that needs investigation. What additional physical evidence would establish a mechanical cause?
5. If search is unavailable, open the [prepared report](../02-02-validate-evidence/files/ENG-RPT-01.pdf). Record that you used the PDF. Keep the report ID for the document tool in Workshop 2.

## Task 2: Compare the simulated designs

**17 minutes, including five minutes with the Asterion database agent**

### Compare three simulations with Select AI

1. In Asterion, choose **Serve AI → Ask Your Data**. Check that the assigned **Oracle AI profile** shows **Enabled**. Click the suggested question beginning **Using AIEL_SIMS**. Confirm the **Question** box asks for all three designs, their peak percentages, added masses and source IDs.
2. In **Action**, select **Run SQL** and click **Submit question**. When the response arrives, scroll to **Generated SQL**. Find the table name, the comparison to 100 and the ordering by added mass. Here, 100 means **100% of the pump limit**.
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

5. Open [SPEC-B](../02-02-validate-evidence/files/SPEC-B.pdf). Find the selection rule and `EC-204`. Explain to a partner why A is excluded and why B advances even though C runs cooler. Both B and C qualify, and B adds **0.7 kg less**. Record the three simulation IDs and B’s sourcing approval.

### Inspect the Asterion database agent

1. Choose **Serve AI → Racing Operations Agents**. In **Oracle database agent team**, change **Cooling operations** to **Foundation requirements**. Confirm `AIEL_FOUNDATION_TEAM` shows **Enabled**.
2. Click the suggested question about the revised bracket and physical checks. Read the question in the text box, then click **Run operations team**.
3. Below **Response**, find **Registered tool calls**. Locate `AIEL_FOUNDATION_REQUIREMENTS` and read the **Evidence** column. Compare the part with SPEC-B and the checks with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf).
4. Verify that the revised mounting bracket is `BRACKET-B`. Each completed kit requires **mounting inspection** and **leak test**. These are requirements. Only a recorded result can show that a test passed, and engineering authorizes release.
5. If the team is unavailable or its trace is missing, use the [requirements query](../01-01-prepare-lakehouse-data/sql-reference.md#check-the-requirements) and record that the live tool call is unverified. In Workshop 2 you’ll build your own AIDP flow to check the same facts against SQL and the current plan.

## Task 3: Find your view in AIDP

**10 minutes**

### Save your Workshop 1 checkpoint

1. Return to SQL Worksheet. Run this block again as the assigned user. Copy the **view owner** and the lap result into your private notes. Expect one owned view and one reading, `01 | 46 | 138 | 125 | 13`.

    ```sql
    <copy>SELECT USER AS view_owner, view_name
    FROM user_views WHERE view_name = 'AIEL_PUMP_LAPS';

    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM aiel_pump_laps
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

2. Open the reservation’s private Python workspace and open a terminal. Use the assigned path to `handoff.py`, your private `checkpoint.json` path and your learner ID. Replace the four uppercase placeholders below, including `VIEW_OWNER` with the exact schema returned above. Keep the quotes. Use the same paths and learner ID in Workshop 2.

    ```bash
    <copy>python "HANDOFF_SCRIPT_PATH" "PRIVATE_CHECKPOINT_PATH" "LEARNER_ID" F1 "schema=VIEW_OWNER" view=AIEL_PUMP_LAPS</copy>
    ```

3. Look for **Saved F1**. Open the saved file in your workspace editor. Match `learner_id` to your assignment and `case_id` to `ASTERION-R1`. Check that `completed` includes `F1` and that `foundation.schema` and `foundation.view` match your owner and view. Keep passwords, tokens and keys out of this file.
4. If the writer is missing or the values differ, save your verified case, schema and view in private notes. Ask the facilitator to restore your private checkpoint before the deployment lab. Record all recovery steps separately from successful live checks.

### Locate the view in Workbench

1. Return to **View Login Info** and locate your assigned Workbench, workspace and external catalog. The Iceberg catalog used to load the source and the AIDP external database catalog have different roles. Select the latter for your agent.
2. Open the OCI Console from **View Login Info** or return to its tab. Confirm its **Region** matches the LiveLabs reservation. Open the navigation menu at the top left, select **Analytics & AI**, then select **AI Data Platform**. The entry may appear as **AI Data Platform Workbench**. If **View Login Info** gives you a direct Workbench link, you can use it and continue at step 5.

    ![OCI Analytics and AI menu with AI Data Platform Workbench highlighted](../01-01-prepare-lakehouse-data/images/oci-ai-data-platform-menu.png)

3. On the AI Data Platform list page, open the **Compartment** selector under **List scope** or in the list filters. Select the compartment from your LiveLabs reservation.

    ![Compartment selector under List scope on the AI Data Platform list page](../01-01-prepare-lakehouse-data/images/aidp-compartment-filter.png)

4. Find the assigned AI Data Platform by name and check that its state is **Active**. Click its name. If the instance details page opens, click **Go To** to launch Workbench in a new tab.
5. In Workbench, open the workspace selector in the left pane and select your assigned workspace. Then click **Data → Master catalog**. If **Master catalog** appears directly in the left pane, click it there.

    ![Workbench left navigation showing Master catalog and the workspace selector](../01-01-prepare-lakehouse-data/images/aidp-master-catalog-navigation.png)

6. In the **Catalogs** list, click the assigned catalog with type **External catalog**. Under **Schemas**, click your own saved schema, then click **Tables**. You can also expand the external catalog and schema in the catalog tree to reach **Tables**.

    ![Tables link on the Workbench schema page](../01-01-prepare-lakehouse-data/images/aidp-schema-tables.png)

7. In **Tables**, find `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS` and confirm the catalog and schema in the breadcrumb. If the view is missing, ask the facilitator to refresh the external catalog. Reopen the same schema and check again after refresh. Record the catalog alongside the schema and view. [Oracle AIDP external catalog navigation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html)

## Check your work

Explain why B advances for sourcing and name the two checks still required on each completed kit. Point to the simulation rows and the plan that support your answer.

Compare the catalog breadcrumb with the owner in your checkpoint. Keep the Workbench tab open. You’ve checked the view as its owner and located it in Workbench. The first SQL tool in Workshop 2 will test whether the catalog’s Oracle reader can query it.

Keep the reservation and continue to the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
