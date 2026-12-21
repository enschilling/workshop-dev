# Workshop 3 Lab 3: Verify and Reset

## Introduction

Prove that your readiness check reconciles all expected rows, responds to a late result, and returns to the original state after reset. Use SQL or the tool trace as evidence.

Estimated Time: 20 minutes, including 17 minutes to verify and reset and 3 minutes to demonstrate

### Objectives

- Verify the complete, missing, and failed cases and the original requirements.
- Verify a single late result changes only its matching check and restore the original query.

### Prerequisites

Complete one route in [Lab 2](../03-02-build-readiness-check/build-readiness-check.md). Have the original and late snapshots in your assigned schema. Save a copy of your original query before changing it for the test.

## Task 1: Verify the original result

Run your Lakehouse query or the SQL tool’s **Test** with `design=B`. Expect eight rows and plan `TP-B-01` on each row. Verify the full set against the table.

| Kit | Mounting inspection | Leak test | Crew action |
| --- | --- | --- | --- |
| KIT-B-01 | PASS | PASS | No exception |
| KIT-B-02 | MISSING | PASS | Obtain the mounting inspection record |
| KIT-B-03 | PASS | MISSING | Obtain the leak-test record |
| KIT-B-04 | PASS | FAIL | Escalate the recorded leak failure to engineering |

The two MISSING rows have no result ID. KIT-B-04’s leak failure has result ID `LEAK-04`. An absent result does not establish whether a technician performed the check.

**AIDP route.** Open the editable flow’s **Playground** and ask, “For Design B, which check records are missing, and which test actually failed?” In **Test details → Show traces**, verify that `get_kit_readiness` received `B` and returned the rows that support the answer. Ask again which part and checks Design B requires and verify `BRACKET-B`, both checks, and the `TP-B-01` citation. Use Playground for this exercise.

## Task 2: Test a late result and reset

1. Save the original SQL in your private workspace. In the view definition or tool query, change the results source from `aiel3_results` to `aiel3_results_late`. The prepared snapshot adds a passing mounting inspection for KIT-B-02. Both sources are read-only for this test.
2. Recreate your view with the modified definition or rerun the modified tool in **Test** with `B`. Check that you still get eight rows, with six passing, one missing, and one failed. KIT-B-02’s mounting inspection now has a passing result. KIT-B-03’s leak test is still missing and KIT-B-04’s recorded leak failure still requires review.
3. Restore the original saved SQL with `aiel3_results`. Recreate the view or save the original tool query and retest. Confirm the exact original table above, including both missing pairs and the one recorded failure.

## Task 3: Show the difference

Show your partner the view or tool evidence for one missing check and one recorded failure. Explain what action each calls for and how the late result changed your output. Save the query or tool definition and the original four-kit result in your private workspace. Engineering owns release.

Continue to the [end-of-day recap](../99-end-of-day-recap/end-of-day-recap.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
