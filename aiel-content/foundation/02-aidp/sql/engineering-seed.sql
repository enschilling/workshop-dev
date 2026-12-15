CREATE TABLE aiel_pump_source (case_id VARCHAR2(40), car_id VARCHAR2(8), lap_no INTEGER, pump_temp_c NUMBER, limit_c NUMBER, pressure_bar NUMBER, flow_lph NUMBER, PRIMARY KEY(case_id,car_id,lap_no));
INSERT INTO aiel_pump_source VALUES ('ASTERION-R1','01',46,138,125,3.2,74);
CREATE TABLE aiel_sims (design VARCHAR2(8) PRIMARY KEY, peak_pct NUMBER, added_kg NUMBER, source_id VARCHAR2(30));
INSERT INTO aiel_sims VALUES ('A',112,0,'SIM-A');
INSERT INTO aiel_sims VALUES ('B',96,0.4,'SIM-B');
INSERT INTO aiel_sims VALUES ('C',94,1.1,'SIM-C');
CREATE TABLE aiel_requirements (design VARCHAR2(8), part_id VARCHAR2(30), check_name VARCHAR2(40), plan_id VARCHAR2(30), PRIMARY KEY(design,check_name));
INSERT INTO aiel_requirements VALUES ('B','BRACKET-B','Mounting inspection','TP-B-01');
INSERT INTO aiel_requirements VALUES ('B','BRACKET-B','Leak test','TP-B-01');
