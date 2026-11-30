# Architecture and Technology Decisions

> Current implementation: see [runtime status](../../runtime/README.md). The source implements app/dashboard, embedded LiteLLM and native Switchyard. VM instance-principal inference and forced refresh passed on the pilot. Database/vector retrieval and full event-release gates remain open. The requirements below describe the full event target; the linked validation record identifies the completed pilot scope.


## Purpose and status

This is the implementation target for the standalone retail workshop. The app/gateway pilot is deployed; the complete database-backed event architecture below still has open gates.

## Components and boundaries

| Component | Responsibility | Must not do |
| --- | --- | --- |
| Browser/UI | Authenticated task submission, live trace, economics and scoped export | Hold OCI credentials or gateway master key |
| Retail backend | Session authorization, bounded agent loop, tool dispatch, event correlation | Execute arbitrary model-generated shell/SQL/URLs |
| Retrieval/data service | Policy RAG, inventory/demand/shipment queries and deterministic option evaluation | Rely on prompt instructions as data authorization |
| LiteLLM gateway | Model-group access, OCI provider calls, retries/fallbacks and usage hooks | Allow internal routing to bypass participant model policy |
| Routing adapter | One selected policy per inference request | Silently stack trained and Switchyard routing |
| Event/usage ledger | Durable per-attempt records, deduplication and coverage | Turn missing usage into zero cost |
| OCI workload identity | Short-lived signing under scoped IAM | Require user private signing keys in images or browser |
| Prepared Oracle AI Database 26ai | Document/vector/metadata retrieval and structured fixture views | Imply all database access is automatically covered by GenAI IAM |

The app/gateway may share an isolated training VM. A gateway instance principal represents the host, not an individual container. Database connectivity and user authorization are independently configured and must be validated. Lakehouse is an optional deployment of the shared data foundation; the core requires no learner ingestion/index build.

## Request sequence

1. Backend authenticates the participant, authorizes the selected mode and creates a run ID.
2. It calls approved read-only tools with server-derived participant scope.
3. Each model call goes to the named gateway group and retains run/step/attempt correlation.
4. The selected policy chooses an eligible route/model. LiteLLM applies its configured health/context/fallback controls and signs the OCI request as the gateway's host identity.
5. Gateway hooks emit actual decisions and call status. The model may request tools; the backend validates arguments and repeats the loop within bounds.
6. Usage/cost finalization updates the durable ledger. The UI streams observed events and later reconciles the run summary.
7. The final response includes source citations, assumptions and a recommendation, not an executed purchase/transfer.

A header available only after inference cannot truthfully be displayed as a pre-call live decision. Where needed, add gateway hooks to emit routing events at decision time. Display event time and receipt time; mark late observations as late rather than animating them as though they happened earlier.

## Routing modes

| Mode | Target gateway alias | Purpose |
| --- | --- | --- |
| Fixed baseline | `retail-baseline` | Named capable model and declared backup behavior |
| Trained routing | `retail-auto` | Adapt the blog's request rules and trained classifier; preserve decision evidence |
| Switchyard comparison | `retail-stage` | Required pinned agent-trajectory policy, separately qualified |

All three modes are required for event release. LiteLLM provides the common gateway and controls in every mode; Switchyard is the policy engine only in its selected mode. The trained classifier is a separate policy for comparison. See Business Value and Verification in the navigation.

These aliases are the retail contract, not aliases that already exist in the blog. The facilitator must publish the actual config mapping. Capability filtering must keep unsupported modalities/tools away from unsuitable deployments. A route name does not establish quality.

Use the blog's reference gateway as an adaptation starting point. Its custom classifier, OCI Responses provider and signing hooks have specific version dependencies. Do not assume the latest LiteLLM, its native Switchyard integration and the reference plugin are interchangeable. Pin and test the complete combination.

## Hosting decision

The first pilot targets containers on an existing OCI VM because its instance-principal path is closest to the reference. Container Instances requires resource-principal signer support; OKE should use pod-specific workload identity when the selected provider/SDK supports it. Neither is proven by this documentation. See Deployment Alternatives in the guide navigation.

## Extension boundary

Persistent memory is not the policy corpus or conversation history. A later extension may persist scoped decisions/preferences and test recall/correction across sessions. Autonomous inventory changes need a separate action contract, authority, idempotency and audit. Neither is required for the 90-minute recommendation-only core.
