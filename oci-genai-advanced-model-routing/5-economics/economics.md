# Lab 5: Analyze Cost and Projected Savings

## Introduction

Use complete task traces to compare model economics. Separate observed model cost, benchmark differences, projections, inventory freight and hosting charges.

**Estimated Time:** 15 minutes

### Objectives

- Aggregate all attributable inference attempts, including failures, retries and routing overhead.
- Compare equal workloads and preserve quality outcomes.
- Produce a projection with explicit volume, prices and coverage assumptions.

### Prerequisites

- Lab 4 fixed-baseline, trained and Switchyard run IDs with the same scenario snapshot/rubric.
- Actual model-price configuration reviewed by the facilitator for the chosen region/date.

## Task 1: Inspect completeness before totals

1. Open **Economics** and choose your matched runs. Verify the list of model calls, timestamps, case IDs, policy fingerprints, token counts, selected models and price-source dates.

1. Expand every attempt. Include billable retries, fallback calls, model-based routing/judge calls and attributable embedding calls if collected. Keep deterministic tool execution and hosting costs in separate categories. An evaluation-only judge is an experiment cost, not ordinary serving cost; report it separately.

1. Check coverage: completed/failed calls, known-cost calls, unknown-cost calls and usage source. A missing usage or price field must display **Unavailable** and make the aggregate **partial**. Do not substitute zero. Streaming and disconnected runs also require finalization/reconciliation.

## Task 2: Compare quality and cost

1. Score all three bridge recommendations using the same rubric: correct quantities and timing, feasible $100 plan, supporting citation and no false execution claim. Retain failures and timeouts in total experiment spend.

1. Review total model cost, elapsed task latency, success count and cost per successful task. A run with zero successes has undefined cost per success, not zero cost. For one live case per mode, report a small observation rather than a general savings claim. Review the facilitator's repeated-case benchmark separately and preserve its recorded-pilot label.

1. Calculate the absolute cost difference and percentage only when the baseline is nonzero and usage coverage is complete:

    ```text
    difference = baseline_model_cost - routed_model_cost
    difference_percent = 100 * difference / baseline_model_cost
    cost_per_success = all_attempt_cost / successful_task_count
    ```

1. A negative difference is a cost increase. If routed quality is worse, show the difference with that warning rather than a success-colored savings claim. Rerun order, warm caches, provider variability and retries can affect results.

## Task 3: Build a labeled projection

1. Set a representative monthly task volume and retain the observed workload mix. The dashboard must display the number of evaluated cases, success rates, price date, unknown-usage count and scope of included costs beside the projection.

1. Calculate:

    ```text
    projected_monthly_model_cost = monthly_tasks * representative_mean_task_model_cost
    projected_monthly_difference = projected_baseline - projected_routed
    ```

1. Do not label a strong-model repricing of routed tokens as measured savings. A different model can produce different output lengths, tool choices and retry counts. Use it only as a clearly identified counterfactual estimate.

1. Keep model costs and projected hosting/database costs distinct. A lower per-token charge does not guarantee a lower all-in system cost. Freight savings from the retail recommendation are a third, independent business metric.

## Task 4: Cross-check using the offline arithmetic example

1. If live accounting is unavailable, the author-provided example can still teach the calculation. From the workshop root, run:

    ```bash
    <copy>
    python validation/cost_example.py
    </copy>
    ```

1. This uses **synthetic teaching records**, not OCI measurements. Three successful baseline tasks total $0.030; the matched routed set totals $0.018 including its routing call. That is $0.012, or 40%, less in this fixture. At an assumed 1,000 identical-mix tasks/month, the illustrative model costs are $10 versus $6. Infrastructure is excluded.

1. Record the evidence mode. An offline example does not pass the live dashboard/accounting checkpoint.

## Troubleshooting

- Totals differ: verify run boundaries, event deduplication, failed attempts and price rounding before changing arithmetic.
- No price: keep token usage but mark cost unknown until the correct model/region price is available.
- Partial run: preserve it with its status; do not let refresh/reconnect silently remove paid attempts.

## Completion checkpoint and recap

Submit the three matched policy run IDs, rubric results, model-cost coverage and a labeled projection with limitations. State whether Switchyard improved cost per successful task or latency at acceptable quality relative to both alternatives; a no-benefit result is valid. LiteLLM's gateway/authorization value is evaluated separately, not attributed to Switchyard. Continue to Lab 6.

## Acknowledgements

- **Last Updated By/Date:** Workshop development team, November 29, 2026
