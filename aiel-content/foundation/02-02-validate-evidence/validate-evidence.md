# Workshop 2 · Lab 2: Validate Engineering Evidence

## Introduction

The crew chief hears “Design B is approved” and asks whether a finished kit can go on the car. Check the agent’s answer one claim at a time. You will inspect the calls it made, follow the required checks in an ontology, and compare an independent Deep Insights answer with your SQL results.

Estimated Time: 25 minutes

### Objectives

- Match Playground answers to the lap, simulation rows, part ID and engineering passages.
- Follow Design B to its bracket and two checks in the prepared requirements ontology.
- Verify whether Deep Insights applied the thermal limit before comparing mass.

### Prerequisites

Complete [Lab 1](../02-01-build-agent-flow/build-agent-flow.md). Have the editable four-tool flow, SQL outputs and plan passage ready. Locate the prepared requirements ontology and the assigned Deep Insights agent for simulations in your reservation instructions.

## Task 1: Verify both answers in Playground

Allow ten minutes. You tested each node separately. Now check whether the executor chooses the right tools when you ask an engineering question.

1. In the assigned workspace, select **Agents → Asterion_Design_Review → Flow → Playground**. Wait for the test deployment to finish. Click **Create New Session**, change the session type from **A2A** to **Chat** if necessary and click **Create**. Look for **Ask a question**. Use this session for the connected questions below.
2. Enter this prompt and click **Send**.

    ```text
    <copy>For case ASTERION-R1, car 01, lap 46, what temperature did the fuel pump
    reach, what was the operating limit, and by how much did it exceed that
    limit? Give the units. What else does the engineering report establish?</copy>
    ```

3. In **Test details**, select **Show traces**. Expand the task for this message, then `get_pump_lap`. Compare the inputs with `ASTERION-R1`, text `01` and integer `46`. Match the output to the owner and reader rows from Lab 1. To confirm the catalog and schema, use the SQL node’s **Parameters** in **Development** if they are missing from the trace.
4. Look for `search_engineering_docs`. Compare the cited passage with [ENG-RPT-01](files/ENG-RPT-01.pdf). The pump reached 138 °C against 125 °C. The report also records pressure and flow. Mark any claimed mechanical cause that lacks supporting evidence. If the agent skipped the report, ask it to retrieve `ENG-RPT-01` and show the source.
5. Return to **Ask a question** and send this second prompt.

    ```text
    <copy>Which design should Asterion source under EC-204? Compare all three
    simulations, identify the revised bracket, and state which checks each
    completed Design B kit requires. Cite the simulation IDs, specification
    and test plan. Does this evidence show that a kit passed?</copy>
    ```

6. Expand the second task in **Show traces**. Use the table to check each claim against the tool output. Open the linked PDFs to compare the wording with the retrieved passages.

    | Tool | What to check |
    | --- | --- |
    | `compare_designs` | `SIM-A` exceeds the limit at 112%. `SIM-B` and `SIM-C` qualify at 96% and 94%. B adds 0.4 kg and C adds 1.1 kg. |
    | `get_design_requirements` | Two rows for `B` share `BRACKET-B` and `TP-B-01`. One names mounting inspection and one names leak test. |
    | `search_engineering_docs` | [SPEC-B](files/SPEC-B.pdf) describes the revised bracket and sourcing decision under `EC-204`. [TP-B-01](files/TP-B-01.pdf) applies both checks to **each completed kit** before engineering release. |

7. Record one sentence for sourcing and one for release. For each, include the source that supports it. If the answer says a kit passed, locate its kit ID and inspection record in the tool results. What should the agent say if neither is present?

**Expected result:** The measured excess is 13 °C. Design B is 0.7 kg lighter than the other qualifying design. Sourcing approval and a list of required inspections leave a particular kit’s status unknown.

**If needed:** If a call is absent, check the tool name, description and connection in **Development**. Retest the individual node using [Lab 1](../02-01-build-agent-flow/build-agent-flow.md), then return to **Playground** and send the same prompt. If a PDF is your only source, mark the document retrieval check pending.

## Task 2: Trace the prepared ontology

Allow six minutes. An [ontology](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html) names business concepts and the relationships between them. A SQL query gives you two rows for B. The diagram lets you ask which part and which inspections the design requires.

1. Keep the flow available in its tab or save its Workbench address privately. In the left navigation under **Workspace**, select **Ontologies**. Use **Search** to locate the assigned **requirements** ontology. Select its name or **Actions (…) → View**.
2. Open the deployed diagram. Locate **Design B**, identified by `B`. Follow its part relationship to `BRACKET-B`. Compare the ID with both SQL rows and the description with [SPEC-B](files/SPEC-B.pdf).
3. Return to **Design B** and follow its check relationships to **Mounting inspection** and **Leak test**. For each relationship, identify the matching SQL row and confirm its plan ID against [TP-B-01](files/TP-B-01.pdf).
4. In your notes, draw the three connections from B. Label one “requires part” and the other two “requires check.” Ask a partner which additional record would support the statement “This kit passed its leak test.”

**Expected result:** Your diagram contains one part and two required checks. You can explain why a requirement applies to a design while a result belongs to an inspected kit.

**If needed:** If you see only design metrics, verify the ontology name. If relationships are missing or differ from SQL, record the discrepancy and ask the facilitator to check the deployed version. If **Enriched Data** is unavailable, open **Asterion → Serve AI → Design relationships**. Select **B**, match the part and each check to the tool rows, then select **A**. Notice that absent requirements for A tell you nothing about completed inspections. Record **Local relationship exercise** and leave the Workbench ontology check pending. The [prepared comparison](#prepared-comparison) is also available.

## Task 3: Compare designs in Deep Insights

Allow seven minutes. The event provides a separate [Deep Insights agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent.html) that uses a simulation ontology. You can check how well it applies the decision rule by comparing its answer with the same SQL rows you used in Playground.

1. In Workbench, select **Workspace → Deep Insights**. Open the assigned simulation agent by name. Check that the selected ontology matches the deployed **simulation** ontology in your reservation instructions. Leave its settings unchanged.
2. Open the agent’s playground. Choose **Create session** if a previous conversation appears. Select **Thinking** for a question that requires both filtering and comparison.
3. Predict the winner from the SQL rows before you send this prompt.

    ```text
    <copy>Compare Asterion designs A, B and C using the prepared simulations.
    For each, give its simulation ID, peak as a percentage of the operating
    limit, added mass in kg and whether it meets the limit of 100 percent.
    Which qualifying design adds the least mass? Show the mass difference
    between the qualifying designs and cite the IDs behind your answer.</copy>
    ```

4. Check the source, units and values for **each** design against your `compare_designs` rows. If the answer selects A, identify which filter was missed. If it selects C, identify which measure it minimized. Write the subtraction that explains the difference.
5. Record whether both agents used the correct reasoning. If you had to clarify the prompt, keep the first answer and the correction separate in your notes.

**Expected result:** Both qualifying designs stay within the limit. B adds `1.1 − 0.4 = 0.7 kg` less than C. You can defend or correct the Deep Insights answer with the SQL evidence.

**If needed:** If the simulation agent, its ontology or the requested mode is unavailable, ask the facilitator to confirm the assignment. In **Asterion → Serve AI → Design relationships**, read **Simulation comparison**. Apply the same 100% threshold and break ties by added mass. Use the reference below to check your reasoning. Record **Local comparison** and leave the Deep Insights result pending.

### Prepared comparison

Use this reference to recover a missing comparison. Label any result taken from this table as prepared. The required part is `BRACKET-B`. Each completed kit needs mounting inspection and leak test under [TP-B-01](files/TP-B-01.pdf).

| Design | Source | Peak vs. limit | Added mass | Qualifies |
| --- | --- | ---: | ---: | --- |
| A | SIM-A | 112% | 0 kg | No |
| B | SIM-B | 96% | 0.4 kg | Yes |
| C | SIM-C | 94% | 1.1 kg | Yes |

## Task 4: Evaluate a use case from your organization

Allow two minutes. A maintained ontology is useful when it helps someone make a verifiable decision.

1. Choose a recurring question in your organization. Name the owner of each definition, one relationship and the source you would use to verify its answer.
2. Decide how to count use. For example, count distinct ontology objects by workspace, keep snapshots in each object’s history and record how many supported a production decision in the past month.
3. Choose a measure such as time to a verified answer or the number of corrections. Compare revisions using the same questions, data and agent settings. [Deep Insights answer evaluation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent-answer-evaluation.html) can help you reuse questions and expected answers.

**Expected result:** You can name one business decision and an observable way to judge whether the ontology helps.

**If needed:** Use Asterion’s sourcing decision as your example. Ask how quickly an engineer could verify the simulation IDs and both required checks.

## Completion check

Point to the lap trace, the three simulations, the two requirements and the plan passage. Mark the checks you observed live and any that used prepared evidence. Resolve missing or incorrect Playground results with your facilitator before deploying your flow.

[Next: Workshop 2 · Lab 3: Deploy and Reopen the Agent](../02-03-deploy-agent/deploy-agent.md)

## Acknowledgements

AI Experience Live workshop team and Oracle LiveLabs. The Asterion engineering documents and simulation data provide the reference answers.
