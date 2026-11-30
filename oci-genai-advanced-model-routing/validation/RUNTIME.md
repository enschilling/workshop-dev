# Runtime execution record

**Date:** November 29, 2026. Scope: the standalone retail Sandbox workshop runtime. This is targeted runtime validation, not a passed 90-minute attendee event or a VM deployment certification.

## Evidence layers

| Layer | Result | Evidence and limit |
| --- | --- | --- |
| Python logic/integration tests | 7 passed | Unknown usage, deduplication, sessions, scope, fixture arithmetic, independent quality rubric, native Switchyard error history, daily reservations and actual LiteLLM fallback |
| Synthetic HTTP E2E | 6/6 passed | [Machine record](runtime-synthetic-e2e.json); real app/gateway/LiteLLM/Switchyard, synthetic provider/usage/prices |
| Native OCI HTTP E2E | 6/6 passed | [Machine record](runtime-oci-operator-e2e.json); actual OCI GPT-OSS 120B/20B calls, operator API-key identity |
| Browser | Passed inspected desktop flow | Login, synthetic labels, live SSE trace, recovery, native efficient/capable selection, usage updates, grounded answer, no captured warnings/errors |
| Local Linux image build | Blocked | Podman available in WSL; official Python base image pull exhausted retries with Docker Hub connection timeout. No image digest/release claimed |
| VM provisioning | Resources created; guest deployment blocked | User approved the exact scope; A1 VM RUNNING, NSG, SSH key, single-VM dynamic group and compartment GenAI policy created and verified. Operator SSH is unreachable from this machine |
| VM instance principal/refresh | Not tested | Operator-auth calls do not certify this path; signer adapter is implemented, deployment qualification pending |
| Oracle 26ai/vector retrieval | Not implemented | Runtime uses explicitly labeled lexical policy fixtures; no DB credentials, embeddings or index were tested |
| Human event timing/quality | Pending | 90 minutes is a planning allocation; prose and participant experience require review |

Core versions: LiteLLM 1.102.0, NeMo Switchyard 0.4.0, switchyard-litellm 0.1.0 from NVIDIA commit `435d3b9ac928db77f88c36e85c170ed6b15856a6`. Python 3.12.13. Native OCI SDK 2.193.0. The dependency lock resolves package versions and pins the plugin Git revision. Its native-engine entry was corrected to the tested published 0.4.0 wheel (no declared dependencies), avoiding the upstream example's editable UV source override. A clean re-resolution with `--no-sources` was attempted but package-registry connectivity timed out; installation of the final lock on Linux/ARM remains a release gate. The lock it is not a signed supply-chain attestation.

## Final paced OCI suite

| Case | Policy | Model attempts | Computed model cost | Critical checks |
| --- | --- | ---: | ---: | --- |
| bridge | baseline | 6 | $0.00145020 | Pass |
| bridge | trained | 7 | $0.00140432 | Pass |
| bridge | switchyard | 7 | $0.00148232 | Pass |
| bridge-recovery | baseline | 7 | $0.00186705 | Pass |
| bridge-recovery | trained | 8 | $0.00144413 | Pass |
| bridge-recovery | switchyard | 7 | $0.00142868 | Pass |

The six runs made **42 model attempts**, totaling **$0.00907670** in calculated model cost using actual returned tokens and the reviewed dated price configuration. This is not an OCI invoice reconciliation. All costs exclude hosting, storage, networking and the fictional freight.

All five tools completed successfully for each passing bridge task. The rubric checks a 60-unit East gap, 60-unit DC transfer, start-of-day-2 arrival, $60 freight, source/version citation, assumptions and no executed action. It does not establish production retail correctness, human prose quality or model accuracy beyond these fixture constraints.

The final normal-case Switchyard run cost slightly **more** than that suite's baseline; the recovery sample cost less. The dashboard's bridge aggregate also includes earlier compatible trials and reports a different sample mean. Neither result is evidence of general savings. Comparisons preserve signed differences, quality status and cohort membership; repeat and rotate order before a business recommendation.

## Failures retained and fixes

The [complete sanitized operator run history](runtime-oci-run-history.json) retains earlier trials rather than keeping only favorable runs. Total known calculated model cost across that history is **$0.01821692**.

1. The first baseline answer had correct arithmetic and citation but skipped `get_shipment`. Its critical rubric failed. The controller now requests missing evidence before allowing a final result, within the existing bounded eight-call loop. That earlier configuration remains visible and is excluded from matched comparisons by its incompatible fingerprint.
2. An unpaced six-case sequence reached the participant's real 30 RPM limit before the final recovery task, which failed with zero inference attempts. The verifier now waits 16 seconds between live runs; the rate limit itself was not relaxed. This failed task remains in history and the compatible recovery cohort, preventing an all-passed matched claim for that aggregate.
3. At Switchyard's default 0.5 threshold, a single error signal (native confidence about 0.462) falls open. The documented workshop configuration uses threshold 0.3/window 8. Native evidence now records `dimensions` and actual capable selection. This is a pedagogical parameter choice, not proof of optimal routing.

The synthetic fallback test injects an actual HTTP 503 at the local provider, exercises real LiteLLM and the explicit gateway fallback, and verifies the failed attempt's cost remains unknown while the successful fallback cost is retained. No cloud outage was induced. Three dependency TypedDict warnings appeared in that test; all assertions passed.

## Access and accounting checks

The HTTP suite checks unauthenticated denial, unknown properties/arbitrary policy denial, a valid participant denied the registered `retail-admin-test` group with zero model attempts, and cross-participant run/export denial. Enforcement belongs to the workshop gateway around embedded LiteLLM, not native LiteLLM Proxy virtual keys.

SSE replay uses persisted event IDs/sequences and Last-Event-ID; replay did not create duplicate usage. Exports contain no authorization headers or password hashes. Tests cover unknown costs and retaining reservations after unknown outcomes. Daily application limits are not an all-in OCI billing cap. SDK-internal retries and provider invoice reconciliation remain limits of observed accounting.

## Remaining release work

Complete guest access to the provisioned [VM](../runtime/deploy/README.md), qualify Linux/ARM build and Compose, prove principal signing/refresh, publish immutable images, and test restart/HTTPS/cleanup on the actual VM. Implement and validate the Oracle 26ai retrieval path before presenting it as live. Complete repeated quality/cost benchmarking and a timed human pilot. No Git commit, push, Pages publication or helper resource modification occurred. Cloud resources were subsequently provisioned following explicit user approval, as recorded below.

## Approved VM provisioning follow-up

On November 29, the user explicitly approved the dedicated VM, NSG, SSH key, VM-specific dynamic group and compartment-scoped GenAI policy within $25/day. These resources were created in the helper environment: training compartment in Ashburn, 1 OCPU/8 GB A1, 50 GB boot, public IP, two operator-only /32 SSH ingress rules, and outbound access. The VM is RUNNING. Private OCIDs and host address are retained only in the operator state ledger.

The exact `instance.id` membership and single `use generative-ai-family` compartment statement were verified through OCI. Inherited subnet rules permit SSH from the existing home-operator /32, internal VCN traffic and ICMP; an internet-gateway default route is present. No shared helper, subnet, security-list or existing policy was modified. No public app/gateway port was opened.

Guest access is blocked: WSL SSH reports connection refused; native Windows TCP 22 times out. Console capture proves Ubuntu 24.04 ARM booted and `ssh.socket` is listening. Local route inspection shows the current machine uses a corporate interface. No configured SSH proxy was found. The operator was asked for an approved network/proxy path; ingress was not broadened.

Cloud-init installed the deployment packages and scheduled shutdown at **November 30, 2026, 8:22 PM PST**. Its firewall command failed because `ufw` was absent from the base image; the public cloud-init template now explicitly installs `ufw`, Git and CA certificates. The running VM still requires that package/rule correction once authorized SSH access works. OCI ingress remains restricted; app deployment has not started.

The existing Run Command plugin is running, but no existing command-execution IAM policy was found. A read-only diagnostic was submitted, remained unexecuted, and was canceled; no extra management IAM grant was added. Automatic approval review also rejected an external IP-discovery diagnostic because it would disclose network metadata to a third-party service; that request was not executed or bypassed.

The next action is to restore the approved operator SSH path, install/configure `ufw` on this VM, upload the prepared public bundle and instance-principal config (no user signing key), then build/start the ARM containers and execute the real identity/refresh/HTTP/browser suite. **Provisioning is not an instance-principal validation pass.** The prior six live OCI cases remain operator-auth evidence only. Compute/RAM estimate remains $0.528/day, with $1/day infrastructure allowance and $2/day application inference allowance; no inference calls were made by this VM. Shutdown does not remove boot storage or IAM; retain the private resource ledger for scoped teardown.
