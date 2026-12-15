# AI Builders Foundation handoff

Run both workshops in one preprovisioned LiveLabs Sandbox per attendee. Keep the same reservation, learner identity and Lakehouse schema for the entire day. See the [Lakehouse workshop](01-lakehouse/workshops/sandbox/index.html), the [AIDP workshop](02-aidp/workshops/sandbox/index.html) and the [targeted validation record](02-aidp/SESSION_CHECKPOINT.md). This staging build adapts WMS 12046. The separate source workshop remains the reference.

## First integration test

1. Open an ordinary learner's reservation with an empty [private checkpoint](learner-checkpoint.json). In Lakehouse, verify that the learner's schema has no `AIEL_PUMP_LAPS`. Capture the actual Iceberg source and a successful Data Transforms run writing `AIEL_PUMP_TRANSFORMED`.
2. As the learner, [create and verify the view](01-lakehouse/lab.md#3-create-and-verify-the-view), then save the actual learner, case, schema and view. Record the view owner, dependency on `AIEL_PUMP_TRANSFORMED`, columns and result.
3. Reopen that reservation in AIDP. Refresh its Oracle Autonomous AI Lakehouse external catalog if the view is absent. In `get_pump_lap` verify the catalog, schema and SQL point to the saved view. Run the tool with `ASTERION-R1`, text `01` and integer `46`. Expect `01 | 46 | 138 | 125 | 13`. Run the lap question in Playground and inspect the traced tool call. Record both the object binding and result. A row from the seeded recovery source is evidence for recovery only.
4. Keep the reservation and saved checkpoint through the break. Resume with the same learner and preserve the original checkpoint values when adding the catalog, flow and endpoint.

| Boundary | Private checkpoint | Result |
| --- | --- | --- |
| Lakehouse → AIDP | `learner_id`, `case_id`, `review_id`, `foundation.schema`, `foundation.view`, `foundation.telemetry_path` | AIDP traces its answer to the exact learner-owned `AIEL_PUMP_LAPS`. |
| AIDP → Tech Trek | Add `foundation.external_catalog`, `flow_ref` and `endpoint` | Reopen the editable flow from the checkpoint and invoke the saved deployed endpoint as the learner. |

## Engineering decision and workshop timing

Lakehouse uses the observed lap and `ENG-RPT-01`, then checks the simulated designs with Select AI and SQL. A exceeds the limit at 112%. B at 96% and C at 94% both qualify. B adds 0.4 kg versus C's 1.1 kg and advances for sourcing under `EC-204`. The AIDP agent uses SQL, `SPEC-B` and the current `TP-B-01` to identify `BRACKET-B`, mounting inspection and leak test for each completed kit before engineering release.

Both guides target 75 minutes, including Lakehouse's opening five-minute finished-product preview. AIDP moves the 85–90 minute draft's ontology and Deep Insights authoring into facilitator prep and a separate live validation run. Require the learner's own four-tool flow, sourced decision, saved checkpoint, editable reopen and authenticated call. Consult the [rehearsal run sheet](02-aidp/OCI-REHEARSAL.md) for live gates and timing. Record the outcome of each prepared recovery separately.

The handoff ends at the verified editable flow and callable endpoint. Keep both available for Tech Trek.
