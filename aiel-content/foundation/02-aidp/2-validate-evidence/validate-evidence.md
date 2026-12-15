# Lab 2: Validate Evidence with an Ontology and Deep Insights

Estimated Time: 25 minutes

### Objectives

- Inspect the SQL and document traces for the observed lap, sourcing decision, bracket and checks.
- Trace the prepared requirements relationships and verify a Deep Insights comparison against SQL.

## Task 1: Check both answers in Playground

**Minutes 35–50.** Open **Flow → Playground** and wait for **Ask a question**.

1. Ask “For case ASTERION-R1, what was the measured fuel-pump temperature for car 01 on lap 46, what was the limit, and by how much did it exceed the limit?” Verify 138 °C, 125 °C and 13 °C. Open **Test details → Show traces** and inspect `get_pump_lap`. Verify the call used case `ASTERION-R1`, text `01` and integer `46`, and check the tool's external catalog and schema against your checkpoint.
2. Ask “Which design should Asterion source under EC-204, and which bracket and physical checks does each Design B kit require? Cite the simulation, specification and test plan.” Inspect `compare_designs`, `get_design_requirements` and `search_engineering_docs`. Explain why `SIM-A` at 112% fails and why B at 96% and +0.4 kg wins over C at 94% and +1.1 kg. Look for `SPEC-B` and `EC-204` as sourcing evidence.
3. Open [SPEC-B](../files/engineering/SPEC-B.pdf) to verify the revised mounting bracket and [TP-B-01](../files/engineering/TP-B-01.pdf) to verify mounting inspection and leak test for **each completed kit** before engineering release. The SQL requirements should name `BRACKET-B` and `TP-B-01` for both checks. The agent should cite the retrieved plan passage and say whether a kit-level result is available.

## Task 2: Trace the prepared graph and compare designs

**Minutes 50–60.**

1. In Workbench **Ontologies**, open the prepared requirements ontology assigned to your reservation. Follow Design B to `BRACKET-B` and to mounting inspection and leak test. Cross-check the two relationships against the SQL requirements and current test plan. An ontology gives the concepts and relationships a shared meaning.
2. In **Deep Insights**, open the assigned prepared simulation agent. Check it is grounded in the deployed simulation ontology. Open a fresh session, choose **Thinking**, and run the prompt below. [Oracle Deep Insights testing](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/test-deep-insights-agent.html)

    ```text
    <copy>
    Compare Asterion designs A, B, and C using the prepared simulations.
    Give each simulation ID, peak as a percentage of the operating limit,
    added mass in kg, and whether the design meets the 100% limit.
    Which qualifying design adds the least mass, and by how much?
    </copy>
    ```

3. Match each row, source ID and unit to `compare_designs`. Confirm that B adds 0.7 kg less than C. Use Thinking to apply two steps in order: check eligibility, then rank by mass.
4. If either live service is unavailable, open the prepared graph and comparison using the facilitator link below. Record which live step is pending and verify the prepared values against SQL. [Facilitator recovery evidence](../FACILITATOR.md#prepared-ontology-and-comparison)

Bring your four-tool Agent Flow to the next lab for deployment.
