# Foundation WMS 12255 facilitator guide

## Prepare the reservation

Use one continuing Sandbox by default. For direct joiners, assign a prepared Sandbox with a learner-owned SQL schema and an editable copy of the Workshop 2 flow with active compute, all four original tools, an indexed TP-B-01, and the assigned external catalog. Provide the exact region, compartment, database login, schema, workspace, flow, and approved OpenAI entry point. Confirm the OpenAI interface and class access before delivery. During an interruption, give learners the worked query as a prepared suggestion to review and record that substitution.

Stage the two ledger tables and late-results view below in the assigned fixture schema. On a continuing reservation, stage them alongside the existing sources. Leave `AIEL_PUMP_LAPS` and the original agent tools intact. If `AIEL_REQUIREMENTS` already exists, verify it contains exactly the two Design B rows below for the exercise. Use the setup for `AIEL_REQUIREMENTS` only when that table is absent in a standalone schema. Where the workshop database uses a separate fixture owner, expose these objects in the SQL Worksheet and the AIDP catalog with the assigned schema bindings and SELECT access. The tool’s database principal should have only the needed read access to the ledger. Verify both results sources through the tool identity before class. Run the DDL once per prepared scope.

## Prepare the standalone requirements rows

```sql
CREATE TABLE aiel_requirements (
    design VARCHAR2(8) NOT NULL,
    part_id VARCHAR2(40) NOT NULL,
    check_name VARCHAR2(40) NOT NULL,
    plan_id VARCHAR2(40) NOT NULL,
    PRIMARY KEY (design, check_name)
);
INSERT INTO aiel_requirements VALUES ('B','BRACKET-B','Mounting inspection','TP-B-01');
INSERT INTO aiel_requirements VALUES ('B','BRACKET-B','Leak test','TP-B-01');
COMMIT;
```

## Prepare the ledger and the late-result snapshot

```sql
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
```

## Worked answer

Use the SELECT below as a prepared suggestion. For Lakehouse, prefix the SELECT with `CREATE OR REPLACE VIEW aiel3_readiness AS` and assign `'B'` to the design filter in place of `:design`. Query the view with an explicit ordering. For AIDP, replace `:design` with the SQL node’s `{{design}}` parameter and use a final `ORDER BY k.kit_id, q.check_name`.

```sql
SELECT k.kit_id, q.check_name, q.plan_id, r.result_id,
       CASE WHEN r.kit_id IS NULL THEN 'MISSING' ELSE r.status END AS status
FROM aiel3_kits k
JOIN aiel_requirements q ON q.design = k.design_id
LEFT JOIN aiel3_results r
  ON r.kit_id = k.kit_id AND r.check_name = q.check_name
WHERE k.design_id = :design
```

The exact expected set is in the [verification chapter](../03-03-verify-and-reset/verify-and-reset.md#task-1-verify-the-original-result). The late snapshot changes only KIT-B-02 mounting inspection. Reset by restoring the original source in the learner view or tool and rerunning. No ledger DML is needed. For another learner, use a separate editable scope or the event operator’s prepared starter.

## Facilitate and validate

| Minutes | Activity |
| --- | --- |
| 0–8 | Briefing, starter access, OpenAI check, and route choice |
| 8–18 | Inspect baseline and predict a missing row |
| 18–30 | Ask OpenAI for a plan, inspect output grain and join assumptions |
| 30–50 | Apply one SQL change. At minute 45 offer the worked query with the two result join keys omitted if a learner is blocked. |
| 50–67 | Verify the original rows, late result, reset, and original plan citation |
| 67–70 | Pair demo |
| 70–75 | Recap and save |

Pilot both routes for continuing learners and direct joiners. Capture original, late and reset results, the AIDP input and row trace, the original RAG citation, any recovery intervention, and the time per segment. Confirm read access, learner isolation, late snapshot visibility, OpenAI availability and event-region features. Keep placeholders and author notes out of the learner navigation. Event operators handle reservation cleanup. Redeployment of the modified flow is outside the timed exercise.
