# Workshop 3 Lab 1: Inspect the Pre-Release Ledger

## Introduction

Inspect the pre-release snapshot before changing any SQL. This fixture shows the crew’s evidence at one point in time.

Estimated Time: 10 minutes

### Objectives

- Find four kits, two requirements, and six recorded results.
- Predict what the starter omits for one kit.

### Prerequisites

Complete the [Workshop 3 divider](../03-00-workshop-transition/workshop-transition.md). Open the assigned SQL Worksheet for the ledger schema. If you chose AIDP and have only catalog access, use the same baseline statements one at a time in an unconnected Oracle SQL tool’s **Test** tab, using your assigned external catalog and schema. You can reuse that node in the build.

## Task 1: Inspect the source rows

Run each statement separately so you can see its result.

```sql
<copy>SELECT kit_id, design_id FROM aiel3_kits WHERE design_id = 'B' ORDER BY kit_id</copy>
```

```sql
<copy>SELECT check_name, plan_id FROM aiel_requirements WHERE design = 'B' ORDER BY check_name</copy>
```

```sql
<copy>SELECT kit_id, check_name, result_id, status FROM aiel3_results ORDER BY kit_id, check_name</copy>
```

Confirm four kits, two required checks with plan `TP-B-01`, and six existing results. If the count differs, check your assigned schema and ask the facilitator to confirm the original snapshot before debugging.

## Task 2: Predict the gap

Find the result on file for `KIT-B-02`. Write down the other check it requires. Explain why a query driven by the results table cannot show that missing pair.

Continue to [choose and build one route](../03-02-build-readiness-check/build-readiness-check.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
