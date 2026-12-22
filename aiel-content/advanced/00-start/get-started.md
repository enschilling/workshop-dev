# Get Started with Your Sandbox

## Introduction

Use one reservation for all three workshops. The engineering team uses your saved decision. The routing profile and review stay in the private workspace. Codex explores a separate copy of the source with sample records in Cloud Shell.

Estimated Time: 3 minutes

### Objectives

- Open the assigned Console and application in separate tabs.
- Locate the resources you'll need when the workshops change.

### Prerequisites

Use the event reservation link and sign-in details from your facilitator. Keep the Sandbox separate from personal cloud sessions.

## Task 1: Check access and region

The Console region determines which project, data and connector you can see.

1. Open your LiveLabs reservation. Select **View Login Info** and follow the [Sandbox sign-in guide](https://livelabs.oracle.com/cdn/common/labs/cloud-login/cloud-login-livelabs2.md) in a private browser window.
2. In the Console header, compare the region with the reservation. Select the assigned region if necessary. Record the compartment name in your private notes.
3. Return to the reservation tab. Locate the evidence bucket, Generative AI project, unstructured store and data sync connector. The separate enriched structured store answers questions about simulation rows.

**Expected result:** Your Console region and assigned resource list agree.

**If needed:** If another tenancy is open, close that private session and sign in from the reservation again. Ask the facilitator to check provisioning if a resource is absent.

## Task 2: Set up the workspace

The app holds the active journey in the browser. Keep that tab open when you check a source or a trace.

1. Open **Asterion** and **LiteLLM UI** in separate tabs. Look for **Agent journey** in the app and **Logs** in LiteLLM. Leave the first experiment for Lab 2. If your seat has no read-only LiteLLM UI, follow the facilitator’s filtered **Logs** view for your requests whenever a lab asks you to check a trace. Never use an operator login.
2. Locate **Tech Trek workspace** and **Tech Trek preview**. The preview starts in Workshop 3. Check that you received a private trial redemption code or link for Workshop 3. Keep it private. Redeem it in your browser during Workshop 3. You’ll download a clean [Tech Trek starter](../03-01-review-baseline/files/tech-trek.zip) then. Use the same download if you need a fresh copy.
3. In the Console header, select the terminal icon for **Developer tools**, then **Cloud Shell**. Wait for a prompt. Check the **Network** selector for **Public** or an available **Public network** option. Keep the shell for Workshop 1. If public access is unavailable, alert your facilitator before Workshop 3.

   ![Open Developer tools beside the region selector and choose Cloud Shell.](images/oci-open-cloud-shell.gif)

   The examples use Phoenix. Keep the region and compartment assigned to your reservation. Gray blocks hide private values and orange outlines mark the controls to use.
4. If you are joining just the challenge, ask for your own **Prepared review** and verified route profile and go to [Workshop 3](../03-00-tech-trek/tech-trek.md). Otherwise continue below.

**Expected result:** You have the reservation, Console, app and LiteLLM tabs. The live app has no simulated-response banner.

**If needed:** For a sign-in loop reopen the resource from the same authenticated window. Report only the resource label and error to your facilitator. Keep private links and login details off shared screens.

## Completion check

You can find the assigned region, app and gateway logs without leaving your reservation.

[Next: Workshop 1 · RAG to Agents and Agent Memory](../01-00-workshop-transition/start-asterion.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Oracle LiveLabs Sandbox and AI Experience Live delivery teams.
