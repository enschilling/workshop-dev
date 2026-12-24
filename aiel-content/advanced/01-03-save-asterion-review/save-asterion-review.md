# Workshop 1 · Lab 3: Save a Review and Activate the Engineering Team

## Introduction

A colleague returns tomorrow and asks which inspections the chosen design requires. Can the agent remember the choice and still consult the latest engineering requirements? You will isolate what comes from the current conversation, durable memory and the database. Then you’ll ask three specialists to check the decision together and trace what each passes to the next.

Estimated Time: 25 minutes

> **Screenshot guide.** Agent Activity shows the private Phoenix run. Other examples use simulated responses. Compare your own trace, since token counts, durations and estimates vary.

### Objectives

- Trace Design B through its component to its current test plan.
- Test identical questions in fresh chats with recall off and on.
- Save and reopen a review under your assigned identity.
- Download a report that another engineer can check against the source records.
- Trace three agent handoffs and identify the missing evidence for a kit release.

### Prerequisites

Complete [Lab 2](../01-02-build-asterion/build-asterion.md) through the Agent stage. Keep the original app tab, the two gateway call IDs and the tool deployment ID. Use your assigned 26ai schema and memory store.

## Task 1: Trace the current conversation

The Agent stage produced a draft. This conversation can use that draft to interpret the phrase “the design we selected” without saving anything permanently.

1. In **Agent journey**, select **Next stage** → **Activate Session**. Read the question about required inspections.
2. Choose **Ask in this chat**. Open **Evidence** → **Engineering review**. Locate **Selection** and **Graph path**.

   ![Session evidence follows the selected design through the bracket to the current test plan.](images/stage-state.png)

3. Read the path from left to right. B requires `BRACKET-B`. The bracket has plan `TP-B-01`. Open **Code** → **Full code** and locate the graph query and current plan comparison.
4. In **Evidence**, check **Current plan** and **Checks**. Compare both checks with `TP-B-01.pdf` in the reservation bucket. Which source would you update if the required inspections changed?

**Expected result:** The graph links the selected design to the bracket and test plan. The current plan requires a mounting inspection and leak test. These are requirements, not completed test results.

**If needed:** If prompted to rerun Agent tools, return to **Agent** and select **Run experiment** to recreate the draft. If the plan is unavailable, report the gap. A model's guess cannot replace the missing plan.

## Task 2: Change only memory recall

A fresh chat removes conversation history. Running the same question twice lets you isolate whether the agent can recover the saved selection.

1. Select **Next stage** → **Activate Memory**. **Model routing** now appears in the header. Stay in **Agent journey** until you finish saving the review.
2. Confirm the last recommendation was B, then choose **Save decision** once. Look for the two fresh-chat controls.
3. Select **Fresh chat · recall off**. In **Evidence**, check the selection. Under **Execution trace**, note **Recall**, **Chat ID** and the serving **Deployment ID**.
4. Select **Fresh chat · recall on**. Compare the two answers with **Compare before / after**. Confirm the question is unchanged, the chat IDs differ and the serving deployment is the same.

   ![The two fresh-chat controls let you compare recall off and on while reviewing the current plan.](images/stage-memory.png)

5. Open **Code** → **Full code**. Find `list_memories`. The lookup uses your learner identity and review ID. Follow the selected design into the plan lookup.

   ```python
   plan = self.store.current_plan(design)
   ```

   Remembering a design saves the engineer from repeating the selection. Looking up its plan again avoids relying on an old list of inspections.

**Expected result:** With recall off, the selection is unknown and the agent should ask which design you mean. With recall on, memory supplies B. The current plan supplies both inspections.

**If needed:** If **Review** remains locked, complete both fresh chats on the same saved decision. If the deployment changed between requests, record the difference and ask the facilitator to restore the fixed route before comparing answers.

## Task 3: Reopen the saved review

A colleague should be able to reproduce a decision from the evidence while the review remains scoped to its owner.

1. Select **Next stage** → **Activate Review** → **Reopen live review**.
2. Under **Evidence**, confirm the review ID, selection, graph path and current plan. Copy the address from **Review link** into your private reservation notes.

   ![The reopened review displays its ID, Design B, bracket path, plan and checks.](images/stage-review.png)

3. Open **Review link** in a new tab under the same authenticated reservation. Select **Reopen live review**. Compare the review ID and checks with the original tab.
4. If the facilitator provides a separate test identity, have them perform the controlled isolation check using the assigned test fixture. A different learner must receive **Review not found**. Keep your own link private.
5. Return to the original tab. Keep the review link, app URL and Agent tools trace for the next workshop.
6. Return to the [engineering report worksheet](files/engineering-report.html) tab you started in Lab 2. Complete **Check the reopened review** from your observations. Record which checks are required and whether you saw any results authorizing release. Leave anything you could not verify pending.
7. Select **Check report**. Compare its calculated temperature excess and eligible design with your own calculation. For each discrepancy, revisit the source and correct only a transcription error. Retain any genuine mismatch for the facilitator. The worksheet checks entered values against this case. It cannot certify a live run.
8. Choose **Download engineering report**. Open `asterion-engineering-report.md` from your browser downloads. Ask a colleague to recalculate the excess from the report, apply `SPEC-B` to the three rows, and check your supplier assessment and inspection list against `TP-B-01`. Work from the source records yourself if working alone. Keep private links and identifiers out of the report.

**Expected result:** You can reopen the decision, verify both current inspections and explain the sourcing decision from the downloaded report. The original tab retains the build stages and routing controls.

**If needed:** If the review cannot be found, confirm the assigned reservation and exact link. Return to the original tab and copy the link again. If **Model routing** is hidden in the new tab, use the original journey tab.

## Task 4: Activate the engineering team

The mechanic asks whether kit 102 is ready to fit. You have a saved design and a plan. Put three specialists to work on the same case and find where the evidence runs out.

1. In your original **Agent journey** tab, choose **Engineering team** in the header. Read the **Supervisor** brief. Expand **Supervisor code** and locate the three calls below. The supervisor runs in your browser. It calls the agents in a fixed order, limits the number of requests and stops if a required record is missing.

   ```javascript
   const race = await raceEngineer(context);
   const design = await designEngineer(context, race);
   const manufacturing = await manufacturingEngineer(context, design);
   ```

2. On the first card, choose **View code**. Find the search for `ENG-RPT-01`. Choose **Activate Race Engineer**. Notice which card becomes available.
3. On the next card, open **View code** and find `selectDesign`. This check applies the sourcing rule to the returned rows independently of the model’s wording. Choose **Activate Design Engineer**.
4. On the third card, open **View code**. Find `readPlan` and the request for the saved review. Which record would expose a change to the required inspections? Choose **Activate Manufacturing Engineer**.
5. Confirm all three cards show **Active**. Select **Run investigation** once. Watch the status as each specialist runs. When the investigation finishes, scroll to **Agent Activity** and expand the first request and the **Race Engineer → Design Engineer** handoff.

   ![Agent Activity pairs each specialist’s response with the evidence passed to the next agent.](images/team-activity.png)

6. Under the Race Engineer’s answer, expand **Inspect source evidence**. Compare the report passage with the answer. Check the handoff for case `ASTERION-R1`, source `ENG-RPT-01`, car 01 and lap 46. The next specialist receives these fields. A suggestion in the answer cannot tell it to bypass the sourcing rule.
7. Expand **Design Engineer** → **Inspect source evidence**. Locate all three simulation rows. Compare the two **Gateway call ID** values with the tool exchange in Lab 2. These are fresh calls to request and interpret simulation data. Expand the handoff to Manufacturing. Verify `SIM-B`, 96% and 0.4 kg against your report.
8. Expand **Manufacturing Engineer** and its handoff to **Supervisor**. Match `BRACKET-B`, `TP-B-01`, the plan version and both checks to your reopened review. Look for a dated result for either inspection on kit 102. What would you tell the mechanic?
9. In **Investigation comparison**, check **Calls**. Three requests produced four model calls because Design used two. Set **Quality** to **Pass** only if the answers match the records and leave kit status unknown. Choose **Fail** for unsupported claims or **Pending** if you cannot verify an answer.
10. Select **Download team results** before leaving the page. Save `asterion-team-results.json` privately as your Workshop 1 record. Note the three handoffs and the missing kit evidence separately. The download contains a summary, so inspect the detailed responses in the app first. Select **Close team**. Keep the original tab open.

**Expected result:** The team independently checks the sourcing choice and reports the current plan. The supervisor adds no model call. The plan lists required tests. You still need results for the specific kit.

**If needed:** If the team button is absent or the run is disabled, return to **Review** in the original tab, reopen your saved decision and finish activating all three cards. If the investigation stops, check the last visible handoff and its source. Restore the missing evidence with the facilitator before retrying. Record any partial run separately.

## Completion check

Explain which of the following facts came from measurements, memory and the current plan respectively. B adds 0.4 kg. The team chose B. The team must perform a mounting inspection and a leak test. Show where the team checked the choice and explain why a fourth specialist would need kit records.

### Optional exploration after the session

Open **Explore the Lakehouse** below the racing banner. Clear **Show eight synthetic laps** and check which observation remains. Restore the practice laps and open **Trace the calculation from Iceberg to SQL**. Why does the difference on lap 41 have the opposite sign from lap 46?

![The read-only Lakehouse explorer highlights the supplied lap and labels the eight synthetic laps.](images/lakehouse.png)

Once **Model routing** is available, you can also expand **Compare the three simulation records**. Match the source IDs to your saved evidence. These are local examples from the Foundation case. Opening them makes no model calls and leaves your review and routing results unchanged. Collapse the explorer when finished.

For the live event, continue directly to Workshop 2. The [optional personal deployment lab](../01-04-personal-deployment/personal-deployment.md) is for later use outside the 75-minute session.

[Next: Workshop 2 · Model Routing](../02-00-workshop-transition/workshop-transition.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from Oracle LiveLabs WMS 12118 Python agent and memory exercises.
