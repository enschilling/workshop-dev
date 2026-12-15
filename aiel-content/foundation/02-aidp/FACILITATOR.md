# AIDP facilitator guide

Use the same preprovisioned reservation as the Lakehouse workshop. Stage and prewarm resources before the attendee's 75-minute slot. Use the [run sheet](OCI-REHEARSAL.md) to record live results and actual timing.

1. Assign the workspace, external catalog, schema, active AI Compute, model and region. Confirm the attendee can see the scoped external catalog and standard knowledge base. Follow the [first integration test](../HANDOFF.md#first-integration-test) using the learner-created view. The separate standalone WMS rehearsal can use the [engineering seed](sql/engineering-seed.sql) and [standalone view](sql/learner-view.sql). Record standalone seed evidence separately.
2. Stage all three PDFs in the event knowledge base and test their ingestion and the RAG tool under the learner role.
3. Prepare the requirements ontology and the simulation ontology. Verify enrichment and deployment for both. Stage the Deep Insights Agent against the simulation ontology. Confirm the learner can view the published graph and run the Thinking prompt. Creating or diagnosing ontologies is facilitator prep. Use the prepared comparison below if services are blocked.
4. Validate the assigned authenticated client before the workshop. Confirm the learner has endpoint USE permission and can call the saved URL. Rehearse reopening the saved editable link and compare the attached tools and URL with the deployed copy. Keep a scoped recovery flow and endpoint in the private rehearsal record if available.
5. Record the time for each learner segment, including wait and assistance. Verify that another learner cannot edit the first learner's artifacts. Retain the reservation for Tech Trek.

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


## Prepared ontology and comparison

Use this fixture-derived material when live ontology or Deep Insights is unavailable. Record delivery of the prepared asset and the outstanding live gate in the rehearsal log.

| Subject | Relationship | Object |
| --- | --- | --- |
| Design B | requires part | BRACKET-B, the revised mounting bracket |
| Design B | requires check | Mounting inspection |
| Design B | requires check | Leak test |

Both checks are defined in [TP-B-01](files/engineering/TP-B-01.pdf). See [the ontology fixture](files/engineering/ontology.csv) for the sample relationships.

| Design | Source | Peak vs. limit | Added mass | Qualifies |
| --- | --- | ---: | ---: | --- |
| A | SIM-A | 112% | 0 kg | No |
| B | SIM-B | 96% | 0.4 kg | Yes |
| C | SIM-C | 94% | 1.1 kg | Yes |

B adds 0.7 kg less than C. Compare the prepared result to the learner's SQL and cite the simulation IDs. The [specification](files/engineering/SPEC-B.pdf) records EC-204 sourcing approval.

## Recovery and handoff

If the catalog cannot resolve the saved view, check schema mapping, view grants and the refresh job. Keep the original checkpoint and update it only after the learner confirms the actual scoped object and provenance. Use [Lakehouse recovery](../01-lakehouse/FACILITATOR.md#telemetry-recovery) if the source path is blocked.

If wiring falls behind, use a scoped, editable recovery flow with the attendee's catalog and view bound. Confirm the learner can reopen it and call its endpoint from their saved checkpoint. Record it as a recovery run. A prepared diagram, a written comparison or a Playground response can support learning while their corresponding live checks remain pending.

## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop