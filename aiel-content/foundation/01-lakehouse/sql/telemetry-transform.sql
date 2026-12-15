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
