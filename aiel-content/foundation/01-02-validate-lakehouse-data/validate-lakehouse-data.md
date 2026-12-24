# Workshop 1 · Lab 2: Prepare and Validate Data with AI Assist

## Introduction

The race engineer wants to know how far the pump was above or below its limit on each lap. Use AI Assist to draft the calculation, review the SQL and save a view that your AIDP agent can query later.

Estimated Time: 12 minutes

### Objectives

- Check the generated calculation for `DELTA_C` and preserve the text car ID.
- Create `AIEL_PUMP_LAPS` and verify its owner and source.
- Test the view with readings above and below the limit.

### Prerequisites

Use the same schema and SQL worksheet from [Lab 1](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). Confirm `AIEL_PUMP_SOURCE` is populated and that you have your assigned Data Studio login and AI profile. If the facilitator supplied only lap 46, keep your recovery notes.

## Task 1: Review the AI Assist expression

Allow four minutes. Define the sign of the difference before you ask for SQL. A positive number should alert the engineer to a lap above the limit. A negative number should show how much margin remained.

1. In Asterion open **Catalog → Data Catalog → Open Data Studio**, or open the assigned Data Studio link in your reservation. Sign in with the same database user as your worksheet. In **Catalog**, search for `AIEL_PUMP_SOURCE`. Match its owner to your login before opening the table. If you came through OCI, **Database Actions → Data Studio** on your Lakehouse details page opens the same tool.
2. Open **View Details**. Inspect the columns and preview a row. Check that `CAR_ID` is text and that `PUMP_TEMP_C` and `LIMIT_C` are numeric. Which value would you subtract to get a positive result for an overheated pump?
3. Choose **AI Assist** for the table. In **Table AI Assist**, click **Add Step**, choose **Add or Replace** and enter the prompt below. If asked for a profile, use the pump profile assigned to your Sandbox. Look for the profile assigned to `AIEL_PUMP_SOURCE`, typically `AIEL_PUMP_PROFILE`. The simulation profile in Lab 3 reads a different table.

    ```text
    <copy>Keep every row and all seven columns of AIEL_PUMP_SOURCE. Add DELTA_C as pump temperature in degrees Celsius minus the operating limit in degrees Celsius. Keep CAR_ID as text.</copy>
    ```

4. Click **Ask AI**. Choose **New Column** and enter `DELTA_C`. If your interface offers **AI Assistant** for selected catalog objects, select only `AIEL_PUMP_SOURCE` and use the same prompt to generate a query.
5. Inspect the generated expression and preview without saving changes to the source table. Find `PUMP_TEMP_C - LIMIT_C`. Check whether the draft filters out rows, uses an absolute value or converts `CAR_ID` to a number. Each of those changes would lose information the agent needs.
6. Check the arithmetic against the supplied incident. A reversed subtraction produces `−13`, which would tell an engineer that the pump still had room below the limit. Record the correction you would make if the draft differs.

**Expected result:** You can identify all seven source columns and one derived column. The intended difference for lap 46 is `+13` and the car ID stays `01`.

**If needed:** If the draft is wrong, ask AI Assist to preserve every row and subtract the limit from the temperature. If the feature or profile is unavailable, record that the AI step is pending and continue with the reviewed SQL in Task 2. See the [Table AI Assist guide](https://docs.oracle.com/en/cloud/paas/autonomous-database/data-studio-classic/table-ai-augment-data.html).

## Task 2: Save your telemetry view

Allow three minutes. A view gives your Workshop 2 tool a stable name for the reviewed calculation. Each query reads the current source rows, so changes to those rows can affect later results.

1. Return to the SQL worksheet you used in Lab 1. Confirm your assigned login is still active. Replace the earlier contents with this query. Click **Run Script** and look under **Script Output** for an existing view.

    ```sql
    <copy>SELECT USER AS view_owner, view_name
    FROM user_views WHERE view_name = 'AIEL_PUMP_LAPS';</copy>
    ```

2. If you see your assigned owner and `AIEL_PUMP_LAPS`, leave that view in place and proceed to Task 3. If there are no rows, compare the draft with the definition below. Replace the worksheet text with this block and click **Run Script** once.

    ```sql
    <copy>CREATE VIEW aiel_pump_laps AS
    SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph,
           pump_temp_c - limit_c AS delta_c
    FROM aiel_pump_source;</copy>
    ```

**Expected result:** The worksheet confirms creation of the view, or the lookup already returned your existing view. The source table remains unchanged.

**If needed:** If the name is already in use but the view lookup was empty, or creation fails, record the error and recheck your [worksheet identity](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). Ask the facilitator to resolve the conflict in your assigned schema. Keep existing objects intact.

## Task 3: Verify the owner and both temperature differences

Allow five minutes. The agent will query the view through a separate catalog connection. Establish the answer you get as the owner first, so you can tell a calculation problem from a reader access problem.

1. Predict the sign of `DELTA_C` on lap 41, when the reading was 124 °C against a 125 °C limit. Replace the worksheet contents with the two queries below and click **Run Script**.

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

2. In the first result, match `VIEW_OWNER` and `REFERENCED_OWNER` to your assigned schema. Check that `AIEL_PUMP_LAPS` depends on `AIEL_PUMP_SOURCE`. Write down the exact owner for your Workshop 2 connection.
3. In the second result, locate laps 41 through 49 and compare these two rows. A view that returns only overheated laps would still pass the incident check. Lap 41 catches that mistake.

    | Car | Lap | Pump °C | Limit °C | Delta °C |
    | --- | ---: | ---: | ---: | ---: |
    | `01` | 41 | 124 | 125 | −1 |
    | `01` | 46 | 138 | 125 | 13 |

4. What should the view return for a lap the sensor never recorded? Replace the worksheet contents with this check and select **Run Script**.

    ```sql
    <copy>SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM aiel_pump_laps
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 99;</copy>
    ```

5. Check that the query returned no rows. A recorded difference of zero would mean the pump was exactly at its limit. An absent lap gives you no reading to compare. In Workshop 2 you’ll check whether the agent preserves this distinction.

**Expected result:** Your own view reads your source. The full data gives nine rows, including `−1` on lap 41 and `13` on lap 46. The missing lap yields no reading.

**If needed:** For a single recovered row, verify lap 46 and record the absent nine-lap and lap-41 checks as pending. If a dependency is missing, the owner differs or the sign is wrong, compare the output with the [Lab 1 target](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). Ask the facilitator to inspect the definition before changing an existing view.

## Completion check

You can identify the owner of `AIEL_PUMP_LAPS` and explain why a negative difference matters. Confirm that lap 46 reproduces the preview’s 13 °C excess. Keep the worksheet open for the final owner check.

[Next: Workshop 1 · Lab 3: Investigate Engineering Evidence and Recommend a Design](../01-03-recommend-design/recommend-design.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
