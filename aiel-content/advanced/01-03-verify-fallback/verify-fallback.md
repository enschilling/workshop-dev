# Workshop 1 Lab 3: Verify Fallback and Save the Route

## Introduction

Trigger a controlled primary failure, inspect the compatible fallback, and verify that a fresh Python process can use your exported tool route.

Estimated Time: 23 minutes

### Objectives

- Verify the attempted route and actual serving model after a controlled failure.
- Save your policy and validate a simulation tool-call continuation from a fresh client.

### Prerequisites

Complete Lab 2 and keep the active routing policy and the fixed-model results in your assigned Sandbox.

## Task 1: Trigger a controlled fallback

1. From the extracted project root, run the fallback drill.

    ```bash
    <copy>python -m advanced_track.lab1 fallback</copy>
    ```

2. Open `state/fallback.json`. Find the `injected_before_dispatch` attempt and the completed attempt. Compare the selected group, the fallback's actual serving model, the complete chart answer, and end-to-end latency.
3. Use the chart rubric from Lab 1 to evaluate the fallback's answer. The injected primary failure happened before a provider call. The completed fallback should report real OCI inference.

## Task 2: Save and check the tool route

1. Export the active policy and route to your private workspace.

    ```bash
    <copy>python -m advanced_track.lab1 export</copy>
    ```

2. Start a new Python process to load the saved files and ask, “Which Asterion design should advance for sourcing, and why?”

    ```bash
    <copy>python -m advanced_track.client state/handoff.json</copy>
    ```

3. Open `state/route-check.json`. Find the tool-call ID and the A, B, and C rows returned by the simulation lookup. The continuation should explain why B advances. Verify the actual serving deployment and compare the policy revision in both gateway traces with the saved revision.

## Task 3: Reopen or recover the tested route

Keep `state/handoff.json`, `state/policy.json`, and the trace evidence in your reservation. If your active policy becomes unusable, restore the facilitator-approved recovery policy from `01-model-routing/policy.recovery.json` into `state/active-policy.json`. Export the restored configuration and repeat the fresh-client check before moving on.

Continue to the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
