# Lakehouse SQL reference

## Prepared evidence

Use these results to follow the five-minute preview if the reference flow is unavailable.

| Question | Expected result |
| --- | --- |
| What happened on car 01, lap 46? | `get_pump_lap` reads `AIEL_PUMP_LAPS`. The measured 138 °C exceeds the 125 °C limit by 13 °C. `ENG-RPT-01` reports 3.2 bar and 74 L/h. |
| Which design advances? | `SIM-A` at 112% fails. `SIM-B` at 96% adds 0.4 kg and `SIM-C` at 94% adds 1.1 kg. B adds 0.7 kg less and advances for sourcing under `EC-204` in `SPEC-B`. |
| What changes and what must be checked? | `SPEC-B` describes the revised mounting bracket, `BRACKET-B` in the requirements. `TP-B-01` requires mounting inspection and leak test for every completed kit before engineering release. |

## SQL transform

Use this recovery only after the facilitator confirms the flow has stopped and the target belongs to your assigned schema. In SQL Worksheet, rerun the [source check](prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). If the source is readable, run this mapping once. It keeps the supplied car identifier as text and updates existing rows by case, car and lap.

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
    (s.case_id, s.car_id, s.lap_no, s.pump_temp_c, s.limit_c, s.pressure_bar, s.flow_lph);
COMMIT;</copy>
```

Return to the [target checks in Task 2](prepare-lakehouse-data.md#task-2-run-the-iceberg-transform) and record **SQL recovery**. If Iceberg is unavailable, ask the facilitator for the single supplied lap in your assigned schema. Record **prepared row** and leave the mapping and nine-lap checks pending.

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

Expect B, C, then A. Return to the [sourcing decision](../01-03-recommend-design/recommend-design.md#task-2-compare-the-simulated-designs).

## Check the requirements

Run this query if the database agent is unavailable. Compare both rows with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf).

```sql
<copy>SELECT part_id, check_name, plan_id
FROM aiel_requirements
WHERE design = 'B'
ORDER BY check_name;</copy>
```

Expect two rows for `BRACKET-B` under `TP-B-01`. This confirms the required checks in SQL. Leave the agent trace unverified and continue to [Lab 3, Task 3](../01-03-recommend-design/recommend-design.md#task-3-find-your-view-in-aidp).
