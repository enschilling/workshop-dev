# Workshop 1 · Prepare and Explore Data with SQL and AI

## Introduction

Both Asterion Racing cars reduced power during the race. With one week to respond, engineering needs to decide which design to source. What happened to the fuel pump on lap 46? Which design stays within the thermal limit while adding the least mass?

Start with a finished Oracle AI Data Platform (AIDP) agent. As you watch it answer a race engineer’s question, look for the evidence you’ll prepare in Oracle AI Lakehouse.

Estimated Time: 5 minutes

### Objectives

By the end of Workshop 1, you will be able to do the following.

- Trace a supplied incident through a prepared Iceberg transformation and distinguish it from synthetic practice data.
- Check an AI-generated calculation and create a Lakehouse view that preserves positive, negative and missing results.
- Use the report and three simulations to defend a sourcing decision and explain what remains unknown.
- Inspect a database agent’s requirements call and save the view that your own AIDP agent will query in Workshop 2.

### Prerequisites

Complete [Get started](../00-start/get-started.md). Keep your assigned LiveLabs Sandbox open throughout the day. Have the Asterion Racing app and your private notes ready.

## Task 1: Explore the finished agent

This five-minute demonstration is part of Workshop 1’s 75 minutes. You’ll compare the reference agent’s answer with your own SQL result in Lab 2. The comparison only works if you use the same case, car and lap.

1. Follow the facilitator’s demonstration of the finished reference flow. In **Flow → Playground**, watch the facilitator send this question.

    ```text
    <copy>For case ASTERION-R1, what was the fuel-pump temperature for car 01 on lap 46? Show the limit and the difference.</copy>
    ```

2. In **Test details → Show traces**, follow the facilitator to the `get_pump_lap` call. Check the input fields in order. The case is `ASTERION-R1`, the car ID is the text `01` and the lap is `46`. The leading zero matters when looking up a car.
3. Read the returned row before looking at the answer. Subtract the operating limit from the temperature. You should get `138 − 125 = 13 °C`. Compare your calculation with the answer, including the sign and units.
4. When the facilitator asks which inspections the revised bracket requires, look for the plan citation `TP-B-01`. Ask a partner which source they would use to check the pump reading and which source would show the required inspections. You’ll build the tools that read those sources in Workshop 2.

**Expected result:** The SQL tool reports a pump temperature 13 °C above the limit. The plan identifies a mounting inspection and a leak test. You still need a result for each inspection before a kit can be assessed.

**If needed:** If the reference flow or its trace is unavailable, use the [prepared evidence](../01-01-prepare-lakehouse-data/sql-reference.md#prepared-evidence). Mark the preview as prepared and leave the tool call unverified. You can still build the Lakehouse view in your own schema.

## Completion check

In your **observed lap** note, record the case, car ID, lap number, temperature difference and the name of the tool. Leave space for the view owner and name you’ll save in Lab 3. Keep this note with your reservation through Workshop 2.

| Next in Workshop 1 | What you’ll produce | Time |
| --- | --- | ---: |
| Lab 1 | Nine fuel-pump laps transformed from Iceberg | 23 minutes |
| Lab 2 | A checked `AIEL_PUMP_LAPS` view in your schema | 12 minutes |
| Lab 3 | A sourcing recommendation and a saved view reference for AIDP | 35 minutes |

[Next: Workshop 1 · Lab 1: Explore Asterion Racing and Transform Iceberg Data](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
