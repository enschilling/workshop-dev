# Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

**WMS 12046 replacement draft · AI Builders Foundation Session 2 · 75-minute delivery target**

Start with an assigned LiveLabs Sandbox and a prepared Lakehouse view. Build and deploy an AIDP agent that explains why Asterion Racing selected Design B, which part changes, and which checks each kit requires. Attendees who bring a compatible view from Foundation Session 1 may keep using it. In Foundation Session 3, learners in the track reopen the same agent to identify missing test records.

- [LiveLabs draft entry point](workshops/sandbox/index.html)
- [Workshop outline](WORKSHOP_OUTLINE.md)
- [Attendee guide](pilot-guide.md) and [Foundation Session 3 handoff](lab-3-handoff.md)
- [Facilitator setup and answer key](FACILITATOR.md)
- [OCI rehearsal and screenshot run sheet](OCI-REHEARSAL.md)

## Session plan

| Lab | Draft active time | Attendee output |
| --- | ---: | --- |
| Lab 1: Build the Agent Flow | 35 min | Tour Workbench, confirm the prepared data, then build and test the four-tool flow. |
| Lab 2: Validate Evidence with an Ontology and Deep Insights | 30–35 min | Validate the requirements, deploy a simulation ontology, create a Deep Insights Agent and verify its comparison. |
| Lab 3: Deploy the Agent and Save the Handoff | 20 min | Deploy the SQL-and-RAG Agent Flow, verify its endpoint and save the checkpoint. |

Draft timing is 85–90 minutes of active work. During the manual review, time enrichment and deployment waits and note which activities fit within those waits before planning to the 75-minute target.

## Scope and reuse

This revision replaces the current WMS 12046 workshop and reuses its Workbench build sequence. The default Sandbox has a scoped Lakehouse schema and external catalog, active AI Compute with an available model, and a knowledge base with three indexed PDFs. Stage the requirements ontology for the walkthrough and give learners scoped access to create and deploy a simulation ontology and create a Deep Insights Agent. Keep a prepared agent and labeled evidence for recovery. Learners also build and deploy the four-tool Agent Flow.

[Current WMS 12046 reference](https://oracle-livelabs.github.io/analytics-ai/ai-dataplatform-agent-flow-entertainment/workshops/consteng/index.html)

## Readiness

The first live rehearsal should use a fresh reservation and the preseeded data. Verify the view through the assigned external catalog, the three SQL bindings and RAG chunk citations, ontology creation, enrichment and deployment, and Deep Insights creation and use, the deployed endpoint, and the handoff saved by a first-time attendee. [OCI rehearsal run sheet](OCI-REHEARSAL.md)
