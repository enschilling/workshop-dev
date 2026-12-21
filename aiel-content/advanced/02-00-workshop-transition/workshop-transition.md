# Workshop 2 — Optimize AI Inference Cost and Performance with LiteLLM on OCI

## Introduction

Use the same Sandbox and Asterion app you built in Workshop 1. The agent journey used a fixed, tool-capable route. In this workshop, you will use the app's **Model routing** view to compare text routing policies while keeping the vision group, tool route, and managed evidence paths fixed.

Estimated Time: 2 minutes, included in the 15 minutes for Workshop 2 Lab 1.

### Objectives

- Confirm the saved review and gateway are ready for the routing comparison.

### Prerequisites

Your app URL, saved review link, Agent tools trace and LiteLLM UI from Workshop 1.

## Task 1: Check your handoff

Open the review and locate the deployment ID in **Execution trace**. Keep the Agent tools trace from Workshop 1. If your app is unavailable, use its saved Container Instance OCID and Launch configuration to recover that instance with the facilitator.

If the review link is missing, return to [Workshop 1 Lab 3](../01-03-save-asterion-review/save-asterion-review.md).

## Check your work

Your review opens and you can find the original tool deployment in LiteLLM Logs.

Start [Lab 1](../02-01-open-routing-app/open-routing-app.md).

## Acknowledgements

This transition connects the WMS 12118 agent journey and WMS 12107 routing exercises.
