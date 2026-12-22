CREATE TABLE aiel_pump_source (case_id VARCHAR2(40), car_id VARCHAR2(8), lap_no INTEGER, pump_temp_c NUMBER, limit_c NUMBER, pressure_bar NUMBER, flow_lph NUMBER, PRIMARY KEY(case_id,car_id,lap_no));
CREATE TABLE aiel_sims (design VARCHAR2(8) PRIMARY KEY, peak_pct NUMBER, added_kg NUMBER, source_id VARCHAR2(30));
INSERT INTO aiel_sims VALUES ('A',112,0,'SIM-A');
INSERT INTO aiel_sims VALUES ('B',96,0.4,'SIM-B');
INSERT INTO aiel_sims VALUES ('C',94,1.1,'SIM-C');
CREATE TABLE aiel_requirements (design VARCHAR2(8), part_id VARCHAR2(30), check_name VARCHAR2(40), plan_id VARCHAR2(30), PRIMARY KEY(design,check_name));
INSERT INTO aiel_requirements VALUES ('B','BRACKET-B','Mounting inspection','TP-B-01');
INSERT INTO aiel_requirements VALUES ('B','BRACKET-B','Leak test','TP-B-01');
CREATE TABLE aiel3_kits (
    kit_id VARCHAR2(40) PRIMARY KEY,
    design_id VARCHAR2(8) NOT NULL,
    install_ref VARCHAR2(40) NOT NULL
);
CREATE TABLE aiel3_results (
    kit_id VARCHAR2(40) REFERENCES aiel3_kits (kit_id),
    check_name VARCHAR2(40),
    result_id VARCHAR2(40) NOT NULL,
    status VARCHAR2(8) NOT NULL CHECK (status IN ('PASS','FAIL')),
    PRIMARY KEY (kit_id, check_name)
);
INSERT INTO aiel3_kits VALUES ('KIT-B-01','B','INSTALL-01');
INSERT INTO aiel3_kits VALUES ('KIT-B-02','B','INSTALL-02');
INSERT INTO aiel3_kits VALUES ('KIT-B-03','B','INSTALL-03');
INSERT INTO aiel3_kits VALUES ('KIT-B-04','B','INSTALL-04');
INSERT INTO aiel3_results VALUES ('KIT-B-01','Mounting inspection','INS-01','PASS');
INSERT INTO aiel3_results VALUES ('KIT-B-01','Leak test','LEAK-01','PASS');
INSERT INTO aiel3_results VALUES ('KIT-B-02','Leak test','LEAK-02','PASS');
INSERT INTO aiel3_results VALUES ('KIT-B-03','Mounting inspection','INS-03','PASS');
INSERT INTO aiel3_results VALUES ('KIT-B-04','Mounting inspection','INS-04','PASS');
INSERT INTO aiel3_results VALUES ('KIT-B-04','Leak test','LEAK-04','FAIL');
COMMIT;

CREATE VIEW aiel3_results_late AS
SELECT kit_id, check_name, result_id, status FROM aiel3_results
UNION ALL
SELECT 'KIT-B-02', 'Mounting inspection', 'INS-02-LATE', 'PASS' FROM dual;
