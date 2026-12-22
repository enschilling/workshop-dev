# Workshop 2 · Lab 2: Compare Three LiteLLM Configurations

## Introduction

A lookup and a recommendation may have different cost and quality tradeoffs. Compare fixed, efficient-first and weighted text routing with the same engineering inputs. Then test whether the least expensive lookup still saves money across a complete investigation. A single weak answer can make the whole investigation unusable.

Estimated Time: 40 minutes

> **Screenshot guide.** The investigation comparison comes from a private Phoenix rehearsal. Other examples use simulated responses. Record the model calls and measurements from your own session.

### Objectives

- Explain the difference between failover order and weighted traffic.
- Attribute each response to a serving deployment and compare like-for-like requests.
- Recommend a policy using factual quality, latency and available cost evidence.
- Compare three ways of assigning models to specialists and grade the complete investigations.

### Prerequisites

Keep [your baseline](../02-01-open-routing-app/open-routing-app.md), original routing tab and LiteLLM Logs. Leave the project, evidence stores, vision and tool deployments unchanged.

## Task 1: Prefer the efficient deployment

The app maps each policy button to a prepared LiteLLM group. The following excerpt from the request handler changes the group only for text cases.

```python
question, group, source = CASES[case]
if group == "asterion-text":
    group = text_group
```

1. In Asterion **Model routing**, choose **Efficient first**. Confirm **Efficient first · Capable backup**. In **Code**, expand **Full code** and find where the selected group is passed to the gateway.
2. In LiteLLM **Model Management**, inspect `asterion-efficient`. Verify the efficient deployment has the lower order number. The capable model is available if that route cannot serve a request. The original fixed group remains available.
3. In Asterion, select **Pump chart**, then **Send prepared request**. Check **Execution trace** against the baseline. The same vision deployment should still handle the image.
4. Select **Design B mass lookup** and send the request. Confirm the serving deployment in **Execution trace** and LiteLLM **Logs**. Compare the result with `SIM-B`.
5. Repeat for **Sourcing recommendation**. Select **Compare before / after** when available and check which prior run is shown. If it isn't the baseline, open **Previous requests** and choose the matching fixed run.

   ![The Efficient first policy displays the serving deployment beside the sourcing recommendation.](images/routing-efficient.png)

6. In your worksheet record the active policy, request, deployment, quality assessment, app latency, estimated cost and retries for each result.

**Expected result:** Under normal operation both text requests use `asterion-efficient-efficient`. The image stays on the original route. A successful request can still give an incomplete explanation.

**If needed:** If the capable deployment handled text, check the group and gateway logs for a retry. Select the intended preset again before repeating the case. Record any fallback separately.

## Task 2: Observe a weighted policy

The weighted group gives both text deployments equal priority. These are the relevant settings in compact form. Read them alongside the UI.

```yaml
capable:   {order: 1, weight: 1}
efficient: {order: 1, weight: 3}
```

The efficient deployment receives three parts of a four-part target allocation. That is a long-run expectation across eligible requests. A particular sequence of four can include any mix.

1. In **Model routing**, select **Weighted 1:3**. Confirm the summary shows one part capable and three parts efficient.
2. In LiteLLM **Model Management**, locate `asterion-weighted`. Inspect both deployment IDs and compare their orders and weights with the excerpt.
3. Send **Pump chart**, **Design B mass lookup** and **Sourcing recommendation** once each. Check the logged group and returned evidence after each request. Add one row per case to your worksheet.
4. Select **Design B mass lookup** again. Send it six more times, waiting for each response. For each new **Gateway call ID**, check **Execution trace** and tally `asterion-weighted-capable` or `asterion-weighted-efficient`. Use **Previous requests** to recover a skipped entry.

   ![Weighted routing shows the Design B mass lookup and the deployment serving this individual request.](images/routing-weighted.png)

5. Divide the number of efficient responses by the number of completed lookups in this six-request series. In one Phoenix rehearsal, all six repeats reached the efficient deployment. That gave 100% for the six repeats. The earlier weighted mass lookup reached the capable deployment. If you include that first lookup, the proportion becomes six out of seven, about 86%. Keep your six repeats separate so everyone compares the same sample size. Explain how your result relates to the 75% target.
6. Check the corresponding gateway records for failures and retries. Document any unusual traffic before interpreting the count.

**Expected result:** You can explain how six observed requests relate to the weights. The exact split can vary, including six responses from the same deployment.

**If needed:** If the split surprises you, verify both deployments are available and have equal priority. Check that you counted only the six additional mass lookups. Do not change the weights to force a particular result.

## Task 3: Decide which configuration to retain

Compare one chart, one lookup and one recommendation per policy. Keep the extra six lookups in a separate traffic sample so their cost does not bias the comparison.

1. Select **Download benchmark results** in the original routing tab. In the [routing scorecard](../02-01-open-routing-app/files/routing-scorecard.html), choose the newest export. Reimporting resets ratings. Under **Grade comparable requests**, expand each request and compare its answer with **Previous requests**, **Logs** and the [evidence reference](../00-overview/files/asterion-evidence.pdf). The first run per case is selected. For a repeat, choose the matching run and document why you excluded the earlier attempt.
2. Reject a recommendation that accepts A at 112%, overlooks the 0.7 kg difference between B (0.4 kg) and C (1.1 kg), or treats a sourcing choice as release approval. Mark unsupported statements even when the final design is correct.
3. Compare **App latency** for the same request across the three policies. This measurement includes application work such as retrieval. One fast or slow request cannot establish a production percentile.
4. Compare estimated inference cost only where usage and pricing are available. Include retries where reported. If any attempt lacks a verified price, mark that comparison incomplete.
5. Give each of the nine rows a grade. Choose **Pass** for a supported answer on the confirmed route, **Fail** for wrong facts or a wrong route, and **Pending** when verification is incomplete. Record whether usage and prices were verified. Compare the three-request estimates only if the same cases are priced across policies.
6. Under **Why this route or hold?**, compare two policies on the same request using a measured result. Explain the tradeoff. For example, would faster mass lookups justify a weaker sourcing explanation? Include your separate six-request tally and any exclusions. Keep the scorecard open. Its recovery check stays pending until Lab 3.
7. In Asterion, select the policy you would keep for testing and verify the summary. You can recommend holding production rollout even when the workshop needs a selected route.

**Expected result:** Your recommendation cites a checked answer, a serving deployment and measured latency. It distinguishes verified cost estimates from missing data.

**If needed:** If no policy consistently satisfies the sourcing rule, document that finding. Keep the known baseline for the next exercise and flag the disputed response for review.

## Task 4: Measure a complete investigation

Your scorecard compares individual requests. The engineering lead pays for every call needed to reach a useful answer. Try three configurations on the same saved review. Keep the team runs separate from the nine scorecard cases and the six extra lookups.

1. In the **Model routing** header, choose **Engineering team**. Confirm all three cards are active. If needed, activate Race, Design and Manufacturing in that order. Find **Team configuration**. Compare the two text assignments below. Race always reads the chart with the vision route. Manufacturing always finishes by retrieving the current plan with the tool route.

   | Team configuration | Design · sourcing | Manufacturing · mass lookup |
   | --- | --- | --- |
   | Maximum capability | Capable first | Capable first |
   | Cost optimized | Efficient first | Efficient first |
   | Balanced | Capable first | Weighted 1:3 |

   Open **View code** on the Design and Manufacturing cards. Look for the routing branch on each card. These expressions build the two request paths.

   ```javascript
   "/api/benchmark/Sourcing%20recommendation?policy=" + policy.sourcing
   "/api/benchmark/Design%20B%20mass%20lookup?policy=" + policy.mass
   ```

   The two fields let the supervisor choose a different policy for each job. With Balanced, only the mass lookup uses the weighted group. Predict which deployment will appear under Design if the primary is healthy.

2. Select **Maximum capability** → **Run investigation**. Scroll to **Agent Activity**. Expand the four requests. Match each **Gateway call ID** to LiteLLM **Logs**. Record the actual **Route**, **Deployment ID**, **Tokens**, duration and **Estimated USD** for each role. Manufacturing makes two requests. Count both.
3. Under **Race Engineer**, open **Inspect source evidence** and compare the answer against chart `PUMP-L46`. Expand each handoff and compare it to the corresponding source evidence. Check Design’s answer against the sourcing rule, including why B beats C. Verify Manufacturing confirms 0.4 kg and returns the current plan with both inspections. Read the answers as well as the source IDs. A correct row in a handoff can coexist with an incorrect explanation.
4. In **Investigation comparison**, use **Quality** to grade the entire run. Choose **Pass** when all four answers agree with the records and kit release remains undecided. Choose **Fail** for a contradiction, unsupported approval or missing reasoning. Keep **Pending** for an answer you cannot verify.
5. Select **Cost optimized** → **Run investigation**. Repeat the trace and quality checks. Then select **Balanced** and repeat. Under **Run**, select a previous configuration to display that run’s activity again. Did the weighted lookup actually reach the efficient deployment this time?

   ![Investigation comparison shows the calls, tokens, elapsed time, cost estimate, evidence and quality grade for each team run.](images/team-comparison.png)

6. Compare **Calls**, **Tokens**, **Elapsed** and **Est. USD** across passing investigations. Add the four individual cost estimates for one run and compare with its total, allowing for rounding. How much of the total came from the fixed vision and review calls? **Elapsed** covers the whole sequence, including network and retrieval time.
7. If both runs passed and have complete pricing, subtract the Balanced total from the Maximum capability total. A negative result means Balanced cost more on this run. Identify the specialist whose route could explain a difference and check for changes in output length. A dash means a measurement is unavailable. Leave the comparison open if pricing or retries are unresolved.
   **Read the example.** In this Phoenix run Balanced finished about five seconds sooner than Maximum capability, yet its four calls cost an estimated $0.00134 more. Compare the token totals and inspect the serving models. Which facts would you need before recommending a change? A single measurement with a pending quality grade cannot settle the choice.

8. Choose **Download team results**. Open the newest `asterion-team-results.json` or numbered copy. Check that it contains your three configurations and grades. The Workshop 1 download contains the earlier report-based investigation. Keep the file private. In your scorecard rationale, record which team you would retest and why. Select **Close team** and confirm the original text policy from Task 3 is still selected.

**Expected result:** Each complete investigation uses four model calls. You can explain how the model serving a particular role affected the result. The comparison leaves the individual routing policy unchanged.

**If needed:** If an investigation stops, record the last completed handoff and any usage visible in Logs. Check the review and the affected route before repeating that configuration. Keep repeated runs separate and account for failed attempts in your notes. Download the results before reloading or leaving the page.

## Completion check

Explain why changing `order` can shift both text cases to one deployment and why changing `weight` produces a distribution. Explain which team configuration you would retest. Keep your preferred text policy selected for the recovery test.

[Next: Workshop 2 · Lab 3: Verify the Tool Route and Reopen Asterion](../02-03-review-routing/review-routing.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from the Oracle LiveLabs WMS 12107 model routing exercises.
