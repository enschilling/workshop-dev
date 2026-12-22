# Workshop 2 · Lab 3: Verify the Tool Route and Reopen Asterion

## Introduction

A fast response is useful only if the service can recover from a failure and the engineering workflow still works. Test a controlled timeout, verify that tool calls continue to use the intended deployment, and save your selected text policy for the Codex challenge. The team configurations were experiments. The checkpoint records one text policy and the verified tool route.

Estimated Time: 20 minutes

> **Screenshot guide.** These Asterion screenshots come from a local rehearsal with simulated responses. Use your own session to verify the results.

### Objectives

- Identify the alternate and recovered primary deployments using two separate traces.
- Save a verified text policy and prove that a fresh client completes the tool exchange.
- Reopen the saved review and retain the benchmark results.

### Prerequisites

Complete [Lab 2](../02-02-compare-routing/compare-routing.md). Keep the selected policy, team results, Asterion routing tab, LiteLLM Logs and Workshop 1 review link available. All actions in this lab use the browser.

## Task 1: Test fallback without disturbing the selected policy

An isolated LiteLLM group sets a 0.05-second timeout on its primary deployment, `asterion-fallback-capable`. The button sends a mass lookup through that group, then sends the same lookup through the normal baseline group. This tests the alternate and verifies the normal route still serves requests. It leaves the shared gateway settings untouched.

1. Check the selected policy and write its name down. Choose **Test fallback** once and wait for both answers.
2. Verify **Alternate** and **Baseline restored** both report 0.4 kg. Read the status above the response. It should confirm that the selected policy is unchanged.
3. Open **Execution trace**. Compare the two **Gateway call ID** values and **Deployment ID** values. The first serving deployment should be `asterion-fallback-efficient`. The second should be `asterion-text-capable`.

   ![The fallback trace shows the alternate followed by the restored baseline deployment.](images/fallback.png)

4. In LiteLLM **Logs**, locate the two requests. Inspect the first request's attempt details for the primary failure and alternate response. Record the observed latency and available cost. Confirm the second request reached the normal primary.
5. Return to Asterion. Check that your previously selected policy remains active. Keep this recovery test separate from your three policy comparisons.

**Expected result:** The two completed requests agree on the measurement and have different gateway identifiers. The alternate answered the first and the capable baseline answered the second.

**If needed:** If only one result appears or verification fails, note the time and group and ask the facilitator to inspect the gateway. A primary in cooldown can send traffic directly to the alternate. If the logs show no failed primary attempt, mark the timeout itself unverified. Do not change timeouts manually.

## Task 2: Verify and save the route

The recommendation depends on a model that can request a tool. Selecting an inexpensive text policy should not silently replace that capability. The application creates a fresh client for this check, verifies your review ownership and checks the active deployment settings.

1. Confirm the desired policy button is selected. Choose **Verify and save route**. Wait for **Route verified and saved** and the Tech Trek checkpoint confirmation.
2. In **Evidence**, locate the **Tool call ID** and the three simulation results. Expand **View JSON** and compare `saved_text_group` and `saved_text_policy` with the group, order and weights you verified in LiteLLM.
3. Open **Execution trace** and locate **Call 1** and **Call 2**. The first requests the simulation lookup. The second interprets the returned rows.

   ![Verify and save route confirms a saved checkpoint and shows the two tool-route calls.](images/verified.png)

4. Match each call to LiteLLM **Logs**. Verify the two fresh requests used the same `oci-review-tools` deployment that served your original Agent experiment. The call IDs should be new.
5. Confirm the answer recommends B. A exceeds the thermal threshold. B and C qualify, but B adds less mass.

The following lines show how the app records the result. The first file identifies your chosen policy, the second captures the tool exchange, and the third lets Tech Trek recover the same review. The app writes these privately. You do not need to create or edit files.

```python
save_private(state / "route-profile.json", profile)
save_private(state / "launch-route-check.json", result)
save_private(state / "advanced-checkpoint.json", checkpoint)
```

**Expected result:** A fresh tool exchange returns three rows and recommends B. The confirmation indicates the checkpoint has been written for your reservation.

**If needed:** If asked to save a decision, return to [Workshop 1 Lab 3](../01-03-save-asterion-review/save-asterion-review.md) in the original session. If the settings check fails, confirm your reservation, policy and deployment IDs with the facilitator. Treat an older checkpoint as stale until this check succeeds.

## Task 3: Reopen the review and preserve the comparison

A routing change should leave the engineering decision and current safety requirements intact.

1. Choose **Download benchmark results**. Confirm `asterion-routing-results.json` or a numbered copy appears in your browser downloads. Keep it in your approved private workspace.
2. Open **Review link** in a new tab. Select **Reopen live review** and inspect **Evidence**. Match the review ID to your Workshop 1 notes.
3. Verify B, `BRACKET-B`, `TP-B-01`, the mounting inspection and the leak test. Leave the original app tab open.
4. Keep your private review link and the selected policy name for Workshop 3. Keep the team comparison alongside them. Workshop 3 holds the policy fixed while you add a Quality Assurance agent to check individual kits.
5. Return to your graded [routing scorecard](../02-01-open-routing-app/files/routing-scorecard.html). Keep the existing import. Mark **Fallback and tool checks** verified only if the logs confirm the primary failure, alternate, baseline recovery and both tool completions. Keep a missing attempt history unverified.
6. Choose a **Next step** for production. Recommend a limited trial only for a policy with three measured passes. Otherwise choose **Hold for more evidence**. In **Trial and rollback plan**, describe a representative traffic mix, what you will monitor, a stop condition and which verified policy to restore. For example, start with shadow requests, measure cost per correct response and pause on any unsupported release approval. Include the effect of a failed investigation on your estimate. If a team configuration passed only because a backup served a request, flag that dependency. Nothing is deployed by the scorecard.
7. Select **Download scorecard**. Open `asterion-routing-scorecard.md`. Check its recommendation against the nine observations and your written rationale. A simulated run or unresolved checks should produce a hold. Share your reasoning without sharing the private JSON.

**Expected result:** The reopened review identifies the same design and checks. You have a private benchmark export, a verified workshop checkpoint and a production recommendation with a rollback plan.

**If needed:** If the browser blocked the download, use its download panel to allow this file from the assigned app, then retry. If the review is missing, check the original reservation and use its review link. Never borrow a colleague's checkpoint.

## Completion check

Show a partner which deployment served a lookup, how the fallback behaved, and which evidence remained unchanged. Explain whether you would keep the chosen policy for a production trial and which measurements are still missing. Tell your partner what a Quality Assurance agent needs beyond the plan to check kit 102.

[Next: Workshop 3 · Tech Trek Guided Challenge](../03-00-tech-trek/tech-trek.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from WMS 12107 routing metrics and WMS 12118 agent exercises.
