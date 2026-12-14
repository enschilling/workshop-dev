# Foundation Lab 2 workshop outline

Estimated Time: 10 minutes to review

### Objectives

- Review the learning outcomes, pacing and delivery dependencies.

## Workshop brief

Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform replaces WMS 12046 and also serves as the second session in the AI Builders Foundation track. DBAs, data managers and IT managers use a visual AIDP flow to connect Lakehouse data to an engineering decision. Attendees need basic SQL familiarity and an assigned, preprovisioned Sandbox.

## Learning outcomes

- **O1** Connect the prepared Lakehouse view through the reservation’s external catalog and verify a known lap by SQL.
- **O2** Build an editable flow with three SQL tools and a RAG tool, and demonstrate which records and documents support its answer.
- **O3** Explain how an ontology connects a design to its part and required checks, deploy a simulation ontology, create a Deep Insights Agent that uses it, and verify its comparison against SQL.
- **O4** Deploy the editable flow, verify its chat endpoint, and save both references under the existing learner identity for Foundation Session 3.

## Agenda

| Draft active time | Mode and activity | Observable result |
| --- | --- | --- |
| 5 min | Hands-on, access Workbench and tour the prepared resources | O1 · Assigned workspace, catalog, schema and AIEL_PUMP_LAPS located. |
| 30 min | Hands-on, build and test the flow | O1, O2 · Four tools connect. Lap 46 returns 138 °C, limit 125 °C and delta 13 °C. |
| 15 min | Guided walkthrough and hands-on checks | O2, O3 · BRACKET-B, both physical checks and TP-B-01. |
| 10–15 min | Hands-on, create and deploy a simulation ontology and create an agent | O3 · Learner’s agent uses the deployed simulation ontology. |
| 5 min | Hands-on, compare A/B/C in Thinking mode | O3 · Three simulated peaks match SQL. B qualifies and adds 0.7 kg less than C. |
| 15 min | Hands-on, deploy and invoke the Agent Flow | O4 · Deployed Chat endpoint answers the Design B requirements question. |
| 5 min | Hands-on, save and verify handoff | O4 · Learner, schema, view, catalog, editable flow and endpoint. |

Active work totals 85–90 minutes. During manual review, measure time waiting for ontology services and deployment separately. The 75-minute delivery target remains open for pacing decisions.

## Environment and prerequisites

Use a preprovisioned LiveLabs Sandbox. The core baseline is a scoped Lakehouse schema and external catalog, an AIDP workspace with active AI Compute and an available model, and one knowledge base with three indexed PDFs. The facilitator supplies the authenticated endpoint client and stages the requirements ontology. Learners need scoped access to create and deploy their own simulation ontology and create a Deep Insights Agent. Allow compute warmup and ingestion before the session. Use the prepared data for standalone delivery or verify and reuse a compatible Foundation Session 1 view in a shared track reservation. [Facilitator setup](FACILITATOR.md)

## Authoring and review

The December 9 Foundation brief and developer kit define the racing story and handoff. The current WMS 12046 supplies the Agent Flow construction and deployment sequence. The [attendee guide](pilot-guide.md) carries the complete replacement path. Lab 2 includes student creation and deployment of the simulation ontology and creation and testing of a Deep Insights Agent. Open decisions are event model and compute selections, visibility of deployed ontology diagram controls for the attendee role, and the final authenticated client and checkpoint location. The fallback uses a labeled prepared graph and simulation comparison, plus a learner-scoped editable flow if wiring needs recovery.

## Validation handoff

Use the [OCI rehearsal run sheet](OCI-REHEARSAL.md). Start with the scoped external catalog and indexed test plan. A pilot passes when a standard attendee can complete the route in the slot, return a grounded result from the deployed endpoint, and reopen and redeploy the same flow in Foundation Session 3. Capture screenshots from the validated attendee account and record observed labels and timing.


## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
