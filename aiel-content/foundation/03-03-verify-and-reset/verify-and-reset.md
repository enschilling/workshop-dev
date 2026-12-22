# Workshop 3 · Lab 3: Verify and Reset

## Introduction

A readiness check can return eight rows and still put a passing result on the wrong kit. Compare each pair with the original records. Then use a prepared late result to see whether exactly one pair changes. Restore your query and show the crew what to do next.

Estimated Time: 20 minutes

Allow 17 minutes to verify and reset and 3 minutes to demonstrate.

### Objectives

- Verify a completed kit, two missing results and a recorded failure against the source records.
- Demonstrate one late result and prove that the reset restores every original pair.
- Explain what the crew can act on and what remains an engineering decision.

### Prerequisites

Complete one route in [Lab 2](../03-02-build-readiness-check/build-readiness-check.md). Have a private copy of your corrected SQL for the original snapshot, the plan and read access to `aiel3_results` and `aiel3_results_late`. In Lakehouse, save the full view definition as well as the query that reads it.

## Task 1: Verify the original result

Use step 1 for Lakehouse or step 2 for AIDP. Both routes compare the rows in steps 3 and 4. Only the AIDP route continues to the Playground steps 5 and 6.

1. **Lakehouse route.** In the assigned SQL Worksheet, replace the editor text with the query below and select **Run Script**. Find the rows in **Script Output**.

    ```sql
    <copy>SELECT kit_id, check_name, plan_id, result_id, status
    FROM aiel3_readiness
    ORDER BY kit_id, check_name;</copy>
    ```

2. **AIDP route.** In **Flow → Development**, open `get_kit_readiness` and select **Test**. Enter `B` for `design` and select **Submit**. Inspect the returned rows before asking the agent to summarize them.
3. For your chosen route, record the rows as **Original** in your private workspace. Confirm eight distinct kit and check pairs, each citing `TP-B-01`. Each cell in the two check columns below represents one expected row. Compare both status and result ID.

    | Kit | Mounting inspection | Leak test | Crew action |
    | --- | --- | --- | --- |
    | KIT-B-01 | PASS · INS-01 | PASS · LEAK-01 | Both records are present |
    | KIT-B-02 | MISSING · null | PASS · LEAK-02 | Obtain the mounting inspection record |
    | KIT-B-03 | PASS · INS-03 | MISSING · null | Obtain the leak-test record |
    | KIT-B-04 | PASS · INS-04 | FAIL · LEAK-04 | Escalate the leak failure to engineering |

4. Compare both required checks with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf). A null result ID can appear as a blank. An absent record leaves it unknown whether anyone performed that check.
5. **AIDP route only.** Close the node settings. Open **Flow → Playground** and wait for the test deployment. Click **Create New Session → Chat → Create**. Check that **Ask a question** appears. Use this fresh session so a previous answer cannot supply the inspection counts. Ask the following question.

    > For Design B, which check records are missing, and which test failed? Give the kit, check and any recorded failure ID.

6. Open **Test details → Show traces**. Find `get_kit_readiness`. Confirm the input is `B` and compare its rows with your table. Then ask which part and checks Design B requires and which plan defines them. Look for `BRACKET-B`, both checks, and the `TP-B-01` citation in the requirements and document evidence. Keep the trace in your assigned workspace.

**Expected result:** Five passes, two missing records and one recorded failure. Each kit has two rows. Only `LEAK-04` proves a failed test. On the AIDP route the answer matches the trace and the original plan citation remains available.

**If needed:** If the SQL results differ, revisit the [join hints](../03-02-build-readiness-check/build-readiness-check.md#hints). If the SQL node is correct and the Playground answer differs, check the fifth tool connection, input letter and Executor instructions. Repeat the question and inspect the new trace. Record any unresolved agent discrepancy separately from the SQL result.

## Task 2: Test a late result and reset

The facilitator prepared a second read-only snapshot containing one extra inspection record. Switching the query’s source lets you test a correction without editing the crew’s ledger. After step 1, use step 2 for Lakehouse or step 3 for AIDP. Both routes resume at step 4.

1. Find your saved **corrected** definition from Lab 2. Confirm the join refers to `aiel3_results`. Keep this copy unchanged. In a second working copy, replace only that source with `aiel3_results_late`. Retain any assigned schema prefix, the alias `r`, both join keys and the design filter.
2. **Lakehouse route.** Replace the worksheet contents with the modified `CREATE OR REPLACE VIEW` definition and select **Run Script**. Check for successful creation. Replace the text with the Task 1 query and run it again. Repeating the read query alone would leave the original definition in place.
3. **AIDP route.** In **Flow → Development**, reopen `get_kit_readiness`. Replace **Query** with the modified `SELECT`. Check that `{{design}}` is still present. In **Test**, enter `B` and select **Submit**. Keep the existing deployment unchanged.
4. Record the output as **Late**. Match rows by kit ID and check name. `KIT-B-02` now has a passing mounting inspection with ID `INS-02-LATE`. Verify the other seven rows are identical to **Original**, especially the missing leak test for `KIT-B-03` and the failure for `KIT-B-04`.
5. Restore the saved **corrected** definition with `aiel3_results`. Repeat the same execution steps for your route. In Lakehouse, recreate the view before reading it. In AIDP, restore **Query** in the same node and submit `B` again. Keep your readiness tool connected.
6. Record the output as **Reset**. Compare it with the original table by kit and check. Confirm `INS-02-LATE` has disappeared, both missing pairs have returned and `LEAK-04` is still present.

**Expected result:** Each snapshot has eight rows. The late version shows six passes, one missing result and one failure. After reset the original five passes, two missing results and one failure return.

**If needed:** If the new source is inaccessible, restore the original definition and verify the original output. Ask the facilitator to check the ledger owner, access and catalog visibility. Mark the late test pending until you can observe the change. If more than one row changes, compare the two definitions side by side and inspect the join keys.

## Task 3: Give a three-minute crew briefing

Ask a partner to play the crew chief. Show enough evidence for them to decide who needs to investigate each exception.

1. In the first minute, show the requirement in the plan and two records for a complete kit. Explain why a requirement alone cannot prove a pass.
2. In the second minute, point to the missing mounting inspection and the recorded leak failure. Identify the next action for each. Show the single changed row in **Late** and explain what still needs attention.
3. In the final minute, show **Reset** and the join condition that preserves missing rows. Describe one suggestion you checked or revised. Make clear that engineering owns release.

**Expected result:** Your partner can distinguish a missing record from a failure and can identify which evidence changed.

**If needed:** Demonstrate from your saved results if the live workspace closes. Label any prepared example and state which checks you personally completed.

## Completion check

Keep your final definition, the three labeled results and, for AIDP, your trace and any revised Executor instruction in your private workspace. Leave the original snapshot selected. Preserve your previous workshop artifacts.

[Next: End-of-Day Recap](../99-end-of-day-recap/end-of-day-recap.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs.
