# Facilitator Preparation and Answer Key

> Current implementation: see [runtime status](../../runtime/README.md). The source implements app/dashboard, embedded LiteLLM and native Switchyard. VM instance-principal inference and forced refresh passed on the pilot. Database/vector retrieval and full event-release gates remain open. The requirements below describe the full event target; the linked validation record identifies the completed pilot scope.


## Delivery boundary

Prepare and qualify the environment before inviting learners. This 90-minute workshop teaches deployment verification, grounded retail decisions and routing economics; it does not fit IAM/network/database creation, model downloads or a new application build into the slot. The documentation package is reviewable now; runtime release gates are open.

## Before the pilot

1. Review the implemented runtime source and dependency lock; build, qualify and publish immutable images and the tested Compose event bundle. Do not substitute the upstream Northwind app while calling it Harbor Retail.
2. Select a permitted OCI region and models; verify capabilities, capacity, current OCI prices and tool-compatible backups. Freeze source/config fingerprints and model aliases.
3. Use the event Terraform stack to pre-warm one isolated VM per individual reservation. Start the app and gateway and confirm both are healthy before releasing the reservation. Approve shapes, storage, database/network costs and retention with the event owner. Do not assume Free Tier capacity.
4. Configure narrow VM dynamic-group/IAM access and prove the gateway uses its instance principal, including refresh. No user API-key fallback may conceal identity failures.
5. Prepare Oracle AI Database 26ai fixture views, scoped document/vector retrieval and DB authentication. Ingest the supplied policy, precompute embeddings and qualify the retrieval model/index. The app needs database authorization as well as GenAI permissions.
6. Qualify the implemented ledger and stream. Test run/attempt correlation, SSE reconnect, persistence, partial usage and cancellation. Verify metadata endpoints/management routes are inaccessible from untrusted tools/browser paths.
7. Issue one scoped gateway credential per learner through the approved private mechanism, resolved server-side. Keep the master credential with the operator. Create a known registered but forbidden group for the controlled access check.
8. Qualify fixed baseline, trained routing and required Switchyard routing with identical tools/data. Record one pinned Switchyard integration proof including retail tool-trajectory recognition, routing overhead and OCI endpoint/tool support. If it fails, the agreed core is not ready for event release.
9. Prefetch images and encoder assets, install Podman/Compose on the host, verify venue HTTPS and terminal access, and test the learner login/export boundary.
10. Populate each private LiveLabs environment details page with the assigned SSH username and host, host-key fingerprint, private key download, HTTPS app URL or tunnel command, individual app credentials, absolute Compose and environment-file paths, image revision, allowance, expiry and cleanup owner. Verify the handoff from a fresh learner reservation. Do not put it into this public repository.

## Call and cost budget

Pilot the exact sequence to measure actual attempts, input/output tokens, latency and cost. The core performs a small set of short requests plus multi-call bridge tasks; do not give a fixed per-person price before measurement. Model-based routing/judging, retries and baselines add calls. Multiply observed workload by attendance and a documented recovery allowance; add host/database/storage/logging/network costs separately.

Set participant RPM and gateway-budget controls using actual event requirements. Reconcile observed usage with provider records; budget counters with incomplete usage are not hard billing guarantees. Stop comparing policies when a known outage or exhausted allowance makes the experiment invalid.

## Schedule and recovery

| Clock | Activity |
| --- | --- |
| 00:00â€“00:05 | Scenario and component/identity overview |
| 00:05â€“00:15 | Lab 1: environment and artifact checks |
| 00:15â€“00:30 | Lab 2: deployment and signed inference |
| 00:30â€“00:45 | Lab 3: grounded stockout decision |
| 00:45â€“01:00 | Lab 4: routing trace/comparison |
| 01:00â€“01:15 | Lab 5: costs and projection |
| 01:15â€“01:25 | Lab 6: capstone, boundary and cleanup |
| 01:25â€“01:30 | Recovery, questions and recap |

This is a planning allocation, not measured attendee timing. At two minutes of blocked inference/deployment, move the learner to a working pair or a labeled pilot trace while a helper investigates. A supplied trace can teach interpretation, but is not their live pass. If the service is unavailable, complete a documentation/evidence review and synthetic arithmetic exercise; arrange a later runtime session.

## Prepare real pilot evidence

Retain source/config fingerprints, sanitized run IDs, expected/actual results and reviewer for:

- Healthy services plus real inference under the intended principal.
- Successful RAG/tool use, source/version citations and correct interval arithmetic.
- A matched baseline/trained pair, including failed/retried calls and cost coverage.
- A live browser trace that updates during a multi-call task, then reconnects without duplicate costs.
- An authorized participant denied access to the registered forbidden group, and a separate denied cross-participant data/export case.
- A partial/missing-usage attempt that the UI marks partial rather than free.
- Required Switchyard selection/recovery behavior with observed tool-history signals and matched baseline/trained results.
- Key revocation, participant stop and operator resource-retention checks.

Do not invent screenshots or substitute synthetic events as live success evidence. Screenshots should match the actual step, be cropped/redacted, and fit within 1180 Ã— 1180 pixels.

## Answer key

| Checkpoint | Required result |
| --- | --- |
| Identity | Gateway's real GenAI request correlates with the expected VM principal; browser has no OCI signing key |
| Grounding | Policy HR-SUP-01 revision 2026-11-29 plus actual inventory/demand/shipment tool results |
| Arithmetic | Six days of East demand = 120; 60 on hand leaves 60 gap; West has 60 remaining |
| Plan | DC sends 60, start-of-day-2 arrival is feasible, $60 freight fits $100 cap |
| Alternative analysis | West transfer costs $90 and leaves zero by day 6; expedite costs $140 and exceeds cap |
| Action | Recommendation only; no claim of executed reservation/stock transfer |
| Routing | Actual policy/tier/model and tool loop observed; route correctness is separate from answer rubric |
| Cost | All attributable attempts included, unknown usage explicit, freight and infrastructure separate |
| Projection | Volume/mix/price date and sample limits visible; no guarantee of savings |
| Governance | Registered forbidden group denied with otherwise valid session; client UI is not the enforcement point |

The synthetic cost exercise produces $0.030 baseline and $0.018 routed across three successful tasks; the $0.003 routing-model call is included. It illustrates 40% difference and $10/$6 at 1,000 tasks/month, excluding infrastructure. It does not establish current OCI prices or actual retail performance.

## Business-case evidence and timing

Follow `maintainer/reference/business-value.md`. Prepare the repeated benchmark and controlled read-only tool-failure recordings before class; learners inspect these alongside a live matched bridge case in all three modes. Reuse the successful Lab 3 trained run when its settings match. Routine/multilingual traces may be supplied evidence to protect the existing 15-minute routing allocation. Do not represent recorded evidence as learner execution. A human pilot must confirm that three required modes fit the 90-minute plan; provision extra event time if they do not.

## End-of-event operations

Export sanitized pilot metrics, anonymized timing/completion/intervention counts and revisions. Revoke event credentials and verify rejection; clearing a terminal variable is insufficient. Stop participant containers only within assigned scope. Keep or delete VM/database/volumes/logs under the approved retention plan, verify actual remaining resources and billing exposure, and retain a private cleanup ledger. Do not delete shared reference resources during learner cleanup.
