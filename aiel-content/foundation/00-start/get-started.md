# Get Started with Your Sandbox

## Introduction

Stay in the same reservation for all three workshops. Your AIDP agent will use its SQL tool to read the view you create in your own Lakehouse schema.

Estimated Time: 3 minutes

### Objectives

- Locate the assigned app, schema, Workbench workspace and private checkpoint.
- Prepare a record of the evidence you will collect.

### Prerequisites

Bring the event reservation and sign-in instructions from your facilitator. Read the [day’s agenda](../00-overview/overview.md).

## Task 1: Open the assigned Sandbox

Collect the resource names now so that you can distinguish your assignment from similar names in the console.

1. Sign in to LiveLabs using your reservation. Select **View Login Info**. If you need help, follow the [LiveLabs sign-in guide](https://livelabs.oracle.com/cdn/common/labs/cloud-login/cloud-login-livelabs2.md). Keep the guide and reservation in separate tabs.
2. Find **Asterion Racing** and select **Open Link**. The hosted app opens on **Engineering Operations**. Check for **Fuel-pump investigation** and the case line **ASTERION-R1 / Car 01 / Lap 46**. Leave this tab open for Workshop 1.

    ![Asterion Racing Engineering Operations landing panel with the Fuel-pump investigation case line](images/asterion-engineering-operations.png)

3. Return to **View Login Info**. Match your assigned region and compartment to the facilitator's instructions. Locate the Lakehouse database name, assigned database user, learner schema and AIDP Workbench workspace. Find the external catalog name and AI profile names in the reservation or the facilitator's instructions.
4. Open the assigned private Python workspace. Locate `handoff.py` and your learner ID. Record the private location for `checkpoint.json`. The first save happens in Workshop 1. If the file already exists, confirm the learner ID with the facilitator before writing to it.

**Expected result:** You can switch between your own Asterion app, reservation and private workspace. You know where to find your assignments when you need them.

**If needed:** Allow the reservation link to open a new tab and retry. If your facilitator assigned the self-contained edition, open the prepared private workspace address and check for **Lakehouse connected** and **Operations Dashboard**. Your facilitator can use the [Foundation app ZIP](files/Asterion-Foundation-App.zip) to restore that edition. If a resource or identity differs, confirm your seat with the facilitator. Keep passwords, private workspace addresses and checkpoint contents private.

## Task 2: Prepare an evidence record

Use the same notes across the three workshops so you can trace each decision back to the source you actually inspected.

1. In your private notes, make three headings for the **observed lap**, **sourcing decision** and **kit readiness**. Leave room under each for the source, the result and any question left open.
2. Record case `ASTERION-R1`, car `01` and lap `46`. Preserve the leading zero. Foundation adds eight synthetic laps to exercise the Iceberg transformation. Use the supplied lap observation for the incident.
3. Under **kit readiness**, write “What does the plan require, and what did the crew record?” In Workshop 2, look for the [agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html) that read your exact Lakehouse view and retrieve the engineering plan. You’ll compare the results with an ontology and Deep Insights. In Workshop 3, use the plan to predict which inspection records should exist.

**Expected result:** You can explain why a test plan gives you the checks to look for and why you need a separate result for each completed kit.

**If needed:** If you join later in the day, open the relevant [Workshop 2 transition](../02-00-workshop-transition/sql-rag-ontologies.md) or [Tech Trek transition](../03-00-workshop-transition/tech-trek.md) with the facilitator. Record any prepared work you use.

## Completion check

Find your schema and checkpoint location again without switching reservations. Keep your evidence notes available for the finished-agent demonstration.

[Next: Workshop 1 · Prepare and Explore Data with SQL and AI](../01-00-workshop-transition/prepare-and-explore.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team, Oracle LiveLabs and the Asterion Racing LiveStack contributors. See also [Oracle AI Experience in Europe](https://www.oracle.com/europe/artificial-intelligence/ai-experience/).
