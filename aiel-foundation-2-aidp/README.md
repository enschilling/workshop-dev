# Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

**WMS 12046 replacement draft · AI Builders Foundation Session 2 · 75 minutes**

Start with an assigned LiveLabs Sandbox and a prepared Lakehouse view. Build and deploy an AIDP agent that explains why Asterion Racing selected Design B, which part changes, and which checks each kit requires. Attendees who bring a compatible view from Foundation Session 1 may keep using it. In Foundation Session 3, learners in the track reopen the same agent to identify missing test records.

- [LiveLabs draft entry point](workshops/sandbox/index.html)
- [Workshop outline](WORKSHOP_OUTLINE.md)
- [Attendee guide](pilot-guide.md) and [Foundation Session 3 handoff](lab-3-handoff.md)
- [Facilitator setup and answer key](FACILITATOR.md)
- [OCI rehearsal and screenshot run sheet](OCI-REHEARSAL.md)

## Session plan

| Minutes | Attendee action | Evidence or output |
| --- | --- | --- |
| 0–5 | Open the assigned reservation and verify the prepared Lakehouse view in AIDP. | Assigned catalog, schema and `AIEL_PUMP_LAPS`. |
| 5–35 | Create a flow and connect three Oracle SQL tools and one RAG tool. | Editable flow. Car 01, lap 46 returns 138 °C against the 125 °C limit. |
| 35–50 | Follow Design B through the prepared ontology and verify document citations in the Playground. | Revised bracket `BRACKET-B` and `TP-B-01`, which requires a mounting inspection and leak test for every kit. |
| 50–55 | Observe a prepared Deep Insights comparison. | B and C meet the thermal limit. B adds 0.4 kg and C adds 1.1 kg. |
| 55–70 | Deploy the Agent Flow and verify its chat endpoint. | Deployed flow and grounded answer to what Design B requires. |
| 70–75 | Save the Lab 2 checkpoint and open the Foundation Session 3 landing page. | Same learner, catalog, schema, view, editable flow reference, and endpoint. |

## Scope and reuse

This revision replaces the current WMS 12046 workshop and reuses its Workbench build sequence. The default Sandbox has a scoped Lakehouse schema and external catalog, active AI Compute with an available model, and a knowledge base with three indexed PDFs. Stage the ontology and Deep Insights demo agent for the guided segment when the reservation supports them. Use the prepared evidence fallback when needed. Learners build and deploy the four-tool Agent Flow in the session.

[Current WMS 12046 reference](https://oracle-livelabs.github.io/analytics-ai/ai-dataplatform-agent-flow-entertainment/workshops/consteng/index.html)

## Readiness

The first live rehearsal should use a fresh reservation and the preseeded data. Verify the view through the assigned external catalog, the three SQL bindings and RAG chunk citations, ontology and Deep Insights visibility, the deployed endpoint, and the handoff saved by a first-time attendee. [OCI rehearsal run sheet](OCI-REHEARSAL.md)
