# Workshop 2 Lab 1: Build the Agent Flow

## Introduction

In **Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform**, you build a flow that answers engineering questions from the telemetry view you created in Workshop 1, the prepared simulation and requirements tables, and the engineering PDFs.

Estimated Time: 35 minutes of the 75-minute workshop

### Objectives

- Find the saved `AIEL_PUMP_LAPS` view in your AIDP external catalog.
- Build an editable flow with three Oracle SQL tools and one RAG tool.
- Verify that the lap tool reads your exact view and preserves the car identifier.

### Prerequisites

Reopen the same Sandbox. Bring the catalog, schema and view you recorded in Workshop 1. Use the assigned Workbench workspace, AI Compute, models and knowledge base.

## Task 1: Confirm the data and compute

1. Open the Workbench link in **View Login Info** and select the assigned **Workspace**. If you start in the OCI Console, select the reservation's region and search for the assigned **AI Data Platform** instance. Open the active instance and click **Go To**.
2. Go to **Data → Master catalog**. Open the assigned **External catalog** and your saved schema. Find `AIEL_PUMP_LAPS`, `AIEL_SIMS` and `AIEL_REQUIREMENTS`. If the view is missing, ask the facilitator to refresh the catalog and check your exact schema again.
3. In the assigned **Standard catalog**, open **Knowledge Bases** under the supplied schema and find the engineering knowledge base. Under **Compute → AI Compute**, confirm your assigned compute is **Active**.

## Task 2: Create the Agent Flow

1. In **Workspace → Agents**, click **Create**. Name the flow `Asterion_Design_Review`. Select **Visual builder** and the assigned **AI Compute**, then click **Create**.
2. On the **Flow** tab, check that **Development** is selected. Drag **Chat Trigger** and **Executor Agent** onto the canvas. Connect the trigger's output to the Executor's input.
3. Under the Executor's **Configuration**, choose the assigned Generative AI region and model. Open **Agent Instructions**, paste the instructions below, then click the field label and confirm the text stays in place.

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

1. Right-click the canvas and choose **Add Node → Tools → SQL**. Set the name and description from the tool definition below.
2. In **Parameters**, select **Oracle SQL**. Choose the assigned external catalog and the exact schema from Task 1. Paste the query and set each parameter type and description under **AI Tool definition**.
3. Open **Test**. Use **Submit** for a parameterized query or **Run test** for a query without parameters. Check the result. Close the settings and connect the SQL node to the connector beneath the Executor's **Tools** badge. Repeat for all three tools.

### get_pump_lap

Enter `Retrieve the observed temperature, limit and excess for one Asterion lap.` Use **String** for `case_id` and `car_id`, and **Integer** for `lap_no`. Describe `car_id` as a text car identifier that preserves leading zeros.

```sql
<copy>SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
FROM AIEL_PUMP_LAPS
WHERE case_id = {{case_id}}
  AND car_id = {{car_id}}
  AND lap_no = {{lap_no}}</copy>
```

Test with `ASTERION-R1`, `01` and `46`. Expect `01 | 46 | 138 | 125 | 13`. Try lap `99` and check that it returns no rows. Record the catalog, schema and view used for the successful query.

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

1. Drag **RAG** from **Tool templates** onto the canvas. Name it `search_engineering_docs` and describe it as `Retrieve the engineering report, design specification and physical test plan.`
2. In **Parameters**, keep **OCI Generative AI service** selected and choose the assigned response synthesizer region and model. Under **Knowledge base → Search**, expand the standard catalog and schema, then double-click the assigned knowledge base. Confirm its qualified name appears in the field. Set the retrieval limit to `3`.
3. In **Test**, ask which checks `TP-B-01` requires for each completed Design B kit before engineering release. Verify that the returned plan passage identifies both checks and applies to each completed kit.
4. Connect the node to the Executor and verify **Tools (4)**. Use **Organize graph → Fit to viewport** if you need to see both ends of a connection.

Continue to [Lab 2](../02-02-validate-evidence/validate-evidence.md).

## Acknowledgements

- The Workbench flow adapts the WMS 12046 Construction Engineering workshop, Oracle LiveLabs.
