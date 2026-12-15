# Optimize AI Inference Cost and Performance with LiteLLM on OCI

**Advanced 1 · Guided experiment · 75 minutes.** Engineers familiar with APIs use the WMS 12107 reference app to decide which model should interpret a pump chart, answer a mass lookup and recommend a design. The deliverable is a tested, portable LiteLLM routing policy that the next workshop actually uses.

| Outcome | Acceptance evidence |
| --- | --- |
| A1.1 Justify a route | Side-by-side baseline and policy results for all three requests, scored against the same reference evidence, with latency and estimated cost per completed request. |
| A1.2 Change and observe intelligent routing | Change one policy rule or threshold in LiteLLM. Run the same request again and show the actual model selected and the effect of the change. |
| A1.3 Recover and reuse | Demonstrate a compatible fallback, save the policy and tool-capable group and complete a tool-call round trip from a fresh client. |

| Minutes | Learner activity | Check |
| --- | --- | --- |
| 0–5 | Experiment with the finished design-review app in a reference instance. | Locate the model trace behind one answer. |
| 5–18 | In the learner app run all three requests through a fixed capable baseline. Use the prepared chart, mass data and decision evidence. | Capture actual serving model, response, usage and elapsed time per request. |
| 18–38 | Open the starter LiteLLM policy. Set capability constraints and edit the selection examples or threshold for lookup versus design review. Reload the learner policy and rerun. | A1.2. The application sends the same request to the gateway. A gateway trace shows the policy revision, selected group and serving model. |
| 38–52 | Compare the matched runs. Check chart reading, mass and recommendation against the reference. | A1.1. Chart identifies 138 °C at lap 46, mass lookup returns +0.4 kg for B, and the design answer filters for eligibility before comparing mass. Explain any quality tradeoff. |
| 52–62 | Trigger one controlled primary failure in the learner sandbox. Follow the retry and fallback into a capability-compatible model. | A1.3. Identify failed attempt, effective model, final answer and end-to-end latency. |
| 62–70 | Export policy and effective tool route. Load from a new client and run a prepared tool-call and result continuation. | A1.3. Capture both turns and save the two A1 checkpoint fields for A2. |
| 70–75 | Defend the policy and reopen the checkpoint or recovery copy. | State one routing decision the measured evidence supports. |

**Router design.** The Asterion app uses the WMS 12107 chat renderer and sends requests to the public LiteLLM app alias. Its LiteLLM plugin matches text against editable lookup examples using a similarity threshold. Images and tool requests use a capability gate before the lookup rule. The baseline and exported tool group use a fixed capable deployment. See the [learner guide](LAB.md).

**Economics.** Keep evidence, prompts, generation settings and per-case rubric fixed across both runs. Apply dated regional model rates to provider-reported usage, including chargeable retries and applicable image units. Label missing usage as unknown. Report observed latency, estimate per completed task and answer quality together. One classroom run illustrates the tradeoff; repeat during rehearsal before setting reference ranges.

**Assets and gates.** Retain the WMS 12107 UI and economics worksheet. Borrow real trace and fallback patterns from the newer routing runtime. Replace retail fixtures with the race report, chart and simulation data. Predeploy the gateway, instance identity, regional on-demand models, rate card and protected policy reload per learner. Test vision, primary and fallback tool compatibility, isolation and realistic concurrent load. Use a recording for dedicated-endpoint context if time permits. The 75-minute core uses on-demand inference. The [Advanced handoff](../HANDOFF.md) gives source locations, recovery and acceptance across sessions.
