# Lab 1: Prepare and Inspect the Environment

## Introduction

Confirm the prepared environment, deployment artifacts and permissions before starting paid model calls. You will use your assigned participant resources rather than creating a new network, identity domain or cluster.

**Estimated Time:** 10 minutes

### Objectives

- Identify the prepared VM, application bundle and gateway configuration.
- Separate cloud deployment credentials from runtime workload identity.
- Confirm the dataset and participant scope used by every subsequent lab.

### Prerequisites

- The facilitator has completed the release gates and supplied an approved participant handoff.
- For a documentation review, use the fixtures and contracts; do not invent missing runtime artifacts.

## Task 1: Review the participant handoff

1. Obtain these values privately from the facilitator:

    | Value | Purpose |
    | --- | --- |
    | Participant/team identifier | Scope application sessions and evidence |
    | VM connection method and host | Run approved deployment commands |
    | HTTPS application endpoint | Access your deployed application |
    | Absolute deployment-bundle directory | Contains approved `compose.yaml` and pinned images |
    | Absolute nonsecret event environment file | Contains endpoint/configuration references, not key values |
    | Source revision and image digests | Identify exactly what you deploy |
    | Model-call allowance and cleanup owner | Bound cost and resource responsibility |

1. Confirm the image and bundle exist in the released event package. This repository ships build source and Compose under `runtime/deploy`; the facilitator must build and qualify the image before class. If missing, stop the live path and record the release gate rather than substituting the upstream Northwind application.

1. Confirm the host is the assigned workshop VM. Do not paste its address, access token or private deployment output into shared worksheets.

## Task 2: Connect and inspect the runtime

1. Open Cloud Shell or your prepared SSH terminal and connect using the event's approved method. Run these read-only checks on the assigned VM:

    ```bash
    <copy>
    uname -m
    podman --version
    podman compose version
command -v ufw
sudo ufw status
    </copy>
    ```

    **Expected result:** The machine architecture matches the released image, and Podman plus its Compose provider are installed, and the host firewall shows the approved operator SSH rules. The tested Ubuntu image required an explicit `ufw` package; absence is a facilitator setup failure, not an attendee install step. Do not install or upgrade host packages during class to compensate for incomplete preparation.

1. Set paths interactively. The environment file may contain resource references but must not contain a user OCI private key or raw gateway/master credential:

    ```bash
    <copy>
    read -r -p 'Absolute deployment-bundle directory: ' RETAIL_BUNDLE
    read -r -p 'Absolute nonsecret event environment file: ' RETAIL_EVENT_ENV
    test -f "$RETAIL_BUNDLE/compose.yaml"
    test -f "$RETAIL_EVENT_ENV"
    </copy>
    ```

1. Inspect the bundle's release summary, image digests, services and configuration references without dumping protected secret files. The minimum services are the retail backend/UI and embedded LiteLLM gateway; the classifier loads in the gateway and both services use the persistent SQLite directory. The data retrieval service can be separately prepared.

## Task 3: Establish the baseline and boundaries

1. Confirm all three required application modes: **Fixed capable baseline**, **Trained routing** and **NVIDIA Switchyard**. The facilitator must qualify the pinned Switchyard integration before event release; if it is missing, the core environment is not ready.

1. Confirm the gateway signs OCI requests using the VM instance principal. The app's scoped LiteLLM credential is resolved server-side through protected server-side files. Workload identity removes user OCI signing keys; it does not eliminate application user authentication or gateway authorization.

1. Review the Harbor Retail fixture summary: SKU `TRAIL-750`, shipment `SH-204`, stores East/West, and a distribution center. All data is fictional and read-only. Your participant identity determines which evidence/results are visible.

## Troubleshooting

- Missing bundle, endpoint or image: facilitator preparation is incomplete. Continue as a document review, not as a passed deployment.
- Compose command unavailable: the host image needs operator correction; do not improvise a new toolchain.
- Wrong VM or team identifier: stop before deployment. Correct the handoff rather than broadening access.

## Completion checkpoint and recap

Record the source revision, image digests, permitted modes, participant alias and allowed spend, excluding secrets and hostnames. Explain which identity the gateway will use. Continue to Lab 2.

## Acknowledgements

- **Last Updated By/Date:** Workshop development team, November 29, 2026
