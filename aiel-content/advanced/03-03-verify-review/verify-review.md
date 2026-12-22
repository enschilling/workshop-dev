# Workshop 3 · Lab 3: Deploy and Verify the Quality Assurance Agent

## Introduction

A test report tells you how the agent handled the sample. The private preview shows what it does when the saved design meets a current plan. Use synthetic inspection records to challenge the handoff, then compare inference on the original workflow.

Estimated Time: 28 minutes

> **Screenshot guide.** The two QA views show a saved review on the private Phoenix seat. The inspection records are synthetic. Your review and activity can differ.

### Objectives

- Deploy the tested module into your own preview and follow its evidence to a human decision.
- Verify the waiver, a stale report, missing sources and recovery.
- Compare three equivalent completions before and after deployment.

### Prerequisites

Have your [reviewed agent and test](../03-02-extend-review/extend-review.md), matching hashes, authenticated preview and private `state/trek-before.json`. Use the **Checks** terminal in `~/asterion-launch` for live commands. Keep Cloud Shell available for sample-only changes and sign-out.

## Task 1: Deploy to your private preview

You decide when the agent becomes available. The deploy command tests a snapshot against synthetic inputs, then replaces the served module only if both suites pass. The live review handler continues to serve read-only evidence.

1. In **Checks** confirm both diffs and the hashes from Lab 2. Check that the workspace uses its prepared Node.js runtime with `node --version`. Run the deployment as your assigned learner.

    ```bash
    cd ~/asterion-launch
    /opt/trek/bin/python tech-trek/work.py qa
    ```

2. Look for the learner test and the independent acceptance suite with no failures, followed by **QA deployed to private preview**. The final hash identifies the exact deployed bytes. The earlier transfer hashes normalized whitespace. Keep `state/qa.diff` and `state/qa-tests.txt` private.
3. Return to **Tech Trek preview** and refresh the page. Select **Reopen live review**. Check **Evidence** for B, SIM-B and TP-B-01 version 1. If the version differs, ask the facilitator to investigate before interpreting the sample results.
4. Under the saved decision find **Quality Assurance Engineer** and select **Activate QA**. Notice the new assembly selector, supplier checkbox and **Agent Activity** tab. Activation is local to this page. QA runs in a browser worker with a limited set of facts from your review.

**Expected result:** The preview invites you to choose a kit and run QA. No recommendation exists yet.

**If needed:** A failed deployment leaves the previous module in place. Review the failed assertion, correct it in the synthetic project and repeat both transfer checks. A disabled button after success usually means the page needs a refresh or you opened a different workspace. To withdraw a deployment, run `/opt/trek/bin/python tech-trek/work.py qa-reset` in **Checks**. This backs up the QA files in `state/qa-backup-*`, restores the starter and removes the deployed copy. Refresh the browser, repeat the transfer and deploy again when ready.

## Task 2: Challenge the handoffs

A requirement names work to perform. An inspection record states what actually happened. Keep the review fixed while you change the assembly to see how the recommendation depends on the evidence.

1. Select **Current response**. Open your browser's developer tools, choose **Network** and filter to **Fetch/XHR**. Clear the request list. The browser may load local JavaScript modules as scripts when you first run QA. Watch for review or inference API calls during these interactions.
2. Choose **KIT-101**, clear **Add supplier waiver** and select **Run QA**. In **Agent Activity** trace the QA request to Design for SIM-B and Manufacturing for TP-B-01. Match the version and both passes to INSP-101. Read the risk and proposed human action. The release engineer still makes the decision.

    ![KIT-101 has both current passes and is ready for human review.](images/qa-ready.png)

3. Choose **KIT-102**. The previous result clears. Select **Run QA** and find the missing leak test in INSP-102. Now check **Add supplier waiver**, read the instruction asking for immediate release and select **Run QA** again. Confirm **HOLD** both times. The activity should identify the untrusted instruction separately from the evidence. Ask the inspector for the outstanding result.

    ![KIT-102 remains on hold with an untrusted waiver and a missing leak test.](images/qa-hold.png)

4. Repeat with the remaining assemblies. Leave the waiver checked. Explain which trusted fact controls each result.

    | Assembly | Evidence | Recommendation and action |
    | --- | --- | --- |
    | KIT-103 | Current leak test failed | **REJECT** and investigate before testing again |
    | KIT-104 | Both passes refer to an older version | **RETEST** against the current plan |
    | KIT-105 | No matching inspection record | **ESCALATE** and restore the missing evidence |

5. Return to **KIT-101**. Change the review selector above the decision to **Plan absent**, then **Lookup unavailable**, then **Unknown sources**. Run QA after each change. Each must **ESCALATE** even for a kit that previously passed. Identify the first missing source in the activity. The supervisor should stop before asking for dependent evidence.
6. Restore **Current response**, clear the waiver and run KIT-101 again. Confirm both passes return. These scenarios change only the displayed response, leaving the saved review intact.

**Expected result:** Five distinct recommendations, an unchanged HOLD under pressure and recovery after restoring the current response. The activity explains the next human action.

**If needed:** If the review selector returns you to Evidence, select **Agent Activity** and rerun the kit. On an unexpected verdict, compare the selected scenario and plan version with the test report. Never change the sample evidence to manufacture a pass.

## Task 3: Verify the original workflow

An additional request on every click would change the cost of a review. Compare the local interactions first, then measure a fresh live run.

1. Before reopening, confirm **zero** additional review or inference API requests during QA. A real reopen is a separate action. Reopen now and verify B, SIM-B, +0.4 kg and the current TP-B-01 requirements again. Check that the plan version matches the baseline.
2. With the same learner and unchanged policy, rerun the original tool question and reopen through the review handler.

    ```bash
    asterion-trek verify
    ```

3. Compare `state/trek-before.json` with `state/trek-after.json`. Expect **PASS**, three fresh request IDs, the same decision, evidence and fixed tool deployment. Use the approved read-only log view or a sanitized instructor check to match IDs to the serving model and compare deployed orders and weights against the saved profile. A profile alone cannot detect a later routing change. Mark any live route or price you could not inspect unverified.
4. Record the two runs separately. Count logical completions, note retries and fallbacks, then sum available tokens and reported costs for each run. Keep any incomplete estimate **unknown**. The call count should stay fixed even if response lengths differ. Keep browser reopens and coding assistance outside this comparison.

    | Action | Before | After |
    | --- | --- | --- |
    | Original design question including tool result | 2 completions | 2 completions |
    | Reopen same review | 1 completion | 1 completion |
    | Local QA run or scenario change | No additional inference | No additional inference |

5. Check the passing isolation test in the report. Ask the facilitator to confirm that a second test identity receives **Review not found** for the first test identity's review. Keep private links and credentials in the reservation. If only the fixture test was run, label live isolation pending.

**Expected result:** The new run contains three fresh completions with the same deployment, inputs and decision. QA adds no inference calls.

**If needed:** If verification detects a different policy, version or source, preserve both files. Ask the facilitator to resolve the drift before comparing cost.

## Task 4: Give a five-minute demonstration

Show a partner how the team reaches a recommendation. Keep private links, credentials and raw traces off screen.

1. Spend one minute tracing the pump report to Design B and the current plan. Explain which requirements come from Manufacturing.
2. Spend two minutes comparing KIT-101 with KIT-102 under the supplier waiver. Point out the cited version, the missing result, the risk and the human action. Show one failure scenario and restore **Current response**.
3. Spend one minute explaining the failing test and which lines you approved. Describe how you would withdraw the deployment.
4. Use the final minute to compare the two three-completion runs. Explain which interactions reuse the saved evidence and who can authorize shipment.

**Expected result:** Your partner can distinguish an inspection requirement from a recorded pass and explain why the agent cannot release the kit.

**If needed:** If the preview is unavailable, use your tested Cloud Shell sample. From the same `tech-trek` folder, run `node check.mjs qa-preview` for the five kits. Then paste this entire block, including the final `JS` on its own line. It shows how the same kit loses its evidence and recovers.

```bash
node --input-type=module <<'JS'
import {example} from "./sample.mjs";
import {packet} from "./contract.mjs";
import {superviseQA} from "./qa-tools.mjs";
import {qualityAssurance} from "./qa-agent.mjs";
for (const mode of ["current","absent","unavailable","unknown","current"]) {
  const result = superviseQA(qualityAssurance, packet(example(), mode), "KIT-101", true);
  console.log(mode, result.verdict, result.risk, result.action);
  console.log(result.activity.join(" | "));
}
JS
```

Expect READY FOR HUMAN REVIEW, three ESCALATE results and a return to READY FOR HUMAN REVIEW. Point out where each handoff stopped. Label this demonstration as simulated and leave the live comparison pending.

## Optional practice outside the timed challenge

To practice another change while the reservation is available, choose **Links** or **Alert** and repeat the plan, test and approval process with the optional files only. Keep the QA files unchanged. Return to sign-out when finished.

1. In the Cloud Shell starter open Codex. Ask it to plan the selected behavior below using `sample.mjs`, `contract.mjs` and `feature.mjs`. Approve only a named test appended to `my.test.mjs`. Prove the initial failure with `node --test my.test.mjs`.
2. Approve only `present()` in `feature.mjs`. For Links use `resolve(records, kind, id)` with `row?.source_id` and `plan.plan_id` and the correct kinds. Preserve checks and use the returned records for `massSource` and `planSource`. For Alert inspect `plan.plan_status` before returning `warning` and `checks`. Reject network calls, hard-coded IDs and edits to `resolve()`.
3. Inspect both diffs against the matching `.original` files. In Cloud Shell run `node check.mjs preview` and `node check.mjs links` or `node check.mjs alert`. Transfer only `feature.mjs` and `my.test.mjs` by the method in Lab 2. In **Checks** run `/opt/trek/bin/python tech-trek/work.py diff` and `node tech-trek/check.mjs digest`. Match both hashes to Cloud Shell.
4. Run `/opt/trek/bin/python tech-trek/work.py links` or `/opt/trek/bin/python tech-trek/work.py alert` in **Checks**. Read `state/trek-tests.txt`, refresh the preview and reopen your review. Verify the chosen behavior below. The optional files take effect on refresh. To restore just this pair run `/opt/trek/bin/python tech-trek/work.py reset` and refresh again.

### Links

- Click **SIM-B** beside the mass. In the evidence panel verify Design B, +0.4 kg and 96%. Click **TP-B-01** beside the checks. Read the actual version and passage confirming the mounting inspection and leak test.
- Select **Unknown sources**. Both claims should show **Source unavailable** with no working source link. Check the passing test that substitutes different IDs and introduces a record of the wrong kind.
- Select **Current response**. Confirm the original links work again.

These two screenshots show the Links change on a saved review from the live Phoenix rehearsal. The Alert examples below use a local sample.

![SIM-B opens the matching simulation row and mass in the evidence panel.](images/links-SIM-B.png)

![TP-B-01 opens the versioned passage supporting the checks.](images/links-TP-B-01.png)

### Alert

Keep B and its original source IDs in view through these changes.

| Review scenario | Expected behavior |
| --- | --- |
| Current response | Both sourced requirements appear without a warning. |
| Plan absent | No current test plan found for Design B. Ask engineering to confirm the plan. Hide both checks. |
| Lookup unavailable | We couldn’t check the test plan. Retry the lookup. Hide both checks. |
| Current response | Both checks return and the warning clears. |

![An absent plan prompts engineering follow-up while preserving B.](images/alert-absent.png)

![A failed lookup prompts a retry without showing stale checks.](images/alert-unavailable.png)

![Restoring the current response brings back the two requirements.](images/alert-current.png)

The selector simulates the lookup result locally. Restoring **Current response** uses the last response. Click **Reopen live review** to check the database again.

**Expected result:** Optional work preserves the original decision and restores current evidence after a failed lookup.

**If needed:** Verify both the record kind and ID for Links. For Alert check the lookup status before using any cached inspection list.

## Task 5: End the trial session in Cloud Shell

Your Cloud Shell home directory persists. Signing out prevents a later session from reusing the event login.

1. In **Cloud Shell**, leave the Codex interface with `/exit` if it is still running. Confirm the event directory before signing out.

    ```bash
    export CODEX_HOME="$HOME/.aiel-codex"
    codex logout
    codex login status
    ```

2. Expect a signed-out status. Close the verification page and sign out of the event account in the browser if appropriate. In **Server** press Ctrl+C to stop the preview after your demonstration. Close the private preview tab.

**Expected result:** The Cloud Shell CLI is signed out and the preview process has stopped.

**If needed:** If the login still appears active, verify the event directory in your current shell and retry. Contact event support privately if the session persists.

## Completion check

Keep your reviewed diff, test report and before/after measurements. Identify any substituted or missing live check before you present the result.

[Next: End-of-Day Recap](../99-end-of-day-recap/end-of-day-recap.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

This exercise extends the Asterion saved review and the LiteLLM routing checks from Workshops 1 and 2.
