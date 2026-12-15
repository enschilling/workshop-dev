# AI Builders Foundation validation checkpoint

## December 15, 2026 · Staging build and targeted resume

Active path: [Lakehouse Sandbox](../01-lakehouse/workshops/sandbox/manifest.json) → [AIDP Sandbox](workshops/sandbox/manifest.json), in one persistent reservation. Start at the [paired handoff](../HANDOFF.md#first-integration-test). The 75-minute schedules are targets. Ontology authoring has moved to facilitator prep for timed delivery.

| Gate | Evidence or current blocker |
| --- | --- |
| Exact Lakehouse → AIDP carryover | Pending live. Prior lap-tool evidence used seeded rehearsal objects. The live run must capture the Data Transforms job, learner view ownership and dependency, exact external-catalog binding and traced 01 / 46 / 138 / 125 / 13 result. |
| Engineering evidence | Prior Phoenix rehearsal passed the three SQL tool tests, document ingestion, the four-tool wiring, and two Playground questions. The paired Lakehouse indexed report, Select AI and learner-owned view remain to be tested. |
| Ontology enrichment | Prior external simulation and requirements jobs failed. The managed simulation table was created but absent from the ontology picker. An approved single-table telemetry diagnostic is queued after reauthentication. |
| Deep Insights | Enablement and DFL Compute were observed. The Ontology picker showed no usable ontology. The live prepared Thinking comparison is pending. |
| Saved flow and hosted endpoint | Prior flow was deployed and reopened in Workbench. Cloud Shell stalled on provisioning. The new checkpoint-based reopen and authenticated POST remain pending. |
| Actual attendee timing | Pending a first-time learner across both workshops. Use the [timing record](OCI-REHEARSAL.md#timing-record). |

On resume, Phoenix was selected in the browser. Both the default browser session and the prior dedicated AIDP rehearsal profile redirected to OCI sign-in. The local OCI CLI was present. Its default profile had no configured security-token file. The private rehearsal checkpoint and event endpoint client were unavailable in the session. Reauthenticate with the assigned rehearsal identity before changing cloud resources. No cloud changes were made on this pass.

### Local checks on the staging build

Both Sandbox manifests and all local Markdown links and fragments resolved. SQLite exercised the transformed fixture projection, learner view shape and all three AIDP tool queries. Car 01, lap 46 returned 138 / 125 / 13 after changing the standalone seed independently. Lap 99 and car 1 returned no rows. The simulations and both TP-B-01 requirement rows matched the fixtures. The checkpoint template uses the shared Foundation contract and retains the Lakehouse fields through a simulated endpoint handoff. The endpoint client loaded the saved URL and constructed a POST with a mocked response. These checks do not attest to live services or attendee timing.

### Prepared recovery assets

The [Lakehouse facilitator guide](../01-lakehouse/FACILITATOR.md) includes a finished-product preview, reviewed transform and seeded telemetry recovery. The [AIDP facilitator guide](FACILITATOR.md#prepared-ontology-and-comparison) includes a fixture-derived graph and comparison. A scoped recovery flow and endpoint need to be staged in the reservation. Recovery evidence is recorded separately in the [rehearsal run sheet](OCI-REHEARSAL.md#recovery-record). No fallback has been counted as a successful live test.

## Archived source rehearsal notes

The original WMS 12046 staging checkpoint follows. Its draft timings, standalone baseline and required learner ontology authoring describe the prior design.


Estimated Time: 5 minutes to review

### Objectives

- Resume verification from the last completed workshop checkpoint.

**December 10, 2026 · WMS 12046 replacement draft**

The December 9 Developer Kickoff (slides 4–7 and 11), AI Builders Track Proposal (slides 2–5 and 10), and Foundation 2 Developer Kit (Build Brief, room integration, handoff contract and engineering fixtures) establish the event scope. The active learner route is the [Lab 2 guide](pilot-guide.md). Use the [facilitator guide](FACILITATOR.md) for provisioning, fallback, answers and evidence.

## Design decisions

- This workshop replaces WMS 12046 and reuses its Workbench build sequence. The Asterion draft starts with a freshly provisioned reservation and already-seeded data. A compatible Foundation Session 1 view is optional.
- Lab 1 starts with Workbench access and a tour, then builds the four-tool Agent Flow. Lab 2 uses the prepared requirements ontology for context, then learners build and deploy a simulation ontology and create their own Deep Insights Agent to run the comparison. Lab 3 deploys the SQL-and-RAG Agent Flow and saves the handoff.
- The lab draft uses the WMS source's Workbench parameter syntax. The developer kit uses Oracle binds in its shared SQL and supplies offline fixtures. Event tool bindings and the provisioned endpoint require a LiveLabs rehearsal.

## Local verification

Ran the developer kit's offline smoke check. Executed all three queries from the attendee guide against the kit fixtures after translating the Workbench parameters to named binds. The read-only facilitator SQL returned identical rows. Ran the kit's F1 and F2 checkpoint writes in sequence and confirmed the original schema, view, learner and case survived alongside the saved catalog, flow and endpoint. Checked local guide links and the 75-minute schedule.

The review draft includes the LiveLabs Sandbox entry point, all three manifest chapters, the three engineering PDFs, the ontology fixture, and SQL for an independent test schema. Verified manifest paths, LiveLabs loader markup, relative links and fragments, and the seed, view, three queries, and no-match cases in SQLite. These are static and fixture checks. LiveLabs rendering through GitHub Pages and the OCI attendee path require rehearsal. Use the [OCI rehearsal run sheet](OCI-REHEARSAL.md).

After the GitHub Pages review, the Sandbox manifest was aligned with the WMS 12046 navigation. The revised flow keeps Introduction, Get Started, Workshop Recap, and Need Help, with three numbered labs. The Workbench tour is Task 1 of the first lab and ontology and Deep Insights authoring are required in Lab 2. Draft active estimates total 85–90 minutes plus service waits, pending manual review against the 75-minute delivery target.

## Resume at the live room boundary

Stage the minimal Sandbox and rehearse with a fresh learner and an empty checkpoint. Confirm the event-region feature and role settings. Begin with the prepared view, then test SQL, retrieval, the guided demos, deployment and the first checkpoint write. For the track, verify carryover in both directions using a compatible Session 1 view and the Session 3 reopen and redeploy path. Record evidence and time each segment.

## Live preflight

Opened the Active workshop instance in Phoenix through OCI Cloud Search and **Go To**. Verified the Workbench workspace picker and **Data → Master catalog**. The active external catalog exposes the Construction Engineering schema and seed tables. The default Master Catalog Spark cluster is active. The selected workspace showed no available AI Compute, the default standard schema showed no knowledge bases, and the Ontologies and Deep Insights lists were empty. The AI Compute form displayed one OCPU, 16 GB, one replica and 115 AIDP units per hour. Both authoring forms were opened and canceled. A read-only preflight captured the forms in the browser activity. Capture screenshots of saved and tested results during the approved build.

The Asterion setup has been approved. In Workbench, **Compute → AI Compute → Create → AI compute** started provisioning `asterion_compute` with 1 OCPU, 16 GB, one fixed replica and the entered description `Asterion workshop rehearsal`. The latest observed state was **In Progress / Creating**. **Create → Volume → Catalog default → Schema default → Select** opened the volume form. Creating the managed volume `asterion_docs` with description `Asterion engineering report, specification and test plan` succeeded. After opening **Data → Master catalog → default → default → Volumes**, the new volume was visible. It is empty and upload is pending.

### Latest live results

- The user signed in to OCI again. **Database actions → SQL** opened SQL as ADMIN on the existing Phoenix Lakehouse. The four Asterion objects were absent before setup. The schema-qualified seed and learner-view scripts succeeded in the existing schema. SQL returned one lap with 138 °C, 125 °C and 13 °C difference, three simulation rows and two Design B requirements rows. The rehearsal added the Asterion objects alongside the existing Construction Engineering objects.
- `asterion_compute` reached **Active** in about seven minutes. Catalog refresh showed **Succeeded** and Workbench could select the Asterion source tables. The **Visual builder** accepted `Asterion_Design_Review` after rejecting spaces in the name. The Executor used region `us-ashburn-1` and model `xai.grok-4.20-reasoning`.
- All three **Oracle SQL** Workbench tool tests passed and the Executor showed **Tools (3)**. The lap test preserved car `01`. Comparison returned A 112% / 0 kg, B 96% / 0.4 kg and C 94% / 1.1 kg, with `SIM-A`, `SIM-B` and `SIM-C`. The B requirements returned `BRACKET-B` twice, with `Leak test` and `Mounting inspection`, both from `TP-B-01`.
- With separate approval, **Home → Enable DI Agent → Enable** succeeded. **Async operations** reported **DFL Compute** as **Succeeded**. The ontology wizard accepted `aiel_sims` and `aiel_requirements` as separate sources, but both **CREATE_ONTOLOGY** jobs failed with `OMS marked the project as failed`. A status refresh did not confirm usable enrichment. The supported source and underlying error still need investigation before either ontology is used in Deep Insights.
- All three PDFs were uploaded to `asterion_docs`. Created and verified **Active** `default.default.asterion_engineering`. Added the volume as a PDF-only source and left **Start ingestion job on add** checked. On the source’s **Job runs** tab, the run showed **Succeeded** with three files added, zero modified and zero deleted. Workbench also showed an authorization/resource-not-found toast on reopening Job runs, despite rendering the successful row. The RAG test independently retrieved all three PDFs, confirming indexed content.
- Connected `search_engineering_docs` with `us-ashburn-1`, `google.gemini-2.5-flash` and limit 3. The Executor showed **Tools (4)**. Double-clicking the knowledge base name committed the selection and cleared the initial Playground validation error `AFV_RAG_TOOL_CONFIG_INVALID`. **Test → Query → Submit** returned `TP-B-01.pdf#chunk_0`, both required checks, and the release qualification.
- Both Lab 2 Playground prompts passed. The first used `get_pump_lap` and returned 138 °C, 125 °C and a 13 °C excess. The second cited `SIM-B`, `SPEC-B.pdf` and `TP-B-01.pdf`, identified both checks and `BRACKET-B`, and flagged unavailable physical results.
- **Deploy Agent** used `asterion_compute`, **AIDP**, and **Run as → Yourself**. The flow showed **DEPLOYED**, active deployed compute, and a Phoenix Chat endpoint URL. Reopened the same editable flow and verified the same endpoint was present. OCI Console **Developer tools → Cloud Shell** remained on **Creating your Oracle Cloud Shell machine** in the tenancy home region. No authenticated terminal prompt appeared. The hosted endpoint call, event checkpoint persistence, Session 3 carryover and the 75-minute timing review remain pending.
- The user approved two managed-table fixtures in the existing standard catalog to isolate the ontology enrichment failure. The two CSVs are under `validation-artifacts/asterion-aidp-rehearsal` in the validation workspace. **Create → Table → Catalog default → Schema default → Select** opens **Create table** with **Table type → Managed** and **Managed table data format → Delta lake**. The form needs a local file selection and supports one file per table. Stage the CSVs, check the preview types and stored row counts, then retry the rehearsal ontologies against those sources. A successful external-catalog SQL test does not establish ontology enrichment compatibility.
- The global **Create → Table** preview failed with `Invalid schemaKey value. SchemaKey Format <catalog_name>.<schema_name>. Provided=undefined`. The scoped route **Data → Master catalog → default → default → Tables → +** worked. With `asterion_ontology_sims.csv` selected and **Data has headers** checked, **Preview data** showed three rows and four columns, with types string, int, double and string, and the expected A/B/C SQL values. Created managed Delta Lake table `default.default.asterion_ontology_sims` with description `Prepared Asterion A/B/C simulations for ontology rehearsal.` **CREATE_TABLE** showed **Succeeded** and the four columns appeared on **Columns**.
- The simulation ontology wizard listed only the external catalog under **Select Catalog data**. Searching for `asterion_ontology_sims` did not expose the managed table, so the new wizard was canceled. The existing simulation ontology's **Edit data sources** showed **Failed to load saved sources**. **Enriched Data → Re-enrich → Force re-enrich → Re-enrich** returned **Failed to start ontology enrichment**. No successful ontology was deployed. The second managed table was not created because the catalog was absent from the picker. The prior Deep Insights enablement and SQL/RAG/Agent Flow deployment evidence still stand.
- Read-only diagnosis confirmed the external catalog uses **Oracle Autonomous AI Lakehouse** with database user `ADMIN`. SQL under that user confirmed the Asterion and original workshop tables are readable, plus `READ` and `WRITE` grants on `DATA_PUMP_DIR`. Workbench Audit logs did not expose the ontology service's underlying failure, and the Deep Insights create form's **Ontology** dropdown showed **No ontologies found**.
- The user approved creating and enriching one diagnostic ontology on the existing `CONSTRUCTION_ENGINEERING.AIEL_PUMP_SOURCE` table. It is visible in the same external catalog picker and SQL returned one row with numeric and character columns. Use name `Asterion Telemetry - Enrichment Diagnostic`. Workbench authentication expired before opening the create wizard, so the approved job has not been submitted. No additional platform changes were made on this pass.
- Browser evidence was captured for staging and SQL tool tests. The workshop still needs publishable image files with reservation details cropped or redacted and follow-up screenshots for enrichment, RAG, Deep Insights and deployment.


## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
