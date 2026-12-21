# Workshop 2 Lab 3 — Verify the Tool Route and Reopen Asterion

## Introduction

Confirm that a fresh Python client can still use the learner's LiteLLM configuration. Then open the saved review in the live app you will bring to Tech Trek.

Estimated Time: 20 minutes.

### Objectives

- Verify a controlled fallback, confirm the fresh-client tool round trip, and reopen the live review.

### Prerequisites

Your benchmark runs, access to edit deployment settings, your Python workspace, and authenticated review link.

## Task 1: Trigger and verify controlled recovery

In the app trace, use **Log request ID** to find the completion in LiteLLM Logs. Compare its deployment ID and underlying provider model. The response model may be the route alias. Keep **Gateway call ID** to correlate attempts and retries.

1. In **Model Management**, set the capable deployment to order 1 and the efficient deployment to order 2.
2. Open the capable **asterion-text** deployment's **Edit Settings → LiteLLM Params**. Record its `timeout` value. Temporarily set `timeout` to `0.05` seconds on that deployment and save. Keep the efficient deployment at its original timeout.
3. Back in Asterion, label the run **Controlled fallback** and send **Design B mass lookup** once. Match its gateway call ID to the timed-out primary and successful alternate in LiteLLM Logs. Capture the serving deployment, latency, and any available cost. Restore the original timeout immediately. If the gateway cooled down the primary, wait for the cooldown to expire. Repeat the mass lookup and verify that the primary is serving requests again.
4. Save your chosen policy in LiteLLM and record the order, weights, gateway address, and tool route in private reservation notes. Keep the gateway key in the reservation.

[LiteLLM deployment order and fallback behavior](https://docs.litellm.ai/docs/routing#deployment-ordering-priority)

## Task 2: Verify a fresh tool client

1. Save a private `state/route-profile.json` using your chosen policy and the tool deployment ID from LiteLLM. Replace the example gateway address and orders or weights with the values you tested.

    ```json
    {
      "gateway_url": "https://YOUR-RESERVATION-GATEWAY",
      "tool_route": "oci-review-tools",
      "tool_deployment_id": "oci-review-tools-capable",
      "text_policy": {
        "capable": {"order": 1, "weight": 1},
        "efficient": {"order": 2, "weight": 1}
      }
    }
    ```

2. From the extracted Launch directory, start the probe in a fresh Python process. Use the same private `reservation.json` as Launch. Paste your Workshop 1 **Review link** at the hidden prompt. The probe checks review ownership and uses the reservation’s injected credentials.

    ```bash
    <copy>
    python check_tool_route.py --profile state/route-profile.json --checkpoint
    </copy>
    ```

3. Review `state/launch-route-check.json`. Confirm that the tool returned three simulation rows and that the model used them to recommend B. Match both call IDs and deployment IDs in LiteLLM Logs. Compare serving identity with the first workshop’s **Agent tools** trace.
4. Open `state/advanced-checkpoint.json` privately. Check the app URL and review ID against your link, the saved text orders and weights against **Model Management**, and both tool-route traces against the probe. The checkpoint records the profile you supplied. Only the gateway shows the active settings. If anything differs, correct the profile or settings and rerun the probe.
5. Download your benchmark results before leaving the **Model routing** view.

## Task 3: Return to the live review

1. Open the review link you saved in Workshop 1. Select **Reopen live review** and verify B, the current plan, and both checks.
2. Keep your authenticated **Review link**, the saved **state/route-profile.json**, **state/launch-route-check.json** and the benchmark download for Tech Trek. Keep the reservation open. Leave the checkpoint there with the original files. Confirm the tested timeout is restored.

## Check your work

The log shows the alternate deployment during failure and the restored deployment after recovery. Your original review link reopens through the agent.

Continue to the [Workshop 3 divider](../03-00-tech-trek/tech-trek.md).

## Acknowledgements

This lab adapts WMS 12107 routing metrics and WMS 12118 agent exercises.
