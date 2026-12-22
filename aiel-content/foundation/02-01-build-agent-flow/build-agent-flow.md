# Workshop 2 · Lab 1: Build the Agent Flow

## Introduction

An engineer asks what happened on lap 46. A measured temperature belongs in a SQL result. The wording of a release requirement belongs in the current test plan. Build an agent that can choose the right source for each question, then check each tool independently before you trust the combined answer.

Estimated Time: 35 minutes

### Objectives

- Connect a chat trigger and executor to the assigned AI Compute and model.
- Test three Oracle SQL tools with the external catalog and one retrieval-augmented generation (RAG) tool with an engineering knowledge base.
- Confirm the agent’s SQL reader returns the same car, lap and temperatures as the Lakehouse owner.

### Prerequisites

Complete the [Workshop 2 access check](../02-00-workshop-transition/sql-rag-ontologies.md). Have your private `F1` checkpoint, catalog name, lap result, Workbench workspace, AI Compute, model assignments and knowledge base details available.

## Task 1: Confirm the data and compute

Allow four minutes. The three SQL nodes will run queries you specify. The executor supplies values for their parameters. The RAG node uses 26ai Vector Search to retrieve relevant passages from indexed documents. These tools use different catalogs. See [Oracle’s guide to agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html).

1. In Workbench, check the workspace name under **Workspace**. If needed, choose **Select workspace** and select the one in **View Login Info**. Open **Data → Master catalog** from the left navigation.

   ![The workspace selector and Master catalog in Workbench.](../01-01-prepare-lakehouse-data/images/aidp-master-catalog-navigation.png)

2. In **Catalogs**, select your **External catalog**. Under **Schemas**, select the owner in `foundation.schema`, then **Tables**. Keep the exact catalog and schema beside your notes. You will use `AIEL_PUMP_LAPS` for telemetry, `AIEL_SIMS` for design alternatives and `AIEL_REQUIREMENTS` for required checks.
3. Return to **Master catalog**. Open the assigned **Standard catalog → Schemas → assigned schema → Knowledge Bases**. Record the full path of the engineering knowledge base. Open it, select **Data Source**, choose the assigned source and inspect **Job runs**. Confirm **Succeeded** for the run that indexed all three PDFs. A knowledge base can exist before the files are searchable. If the run failed or a file is missing, ask the facilitator to check the source before Task 4.
4. Click **Back to main navigation → Compute → AI Compute**. Find the assigned compute and confirm **Active**. The default cluster in Master catalog serves a different purpose. The agent needs its assigned AI Compute to run.

   ![AI Compute tab highlighted on the Workbench Compute page.](images/aidp-ai-compute-tab.png)

**Expected result:** You can identify one external catalog and schema for SQL, one knowledge base in a standard catalog for RAG, and the active compute.

**If needed:** Recheck the workspace and [catalog access steps](../02-00-workshop-transition/sql-rag-ontologies.md). If compute is still starting, review the tool definitions in Task 3 while you wait. Ask the facilitator about unavailable assignments before proceeding.

## Task 2: Create the Agent Flow

Allow six minutes. The Chat Trigger receives a message. The Executor Agent decides which tools to call, interprets their results and composes an answer. The instructions below tell it when to stop short of a decision.

1. Click **Back to main navigation**. Under **Workspace**, select **Agents → Create**. In **Name**, enter `Asterion_Design_Review`. In **Description**, enter `Review race telemetry, design simulations and engineering requirements for Asterion Racing.`
2. Select **Visual builder**. Even if **AI Compute** is marked optional, select the active compute from Task 1. Click **Create**, then **Flow → Development**. Verify the selected compute is active.
3. Right-click a blank part of the canvas. Choose **Add Node** and find **Chat Trigger** under **Triggers**. Repeat on a blank area to add **Executor Agent**. Drag from the circular connector below the trigger to the input above the executor. Keep a single line between them. This passes each incoming message to the agent.
4. Select **Executor Agent → Configuration**. Set the assigned Generative AI **Region** first, even if a different region is already selected. Then choose **Model**. Check both values again after the list refreshes. The RAG tool has its own model settings in Task 4.
5. Click the hint in **Agent Instructions** to open the editor. Select all text inside the editor and replace it with the instructions below. Click outside the editor, reopen it and check that the final line was saved.

    ```text
    <copy>You are the engineering evidence assistant for Asterion Racing case ASTERION-R1.
    Use get_pump_lap for observed telemetry. Keep the car identifier as text,
    including its leading zero. Use compare_designs for all three simulations.
    A design qualifies at or below 100 percent of the thermal limit.
    Recommend the qualifying design with the lowest added mass.
    Use get_design_requirements for the required part, checks and plan ID.
    Use search_engineering_docs for the report, specification and current plan.
    Cite the returned source IDs. Identify measurements, simulations, sourcing
    approval and required inspections separately. A requirement alone cannot
    establish that a kit passed. Say which evidence is missing.
    Engineering authorizes release.</copy>
    ```

**Expected result:** One connection joins the trigger and executor. The instructions name the four tools you are about to add.

**If needed:** If you cannot edit a node, check **Flow → Development**. If a flow with this name already exists, verify the workspace and ownership before reopening your own work.

## Task 3: Add and test the SQL tools

Allow 18 minutes. For each definition below, complete this sequence before moving to the next tool. A successful node test isolates SQL and access issues from the executor’s choice of tool.

1. Select the **Executor Agent** and choose **Add connected node → SQL**. Use this control for each SQL tool. A tool placed on a blank canvas can disappear when you reopen the flow. Click the connected node, replace the generated name with the exact tool name below and press Enter. Select **No description**, enter the supplied description and press Enter.
2. Open **Parameters** and select **Oracle SQL**, the **External catalog** and the schema from Task 1, in that order. Click inside **Query**, select all its contents and replace them with the corresponding statement. Verify the last line and the case of each name inside double braces. Click outside the editor and reopen the node to confirm the query and schema were saved.
3. Expand the variables in **AI Tool definition**. Set each **Type** and **Description** using the values below. For the comparison query there are no variables.
4. Select **Test**. For a query with parameters, enter the test values without quotation marks and click **Submit**. For the comparison query, click **Run test**. Wait for **Test results**. Scroll horizontally to see the rightmost columns.
5. Close the settings. Follow the line back to the Executor. Confirm the badge advances from **Tools (1)** to **Tools (2)** and finally **Tools (3)** as you complete the three queries. If the count is wrong, reopen **Development** and check the names before adding another tool.

### get_pump_lap

Use the description `Retrieve the observed temperature, limit and excess for one Asterion lap.`

```sql
<copy>SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
FROM AIEL_PUMP_LAPS
WHERE case_id = {{case_id}}
  AND car_id = {{car_id}}
  AND lap_no = {{lap_no}}</copy>
```

| Parameter | Type | Description | Test value |
| --- | --- | --- | --- |
| `case_id` | String | Asterion case identifier | `ASTERION-R1` |
| `car_id` | String | Two-character car identifier, preserving leading zeros | `01` |
| `lap_no` | Integer | Lap number for that car | `46` |

1. Compare the reader result `01 | 46 | 138 | 125 | 13` with the owner’s worksheet result. The last column is measured temperature minus the limit. Record the reader result separately, along with the catalog and schema.
2. With the nine-lap view, change only `lap_no` to `41`. Verify `124 | 125 | -1` in the last three columns. A negative excess means the temperature was below the limit. If you used one-row recovery, mark this extra comparison as skipped.
3. Enter lap `99`. Expect no rows. An empty result is different from a measured temperature of zero. Restore `46` and run it again.

### compare_designs

Use the description `Return the peak percentage, added mass and simulation ID for each design.` There are no parameters because the agent must compare every alternative before ranking them.

```sql
<copy>SELECT design, peak_pct, added_kg, source_id
FROM AIEL_SIMS
ORDER BY design</copy>
```

Check for three rows. Read `peak_pct` as a percentage of the limit. The telemetry view uses °C. Keep both units in your notes.

| Design | Peak | Added mass | Simulation |
| --- | ---: | ---: | --- |
| A | 112% | 0 kg | SIM-A |
| B | 96% | 0.4 kg | SIM-B |
| C | 94% | 1.1 kg | SIM-C |

### get_design_requirements

Use the description `Find the required part, checks and current test-plan ID for one design.` Set `design` to **String** with the description `Uppercase design letter, such as B.`

```sql
<copy>SELECT part_id, check_name, plan_id
FROM AIEL_REQUIREMENTS
WHERE design = {{design}}
ORDER BY check_name</copy>
```

Enter `B`. Expect two rows with `BRACKET-B` and `TP-B-01`. One names **Leak test**, the other **Mounting inspection**. The rows tell you what a mechanic must do. They contain no kit ID or result.

**Expected result:** **Tools (3)** appears on the executor. Your notes show a verified lap, three simulation rows and two requirements.

**If needed:** If lap 46 returns no row, check the case, text `01` and integer `46`. If the owner query succeeds but the tool fails, confirm the external catalog and owner before asking the facilitator to check the catalog reader’s grants and metadata. If the count stays below three, inspect the tool connections. Retest the affected node before using Playground.

## Task 4: Add and test the RAG tool

Allow seven minutes. The requirements rows name the checks. The plan explains when they apply. Retrieval gives the executor a passage it can cite when a mechanic asks whether testing just one kit is sufficient.

1. On **Executor Agent**, choose **Add connected node → RAG**. Click the new node, name it `search_engineering_docs` and press Enter. Set its description to `Retrieve the Asterion engineering report, design specification and physical test plan.`
2. On **Parameters**, keep **OCI Generative AI service** selected. Choose the assigned **Response Synthesizer Model Region** and **Response Synthesizer Model**. This model summarizes the retrieved passages.
3. Under **Knowledge base**, click **Search**. Expand the standard catalog and schema from Task 1 and double-click the engineering knowledge base. Set **Limit - number of documents to retrieve** to `3`. Click outside the field. Reopen the node and verify the full knowledge base name and limit, especially after a model or region change.
4. Select **Test** and paste the question in **Query**. Click **Submit**.

    ```text
    <copy>Which physical checks does TP-B-01 require for each completed Design B kit before engineering release? Cite the test plan.</copy>
    ```

5. In **Test results**, locate the passage attributed to `TP-B-01`. Compare its wording with the [test plan](../02-02-validate-evidence/files/TP-B-01.pdf). Verify that both checks apply to **each completed kit**.
6. Close the settings. Verify **Tools (4)** on the executor and follow each of the four connections. Select **Organize graph → Fit to viewport**. Reopen the flow and check that the four tools are still there before you test the conversation.

**Expected result:** The executor shows **Tools (4)**. The passage names mounting inspection and leak test and establishes their scope.

**If needed:** If the answer lacks a plan citation, inspect the source passages, qualified knowledge base name and retrieval limit. If **Test** returns an internal server error, wait for the flow to save, reopen it from **Agents**, verify those settings and repeat the same question. Ask the facilitator to check indexing if the plan is missing. Mark retrieval pending until the tool returns a matching passage.

## Completion check

Keep the flow open. Show a partner which node returned the measured 13 °C excess and which supplied the phrase about each completed kit. Keep the tool outputs for an independent comparison in Playground.

[Next: Workshop 2 · Lab 2: Validate Engineering Evidence](../02-02-validate-evidence/validate-evidence.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs. The Workbench flow adapts WMS 12046, the Construction Engineering workshop.
