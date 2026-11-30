# Authoring Checkpoint — November 29, 2026

## Scope

Standalone retail workshop, separate from AIEL Builder Advanced race-readiness content. Title: Keep Shelves Stocked: Build an Intelligent Retail Supply Chain Assistant. One Sandbox variant and a 90-minute planned allocation.

## Decisions preserved

- Containers on a prepared VM are the default; gateway signs OCI inference with the VM instance principal.
- Container Instances resource principals and OKE workload identity are documented alternate qualification paths.
- LiteLLM gateway with required fixed, trained and Switchyard comparison modes. Both technologies have distinct business-case acceptance requirements; integration/benefit remain to be proven.
- Prepared Oracle AI Database retrieval plus read-only inventory/demand tools; no core memory or autonomous stock movement.
- Live trace/ledger/economics are required implementation contracts, not an already built retail runtime.
- Cost coverage, measured differences and projections remain distinct; missing usage is unknown.

## Artifacts

LiveLabs launcher/manifest, introduction, six lab guides, architecture/application/deployment/cost references, facilitator preparation, worksheet/help/sources, fictional scenario data, event schema and static/arithmetic checks.

## Resume

Review the guide on GitHub Pages after the maintainer pushes it. Implement the runtime contracts and release artifacts before attempting a live learner run. Follow AUTHORING.md and facilitator/preparation.md for the remaining gates. Do not reuse Northwind live evidence as if it were Harbor Retail validation.

No private endpoints, resource identifiers or secrets are recorded here. No OCI provisioning or Git publication was performed.

## Scope update

Folder renamed to `oci-genai-advanced-model-routing` to describe the technology scope. The retail workshop title and scenario remain unchanged. Switchyard promoted from optional to required; added business-value hypotheses, matched benchmarks, gateway-control evidence and explicit no-benefit/release-blocker outcomes. Existing browser observations below predate this scope update and are not evidence of runtime integration.

## Local evidence

Static checks and retail/cost fixture arithmetic passed. All 16 manifest entries returned HTTP 200 locally. In-app browser verified introduction/task expansion and deployment/economics navigation; no warning/error logs observed. agent-browser CLI launch failed, so it was not used as the proof of rendering. Runtime gates remain open.
