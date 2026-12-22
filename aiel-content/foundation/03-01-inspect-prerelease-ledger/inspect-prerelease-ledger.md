# Workshop 3 · Lab 1: Inspect the Pre-Release Ledger

## Introduction

A query that starts with recorded results can give the crew a clean-looking list while omitting checks that have no record. First count what should exist. Then compare that expectation with the records available at the start of the shift.

Estimated Time: 10 minutes

### Objectives

- Count the kits, required checks and recorded results for Design B.
- Predict the number of expected kit and check pairs and identify one pair the starter query will omit.

### Prerequisites

Complete the [Tech Trek transition](../03-00-workshop-transition/tech-trek.md). Have the assigned ledger schema and access to your SQL Worksheet or the editable four-tool flow and external catalog. Keep the plan and private notes open.

## Task 1: Prepare a read-only inspection

Use step 1 for Lakehouse or steps 2 and 3 for AIDP. You’ll run three short queries one at a time to keep each result visible long enough to record.

1. **Lakehouse route.** In the assigned SQL Worksheet, open a fresh worksheet. For each query in Task 2, paste only that statement, add a final semicolon, select **Run Script** and read **Script Output**. Replace the text before the next run.

   ![Run Script in the Database Actions SQL worksheet toolbar.](../01-01-prepare-lakehouse-data/images/database-actions-run-script.png)

2. **AIDP route.** In **Flow → Development**, select **Executor Agent → Add connected node → SQL**. Name it `get_kit_readiness`. Confirm **Tools (5)**. This changes the editable flow. Leave the four-tool deployment in place and wait until Lab 3 to ask the Executor to use the new tool.
3. In the new node, select **Parameters → Oracle SQL**. Choose the assigned external catalog and ledger schema. For each query in Task 2, replace the contents of **Query** with the statement as shown, open **Test** and select **Run test**. These statements have no input parameters. Keep this same node for Lab 2.

**Expected result:** You have one place to run the queries. In AIDP, the draft contains the four original tools and one connected SQL tool for inspection. You have not redeployed the agent.

**If needed:** Use the [worksheet navigation](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-2-run-the-iceberg-transform) or [SQL node instructions](../02-01-build-agent-flow/build-agent-flow.md#task-3-add-and-test-the-sql-tools). If the ledger has a separate owner, use the schema bindings supplied by the facilitator. In the worksheet, prefix each source with the assigned owner where instructed. Keep your own schema for any new view.

## Task 2: Count the source records

Count the kits and requirements separately. That gives you a total you can check independently of any SQL the assistant proposes.

1. List the Design B kits. Each represents a completed assembly that needs both checks. Record the kit IDs.

    ```sql
    <copy>SELECT kit_id, design_id
    FROM aiel3_kits
    WHERE design_id = 'B'
    ORDER BY kit_id</copy>
    ```

2. List the requirements for Design B. Compare the check names and plan ID with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf). Multiply the number of kits by the number of required checks. Write down the expected number of rows before looking at the results.

    ```sql
    <copy>SELECT check_name, plan_id
    FROM aiel_requirements
    WHERE design = 'B'
    ORDER BY check_name</copy>
    ```

3. Read the original inspection records. A result ID identifies a recorded observation, even if the test failed. Keep every status visible.

    ```sql
    <copy>SELECT kit_id, check_name, result_id, status
    FROM aiel3_results
    ORDER BY kit_id, check_name</copy>
    ```

4. Find `KIT-B-02`. Record the name and result ID of the check on file. Which other requirement does the kit have? Now find `LEAK-04` and identify its kit and status. Explain why these two cases require different actions.

**Expected result:** Four kits and two requirements imply eight expected pairs. The original ledger has six results. `KIT-B-02` has a leak test, `LEAK-02`, and no mounting inspection row. `LEAK-04` is a recorded failure for `KIT-B-04`.

**If needed:** Seven recorded results can mean you opened the late snapshot. Confirm the last source is `aiel3_results`. If a table is unavailable or counts still differ, compare the assigned catalog and schema with the reservation. Ask for the original snapshot before changing your query. Leave the source records intact.

## Completion check

Save the three counts and your missing pair in your private notes. Explain how a query could return every recorded result and still miss two required checks. You’ll use that prediction to review the assistant’s proposal.

[Next: Workshop 3 · Lab 2: Build a Readiness Check](../03-02-build-readiness-check/build-readiness-check.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs. The sample ledger comes from the AIEL Foundation developer kit.
