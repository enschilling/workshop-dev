# Lab 2 · Build AI Agents with SQL, RAG, and Ontologies in Oracle AI Data Platform

Asterion Racing must choose a fuel-pump design for sourcing after the race telemetry shows overheating. Build an agent that retrieves the lap evidence, compares prepared simulations, and explains what Design B requires. Use the same LiveLabs reservation through Lab 3.

## 1. Reopen your Lab 1 view · 5 minutes

1. Open your existing reservation and find the schema and view you saved in your Lab 1 checkpoint. The view is `AIEL_PUMP_LAPS`. If it is missing, ask the facilitator for the recovery view within your assigned learner scope.
2. In AIDP Workbench, open **Master Catalog**. Find the external catalog assigned in your reservation and confirm you can see the Lab 1 schema and view. Use that catalog and schema for all three SQL tools below.
3. Locate your assigned active AI Compute and the indexed engineering knowledge base supplied by the facilitator.

## 2. Build the Agent Flow · 30 minutes

1. Open **Agents**, click **+**, and create a flow named `Asterion Design Review` in your assigned learner workspace. Select the assigned AI Compute during creation or use **Compute → Attach to AI Compute** on the canvas.
2. Add a **Chat Trigger** and an **Executor Agent**. Connect the trigger to the Executor. In **Configuration**, select the Generative AI region and model listed by the facilitator for your reservation.
3. Paste these instructions into **Agent Instructions**.

   ```text
   You are an engineering evidence assistant for Asterion Racing case ASTERION-R1.
   Use get_pump_lap for recorded telemetry and compare_designs for prepared
   simulation results. Compare peak_pct to 100 percent and choose the lowest
   added mass among qualifying designs. Use get_design_requirements for parts
   and required checks, and search_engineering_docs for report, specification,
   and test-plan evidence. Cite returned source IDs and distinguish measurements,
   simulations, sourcing approval, requirements, and physical results. Report
   missing evidence explicitly. Engineering authorizes release.
   ```

4. Add an **SQL tool** for each query below. Keep **Oracle SQL** selected and set **Catalog and Schema** to your Lab 1 catalog and schema. Under **AI Tool definition**, set the listed parameter types and descriptions. Connect each tool from the circular connector under the Executor’s **Tools** label. Use **Test → Submit** to check each tool separately. [Oracle SQL tool documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)

   **`get_pump_lap`** retrieves observed temperature, operating limit and excess temperature for one lap. Define `case_id` and `car_id` as strings and `lap_no` as an integer.

   ```sql
   SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
   FROM AIEL_PUMP_LAPS
   WHERE case_id = {{case_id}}
     AND car_id = {{car_id}}
     AND lap_no = {{lap_no}}
   ```

   Test with `ASTERION-R1`, `01` and `46`. Keep `01` as text so the leading zero survives. Expect `01 | 46 | 138 | 125 | 13`. This is the first live check that the Lab 1 view is readable from the flow.

   **`compare_designs`** returns prepared simulation results. It takes no parameters.

   ```sql
   SELECT design, peak_pct, added_kg, source_id
   FROM aiel_sims
   ORDER BY design
   ```

   **`get_design_requirements`** returns the part, required check and source plan for one design. Define `design` as a string and use the uppercase design letter.

   ```sql
   SELECT part_id, check_name, plan_id
   FROM aiel_requirements
   WHERE design = {{design}}
   ORDER BY check_name
   ```

5. Add a **RAG tool** named `search_engineering_docs`. Describe it as retrieving Asterion’s engineering report, design specification and physical test plan. Select the assigned knowledge base, keep the query as `{{query}}`, and set the retrieval limit to 3. Use the assigned region and model when the panel requests them. Connect the tool to the Executor and confirm the flow shows four connected tools.

## 3. Trace the requirements and test citations · 15 minutes

**Open and trace the prepared ontology**

1. In the AIDP left navigation, select **Ontologies**. Use **Search** to find the prepared Asterion ontology by the name the facilitator provides.
2. Open the ontology by clicking its name. You can also use **Actions (…) → View** on its row. Use the deployed ontology diagram for the walkthrough. If the diagram is unavailable in your reservation, open the facilitator’s labeled copy of the Asterion graph. [Oracle AI Data Platform Ontologies documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)
3. In the diagram, locate **Design B** (fixture ID `B`). Follow its part relationship to `BRACKET-B`, the revised mounting bracket. Return to Design B and follow its two check relationships to **Mounting inspection** and **Leak test**. The workshop fixture calls these relationship types `requires_part` and `requires_check`.

**Verify against SQL and the test plan**

1. Run `get_design_requirements` with `design=B` or run the requirements query in the [SQL answer key](sql/verify-engineering-evidence.sql). Verify that SQL returns exactly these two rows for B. Each check should agree with a relationship you traced from Design B.

   | Part ID | Required check | Plan ID |
   | --- | --- | --- |
   | `BRACKET-B` | Leak test | `TP-B-01` |
   | `BRACKET-B` | Mounting inspection | `TP-B-01` |

2. In your Agent Flow **Playground**, ask “For Design B, which revised part is required, and which physical checks must every completed kit undergo before engineering release? Give the part ID from SQL and cite the test plan.” Inspect the tool details and the passage returned by `search_engineering_docs`. Confirm that `TP-B-01` requires both a mounting inspection and a leak test for **each completed kit** before human engineering release. Use the SQL rows for the bracket ID and `SPEC-B` for its description as the revised mounting bracket.
3. Flag a missing relationship, an extra check, or a plan ID that disagrees with SQL or the retrieved passage. Record the part, both checks and the plan ID. These are requirements. In Lab 3 you will compare them with recorded outcomes.

**Finish the Agent Flow checks**

1. In **Playground**, ask “What was the measured fuel-pump temperature for car 01 on lap 46, and by how much did it exceed the limit?” Inspect the SQL tool call and verify the lap and temperatures.
2. Ask “Which design should Asterion source under EC-204, and which part and physical checks does each Design B kit require? Cite the simulation and test-plan evidence.” Check that the comparison uses the simulation rows, the part matches the structured requirements, and the response cites `TP-B-01`. If the plan ID is missing, inspect the RAG passages and ask a follow-up naming the plan.

## 4. Compare designs in Deep Insights · 5 minutes

**Open the prepared agent**

1. From the AIDP **Home** page, click **Deep Insights**.
2. Click the name of the prepared Asterion agent provided by the facilitator. Its playground opens.
3. If the playground shows a previous conversation, click **Create session** to start fresh.
4. Select **Thinking** as the response mode. Paste the prompt below in the query field and send it. [Oracle documentation on testing a Deep Insights Agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/test-deep-insights-agent.html)

**Comparison prompt**

```text
Compare Asterion Designs A, B, and C using the prepared simulations
under the same race conditions. For each design, give the simulation ID,
peak fuel-pump temperature as a percentage of the operating limit,
added mass in kilograms, and whether it meets the thermal limit.
A design qualifies when its peak is at or below 100% of the limit.
Which qualifying design adds the least mass? Show the mass difference
between the qualifying designs and cite the simulation IDs behind your answer.
```

**Verify against SQL**

Use your `compare_designs` output from Lab 2 or run the simulation query in the [SQL answer key](sql/verify-engineering-evidence.sql). Match each answer row to SQL by design and `source_id`, then check `peak_pct` and `added_kg`.

| Design | SQL source ID | Peak as % of limit | Added mass | Meets limit |
| --- | --- | ---: | ---: | --- |
| A | `SIM-A` | 112% | 0 kg | No |
| B | `SIM-B` | 96% | 0.4 kg | Yes |
| C | `SIM-C` | 94% | 1.1 kg | Yes |

Check that the agent selects **B**, which adds **0.7 kg less** than C. C has the lower simulated peak, and both qualify. The lowest added mass among qualifying designs decides the comparison. The percentages describe simulated peaks relative to the operating limit. The 138 °C reading came from the observed lap in the telemetry tool. Flag any missing source ID, unit error, or value that disagrees with SQL.

If the live comparison is unavailable or still running when the five-minute segment ends, apply the same checks to the facilitator’s labeled prepared comparison and continue to deployment.

## 5. Deploy the same Agent Flow · 15 minutes

1. Reopen your editable `Asterion Design Review` flow and click **Deploy**. Select the assigned AI Compute and the facilitator’s authorization option. For an AIDP-authorized deployment, select **AIDP** and confirm the **Run as** identity supplied for the reservation. [Oracle agent deployment documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)
2. Wait for deployment. On **Details**, verify **DEPLOYED** and copy the **Chat endpoint URL**. Keep the editable Workbench flow link or assigned flow reference as well.
3. In the facilitator’s authenticated endpoint client, select your Chat endpoint and ask “For Design B, which bracket and physical checks should we plan for, and which document defines the checks?” Verify `BRACKET-B`, both checks, and `TP-B-01`. If the client is unavailable, use the Playground to verify the content and record the endpoint invocation as pending.

## 6. Save your Lab 3 handoff · 5 minutes

Open your reservation’s private checkpoint. Keep the Lab 1 `schema` and `view` plus the existing learner and case scope. Save your Lab 2 `external_catalog`, `flow_ref` and `endpoint` in the Foundation section. Store these references without credentials or signed requests. Reopen your saved flow once to verify it points to the editable project.

Open the **Lab 3 Handoff** page in the workshop menu. Keep your reservation open. In Lab 3 you will use OpenAI to add one missing-result lookup, redeploy this flow and share one kit ID and its missing check. A recorded failure is a separate finding.
