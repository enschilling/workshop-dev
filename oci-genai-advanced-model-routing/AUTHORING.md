# Authoring status and release gates

**Status: documentation draft, November 29, 2026.** The learner sequence and proposed screen labels are an application contract. They have not been observed in a released retail UI. Do not advertise this as a runnable event until the gates below pass.

## What is supplied

- LiveLabs-compatible Sandbox launcher/manifest and all six core lab guides.
- Fictional inventory, demand, shipment, policy and evaluation fixtures.
- Architecture, workload-identity deployment guidance and runtime contract.
- Dashboard event schema and cost/savings definitions.
- Facilitator runbook, worksheet, troubleshooting and sources.
- Static content checks and a synthetic arithmetic example.

## What remains to implement and validate

| Gate | Required result |
| --- | --- |
| Retail application | Implement the documented API/UI/tool contract; publish source and dependency lock |
| Runtime packaging | Produce digest-pinned app/gateway images and reviewed deployment artifacts; no user OCI signing keys |
| VM deployment | Prove gateway instance-principal signing, token refresh, least-privilege IAM and application access |
| Data/RAG | Deploy the fixture schema and document index; validate retrieval, citations, freshness and participant isolation |
| Routing | Pin the gateway/classifier/config/model portfolio and verify primary/backup tool support |
| Dashboard | Show real events during inference; persist complete traces and distinguish missing usage |
| Economics | Reconcile task/run totals; compare frozen cases; label projections and partial costs correctly |
| Governance | Valid scoped-key denial, denied data scope, server-side tools, rate/retry limits and session isolation |
| Required Switchyard | Verify one pinned integration, OCI/tool compatibility, trajectory signals and routing/judge-call accounting before event release |
| Clean environment pilot | A non-author completes the core path on the actual network within the 90-minute slot |
| Operations | Key revocation, artifact retention, resource ownership and safe cleanup demonstrated |

An upstream test pass or recording is supporting evidence only. The retail adaptation needs its own pilot. A startup health check does not prove GenAI access. A routed response does not establish answer correctness. A missing usage field is not zero spend.

## Business-value acceptance

Both LiteLLM and Switchyard are required. Use `documentation/business-value.md` to verify their distinct contributions. A successful installation is insufficient: gateway controls need positive/negative evidence, and routing value needs quality/cost/latency comparisons against a fixed baseline and the trained policy. An honest result may find no savings for a workload. Do not remove Switchyard from the core silently if integration fails; keep that as a release blocker or explicitly revise the agreed scope.

## Authoring policy

Keep the title and standalone scope stable. Use the fictional Harbor Retail scenario throughout. Record app image digests and deployment-specific values in private event outputs, not the public guide. Put screenshots into the relevant lab's `images` folder only after observing the actual stage; do not use mock screenshots as runtime evidence. Keep final screenshots at or below 1180 pixels on both dimensions and remove identifying data.

No commit, push, GitHub Pages setting change or OCI provisioning is implied by authoring this guide. Future publication is owned by the repository maintainer.
