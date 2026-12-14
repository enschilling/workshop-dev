# Lab 3: Deploy the Agent and Save the Handoff

## Introduction

Deploy the flow you tested and preserve the editable project plus the deployed Chat endpoint for the next Foundation session.

Estimated Time: 20 minutes

### Objectives

- Deploy the existing flow using the assigned authorization and compute.
- Check the deployed agent’s response using the authenticated client.
- Save the catalog, editable flow and endpoint in your reservation checkpoint.

### Prerequisites

- The validated Agent Flow from Lab 2 of this workshop.
- Assigned AI Compute, deployment authorization and the event endpoint test client.
- The private checkpoint location assigned with your reservation.

## Task 1: Deploy and verify the Agent Flow

1. In the Workbench navigation under **Workspace**, click **Agents**, then click `Asterion_Design_Review`. Click **Deploy** to open **Deploy Agent**. Open **Active AI compute** and click the compute assigned to your reservation. Select **AIDP**. Under **Run as**, select the identity assigned by the facilitator. The rehearsal used `asterion_compute` and **Yourself**. Click **Deploy** in the dialog. [Oracle agent deployment documentation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)
2. Wait for the deployment success notification. Click the flow's **Details** tab. Confirm **Status** is **DEPLOYED**, **Deployed AI Compute** shows the assigned compute as active, and **Agent flow authentication & authorization** shows **AIDP**. Copy **Chat endpoint URL**. Keep the editable Workbench flow link or assigned flow reference as well.
3. In the facilitator’s OCI-authenticated endpoint client, select your Chat endpoint and ask “For Design B, which bracket and physical checks should we plan for, and which document defines the checks?” Verify `BRACKET-B`, both checks, and `TP-B-01`. If the client is unavailable, use Playground to verify the content and record the endpoint invocation as pending. [Oracle instructions for invoking a deployed agent](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/invoke-deployed-agent.html)

## Task 2: Save the handoff for the next Foundation session

1. Open your reservation’s private checkpoint. If you started fresh, initialize it with your assigned learner ID, case `ASTERION-R1`, and the `schema` and `view` you verified in Lab 1. If you already have a checkpoint from Foundation Session 1, preserve its matching learner, case, schema and view. Save your `external_catalog`, `flow_ref` and `endpoint` in the Foundation section. Store these references without credentials or signed requests. Reopen your saved flow to verify it points to the editable project.
2. Open **Workshop Recap** in the menu. If you are attending Foundation Session 3, keep your reservation open, review the [next-session handoff](../lab-3-handoff.md), and follow the room and time announced by the facilitator.

## Verify your results

Confirm your saved editable link opens the flow you deployed. Keep the original Lakehouse schema and view alongside the new catalog, flow reference and endpoint.

## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
