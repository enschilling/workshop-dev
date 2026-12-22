# Workshop 2 · Model Routing

## Introduction

Your engineering team can explain a sourcing choice. Would you send a simple mass lookup to the same model as a complex engineering recommendation? In **Optimize AI Inference Cost and Performance with LiteLLM on OCI**, you'll compare routing policies while keeping the app, questions and evidence fixed. Use browser controls throughout this workshop. Read the snippets alongside the app without editing or running code.

Estimated Time: 2 minutes

> **Screenshot guide.** These Asterion screenshots come from a local rehearsal with simulated responses. Use your own session to verify the results.

### Objectives

- Confirm the saved review and trace needed to compare deployments.
- Identify the one policy that will change and the two capability-specific routes that stay fixed.
- Predict which specialist can benefit from a less expensive text model.

### Prerequisites

Your learner-specific Asterion tab, review link, Agent tools trace and assigned LiteLLM UI. If joining here, request the facilitator's prepared session for your own identity, with the Review stage available, a saved decision and a tested tool trace. The optional personal lab is outside the event path.

## Task 1: Check the handoff

You need a working review and its original model identity so you can recognize a routing change later.

1. In your original **Agent journey** tab, open **Review** and choose **Reopen live review**. In **Evidence**, check B and `TP-B-01`. Keep the private **Review link**.
2. Locate the two **Gateway call ID** values from your Agent tools run. In **LiteLLM UI** → **Logs**, match them to the tool-capable deployment. Leave Logs open beside Asterion.
3. Confirm the **Model routing** link is visible in the app header. You will change the text route. Vision and tool requests keep their dedicated groups.

   ![The completed review has a Model routing link in the upper-right corner.](images/stage-review.png)

4. Open **Engineering team**. Confirm all three specialists are active. If joining here, [activate the three cards in order](../01-03-save-asterion-review/save-asterion-review.md) before continuing. Select **Close team**. In the routing experiment, Race reads a chart, Design evaluates sourcing and Manufacturing checks the added mass before reading the plan. Decide which answer you would check most carefully after a model change.

**Expected result:** You can recover the selected design and identify its tool deployment, with the routing view available in the original tab.

**If needed:** A saved review link alone may open a separate tab without the journey's progress. Return to the original tab or [recover the review](../01-03-save-asterion-review/save-asterion-review.md). For a lost session, ask the facilitator for a prepared entry and note that substitution.

## Completion check

Name the two routes you will leave unchanged. Keep your app tab and LiteLLM Logs open for the baseline.

[Next: Workshop 2 · Lab 1: Open Asterion and Measure the Baseline](../02-01-open-routing-app/open-routing-app.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

This transition connects the WMS 12118 agent journey and WMS 12107 routing exercises.
