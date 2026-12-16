# Workshop 1 Lab 1: Prepare Lakehouse Data

## Introduction

In **Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse**, you investigate an overheated Asterion Racing fuel pump. Transform Iceberg telemetry, compare the observed lap with the engineering report, and use Select AI and SQL to recommend a design. In Workshop 2, your agent will query the exact view you save here.

Estimated Time: 75 minutes, including a five-minute finished-product preview

### Objectives

- Transform Iceberg telemetry and save `AIEL_PUMP_LAPS` in your own schema.
- Verify the measured temperature and operating limit for car 01 on lap 46.
- Explain why Design B advances for sourcing and locate your view in the AIDP external catalog.

### Prerequisites

Open your assigned Sandbox. Keep the reservation through Workshop 2 and Tech Trek. Use the supplied Lakehouse login, Data Transforms flow, Select AI profile, and AIDP workspace and catalog. Keep your work in the reservation's private workspace.

## Task 1: Explore the finished agent

Spend the first five minutes with the finished reference flow.

1. Ask for car 01 on lap 46. Find the observed reading, operating limit, and SQL tool in the answer and trace.
2. Ask which design advances for sourcing and what checks each kit needs. Find the simulation IDs and the test-plan citation.
3. If the reference flow is unavailable, review the [prepared results](sql-reference.md#prepared-evidence). Identify the lap and view you will reproduce.

## Task 2: Run the Iceberg transform

1. In **Database Actions → SQL**, run the queries below. Confirm that your session user matches the assigned schema and find raw car number `1` at lap 46.

    ```sql
    <copy>SELECT SYS_CONTEXT('USERENV', 'SESSION_USER') AS learner_schema FROM dual;

    SELECT case_id, car_number, lap_no, pump_temp_c, limit_c
    FROM aiel_pump_iceberg
    WHERE case_id = 'ASTERION-R1' AND lap_no = 46;</copy>
    ```

2. In **Database Actions → Data Transforms**, open the assigned project and flow. Confirm the Iceberg source and the `AIEL_PUMP_TRANSFORMED` target in your schema. Find the mapping that trims the car number and pads it to two characters as text.
3. Run the flow. When the job finishes, inspect the target in Data Studio Catalog or your SQL worksheet. Confirm that car `01` retains the zero and that the readings match the source.

    ```sql
    <copy>SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph
    FROM aiel_pump_transformed
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

4. If the flow stalls, share the job status with the facilitator. If Iceberg remains readable, use the [SQL transform](sql-reference.md#sql-transform) and record that you used it. If Iceberg is unavailable, use the prepared rows supplied for your learner and record that you used seed recovery.

## Task 3: Save and check your telemetry view

1. In **Data Studio → Catalog**, check the target column types. In **Database Actions → SQL**, use AI Assist if available to draft a view over `AIEL_PUMP_TRANSFORMED`. Keep all seven source columns and calculate `delta_c` as `pump_temp_c - limit_c`.
2. Compare the draft with the [reviewed view SQL](sql-reference.md#create-the-pump-laps-view). Create `AIEL_PUMP_LAPS` in your assigned schema. If the view exists, confirm its owner and source with the facilitator before proceeding.
3. Run the first three [evidence queries](sql-reference.md#verify-the-engineering-evidence). Check that the dependency is your `AIEL_PUMP_TRANSFORMED` table and that the result includes car `01`, lap 46, 138 °C, a 125 °C limit, and a 13 °C excess.

## Task 4: Find the report evidence

1. Search the indexed engineering passages for pressure and flow.

    ```sql
    <copy>SELECT report_id, passage
    FROM aiel_report_passages
    WHERE CONTAINS(passage, 'pressure AND flow') > 0;</copy>
    ```

2. Open [ENG-RPT-01](../02-02-validate-evidence/files/ENG-RPT-01.pdf). Match the report's pressure of 3.2 bar and flow of 74 L/h to your SQL row. Explain why those observations warrant investigation and what evidence would be needed to establish a cause. If the index is unavailable, use the PDF and record the recovery.

## Task 5: Compare the simulated designs

1. In your SQL worksheet, replace `ASSIGNED_PROFILE` with the reservation's Select AI profile. Generate SQL for the qualifying designs.

    ```sql
    <copy>SELECT DBMS_CLOUD_AI.GENERATE(
        prompt => 'Use AIEL_SIMS. Return design, peak_pct, added_kg and source_id for all designs at or below 100 percent of the operating limit. Order by added mass ascending, then design.',
        profile_name => 'ASSIGNED_PROFILE',
        action => 'showsql'
    ) AS proposed_sql
    FROM dual;</copy>
    ```

2. Check that the proposed query filters `peak_pct <= 100` and orders by added mass ascending. Run it after review. Use the last two [evidence queries](sql-reference.md#verify-the-engineering-evidence) to verify the comparison or recover if generation is unavailable.
3. Use the simulation IDs and [SPEC-B](../02-02-validate-evidence/files/SPEC-B.pdf) to explain why A exceeds the limit and B adds 0.7 kg less than C. Identify `EC-204` as the sourcing approval.

## Task 6: Find your view in AIDP

1. In your reservation's private notes, record the case, your database schema, `AIEL_PUMP_LAPS`, and how you populated the target.
2. Open the assigned AIDP Workbench. Go to **Data → Master catalog** and find the view under the assigned external catalog and your exact schema. If it is missing, ask the facilitator to refresh the catalog and recheck. Record the catalog name alongside the schema and view.

Keep the reservation and continue to the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
