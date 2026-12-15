-- Run in the facilitator's already-configured Iceberg Spark catalog and namespace.
-- The calibration fixture is the canonical observation from ENG-RPT-01.
CREATE TABLE IF NOT EXISTS aiel_pump_iceberg USING iceberg AS
SELECT 'ASTERION-R1' AS case_id, '1' AS car_number, 46 AS lap_no,
       138 AS pump_temp_c, 125 AS limit_c,
       CAST(3.2 AS DECIMAL(4,1)) AS pressure_bar, 74 AS flow_lph;
