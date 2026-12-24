# Workshop 2 · Lab 3: Deploy and Reopen the Agent

## Introduction

The development team needs to reopen the flow to change it. An application needs an endpoint it can call. You will save both addresses, reopen the editor and ask the deployed agent a question in a new session. This checks whether the flow can retrieve the evidence without your earlier Playground conversation.

Estimated Time: 15 minutes

### Objectives

- Deploy your four-tool flow on the assigned compute using the assigned identity.
- Save the external catalog, editable flow address and Chat endpoint alongside the original view in your private checkpoint.
- Invoke the saved endpoint and verify the bracket, checks and plan citation in its response.

### Prerequisites

Complete the Playground checks in [Lab 2](../02-02-validate-evidence/validate-evidence.md). Use your assigned AI Compute, deployment authorization, private Python workspace and OCI profile. Bring the `F1` checkpoint and the external catalog used for the successful lap query. Keep your recovery notes separate.

## Task 1: Deploy and save your flow

Allow eight minutes. The [deployment settings](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html) determine where the flow runs. **Run as** selects its runtime identity for platform operations. In Task 2 your test client will authenticate separately as the caller.

1. In the assigned Workbench workspace, select **Agents → Asterion_Design_Review**. On **Flow → Development**, confirm the Chat Trigger connects to the Executor Agent and the badge shows **Tools (4)**.
2. Click **Deploy** in the upper right. In **Deploy Agent**, open **Active AI compute** and select the same compute as Lab 1. Select **AIDP** as the authorization type. Under **Run as**, choose only the identity assigned to you. Click **Deploy** in the dialog.
3. Open **Details**. Wait for **Status** to show **DEPLOYED**. Verify that **Deployed AI Compute** shows your active compute and the authentication and authorization section identifies **AIDP**.

   ![Details tab highlighted beside Flow on the Workbench agent page.](images/aidp-flow-details-tab.png)

4. Copy **Chat endpoint URL** from **Details** into your private notes. Select the Chat endpoint ending in `/chat`. Return to **Flow → Development** and inspect the address bar. For the editable link, select only the HTTPS address through the routing fields `agentkey`, `pageid` and `wsid`. Stop before the first `#`. The fragment can contain a live sign-in token. Never copy it into your notes, terminal or checkpoint. If you see other parameters or cannot isolate the routing fields, ask the facilitator for a clean link. Label the two addresses separately.

   | Checkpoint field | Value to save | Used by |
   | --- | --- | --- |
   | `external_catalog` | External catalog from the successful `get_pump_lap` test | The team checking which Lakehouse source you used |
   | `flow_ref` | Editable Workbench flow address | You, when adding a tool in Tech Trek |
   | `endpoint` | Unsigned HTTPS Chat endpoint from **Details** | The authenticated Python client |

5. Open `checkpoint.json` in your private Python workspace. Check your own `learner_id`, case `ASTERION-R1`, `F1` in `completed`, your schema and `AIEL_PUMP_LAPS`. If you used notes, [save F1 first](../01-03-recommend-design/recommend-design.md#task-3-save-your-workshop-2-handoff). Keep passwords, tokens and keys in the assigned credential store or OCI profile.
6. Open the workspace terminal. In the command below, replace `HANDOFF_SCRIPT_PATH` with the path to `handoff.py`, `PRIVATE_CHECKPOINT_PATH` with the path to your existing file and `LEARNER_ID` with your assigned ID. Replace the three uppercase values after the equals signs using the table. Keep the field names and surrounding quotes. Run the command once.

    ```bash
    <copy>python "HANDOFF_SCRIPT_PATH" "PRIVATE_CHECKPOINT_PATH" "LEARNER_ID" F2 "external_catalog=CATALOG_NAME" "flow_ref=EDITABLE_FLOW_URL" "endpoint=CHAT_ENDPOINT_URL"</copy>
    ```

7. Look for **Saved F2**. Reopen the file from disk. Confirm `completed` includes both `F1` and `F2`. Under `foundation`, verify that `schema` and `view` are unchanged. Match `external_catalog`, `flow_ref` and `endpoint` to your notes.

**Expected result:** Your flow is deployed and the same checkpoint contains the original Lakehouse references plus the three values needed to resume your work.

**If needed:** If deployment is still starting, check its status before trying again. Ask the facilitator to check unavailable compute or authorization. If the writer rejects the checkpoint, confirm your private path, learner ID and F1 values. Leave the original file intact while you resolve the mismatch.

## Task 2: Verify the saved flow and endpoint

Allow five minutes. A saved address can point to the wrong tab or an older deployment. For these checks, start with the values you read back from disk.

1. Close the flow tab. In a new tab, open `foundation.flow_ref`. Confirm your workspace and flow name. Select **Flow → Development** and verify **Tools (4)**. In **Details**, compare **Chat endpoint URL** with `foundation.endpoint`. Stop and correct any mismatch before invoking the client.
2. In your private Python workspace, find `invoke_checkpoint.py`. If it is missing, download the [AIDP client ZIP](files/aidp-test-client.zip), transfer it to that workspace using its file upload control, and extract it there. Open a terminal in the folder containing the script.
3. Replace `PRIVATE_CHECKPOINT_PATH` with the same file path used in Task 1 and `YOUR_ASSIGNED_PROFILE` with the assigned OCI profile **name**. The client defaults to security-token authentication. Only if the facilitator assigned API-key authentication, append `--auth api_key`. The client signs the request using that profile. See [Oracle’s endpoint invocation guide](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/invoke-deployed-agent.html).

    ```bash
    <copy>python invoke_checkpoint.py "PRIVATE_CHECKPOINT_PATH" --profile "YOUR_ASSIGNED_PROFILE"</copy>
    ```

4. The client reads the saved endpoint, opens a fresh session and asks which bracket and physical checks Design B requires and which document defines them. Wait for the response. Look for the HTTP status and locate the assistant’s answer in the response body. The client can return session details and private metadata even with tracing disabled. Keep raw output and request IDs private. Record only the status and the evidence you verified.
5. Check the two results separately. A **2xx** status confirms that the request succeeded. Read the answer and find `BRACKET-B`, **Mounting inspection**, **Leak test** and `TP-B-01`. Compare the citation with the [current test plan](../02-02-validate-evidence/files/TP-B-01.pdf). Flag any claim that a particular kit passed.
6. In your private notes, record the status, whether the evidence matched and any recovery you used. Keep the request ID for troubleshooting. Leave the checkpoint and private URLs in your workspace.

**Expected result:** The saved flow opens for editing. The authenticated call returns a successful status and a response consistent with the two requirements and current plan.

**If needed:** Use the first matching symptom below. Keep the live invocation pending until the status and evidence both pass.

| Symptom | Next step |
| --- | --- |
| The client cannot use the saved endpoint | Inspect the saved value. The supplied client expects an unsigned Oracle Cloud HTTPS address with no query string or fragment. Recopy **Chat endpoint URL** and repeat the F2 save. |
| Missing package, profile or authentication error | Confirm you are in the assigned Python workspace with the supplied `oci` and `requests` packages. Check the profile name and assigned authentication method with the facilitator. |
| HTTP 401 or 403 | Ask the facilitator to check your session and permission to invoke this flow. Keep the assigned **Run as** identity unchanged. |
| Timeout or service error | Check deployment status and compute. Share the status and request ID privately with the facilitator. |
| HTTP 2xx with incomplete evidence | Recheck the requirements node and test-plan passage in Playground. Ask the facilitator to check which version is deployed. Recheck the endpoint after any authorized redeployment. |

## Task 3: Check your work

Allow two minutes. Decide which artifact you will extend in Tech Trek.

1. For the Lakehouse route, locate your own `foundation.schema` and SQL Worksheet. For the AIDP route, keep `foundation.flow_ref` open at the editable four-tool flow. Preserve the endpoint separately for the client.
2. Explain why the agent can list required checks yet cannot say which kit passed. Identify the missing kit-level inspection record and who must review the result.

**Expected result:** You can reopen the starting point for your route and distinguish a required check from an actual result.

**If needed:** If your deployment is pending, ask for the assigned recovery flow or the prepared Lakehouse route. Verify access to your assigned starter and record which parts you used. Keep the original deployment check pending.

## Completion check

Confirm you can find both saved addresses and name the purpose of each. Keep the Sandbox active through the next session.

[Next: Workshop 3 · Tech Trek Guided Challenge](../03-00-workshop-transition/tech-trek.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs. The Workbench deployment sequence adapts WMS 12046, the Construction Engineering workshop.
