# Foundation Lab 2 facilitator guide

Estimated Time: 10 minutes to review, plus the live rehearsal and environment setup

### Objectives

- Stage the Sandbox, verify each dependency and run the timed attendee rehearsal.

Use one preprovisioned LiveLabs Green Button reservation per attendee through all three sessions. The December 9 proposal schedules Lab 2 for 12:45–2:00 p.m. and Foundation Session 3 for 2:15–3:30 p.m. Confirm the local room assignment and the event schedule before delivery.

For the standalone WMS 12046 replacement, the prepared reservation is the normal entry point. Reuse a compatible room stack and learner schema when available. The learner starts by finding the supplied data and then builds the Agent Flow.

## Prepare the room

| Area | Rehearsal requirement |
| --- | --- |
| Prepared data | Provide one scoped Lakehouse schema exposed through an external catalog. Verify that `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS` are visible and queryable in the same assigned scope. Reuse a Foundation Session 1 view only after this check and the baseline SQL both pass. |
| Compute and model | Stage active AI Compute, model access and catalog grants. Give attendees the actual workspace, catalog, model and region names. Use the assigned security scope for retrieval, deployment and endpoint tests. |
| RAG | Prepare one knowledge base over a volume folder containing the three engineering PDFs. Test retrieved chunks and document IDs. The pre-release kit ledger belongs to Foundation Session 3. |
| Ontology | Stage and deploy the prepared Asterion ontology with the Design B relationships from `shared/engineering/ontology.csv`. Share its exact display name. Rehearse the [ontology walkthrough](3-validate-evidence/validate-evidence.md#task-1-trace-the-ontology-and-verify-it-against-sql-and-the-test-plan) with an ordinary attendee account. Capture how that account opens the deployed diagram and locates Design B. Check its three relationships against the two SQL rows and the retrieved `TP-B-01` passage. Keep a labeled copy of the graph for the fallback. |
| Deep Insights | Verify access with the ordinary attendee role and confirm feature readiness with PM for the event region. Prepare a Deep Insights Agent with the intended ontology and simulation data. Share the agent’s exact display name before the demo. Rehearse the [click path and Thinking prompt](3-validate-evidence/validate-evidence.md#task-3-check-the-deep-insights-comparison) in a fresh session with the participant role. Have learners keep the `compare_designs` results visible during the run. Use the labeled prepared comparison if the live result misses the five-minute cutoff. |
| Deployment | Rehearse with the actual event authorization. Confirm the editable flow opens and the deployed Chat endpoint responds using the event's authenticated client. In Foundation Session 3, test how redeployment affects the saved endpoint and update the checkpoint if the platform assigns a new URL. |
| Isolation | Verify that two ordinary learners see only their assigned writable scope and their own checkpoint, flow and endpoint. Retain learner state through breaks and Foundation Session 3. |

## Stage a test environment

1. In the designated OCI test region and compartment, use an AIDP workspace with AI features enabled and an Autonomous AI Lakehouse. Stage active AI Compute for Agents and confirm the event model is selectable under the attendee role. Provide the assigned compute name, model and region in the reservation instructions. [AI feature enablement](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-feature-enablement.html) · [AI Compute](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-compute.html)
2. Start from an empty, scoped learner schema when staging the standalone baseline. Run the [engineering seed](sql/engineering-seed.sql) once, commit the inserts and run the [telemetry view script](sql/learner-view.sql). This supplies one observed lap, three simulation rows, two Design B requirement rows and the view used by the first SQL tool. If you reuse a Foundation reservation whose telemetry view is already in place, retain that view alongside the prepared simulation and requirements tables. Run the [SQL answer key](sql/verify-engineering-evidence.sql) against the completed learner schema before delivery.
3. Use the reservation’s external catalog or create an Oracle Autonomous AI Lakehouse external catalog in **Master Catalog** with the event-approved connection and scoped database credentials. Wait for metadata discovery, then use the attendee role to confirm the catalog can access the view and both tables. Verify the lap using the SQL tool’s **Test** tab as the attendee. [Oracle external catalog setup](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html)
4. In a standard catalog in **Master Catalog**, use a managed volume folder containing only [ENG-RPT-01](files/engineering/ENG-RPT-01.pdf), [SPEC-B](files/engineering/SPEC-B.pdf) and [TP-B-01](files/engineering/TP-B-01.pdf). Create the knowledge base in the standard catalog schema. Open its **Data Source** tab, add the folder, and ingest PDF files. Check **Job runs** before class and run the test-plan prompt through a connected RAG tool as the learner. [Oracle knowledge base setup](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/knowledge-bases.html)
5. Use the prepared ontology when supplied. The [expected relationships](files/engineering/ontology.csv) specify the three Design B links for the walkthrough. When building a test ontology, select catalog sources that expose the design, part, check and simulation data, then verify enrichment and the deployed diagram before relying on it. Confirm the diagram actually shows the intended relationships. Use the labeled prepared graph if the test workspace exposes only the schema objects. In **Deep Insights → Create**, name the demo agent, select the staged ontology, retain the event model settings, and test the comparison in **Thinking** with the attendee role. [Oracle Ontologies guide](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html) · [Create a Deep Insights Agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/create-deep-insights-agent.html)
6. Share the names of the workspace, catalog, schema, compute, model, knowledge base, ontology and demo agent, along with the authorized Chat endpoint test client and private checkpoint location. Confirm that the same learner can invoke the deployed flow and reopen it in Foundation Session 3. Keep a learner-scoped recovery flow ready for the timed class. After the test, have the environment owner retain or remove test-only resources according to the planned teardown. [Oracle agent deployment](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)

## Answer key

Run the [read-only SQL checks](sql/verify-engineering-evidence.sql) in the learner's schema to distinguish a catalog binding issue from an agent response issue.

| Check | Expected evidence |
| --- | --- |
| Observed lap | `ASTERION-R1`, car `01`, lap 46, 138 °C against 125 °C, an excess of 13 °C. `ENG-RPT-01` reports pressure at 3.2 bar and flow at 74 L/h. |
| Prepared simulations | `SIM-A` 112%, 0 kg, exceeds the limit. `SIM-B` 96%, +0.4 kg, qualifies. `SIM-C` 94%, +1.1 kg, qualifies. B adds 0.7 kg less than C and is the lightest qualifying design. `EC-204` records approval for sourcing. |
| Part and checks | `SPEC-B` identifies the revised mounting bracket. The ontology and requirements rows connect B to `BRACKET-B`, mounting inspection and leak test. The plan citation for both checks is `TP-B-01`. |
| Release decision | At this stage the evidence supports sourcing and the required checks. Physical test outcomes come from the later ledger and release requires human engineering authorization. |

## Recovery and handoff

- **Missing catalog or view.** Check the reservation’s catalog import, learner scope and prepared data. Restore the staged view in the assigned schema if necessary, then verify the external catalog binding. A fresh learner can create their private checkpoint at handoff.
- **Behind on tool wiring.** Provide a staged editable copy attached to the learner's own compute, catalog, schema and indexed knowledge base. Ask the learner to run the lap check and cite `TP-B-01` before deployment. Save the reference and endpoint for whichever learner-owned flow will continue into Foundation Session 3.
- **Ontology or Deep Insights unavailable.** Show the prepared Design B relationship table and use the live Agent Flow to verify the requirements and test-plan citation. Show the labeled simulation comparison during the five-minute Deep Insights segment. Keep the deployment and handoff time.
- **Deployment delayed.** Check deployment status and use the editable recovery copy if required. A Playground answer counts as evidence for tool behavior. The handoff requires a working learner-scoped endpoint, so record any unresolved deployment and recover the endpoint before Foundation Session 3 begins.
- **At minute 70.** Open the Foundation Session 3 landing page. Point out which artifact to reopen, where to meet, the single missing-result extension and the requested share-out. Use the same event OpenAI tools in either room format. If OpenAI joins onsite, follow the host's combined-room recap and split by track.

Follow the kit's `2026-12-09.1` handoff contract. For a fresh learner, initialize the root `learner_id` and `case_id` (`ASTERION-R1`) and the Foundation `schema` and `view` from the assigned reservation. Reuse matching fields when a checkpoint already exists. Write `external_catalog`, `flow_ref` and `endpoint` under `foundation` in the same persistent, per-learner checkpoint. If using the kit's offline helper, use its F1 write to initialize the schema and view from the seed, then apply the F2 write. These write names describe the data contract. The live integration should save changes atomically and the next session should be able to reopen the same flow and read its endpoint.

## Capture during the timed rehearsal

Capture the Foundation Session 1 view in the SQL tool catalog picker, the 138/125/13 result, the four wired tools, the ontology relationships, the `TP-B-01` passage, and deployed endpoint status with identifiers redacted. Use Asterion screen captures in the event guide. Save timing and evidence for the live and fallback paths. Finish by opening the exact saved flow as Foundation Session 3 and checking that it can be edited and redeployed under the same learner identity.


## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
