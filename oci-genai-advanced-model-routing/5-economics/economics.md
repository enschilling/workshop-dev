# Lab 5: Analyze Cost and Projected Savings

## Introduction

Compare complete tasks and preserve their quality outcomes. Keep model inference cost, projected workload cost and retail freight separate.

**Estimated Time:** 15 minutes

### Objectives

- Inspect usage and price sources for each model attempt.
- Compare matched runs, including failed or unknown-cost attempts.
- Interpret signed cost differences and monthly projections.

### Prerequisites

- The normal bridge case completed under all three policies with the same tools/data.
- Your three run IDs and quality assessments from Labs 3–4.

## Task 1: Check cost coverage

1. Select a bridge run in **Recent runs**. Read the run cost and coverage on the **Cost by model call** card. The **Live trace** card shows the attempt count and elapsed time.

1. In **Cost by model call**, choose **Replay costs**. Watch the staircase rise as each priced call adds to the known subtotal. Select a numbered call to inspect its charge, input and output token counts, latency and corresponding routing decision. Which call added the most cost? Close the cost panel and open **Model flight path** at the same decision. Check **After this selection** to see what the task accomplished at that step. A diamond marks a call with pending or unavailable cost.

    ![Cumulative model cost across the eight calls in the recorded Switchyard recovery run](images/cost-by-call.png)

1. In **Live trace**, open **Inspect event** on each **Usage finalized** entry. Inspect `input_tokens`, `output_tokens`, `cost`, `usage_source` and `price_source`. Use the export in Lab 6 for the full run/attempt ledger.

1. Include every observed model attempt, including fallback/retry attempts. Missing usage or price is unknown, not zero. A partial run cannot support a complete-cost claim.

1. The displayed total is **model cost**, calculated from returned usage and configured prices. It excludes VM/storage/network charges and the recommendation's freight expense. These policies use no extra model-based judge call.

## Task 2: Read the matched comparison

1. Select **Delayed shipment · SH-204**, then open the **Policy economics** card. The cards aggregate guided runs for the selected case’s latest recorded configuration and data. Lab 4 threshold experiments, optional Qwen/20B inventory summaries, four-model portfolio runs, and custom questions are excluded. Record inventory-summary totals in their own worksheet section because they include active VM compute.

1. Read the three **Monthly outlook** cards. Each shows the measured total for its sample, projected monthly model spend and the difference from the fixed baseline when the samples are comparable. The bars use the same monthly scale. The illustrations in this lab use the recorded recovery case. Use your normal SH-204 results for the worksheet.

    ![Recovery example at 1,000 tasks per month with the fixed baseline, trained routing savings and Switchyard cost increase](images/monthly-outlook.png)

1. Check **Runs / passes**, **Model cost**, **Cost / success**, **Mean latency** and **Difference vs baseline**. On a narrow display, scroll the table horizontally to reach the right-hand columns.

1. Compare equal sample counts and complete coverage. Do not mix routine, Spanish, normal bridge or recovery tasks. Keep failures in the record; do not remove unfavorable results to obtain a savings claim.

1. Check the math:

    ```text
    difference = baseline_model_cost - routed_model_cost
    difference_percent = 100 * difference / baseline_model_cost
    cost_per_success = all_attempt_cost / successful_task_count
    ```

1. A negative difference is a cost increase. Zero successes makes cost per success undefined. The screenshot below uses the separate recovery case: Switchyard preserved the critical checks but cost more than baseline.

    ![Recovery comparison showing a negative Switchyard cost difference](images/vm-policy-economics.jpg)

    These are example values from the running app. Your model choices, timing, token counts and costs may differ.

## Task 3: Adjust the monthly projection

1. Set **Assumed tasks / month** to **1,000** and note each policy’s measured total and monthly difference. Change the volume to **2,000**. Commit the new volume by pressing Tab. Compare **saved / month** or **more / month** on the cards. Verify that the measured totals stayed fixed as the projections changed.

    ![Fixed baseline, trained routing and Switchyard at 1,000 and 2,000 tasks per month. Trained routing's projected monthly savings double from $0.97243 to $1.94486. Switchyard's projected extra cost doubles from $0.41716 to $0.83432. The three measured totals stay fixed.](images/monthly-volume-comparison.gif)

    **Why did recovery cost more?** Follow the failed inventory read from Lab 4. Switchyard started on GPT-OSS-20B, then chose GPT-OSS-120B for the retry and the remaining six calls. Its eight calls cost $0.00224506. The fixed baseline finished in seven 120B calls for $0.00182790. Both answers passed. Starting on 20B saved little when the rest of the task ran on 120B. All eight calls contributed to the bill.

    The recording uses one recovery run per policy. Compare **Measured total** before and after the volume change. The $0.00041716 premium for this run becomes $0.41716 extra at 1,000 tasks per month and $0.83432 extra at 2,000.

1. Verify:

    ```text
    projected_monthly_model_cost = monthly_tasks * measured_mean_task_model_cost
    projected_monthly_difference = projected_baseline - projected_routed
    ```

1. Record the task volume, case mix, sample size, price date and exclusions in **Learner Worksheet**. A projection is an estimate based on your measured sample, not an invoice or guaranteed savings.

## Task 4: Explain the business result

1. State whether each routing policy reduced cost per acceptable task or latency in your observation. Review prose and assumptions as well as the automated critical checks.

1. In **Policy economics**, expand **What drove the cost?** Compare calls by model and input/output tokens. Use **Cost by model call** to find the most expensive turn in an individual run. Later calls can carry earlier tool results in their input.

    **Recorded VM results.** A pass means the recommendation met the automated critical checks. Divide the total model spend for all attempts by the number of passing tasks. Mean task time includes every run from submission to completion, including runs that failed a check.

    | Workload | Policy | Passed / attempted | Model cost / pass | Mean task time |
    | --- | --- | ---: | ---: | ---: |
    | Normal SH-204 | Fixed | 5 / 5 | $0.001566 | 10.4 s |
    | Normal SH-204 | Trained | 4 / 5 | $0.001629 | 7.2 s |
    | Normal SH-204 | Switchyard | 5 / 5 | $0.001518 | 9.8 s |
    | Inventory-read recovery | Fixed | 4 / 4 | $0.001842 | 11.3 s |
    | Inventory-read recovery | Trained | 4 / 4 | $0.001473 | 11.1 s |
    | Inventory-read recovery | Switchyard | 4 / 4 | $0.001848 | 10.9 s |
    | Both cases | Fixed | 9 / 9 | $0.001688 | 10.8 s |
    | Both cases | Trained | 8 / 9 | $0.001551 | 8.9 s |
    | Both cases | Switchyard | 9 / 9 | $0.001665 | 10.3 s |

    The full sample contains five matched normal-shipment rounds and four matched recovery rounds. Each policy saw the same workload. Three rounds per case used the later measured configuration, with policy order rotated. The earlier build contributed two normal rounds and one recovery round. Two standalone Switchyard recovery runs lacked a corresponding fixed and trained run. Custom questions are outside the sample.

    **Normal shipment.** Trained routing finished fastest and had the lowest total spend. One answer failed the JSON check. Switchyard passed all five and cost about 7% less per passing task than trained routing, while adding 2.6 seconds per task on average. A workflow that needs a machine-readable recommendation has a reason to pay the higher raw model cost here.

    **Recovery.** All three policies passed four times. Switchyard cost about 25% more per pass than trained routing and saved only 0.11 seconds per task on average. The three recovery rounds in the later configuration alone showed a different tradeoff: a roughly 2% premium and 2.46 seconds saved. The dashboard groups runs by the latest recorded configuration and data for the selected case. The table also includes the earlier matched rounds. Would either time saving matter for your workflow?

    **Both cases.** Across nine tasks per policy, Switchyard and fixed each passed nine. Switchyard had slightly lower cost per pass and mean latency than fixed. Trained routing spent $0.01240988 and passed eight of nine tasks. Switchyard spent $0.01498319 and passed all nine. The difference in total model spend was about **$0.002573 for one additional passing answer**. Switchyard also took about 1.4 seconds longer per task on average.

1. **Would you pay for the extra pass?** In **Learner Worksheet**, complete **Is the extra pass worth it?** Use the matched results above. Decide what your workflow would do with the trained policy's failed JSON response. Estimate the cost of one retry or one review, compare it with $0.002573, and explain whether the latency difference changes your choice. State one assumption you would test on another shipment.

1. Explain LiteLLM's common-integration/gateway role separately from Switchyard's history-informed selection. Neither technology requires you to report positive savings.

1. Identify what else you would measure before expanding the workload: repeated cases, different run order, answer quality and all-in hosting costs.

## Optional: Ask your own question

1. Once you have recorded the guided comparison, select **Ask your own question** in **Scenario**. Leave **Use approved retail tools** enabled, choose a routing policy and type a question about the fictional shipment. For example, “For SH-204, why choose the DC transfer if West can also send 60 units?”
1. Choose **Run request →**. Open **Model flight path** to see the selections, **Live trace** to inspect the tools actually called, and **Cost by model call** for charges and coverage. Different questions can use different tools.
1. Open **Recommendation & evidence**. Check the answer against the tool results and record your own assessment beside **Human review required**. You can reopen the question from **Recent runs**. **Policy economics** continues to show the guided SH-204 sample. Verify that its run counts and measured totals match your worksheet.

    ![Completed custom question showing five routing decisions, the individual model cost, human review and the separate guided policy totals](images/custom-question.jpg)

    The recorded run read shipment, inventory, demand and policy. It skipped the bridge-options tool. If an answer makes a claim about freight, which source would you check before accepting it?

## Troubleshooting

- **Savings unavailable** or **Not comparable**: verify the selected case, equal sample counts, matching configuration and complete usage. Do not treat an unmatched cohort as measured savings.
- **Unavailable** or partial coverage: retain the record and explain what is missing.
- Totals differ: check task boundaries, failed attempts and rounding before changing the calculation.

## Completion checkpoint and recap

Complete the worksheet's three-policy cost table and projection. State whether you observed a benefit, a tradeoff or insufficient evidence. Keep the $60 retail freight recommendation separate from model cost, then continue to Lab 6.
