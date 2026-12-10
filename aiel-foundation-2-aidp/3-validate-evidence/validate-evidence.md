# Lab 3: Validate Engineering Evidence

## Introduction

Trace the requirements for Design B, inspect the Agent Flow’s tool results and verify the prepared Deep Insights comparison against the SQL data.

Estimated Time: 20 minutes

### Objectives

- Trace Design B to BRACKET-B, mounting inspection and leak test.
- Confirm both required checks against the requirements SQL and TP-B-01.
- Compare the Deep Insights answer with the A/B/C simulation rows.

### Prerequisites

- The four-tool Agent Flow built in Lab 2.
- The facilitator’s prepared ontology and Deep Insights agent, or their labeled prepared fallback.

## Task 1: Trace the ontology and verify it against SQL and the test plan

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

2. In your Agent Flow **Playground**, ask “For Design B, which revised part is required, and which physical checks must every completed kit undergo before engineering release? Give the part ID from SQL and cite the test plan.” Inspect the tool details and the passage returned by `search_engineering_docs`. Confirm that `TP-B-01` requires both a mounting inspection and a leak test for **each completed kit** before human engineering release. Use the SQL rows for the bracket ID and `SPEC-B` for its description as the revised mounting bracket.
3. Flag a missing relationship, an extra check, or a plan ID that disagrees with SQL or the retrieved passage. Record the part, both checks and the plan ID. These are requirements. In the next Foundation session you will compare them with recorded outcomes.

## Task 2: Validate the Agent Flow in Playground

1. In **Playground**, ask “What was the measured fuel-pump temperature for car 01 on lap 46, and by how much did it exceed the limit?” Inspect the SQL tool call and verify the lap and temperatures.
2. Ask “Which design should Asterion source under EC-204, and which part and physical checks does each Design B kit require? Cite the simulation and test-plan evidence.” Check that the comparison uses the simulation rows, the part matches the structured requirements, and the response cites `TP-B-01`. If the plan ID is missing, inspect the RAG passages and ask a follow-up naming the plan.

## Task 3: Check the Deep Insights comparison

### Open the prepared agent

1. From the AIDP **Home** page, click **Deep Insights**.
2. Click the name of the prepared Asterion agent provided by the facilitator. Its playground opens.
3. If the playground shows a previous conversation, click **Create session** to start fresh.
4. Select **Thinking** as the response mode. Paste the prompt below in the query field and send it. [Oracle documentation on testing a Deep Insights Agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/test-deep-insights-agent.html)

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

Use your `compare_designs` output from Lab 2 or run the simulation query in the [SQL answer key](../sql/verify-engineering-evidence.sql). Match each answer row to SQL by design and `source_id`, then check `peak_pct` and `added_kg`.

| Design | SQL source ID | Peak as % of limit | Added mass | Meets limit |
| --- | --- | ---: | ---: | --- |
| A | `SIM-A` | 112% | 0 kg | No |
| B | `SIM-B` | 96% | 0.4 kg | Yes |
| C | `SIM-C` | 94% | 1.1 kg | Yes |

Check that the agent selects **B**, which adds **0.7 kg less** than C. C has the lower simulated peak, and both qualify. The lowest added mass among qualifying designs decides the comparison. The percentages describe simulated peaks relative to the operating limit. The 138 °C reading came from the observed lap in the telemetry tool. Flag any missing source ID, unit error, or value that disagrees with SQL.

If the live comparison is unavailable or still running when the five-minute segment ends, apply the same checks to the facilitator’s labeled prepared comparison and continue to deployment.

## Verify your results

Record BRACKET-B, both checks and TP-B-01. Confirm B and C meet the simulated limit and B adds 0.7 kg less than C.

## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
