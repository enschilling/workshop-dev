# Dashboard and Application Contract

> Current implementation: see [runtime status](../../runtime/README.md). The source implements app/dashboard, embedded LiteLLM and native Switchyard. VM instance-principal inference and forced refresh passed on the pilot. Database/vector retrieval and full event-release gates remain open. The requirements below describe the full event target; the linked validation record identifies the completed pilot scope.


## Status

This contract defines what must be implemented before a live pilot. UI labels and API paths below are workshop-specific requirements, not observed product features. A generic LiteLLM dashboard or the upstream Northwind UI does not automatically satisfy them.

## Required screens

| Screen/panel | Required behavior |
| --- | --- |
| Workspace | Authenticated participant, policy mode, prepared cases, Run request/Cancel controls |
| Environment | Source/config versions, image digest, region, identity type; no credential values |
| Evidence check | Controlled comparison of missing evidence versus tool-grounded response |
| Live trace | Ordered request, retrieval, tool, routing, attempt, usage and final events |
| Answer and evidence | Recommendation, quantities, timing, constraints, citations and limitations |
| Economics | Per-attempt ledger, run totals, success rubric, matched comparisons and assumptions |
| Access check | One controlled registered-disallowed-group test; no arbitrary admin proxy |
| Export | Participant-scoped sanitized JSON/CSV and rubric summary |

Desktop and narrow-screen views must preserve evidence labels and readable values. Keyboard navigation, status text and explicit pending/error states are required. Do not convey success or savings only through color.

## Required technology and comparison modes

Provide **Fixed baseline**, **Trained routing** and **Switchyard comparison** through the same LiteLLM gateway. Freeze the data/tool/rubric configuration across modes. In Switchyard mode, use a single pinned integration that recognizes the tested retail tool-history signals, and record efficient/capable candidates, decision source/reason and every additional routing/judge call. No second classifier may silently reroute its selected model.

The Economics panel must compare all three modes and keep gateway-control evidence separate from policy performance. Display quality and usage coverage beside cost/latency; no positive savings is assumed. Reference the Business Value and Verification page for release criteria.

## Backend API contract

| Endpoint | Semantics |
| --- | --- |
| `GET /health/live` | Process liveness only; no inference |
| `GET /api/environment` | Sanitized deployment/configuration summary |
| `POST /api/runs` | Authorized case/policy request; returns run ID; rejects invalid scope/mode |
| `GET /api/runs/{id}` | Authorized result, trace cursor and coverage summary |
| `GET /api/runs/{id}/events` | SSE with event IDs, reconnect/replay and keepalives |
| `POST /api/runs/{id}/cancel` | Stop future work; retain already incurred/unknown usage |
| `GET /api/comparisons/{id}` | Frozen-case baseline/routed comparison and quality outcomes |
| `POST /api/access-check` | Fixed reviewed negative test, rate-limited and scoped |
| `GET /api/runs/{id}/export` | Sanitized, server-authorized evidence |

Bind participant identity server-side. A client-supplied run ID, team ID or filename is never sufficient authorization. Disallow arbitrary model names and URLs in normal run creation; map permitted mode names to operator-reviewed config.

## Tools

| Tool | Inputs | Output |
| --- | --- | --- |
| `get_shipment` | Validated shipment ID | SKU, quantity, expected/updated day, source snapshot |
| `get_inventory` | Allowed SKU/location filters | Stock and committed quantities, timestamp |
| `get_demand` | Allowed SKU/location and interval | Frozen daily demand assumptions |
| `search_policy` | Bounded query | Scoped chunks, source ID/version, citation and retrieval metadata |
| `evaluate_bridge_options` | Known scenario/option IDs | Deterministic quantity, timing and freight feasibility |

All tools are read-only and bounded. Reject unknown properties/IDs, excessive lengths and cross-participant records. Do not give the model generic SQL execution, shell access or arbitrary HTTP fetch. Retrieval must use a compatible fixed embedding model/dimension; embedding traffic and database operations need separate accounting categories.

## Live events and durable accounting

Each event follows `files/contracts/event.schema.json`. The implementation must persist events before publishing them, use stable event/attempt IDs, authorize subscriptions and deduplicate replay. Important types include `run_started`, `retrieval_completed`, `tool_completed`, `routing_decided`, `model_started`, `model_completed`, `model_failed`, `usage_finalized`, `run_completed`, `run_failed` and `run_cancelled`.

Record run ID, step and attempt, policy/config fingerprint, requested group, selected route/deployment, decision reason, timestamps and evidence origin. Record usage when available with an explicit source. A model may report usage after output completes; update the original attempt instead of creating a duplicate billed call. Callbacks must not expose authorization headers, raw key metadata or sensitive prompt contents.

The UI should receive emitted events within a pilot target of two seconds on the event network, excluding upstream model execution time. This is a proposed acceptance target, not a measured guarantee. Verify using timestamps and a browser trace. On reconnect, replay missing events and reconcile totals from the server ledger.

## Quality, costs and projections

Separate semantic rubric results from structural execution success. Every benchmark case has a dataset version, expected constraints and reviewer verdict. Display partial results and failed tasks. Include all runtime inference attempts, not only the final answer.

Projection controls require task volume, workload mix, model price date and included/excluded cost categories. Block a precise complete-total claim when usage is unknown; allow a clearly partial subtotal. Strong-model token repricing is labeled a counterfactual estimate, not observed benchmark savings.

## Identity and packaging

The gateway's OCI SDK/provider uses the chosen workload signer. The app-to-gateway virtual key is fetched through the approved server-side secret mechanism and never embedded in JS/image layers. Database and registry access have their own reviewed credential/identity paths. Protect the management plane separately from the inference endpoint.

Release artifacts must include source revision, dependency lock, immutable images, tested Compose bundle, nonsecret environment template, IAM/bootstrap instructions, migration/schema scripts, RAG ingestion/indexing jobs, independent acceptance tests and rollback/cleanup instructions. They are not supplied as implemented runtime artifacts in this documentation delivery.
