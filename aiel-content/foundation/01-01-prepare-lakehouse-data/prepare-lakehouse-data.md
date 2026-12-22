# Workshop 1 · Lab 1: Explore Asterion Racing and Transform Iceberg Data

## Introduction

Use the dashboard to spot high coolant temperatures in the demo race. Then switch to the fuel-pump incident, inspect nine Iceberg records and transform them into a Lakehouse table.

Estimated Time: 23 minutes

### Objectives

- Distinguish the demo coolant laps from the incident’s fuel-pump measurements.
- Identify the supplied incident row among the synthetic context rows.
- Run the fuel-pump mapping and verify the target keys and measurements.

### Prerequisites

Complete the [Workshop 1 preview](../01-00-workshop-transition/prepare-and-explore.md). You need basic SQL familiarity, the assigned Asterion Racing app and the Lakehouse login for the same Sandbox.

## Task 1: Open the race investigation

Allow five minutes. Before you query the pump data, use the dashboard to identify which system the chart monitors and how it marks time.

1. In **View Login Info**, open **Asterion Racing**. For the self-contained edition, use the private workspace address supplied by the facilitator. Check for **Lakehouse connected** in the header. **Preview** lets you inspect the demo readings without running database steps.
2. Expand **Serve Data → Operations Dashboard**. Follow car C07 from lap 11 through lap 14. Find the first point above 108 °C and the highest reading. Check both against the **Cooling telemetry** table. A temperature alone cannot tell you whether the car reduced power.
3. Use the dashboard to explain why the team opened an investigation. Then switch to the fuel-pump question. Keep these two measurements separate throughout the lab.

    | Evidence | How to locate a reading | Operating limit |
    | --- | --- | --- |
    | Dashboard coolant | DEMO-R1, C07 or C12, laps 11–14 | 108 °C |
    | Foundation fuel pump | Case `ASTERION-R1`, car `01`, race lap | 125 °C |

    Car C07 first crossed its limit on lap 12 and reached 116 °C on lap 13. Switch to `ASTERION-R1` and use the **pump** limit for the remainder of the exercise.

**Expected result:** You can point to the coolant reading on the dashboard and explain why the pump question needs a separate lap record.

**If needed:** If the dashboard is unavailable, use the table above to choose the pump limit. Mark the dashboard observation as pending and open your assigned worksheet through the OCI Console.

## Task 2: Run the Iceberg transform

Allow 18 minutes. First establish which rows you can read from Iceberg. Then compare the target with the source so a successful job status cannot hide a missing lap or a changed car ID.

### Open your SQL worksheet

1. Return to **View Login Info**. Note your region, compartment, database name and assigned database user. In the Asterion app, expand **AI Lakehouse tools**, choose **SQL Developer Web**, then click **Open SQL Developer Web**. Sign in with your assigned database user. If the worksheet opens, continue at step 5.
2. If the link is unavailable, open the OCI Console from the same reservation. Select the assigned **Region** in the header. Open the navigation menu and select **Oracle AI Database**, then **Autonomous AI Database**.

    ![OCI navigation with Oracle AI Database and Autonomous AI Database highlighted](images/oci-autonomous-ai-database-menu.png)

3. On **Autonomous AI Databases**, check **Compartment** under **Applied filters**. Select the compartment from your reservation. Click the assigned database name and confirm the workload is **Lakehouse** and the state is **Available**.
4. On the database details page, open **Database Actions → SQL**. Sign in with your assigned database user if prompted. Check the worksheet connection before you run a script. It determines who will own the objects you create.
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
    WHERE UPPER(TRIM(case_id)) = 'ASTERION-R1' AND TRIM(car_id) = '01'
    ORDER BY lap_no;</copy>
    ```

7. In **Script Output**, follow the `LAP_NO` column from 41 through 49. Check that each lap appears once and `CAR_ID` keeps the leading zero. The filter trims spaces and normalizes the case ID to match the prepared mapping.

    Locate the only `KIT_SUPPLIED` entry in `EVIDENCE_ORIGIN`. Record lap **46**, 138 °C, the 125 °C limit, 3.2 bar and 74 L/h. Save the source label in your notes because the mapping omits that field. The eight `SYNTHETIC_CONTEXT` rows help test the transformation. Use only the supplied observation to describe the incident. Keep this worksheet tab open.

    If the query returns no rows, check the signed-in user, case ID and quoted car ID before opening the mapping. If the source is unavailable, follow the recovery guidance at the end of this task.

### Inspect and run the prepared mapping

8. Return to the Asterion tab. Expand **Process → Transform Iceberg Data**. The self-contained app executes the mapping directly in your Lakehouse session. **Open Data Transforms** is an optional link for environments with a separate project.
9. Expand **Inspect mapping**. Find `MERGE INTO` and read the target name aloud. The `USING` block defines which source rows are eligible for the merge.

    If your facilitator supplied the visual project instead, open **Data Transforms → Projects → asterion_medallion → Data Flows**. Select **standardize_fuel_pump_laps → Actions → Edit**. Inspect the source, target and mapping on the canvas.

10. Verify that the source is `BRONZE_FUEL_PUMP_ICEBERG` and the target is `AIEL_PUMP_SOURCE` in the assigned schema. Check the case and car filters. They exclude other races and cars even when lap numbers overlap.
11. Inspect the mapping. Find the three keys `CASE_ID`, `CAR_ID` and `LAP_NO`. The mapping trims both identifiers, uppercases the case ID and keeps the car ID as text. It copies the numeric measurements. Match `PUMP_TEMP_C`, `LIMIT_C`, `PRESSURE_BAR` and `FLOW_LPH` to the corresponding target columns. The source retains `EVIDENCE_ORIGIN`. The three keys and four measurements make up the target.
12. Click **Run fuel-pump transform** once. Wait for **9 laps verified**. The app checks the count, lap sequence and incident before it commits. If using the visual project, select **Validate → Execute** and wait for the job to succeed. Run only the route you selected. [Oracle Data Transforms execution guide](https://docs.oracle.com/en/database/data-integration/data-transforms/using/validate-and-execute-data-flow.html)
13. Return to SQL Worksheet, replace the earlier SQL and click **Run Script** for this block. Compare the lap-46 row with the source. The first result should show **9 rows and 9 distinct laps** for this case and car. The three keys let the flow update the same records on a rerun.

    ```sql
    <copy>SELECT COUNT(*) AS row_count, COUNT(DISTINCT lap_no) AS distinct_laps,
           MIN(lap_no) AS first_lap, MAX(lap_no) AS last_lap
    FROM aiel_pump_source
    WHERE case_id = 'ASTERION-R1' AND car_id = '01';

    SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph
    FROM aiel_pump_source
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

14. Record your route, the status, the first query’s four values and the number of lap-46 rows. Compare all four measurements with the Iceberg observation. Resolve any difference with the facilitator before repeating the mapping.

**Expected result:** The first result is `9 | 9 | 41 | 49`. The second contains one row for `ASTERION-R1`, `01`, lap `46`, with 138 °C, 125 °C, 3.2 bar and 74 L/h.

**If needed:** If the app displays an error, record the code and check the target before trying again. If you selected the visual route, confirm the job has stopped with your facilitator. Use the [SQL recovery mapping](sql-reference.md#sql-transform) only if the nine source rows are readable and the target belongs to you. If the source is unavailable, ask the facilitator for the supplied incident row in your schema. Repeat step 13 and label your notes **SQL recovery** or **Prepared row**. A single row supports the incident query only.

## Completion check

Identify your target as `AIEL_PUMP_SOURCE` in the verified schema. Explain which lap you can cite as incident evidence and why. Keep the live transform check pending if you used SQL recovery. For the single prepared row, also leave the nine-lap comparison pending.

Keep the worksheet and Asterion tabs open.

[Next: Workshop 1 · Lab 2: Prepare and Validate Data with AI Assist](../01-02-validate-lakehouse-data/validate-lakehouse-data.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
