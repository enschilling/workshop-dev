# Harbor Retail runtime

FastAPI app and private gateway, embedded LiteLLM Router, an outcome-trained classifier, native NVIDIA NeMo Switchyard, read-only fixture tools, durable SQLite events and a live cost dashboard. The app is deployed and verified on the pilot ARM VM. Source and a locally built image are available; no registry image has been published. See the [validation record](../maintainer/validation/RUNTIME.md) before claiming cloud readiness.

## Quick start: clearly synthetic provider

Python 3.12 is required. From this `runtime` directory:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
python scripts/bootstrap.py --test --directory private-test
python scripts/run_local.py
```

For multiple initial participants, repeat `--participant` before the first launch (for example `--participant team-a --participant team-b` without `--test`). This never overwrites an existing registry. The VM pilot preserved its existing one-account setup.

On Windows activate `.venv\Scripts\Activate.ps1`. Open `http://127.0.0.1:8781`. The synthetic-only login is `demo` / `workshop-test-only`. Another test participant is `other`. Never use these accounts or the synthetic provider for a public event. The test server binds loopback only. Reuse the generated private directory on restart; bootstrap intentionally refuses credential overwrite.

Select **Delayed shipment**, enable tools, and run all three policies. Then repeat **Read failure & recovery**. The trace records actual native routing before model calls and updates cost when usage finalizes. Test-provider answers/tokens/prices are synthetic; both routing engines are real. Selecting an event reveals the stored evidence. Export a run or verify the model access boundary.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest tests -q
python scripts/verify_e2e.py --access-file private-test/access.json --out ../maintainer/validation/runtime-synthetic-e2e.json
```

After the guided comparison, select **Ask your own question** to explore the fictional shipment. Custom runs use the selected policy, the existing read-only tool permissions and the same inference allowance. Their answers require human review. The individual trace and usage are retained in participant history. The policy comparison includes only guided cases.

## Live OCI validation and deployment

Use the [VM deployment runbook](deploy/README.md). The normal gateway requires OCI **instance principals**, signs native OCI requests, and refreshes the instance signer through the SDK. It does not need a user OCI private key. The approved VM identity path and a forced real SDK refresh are now verified. See the machine evidence; natural-expiry soak and full logout/reboot persistence are separate open checks.

An explicit operator-only launcher also supports loopback integration testing with an existing OCI profile. It is labeled **operator-api-key validation; VM principal not verified** and cannot certify resource-principal deployment. Do not put operator config/key references in Git, an image, an attendee bundle or browser. The validation client requires `--allow-live-oci` and paces calls below the gateway's 30 RPM participant limit.

## What each technology does

| Component | Implemented role |
| --- | --- |
| LiteLLM 1.102.0 | Native OCI model interface, embedded Router and pre-call custom routing plugin |
| Workshop gateway | Participant bearer authentication, registered group allowlists, 30 RPM, bounded fallback, daily inference reservations and accounting |
| Trained policy | Character TF-IDF and outcome-label logistic heads, SIMPLE/REASONING selection from historical outcomes |
| NeMo Switchyard 0.4.0 | Native `tool_semantics` stage router over converted tool history and efficient/capable candidates |
| SQLite | Shared persistent session, run, attempt, reservation and SSE event state |
| Retail tools | Shipment, inventory, demand, policy retrieval and deterministic feasible bridge calculation |

This is an **embedded LiteLLM gateway**, not the LiteLLM Proxy server. Authentication, limits and access denial demonstrate our gateway layer, not native Proxy virtual keys or Proxy budget features. All three modes use the same model pair. Selection policies are alternatives, never stacked.

The native engine is the published `nemo-switchyard==0.4.0` wheel, not a Rust source build. Its dependency pin intentionally overrides the upstream example's UV development-source mapping. The Switchyard plugin is pinned to NVIDIA source commit `435d3b9ac928db77f88c36e85c170ed6b15856a6`. The workshop sets confidence threshold **0.3**, recent window **8**, picker `efficient_first`, and explicitly marks actual error tool results in Switchyard IR. These are pedagogical choices, not an optimized or calibrated production configuration. A single controlled read error produces native dimension evidence (about 0.462 confidence); the default 0.5 threshold would fall open. Normal multi-tool history may also select the capable model. Inspect actual evidence rather than promising a cheaper tier.

The trained artifact uses the Oracle blog reference's historical portfolio outcomes, excluding held-out prompt IDs. It has not been calibrated for retail or this OCI pair; its probabilities are not certified success probabilities. Metadata and source license accompany the artifact. Only load this repository's trusted joblib artifact; pickle-based artifacts can execute code.

## Data and inference boundaries

The current retrieval backend is explicitly **fixture-lexical**, over the supplied public fictional policy. Inventory/demand are CSV fixtures. Every participant sees the same permitted fictional business data; private run/session/export scope is enforced server-side. This release has **no Oracle Database connection, vector embeddings, per-tenant business dataset or persistent agent memory**. Oracle AI Database 26ai/Lakehouse integration remains a separate implementation and release gate; it cannot be inferred from successful fixture RAG.

Cases are server-defined. Clients cannot submit arbitrary models, endpoints, participant overrides, shell tools or URL fetches. Bridge runs allow at most eight model calls and twelve tool executions. A missing-evidence check asks the model to complete required source lookups before finalizing. Quality failures remain failures; routine/Spanish prose requires human assessment.

Cookies are HttpOnly/SameSite strict; production defaults Secure. Mutations require a custom same-origin header. Use HTTPS or an explicitly loopback-only SSH tunnel with Secure cookies disabled for that tunnel. Login throttling, participant scoping and no-cache secret handling do not make this a production identity platform.

## Accounting and honest comparisons

Each observed model attempt has its own ID and ledger row. Explicit gateway fallback attempts are retained. Completed native provider token usage is priced from the reviewed dated model configuration. Missing/failed usage is unknown, never zero. Provider SDK-internal HTTP retries are not independently metered by this app; reconcile against OCI accounting. There are no model-judge calls in these policies.

The dashboard compares the latest configuration/data/source cohort for each case, includes failed runs in that cohort, and reports older incompatible runs separately. A difference requires equal sample counts and complete costs. Critical-check preservation is shown separately; it does not certify prose quality. It reports signed differences, including negative savings. The default 1,000 tasks/month is an editable illustration, excludes infrastructure/database/network/freight, and is not a forecast.

The live gateway reserves a conservative request allowance against a default **$2/day inference application limit** in SQLite, settles known costs, and retains reservations for unknown outcomes. It requires reviewed prices. This is not an OCI billing cap and does not cover other callers, model price changes, hosting or persistent storage. Review the total event budget independently.

## Files

- `retail/`: backend, native gateway policies, tools, persistence and static dashboard.
- `scripts/`: private credential bootstrap, local/operator launchers, classifier training and HTTP verification.
- `artifacts/`: trusted classifier, training provenance and source license.
- `deploy/`: Dockerfile, Compose stack, private config examples, cloud-init template and plan/apply provisioning script.
- `requirements.lock`: resolved dependencies, including immutable plugin Git revision. Base image tag is versioned; record the pulled digest and built image ID before event release.

## VM qualification notes

The actual ARM build exposed source modes copied from Windows and old Compose quoting behavior. The Dockerfile makes public app/artifact/data trees readable by the non-root user; it never opens private credential mounts. Healthchecks use the executable `retail-healthcheck`, tested against both a healthy and closed endpoint. Initial keep-id ownership remapping took several minutes; prebuild and prewarm before class. The signer wrapper preserves opaque SDK auth identity when LiteLLM deep-copies telemetry, avoiding lock serialization without disabling redaction.

The pilot browser/API and source hashes are recorded in `maintainer/validation/`. RPM counters are per gateway process; daily model reservations persist in SQLite. The current private SSH pilot does not claim production HTTPS, host logout/reboot autostart, an invoice cap or a completed 90-minute class.
