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

1. Select **Delayed shipment · SH-204**, then open the **Policy economics** card. This section automatically aggregates the selected case's latest compatible configuration/data cohort; there is no manual run-picker.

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

    The recording uses one completed recovery run per policy. Compare **Measured total** before and after the volume change, then read **saved / month** or **more / month** relative to the fixed baseline.

1. Verify:

    ```text
    projected_monthly_model_cost = monthly_tasks * measured_mean_task_model_cost
    projected_monthly_difference = projected_baseline - projected_routed
    ```

1. Record the task volume, case mix, sample size, price date and exclusions in **Learner Worksheet**. A projection is an estimate based on your measured sample, not an invoice or guaranteed savings.

## Task 4: Explain the business result

1. State whether each routing policy reduced cost per acceptable task or latency in your observation. Review prose and assumptions as well as the automated critical checks.

1. Explain LiteLLM's common-integration/gateway role separately from Switchyard's history-informed selection. Neither technology requires you to report positive savings.

1. Identify what else you would measure before expanding the workload: repeated cases, different run order, answer quality and all-in hosting costs.

## Troubleshooting

- **Savings unavailable** or **Not comparable**: verify the selected case, equal sample counts, matching configuration and complete usage. Do not treat an unmatched cohort as measured savings.
- **Unavailable** or partial coverage: retain the record and explain what is missing.
- Totals differ: check task boundaries, failed attempts and rounding before changing the calculation.

## Completion checkpoint and recap

Complete the worksheet's three-policy cost table and projection. State whether you observed a benefit, a tradeoff or insufficient evidence. Keep the $60 retail freight recommendation separate from model cost, then continue to Lab 6.
