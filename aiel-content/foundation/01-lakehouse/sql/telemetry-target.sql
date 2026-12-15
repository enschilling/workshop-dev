-- Run once in the assigned learner schema before the workshop.
CREATE TABLE aiel_pump_transformed (
    case_id VARCHAR2(40) NOT NULL,
    car_id VARCHAR2(8) NOT NULL,
    lap_no INTEGER NOT NULL,
    pump_temp_c NUMBER NOT NULL,
    limit_c NUMBER NOT NULL,
    pressure_bar NUMBER NOT NULL,
    flow_lph NUMBER NOT NULL,
    PRIMARY KEY (case_id, car_id, lap_no)
);
