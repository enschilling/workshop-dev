# Lab 2: Deploy and Verify Cloud Identity

## Introduction

Start the reviewed application stack on your prepared VM. Prove that a real model call succeeds through the gateway without adding a user OCI signing key to a container or browser.

**Estimated Time:** 15 minutes

### Objectives

- Deploy immutable container artifacts using the approved event configuration.
- Distinguish application readiness from successful authenticated inference.
- Identify the gateway's instance principal and the evidence of its use.

### Prerequisites

- Lab 1 complete; remain on the assigned VM with `RETAIL_BUNDLE` and `RETAIL_EVENT_ENV` set.
- Images are prefetched; networking, instance-principal IAM and protected secret references are prepared.
- The approved Compose artifact must declare distinct participant service/container names and persistent usage storage. The source is in `runtime/deploy/compose.yaml`; VM/ARM qualification remains pending.

## Task 1: Inspect the deployment plan

1. Open the released Compose file in an editor. Check immutable image digests, non-root application execution where supported, participant volume names, health checks, restart behavior and approved port mappings.

1. Confirm that the gateway's instance-principal signer can access the required OCI identity endpoints from its container network. The metadata path must not be exposed to the browser or an untrusted generic URL-fetch tool.

1. Confirm no host OCI configuration directory/private key is mounted. An environment variable named `OCI_AUTH` alone does not grant permissions; the selected gateway provider/signing callback and IAM must implement the identity path.

1. Review the event's explicit resource/spend plan. Starting containers on an existing VM still uses billable host capacity and can trigger paid model calls. This lab does not create a second VM, gateway or database.

## Task 2: Start the approved stack

1. Start only your assigned deployment:

    ```bash
    <copy>
    podman compose --env-file "$RETAIL_EVENT_ENV" -f "$RETAIL_BUNDLE/compose.yaml" up -d
    podman compose --env-file "$RETAIL_EVENT_ENV" -f "$RETAIL_BUNDLE/compose.yaml" ps
    </copy>
    ```

    **Expected result:** Required services become healthy using the released artifacts. Use the source Compose file from `runtime/deploy` after the facilitator has built and qualified the event image.

1. If readiness exceeds two minutes, save the failing service name and ask a helper. Avoid repeated restarts, which can obscure the first failure and lose in-memory evidence. Keep using the known-good reference deployment for observation if necessary, labeled as such.

## Task 3: Verify inference, not just startup

1. Open the supplied HTTPS application URL and authenticate as your participant. The **Environment** panel shows source revision, evidence origin, identity type and retrieval backend. Inspect the run-start event for configuration/data fingerprints and the environment API for pinned package versions. Identity labels are configuration, not proof.

1. Choose **Routine supplier question** and **Trained routing**, then click **Run request**. The app uses approved server-defined prompts; it has no free-text prompt box.

1. Open **Live trace**. Record a completed model call with status, route, actual deployment, latency, usage coverage and a correlation identifier. The system must label synthetic/demo events if any are used; they cannot pass this checkpoint.

1. Have the facilitator correlate the request with gateway logs and available OCI audit evidence. Identity type should be `instance_principal`, backed by the expected VM principal. Do not export security tokens to prove this. A successful health endpoint or a printed identity label alone does not prove signed inference.

## Task 4: Inspect the trust boundary

1. Use browser developer tools if familiar, or the facilitator's sanitized trace, to verify the browser calls the retail backend rather than the OCI inference endpoint directly. No OCI key or gateway master key should be delivered to the browser.

1. Confirm the server's tool allowlist excludes shell execution and arbitrary network fetch. A VM instance principal represents a host trust boundary: other processes with host access can inherit its permissions. This deployment is an isolated training environment, not per-process workload isolation.

## Troubleshooting

- 401/403: operator checks gateway signer, identity membership, GenAI IAM, model scope and selected region; do not add an API-key fallback.
- App healthy but inference fails: inspect the correlated gateway request rather than declaring deployment complete.
- Missing usage: record unknown; inference may pass while the economics checkpoint remains incomplete.

## Completion checkpoint and recap

Record healthy deployment plus a real identity-backed inference call. Note any missing cost fields. Explain the difference between the app's gateway credential and the gateway's OCI identity. Continue to Lab 3.

## Acknowledgements

- **Last Updated By/Date:** Workshop development team, November 29, 2026
