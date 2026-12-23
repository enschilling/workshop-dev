# Workshop 1 · Lab 1: Explore Asterion Racing and Transform Iceberg Data

## Introduction

Explore demand and inventory in the Asterion sample app. Return to the fuel-pump investigation, inspect nine Iceberg records, and run the prepared transformation into a Lakehouse table.

Estimated Time: 23 minutes

### Objectives

- Identify a supply signal on the dashboard and locate the separate lap-46 fuel-pump observation.
- Identify the supplied incident row among the synthetic context rows.
- Run the fuel-pump mapping and verify the target keys and measurements.

### Prerequisites

Complete the [Workshop 1 preview](../01-00-workshop-transition/prepare-and-explore.md). You need basic SQL familiarity, the assigned Asterion Racing app and the Lakehouse login for the same Sandbox.

## Task 1: Explore the dashboard and open the race investigation

Allow five minutes. Use the dashboard to see what sourcing teams monitor, then find the observation that the SQL exercises will verify.

1. Return to the **Asterion Racing** tab opened in [Get Started](../00-start/get-started.md#task-1-open-the-assigned-sandbox). On **Engineering Operations**, confirm the **Fuel-pump investigation** heading and the line **ASTERION-R1 / Car 01 / Lap 46**.
2. In the left navigation, expand **Engineering Data** and select **Supply Operations Dashboard**. The page opens on **Command Center**.

    ![Engineering Data expanded in the hosted Asterion app with Supply Operations Dashboard visible](images/asterion-engineering-data-menu.png)

3. On **Market Demand Activity**, select **24h**. Find **Demand Signals** and **Demand Spike Alerts** in the chart legend. Scroll to **Watched Products** and read the **Inventory** status on any row, such as **READY** or **WATCH**. The displayed values can vary.

    ![Market Demand Activity on the Supply Operations Dashboard with 24h selected and the two demand series in the legend](images/asterion-market-demand-24h.png)

4. In the left navigation, select **Engineering Operations**. Find **Lap 46 observation** for car **01**. This is the engineering measurement you will verify in SQL.

**Expected result:** You saw the dashboard's demand and inventory signals and found the lap-46 pump observation for the same case you will query.

**If needed:** In the self-contained edition, open **Serve Data → Operations Dashboard** and inspect the demo coolant chart. The Foundation SQL exercise still uses **ASTERION-R1**, car **01**, lap **46**, and the fuel-pump limit of **125 °C**. If the app is unavailable, use the assigned worksheet and leave the dashboard observation pending.

## Task 2: Run the Iceberg transform

Allow 18 minutes. First establish which rows you can read from Iceberg. Then compare the target with the source so a successful job status cannot hide a missing lap or a changed car ID.

### Open your SQL worksheet

1. Return to **View Login Info**. Note your region, compartment, database name and assigned database user. In the hosted app, expand **AI Lakehouse Tools** and select **SQL Developer Web**. It opens in a new tab. If your app displays an **Open SQL Developer Web** button, select it. Sign in with your assigned database user. If the worksheet opens, continue at step 5.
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

8. Return to the Asterion tab. Expand **Process** and select **Transform Iceberg Data**. In the hosted app, click **Open Data Transforms**. In your assigned environment, open **Projects → asterion_medallion → Data Flows**, then open **standardize_fuel_pump_laps → Actions → Edit**. If your facilitator assigned a different project or flow name, use that name. In the self-contained edition, stay on **Transform Iceberg Data** and expand **Inspect mapping**.
9. In the prepared mapping, identify the Iceberg source and Lakehouse target. Confirm that the source is **BRONZE_FUEL_PUMP_ICEBERG** and the target is **AIEL_PUMP_SOURCE** in your assigned schema.
10. Locate the key fields **CASE_ID**, **CAR_ID**, and **LAP_NO**. Confirm car **01** is carried as text. These three fields let the flow match each lap when it runs again.
11. Find the mapped pump measurements for temperature, limit, pressure, and flow. You will check the values in the worksheet after the run.
12. In Data Transforms, select **Validate**, then **Execute**, and wait for the job to succeed. In the self-contained edition, select **Run fuel-pump transform** and wait for **9 laps verified**. Use the route assigned to your reservation. [Oracle Data Transforms execution guide](https://docs.oracle.com/en/database/data-integration/data-transforms/using/validate-and-execute-data-flow.html)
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
