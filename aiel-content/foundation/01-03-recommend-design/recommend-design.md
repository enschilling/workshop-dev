# Workshop 1 · Lab 3: Investigate Engineering Evidence and Recommend a Design

## Introduction

The pump exceeded its limit. What does the engineering report establish, and which design should the team source? Check the evidence behind the Asterion app’s answers, then prepare your view for the agent you’ll build in Workshop 2.

Estimated Time: 35 minutes

### Objectives

- Match the supplied observation to an engineering passage.
- Use Select AI and simulation IDs to justify a sourcing recommendation.
- Verify the revised part and required checks against the current test plan.
- Save your schema and view with a known result for the first AIDP tool test.

### Prerequisites

Keep your [Lab 2 view](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view), worksheet and Asterion app open. Use the assigned Select AI profile, private workspace and prepared checkpoint writer in the same reservation. Bring any recovery notes.

## Task 1: Find the report evidence

Allow eight minutes. A SQL row identifies what the sensor recorded. Compare it with the report so your recommendation distinguishes an observation from a proposed cause.

1. Return to Asterion. Expand **Engineering AI** and open **Semantic & Visual Discovery**. If your menu labels differ, use the assigned task links in **View Login Info** for this search, **Ask Your Data** and **Racing Operations Agents**. Select **Search Foundation engineering evidence**. This limits the search to the engineering documents for this case. Without that selection you may see general cooling designs.
2. In **Semantic search**, enter the following phrase. Leave image matching off.

    ```text
    <copy>Fuel-pump temperature, pressure and flow at lap 46</copy>
    ```

3. Under **Matching engineering passages**, select **ENG-RPT-01**. Cross-check the passage against the [engineering report](../02-02-validate-evidence/files/ENG-RPT-01.pdf).
4. Match the passage to the supplied row. Check **138 °C**, **125 °C**, **3.2 bar** and **74 L/h**. In your private notes, record the report ID and one observation that needs investigation. What additional physical evidence would establish a mechanical cause?
5. Write one sentence the report supports. For example, “On lap 46, the pump on car 01 reached 138 °C against its 125 °C limit, with pressure at 3.2 bar and flow at 74 L/h.” Check whether the report identifies a mechanical cause before making a stronger claim.

**Expected result:** Your note names `ENG-RPT-01` and matches the supplied observation. You can explain why measurements occurring together leave the cause open.

**If needed:** If the search is unavailable or still returns no matching passages, open the [prepared report](../02-02-validate-evidence/files/ENG-RPT-01.pdf). Record that you used the PDF and keep the search check pending.

## Task 2: Compare the simulated designs

Allow 22 minutes. Spend 12 minutes comparing the designs and 10 minutes checking requirements and briefing your partner. The simulation measures the peak as a percentage of the pump limit. An eligible design reaches at most 100%. Of the eligible designs, source the one with the lowest added mass.

### Compare three simulations with Select AI

1. Under **Engineering AI**, open **Ask Your Data**. In **Oracle AI profile**, select the assigned profile for `AIEL_SIMS` and check for **Enabled**. Click the suggested question beginning **Using AIEL_SIMS**. Check that **Question** includes the three designs, peak percentage, added mass and source ID.
2. In **Action**, select **Run SQL** and click **Submit question**. When the response arrives, scroll to **Generated SQL**. Find `AIEL_SIMS`, the comparison to 100 and the ordering by added mass. Here, 100 means **100% of the pump limit**. A value of exactly 100 qualifies. A design at 112% exceeds the limit even if it adds no mass.
3. In **Query results**, look for all three source IDs. If the query removes the over-limit design or returns coolant temperatures, replace the question below the suggestions with this request and submit again.

    ```text
    <copy>Show every row in AIEL_SIMS with design, peak_pct, added_kg and source_id. Use CASE to label peak_pct <= 100 as eligible. Sort eligible designs first, then by added_kg ascending and design. Keep the over-limit row visible.</copy>
    ```

4. Before you look at the reference results, record which designs qualify. Rank those by added mass, calculate the difference and choose a design. Keep the rejected alternative in your notes so you can explain your choice.
5. Compare the rows by **source ID**. The order can differ. If Select AI is unavailable or the revised SQL still differs, run the [reviewed comparison](../01-01-prepare-lakehouse-data/sql-reference.md#verify-the-engineering-evidence) and mark Select AI pending.

    | Source | Peak as % of limit | Added mass | Eligible? |
    | --- | ---: | ---: | --- |
    | SIM-A | 112% | 0 kg | No |
    | SIM-B | 96% | 0.4 kg | Yes |
    | SIM-C | 94% | 1.1 kg | Yes |

6. Open [SPEC-B](../02-02-validate-evidence/files/SPEC-B.pdf). Find the selection rule and `EC-204`. Explain to a partner why A is excluded and why B advances even though C runs cooler. Both B and C qualify, and B adds **0.7 kg less**. Record the three simulation IDs and B’s sourcing approval.

### Inspect the Asterion database agent

7. Open **Engineering AI → Racing Operations Agents**. In **Oracle database agent team**, switch from **Cooling operations** to **Foundation requirements**. Confirm `AIEL_FOUNDATION_TEAM` shows **Enabled**. This is a database agent. You will build a separate AIDP flow in Workshop 2.
8. Click the suggested question about Design B’s revised bracket and physical checks. Verify that **Question** contains the text, then click **Run operations team**. Switching teams clears the question. If the button stays disabled, select the question again and confirm the team is enabled.
9. Below **Response**, find **Registered tool calls**. Locate `AIEL_FOUNDATION_REQUIREMENTS` and read the **Evidence** column. Compare the part with SPEC-B and the checks with [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf).
10. Verify that the revised mounting bracket is `BRACKET-B`. Each completed kit requires **mounting inspection** and **leak test**. These are requirements. Only a recorded result can show that a test passed, and engineering authorizes release.
11. Give a 30-second briefing. What did you observe? Which option do you recommend and why? Which reference authorizes sourcing? What proof would you still need before fitting a kit? Save the recommendation and references in your **sourcing decision** note.

**Expected result:** Your recommendation cites `SIM-A`, `SIM-B` and `SIM-C`. It links Design B’s sourcing approval to `EC-204` in `SPEC-B` and its physical checks to `TP-B-01`. An inspection requirement alone leaves kit readiness unknown.

**If needed:** If the team is unavailable or its trace is missing, use the [requirements query](../01-01-prepare-lakehouse-data/sql-reference.md#check-the-requirements). Mark the live call unverified. If the SQL and the plan disagree, keep both references and ask the facilitator to check their versions before relying on the answer.

## Task 3: Save your Workshop 2 handoff

Allow five minutes. Give your next agent a precise reference and a known answer. The checkpoint stores the owner and view. Your private notes hold the reading, report and recommendation.

1. In SQL Worksheet, replace the previous text with the queries below and select **Run Script**. Expect one owned view and one row for the incident.

    ```sql
    <copy>SELECT USER AS view_owner, view_name
    FROM user_views WHERE view_name = 'AIEL_PUMP_LAPS';

    SELECT car_id, lap_no, pump_temp_c, limit_c, delta_c
    FROM aiel_pump_laps
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

2. Match the returned owner to your assignment. Record the exact owner, `AIEL_PUMP_LAPS` and the result `01 | 46 | 138 | 125 | 13` in your notes. Keep `01` as text. If either query returns an unexpected row count or value, return to [Lab 2](../01-02-validate-lakehouse-data/validate-lakehouse-data.md#task-2-save-your-telemetry-view) before saving.
3. In the private workspace, open `assignment.json`. Compare `learner_id` and `schema` with your assignment and the owner above. Open a terminal in the folder containing that file. Run the prepared command without changing it.

    ```bash
    <copy>python save_f1.py</copy>
    ```

4. Look for **Saved F1**. Open `checkpoint.json` in the same folder. Confirm the learner ID, case `ASTERION-R1`, `F1` in `completed` and the correct `foundation.schema` and `foundation.view`. Keep the location of this file for the next workshop. Never put credentials in it.

**Expected result:** Your checkpoint identifies your own view. You can show the owner’s lap result and explain which documents support the recommendation.

**If needed:** If the assignment is missing, belongs to another person or conflicts with a checkpoint, stop and ask the facilitator to restore your workspace. Keep the verified values in your private notes. Repeat the save after the assignment is corrected.

## Completion check

Explain why B advances for sourcing and name the two checks still required on each completed kit. Point to the simulation rows and the plan that support your answer.

Keep your case, source IDs, recommendation, verified row and checkpoint together. In the next workshop, you will check whether an agent using a separate reader can reproduce your answer.

[Next: Workshop 2 · SQL, RAG, and Ontologies](../02-00-workshop-transition/sql-rag-ontologies.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

- Asterion Racing LiveStack contributors, [Foundation event path and sample app](https://github.com/ley-sylvester/livestack/tree/livestack-dev/ailakehouse-racing).
- AI Experience Live workshop team and Oracle LiveLabs.
