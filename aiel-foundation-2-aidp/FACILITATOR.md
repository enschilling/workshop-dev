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
| Ontology | Deploy the prepared Asterion requirements ontology with the Design B relationships from `shared/engineering/ontology.csv`. Share its display name. Verify that ordinary attendees can view it and separately [create and deploy their own simulation ontology](2-validate-evidence/validate-evidence.md#task-3-create-and-deploy-a-simulation-ontology). Confirm which catalog source is selectable in the creation wizard and capture actual enrichment and deployment times. |
| Deep Insights | Verify that ordinary attendees can create an agent and select their deployed simulation ontology. Confirm feature readiness in the event region. Rehearse the [Thinking prompt](2-validate-evidence/validate-evidence.md#task-5-check-the-deep-insights-comparison) with the learner-built agent and compare with `compare_designs`. Keep a prepared agent and labeled comparison for recovery. |
| Deployment | Rehearse with the actual event authorization. Confirm the editable flow opens and the deployed Chat endpoint responds using the event's authenticated client. In Foundation Session 3, test how redeployment affects the saved endpoint and update the checkpoint if the platform assigns a new URL. |
| Isolation | Verify that two ordinary learners see only their assigned writable scope and their own checkpoint, flow and endpoint. Retain learner state through breaks and Foundation Session 3. |

## Stage a test environment

1. In the designated OCI test region and compartment, use an AIDP workspace with AI features enabled and an Autonomous AI Lakehouse. Stage active AI Compute for Agents and confirm the event model is selectable under the attendee role. Provide the assigned compute name, model and region in the reservation instructions. [AI feature enablement](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-feature-enablement.html) · [AI Compute](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-compute.html)
2. Start from an empty, scoped learner schema when staging the standalone baseline. Run the [engineering seed](sql/engineering-seed.sql) once, commit the inserts and run the [telemetry view script](sql/learner-view.sql). This supplies one observed lap, three simulation rows, two Design B requirement rows and the view used by the first SQL tool. If you reuse a Foundation reservation whose telemetry view is already in place, retain that view alongside the prepared simulation and requirements tables. Run the [SQL answer key](sql/verify-engineering-evidence.sql) against the completed learner schema before delivery.
3. Use the reservation’s external catalog or create an Oracle Autonomous AI Lakehouse external catalog in **Master Catalog** with the event-approved connection and scoped database credentials. Wait for metadata discovery, then use the attendee role to confirm the catalog can access the view and both tables. Verify the lap using the SQL tool’s **Test** tab as the attendee. [Oracle external catalog setup](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html)
4. Stage [ENG-RPT-01](files/engineering/ENG-RPT-01.pdf), [SPEC-B](files/engineering/SPEC-B.pdf) and [TP-B-01](files/engineering/TP-B-01.pdf) using the verified document staging steps below. Run the test-plan prompt through a connected RAG tool as the learner. [Oracle knowledge base setup](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/knowledge-bases.html)
5. Stage the requirements ontology and verify the [expected Design B relationships](files/engineering/ontology.csv). In the learner workspace, confirm that the assigned simulation source both appears in **Select Catalog data** and completes enrichment. If the selected source fails enrichment, use the diagnostic notes below. Provide scoped permissions for ontology creation, deployment and **USE**, and for Deep Insights Agent creation. Rehearse the full learner build in that role. Prepare the recovery agent against the same simulation data. [Oracle Ontologies guide](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html) · [Create a Deep Insights Agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/create-deep-insights-agent.html)
6. Share the names of the workspace, catalog, schema, compute, model, knowledge base, ontology and demo agent, along with the authorized Chat endpoint test client and private checkpoint location. Confirm that the same learner can invoke the deployed flow and reopen it in Foundation Session 3. Keep a learner-scoped recovery flow ready for the timed class. After the test, have the environment owner retain or remove test-only resources according to the planned teardown. [Oracle agent deployment](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)

### Verified staging controls

1. For the Lakehouse, open the instance in the OCI Console and choose **Database actions → SQL**. In the SQL editor, paste the staging scripts for the assigned learner schema and press F5 to run them as a script. In the existing Construction Engineering reservation, the rehearsal used schema-qualified Asterion objects in the existing schema. On a fresh reservation, use the scoped schema assigned for the workshop.
2. In Workbench, click **Data → Master catalog**. Select the external catalog in the left tree. Click the circular **Refresh** icon on its row. Open **Async operations** in the top bar and wait for **REFRESH_ENTITY** to show **Succeeded** before checking the catalog and schema in the SQL tool.
3. To stage compute, click **Compute → AI Compute → Create → AI compute**. The rehearsal used **Name** `asterion_compute`, **Description** `Asterion workshop rehearsal`, 1 OCPU, 16 GB and one replica with autoscaling off. Wait for **Active** before attendees begin. Provisioning took about seven minutes on this reservation.
4. Click **Create → Volume**, choose the standard catalog and schema, and click **Select**. In the rehearsal, these were `default` and `default`. Enter **Volume name** `asterion_docs` and **Description** `Asterion engineering report, specification and test plan`. Select **Managed** and click **Create**. To reach the upload dialog, open the volume under **Data → Master catalog → Volumes** in the assigned schema. On **Folders and Files**, click **+ → Upload**.
5. If Deep Insights requires enablement, an authorized facilitator opens **Home**, locates **Enable DI Agent**, and clicks **Enable**. Check that the card shows **Enabled**, then check for **DFL Compute** with status **Succeeded** under **Async operations**. This service-managed compute is separate from the Agent Flow AI Compute. Before delivery, verify **CREATE_ONTOLOGY** succeeds for both catalog sources and that **Enriched Data** loads for the simulation and requirements ontologies.

### Stage the engineering PDFs for RAG

1. In the `asterion_docs` volume, choose **Folders and Files → + → Upload**. Click **Drop a file here or click to browse**, select the three engineering PDFs, and click **Open** in the file picker. When the files appear under **Files to be uploaded**, click **Upload** and verify all three appear in the volume.
2. Click **Back to main navigation**, then **Create → Knowledge Base**. In **Select knowledge base location**, choose the assigned standard **Catalog** and **Schema** and click **Select**. The rehearsal used `default` for both.
3. In **Create Knowledge Base**, enter **Name** `asterion_engineering` and **Description** `Asterion engineering report, Design B specification, and physical test plan.` Leave advanced settings at their defaults and click **Create**.
4. Open **Data → Master catalog**, click the standard catalog, click its schema, and click **Knowledge Bases**. When `asterion_engineering` shows **Active**, click its name. In **Data Source**, click **+**.
5. Expand the standard catalog and schema, expand **Volumes**, and select `asterion_docs`. Under **File filter pattern**, leave only **PDF** checked. Keep **Start ingestion job on add** checked and click **Add**.
6. In the knowledge base **Data Source** tab, click `asterion_docs`, then **Job runs**. Verify a successful job with three files added before running the Lab 1 RAG tool test.

### Diagnose an ontology source failure

1. Open **Async operations** to check **CREATE_ONTOLOGY**, then open the ontology's **Enriched Data** tab. In the Phoenix rehearsal, both external tables appeared in the picker, but the creation jobs failed during enrichment. **Edit data sources** could not load saved sources, and **Re-enrich → Force re-enrich → Re-enrich** returned **Failed to start ontology enrichment**.
2. If testing a managed CSV table, open **Data → Master catalog → default → default → Tables → +**. Leave **Table type** on **Managed** and **Managed table data format** on **Delta lake**. Select the CSV, leave **Data has headers** checked, click **Preview data**, and verify types and values. Enter a name and description, click **Create**, then check **CREATE_TABLE** under **Async operations**. Opening **Create → Table** from global navigation produced an undefined schema key in the rehearsal. Opening **Tables** through the schema passed the schema to the preview.
3. Check **Select Catalog data** again after the table is created. The managed table `default.default.asterion_ontology_sims` was created successfully and visible in Master Catalog, but the ontology wizard listed only the external catalog in this reservation. Use a source that the ontology wizard can select and enrich before attempting ontology deployment and the Deep Insights comparison.
4. Check the external catalog's **Details → Username** and **Source Type** against the database you tested. The rehearsal catalog used the existing Autonomous AI Lakehouse account. Read-only SQL confirmed access to the Asterion rows and the catalog account's **READ** and **WRITE** on `DATA_PUMP_DIR`. Workbench's failed job status did not expose the underlying service error. If the reservation owner approves a diagnostic, use the existing `CONSTRUCTION_ENGINEERING.AIEL_PUMP_SOURCE` table as the sole source in a new ontology. The picker lists it and SQL returned one row with numeric and character columns. Record the enrichment outcome before treating any candidate as a working source. [Oracle external catalog permissions](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html)
5. Open **Deep Insights → Create → Ontology**. If it shows **No ontologies found**, resume after a usable ontology is available to the learner. A working SQL tool confirms query access through the catalog. Deep Insights has its own selectable ontology requirement. [Oracle Deep Insights Agent prerequisites](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/create-deep-insights-agent.html)

## Answer key

Run the [read-only SQL checks](sql/verify-engineering-evidence.sql) in the learner's schema to distinguish a catalog binding issue from an agent response issue.

| Check | Expected evidence |
| --- | --- |
| Observed lap | `ASTERION-R1`, car `01`, lap 46, 138 °C against 125 °C, an excess of 13 °C. `ENG-RPT-01` reports pressure at 3.2 bar and flow at 74 L/h. |
| Prepared simulations | `SIM-A` 112%, 0 kg, exceeds the limit. `SIM-B` 96%, +0.4 kg, qualifies. `SIM-C` 94%, +1.1 kg, qualifies. B adds 0.7 kg less than C and is the lightest qualifying design. `EC-204` records approval for sourcing. |
| Part and checks | `SPEC-B` identifies the revised mounting bracket. The ontology and requirements rows connect B to `BRACKET-B`, mounting inspection and leak test. The plan citation for both checks is `TP-B-01`. |
| Release decision | At this stage the evidence supports sourcing and the required checks. Physical test outcomes come from the later ledger and release requires human engineering authorization. |

## Teach ontology and Deep Insights

- **Lab 2 requirements walkthrough.** Have learners trace the required leak test, find its SQL row and check the wording in TP-B-01. Ask what evidence they need to prove a specific kit passed.
- **Lab 2 learner build.** Have learners create and deploy the simulation-only ontology and select it in their own Deep Insights Agent. Check the source metadata while enrichment runs and record waiting separately from hands-on time. A prepared agent keeps the comparison moving if authoring is blocked. Record the blocked task for live validation.
- **Lab 2 comparison.** Ask learners to select a mode for a simple lookup and for the A/B/C comparison. While their Thinking answer runs, have them filter for peaks at or below 100% and calculate B’s 0.7 kg advantage over C from SQL.

## Recovery and handoff

- **Missing catalog or view.** Check the reservation’s catalog import, learner scope and prepared data. Restore the staged view in the assigned schema if necessary, then verify the external catalog binding. A fresh learner can create their private checkpoint at handoff.
- **Behind on tool wiring.** Provide a staged editable copy attached to the learner's own compute, catalog, schema and indexed knowledge base. Ask the learner to run the lap check and cite `TP-B-01` before deployment. Save the reference and endpoint for whichever learner-owned flow will continue into Foundation Session 3.
- **Ontology or Deep Insights unavailable.** Show the prepared Design B relationship table and use the live Agent Flow to verify the requirements and test-plan citation. Show the labeled simulation comparison during the five-minute Deep Insights segment. Keep the deployment and handoff time.
- **Deployment delayed.** Check deployment status and use the editable recovery copy if required. A Playground answer counts as evidence for tool behavior. The handoff requires a working learner-scoped endpoint, so record any unresolved deployment and recover the endpoint before Foundation Session 3 begins.
- **At minute 70.** Open the Foundation Session 3 landing page. Point out which artifact to reopen, where to meet, the single missing-result extension and the requested share-out. Use the same event OpenAI tools in either room format. If OpenAI joins onsite, follow the host's combined-room recap and split by track.

Follow the kit's `2026-12-09.1` handoff contract. For a fresh learner, initialize the root `learner_id` and `case_id` (`ASTERION-R1`) and the Foundation `schema` and `view` from the assigned reservation. Reuse matching fields when a checkpoint already exists. Write `external_catalog`, `flow_ref` and `endpoint` under `foundation` in the same persistent, per-learner checkpoint. If using the kit's offline helper, use its F1 write to initialize the schema and view from the seed, then apply the F2 write. These write names describe the data contract. The live integration should save changes atomically and the next session should be able to reopen the same flow and read its endpoint.

## Capture during the timed rehearsal

Capture the assigned Lakehouse view in Workbench, the 138/125/13 result, the four wired tools, the ontology relationships, the `TP-B-01` passage, and deployed endpoint status with identifiers redacted. Use Asterion screen captures in the event guide. Save timing and evidence for the live and fallback paths. Finish by opening the exact saved flow as Foundation Session 3 and checking that it can be edited and redeployed under the same learner identity.


## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
