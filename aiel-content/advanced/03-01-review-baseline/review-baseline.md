# Workshop 3 Lab 1 — Establish the Review Baseline

## Introduction

A review can show the right design for the wrong reason. Check the original workflow and record what it costs before changing the screen.

Estimated Time: 10 minutes.

### Objectives

- Verify the stored decision against the simulation and current test plan.
- Record the deployment, usage and request count for a repeatable comparison.

### Prerequisites

Your [Tech Trek preview](../03-00-tech-trek/tech-trek.md), the saved route profile and access to LiteLLM Logs. Use terminal two in `asterion-launch`.

## Task 1: Verify the starter

1. Run the local checks. They exercise the Launch handlers, the decision, both entry paths and rendering with sample data. They do not call a paid model.

    ```bash
    <copy>
    python tech-trek/test_review.py
    node --test tech-trek/baseline.test.mjs tech-trek/economics.test.mjs
    </copy>
    ```

2. Expect three Python tests and three JavaScript tests to pass. If either suite fails, stop and ask for the clean [starter](files/tech-trek.zip) in your existing Launch directory. Preserve your private `state` folder.
3. In **Tech Trek preview**, click **Reopen live review**. Find Design B and the original decision sources. Under **Evidence**, expand **View JSON**. Compare `simulations` with `current_plan`.

| Claim | Evidence to record |
| --- | --- |
| B adds 0.4 kg and meets the thermal limit | SIM-B, 96% peak |
| B requires a mounting inspection and leak test | B → BRACKET-B → TP-B-01, its version and supporting passage |

The stored decision identifies B. The app checks the current plan each time you reopen. The sourcing decision alone does not authorize engineering release.

## Task 2: Capture the comparison

1. Run the original design question through the reserved tool route and reopen this same review. Run this once before editing. It writes `state/trek-before.json`.

    ```bash
    <copy>
    python tech-trek/trek.py baseline
    </copy>
    ```

2. Expect **PASS**, B, SIM-B and TP-B-01. Record the two tool completions and the one review completion separately from your browser request. The first tool completion requests the simulations. The second uses the returned rows.
3. Find each printed request ID in LiteLLM **Logs**. Compare the actual model and deployment with your Workshop 2 trace or direct-entry seed. Compare the saved text orders and weights in `state/route-profile.json` with **Model Management**. Keep the policy fixed.
4. Record tokens, reported inference cost and retry or fallback counts separately. Mark missing or incompletely priced usage **unknown**. Keep the before file private. A failed live baseline requires facilitator recovery before you claim a live comparison.

## Check your work

You can show the two source records, three baseline completions and the serving deployment. Keep the before file and the same review for Lab 3.

Continue to [Lab 2](../03-02-extend-review/extend-review.md).

## Acknowledgements

This lab reuses the WMS 12118 review journey and the WMS 12107 inference measurement approach.
