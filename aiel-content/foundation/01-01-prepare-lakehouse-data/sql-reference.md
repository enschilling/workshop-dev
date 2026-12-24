# Lakehouse SQL reference

Use only the section that matches the blocked step. For SQL, return to the worksheet in your assigned schema, replace the entire worksheet text with one block and select **Run Script**. Read **Script Output** before moving on. If your browser opens this reference as plain Markdown, copy the SQL inside the copy markers and omit the markers and backticks.

## Prepared evidence

Use these results to follow the five-minute preview if the reference flow is unavailable.

| Question | Expected result |
| --- | --- |
| What happened on car 01, lap 46? | `get_pump_lap` reads `AIEL_PUMP_LAPS`. The measured 138 °C exceeds the 125 °C limit by 13 °C. `ENG-RPT-01` reports 3.2 bar and 74 L/h. |
| Which design advances? | `SIM-A` at 112% fails. `SIM-B` at 96% adds 0.4 kg and `SIM-C` at 94% adds 1.1 kg. B adds 0.7 kg less and advances for sourcing under `EC-204` in `SPEC-B`. |
| What changes and what must be checked? | `SPEC-B` describes the revised mounting bracket, `BRACKET-B` in the requirements. `TP-B-01` requires mounting inspection and leak test for every completed kit before engineering release. |

Return to the [Workshop 1 preview](../01-00-workshop-transition/prepare-and-explore.md) with these values labeled **Prepared evidence**.

## SQL transform

Use this recovery only after the facilitator confirms the flow has stopped and the target belongs to your assigned schema. In the assigned SQL Worksheet, repeat the [user and source checks](prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). Confirm nine rows, one per lap from 41 through 49, with the incident on lap 46. If the source is unavailable, skip this mapping and ask the facilitator for the single supplied row instead.

This mapping keeps the car identifier as text. Each matching case, car and lap updates its four measurements. A new key inserts one row. Use a session with no other pending changes. Run the merge once.

```sql
<copy>MERGE INTO aiel_pump_source t
USING (
    SELECT UPPER(TRIM(case_id)) AS case_id, TRIM(car_id) AS car_id,
           lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph
    FROM bronze_fuel_pump_iceberg
    WHERE UPPER(TRIM(case_id)) = 'ASTERION-R1' AND TRIM(car_id) = '01'
) s
ON (t.case_id = s.case_id AND t.car_id = s.car_id AND t.lap_no = s.lap_no)
WHEN MATCHED THEN UPDATE SET
    t.pump_temp_c = s.pump_temp_c, t.limit_c = s.limit_c,
    t.pressure_bar = s.pressure_bar, t.flow_lph = s.flow_lph
WHEN NOT MATCHED THEN INSERT
    (case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph)
VALUES
    (s.case_id, s.car_id, s.lap_no, s.pump_temp_c, s.limit_c, s.pressure_bar, s.flow_lph);</copy>
```

Check for nine merged rows and no errors. If a count or measurement differs, leave the commit step pending and ask the facilitator to review the job and session. Otherwise compare the [target counts and the lap-46 row](prepare-lakehouse-data.md#task-2-run-the-iceberg-transform) in the same worksheet. Expect `9 | 9 | 41 | 49` and a single incident reading of 138 °C against a 125 °C limit, with 3.2 bar and 74 L/h.

After the checks pass, commit the mapping in the same session so other connections can see the rows.

```sql
<copy>COMMIT;</copy>
```

Record **SQL recovery** and leave the Data Transforms execution pending. If you used the single supplied lap, record **Prepared row** and leave the mapping and nine-lap checks pending. Return to [Lab 1](prepare-lakehouse-data.md#completion-check).

## Create the pump laps view

Use the [reviewed definition and ownership checks in Lab 2](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view). Preserve any existing view until its owner and source are confirmed.

## Verify the engineering evidence

Run this query in SQL Worksheet to check the Select AI output. The first eligible row is the lightest qualifying design. Keeping all rows lets you explain why A fails.

```sql
<copy>SELECT design, peak_pct, added_kg, source_id,
       CASE WHEN peak_pct <= 100 THEN 'ELIGIBLE' ELSE 'OVER LIMIT' END AS thermal_status
FROM aiel_sims
ORDER BY CASE WHEN peak_pct <= 100 THEN 0 ELSE 1 END, added_kg, design;</copy>
```

Expect B, C, then A. Confirm that B and C are eligible, B adds 0.4 kg, C adds 1.1 kg and the lighter A exceeds the limit. Keep the Select AI check pending if you used this query as a fallback. Return to the [sourcing decision](../01-03-recommend-design/recommend-design.md#task-2-compare-the-simulated-designs).

## Check the requirements

Run this query if the database agent is unavailable. Compare both rows with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf).

```sql
<copy>SELECT part_id, check_name, plan_id
FROM aiel_requirements
WHERE design = 'B'
ORDER BY check_name;</copy>
```

Expect two rows for `BRACKET-B` under `TP-B-01`. This confirms the required checks in SQL. Leave the agent trace unverified and continue to [Lab 3, Task 3](../01-03-recommend-design/recommend-design.md#task-3-save-your-workshop-2-handoff).
