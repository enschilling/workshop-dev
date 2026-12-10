# Foundation Lab 2 workshop outline

## Workshop brief

Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform is the second 75-minute session in the AI Builders Foundation track. DBAs, data managers and IT managers use a visual AIDP flow to connect Lakehouse data to an engineering decision. Attendees should understand basic SQL and have a Lab 1 checkpoint or a scoped recovery view.

## Learning outcomes

- **O1** Connect the Lab 1 Lakehouse view through the reservation’s external catalog and verify a known lap by SQL.
- **O2** Build an editable flow with three SQL tools and a RAG tool, and demonstrate which records and documents support its answer.
- **O3** Trace Design B to its part and required checks, and validate a Deep Insights design comparison against SQL.
- **O4** Deploy the editable flow, verify its chat endpoint, and save both references under the existing learner identity for Lab 3.

## Agenda

| Minutes | Mode and activity | Observable result |
| --- | --- | --- |
| 0–5 | Hands-on, reconnect the Lab 1 view | O1 · Correct catalog, schema and AIEL_PUMP_LAPS. |
| 5–35 | Hands-on, build and test the flow | O1, O2 · Car 01 at lap 46 returns 138 °C, limit 125 °C and delta 13 °C. Four tools are connected. |
| 35–50 | Guided walkthrough and hands-on checks | O2, O3 · BRACKET-B, both physical checks and TP-B-01. |
| 50–55 | Facilitated Deep Insights demo | O3 · Three simulated peaks match SQL. B qualifies and adds 0.7 kg less than C. |
| 55–70 | Hands-on, deploy and invoke | O4 · Deployed Chat endpoint answers the Design B requirements question. |
| 70–75 | Hands-on, save and verify handoff | O4 · Same learner, editable flow, endpoint and original Lab 1 fields. |

## Environment and prerequisites

Use one preprovisioned LiveLabs Sandbox per learner across the Foundation track. The facilitator stages the Lakehouse, AIDP workspace and AI Compute, external catalog, indexed engineering PDFs, ontology, Deep Insights agent and an authenticated endpoint client. Allow compute warmup and ingestion before the session. For an independent rehearsal, use the supplied recovery seed in a new test schema and record that Lab 1's transform ran outside this rehearsal. Preserve the participant reservation for Lab 3. The environment owner handles test-only resource cleanup after the handoff is verified. [Facilitator setup](FACILITATOR.md)

## Authoring and review

The December 9 Foundation brief and developer kit define the racing story and handoff. WMS 12046 supplies the Agent Flow construction and deployment sequence. The [attendee guide](pilot-guide.md) carries the complete Lab 2 path. Open decisions are the new WMS ID, event model and compute selections, visibility of deployed ontology diagram controls for the attendee role, and the final authenticated client and checkpoint location. The fallback uses a labeled prepared graph and simulation comparison, plus a learner-scoped editable flow if wiring needs recovery.

## Validation handoff

Use the [OCI rehearsal run sheet](OCI-REHEARSAL.md). Start with the scoped external catalog and indexed test plan. A pilot passes when a standard attendee can complete the route in the slot, return a grounded result from the deployed endpoint, and reopen and redeploy the same flow in Lab 3. Capture screenshots from the validated attendee account and record observed labels and timing.
