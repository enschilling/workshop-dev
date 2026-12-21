# Workshop 1 Lab 1: Prepare Lakehouse Data

## Introduction

Both Asterion Racing cars lost power during the race. With one week to respond, engineering needs evidence for a sourcing decision. What did the fuel pump do on lap 46? Which design stays within its thermal limit while adding the least mass?

In **Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse**, you’ll follow a measurement from an Iceberg table to a view you own. Then you’ll compare that reading with an engineering report and use Select AI to evaluate three simulations. In Workshop 2, you’ll build an agent that reads your saved view.

Estimated Time: 75 minutes, including a five-minute finished-product preview

### Objectives

- Trace the supplied fuel-pump observation to its source and distinguish it from simulated context.
- Transform Iceberg data and create `AIEL_PUMP_LAPS` in your assigned schema.
- Use a report, simulation IDs and a specification to justify a sourcing recommendation.
- Save your view details and locate the same view in the Oracle AI Data Platform (AIDP) external catalog.

### Prerequisites

Complete [Get started](../00-overview/overview.md#get-started). Keep the same LiveLabs Sandbox for all three workshops. You need basic SQL familiarity, the assigned Asterion Racing app, Lakehouse database login, prepared Data Transforms project, AI profiles, AIDP Workbench and private Python workspace.

## Task 1: Explore the finished agent

**10 minutes, including the five-minute preview**

### Preview the finished AIDP flow

1. Follow the facilitator’s demonstration of the finished reference flow. In **Flow → Playground**, watch the facilitator send this question.

    ```text
    <copy>For case ASTERION-R1, what was the fuel-pump temperature for car 01 on lap 46? Show the limit and the difference.</copy>
    ```

2. In **Test details → Show traces**, find `get_pump_lap`. Compare its input and output with the answer. The car ID is text `01`. The pump reached **138 °C**, which is **13 °C** above its **125 °C** limit.
3. Look for the document citation in the facilitator’s example of a required inspection. Which part of the response came from SQL, and which came from the plan? You’ll build those tools in Workshop 2. If the reference flow is unavailable, use the [prepared evidence](sql-reference.md#prepared-evidence) and mark the preview as prepared.

### Open the race investigation

1. In LiveLabs, click **View Login Info**. Find the Asterion Racing entry and click **Open Link**. Keep the instructions open in another tab. If **Workshop persona** appears in the app header, choose **Engineering**.
2. In the left menu, expand **Serve Data** and click **Operations Dashboard**. Find the temperature chart and the power reductions. Read the time axis and the name of the measurement before comparing temperatures.
3. Use the dashboard to explain why the team opened an investigation. Then switch to the fuel-pump question. Keep these two measurements separate throughout the lab.

    | Evidence | How to locate a reading | Operating limit |
    | --- | --- | --- |
    | Dashboard coolant | Elapsed race minute | 108 °C |
    | Foundation fuel pump | Case `ASTERION-R1`, car `01`, race lap | 125 °C |

    Minute 46 and lap 46 are different observations. You’ll use the **pump** limit for the remainder of the exercise.

## Task 2: Run the Iceberg transform

**18 minutes**

### Open your SQL worksheet

1. Return to **View Login Info**. Note your region, compartment, database name and assigned database user. In the Asterion app, expand **AI Lakehouse tools**, choose **SQL Developer Web**, then click **Open SQL Developer Web**. Sign in with your assigned database user. If the worksheet opens, continue at step 5.
2. If the link is unavailable, open the OCI Console from the same reservation. Select the assigned **Region** in the header. Open the navigation menu and select **Oracle AI Database**, then **Autonomous AI Database**.

    ![OCI navigation with Oracle AI Database and Autonomous AI Database highlighted](images/oci-autonomous-ai-database-menu.png)

3. On **Autonomous AI Databases**, check **Compartment** under **Applied filters**. Select the compartment from your reservation. Click the assigned database name and confirm the workload is **Lakehouse** and the state is **Available**.
4. On the database details page, click **Database Actions**, then **SQL**. Sign in with your assigned database user if prompted.
5. Paste this query into the worksheet. Click **Run Script** and read **Script Output**. Confirm both names match your assigned schema. If either differs, sign out and reopen the assigned database as the correct user before continuing.

    ![Run Script button in the Database Actions SQL worksheet toolbar](images/database-actions-run-script.png)

    ```sql
    <copy>SELECT SYS_CONTEXT('USERENV','SESSION_USER') AS login_name,
           SYS_CONTEXT('USERENV','CURRENT_SCHEMA') AS learner_schema
    FROM dual;</copy>
    ```

6. Replace the worksheet contents with the following query and click **Run Script**. Use a fresh worksheet or replace the previous text each time you run a block so you don’t repeat earlier commands.

    ```sql
    <copy>SELECT case_id, car_id, lap_no, pump_temp_c, limit_c,
           pressure_bar, flow_lph, evidence_origin
    FROM bronze_fuel_pump_iceberg
    WHERE case_id = 'ASTERION-R1' AND car_id = '01'
    ORDER BY lap_no;</copy>
    ```

7. Locate the nine laps from 41 through 49. Only lap **46** has `EVIDENCE_ORIGIN = KIT_SUPPLIED`. Record its 138 °C temperature, 125 °C limit, 3.2 bar pressure and 74 L/h flow. The eight `SYNTHETIC_CONTEXT` rows let you test the transformation. Use only the supplied observation to describe the incident. Keep this worksheet tab open.

### Inspect and execute the prepared flow

1. Return to the Asterion tab. Expand **Process**, select **Transform Iceberg Data**, then click **Open Data Transforms**. Sign in with your assigned login if prompted.
2. In **Projects**, click **asterion_medallion** and select **Data Flows**. Locate **standardize_fuel_pump_laps**. Choose **Actions → Edit** to inspect the prepared flow.

    The launch page also describes a cooling-design exercise. If you see `SILVER_COOLING_DESIGN_LAB` on the canvas, return to **Data Flows** and open the fuel-pump flow.

3. Click the source on the canvas. Check that `BRONZE_FUEL_PUMP_ICEBERG` reads the Iceberg table `bronze.fuel_pump_telemetry`. Click the target. Verify **your assigned schema** and `AIEL_PUMP_SOURCE`. If the owner differs, ask the facilitator to check the connection before running.
4. Inspect the mapping. Find the three keys `CASE_ID`, `CAR_ID` and `LAP_NO`. The flow trims both identifiers, uppercases the case ID and keeps the car ID as text. It copies the numeric measurements. The source retains `EVIDENCE_ORIGIN`. The target has seven columns.
5. Above the canvas, click **Validate**. When validation succeeds, click **Execute** once. Follow the status in the lower-right panel and open the job link to inspect its status and row counts. Wait for successful completion. [Oracle Data Transforms execution guide](https://docs.oracle.com/en/database/data-integration/data-transforms/using/validate-and-execute-data-flow.html)
6. Return to SQL Worksheet and run this block. Compare the lap-46 row with the source. The first result should show **9 rows and 9 distinct laps** for this case and car. The three keys let the flow update the same records on a rerun.

    ```sql
    <copy>SELECT COUNT(*) AS row_count, COUNT(DISTINCT lap_no) AS distinct_laps
    FROM aiel_pump_source
    WHERE case_id = 'ASTERION-R1' AND car_id = '01';

    SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph
    FROM aiel_pump_source
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

7. If the job stalls or fails, share the job status with the facilitator. Once the job has stopped, use the [SQL recovery mapping](sql-reference.md#sql-transform) if Iceberg is readable. If the source is unavailable, ask for the scoped recovery row. Record which route you used. A single recovered row supports the incident query only.

## Task 3: Save and check your telemetry view

**12 minutes**

1. In Asterion, expand **Catalog**, click **Data Catalog** and select **Open Data Studio**. Sign in with the same database user and open **Catalog**. Search for `AIEL_PUMP_SOURCE`. Match the schema to your worksheet result before opening the table.
2. Open **View Details**. Inspect the columns and preview a row. Check that `CAR_ID` is text and that `PUMP_TEMP_C` and `LIMIT_C` are numeric. Which value would you subtract to get a positive result for an overheated pump?
3. Choose **AI Assist** for the table. In **Table AI Assist**, click **Add Step**, choose **Add or Replace** and enter the prompt below. Click **Ask AI**. Choose **New Column** and name it `DELTA_C`. If your version offers **AI Assistant** for selected catalog objects, select the table and use the same prompt to generate a query.

    ```text
    <copy>Keep every row and all seven columns of AIEL_PUMP_SOURCE. Add DELTA_C as pump temperature in degrees Celsius minus the operating limit in degrees Celsius. Keep CAR_ID as text.</copy>
    ```

4. Inspect the SQL expression and preview. Look for `PUMP_TEMP_C - LIMIT_C`. A filter, absolute value or reversed subtraction changes the meaning. Leave the source table unchanged. If AI Assist is unavailable, record that you used the reviewed SQL below. [Table AI Assist guide](https://docs.oracle.com/en/cloud/paas/autonomous-database/data-studio-classic/table-ai-augment-data.html)
5. In your worksheet, check for an existing view before creating one.

    ```sql
    <copy>SELECT USER AS view_owner, view_name
    FROM user_views WHERE view_name = 'AIEL_PUMP_LAPS';</copy>
    ```

6. If there are no rows, compare the generated expression to the reviewed definition and run this block once. If the view already exists, leave it in place and continue to the checks.

    ```sql
    <copy>CREATE VIEW aiel_pump_laps AS
    SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph,
           pump_temp_c - limit_c AS delta_c
    FROM aiel_pump_source;</copy>
    ```

7. Predict the sign of `DELTA_C` on lap 41. Run the following checks. Verify the view belongs to you, depends on your schema’s `AIEL_PUMP_SOURCE` and retains all nine laps.

    ```sql
    <copy>SELECT USER AS view_owner, name AS view_name, referenced_owner, referenced_name
    FROM user_dependencies
    WHERE name = 'AIEL_PUMP_LAPS' AND type = 'VIEW'
      AND referenced_name = 'AIEL_PUMP_SOURCE';

    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM aiel_pump_laps
    WHERE case_id = 'ASTERION-R1' AND car_id = '01'
    ORDER BY lap_no;</copy>
    ```

8. Find these two rows. A view that returns only overheated laps would still pass the incident check. Lap 41 catches that mistake.

    | Car | Lap | Pump °C | Limit °C | Delta °C |
    | --- | ---: | ---: | ---: | ---: |
    | `01` | 41 | 124 | 125 | −1 |
    | `01` | 46 | 138 | 125 | 13 |

    If the dependency is missing or the owner differs, pause and ask the facilitator to inspect the view. If you used the single recovery row, mark the nine-lap and lap-41 checks as pending.

## Task 4: Find the report evidence

**8 minutes**

1. Return to Asterion. Expand **Serve AI** and select **Semantic & Visual Discovery**. Under **Watched cooling designs**, select **Search Foundation engineering evidence**.
2. In **Semantic search**, enter the phrase below. Wait for the results to refresh.

    ```text
    <copy>Fuel-pump temperature, pressure and flow at lap 46</copy>
    ```

3. Scroll past the cooling-design table to **Matching engineering passages**. Click the section labeled **ENG-RPT-01**. If you see only the coolant report `ER-101`, verify the Foundation checkbox, clear the search and try again.
4. Match the passage to the supplied row. Check **138 °C**, **125 °C**, **3.2 bar** and **74 L/h**. In your private notes, record the report ID and one observation that needs investigation. What additional physical evidence would establish a mechanical cause?
5. If search is unavailable, open the [prepared report](../02-02-validate-evidence/files/ENG-RPT-01.pdf). Record that you used the PDF. Keep the report ID for the document tool in Workshop 2.

## Task 5: Compare the simulated designs

**17 minutes, including five minutes with the Asterion database agent**

### Compare three simulations with Select AI

1. In Asterion, choose **Serve AI → Ask Your Data**. Check that the assigned **Oracle AI profile** shows **Enabled**. Click the suggested question beginning **Using AIEL_SIMS**. Confirm the **Question** box asks for all three designs, their peak percentages, added masses and source IDs.
2. In **Action**, select **Run SQL** and click **Submit question**. When the response arrives, scroll to **Generated SQL**. Find the table name, the comparison to 100 and the ordering by added mass. Here, 100 means **100% of the pump limit**.
3. In **Query results**, look for all three source IDs. If the query removes the over-limit design or returns coolant temperatures, replace the question below the suggestions with this request and submit again.

    ```text
    <copy>Show every row in AIEL_SIMS with design, peak_pct, added_kg and source_id. Use CASE to label peak_pct <= 100 as eligible. Sort eligible designs first, then by added_kg ascending and design. Keep the over-limit row visible.</copy>
    ```

4. Compare the returned values with this table. If the profile is unavailable or the SQL still differs, run the [reviewed comparison](sql-reference.md#verify-the-engineering-evidence) in SQL Worksheet. Record that you used supplied SQL.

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
5. If the team is unavailable or its trace is missing, use the [requirements query](sql-reference.md#check-the-requirements) and record that the live tool call is unverified. In Workshop 2 you’ll build your own AIDP flow to check the same facts against SQL and the current plan.

## Task 6: Find your view in AIDP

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

    ![OCI Analytics and AI menu with AI Data Platform Workbench highlighted](images/oci-ai-data-platform-menu.png)

3. On the AI Data Platform list page, open the **Compartment** selector under **List scope** or in the list filters. Select the compartment from your LiveLabs reservation.

    ![Compartment selector under List scope on the AI Data Platform list page](images/aidp-compartment-filter.png)

4. Find the assigned AI Data Platform by name and check that its state is **Active**. Click its name. If the instance details page opens, click **Go To** to launch Workbench in a new tab.
5. In Workbench, open the workspace selector in the left pane and select your assigned workspace. Then click **Data → Master catalog**. If **Master catalog** appears directly in the left pane, click it there.

    ![Workbench left navigation showing Master catalog and the workspace selector](images/aidp-master-catalog-navigation.png)

6. In the **Catalogs** list, click the assigned catalog with type **External catalog**. Under **Schemas**, click your own saved schema, then click **Tables**. You can also expand the external catalog and schema in the catalog tree to reach **Tables**.

    ![Tables link on the Workbench schema page](images/aidp-schema-tables.png)

7. In **Tables**, find `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS` and confirm the catalog and schema in the breadcrumb. If the view is missing, ask the facilitator to refresh the external catalog. Reopen the same schema and check again after refresh. Record the catalog alongside the schema and view. [Oracle AIDP external catalog navigation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html)

## Check your work

Compare the catalog breadcrumb with the owner in your checkpoint. Keep the Workbench tab open. You’ve checked the view as its owner and located it in Workbench. The first SQL tool in Workshop 2 will test whether the catalog’s Oracle reader can query it.

Keep the reservation and continue to the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
