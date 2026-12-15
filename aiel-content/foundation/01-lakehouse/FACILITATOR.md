# Lakehouse facilitator setup

Give each learner their Lakehouse login, schema, Data Transforms project and flow, Select AI profile, AIDP workspace and external catalog, and private checkpoint location. Prewarm services before the 75-minute workshop. Keep both labs in the same reservation until the endpoint handoff is complete.

## Stage a learner reservation

1. Publish the [Iceberg fixture](sql/iceberg-fixture.spark.sql) in the approved Spark catalog and namespace. Register it as a readable Oracle external table named `AIEL_PUMP_ICEBERG` for the learner. Verify the one raw key in Oracle SQL. The PeakGear `adb/ai-over-lakehouse/connect-sources` exercise is a reference for Iceberg catalog connection setup. [Oracle Data Studio connection options](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/work-with-connections.html)
2. Create the [empty target](sql/telemetry-target.sql) in the learner schema. Run the [engineering seed](../02-aidp/sql/engineering-seed.sql) once in the same schema for `AIEL_SIMS`, `AIEL_REQUIREMENTS` and the reserved recovery source `AIEL_PUMP_SOURCE`. Commit the seed. Leave `AIEL_PUMP_LAPS` absent for the learner to create.
3. Configure one Data Transforms project and flow per reservation. Import the source and target into the Lakehouse connection. Filter the trimmed case to `ASTERION-R1`. Map `case_id` using `TRIM`, `car_number` to `car_id` using `LPAD(TRIM(car_number), 2, '0')`, and lap and four numeric measurements to the corresponding target columns. Use insert/update on `case_id, car_id, lap_no` so rerunning preserves one canonical row. See the [executable SQL mapping](sql/telemetry-transform.sql). Validate and save the flow, verify learner access and supply the actual name. [Oracle Data Transforms data flows](https://docs.oracle.com/en/database/data-integration/data-transforms/using/data-flows2.html)
4. Stage the [indexed report excerpt](sql/index-report.sql) with approved Oracle Text privileges. Check the lab query returns `ENG-RPT-01`. Provision a learner-accessible Select AI profile scoped to `AIEL_SIMS`. Rehearse `DBMS_CLOUD_AI.GENERATE` and confirm availability of AI Assist. [Oracle DBMS_CLOUD_AI package](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/dbms-cloud-ai-package.html)
5. Prepare the [AIDP resources](../02-aidp/FACILITATOR.md). Confirm the catalog's mapped database identity can discover and select a view created in the learner's schema. If it connects as another database principal, arrange SELECT on the new view for that principal and confirm catalog permissions. Use a second reservation to verify isolation.
6. Run the [first integration test](../HANDOFF.md#first-integration-test) in a fresh reservation. Capture the transform job, `USER_DEPENDENCIES`, exact catalog/schema/view, tool call and response. Test a nonexistent lap for an empty result. Record active time, waits and assistance.

## Prepared evidence

Show the reference flow and trace in the five-minute preview when available. Use this prepared evidence if the reference flow is unavailable.

| Question | Expected result |
| --- | --- |
| What happened on car 01, lap 46? | `get_pump_lap` reads `AIEL_PUMP_LAPS`. The measured 138 °C exceeds the 125 °C limit by 13 °C. `ENG-RPT-01` reports 3.2 bar and 74 L/h. |
| Which design advances? | `SIM-A` at 112% fails. `SIM-B` at 96% adds 0.4 kg and `SIM-C` at 94% adds 1.1 kg. B adds 0.7 kg less and advances for sourcing under `EC-204` in `SPEC-B`. |
| What changes and what must be checked? | `SPEC-B` describes the revised mounting bracket, `BRACKET-B` in the requirements. `TP-B-01` requires mounting inspection and leak test for every completed kit before engineering release. |

## Telemetry recovery

When Iceberg is readable, run the SQL mapping and log `sql_iceberg_recovery`. When Iceberg is unavailable, copy the canonical row from the recovery source into the learner target, then have the learner create their view normally.

```sql
INSERT INTO aiel_pump_transformed
    (case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph)
SELECT s.case_id, s.car_id, s.lap_no, s.pump_temp_c, s.limit_c, s.pressure_bar, s.flow_lph
FROM aiel_pump_source s
WHERE s.case_id = 'ASTERION-R1' AND s.car_id = '01' AND s.lap_no = 46
  AND NOT EXISTS (
      SELECT 1 FROM aiel_pump_transformed t
      WHERE t.case_id = s.case_id AND t.car_id = s.car_id AND t.lap_no = s.lap_no
  );
COMMIT;
```

Log `seed_recovery` and the affected private checkpoint. AIDP still binds to the learner's exact view. Check the dependency before carrying it forward.
