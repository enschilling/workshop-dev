-- Stage in the learner schema with the approved Oracle Text privileges.
CREATE TABLE aiel_report_passages (
    report_id VARCHAR2(30) PRIMARY KEY,
    passage VARCHAR2(1000) NOT NULL
);

INSERT INTO aiel_report_passages (report_id, passage)
VALUES ('ENG-RPT-01',
    'At car 01, lap 46, fuel-pump temperature was 138 °C versus a 125 °C operating limit. Pressure fell to 3.2 bar and flow to 74 L/h. Both cars reduced power. These observations support investigation; the trace alone does not establish a mechanical root cause.');
COMMIT;

CREATE INDEX aiel_report_text_idx
    ON aiel_report_passages (passage) INDEXTYPE IS CTXSYS.CONTEXT;
