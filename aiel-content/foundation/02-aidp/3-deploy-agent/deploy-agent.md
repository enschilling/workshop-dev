# Lab 3: Deploy the Agent and Save the Handoff

Estimated Time: 15 minutes

### Objectives

Deploy the flow you tested, save its editable reference and endpoint, then reopen and call it from your saved checkpoint.

## Task 1: Deploy and save

**Minutes 60–70**, including Task 2.

1. In Workbench **Agents**, open your flow and click **Deploy**. In **Deploy Agent**, select your active AI Compute and **AIDP** authentication. Under **Run as**, select the identity supplied for the reservation. Click **Deploy**. [Oracle agent deployment](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)
2. While the service deploys, reopen your private Foundation checkpoint. Preserve the learner, case, review ID, schema, view and telemetry path from Lakehouse, along with any existing fields. Add `foundation.external_catalog` and `foundation.flow_ref` using the verified catalog name and editable Workbench flow link.
3. On **Details**, confirm **DEPLOYED** and active deployed compute. Copy **Chat endpoint URL** to `foundation.endpoint`. Save the checkpoint without credentials.

## Task 2: Verify from the saved checkpoint

1. Close your flow tab and reopen the **saved** `flow_ref` in Workbench. Confirm it is the same editable flow, the four tools are intact and **Details** shows the same URL as `endpoint` in the checkpoint.
2. Pass the **saved checkpoint file** to the [authenticated test client](../invoke_checkpoint.py), using the preconfigured profile and authentication mode supplied for your reservation. The client sends the question about Design B using the endpoint in the file. [Oracle deployed agent invocation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/invoke-deployed-agent.html)

    ```bash
    python invoke_checkpoint.py /path/to/private-checkpoint.json --profile YOUR_ASSIGNED_PROFILE
    ```

    The client supports a configured OCI security-token profile by default. For an assigned API-key principal use `--auth api_key`. The host needs `oci` and `requests`. The event's authenticated client can also load or paste the saved URL.

3. Record the authenticated HTTP status and the answer. Verify `BRACKET-B`, mounting inspection, leak test and a citation to `TP-B-01`. Record blocked or failed calls with a redacted error or request ID. A Playground result can be used to review the answer while endpoint validation remains open.

## Task 3: Recap and retain the reservation

**Minutes 70–75.** Compare your saved artifacts with the [handoff checklist](../lab-3-handoff.md), resolve any mislabeled checkpoint value and record recovery separately. Bring this checkpoint and the same reservation to Tech Trek.
