# Workshop 3 · Tech Trek Guided Challenge

## Introduction

Asterion has selected Design B for sourcing. The crew chief now asks, “Which kits need a missing record, and which one has a recorded failure?” A list of required inspections cannot answer that question by itself. You’ll use the event’s OpenAI coding assistant to review a SQL change, apply it in one assigned workspace and show how the answer changes when a late record arrives.

Estimated Time: 8 minutes

This briefing is part of Workshop 3. Allow 10 minutes for the ledger, 32 for one build route, 20 for verification and demonstration, and 5 for the closing recap. Together these activities take 75 minutes.

### Objectives

- Locate the two required checks and explain what would count as proof of completion.
- Choose one build route and confirm access to the assigned starter, ledger and coding assistant.

### Prerequisites

Use your assigned Sandbox and private notes. Bring your Workshop 1 schema or your editable Workshop 2 flow. Direct joiners can use a prepared starter assigned by the facilitator. Basic familiarity with SQL joins helps.

## Task 1: Establish the evidence the crew needs

Read the plan before looking at results. A missing record is visible only when you know what to expect.

1. Open [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf). Find the requirements for each completed kit. Record the mounting inspection and leak test beside the plan ID.
2. Look at the [Workshop 2 evidence](../02-02-validate-evidence/validate-evidence.md) or the prepared plan. Find `BRACKET-B`. Which source would tell you whether a particular kit actually passed the leak test?
3. Write down two possible crew actions. For an absent record, request the result. For a recorded failure, escalate the failure to engineering. A human remains responsible for release.

**Expected result:** You can name both checks and distinguish a missing observation from a failed test.

**If needed:** Ask for the assigned copy of the plan if the PDF is unavailable. Mark any document check you could not perform.

## Task 2: Choose one route and reopen your work

Both routes use the same four kits and the same plan. Follow just one route through the three labs. If you joined directly, use step 4 in place of steps 2 and 3.

| Route | Open | Save for your demonstration |
| --- | --- | --- |
| Lakehouse | SQL Worksheet under your assigned user | A view named `AIEL3_READINESS` and its results |
| AIDP | Your editable Agent Flow in Workbench | A tool named `get_kit_readiness` and a Playground trace |

1. Return to **View Login Info** for the same reservation. Confirm the region, workspace and assigned ledger schema. If continuing, reopen your private `checkpoint.json` and check the learner ID and case `ASTERION-R1`.
2. **Lakehouse route.** Use the [Workshop 1 worksheet steps](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-2-run-the-iceberg-transform). Match your learner schema to `foundation.schema` from `F1`. Preserve `AIEL_PUMP_LAPS`. You’ll create a separate view in your own schema.
3. **AIDP route.** Reopen `foundation.flow_ref` from `F2` using the [Workshop 2 flow instructions](../02-03-deploy-agent/deploy-agent.md). Confirm the correct workspace, active compute and four tools on the Executor. Use **Flow → Development** for edits. Leave the saved deployment and chat endpoint unchanged.
4. **Direct joiners.** Ask for your prepared starter for the chosen route. Check that the worksheet is yours or that the four-tool flow is editable. Use the ledger schema and catalog from your assignment. No earlier checkpoint is required.
5. Open the OpenAI coding assistant supplied for this session. Check that you can start a fresh conversation. Use only the sample column names, examples and query in Lab 2. Keep private links, credentials, checkpoint files and live traces out of the conversation.

**Expected result:** You have an editable workspace, the name of the ledger schema and access to the exercise assistant.

**If needed:** If access to the worksheet or flow is missing, ask the facilitator to restore your own assignment. If the assistant is unavailable, request a prepared SQL suggestion for review and record that substitution.

## Completion check

Tell a partner which route you chose, where the incoming evidence lives and which artifact you will change. Keep the plan and your private notes open.

[Next: Workshop 3 · Lab 1: Inspect the Pre-Release Ledger](../03-01-inspect-prerelease-ledger/inspect-prerelease-ledger.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs.
