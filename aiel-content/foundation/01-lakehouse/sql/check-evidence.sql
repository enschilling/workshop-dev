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
