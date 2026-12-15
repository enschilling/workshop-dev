# Lakehouse SQL reference

## Prepared evidence

Use these results to follow the five-minute preview if the reference flow is unavailable.

| Question | Expected result |
| --- | --- |
| What happened on car 01, lap 46? | `get_pump_lap` reads `AIEL_PUMP_LAPS`. The measured 138 °C exceeds the 125 °C limit by 13 °C. `ENG-RPT-01` reports 3.2 bar and 74 L/h. |
| Which design advances? | `SIM-A` at 112% fails. `SIM-B` at 96% adds 0.4 kg and `SIM-C` at 94% adds 1.1 kg. B adds 0.7 kg less and advances for sourcing under `EC-204` in `SPEC-B`. |
| What changes and what must be checked? | `SPEC-B` describes the revised mounting bracket, `BRACKET-B` in the requirements. `TP-B-01` requires mounting inspection and leak test for every completed kit before engineering release. |

## SQL transform

```sql
-- Executes the same mapping in SQL if the Data Transforms UI cannot run.
-- AIEL_PUMP_ICEBERG must resolve to the assigned Iceberg external table.
MERGE INTO aiel_pump_transformed t
USING (
    SELECT TRIM(case_id) AS case_id,
           CAST(LPAD(TRIM(car_number), 2, '0') AS VARCHAR2(8)) AS car_id,
           CAST(lap_no AS INTEGER) AS lap_no,
           CAST(pump_temp_c AS NUMBER) AS pump_temp_c,
           CAST(limit_c AS NUMBER) AS limit_c,
           CAST(pressure_bar AS NUMBER) AS pressure_bar,
           CAST(flow_lph AS NUMBER) AS flow_lph
    FROM aiel_pump_iceberg
    WHERE TRIM(case_id) = 'ASTERION-R1'
) s
ON (t.case_id = s.case_id AND t.car_id = s.car_id AND t.lap_no = s.lap_no)
WHEN MATCHED THEN UPDATE SET
    t.pump_temp_c = s.pump_temp_c, t.limit_c = s.limit_c,
    t.pressure_bar = s.pressure_bar, t.flow_lph = s.flow_lph
WHEN NOT MATCHED THEN INSERT
    (case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph)
VALUES
    (s.case_id, s.car_id, s.lap_no, s.pump_temp_c, s.limit_c, s.pressure_bar, s.flow_lph);
COMMIT;
```

## Create the pump laps view

```sql
-- Run as the assigned learner after AIEL_PUMP_TRANSFORMED is populated.
CREATE VIEW aiel_pump_laps
    (case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph, delta_c)
AS
SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph,
       pump_temp_c - limit_c
FROM aiel_pump_transformed;
```

## Verify the engineering evidence

```sql
SELECT SYS_CONTEXT('USERENV', 'SESSION_USER') AS learner_schema FROM dual;

SELECT referenced_owner, referenced_name
FROM user_dependencies
WHERE name = 'AIEL_PUMP_LAPS' AND type = 'VIEW'
  AND referenced_name = 'AIEL_PUMP_TRANSFORMED';

SELECT car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph, delta_c
FROM aiel_pump_laps
WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46 AND delta_c > 0;

SELECT design, peak_pct, added_kg, source_id
FROM aiel_sims
ORDER BY design;

SELECT design, peak_pct, added_kg, source_id
FROM aiel_sims
WHERE peak_pct <= 100
ORDER BY added_kg, design;
```
