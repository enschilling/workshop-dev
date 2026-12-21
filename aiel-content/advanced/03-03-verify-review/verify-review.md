# Workshop 3 Lab 3 — Verify the Change and Inference Cost

## Introduction

A useful change must survive bad evidence and leave the original workflow working. Test one feature, compare equivalent requests and demonstrate the result.

Estimated Time: 20 minutes, including 17 minutes for verification and 3 minutes for a partner demo.

### Objectives

- Demonstrate a working feature, a failure case and recovery on the same review.
- Verify the original decision, route, request counts and available usage evidence.

### Prerequisites

Your [edited starter and test](../03-02-extend-review/extend-review.md), preview, LiteLLM Logs and private `state/trek-before.json`. Use terminal two in `asterion-launch`.

## Task 1: Run your feature checks

1. Run **one** command for your choice. Each command runs the original Python checks, JavaScript baseline, economics check, your test and the selected acceptance tests.

    | Choice | Command |
    | --- | --- |
    | Links | `python tech-trek/work.py links` |
    | Alert | `python tech-trek/work.py alert` |

2. Expect all tests to pass. Read `state/trek-tests.txt` and `state/trek.diff`. If a test fails, ask the assistant to explain the assertion using the sample data. Fix the feature and rerun the same command.
3. Refresh the preview. Open the browser’s **Network** panel, select **Fetch/XHR** and click **Reopen live review**. Expect one review request. Note its **Execution trace** request ID. Clear the network list and perform just your selected sequence.

### Links

- Click **SIM-B** beside the mass. In the evidence panel verify Design B, +0.4 kg and 96%. Click **TP-B-01** beside the checks. Read the actual version and passage confirming the mounting inspection and leak test.
- Select **Unknown sources**. Both claims should show **Source unavailable** with no working source link. Check the passing test that substitutes different IDs and introduces a record of the wrong kind.
- Select **Current response**. Confirm the original links work again.

### Alert

Keep B and its original source IDs in view through these changes.

| Review scenario | Expected behavior |
| --- | --- |
| Current response | Both sourced requirements appear without a warning. |
| Plan absent | No current test plan found for Design B. Ask engineering to confirm the plan. Hide both checks. |
| Lookup unavailable | We couldn’t check the test plan. Retry the lookup. Hide both checks. |
| Current response | Both checks return and the warning clears. |

The selector simulates the lookup result locally. Restoring **Current response** uses the last response. Click **Reopen live review** in the next task to check the database again.

## Task 2: Verify the original workflow

1. Before reopening, confirm **zero** new Fetch/XHR requests for the feature interactions. A real reopen is a separate action. Reopen now and verify B, SIM-B, +0.4 kg and the current TP-B-01 requirements again. Check that the plan version matches the baseline.
2. With the same learner and unchanged policy, rerun the original tool question and reopen through the review handler.

    ```bash
    <copy>
    python tech-trek/trek.py verify
    </copy>
    ```

3. Compare `state/trek-before.json` with `state/trek-after.json`. Expect **PASS**, three fresh request IDs, the same decision, evidence and fixed tool deployment. Match the IDs to the underlying model in **Logs**. Verify the text orders and weights still match the saved profile in **Model Management**. The profile check alone cannot detect a change made in the gateway UI.
4. Record the two runs separately. Count logical completions, note retries and fallbacks, then sum available tokens and reported costs for each run. Keep any incomplete estimate **unknown**. The call count should stay fixed even if response lengths differ. Keep browser reopens and coding assistance outside this comparison.

    | Action | Before | After |
    | --- | --- | --- |
    | Original design question including tool result | 2 completions | 2 completions |
    | Reopen same review | 1 completion | 1 completion |
    | Local evidence interaction or status change | No additional inference | No additional inference |

5. Check the passing isolation test in the report. Ask the facilitator to confirm that the second test learner receives **Review not found** for your review ID under their own test identity. Keep private links and credentials in the reservation. If only the fixture test was run, label live isolation pending.

## Task 3: Demonstrate your change

Spend three minutes with a partner. Show the new behavior, a failure the test prevents and the restored review. Explain where B came from, which source supplies the checks and how you verified the effect on inference calls.

## Check your work

Keep your reviewed diff, test report and before/after measurements. Identify any substituted or missing live check before you present the result.

Continue to the [End-of-Day Recap](../99-end-of-day-recap/end-of-day-recap.md).

## Acknowledgements

This exercise extends the Asterion saved review and the LiteLLM routing checks from Workshops 1 and 2.
