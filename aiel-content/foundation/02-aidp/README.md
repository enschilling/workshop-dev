# Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

**AI Builders Foundation Workshop 2 · 75-minute target · Sandbox**

Reopen the day's assigned Sandbox. Build an AIDP agent that queries the exact Lakehouse view you saved, explains why Design B advances for sourcing, and cites which part and physical checks each kit requires.

- [LiveLabs Sandbox](workshops/sandbox/index.html)
- [Attendee guide](pilot-guide.md) and [handoff](lab-3-handoff.md)
- [Facilitator setup](FACILITATOR.md), [rehearsal run sheet](OCI-REHEARSAL.md) and [current validation evidence](SESSION_CHECKPOINT.md)

| Minutes | Activity | Attendee evidence |
| --- | --- | --- |
| 0–5 | Reopen the same Sandbox and confirm the saved lap view | Match the checkpoint to the catalog, schema and view. |
| 5–35 | Build and test three SQL tools and one RAG tool | The first tool reads the exact saved view and returns 138 °C, 125 °C and 13 °C for car 01, lap 46. |
| 35–50 | Run both Playground questions and inspect citations | B advances for sourcing. The agent cites the revised bracket and both required checks. |
| 50–60 | Trace the prepared ontology and compare designs in Deep Insights | Match the relationships and Thinking comparison to SQL. |
| 60–70 | Deploy and save the checkpoint, reopen and call from it | The same editable flow opens and the saved endpoint returns a grounded response. |
| 70–75 | Record results, recover and recap | The private checkpoint is ready for Tech Trek. |

The earlier draft estimated 85–90 active minutes plus waits. The 75-minute pilot prewarms compute, catalog and indexes and uses a prepared ontology and Deep Insights Agent. Live enrichment, the Thinking comparison, the saved endpoint invocation and first-time attendee timing have separate pass criteria.

The standalone WMS 12046 rehearsal can use the scoped prepared view. For the paired track, the attendee's own Lakehouse view is the normal input. [WMS 12046 source](https://oracle-livelabs.github.io/analytics-ai/ai-dataplatform-agent-flow-entertainment/workshops/consteng/index.html)
