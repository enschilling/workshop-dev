# Workshop 2 Lab 3: Deploy and Reopen the Agent

## Introduction

Deploy the flow you tested. Reopen the same editable flow from your saved link and use the endpoint saved in your private workspace to ask for the Design B checks.

Estimated Time: 15 minutes

### Objectives

- Deploy the Agent Flow using the assigned compute and authorization.
- Reopen the editable flow and invoke its endpoint from saved values.
- Keep the working flow and endpoint available for Tech Trek.

### Prerequisites

Complete the Playground checks in Lab 2. Have the assigned AI Compute, deployment authorization, and provisioned Python workspace with your OCI profile. Reopen your private Workshop 1 checkpoint and the external catalog name verified in Lab 1.

## Task 1: Deploy and save your flow

1. In the assigned Workbench workspace, click **Agents**. Find `Asterion_Design_Review` in the list and click its name. On the flow page, click **Deploy** in the upper right.
2. In **Deploy Agent**, open the active **AI Compute** list and select the compute you verified in Lab 1. Select **AIDP** for authentication and select your assigned **Run as** identity. Click **Deploy** in the dialog.
3. On the flow page, click **Details**. Wait for **Status** to show **DEPLOYED** and confirm the deployed compute is active. Copy the **Chat endpoint URL** from **Details**, then copy the browser address of the editable Workbench flow.

    ![Details tab highlighted next to Flow on the Workbench agent page](images/aidp-flow-details-tab.png)

4. Open the same private Python workspace. Confirm that `checkpoint.json` contains your learner ID, `F1`, your schema and `AIEL_PUMP_LAPS`. If you used private notes, [save F1 first](../01-01-prepare-lakehouse-data/prepare-lakehouse-data.md#task-6-find-your-view-in-aidp). Keep credentials in the assigned OCI profile.
5. In a terminal, use the same script path, checkpoint path and learner ID as in Workshop 1. Replace `CATALOG_NAME` with the external catalog used by the successful SQL tools. Replace `EDITABLE_FLOW_URL` with the Workbench flow address and `CHAT_ENDPOINT_URL` with the unsigned HTTPS Chat endpoint from **Details**. Keep the quotes around each argument.

    ```bash
    <copy>python "HANDOFF_SCRIPT_PATH" "PRIVATE_CHECKPOINT_PATH" "LEARNER_ID" F2 "external_catalog=CATALOG_NAME" "flow_ref=EDITABLE_FLOW_URL" "endpoint=CHAT_ENDPOINT_URL"</copy>
    ```

6. Look for **Saved F2**. Reopen the same file. Verify that `completed` includes both `F1` and `F2`. Under `foundation`, check that `schema` and `view` are unchanged and that `external_catalog`, `flow_ref` and `endpoint` now match the values you saved. If the writer rejects the file, check the path and learner ID with the facilitator before retrying.

## Task 2: Verify the saved flow and endpoint

1. Close the flow tab and open the address from `foundation.flow_ref` in a new browser tab. Click **Flow** and check the Executor's **Tools (4)** badge. Click **Details** and confirm the **Chat endpoint URL** matches `foundation.endpoint` in the same file.
2. In the provisioned Python workspace, use the endpoint test client. If you need the script, download and extract the [AIDP client files](files/aidp-test-client.zip). From the folder containing `invoke_checkpoint.py`, run the command below with the exact `PRIVATE_CHECKPOINT_PATH` you used above and your assigned OCI profile. If the facilitator assigned API-key authentication, add `--auth api_key` to the command.

    ```bash
    <copy>python invoke_checkpoint.py "PRIVATE_CHECKPOINT_PATH" --profile "YOUR_ASSIGNED_PROFILE"</copy>
    ```

3. Check for an HTTP 2xx status and read the response. It should name `BRACKET-B`, mounting inspection and leak test, and cite `TP-B-01`. If the call fails or the answer lacks the evidence, record the status or request ID and check with the facilitator. Leave the live test pending until both the status and answer pass. If you use a supplied recovery flow, verify its editable link and endpoint and record the recovery.

## Task 3: Check your work

Confirm that the agent uses your saved Lakehouse view for the observed lap and can cite the evidence for Design B and its required checks. Keep the same reservation, editable flow link and callable endpoint for Tech Trek.

Continue to the [Workshop 3 Tech Trek divider](../03-00-workshop-transition/workshop-transition.md). Bring your assigned Lakehouse schema or your editable flow link.

## Acknowledgements

- The Workbench deployment sequence adapts the WMS 12046 Construction Engineering workshop, Oracle LiveLabs.
