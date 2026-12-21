# Workshop 1: Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse

## Introduction

Both Asterion Racing cars reduced power during the race. With one week to respond, engineering needs to decide which design to source. What happened to the fuel pump on lap 46? Which design stays within the thermal limit while adding the least mass?

Start with a finished Oracle AI Data Platform (AIDP) agent. As you watch it answer a race engineer’s question, look for the evidence you’ll prepare in Oracle AI Lakehouse.

Estimated Time: 5 minutes for the finished-product preview, included in the 75 minutes of Workshop 1.

### Objectives

- Identify the inputs and result of the agent’s lap query.
- Distinguish a measured value from a requirement cited in a test plan.

### Prerequisites

Complete [Get started](../00-overview/overview.md#get-started). Keep your assigned LiveLabs Sandbox open throughout the day. Have the Asterion Racing app and your private notes ready.

## Task 1: Explore the finished agent

1. Follow the facilitator’s demonstration of the finished reference flow. In **Flow → Playground**, watch the facilitator send this question.

    ```text
    <copy>For case ASTERION-R1, what was the fuel-pump temperature for car 01 on lap 46? Show the limit and the difference.</copy>
    ```

2. In **Test details → Show traces**, find `get_pump_lap`. Compare its input and output with the answer. The car ID is text `01`. The pump reached **138 °C**, which is **13 °C** above its **125 °C** limit.
3. Look for the document citation in the facilitator’s example of a required inspection. Which part of the response came from SQL, and which came from the plan? You’ll build those tools in Workshop 2. If the reference flow is unavailable, use the [prepared evidence](../01-01-prepare-lakehouse-data/sql-reference.md#prepared-evidence) and mark the preview as prepared.

## Check your work

Record the case, car ID, lap number and temperature difference. Which tool returned the measurement? Keep these values for comparison when you test your own agent in Workshop 2.

| Next in Workshop 1 | What you’ll produce | Time |
| --- | --- | ---: |
| Lab 1 | Nine fuel-pump laps transformed from Iceberg | 23 minutes |
| Lab 2 | A checked `AIEL_PUMP_LAPS` view in your schema | 12 minutes |
| Lab 3 | A sourcing recommendation and a saved view reference for AIDP | 35 minutes |

Continue to [Lab 1: Explore Asterion Racing and Transform Iceberg Data](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md).

## Acknowledgements

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
