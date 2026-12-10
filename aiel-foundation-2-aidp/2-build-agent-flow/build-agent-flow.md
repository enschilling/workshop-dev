# Lab 2: Build the Agent Flow

## Introduction

Build the Asterion Design Review agent in Workbench. Connect SQL tools for observed telemetry, prepared simulations and requirements, and a RAG tool for the engineering documents.

Estimated Time: 30 minutes

### Objectives

- Create the flow with an active AI Compute, Chat Trigger and Executor Agent.
- Connect three Oracle SQL tools and one RAG tool.
- Verify the first SQL tool can read the actual Lakehouse view.

### Prerequisites

- The catalog, schema, AI Compute and knowledge base identified in Lab 1.
- The model and region supplied for your reservation.

## Task 1: Create and configure the Agent Flow

1. Open **Agents**, click **+**, and create a flow named `Asterion Design Review` in your assigned learner workspace. Select the assigned AI Compute during creation or use **Compute → Attach to AI Compute** on the canvas.
2. Add a **Chat Trigger** and an **Executor Agent**. Connect the trigger to the Executor. In **Configuration**, select the Generative AI region and model listed by the facilitator for your reservation.
3. Paste these instructions into **Agent Instructions**.

    ```text
    <copy>
    You are an engineering evidence assistant for Asterion Racing case ASTERION-R1.
    Use get_pump_lap for recorded telemetry and compare_designs for prepared
    simulation results. Compare peak_pct to 100 percent and choose the lowest
    added mass among qualifying designs. Use get_design_requirements for parts
    and required checks, and search_engineering_docs for report, specification,
    and test-plan evidence. Cite returned source IDs and distinguish measurements,
    simulations, sourcing approval, requirements, and physical results. Report
    missing evidence explicitly. Engineering authorizes release.
    </copy>
    ```


## Task 2: Configure the three Oracle SQL tools

1. Add an **SQL tool** for each query below. Keep **Oracle SQL** selected and set **Catalog and Schema** to your Lab 1 catalog and schema. Under **AI Tool definition**, set the listed parameter types and descriptions. Connect each tool from the circular connector under the Executor’s **Tools** label. Use **Test → Submit** to check each tool separately. [Oracle SQL tool documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

    **`get_pump_lap`** retrieves observed temperature, operating limit and excess temperature for one lap. Define `case_id` and `car_id` as strings and `lap_no` as an integer.

    ```sql
    <copy>
    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM AIEL_PUMP_LAPS
    WHERE case_id = {{case_id}}
     AND car_id = {{car_id}}
     AND lap_no = {{lap_no}}
    </copy>
    ```

    Test with `ASTERION-R1`, `01` and `46`. Keep `01` as text so the leading zero survives. Expect `01 | 46 | 138 | 125 | 13`. This is the first live check that the saved Lakehouse view is readable from the flow.

    **`compare_designs`** returns prepared simulation results. It takes no parameters.

    ```sql
    <copy>
    SELECT design, peak_pct, added_kg, source_id
    FROM aiel_sims
    ORDER BY design
    </copy>
    ```

    **`get_design_requirements`** returns the part, required check and source plan for one design. Define `design` as a string and use the uppercase design letter.

    ```sql
    <copy>
    SELECT part_id, check_name, plan_id
    FROM aiel_requirements
    WHERE design = {{design}}
    ORDER BY check_name
    </copy>
    ```


## Task 3: Connect the RAG tool

1. Add a **RAG tool** named `search_engineering_docs`. Describe it as retrieving Asterion’s engineering report, design specification and physical test plan. Select the assigned knowledge base, keep the query as `{{query}}`, and set the retrieval limit to 3. Use the assigned region and model when the panel requests them. Connect the tool to the Executor and confirm the flow shows four connected tools.

## Verify your results

Check that the Executor has four connected tools. The lap test should report 138 °C, a 125 °C limit and a 13 °C difference for car 01 on lap 46.

## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
