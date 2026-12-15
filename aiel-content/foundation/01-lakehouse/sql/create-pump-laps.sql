-- Run as the assigned learner after AIEL_PUMP_TRANSFORMED is populated.
CREATE VIEW aiel_pump_laps
    (case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph, delta_c)
AS
SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph,
       pump_temp_c - limit_c
FROM aiel_pump_transformed;
