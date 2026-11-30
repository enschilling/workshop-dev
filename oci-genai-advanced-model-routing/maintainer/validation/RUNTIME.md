# VM deployment and runtime validation

**Date:** November 29, 2026 (PST). **Status:** the Harbor Retail app and embedded LiteLLM gateway are deployed on the approved OCI A1 VM, both containers are healthy, and real instance-principal inference and forced automatic token refresh passed. This is targeted deployment/E2E validation, not a production certification or timed attendee pilot.

## Verified layers

| Layer | Result | Evidence / limits |
| --- | --- | --- |
| Unit and integration regression tests | **10 passed** | Native Switchyard signals, quality separation, sessions/scope, unknown costs, replay deduplication, daily reservations, real LiteLLM fallback, opaque SDK signer copy and positive/negative HTTP health probes |
| Synthetic-provider HTTP suite | **6/6 passed** | [Record](runtime-synthetic-e2e.json); real app/LiteLLM/Switchyard, synthetic provider/tokens/prices |
| Operator-auth OCI HTTP suite | **6/6 passed** | [Record](runtime-oci-operator-e2e.json); historical separate auth path, not VM identity proof |
| VM instance-principal signing and refresh | **Passed** | [Proof](runtime-oci-vm-identity.json); expected VM metadata, actual `InstancePrincipalsSecurityTokenSigner`, two native OCI calls, one real automatic SDK refresh, changed token, complete usage |
| VM OCI HTTP suite | **6/6 passed** | [Record](runtime-oci-vm-e2e.json); baseline/trained/Switchyard, each normal and controlled recovery |
| Linux/ARM image | **Built and running** | [Final manifest](runtime-oci-vm-manifest.json); `aarch64` / `arm64`, native published Switchyard wheel, non-root UID, read-only rootfs, dropped capabilities, host networking and restricted mounts; `pip check` found no broken requirements |
| Browser â†’ API â†’ OCI â†’ UI | **Passed inspected flow** | [Observation](runtime-oci-vm-browser.json); existing login, browser-initiated native request, cost and trace, grounded recovery history, matching selectors, no captured browser warnings/errors |
| Persistence across image recreation | **Passed** | [Record](runtime-oci-vm-persistence.json); all six suite runs, attempt counts and costs retained; event IDs unique; existing browser session retained |
| Cross-participant isolation on VM | **Not run** | VM retained one existing participant. Local synthetic HTTP suite and regression tests cover two-participant isolation; do not present these as VM-specific evidence |
| Oracle 26ai/vector retrieval | **Not implemented** | Explicit fixture-lexical policy retrieval and read-only CSV/JSON tools; no database, embeddings or agent memory |
| Event release | **Still open** | Natural-expiry soak, logout/reboot autostart, event HTTPS, registry image publication, repeated human quality evaluation and 90-minute attendee timing remain separate work |

## Real VM cases and cost

| Case | Policy | Native model attempts | Calculated model cost | Critical checks |
| --- | --- | ---: | ---: | --- |
| bridge | baseline | 6 | $0.00145830 | Pass |
| bridge | trained | 7 | $0.00133872 | Pass |
| bridge | switchyard | 7 | $0.00131859 | Pass |
| bridge-recovery | baseline | 7 | $0.00182790 | Pass |
| bridge-recovery | trained | 7 | $0.00085547 | Pass |
| bridge-recovery | switchyard | 8 | $0.00224506 | Pass |

These six tasks made **42 model attempts**, totaling **$0.00904404** in model cost calculated from returned provider usage and the dated OCI price configuration. They are not an invoice reconciliation. Include all reasoning/output tokens returned by OCI; do not confuse fictional freight with inference expense. Hosting, storage and network are separate.

All six passing bridge answers completed all five source tools and satisfied the 60-unit East gap, 60-unit DC transfer, start-of-day-2 arrival, $60 freight, HR-SUP-01 version citation, assumptions and recommendation-only checks. These deterministic checks do not certify every prose claim or production inventory logic.

For this one-sample-per-mode normal case, Switchyard cost about **9.6% less** than baseline. In recovery, it cost about **22.8% more**: extra calls/evidence acquisition remain charged. The [actual economics screenshot](../../5-economics/images/vm-policy-economics.jpg) shows the negative recovery difference. These small examples verify accounting and behavior, not a general optimization advantage. Monthly values assume the displayed 1,000 tasks and exclude infrastructure; repeat/rotate cases and review quality before making a business recommendation.

The [complete sanitized VM history](runtime-oci-vm-history.json) includes two two-call identity probes and the browser's one-call routine question: **47 model attempts**, **$0.00922306** total known calculated model cost. The routine answer is deliberately marked human-review-required, not a quality pass; it included an unsupported three-period assertion, illustrating why route success does not establish answer quality.

## Identity and artifact provenance

The new dynamic-group rule matches only the new VM's `instance.id`. Its new policy is exactly compartment-scoped `use generative-ai-family`. Both were verified via OCI; this is not an exhaustive audit of inherited tenancy permissions. No operator OCI key/config was uploaded or mounted. The gateway uses native OCI calls with a refreshing SDK signer, not an API-key fallback or an OpenAI endpoint bridge.

The refresh proof makes one real call, marks the old SDK token validity predicate false, then makes the next real call through the same gateway adapter. The SDK obtains a new security token and inference succeeds. No token, certificate, private key or token hash is exported. This proves the real automatic-refresh code path under forced invalidity; it is **not** an hour-long natural-expiry soak.

Final immutable local image ID: `c850ddacd1a5cab94373ca7ba75239b3271ad2da9bbfe338de7e69ddafe517a1`. Base image digest: `sha256:4766d8b510c428e595d74b9cc5bbb2fae8e26316fffb4adc89908d79aacd58a2`. This image is not published to a registry. Source/dependencies are in the repository; the final manifest includes deployed source hashes that were checked against this source tree.

The six-case backend suite and refresh proof ran on the [backend-tested manifest](runtime-oci-vm-backend-manifest.json). The final image adds only the history-view display correction; backend Python hashes are identical. A fresh browser-initiated native OCI request passed on the final image, and all earlier task/event/cost records survived its container recreation. The identity label was set only after the real proof; a UI label alone remains insufficient evidence.

Versions: Python 3.12.13, LiteLLM 1.102.0, NeMo Switchyard 0.4.0, plugin 0.1.0 pinned to NVIDIA commit `435d3b9ac928db77f88c36e85c170ed6b15856a6`, OCI SDK 2.193.0. The final lock successfully installed on ARM. Its native-wheel pin intentionally avoids the upstream example's editable UV source override.

## Failures preserved and fixes applied

- The first operator-auth answer skipped `get_shipment`: critical grading failed. The controller now requests missing successful evidence before finalizing, within its eight-call/twelve-tool bounds. The failed trial remains in [operator history](runtime-oci-run-history.json).
- An unpaced earlier operator suite reached the real 30 RPM limit. The live verifier now waits 16 seconds between tasks. The limit was not relaxed; that zero-inference failed task remains in history.
- Local WSL Docker Hub access timed out. Building on the real VM succeeded, including native ARM wheels.
- Boot setup omitted `ufw`; cloud-init recorded an error. The package/rules were corrected on this VM and the source template now installs `ufw`, Git and CA certificates. A fresh-from-zero cloud-init replay has not been performed.
- VPN/current-egress mismatch prevented SSH. After explicit approval, one current-operator /32 SSH rule was added to the **pilot NSG only**. Shared networking stayed unchanged. Host UFW is active with the three approved SSH sources; app 8080 and gateway 4000 bind loopback only.
- Windows-origin source modes prevented the non-root image user from reading app files. Dockerfile now grants read/traverse only to public code/artifact/fixture trees; private credential mounts remain restricted.
- Older podman-compose misquoted inline Python healthchecks. A single executable probe now returns success for the real service and failure for a closed endpoint; both containers are healthy.
- LiteLLM's telemetry redaction tried to deep-copy the instance signer's lock. The opaque signer wrapper now preserves identity on copy; regression coverage and the clean native refresh proof passed.
- History selection retained the previous input case/policy. The frontend now synchronizes those selectors and the economics cohort; browser verification confirmed recovery/Switchyard alignment.

Switchyard threshold **0.3**, history window **8**, and `efficient_first` are disclosed pedagogical choices. A controlled tool error is translated to native IR `is_error`; actual native dimension evidence and selected models are recorded. Default 0.5 would fall open for the approximately 0.462 single-error signal. These settings are not calibrated production optimization. The trained classifier likewise uses historical portfolio labels and is not calibrated to the retail OCI pair.

## Access, scope and operation

The VM suite checks unauthenticated denial, unknown properties/arbitrary policy denial, registered-but-forbidden group denial with zero inference, SSE replay, export hygiene and complete usage. This is the workshop's **application gateway around embedded LiteLLM**, not LiteLLM Proxy virtual keys/budget features. Failed/unknown usage is not zero; explicit fallback attempts and conservative daily reservations are retained. SDK-internal retries and invoice reconciliation remain accounting limits.

Only the dedicated pilot resources were created/changed. Existing helper assets, shared subnet/security lists and unrelated policies/VMs were untouched. Private IDs, endpoint, SSH key, passwords, raw SQLite and resource state remain outside Git.

An optional combined extra-account/lingering script was rejected by automatic approval review and was **not executed**. Existing credentials and host session behavior were preserved; no extra app account or user lingering was enabled. Keep the private SSH access path available for this pilot. Logout/reboot persistence is not certified. A separate IP-discovery diagnostic was performed only after explicit user approval; it is not an automatic deployment step.

The VM remains running for review with its original shutdown scheduled **November 30, 2026, 8:22 PM PST**. Estimated compute/RAM is $0.528/day, with a $1/day infrastructure planning allowance and configured **$2/day inference application allowance**, below the approved $25/day plan. Application counters are not an all-in OCI billing cap. Shutdown does not delete boot storage or IAM; the private state ledger identifies exact pilot resources for later scoped cleanup. No Git commit/push or Pages publication was performed.

## Pilot screenshots

These show real OCI inference through the VM principal. They are recorded pilot evidence, not synthetic events or a claim that a learner completed the workshop.

![Actual VM routing dashboard](../../4-routing/images/vm-routing-dashboard.jpg)

![Actual recovery economics, including a negative Switchyard difference](../../5-economics/images/vm-policy-economics.jpg)
