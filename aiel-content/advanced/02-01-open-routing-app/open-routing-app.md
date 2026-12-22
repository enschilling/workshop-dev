# Workshop 2 · Lab 1: Open Asterion and Measure the Baseline

## Introduction

A model name in an answer may be a group alias. To judge a policy you need to know which deployment actually served each request. You will establish a reference run for one image and two text requests and compare the app's measurements with LiteLLM Logs. Measure each request separately first. In Lab 2 you’ll see their combined effect when the three specialists collaborate.

Estimated Time: 13 minutes

> **Screenshot guide.** These Asterion screenshots come from a local rehearsal with simulated responses. Use your own session to verify the results.

### Objectives

- Record a reproducible baseline with the capable text deployment first.
- Match a gateway call to its serving deployment and distinguish app latency from estimated inference cost.

### Prerequisites

Complete the [routing handoff](../02-00-workshop-transition/workshop-transition.md). Keep your original session open. Use your own reservation's LiteLLM UI and private worksheet or notes.

## Task 1: Locate the policy and the control request

Changing only the text route gives you a useful control. The Race Engineer’s image request should still reach the same vision deployment.

1. In the Asterion header, select **Model routing**. Look for **Compare model routing policies** and **Inference workbench**.
2. Choose **Fixed baseline**. Confirm **Capable first · Efficient backup**. This preset targets the capable text deployment first. A fallback would invalidate that request as a clean baseline.
3. In the other tab, open LiteLLM **Model Management**. Locate the `asterion-text` group and verify its capable deployment has priority `order: 1` and its efficient backup has `order: 2`. Leave settings unchanged.
4. Locate `asterion-vision` and `oci-review-tools`. Record the deployment IDs and upstream model names you can verify. Return to Asterion.
5. Under **Prepared request**, choose **Pump chart**. Inspect the chart, then select **Send prepared request**. Select **Evidence**, then **Execution trace**. Match the lap and temperatures to the chart and the deployment to your vision group.

   ![The Pump chart request uses the vision group even when Fixed baseline is selected.](images/fixed-chart.png)

   ![Original pump chart showing the event on lap 46](images/pump-lap-46.png)

**Expected result:** The chart request uses the vision route. A correct answer gives lap 46, 138 °C and the 125 °C limit.

**If needed:** If the expected groups are absent, verify that your LiteLLM URL belongs to this reservation. If the page says simulated responses, record a rehearsal and use the live deployment for actual model and cost comparisons.

## Task 2: Record the two text cases

The Manufacturing Engineer’s lookup requests a single measurement. The Design Engineer’s recommendation must also apply an eligibility rule. Both use the same text policy, so differences in quality can reveal when a task needs a more capable model.

1. Choose **Design B mass lookup** → **Send prepared request**. Select **Evidence**. Locate the row for `SIM-B` and check the answer against its added mass.
2. Select **Execution trace**. Record **Gateway call ID**, **Deployment ID**, **App latency**, **Cost estimate** and **Total tokens** when available.
3. In LiteLLM, open **Logs** and locate that call ID. Open its details, compare the deployment with the app and identify the upstream OCI model. Check for retries or fallback. If the list is delayed, refresh the results before submitting another request.
4. Return to **Prepared request**. Choose **Sourcing recommendation**, select **Send prepared request** and repeat the trace check. Open **Evidence** and verify the recommendation uses measurements and the engineering rule.

   ![Fixed baseline sends the sourcing recommendation to the capable deployment in the text group.](images/routing-fixed.png)

5. Use **Previous requests** to revisit the chart result. Complete the same fields for all three cases. Keep one row per request in your private notes.

   | Request | Quality check | Record for each run |
   |---|---|---|
   | Pump chart | Correct lap, peak and limit | Vision model and trace |
   | Design B mass lookup | 0.4 kg with evidence | Text model and trace |
   | Sourcing recommendation | Excludes A, selects B over C by mass | Text model and trace |

6. Select **Download benchmark results** to preserve the baseline. Keep the file private. It may include evidence and request identifiers.
7. Open the [routing scorecard](files/routing-scorecard.html) in another browser tab. If the browser downloads the HTML file, open the saved copy. Under **Import the benchmark**, select the Asterion JSON export. Confirm the three fixed rows show the observed deployment and app latency. The scorecard reads the file locally. Missing cases are expected until Lab 2.

   ![Select the benchmark JSON file above the empty scorecard. Grade each response only after checking its route and evidence.](images/routing-scorecard.png)
8. Expand one request and compare its answer with your evidence. Leave final grading until you import the complete comparison in Lab 2. If local HTML is blocked, use the table above in private browser notes. Include the policy, deployment, latency, cost, retries, fallbacks and your grade per row.

**Expected result:** Both text cases reach the capable deployment and the image reaches the vision deployment. You have measurements for each case. Mark any missing cost as unavailable.

**If needed:** If a backup served either text request, label it a fallback and wait for primary recovery before repeating the affected case. Do not silently substitute the failed attempt's cost with zero.

## Completion check

Pick one text response. Show the matching call ID and serving deployment in the app and LiteLLM. Explain why a 0.4 kg answer alone cannot justify selecting B over C.

[Next: Workshop 2 · Lab 2: Compare Three LiteLLM Configurations](../02-02-compare-routing/compare-routing.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from the WMS 12107 reference app and inference benchmark.
