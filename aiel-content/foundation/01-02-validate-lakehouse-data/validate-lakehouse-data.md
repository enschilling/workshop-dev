# Workshop 1 Lab 2: Prepare and Validate Data with AI Assist

## Introduction

The race engineer wants to know how far the pump was above or below its limit on each lap. Use AI Assist to draft the calculation, review the SQL and save a view that your AIDP agent can query later.

Estimated Time: 12 minutes of Workshop 1.

### Objectives

- Check the generated calculation for `DELTA_C` and preserve the text car ID.
- Create `AIEL_PUMP_LAPS` and verify its owner and source.
- Test the view with readings above and below the limit.

### Prerequisites

Use the same schema and SQL worksheet from [Lab 1](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). Confirm `AIEL_PUMP_SOURCE` is populated and that you have your assigned Data Studio login and AI profile. If the facilitator supplied only lap 46, keep your recovery notes.

## Task 1: Review the AI Assist expression

1. In Asterion, expand **Catalog**, click **Data Catalog** and select **Open Data Studio**. Sign in with the same database user and open **Catalog**. Search for `AIEL_PUMP_SOURCE`. Match the schema to your worksheet result before opening the table.
2. Open **View Details**. Inspect the columns and preview a row. Check that `CAR_ID` is text and that `PUMP_TEMP_C` and `LIMIT_C` are numeric. Which value would you subtract to get a positive result for an overheated pump?
3. Choose **AI Assist** for the table. In **Table AI Assist**, click **Add Step**, choose **Add or Replace** and enter the prompt below. Click **Ask AI**. Choose **New Column** and name it `DELTA_C`. If your version offers **AI Assistant** for selected catalog objects, select the table and use the same prompt to generate a query.

    ```text
    <copy>Keep every row and all seven columns of AIEL_PUMP_SOURCE. Add DELTA_C as pump temperature in degrees Celsius minus the operating limit in degrees Celsius. Keep CAR_ID as text.</copy>
    ```

4. Inspect the SQL expression and preview. Look for `PUMP_TEMP_C - LIMIT_C`. A filter, absolute value or reversed subtraction changes the meaning. Leave the source table unchanged. If AI Assist is unavailable, record that you used the reviewed SQL below. [Table AI Assist guide](https://docs.oracle.com/en/cloud/paas/autonomous-database/data-studio-classic/table-ai-augment-data.html)

## Task 2: Save your telemetry view

1. In your worksheet, check for an existing view before creating one.

    ```sql
    <copy>SELECT USER AS view_owner, view_name
    FROM user_views WHERE view_name = 'AIEL_PUMP_LAPS';</copy>
    ```

2. If there are no rows, compare the generated expression to the reviewed definition and run this block once. If the view already exists, leave it in place and continue to the checks.

    ```sql
    <copy>CREATE VIEW aiel_pump_laps AS
    SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph,
           pump_temp_c - limit_c AS delta_c
    FROM aiel_pump_source;</copy>
    ```

## Task 3: Verify the owner and both temperature differences

1. Predict the sign of `DELTA_C` on lap 41. Run the following checks. Verify the view belongs to you, depends on your schema’s `AIEL_PUMP_SOURCE` and retains all nine laps.

    ```sql
    <copy>SELECT USER AS view_owner, name AS view_name, referenced_owner, referenced_name
    FROM user_dependencies
    WHERE name = 'AIEL_PUMP_LAPS' AND type = 'VIEW'
      AND referenced_name = 'AIEL_PUMP_SOURCE';

    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM aiel_pump_laps
    WHERE case_id = 'ASTERION-R1' AND car_id = '01'
    ORDER BY lap_no;</copy>
    ```

2. Find these two rows. A view that returns only overheated laps would still pass the incident check. Lap 41 catches that mistake.

    | Car | Lap | Pump °C | Limit °C | Delta °C |
    | --- | ---: | ---: | ---: | ---: |
    | `01` | 41 | 124 | 125 | −1 |
    | `01` | 46 | 138 | 125 | 13 |

    If the dependency is missing or the owner differs, pause and ask the facilitator to inspect the view. If you used the single recovery row, mark the nine-lap and lap-41 checks as pending.

## Check your work

You can identify the owner of `AIEL_PUMP_LAPS` and explain why a negative difference matters. Confirm that lap 46 reproduces the preview’s 13 °C excess. Keep the worksheet open for the final owner check.

Continue to [Lab 3: Investigate Engineering Evidence and Recommend a Design](../01-03-recommend-design/recommend-design.md).

## Acknowledgements

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
