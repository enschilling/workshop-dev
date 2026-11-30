# Keep Shelves Stocked: Build an Intelligent Retail Supply Chain Assistant

A standalone, 90-minute guided workshop for developers and solution architects. Use fictional retail data, RAG, inventory tools and OCI Generative AI to evaluate a supplier disruption. Deploy the application on a prepared OCI VM, inspect model routing live, and compare quality, latency and model cost.

**Working implementation — November 29, 2026.** The retail app, dashboard, native LiteLLM/Switchyard policies and deployment source now live in [runtime](runtime/README.md). Local synthetic-provider and live OCI operator-auth evidence are tracked in the [runtime validation record](validation/RUNTIME.md). VM instance-principal deployment, Linux/ARM image release, Oracle 26ai vector retrieval and the timed human pilot remain open gates. The runnable release uses explicitly labeled fixture-lexical retrieval; it does not claim a database connection.

## Review the workshop

- [Open the LiveLabs guide](workshops/sandbox/index.html)
- [Read the introduction](0-introduction/introduction.md)
- [Architecture and technology decisions](documentation/architecture.md)
- [Dashboard and application contract](documentation/application-contract.md)
- [Deployment alternatives](documentation/deployment-options.md)
- [Business cases and verification plan](documentation/business-value.md)
- [Cost and savings methodology](documentation/cost-methodology.md)
- [Facilitator preparation](facilitator/preparation.md)
- [Authoring status and release gates](AUTHORING.md)
- [Local validation report](validation/REPORT.md)

GitHub Pages entry point after pushing to the existing `enschilling/workshop-dev` repository:

`https://enschilling.github.io/workshop-dev/oci-genai-advanced-model-routing/workshops/sandbox/`

This is the expected URL for the current remote, not evidence that this revision has been published. The repository needs Pages enabled for the selected branch/root. The root `.nojekyll` marker preserves Markdown assets for the LiveLabs renderer. No Pages settings, commits or pushes are performed by these files.

## The learning journey

| Segment | Minutes | Evidence |
| --- | ---: | --- |
| Introduction | 5 | Explain the application and trust boundary |
| Lab 1: Prepare and inspect the environment | 10 | Access, artifact and permissions checks |
| Lab 2: Deploy and verify cloud identity | 15 | Running application and signed model call |
| Lab 3: Ground decisions in retail data | 15 | Retrieved policy plus inventory/tool results |
| Lab 4: Observe and compare model routing | 15 | Per-call route/model/latency trace |
| Lab 5: Analyze cost and projected savings | 15 | Comparable run results and labeled projection |
| Lab 6: Resolve the disruption and clean up | 10 | Checked recommendation and cleanup evidence |
| Recovery reserve | 5 | Absorb short delays |
| **Total** | **90** | Planning allocation; human pilot pending |

## Scope decisions

- Default hosting: containers on a prepared OCI VM. The gateway uses its VM instance principal for OCI calls. No user OCI signing keys belong in the application, image or browser.
- LiteLLM is the gateway. Fixed-model baseline, the blog-style trained router and Switchyard are the three required comparison modes, all served through LiteLLM.
- Switchyard is a required core technology, with a pinned native integration and recorded runtime evidence. It supplies the trajectory-aware comparison policy through LiteLLM; it is not stacked behind the trained router for the same call.
- The implemented dashboard streams persisted routing/tool events, updates per-attempt costs, and compares matched runs with labeled projections.
- The runnable app retrieves the fictional policy with lexical ranking and uses read-only fixture inventory tools. Oracle AI Database 26ai / Autonomous AI Lakehouse vector retrieval is the planned cohesive database path and remains unimplemented; it must pass a separate release gate before teaching it as live functionality.
- Persistent agent memory, autonomous purchasing, classifier training and OKE operations are extensions rather than core exercises.
- The AIEL race-readiness journey is separate. No racing data or prerequisite AIEL workshop is required.

## Folder structure

```text
oci-genai-advanced-model-routing/
  0-introduction/
  1-prepare/
  2-deploy/
  3-grounding/
  4-routing/
  5-economics/
  6-capstone-cleanup/
  workshops/sandbox/{index.html,manifest.json}
  documentation/
  facilitator/
  files/{scenario,contracts}/
  validation/
  runtime/{retail,scripts,artifacts,deploy,tests}/
```

The Sandbox manifest targets an administrator-prepared environment. It does not require sandbox attendees to create tenancy IAM, a VCN or a cluster. Author checks: `python validation/check_workshop.py`. Offline economics example: `python validation/cost_example.py`. These documentation checks do not call OCI. Runtime HTTP tests and their limits are documented separately.
