# Lab 1: Prepare and Inspect the Environment

## Introduction

Confirm your assigned environment and deployment paths before calling a model. You will use prepared infrastructure, not create a new network, identity or cluster.

**Estimated Time:** 10 minutes

### Objectives

- Identify your VM, app URL and deployment bundle.
- Distinguish your app login from the gateway's OCI identity.
- Locate the scenario and routing controls.

### Prerequisites

- The VM connection, app URL, participant login, bundle path and environment-file path supplied by your instructor.
- Your assigned model-call allowance and cleanup scope.

## Task 1: Review your access details

1. Check the following information without putting passwords, hostnames or resource IDs in the shared worksheet:

    | Detail | Purpose |
    | --- | --- |
    | Participant login | Scope your sessions, runs and exports |
    | VM connection | Run your assigned deployment commands |
    | App URL | Open the dashboard over HTTPS or the supplied SSH tunnel |
    | Deployment-bundle directory | Locate `compose.yaml` |
    | Environment-file path | Select the prepared image and configuration |
    | Source/image revision, allowance and cleanup owner | Identify and bound your work |

1. Confirm whether you own a dedicated stack or are using a shared application. Start/stop commands apply only to a stack assigned to you.

## Task 2: Check the prepared runtime

1. Connect to your assigned VM using the supplied method. Run:

    ```bash
    <copy>
    uname -m
    podman --version
    podman compose version
    </copy>
    ```

    **Expected result:** The architecture matches the supplied image, and Podman plus Compose are available. Ask your instructor if a required command is missing.

1. Set the two paths supplied for your environment:

    ```bash
    <copy>
    read -r -p 'Absolute deployment-bundle directory: ' RETAIL_BUNDLE
    read -r -p 'Absolute environment-file path: ' RETAIL_EVENT_ENV
    test -f "$RETAIL_BUNDLE/compose.yaml"
    test -f "$RETAIL_EVENT_ENV"
    </copy>
    ```

    **Expected result:** Both file checks succeed. The bundle path is the directory containing `compose.yaml`, not the workshop root.

## Task 3: Locate the application controls

1. Open the supplied app URL and sign in with your participant login. A stack that has not started will become available in Lab 2.

1. Locate **Scenario**, **Routing policy**, **Use approved retail tools** and **Run request →**. Confirm the three routing choices are available.

1. Choose **Environment** in the header. Read the evidence origin, retrieval backend, identity type and revision. This workshop's prepared data backend is `fixture-lexical`.

    ![Example application environment panel](images/environment-panel.jpg)

1. Explain the two identities: your login authorizes app access; the gateway's VM instance principal signs OCI model requests. An identity label describes configuration; the signed-request confirmation in Lab 2 verifies its use.

## Troubleshooting

- Missing path or command: check your assigned handoff with the instructor.
- App unavailable: complete Lab 2; for an SSH-tunnel URL, keep the supplied tunnel open.
- Wrong participant or environment: correct the assignment before running a request.

## Completion checkpoint and recap

Record the revision, available policies and cleanup owner in **Learner Worksheet**. Keep connection details and credentials private. Continue to Lab 2.
