# Workshop 3 Lab 2 — Extend the Saved Review with OpenAI

## Introduction

Choose **one** change. Define the failure before asking for code. Your partner should be able to tell which claim became easier to check or which mistake the new warning prevents.

Estimated Time: 32 minutes for either choice. Spend 12 minutes planning and testing, then 20 minutes implementing and reviewing.

### Objectives

- Write a test that fails for the missing behavior.
- Review an OpenAI-assisted patch and demonstrate one working change.

### Prerequisites

A [passing baseline](../03-01-review-baseline/review-baseline.md), the running preview and your event coding workspace. Use terminal two in `asterion-launch`.

## Task 1: Define your acceptance test

1. Open `tech-trek/feature.mjs`, `contract.mjs`, `sample.mjs`, `baseline.test.mjs` and `my.test.mjs` inside the starter. The browser passes one authorized response to `packet()`. The function `present()` decides what to show. The supplied panel renders its output.
2. Read just your chosen row.

| Choice | Acceptance condition |
| --- | --- |
| **Links** | The mass opens SIM-B with +0.4 kg and 96%. The inspection list opens TP-B-01 at its versioned passage. A changed ID follows the new record. An unresolved citation shows **Source unavailable**. |
| **Alert** | Keep B and its original decision sources visible. Show different guidance for a missing plan and a failed lookup. Hide old checks in both cases. Restore both requirements without a warning when the plan returns. |

3. Give the event’s OpenAI coding assistant the five starter files above, or their contents, and your chosen condition. Use the sample records only. Replace the bracketed text.

    > I chose [Links or Alert]. My acceptance condition is [paste the condition]. Trace the claim to its data field. Explain which behavior must survive. Propose one small failing Node test for my.test.mjs. Use the existing imports. Do not implement the feature yet.

4. Inspect the proposed assertion. It should fail if the feature is missing. Add the test to `tech-trek/my.test.mjs`, save it and run it.

    ```bash
    <copy>
    node --test tech-trek/my.test.mjs
    </copy>
    ```

5. Expect a failed assertion for the missing source or warning. A syntax error, bad import or empty test file does not count. Record the failing assertion.

## Task 2: Implement your choice

Use **one** prompt. Ask for a proposed diff and read it before applying it.

**Links**

> Change only present() in feature.mjs. Bind the mass and inspections to the exact records in this authorized response. Use the resolver and returned IDs, support a changed ID and handle a missing row. Never construct a URL or fetch evidence. Explain how I can verify the actual destinations.

**Alert**

> Change only present() in feature.mjs. Use the lookup status even when stale checks are present. For absent, display “No current test plan found for Design B. Ask engineering to confirm the plan.” Use the saved design in the message. For unavailable, display “We couldn’t check the test plan. Retry the lookup.” Return no checks in either failure state. On found, clear the warning and use the current checks. Preserve decision sources.

1. Reject changes to the gateway, database, credentials, saved review, tests supplied by the workshop or the original journey. Apply the minimal edit to `tech-trek/feature.mjs`.
2. Review both edits and rerun your test.

    ```bash
    <copy>
    python tech-trek/work.py diff
    node --test tech-trek/my.test.mjs
    </copy>
    ```

3. Refresh **Tech Trek preview** and click **Reopen live review**. For Links, click a source. For Alert, choose **Plan absent** and then **Current response**. These switches affect only this tab. You do not need to restart the server.

## Task 3: Use hints only if needed

**Hint 1 — Trace the claim.** Inspect the sample response and compare the saved decision sources with the current plan. Which part can change after the decision is saved?

**Hint 2 — Find the field.** Links uses `row?.source_id` and `plan.plan_id`. The resolver checks both ID and kind. A null result means unavailable. Alert uses `plan.plan_status`. A successful empty lookup is `absent`. A failed lookup is `unavailable`.

**Hint 3 — Complete one fragment.** For Links, complete `massSource: resolve(records, "simulation", /* returned ID */)` and use kind `"plan"` for `planSource`. For Alert, use `if (plan.plan_status === "found") return {warning: "", checks: plan.required_checks};` before choosing the warning and returning an empty list. Include `review` in the function arguments if you need the saved design.

If you need to start again, run `python tech-trek/work.py reset`. It backs up your two edits under `state/trek-backup-*` and restores just the starter files. Refresh the preview. Keep your original before file, identity and review.

## Check your work

Show your partner the failing assertion, the passing test and one visible change. Identify a suggestion you corrected or an assumption you checked.

Continue to [Lab 3](../03-03-verify-review/verify-review.md).

## Acknowledgements

The plan, edit and test sequence adapts the Oracle LiveLabs Vibe Coding workshop.
