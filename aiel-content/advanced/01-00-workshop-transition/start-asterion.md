# Workshop 1 · RAG to Agents and Agent Memory

## Introduction

Asterion Racing has one week to recommend a replacement fuel-pump design. The lightest part could still run too hot. How would you show another engineer that your choice meets the team's rule? You'll connect a Python agent to private evidence, inspect a tool call and test what a fresh conversation remembers. Then you'll activate three specialists and follow a single investigation from the failure report to the inspection plan.

**Take the app home.** You can [download the complete Asterion sample app ZIP](../01-02-build-asterion/files/asterion-launch.zip) with the Python source, browser UI and sample dataset. The [optional personal deployment lab](../01-04-personal-deployment/personal-deployment.md) walks through prerequisites in your own tenancy and laptop setup after the event. The classroom app is already deployed.

Estimated Time: 5 minutes

> **Screenshot guide.** These Asterion screenshots come from a local rehearsal with simulated responses. Use your own session to verify the results.

### Objectives

- Distinguish a sourcing decision from a release decision.
- Assign each question to a specialist and identify the evidence needed for the next handoff.

### Prerequisites

Complete the [Sandbox access check](../00-start/get-started.md). Have the assigned Asterion app link, facilitator's finished example and the OCI Console open in separate tabs. You should be comfortable reading short Python examples. Most activities use browser controls.

## Task 1: Start with the finished review

A design recommendation and permission to race are different decisions. Preview the result now so you know which questions to ask as you build.

1. In your reservation, open the **Finished reference app** using its prepared review link. If the instructor is sharing the finished app, follow the demonstration on their screen.
2. In **Saved review**, select **Reopen live review**. Read the question in **Try this request** and the answer under **Asterion Copilot**.
3. Select **Evidence**. In **Engineering review**, locate **Selection**, **Graph path**, **Current plan** and **Checks**. Which field would you expect to change if engineering published a new test plan?

   ![The reference review shows the selection, graph path, current plan and required checks.](images/stage-review.png)

4. Select **Execution trace**. Find the call that produced the response. The trace tells you which deployment served the request. The evidence tells you which engineering records informed the answer.
5. Assign each part of the review to a specialist. The **Race Engineer** explains what happened on the lap. The **Design Engineer** checks simulation results against the sourcing rule. The **Manufacturing Engineer** follows the selected part to its current test plan. Which agent has evidence about a specific completed kit?
6. Switch to your own Asterion tab. Leave that tab open for Workshops 1 and 2. The browser tracks your progress separately from the saved review.

**Expected result:** You can point to a design and a list of required inspections. The presence of a checklist alone does not establish that any inspection passed.

**If needed:** If the finished review is unavailable, use the facilitator's screen. Keep your own link for your work. A private link from a different participant will not give you their review.

## Completion check

Explain to a partner which evidence you would need to choose a design and which additional evidence you would want before approving its use.

[Next: Workshop 1 · Lab 1: Explore Asterion and Verify the Evidence](../01-01-verify-enterprise-evidence/verify-enterprise-evidence.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Oracle LiveLabs and the AI Experience Live workshop team. The Asterion journey draws on WMS 12118 Zero to Hero Chat and WMS 12107.
