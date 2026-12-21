# Workshop 1 Lab 1: Explore Asterion Racing and Transform Iceberg Data

## Introduction

The race dashboard shows when the cars reduced power. To investigate the pump, you need a different measurement. Find the supplied fuel-pump reading in Iceberg, then run a prepared flow to bring the laps into your Lakehouse schema.

Estimated Time: 23 minutes of Workshop 1.

### Objectives

- Distinguish coolant readings by elapsed minute from pump readings by lap.
- Identify the supplied incident row among the synthetic context rows.
- Run the fuel-pump flow and verify the target keys and measurements.

### Prerequisites

Complete the [Workshop 1 preview](../01-00-workshop-transition/workshop-transition.md). You need basic SQL familiarity, the assigned Asterion Racing app, Lakehouse login and prepared Data Transforms project in the same Sandbox.

## Task 1: Open the race investigation

**5 minutes**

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

## Check your work

Confirm that your `AIEL_PUMP_SOURCE` contains nine distinct laps for car `01`. Compare lap 46 with the Iceberg row and the preview. You should see 138 °C against a 125 °C limit, 3.2 bar and 74 L/h. If you used the single prepared row, record the missing nine-lap check.

Keep the worksheet and Asterion tabs open. Continue to [Lab 2: Prepare and Validate Data with AI Assist](../01-02-validate-lakehouse-data/validate-lakehouse-data.md).

## Acknowledgements

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
