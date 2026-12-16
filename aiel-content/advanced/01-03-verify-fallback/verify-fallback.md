# Workshop 1 Lab 3: Verify Fallback and Save the Route

## Introduction

An inexpensive primary route helps only if the application can still complete the task when a deployment fails. Test recovery with a chart that requires vision. Then reopen the saved tool route from a fresh Python client and verify a complete simulation tool exchange.

Estimated Time: 23 minutes

### Objectives

- Trace a controlled failure and confirm the fallback retained the request's image capability.
- Export the tested policy and verify both turns of a live tool exchange from a fresh client.
- Explain the observed routing and cost tradeoff.

### Prerequisites

Complete Lab 2 and keep the active routing policy and the fixed-model results in your assigned Sandbox.

## Task 1: Trigger a controlled fallback

1. From the extracted project root, run the fallback drill.

    ```bash
    <copy>
    python -m advanced_track.lab1 fallback
    </copy>
    ```

2. Open `state/fallback.json`. Find the primary `injected_before_dispatch` attempt and the completed recovery attempt. Note `requested_group`, `selected_group`, `serving_model`, and the full request latency.
3. Score the fallback's chart answer against the Lab 1 rubric. Ask whether the fallback preserved the capability and answer quality that made the primary route suitable.
4. Inspect the estimated cost of each attempt. The injected primary stopped before any provider dispatch, so this drill records zero model cost for that attempt. The recovery call may carry inference cost. A provider failure that occurs after dispatch can have unknown usage.

## Task 2: Save and verify the tool route

1. Export the active LiteLLM policy and route from your learner gateway.

    ```bash
    <copy>
    python -m advanced_track.lab1 export
    </copy>
    ```

2. Start the fresh Python client. It loads the saved revision and asks, “Which Asterion design should advance for sourcing, and why?”

    ```bash
    <copy>
    python -m advanced_track.client state/handoff.json
    </copy>
    ```

3. Open `state/route-check.json`. Find the model's tool-call ID, followed by the three simulation rows from the tool. Verify that the final answer uses the tool result to recommend B.
4. Check both trace IDs. Match each `policy_revision` to your saved revision and read each `serving_model` to see which deployment handled that turn. Keep these values with your private `state/handoff.json` and `state/policy.json`.

If your active policy becomes unusable, restore the facilitator-approved policy from `01-model-routing/policy.recovery.json` into `state/active-policy.json`. Export it and repeat the fresh-client check.

## Task 3: Check your understanding

Complete this knowledge check before carrying the saved route to the second workshop.

```quiz-config
passing: 80
```

```quiz score
Q: Which measurement shows which OCI deployment gave the answer?
- The group selected in the browser.
* The serving model in the gateway trace.
- The policy revision alone.
> The trace identifies the deployment that completed the request.

Q: Which of the Asterion requests should use the efficient route in the tested policy?
- Interpret the pump chart.
* Look up the added mass of Design B.
- Decide which design qualifies and should advance.
> The added-mass request is a bounded text lookup and matches the policy example.

Q: What must the chart fallback support?
* Image input.
- A vector search index.
- An exact match against the lookup example.
> The recovery deployment receives the same image payload.

Q: How should you record a completed request if one chargeable attempt has missing usage?
- Set the charge for that attempt to zero.
- Use the published price without an estimated usage value.
* Mark the full request cost unknown.
> A partial subtotal is useful evidence, but it does not account for the whole request.

Q: What verifies the saved tool route?
- The export command completes.
- The model returns a tool-call ID.
* A fresh client loads the revision, executes the requested tool, sends its result, and checks the traces for both turns.
> The second turn verifies the model can consume the tool output over the saved route.
```

Continue to the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
