-- Run each statement in the assigned learner's Lakehouse schema.
-- These read-only checks use the AIEL Foundation 2 developer kit's identifiers.

SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
FROM AIEL_PUMP_LAPS
WHERE case_id = 'ASTERION-R1'
  AND car_id = '01'
  AND lap_no = 46;

SELECT design, peak_pct, added_kg, source_id
FROM aiel_sims
ORDER BY design;

SELECT part_id, check_name, plan_id
FROM aiel_requirements
WHERE design = 'B'
ORDER BY check_name;
