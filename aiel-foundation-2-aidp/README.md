# Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

**AI Experience Live Phase II · AI Builders Foundation · Lab 2 · 75 minutes · WMS ID TBD**

Use the Lakehouse view you made in Lab 1 to build and deploy an AIDP agent for Asterion Racing. The agent explains why Design B was approved for sourcing, which part changes, and which checks each kit requires. In Lab 3, you reopen the same agent and extend it to identify missing test records.

- [LiveLabs draft entry point](workshops/sandbox/index.html)
- [Workshop outline](WORKSHOP_OUTLINE.md)
- [Attendee guide](pilot-guide.md) and [Lab 3 handoff](lab-3-handoff.md)
- [Facilitator setup and answer key](FACILITATOR.md)
- [OCI rehearsal and screenshot run sheet](OCI-REHEARSAL.md)

## Session plan

| Minutes | Attendee action | Evidence or output |
| --- | --- | --- |
| 0–5 | Reopen the Lab 1 checkpoint and locate its Lakehouse view in AIDP. | Assigned catalog, schema and `AIEL_PUMP_LAPS`. |
| 5–35 | Create a flow and connect three Oracle SQL tools and one RAG tool. | Editable flow. Car 01, lap 46 returns 138 °C against the 125 °C limit. |
| 35–50 | Follow Design B through the prepared ontology and verify document citations in the Playground. | Revised bracket `BRACKET-B` and `TP-B-01`, which requires a mounting inspection and leak test for every kit. |
| 50–55 | Observe a prepared Deep Insights comparison. | B and C meet the thermal limit. B adds 0.4 kg and C adds 1.1 kg. |
| 55–70 | Deploy the Agent Flow and verify its chat endpoint. | Deployed flow and grounded answer to what Design B requires. |
| 70–75 | Save the Lab 2 checkpoint and open the Lab 3 landing page. | Same learner, catalog, schema, view, editable flow reference, and endpoint. |

## Scope and reuse

WMS 12046 supplies the Workbench sequence for attaching AI Compute, wiring the Chat Trigger and Executor, adding three Oracle SQL tools and one RAG tool, inspecting Playground evidence, and deploying the flow. The December 9 kickoff, track proposal, and Foundation 2 Developer Kit supply the Asterion story, lab timing, fixtures and integration contract. The room pre-provisions compute, access, indexed documents and the ontology. The learner configures the Agent Flow and owns its deployment. Deep Insights is a five-minute comparison using a prepared agent. Lab 3 adds the lookup against the pre-release kit ledger.

[WMS 12046 Construction Engineering reference](https://oracle-livelabs.github.io/analytics-ai/ai-dataplatform-agent-flow-entertainment/workshops/consteng/index.html)

## Readiness

The guide and local fixture checks support the planned path. The event sandbox still needs to verify the Lab 1 view through the assigned external catalog, the three SQL bindings and RAG chunk citations, ontology and Deep Insights visibility, the deployed endpoint and edit/redeploy continuity for Lab 3. Confirm ontology and Deep Insights access in the event region with Product Management. [Oracle Deep Insights Agents documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent.html#AIDUG-GUID-0A717895-CE2A-4456-84C2-964A572644EA)
