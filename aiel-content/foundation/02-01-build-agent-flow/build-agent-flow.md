# Workshop 2 Lab 1: Build the Agent Flow

## Introduction

In **Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform**, you build a flow that answers engineering questions from the telemetry view you created in Workshop 1, the prepared simulation and requirements tables, and the engineering PDFs.

Estimated Time: 35 minutes of the 75-minute workshop

### Objectives

- Find the saved `AIEL_PUMP_LAPS` view in your AIDP external catalog.
- Build an editable flow with three Oracle SQL tools and one RAG tool.
- Verify that the lap tool reads your exact view and preserves the car identifier.

### Prerequisites

Reopen the same Sandbox. Bring the external catalog name, the private `F1` checkpoint and your Workshop 1 lap result. Use the assigned Workbench workspace, AI Compute, models and knowledge base.

## Task 1: Confirm the data and compute

1. Return to the Workbench tab from the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md). If you need to reopen the service, follow the [illustrated OCI menu and compartment steps](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-6-find-your-view-in-aidp). Confirm that the workspace selector in the left pane shows your assigned workspace.
2. Open **Data → Master catalog**. In **Catalogs**, click the external catalog you recorded in Workshop 1. Under **Schemas**, click the exact `foundation.schema` from your checkpoint, then click **Tables**. Find `AIEL_PUMP_LAPS`, `AIEL_SIMS`, and `AIEL_REQUIREMENTS`. If the view is missing, ask the facilitator to refresh the catalog and recheck the same schema.
3. Return to the top-level **Master catalog**. In **Catalogs**, click the assigned **Standard catalog** for the knowledge base. Open the supplied schema and select **Knowledge Bases**. Record the engineering knowledge base name and the catalog and schema that contain it.
4. Return to the Workbench left navigation and click **Compute**. Click the **AI Compute** tab. Find your assigned compute by name and confirm its state is **Active**.

    ![AI Compute tab highlighted on the Workbench Compute page](images/aidp-ai-compute-tab.png)

## Task 2: Create the Agent Flow

1. In the Workbench left pane under **Workspace**, click **Agents** and then **Create**.
2. In **Name**, enter `Asterion_Design_Review`. Select **Visual builder**, choose the active **AI Compute** you checked in Task 1, and click **Create**.
3. On the **Flow** tab, select **Development**. In the node palette, find **Chat Trigger** under **Triggers** and drag it onto the canvas. Under **Nodes**, drag **Executor Agent** to its right.
4. Drag a connection from the circle at the bottom of **Chat Trigger** to the input at the top of **Executor Agent**. Confirm a line now connects the two nodes.
5. Click **Executor Agent** to open its settings. In **Configuration**, choose the assigned **Region** and **Model**. Click **Agent Instructions**, paste the instructions below, then click the field label and confirm the text stays in place.

    ```text
    <copy>You are an engineering evidence assistant for Asterion Racing case ASTERION-R1.
    Use get_pump_lap for observed telemetry and compare_designs for simulations.
    A design qualifies at or below 100 percent of the thermal limit. Recommend
    the qualifying design with the lowest added mass. Use get_design_requirements
    for the required part and checks, and search_engineering_docs for the report,
    specification and current test plan. Cite the returned source IDs. Distinguish
    observed readings, simulations, sourcing approval, required checks and recorded
    physical results. State when evidence is missing. Engineering authorizes release.</copy>
    ```

## Task 3: Add and test the SQL tools

1. Right-click an empty spot on the canvas and choose **Add Node → Tools → SQL**. Click the new node to open its settings. Select the generated name, enter the tool name below, and press Enter. Select **No description**, enter the tool description, and press Enter.
2. Open **Parameters** and select **Oracle SQL**. In the catalog and schema selector, choose the assigned external catalog and the exact schema from Task 1. Verify both values before pasting the statement into **Query**.
3. Under **AI Tool definition**, set each parameter's **Type** and description using the tool definition. For `get_pump_lap`, keep `car_id` a **String** so `01` keeps its leading zero.
4. Open **Test**. Enter the test values and click **Submit** for a parameterized query. Use **Run test** for a query without parameters. Compare the output with the expected rows for that tool.
5. Close the tool settings. Drag from the connector beneath the Executor's **Tools** badge to the input at the top of the SQL node. Repeat the steps for all three tools and confirm the badge shows **Tools (3)** before adding RAG.

### get_pump_lap

Enter `Retrieve the observed temperature, limit and excess for one Asterion lap.` Use **String** for `case_id` and `car_id`, and **Integer** for `lap_no`. Describe `car_id` as a text car identifier that preserves leading zeros.

```sql
<copy>SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
FROM AIEL_PUMP_LAPS
WHERE case_id = {{case_id}}
  AND car_id = {{car_id}}
  AND lap_no = {{lap_no}}</copy>
```

1. In **Test**, set `case_id` to `ASTERION-R1`, `car_id` to `01` and `lap_no` to `46`. Click **Submit**. Compare the one returned row, `01 | 46 | 138 | 125 | 13`, with the Workshop 1 worksheet output. Recheck the external catalog name, `foundation.schema` and `foundation.view` against your notes and checkpoint.
2. If the query fails or the result differs, verify that `car_id` is a string and that the tool points to the view in your schema. Ask the facilitator to verify the external catalog reader’s access and refresh metadata if needed. Retest through the node. A worksheet result alone leaves the reader test pending.
3. With the full nine-lap data, change only `lap_no` to `41` and confirm `124 | 125 | -1` for the temperature, limit and difference. Skip this check for single-row recovery and note the gap. Test lap `99` for no rows, then restore `46` and run it again.
4. Keep the successful catalog name for the Workshop 2 save step. Record the reader result separately from the owner query, including any use of prepared data.

### compare_designs

Enter `Return the peak percentage, added mass and simulation ID for each design.` This query takes no parameters.

```sql
<copy>SELECT design, peak_pct, added_kg, source_id
FROM aiel_sims
ORDER BY design</copy>
```

Verify `SIM-A` at 112% and 0 kg, `SIM-B` at 96% and 0.4 kg, and `SIM-C` at 94% and 1.1 kg.

### get_design_requirements

Enter `Find the required part, checks and current test-plan ID for one design.` Set `design` to **String** with the description `Uppercase design letter, such as B.`

```sql
<copy>SELECT part_id, check_name, plan_id
FROM aiel_requirements
WHERE design = {{design}}
ORDER BY check_name</copy>
```

Test with `B`. Verify two rows for `BRACKET-B` with plan ID `TP-B-01`, one for leak test and one for mounting inspection.

## Task 4: Add and test the RAG tool

1. In the node palette, open **Tool templates** and drag **RAG** onto the canvas. Click the node to open its settings. Name it `search_engineering_docs` and enter `Retrieve the engineering report, design specification and physical test plan.` as its description.
2. In **Parameters**, keep **OCI Generative AI service** selected and choose the assigned response synthesizer region and model.
3. Under **Knowledge base**, click **Search**. Expand the standard catalog and schema you recorded in Task 1. Double-click the assigned knowledge base and confirm its qualified name appears in the field. Set the retrieval limit to `3`.
4. Open **Test** and enter the question in **Query**. Ask which checks `TP-B-01` requires for each completed Design B kit before engineering release. Click **Submit** and verify that the returned passage identifies both checks and applies to each completed kit.
5. Close the settings. Drag from the connector beneath the Executor's **Tools** badge to the input at the top of the RAG node. Verify **Tools (4)**. Use **Organize graph → Fit to viewport** if you need to see both ends of the connection.

Continue to [Lab 2](../02-02-validate-evidence/validate-evidence.md).

## Acknowledgements

- The Workbench flow adapts the WMS 12046 Construction Engineering workshop, Oracle LiveLabs.
