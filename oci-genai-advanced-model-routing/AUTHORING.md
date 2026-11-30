# Authoring status and release gates

Source implementation is available under [runtime](runtime/README.md), including the app, live dashboard, native routing integrations, durable usage ledger, dependency lock and VM deployment source. Read the [execution record](validation/RUNTIME.md) for evidence and failures.

Completed implementation: authenticated scoped sessions/exports, bounded read-only tools, three policy modes, native Switchyard history conversion/error recognition, real LiteLLM OCI provider calls, per-attempt accounting and matched-cohort cost projections. Local tests and OCI operator-auth tests are separate evidence layers.

Open event gates:

- Restore operator SSH to the now-provisioned VM, correct its missing `ufw` prerequisite, then build and qualify Linux/ARM containers. Approved VM, NSG and exact IAM resources are created.
- Prove native instance-principal inference and token refresh on that VM; operator-auth inference does not satisfy this gate.
- Complete Oracle AI Database 26ai / Lakehouse vector retrieval, DB identity/authorization, ingestion and its live tests before presenting it as implemented. The runnable path currently uses explicitly labeled lexical fixtures.
- Publish immutable event image digests and a prepared private participant handoff; qualify HTTPS and participant restart/cleanup.
- Run repeated quality/cost benchmarks with preserved failures, human prose review and a timed 90-minute attendee pilot. Single examples are not evidence of general cost savings.

The repository is reviewable on GitHub Pages. It is not yet certified for a live event. Do not label source packaging or synthetic tests as a VM deployment pass.
