# Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse

## Workshop brief

**Foundation 1 · Guided Sandbox workshop · 75 minutes.** DBAs, data managers and IT managers with basic SQL skills investigate an overheated Asterion Racing fuel pump. They leave with a reusable telemetry view and a sourced design recommendation.

## Learning outcomes

- **F1.1** Transform Iceberg telemetry and verify car 01, lap 46, at 138 °C with a 13 °C excess.
- **F1.2** Cite the observed pressure and flow and use Select AI and SQL to explain which design advances for sourcing.
- **F1.3** Save the exact learner-owned `AIEL_PUMP_LAPS` object and verify visibility in the assigned external catalog.

## Agenda and lab plan

| Minutes | Activity | Evidence |
| --- | --- | --- |
| 0–5 | Finished reference flow preview | Locate the case, lap and citation sources. |
| 5–20 | Run the prepared Data Transforms flow on Iceberg input | Compare source car `1` with text car `01` in the learner target. |
| 20–35 | Inspect Catalog, draft and save the SQL view | Verify 138 °C, 125 °C and 13 °C in the learner's schema. |
| 35–47 | Search the indexed report | Cite `ENG-RPT-01` for 3.2 bar and 74 L/h and explain the limit of the observation. |
| 47–60 | Review Select AI SQL and compare designs | A fails. B and C qualify. B adds 0.7 kg less and advances under `EC-204`. |
| 60–70 | Save the schema and view, check visibility | AIDP can discover the exact object in the learner's catalog. |
| 70–75 | Recap and recover | Reopen private checkpoint and retain the reservation. |

## Environment and prerequisites

Use one preprovisioned LiveLabs Sandbox per learner throughout the day. The facilitator prepares the Iceberg connection and data flow, the indexed report, the Select AI profile, the scoped catalog and the private checkpoint location. The learner owns the transform target and creates the shared view. [Facilitator setup](FACILITATOR.md)

## Authoring and review

The [Sandbox tutorial](lab.md) adapts the PeakGear Lakehouse activities and the Asterion engineering fixtures. Confirm the assigned Iceberg connection, target grants, Select AI profile, AI Assist and Data Transforms controls with the ordinary learner before publishing. The [SQL answer key](sql/check-evidence.sql) and prepared preview cover recovery.

## Validation handoff

Run the [paired handoff](../HANDOFF.md#first-integration-test) on the same reservation. Keep transform job evidence, view ownership and dependency, catalog binding, SQL tool result and Playground trace. Rehearse the report and Select AI checks and record segment times and facilitator intervention. Log prepared recovery separately from the live path.
