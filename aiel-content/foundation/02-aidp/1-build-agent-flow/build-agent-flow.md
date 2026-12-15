# Lab 1: Build the Agent Flow

## Introduction

Reopen the assigned Oracle AI Data Platform (AIDP) Workbench in your existing reservation, find your saved view, and build the Asterion Design Review agent. Connect SQL tools for observed telemetry, prepared simulations and requirements, and a RAG tool for the engineering documents.

Estimated Time: 35 minutes (5 minutes to reopen and confirm the view, then 30 minutes to wire and test the flow)

### Objectives

- Locate the workspace, catalog, prepared data, AI Compute and knowledge base.
- Create the flow with an active AI Compute, Chat Trigger and Executor Agent.
- Connect three Oracle SQL tools and one RAG tool.
- Verify the first SQL tool can read the actual Lakehouse view.

### Prerequisites

- The assigned LiveLabs Sandbox reservation and its workspace, catalog, schema, AI Compute, model and knowledge base details.

## Task 1: Reopen your reservation and resolve the saved view

1. Open your private Foundation checkpoint and read the saved schema, view and telemetry path. Reopen the same LiveLabs reservation and click **View Login Info**. Use the Workbench link if one is listed. If you start from the OCI Console, use the **Region** menu in the top bar to select your reservation's region. Click **Search**, enter the AI Data Platform instance name from your reservation, and select the matching result under **AI Data Platforms**. Check that the instance status is **Active**, then click **Go To** to open Workbench in a new tab.
2. In the Workbench left navigation, under **Workspace**, click **Select workspace** and choose the workspace named in your reservation. If a workspace is already selected, confirm its name.
3. In the left navigation, click **Data**, then **Master catalog**. In **Catalogs**, click your assigned **External catalog**. On **Schemas**, click your assigned schema, then click **Tables**. Find the exact saved schema and view, plus `AIEL_SIMS` and `AIEL_REQUIREMENTS`. If the view is missing, ask the facilitator to refresh the assigned external catalog and recheck. If you used a recovery path, keep that provenance from the checkpoint. The view holds the observed lap. The tables hold the prepared designs and their required parts and checks. Record the catalog and schema names for the SQL tools.
4. Return to **Master catalog**. Open the assigned **Standard catalog**, click the knowledge base schema, and click **Knowledge Bases**. Find the knowledge base named in your reservation and record its name for your RAG tool.
5. Click **Back to main navigation**, then **Compute** and the **AI Compute** tab. Find the assigned compute and check that its state is **Active**. Copy its name into your notes. In the workspace navigation, locate **Agents**, **Ontologies**, and **Deep Insights**. Open **Agents** to begin Task 2. [Oracle AI Data Platform navigation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/get-started-oracle-ai-data-platform.html)

## Task 2: Create and configure the Agent Flow

1. In the left navigation under **Workspace**, click **Agents**, then click **Create**. In **Name**, enter `Asterion_Design_Review`. Use underscores between words. In **Description**, enter `Review Asterion race telemetry, simulations, and engineering requirements.`
2. Select **Visual builder**. Open the **AI Compute** list, select the active compute from Task 1, and click **Create**. On the **Flow** tab, confirm **Development** is selected and the compute selector shows **ACTIVE**.
3. From **Triggers**, drag **Chat Trigger** onto the canvas. From **Nodes**, drag **Executor Agent** to its right. Drag from the circular connector at the bottom of **Chat Trigger** to the circular input at the top of the Executor. Check that a line connects the two.
4. Click the Executor and open **Configuration**. In **Region**, select the assigned Generative AI region, then choose the assigned **Model**. In the rehearsal, these fields were `us-ashburn-1` and `xai.grok-4.20-reasoning`, respectively. Use the values supplied for your reservation.
5. Click **Agent Instructions**, click the editable field, and paste the instructions below. Click the field label to finish editing and check that the text remains visible.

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


## Task 3: Configure the three Oracle SQL tools

1. Right-click a blank spot on the canvas. In **Add Node**, under **Tools**, click **SQL**. Click the new SQL node to open its settings.
2. At the top of the settings, click the generated node name, enter the tool name listed below, and press Enter. Click **No description**, type the tool description below, and press Enter.
3. On **Parameters**, keep **Oracle SQL** selected. Choose the **External catalog** and the exact **Schema** you verified against your checkpoint in Task 1. Confirm the lap SQL names the saved view. Paste the SQL into **Query**. In **AI Tool definition**, expand each parameter as needed and set its **Type** and **Description**. [Oracle SQL tool documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)
4. Click **Test**. For a query with parameters, enter the values below and click **Submit**. For the comparison without parameters, click **Run test**. Wait for **Test results**. If the rightmost columns are hidden, use the horizontal scrollbar at the bottom of the results.
5. Close the node settings. From the circular connector under the Executor's **Tools** badge, drag a line to the circular input at the top of the SQL node. Verify the tool count increases by one. Repeat Steps 1–5 for each query. You should see **Tools (3)** before you add RAG.

### SQL tool definitions and test values

1. **`get_pump_lap`**. For **Description**, enter `Retrieve observed pump temperature, operating limit, and excess temperature for one Asterion lap.` Keep `case_id` and `car_id` as **String** and change `lap_no` to **Integer**. Describe the parameters as the Asterion case identifier, the car identifier as text with leading zeros, and the lap number, respectively.

    ```sql
    <copy>
    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM AIEL_PUMP_LAPS
    WHERE case_id = {{case_id}}
     AND car_id = {{car_id}}
     AND lap_no = {{lap_no}}
    </copy>
    ```

    Test with `ASTERION-R1`, `01` and `46`. Keep `01` as text so the leading zero survives. Expect `01 | 46 | 138 | 125 | 13`. Record the exact catalog, schema and view with the result. Try a nonexistent lap, such as 99, and verify it returns no rows.

2. **`compare_designs`**. For **Description**, enter `Compare prepared Asterion simulations by peak percentage and added mass. Returns a source ID for each design.` This query takes no parameters.

    ```sql
    <copy>
    SELECT design, peak_pct, added_kg, source_id
    FROM aiel_sims
    ORDER BY design
    </copy>
    ```

    Expect A at 112% and 0 kg (`SIM-A`), B at 96% and 0.4 kg (`SIM-B`), and C at 94% and 1.1 kg (`SIM-C`).

3. **`get_design_requirements`**. For **Description**, enter `Look up the required part, checks, and source test plan for one Asterion design.` Keep `design` as **String** and use the description `Uppercase design letter, such as B.`

    ```sql
    <copy>
    SELECT part_id, check_name, plan_id
    FROM aiel_requirements
    WHERE design = {{design}}
    ORDER BY check_name
    </copy>
    ```

    Test with `B`. Expect two rows for `BRACKET-B` with plan ID `TP-B-01`. The checks are `Leak test` and `Mounting inspection`.


## Task 4: Connect the RAG tool

1. Under **Tool templates**, drag **RAG** onto the canvas. Click the new node. Click its generated name, enter `search_engineering_docs`, and press Enter. Click **No description**, enter `Retrieve the Asterion engineering report, Design B specification, and physical test plan.`, and press Enter.
2. On **Parameters**, leave **OCI Generative AI service** selected. Set **Response Synthesizer Model Region** and **Response Synthesizer Model** to the values supplied for your reservation. The rehearsal used `us-ashburn-1` and `google.gemini-2.5-flash`.
3. Under **Knowledge base**, click **Search**. Expand the assigned standard catalog and schema and double-click the knowledge base name. Check that its qualified name replaces **Search** in the field. The rehearsal used `default.default.asterion_engineering`. In **Limit - number of documents to retrieve**, replace 5 with `3`, then click outside the field.
4. Open **Test**. In **Query**, enter `Which physical checks does TP-B-01 require for each completed Design B kit before engineering release? Cite the test plan.` Click **Submit**. In **Test results**, verify the mounting inspection and leak test. Find the passage attributed to `TP-B-01.pdf#chunk_0` and check that it applies to each completed kit.
5. Close the settings. Drag from the circular connector under the Executor's **Tools** badge to the input at the top of the RAG node. Verify that the badge shows **Tools (4)**. If you cannot see both ends, click **Organize graph**, then **Fit to viewport**.

## Verify your results

Check that the Executor has four connected tools. The lap test should report 138 °C, a 125 °C limit and a 13 °C difference for car 01 on lap 46.

## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
