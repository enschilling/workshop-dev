# Lab 2: Validate Evidence with an Ontology and Deep Insights

## Introduction

In Lab 1 you configured the Oracle SQL and RAG tools for your Agent Flow. Here, you trace engineering requirements in a prepared ontology, build and deploy your own ontology over the simulation data, and use it to ground a Deep Insights Agent.

Estimated Time: 30–35 minutes of active work, plus any wait for enrichment and deployment

### Objectives

- Explain how an ontology connects a business concept to related facts, then trace Design B to BRACKET-B and both required checks.
- Use the ontology, SQL and TP-B-01 to check what each kit requires before release.
- Create and deploy a simulation ontology, then configure a Deep Insights Agent to use it.
- Choose a Deep Insights response mode for a question and verify the agent’s A/B/C comparison against SQL.

### Prerequisites

- The four-tool Agent Flow built in Lab 1.
- Access to the prepared requirements ontology and the facilitator-designated simulation table.
- A learner workspace where you can create and deploy an ontology and create a Deep Insights Agent that can use it.

## Task 1: Trace the ontology and verify it against SQL and the test plan

### What the ontology adds

An ontology describes the business concepts in your data and how they relate. In Asterion, **Design**, **Part** and **Required check** are concepts. **Design B**, **BRACKET-B** and **Leak test** are concrete examples. The relationship `requires_check` explains what the connection means. This gives a user or an agent a way to interpret a question about what a design requires and find related evidence. [Oracle AI Data Platform Ontologies documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)

In AIDP, the author selects source data, reviews the enriched metadata and deploys a snapshot for others to use. If engineering adds a required check and the published diagram still shows the earlier requirements, check the source rows, enrichment and deployed version. An update to the working ontology takes effect in the deployed diagram when it is redeployed. [Deploy and enrich an ontology](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)

### Open and trace the prepared ontology

1. In the AIDP left navigation, select **Ontologies**. Use **Search** to find the prepared Asterion ontology by the name the facilitator provides.
2. Open the ontology by clicking its name. You can also use **Actions (…) → View** on its row. Use the deployed ontology diagram for the walkthrough. If the diagram is unavailable in your reservation, open the facilitator’s labeled copy of the Asterion graph. [Oracle AI Data Platform Ontologies documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)
3. In the diagram, locate **Design B** (fixture ID `B`). Follow its part relationship to `BRACKET-B`, the revised mounting bracket. Return to Design B and follow its two check relationships to **Mounting inspection** and **Leak test**. The workshop fixture calls these relationship types `requires_part` and `requires_check`.

### Verify against SQL and the test plan

1. Run `get_design_requirements` with `design=B` or run the requirements query in the [SQL answer key](../sql/verify-engineering-evidence.sql). Verify that SQL returns exactly these two rows for B. Each check should agree with a relationship you traced from Design B.

    | Part ID | Required check | Plan ID |
    | --- | --- | --- |
    | `BRACKET-B` | Leak test | `TP-B-01` |
    | `BRACKET-B` | Mounting inspection | `TP-B-01` |

2. Open [TP-B-01](../files/engineering/TP-B-01.pdf) and confirm it requires both a mounting inspection and a leak test for **each completed kit** before engineering release. Use the SQL rows for the bracket ID and [SPEC-B](../files/engineering/SPEC-B.pdf) for its description as the revised mounting bracket.
3. Ask a partner what evidence they would need to determine whether a specific kit passed the leak test. Find the requirement in the graph and identify the missing evidence for the result, a kit-level test record. In the next Foundation session you will compare the requirements with recorded outcomes.

## Task 2: Validate the Agent Flow in Playground

1. On the Agent Flow’s **Flow** tab, click **Playground** beside **Development**. Wait for the test deployment to finish and **Ask a question** to appear. Enter “What was the measured fuel-pump temperature for car 01 on lap 46, and by how much did it exceed the limit?” Click **Send**.
2. Verify 138 °C, a 125 °C limit and a 13 °C excess. In **Test details**, select **Show traces**, then expand the task for the lap question to inspect the `get_pump_lap` tool call.
3. In **Ask a question**, enter “Which design should Asterion source under EC-204, and which part and physical checks does each Design B kit require? Cite the simulation and test-plan evidence.” Click **Send**. Check that the comparison uses all three simulation rows, the part matches the structured requirements, and the response cites `TP-B-01`. Compare the RAG passage from Lab 1 with the test plan you opened in Task 1.

## Task 3: Create and deploy a simulation ontology

1. In Workbench’s left navigation under **Workspace**, click **Ontologies**. At the top of the page, click **Create**.
2. In **Ontology details**, enter `Asterion Simulations - <your suffix>` in **Name**, replacing the suffix with the value supplied in your reservation. Leave **Default Namespace** at its generated value. Under **Description**, enter `Prepared A/B/C fuel-pump simulations under the same race conditions.` Click **Next**.
3. On **Select Catalog data**, click the arrow beside the assigned catalog, then the arrow beside the assigned schema. On the `aiel_sims` row, click **Add table**. Confirm the table appears in the selection list and click **Next**. On **Add additional sources**, click **Skip**. On **Add a Business Glossary**, click **Skip**. On the **Create Ontology** review page, confirm the simulation table is the only source and click **Create**.
4. Open your ontology from the **Ontologies** list. Click **Enriched Data** and wait for enrichment to complete. Confirm the source includes design, peak percent of the operating limit, added mass in kilograms, and simulation source ID. Check the SQL output from Lab 1 while enrichment runs. If Workbench reports that the project failed, click **Async operations** in the top bar, find **CREATE_ONTOLOGY**, and share its status with the facilitator.
5. In the ontology, click **Deploy**. Review **Knowledge Graph Display Name**, click **Deploy Ontology**, and confirm the deployment status on **Details**. Record the ontology name and source so you can select the right snapshot in the next task. [Create and deploy an ontology](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)

## Task 4: Create a Deep Insights Agent

1. In the Workbench left navigation under **Workspace**, click **Deep Insights**, then click **Create**.
2. Under **1. Agent details**, click **Agent name** and enter `Asterion Simulation Insights - <your suffix>`. Click **Agent description** and enter `Compare Designs A, B, and C using the prepared Asterion simulations.`
3. Under **2. Select ontology**, open the **Ontology** menu. Search by the name you used in Task 3 and select that ontology. If it is absent, confirm deployment and **USE** access with the facilitator.
4. Under **3. Personalize**, leave **Agent settings** at their shared defaults. Click **Create** at the bottom of the page. When you return to the **Deep Insights** list, click your new agent’s name to open its playground. [Create a Deep Insights Agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/create-deep-insights-agent.html)

## Task 5: Check the Deep Insights comparison

### Choose a response mode

Deep Insights answers natural-language questions using enriched data from its selected ontology. It is configured separately from the Agent Flow you built. Both can support a design comparison, and you can use the same SQL rows to verify both answers. Use the Agent Flow’s RAG tool when this exercise calls for the wording of the indexed test plan. [Oracle Deep Insights Agents documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent.html)

| Mode | When to use it | Asterion example |
| --- | --- | --- |
| **Instant** | A quick lookup or short summary. | What is Design B’s added mass? |
| **Thinking** | A comparison that combines related measures and applies a decision rule. | Which design adds the least mass after filtering by the thermal limit? |
| **Pro** | A deeper investigation that may use specialist agents and take longer. | Investigate tradeoffs across simulations, service history and costs if those data are available. |

For the live demo, choose **Thinking**. Before sending, identify the two measures the agent needs and the order of the decision. Filter by peak temperature against the limit, then compare added mass. The [Oracle mode descriptions](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent.html) explain which questions fit each mode.

### Ask your agent

1. In your agent’s playground, click **Create session** if it shows a previous conversation.
2. Select **Thinking** as the response mode. Paste the prompt below in the query field and send it. [Oracle documentation on testing a Deep Insights Agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/test-deep-insights-agent.html)

### Comparison prompt

```text
<copy>
Compare Asterion Designs A, B, and C using the prepared simulations
under the same race conditions. For each design, give the simulation ID,
peak fuel-pump temperature as a percentage of the operating limit,
added mass in kilograms, and whether it meets the thermal limit.
A design qualifies when its peak is at or below 100% of the limit.
Which qualifying design adds the least mass? Show the mass difference
between the qualifying designs and cite the simulation IDs behind your answer.
</copy>
```

### Verify against SQL

Use your `compare_designs` output from Lab 1 or run the simulation query in the [SQL answer key](../sql/verify-engineering-evidence.sql). Match each answer row to SQL by design and `source_id`, then check `peak_pct` and `added_kg`.

| Design | SQL source ID | Peak as % of limit | Added mass | Meets limit |
| --- | --- | ---: | ---: | --- |
| A | `SIM-A` | 112% | 0 kg | No |
| B | `SIM-B` | 96% | 0.4 kg | Yes |
| C | `SIM-C` | 94% | 1.1 kg | Yes |

Check that the agent selects **B**, which adds **0.7 kg less** than C. C has the lower simulated peak, and both qualify. The lowest added mass among qualifying designs decides the comparison. The percentages describe simulated peaks relative to the operating limit. The 138 °C reading came from the observed lap in the telemetry tool. Flag any missing source ID, unit error, or value that disagrees with SQL.

As a quick debrief, decide where you would go for each answer. Use the ontology to trace what Design B requires, Deep Insights to compare designs across the available simulation data, and the Agent Flow’s RAG tool to retrieve the plan wording. Check measurements and calculated comparisons against SQL. To establish whether a named kit passed, request the recorded result for that kit and check.

If authoring is blocked by permissions or service availability, ask the facilitator to record which step failed. Use the facilitator’s prepared agent to complete the comparison while the issue is addressed. If the model response is unavailable, check the labeled prepared comparison against SQL.

## Discuss business ontologies in your organization

A business ontology makes shared definitions and relationships explicit. The Asterion requirements ontology connects Design B to its bracket and required checks. The simulation ontology gives Deep Insights the context to apply the thermal limit and rank qualifying designs by added mass.

**Count what you maintain.** Start with one inventory entry per ontology object in each in-scope workspace. Record its owner, business scope, environment, deployment status and consuming agents. Track deployment snapshots in the object's history. Group sandbox and production copies under the same business model where appropriate. For the same scope, report how many ontologies are inventoried, how many are deployed in production and how many were used in a production workflow in the last 30 days. An authorized auditor can map Deep Insights agent activity to the ontology each agent used. That shows adoption. [Oracle AIDP Ontologies](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html) · [Deep Insights audit logs](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent-audit-logs.html)

**Test the questions the business depends on.**

| What to check | Asterion example |
| --- | --- |
| Model quality | Trace Design B to BRACKET-B and both checks. Verify the relationships against SQL and TP-B-01. |
| Answer quality | Ask for the lightest qualifying design in two ways. Verify the agent applies the 100% limit first, selects B, cites the simulations and gives the 0.7 kg difference. Ask whether a specific kit passed and check that it calls for a recorded result. |
| Workflow value | Compare time to a verified answer, corrections and escalations with the team's current workflow. |

For a repeatable test, the Deep Insights **Evaluations** tab supports saved questions with expected answers or reference queries and golden questions paired with human-validated queries. Compare ontology revisions with the questions, source data, response mode, agent settings and scoring criteria held constant. Review pass rate alongside execution failures and scoring coverage. [Deep Insights answer evaluation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent-answer-evaluation.html)

Discuss which decision your team would start with, who owns its definitions, and what evidence would justify maintaining the ontology.

## Verify your results

Record BRACKET-B, both checks and TP-B-01. Confirm your simulation ontology is deployed and your Deep Insights Agent uses it. Explain why Thinking fits the comparison, why B wins under the stated rule, and what additional evidence would establish whether a kit passed. Bring your SQL-and-RAG Agent Flow to Lab 3 for deployment.

## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
