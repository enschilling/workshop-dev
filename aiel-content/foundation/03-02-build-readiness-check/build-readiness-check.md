# Workshop 3 Lab 2: Build a Readiness Check

## Introduction

Use the OpenAI coding assistant to propose a focused SQL change. Review its join and test ideas, then apply your change in one route.

Estimated Time: 32 minutes for one route, including 12 minutes to plan and 20 minutes to build

### Objectives

- Explain the grain, join keys, and status rules for the readiness check.
- Run a learner-owned view or a read-only SQL tool that shows a missing pair and a recorded failure.

### Prerequisites

Complete the [baseline](../03-01-inspect-prerelease-ledger/inspect-prerelease-ledger.md). Use the assigned SQL Worksheet or editable Agent Flow and have the event’s OpenAI interface or prepared suggestion available.

## Task 1: Plan the change

Use this prompt in the event-provided OpenAI interface. Supply only the exercise schema, sample rows and starter SQL. For AIDP, ask it to retain the `{{design}}` parameter.

> I need to reconcile requirements with inspection records. Here are the available columns and two examples. Before writing Oracle SQL, tell me what one output row represents, which keys to match, and how you would test a failed result. Then propose the smallest change to this starter. Return kit ID, check name, plan ID, result ID, and status. Preserve PASS and FAIL and label the expected pairs with no matching record MISSING.

Share `aiel3_kits(kit_id, design_id)`, `aiel_requirements(design, check_name, plan_id)` and `aiel3_results(kit_id, check_name, result_id, status)`. For example, `KIT-B-01` has a passing leak test, and `KIT-B-04` has a recorded leak failure. Before applying the suggestion, point out what keeps an expected check with no result in the output. Record one assumption or correction you discussed with the assistant.

## Task 2A: Build the Lakehouse view

1. Open your SQL Worksheet under the assigned database user. Run this working starter. It shows only existing results.

    ```sql
    <copy>
    CREATE OR REPLACE VIEW aiel3_readiness AS
    SELECT k.kit_id, q.check_name, q.plan_id, r.result_id, r.status AS status
    FROM aiel3_kits k
    JOIN aiel_requirements q ON q.design = k.design_id
    JOIN aiel3_results r ON r.kit_id = k.kit_id AND r.check_name = q.check_name
    WHERE k.design_id = 'B';
    </copy>
    ```

2. Run the view definition again with your reviewed change. Use `AIEL3_READINESS` for this exercise so the telemetry view `AIEL_PUMP_LAPS` remains available.
3. Run the query below. Look for one MISSING and one FAIL before moving on.

    ```sql
    <copy>SELECT kit_id, check_name, plan_id, result_id, status
    FROM aiel3_readiness ORDER BY kit_id, check_name</copy>
    ```

## Task 2B: Build the AIDP tool

1. Open your assigned flow in Workbench. In **Flow → Development**, add a **SQL** node to the canvas or reuse the unconnected node from the baseline. Name it `get_kit_readiness` and describe it as a read-only lookup of expected Design B check results by design, including missing and failed results.
2. In **Parameters**, select **Oracle SQL**, then your assigned external catalog and ledger schema. Paste the starter below. Use **String** for `design` and describe it as the uppercase design letter. In **Test**, enter `B` and check that the starter returns six rows. Use the [SQL tool navigation](../02-01-build-agent-flow/build-agent-flow.md#task-3-add-and-test-the-sql-tools) if needed.

    ```sql
    <copy>
    SELECT k.kit_id, q.check_name, q.plan_id, r.result_id, r.status AS status
    FROM aiel3_kits k
    JOIN aiel_requirements q ON q.design = k.design_id
    JOIN aiel3_results r ON r.kit_id = k.kit_id AND r.check_name = q.check_name
    WHERE k.design_id = {{design}}
    ORDER BY k.kit_id, q.check_name
    </copy>
    ```

3. Replace the starter with your reviewed `SELECT` and retain the parameter. Run **Test** again with `B`. Find a MISSING row and a FAIL row. Keep the test output for the next lab.
4. Close the settings and drag from the Executor’s **Tools** connector to the SQL node’s input. Confirm the four prior tools and `get_kit_readiness` are attached. If needed, tell the Executor to use this tool for recorded kit readiness and keep the existing test-plan citation instructions.

## Hints

Open one hint at a time when you need it.

<details><summary>Hint 1 · Build the expected rows</summary>

Which rows should exist if no technician has entered any results? Start from kits and the requirements for their design.

</details>

<details><summary>Hint 2 · Keep every expected row</summary>

Put that expected set on the preserved side of a left join. Match result rows by both kit ID and check name.

</details>

<details><summary>Hint 3 · Distinguish an absent row</summary>

Check for a missing matched row using the result-side kit key. Preserve the status of every matched row, including FAIL. Filtering the results to PASS would hide the evidence of a failed test.

</details>

Continue to [verify and reset](../03-03-verify-and-reset/verify-and-reset.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs. The ledger is adapted from the AIEL Foundation developer kit.
