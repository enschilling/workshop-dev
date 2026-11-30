# Lab 2: Deploy and Verify Cloud Identity

## Introduction

Start your assigned app stack and make a real OCI model call. Verify inference separately from service startup.

**Estimated Time:** 15 minutes

### Objectives

- Start the prepared app and gateway containers.
- Inspect a model call, selected model and usage in the dashboard.
- Explain how instance-principal signing removes the need for a user OCI key.

### Prerequisites

- Lab 1 complete, with `RETAIL_BUNDLE` and `RETAIL_EVENT_ENV` set on your assigned VM.
- The prepared image, VM identity and protected server configuration supplied for the workshop.

## Task 1: Inspect the deployment

1. Inspect `compose.yaml` and identify the app and gateway services, supplied image ID/digest, health probes and persistent state mount. Check that no user `.oci` directory or OCI private key is mounted.

1. Confirm your assigned access method. The app is reached through the supplied HTTPS endpoint or SSH tunnel; the gateway endpoint stays server-side. Do not change firewall or IAM rules.

## Task 2: Start your assigned stack

1. If you own the stack, run:

    ```bash
    <copy>
    podman compose --env-file "$RETAIL_EVENT_ENV" -f "$RETAIL_BUNDLE/compose.yaml" up -d
    podman compose --env-file "$RETAIL_EVENT_ENV" -f "$RETAIL_BUNDLE/compose.yaml" ps
    </copy>
    ```

    **Expected result:** Both services show running and healthy. On a shared stack, inspect the running services with your instructor instead of restarting them.

1. Open the app and sign in. Select **Routine supplier question** and **Trained routing**. The overview has six cards. Open **Live trace** or **Cost by model call** for detail, then choose **Close** or press Escape to return. Signing in reopens the latest available model run. The scenario and routing controls configure your next request.

    ![Compact control room with run controls and six expandable cards displaying a saved run](images/app-ready.jpg)

    The screenshot illustrates the controls; select the scenario and policy specified in this step. The app submits a stored case when you click the button; it has no free-text prompt box.

## Task 3: Verify a signed model call

1. Click **Run request →**. Open the **Live trace** card while it runs: **Model routing decision**, **Model call started**, **Usage finalized** and **Task completed** should appear.

    ![Live request in the compact dashboard, showing the running state, GPT-OSS-20B selection, calculated cost and six trace events](images/routine-request-live.gif)

    This recording slows down a live **Routine supplier question** request under **Trained routing**. Watch the cost change from unavailable to a calculated amount when usage arrives. Your selected model, timing and cost can vary.

1. Expand **Inspect event** on a routing decision and a usage event. Record the actual model, input/output tokens, cost source and final coverage. Model cost remains pending until usage is known.

1. Confirm the response is nonempty. This routine answer is marked **Human review required**; completing inference does not automatically pass an answer-quality check.

1. Use the instructor's correlated signed-request confirmation to check that the gateway called OCI as the assigned VM principal. No user OCI signing key should be present in the browser, app image or runtime mounts. A healthy endpoint or an identity label alone is insufficient.

## Troubleshooting

- Services do not become healthy: note the service name and ask your instructor before restarting repeatedly.
- 401/403: verify your login and ask the instructor to check the assigned gateway/OCI identity; do not add a personal API key.
- App loads but inference fails: retain the run and its trace. Startup and model access are separate checks.

## Completion checkpoint and recap

In **Learner Worksheet**, record the model call and signed-request confirmation. Explain the difference between your app login and OCI workload identity. Continue to Lab 3.
