# Lab 6: Resolve the Disruption and Clean Up

## Introduction

Defend a recommendation using business evidence and a complete routing trace, then verify one access boundary and leave the environment in its assigned state.

**Estimated Time:** 10 minutes

### Objectives

- Combine grounding, routing and economics into a defensible result.
- Verify a permission boundary using an otherwise valid participant session.
- Retain sanitized evidence and clean up only participant-owned resources.

### Prerequisites

- Labs 1 through 5 complete or explicitly labeled supplied evidence.
- The facilitator has identified the registered forbidden model group and the participant cleanup scope.

## Task 1: Present the decision

1. Run the anchor case one final time only if needed; otherwise reuse the complete run from Lab 4:

    > Recommend the lowest-cost feasible response to SH-204. Protect East until the start-of-day-6 receipt, keep incremental freight at or below $100, cite the policy and show quantities and timing. Do not execute a stock transfer.

1. Give a two-minute explanation supported by the trace:

    - East needs 60 bridge units; West has sufficient stock for the six-day interval.
    - A 60-unit DC transfer arrives at the start of day 2 and costs $60, meeting the cap.
    - State the frozen demand, no-other-DC-commitments and approved-product assumptions.
    - Cite policy `HR-SUP-01` and its version; distinguish the recommendation from executed action.
    - Report selected policy/model calls, rubric result, complete/partial model-cost total and any projection assumptions.

## Task 2: Verify a governance boundary

1. Open **Environment** in the header and click **Verify model access boundary** once. This requests the prepared `retail-admin-test` model group, which is registered in the gateway but excluded from your participant credential.

1. Expect the app to report an authorization denial, with **HTTP 403**, **Expected denial verified** and **0 inference attempts**. A missing group, invalid credential or generic network failure does not establish model authorization. The app must enforce permissions server-side rather than trusting a disabled UI control.

    ![Expected model-access denial with zero inference attempts](images/access-check.jpg)

1. If the request succeeds unexpectedly, preserve the event and tell the facilitator. Do not guess additional model names or probe administrative endpoints. This check demonstrates the application gateway's model allowlist; it does not test database row authorization.

## Task 3: Export evidence and stop your app

1. Select the recommendation you will submit in **Recent runs**, open **Recommendation & evidence**, then click **Export run JSON ↗**. Open the downloaded `retail-run.json`; inspect its `run` and `events` sections. Keep fictional facts, model names, timings and usage; exclude secret values, private endpoint names, resource identifiers and identifying session details. Exports must be scoped to your participant.

1. If the event handoff explicitly assigns you ownership of this VM's participant stack, stop it with the same bundle and environment file used for startup:

    ```bash
    <copy>
    podman compose --env-file "$RETAIL_EVENT_ENV" -f "$RETAIL_BUNDLE/compose.yaml" stop
    podman compose --env-file "$RETAIL_EVENT_ENV" -f "$RETAIL_BUNDLE/compose.yaml" ps
    </copy>
    ```

1. On a dedicated stack, verify that your containers stopped. On a shared stack, leave the services running and record the cleanup owner in your worksheet. Do not use `down -v`, remove shared volumes, delete the VM/database, or stop a shared reference stack. Stopping containers does not stop VM billing. The facilitator owns cloud teardown and event-key revocation under the retention plan.

## Task 4: Complete the learner worksheet

1. Finish **Learner Worksheet**. Explain where the OCI identity resides, which evidence proves the business answer, and why a projection differs from measured savings.

1. Mark each checkpoint **live observed**, **supplied example**, **synthetic**, or **incomplete**. Completed documentation reading is not the same as live execution.

## Troubleshooting

- Cleanup scope unclear: stop cleanup and ask the facilitator; retain your evidence.
- Export includes secrets or another participant's data: do not share it; report the isolation issue and revoke affected credentials through the organizer.

## Completion checkpoint and recap

You can trace a retail recommendation from source evidence to model selection to cost, explain an enforced boundary and identify who owns remaining resources. The core includes LiteLLM and Switchyard verification. Optional next steps are alternate hosting, persistent memory and an explicitly authorized action workflow.
