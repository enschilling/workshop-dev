# Workshop 2 Lab 2: Validate Engineering Evidence

## Introduction

Ask your flow about the observed lap and the Design B sourcing decision. Use the SQL and document traces to verify its answer. Then compare the prepared ontology and Deep Insights results with the same engineering evidence.

Estimated Time: 25 minutes

### Objectives

- Trace the lap result to your Lakehouse view and verify the simulation and document citations.
- Follow Design B to its revised bracket and required checks in the prepared ontology.
- Verify a Deep Insights comparison against the simulation rows.

### Prerequisites

Complete Lab 1 with your four-tool Agent Flow. Use the prepared requirements ontology and Deep Insights agent assigned to your Sandbox.

## Task 1: Verify both answers in Playground

1. In the Workbench left pane, open **Agents** under your assigned workspace and click `Asterion_Design_Review`. On the **Flow** tab, click **Playground** next to **Development**.
2. When **Ask a question** appears, enter a question about the measured fuel-pump temperature, limit, and excess for car `01` on lap `46` in case `ASTERION-R1`. Click **Send**.
3. In **Test details → Show traces**, open `get_pump_lap`. Confirm that it uses text `01` and integer `46`, binds to the catalog and schema you recorded, and returns 138 °C against 125 °C, a 13 °C excess.
4. Ask which design should advance for sourcing under `EC-204` and which bracket and checks each Design B kit needs. Request citations from simulations, the specification and the test plan.
5. Inspect `compare_designs`, `get_design_requirements` and `search_engineering_docs`. Check that A is excluded at 112%. B and C qualify, and B adds 0.7 kg less. Open [SPEC-B](files/SPEC-B.pdf) for the revised mounting bracket and sourcing approval. Open [TP-B-01](files/TP-B-01.pdf) for mounting inspection and leak test on **each completed kit** before engineering release. The structured requirements should identify `BRACKET-B` for both checks. Determine whether the answer includes a recorded result for any kit.

## Task 2: Trace the prepared ontology

1. Return to the Workbench left pane and click **Ontologies**. In the list, use **Search** to find the requirements ontology named in your reservation and click its name.
2. Open the deployed diagram. Find **Design B** and follow its relationships to `BRACKET-B`, mounting inspection, and leak test.
3. Compare each relationship with the two SQL requirements rows and the current plan. If the ontology does not open, use the [prepared comparison](#prepared-comparison) and record that you used recovery.

## Task 3: Compare designs in Deep Insights

1. In the Workbench navigation, click **Deep Insights** and open your assigned simulation agent by name. Check that the agent uses the deployed simulation ontology. Click **Create session** and select **Thinking** before entering your comparison prompt.
2. Send the comparison prompt.

    ```text
    <copy>Compare Asterion designs A, B and C. For each design, give its simulation ID,
    peak as a percentage of the operating limit, added mass in kg and whether
    the design qualifies at or below 100 percent. Which qualifying design adds
    the least mass, and by how much?</copy>
    ```

3. Verify each row against `compare_designs`. If Deep Insights is unavailable, use the prepared SQL comparison below and record that you used it.

## Discuss business ontologies in your organization

**Count what you maintain.** Count one ontology object per workspace. Keep deployment snapshots in that object's history and group sandbox and production copies under the same business model where useful. Report how many ontologies exist, how many are deployed in production, and how many support a production workflow in a defined period. [Oracle AIDP Ontologies](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)

**Validate usefulness.** Start with questions the business needs to answer and compare the results with trusted SQL or documents. In Asterion, the simulation answer should recommend B after applying the thermal limit. The requirements ontology should link B to its bracket and both checks in TP-B-01. A kit's test outcome requires a recorded result. Use the same questions, data, and agent settings when comparing ontology revisions. Deep Insights Evaluations supports reusable question sets and known-good answers or queries. Compare time to a verified answer or the number of corrections with the team's current workflow. [Deep Insights answer evaluation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent-answer-evaluation.html)

Which decision would your team start with? Who owns the definitions, and what evidence would justify maintaining the ontology?

## Prepared comparison

Use these fixture results when you need to recover. Design B requires the revised mounting bracket `BRACKET-B`. The current [test plan](files/TP-B-01.pdf) requires mounting inspection and leak test for each completed kit.

| Design | Source | Peak vs. limit | Added mass | Qualifies |
| --- | --- | ---: | ---: | --- |
| A | SIM-A | 112% | 0 kg | No |
| B | SIM-B | 96% | 0.4 kg | Yes |
| C | SIM-C | 94% | 1.1 kg | Yes |

Continue to [Lab 3](../02-03-deploy-agent/deploy-agent.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
