# Workshop 3 · Lab 2: Build a Readiness Check

## Introduction

The crew needs one row for each expected kit and check pair. Your starter query returns only checks with a recorded result. Use the event's OpenAI assistant to explain that behavior, review a proposed fix and implement it in the workspace you chose.

Estimated Time: 32 minutes

Allow 12 minutes to plan and 20 minutes to build one route.

### Objectives

- Explain how the join keys determine which result belongs to each requirement.
- Review an assistant's proposal against the evidence for a missing result and a failed test.
- Build a learner-owned Lakehouse view or a read-only AIDP tool that returns all eight expected pairs.

### Prerequisites

Complete [Lab 1](../03-01-inspect-prerelease-ledger/inspect-prerelease-ledger.md). Have the three source counts, one predicted omission, the original SQL Worksheet or connected SQL node in the editable flow, and the event's OpenAI assistant or a facilitator-provided suggestion.

## Task 1: Predict the starter output and review a proposal

The first join pairs each Design B kit with its requirements. The second looks for a result. Think about what happens when there is no matching row on the results side.

1. Read this starter. It is the common query for both routes. Save a copy in your private notes. Keep these sample table names in the assistant conversation even if your workspace uses an owner prefix.

    ```sql
    <copy>SELECT k.kit_id, q.check_name, q.plan_id, r.result_id, r.status AS status
    FROM aiel3_kits k
    JOIN aiel_requirements q ON q.design = k.design_id
    JOIN aiel3_results r
      ON r.kit_id = k.kit_id AND r.check_name = q.check_name
    WHERE k.design_id = 'B'</copy>
    ```

2. Open a fresh conversation in the event assistant. Paste the following prompt and the starter query together. Share only the supplied exercise text.

    > Review the Oracle SQL below. The sources are aiel3_kits(kit_id, design_id), aiel_requirements(design, check_name, plan_id) and aiel3_results(kit_id, check_name, result_id, status). Each kit requires a mounting inspection and a leak test. KIT-B-02 has only a passing leak test. KIT-B-04 has a recorded leak failure. Explain what one row should represent, which rows the starter drops and how to distinguish the two examples. Describe the keys and tests you would use. Wait for my review before writing SQL.

3. Compare the plan with your Lab 1 prediction. Point to the pair the starter drops. Ask what would happen if a result matched by kit alone. A single kit can have two different results.
4. When the plan explains both examples, send this instruction. If using the facilitator's suggestion, review it against the same criteria.

    > Propose the smallest change to the SELECT. Return kit_id, check_name, plan_id, result_id and status for every required check on every Design B kit. Keep PASS and FAIL unchanged. Return MISSING only when the expected pair has no recorded result. Leave its result_id null. Use only the supplied tables and keep the existing design filter. Show the query and explain how you would verify it. Do not execute anything.

5. Trace the proposal by hand for `KIT-B-02` and `KIT-B-04`. Verify it retains an expected row when the match is absent, checks both result keys and keeps the failure visible. Reject extra data changes or invented records. Record one assumption you checked or correction you requested.

**Expected result:** You have a reviewed `SELECT` that should change the result count from six to eight. You can explain which two rows it adds and why the failed test stays in the output.

**If needed:** If the assistant gives a complete answer too early, ask it to walk through one missing pair before accepting the code. If service access fails, obtain a prepared suggestion from the facilitator and label its source in your notes.

## Task 2: Build on your chosen route

Follow **one** route. Both routes start with the original snapshot, `aiel3_results`. Use your approved source bindings from Lab 1.

### Route A · Build the Lakehouse view

1. Confirm your SQL Worksheet is connected to your own learner schema. Replace the worksheet contents with the starter below and select **Run Script**. This creates or replaces only your exercise view. Preserve `AIEL_PUMP_LAPS` and the original ledger. If you already have a readiness definition you want to keep, save it privately before proceeding.

    ```sql
    <copy>CREATE OR REPLACE VIEW aiel3_readiness AS
    SELECT k.kit_id, q.check_name, q.plan_id, r.result_id, r.status AS status
    FROM aiel3_kits k
    JOIN aiel_requirements q ON q.design = k.design_id
    JOIN aiel3_results r
      ON r.kit_id = k.kit_id AND r.check_name = q.check_name
    WHERE k.design_id = 'B';</copy>
    ```

2. Replace the definition with the query below. Select **Run Script**. Confirm the six recorded results appear, including `LEAK-04`. Check that the absent mounting inspection for `KIT-B-02` has no row.

    ```sql
    <copy>SELECT kit_id, check_name, plan_id, result_id, status
    FROM aiel3_readiness
    ORDER BY kit_id, check_name;</copy>
    ```

3. Restore the definition from step 1. Keep `CREATE OR REPLACE VIEW aiel3_readiness AS`, replace the entire `SELECT` underneath it with your reviewed query and end with one semicolon. Keep `'B'` as the design value. Select **Run Script** and check for successful creation.
4. Run the ordered query from step 2 again. Compare the new row count and find the missing pair you predicted. Save the definition and the ordered query separately in your private workspace. Continue at **Completion check**.

### Route B · Build the AIDP tool

1. In **Flow → Development**, reopen the connected `get_kit_readiness` node from Lab 1. If you used SQL Worksheet, select **Executor Agent → Add connected node → SQL** once and name it `get_kit_readiness`. Use the description `Return required checks and recorded results by design, including missing and failed checks.`
2. In **Parameters**, select **Oracle SQL**, the assigned external catalog and ledger schema. Paste the following starter into **Query**. Keep the parameter unquoted and omit the trailing semicolon.

    ```sql
    <copy>SELECT k.kit_id, q.check_name, q.plan_id, r.result_id, r.status AS status
    FROM aiel3_kits k
    JOIN aiel_requirements q ON q.design = k.design_id
    JOIN aiel3_results r
      ON r.kit_id = k.kit_id AND r.check_name = q.check_name
    WHERE k.design_id = {{design}}
    ORDER BY k.kit_id, q.check_name</copy>
    ```

3. Under **AI Tool definition**, set `design` to **String**. Enter `Uppercase design letter, for example B` as the description. Open **Test**, enter `B` without quotes and select **Submit**. Confirm the six recorded results include `LEAK-04`.
4. In **Query**, replace the starter with your reviewed `SELECT`. Replace the literal `'B'` with `{{design}}` and keep the final `ORDER BY` from step 2. Repeat **Test** with `B`. Compare the row count and check the missing pair predicted in Lab 1. Save the query privately.
5. Close the settings. Verify **Tools (5)** and check the four original names plus `get_kit_readiness`. Open **Executor Agent → Configuration → Agent Instructions**. Append the following instruction, keeping the original citation rules.

    ```text
    <copy>For recorded kit readiness, call get_kit_readiness with the design letter.
    Identify each exception by kit and check. Cite a result ID for a failure.
    Distinguish an absent record from a failure. Use get_design_requirements
    and search_engineering_docs for the required part, checks and plan.
    Leave release decisions to engineering.</copy>
    ```

6. Click the field label, reopen the instructions and confirm your change persisted. Keep the flow editable for Playground. Leave the existing deployment untouched.

**Expected result:** Your selected route now returns eight rows. Two rows have status `MISSING` and a null result ID. The leak test for `KIT-B-04` still shows `FAIL` and `LEAK-04`.

**If needed:** Use the hints below to correct the query and repeat your route's read step. For an AIDP binding error, compare the unquoted `{{design}}` parameter with the `design` input and check the assigned external catalog. For a worksheet permission error, ask the facilitator to confirm your learner schema and access to the source tables.

## Hints

<details><summary>Six rows remain</summary>

Keep the kit and requirement pairs on the preserved side of a left join. A filter on result fields in the WHERE clause can drop the missing pairs again.

</details>

<details><summary>More than eight rows appear</summary>

Match the result on both kit ID and check name. Check that each pair appears once. Leave the source data unchanged.

</details>

<details><summary>The failure disappears</summary>

Look for a filter that accepts only passing rows. Test the result-side kit key for an absent match and preserve the recorded status for every match.

</details>

## Completion check

Point to the two join keys and the expression that handles missing results. Keep your reviewed query, your original counts and one example of a correction or confirmed assumption.

[Next: Workshop 3 · Lab 3: Verify and Reset](../03-03-verify-and-reset/verify-and-reset.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs. The ledger is adapted from the AIEL Foundation developer kit.
