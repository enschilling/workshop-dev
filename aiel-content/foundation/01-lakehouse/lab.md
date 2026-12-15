# Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse

Estimated Workshop Time: 75 minutes

Asterion Racing observed an overheated fuel pump. Use Oracle AI Lakehouse to prepare the observed telemetry, search the engineering report, compare simulated designs and publish a view that your AIDP agent will query.

### Objectives

- Transform telemetry from Iceberg and save `AIEL_PUMP_LAPS` in your assigned schema.
- Use reviewed SQL and report evidence to explain the sourcing decision.
- Save the exact schema and view to the checkpoint you will reopen in AIDP.

### Prerequisites

Open the preprovisioned Sandbox assigned for the entire day. Have the reservation instructions for your Lakehouse, database login, Data Transforms project and flow, Select AI profile, AIDP workspace and external catalog, and private checkpoint location. Use your assigned database user.

## 1. Preview the finished product

**Minutes 0–5.** The facilitator opens a finished reference flow and asks for car `01` on lap 46. Inspect the SQL trace to see where the answer came from. Then ask which design advances and which checks its kits require. Find the simulation and test-plan sources in the response. If the reference flow is unavailable, use the [prepared preview](FACILITATOR.md#prepared-evidence). Identify the lap and saved view your own agent will use.

## 2. Run the Iceberg transform

**Minutes 5–20.**

1. From the assigned Lakehouse, open **Database Actions → SQL**. Check your login in the worksheet.

    ```sql
    <copy>
    SELECT SYS_CONTEXT('USERENV', 'SESSION_USER') AS learner_schema FROM dual;
    SELECT case_id, car_number, lap_no, pump_temp_c, limit_c
    FROM aiel_pump_iceberg
    WHERE case_id = 'ASTERION-R1' AND lap_no = 46;
    </copy>
    ```

2. Confirm the source car number is `1` and the readings are 138 °C and 125 °C. In **Database Actions → Data Transforms**, open the assigned project and data flow. Inspect the source, target and car mapping. It trims and pads the source to two characters and keeps the result as text. Check the output points to `AIEL_PUMP_TRANSFORMED` in your schema.
3. Run the flow and check its job status. Wait for completion, then inspect the target in your SQL worksheet or Data Studio Catalog. Check that the result has one row for this key, that car `01` retains the zero and that the measurements agree with the source.

    ```sql
    <copy>
    SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph
    FROM aiel_pump_transformed
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;
    </copy>
    ```

    If the flow stalls, report its job status. Use the [SQL transform](sql/telemetry-transform.sql) when Iceberg is readable and record `sql_iceberg_recovery`. If Iceberg is unavailable, request the facilitator's scoped prepared telemetry and record `seed_recovery`. For a successful Data Transforms run, record `data_transforms_iceberg`.

## 3. Create and verify the view

**Minutes 20–35.**

1. In **Data Studio → Catalog**, inspect the target's column types. In **Database Actions → SQL**, draft a view that retains all seven named target columns and calculates `delta_c` as measured temperature minus the operating limit. Where AI Assist is available, ask it to draft the statement using only `AIEL_PUMP_TRANSFORMED`. Inspect the output against the [reviewed view SQL](sql/create-pump-laps.sql) before executing it. Keep all laps in the view and filter in the query.
2. Create `AIEL_PUMP_LAPS` as your assigned user. If it already exists, check ownership and the dependency with the facilitator before using it. Run the first three checks in the [SQL answer key](sql/check-evidence.sql). Confirm ownership by your session user, the dependency on `AIEL_PUMP_TRANSFORMED`, and `01 | 46 | 138 | 125 | 3.2 | 74 | 13`. Explain how the last value was calculated.

## 4. Compare telemetry to the engineering report

**Minutes 35–47.**

1. Search the indexed report passages for `pressure AND flow` in your SQL worksheet.

    ```sql
    <copy>
    SELECT report_id, passage
    FROM aiel_report_passages
    WHERE CONTAINS(passage, 'pressure AND flow') > 0;
    </copy>
    ```

2. Find `ENG-RPT-01`. Open the [source report](../02-aidp/files/engineering/ENG-RPT-01.pdf) and compare the passage with the flagged row. Quote the 3.2 bar pressure and 74 L/h flow with the report ID. Explain why a proposed airflow cause would still require investigation. If the index is unavailable, read the PDF and tell the facilitator which route you used.

## 5. Review Select AI SQL and recommend a design

**Minutes 47–60.**

1. In **Database Actions → SQL**, replace `ASSIGNED_PROFILE` with the supplied profile name. Ask Select AI to return SQL for the qualifying designs.

    ```sql
    <copy>
    SELECT DBMS_CLOUD_AI.GENERATE(
        prompt => 'Use AIEL_SIMS. Return design, peak_pct, added_kg and source_id for all designs at or below 100 percent of the operating limit. Order by added mass ascending, then design.',
        profile_name => 'ASSIGNED_PROFILE',
        action => 'showsql'
    ) AS proposed_sql
    FROM dual;
    </copy>
    ```

2. Look for the `peak_pct <= 100` filter and ascending `added_kg` order. Run the generated query after reviewing it. Use the last two queries in the [SQL answer key](sql/check-evidence.sql) to verify the complete A/B/C comparison and the qualifying order. If Select AI is unavailable, use the reviewed SQL and record the recovery.
3. Explain your recommendation in one sentence using the simulations and [SPEC-B](../02-aidp/files/engineering/SPEC-B.pdf). Include why A is excluded, why B advances over C and what EC-204 approves.

## 6. Publish the handoff and recap

**Minutes 60–75.**

1. Copy the [checkpoint template](../learner-checkpoint.json) into the private location supplied for your reservation. Save your learner ID at the top level alongside the supplied case `ASTERION-R1` and review ID. In `foundation` save your exact schema, `AIEL_PUMP_LAPS` and the telemetry path recorded in Step 2. Reopen the saved copy and check the values.
2. Open the assigned AIDP **Data → Master catalog**. Check that the external catalog exposes your exact schema and new view. If the view is missing, ask the facilitator to refresh the catalog and wait for the refresh job. The facilitator uses the [consumer-side run sheet](../02-aidp/OCI-REHEARSAL.md) to verify access; in the next workshop your own Agent Flow will run the exact query and inspect its trace.
3. Share your sourcing recommendation with a partner. Keep the reservation, saved view and private checkpoint for [the AIDP workshop](../02-aidp/workshops/sandbox/index.html).
