# Workshop 2 Lab 3: Deploy and Reopen the Agent

## Introduction

Deploy the flow you tested. Reopen the same editable flow from your saved link and use the endpoint saved in your private workspace to ask for the Design B checks.

Estimated Time: 15 minutes

### Objectives

- Deploy the Agent Flow using the assigned compute and authorization.
- Reopen the editable flow and invoke its endpoint from saved values.
- Keep the working flow and endpoint available for Tech Trek.

### Prerequisites

Complete the Playground checks in Lab 2. Have the assigned AI Compute, deployment authorization, and provisioned Python workspace with your OCI profile.

## Task 1: Deploy and save your flow

1. In the assigned Workbench workspace, click **Agents**. Find `Asterion_Design_Review` in the list and click its name. On the flow page, click **Deploy** in the upper right.
2. In **Deploy Agent**, open the active **AI Compute** list and select the compute you verified in Lab 1. Select **AIDP** for authentication and select your assigned **Run as** identity. Click **Deploy** in the dialog.
3. On the flow page, click **Details**. Wait for **Status** to show **DEPLOYED** and confirm the deployed compute is active. Copy the **Chat endpoint URL** from **Details**, then copy the browser address of the editable Workbench flow.

    ![Details tab highlighted next to Flow on the Workbench agent page](images/aidp-flow-details-tab.png)

4. Save the editable link alongside the catalog, schema and view in your reservation's private workspace. Save the endpoint in a local `checkpoint.json` there, using an `endpoint` field inside a `foundation` object. Reuse your existing private file if supplied. Keep credentials in the assigned OCI profile.

## Task 2: Verify the saved flow and endpoint

1. Close the flow tab and open the editable Workbench link from your private notes. Click **Flow** and check the Executor's **Tools (4)** badge. Click **Details** and confirm the **Chat endpoint URL** matches the value saved in your private JSON file.
2. In the provisioned Python workspace, use the endpoint test client. If you need the script, download and extract the [AIDP client files](files/aidp-test-client.zip). From the folder containing `invoke_checkpoint.py`, run the command below with your private file path and assigned OCI profile. If the facilitator assigned API-key authentication, add `--auth api_key` to the command.

    ```bash
    <copy>python invoke_checkpoint.py "/path/to/private/checkpoint.json" --profile YOUR_ASSIGNED_PROFILE</copy>
    ```

3. Check for a successful authenticated response. It should name `BRACKET-B`, mounting inspection and leak test, and cite `TP-B-01`. If a call fails, record the HTTP status or request ID and check with the facilitator. If you use a supplied recovery flow, verify its editable link and endpoint and record the recovery.

## Task 3: Check your work

Confirm that the agent uses your saved Lakehouse view for the observed lap and can cite the evidence for Design B and its required checks. Keep the same reservation, editable flow link and callable endpoint for Tech Trek.

After Tech Trek, continue to the [end-of-day recap](../99-end-of-day-recap/end-of-day-recap.md).

## Acknowledgements

- The Workbench deployment sequence adapts the WMS 12046 Construction Engineering workshop, Oracle LiveLabs.
