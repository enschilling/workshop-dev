# Cost, Quality and Savings Methodology

## Keep the units separate

- **Retail freight:** business expense in the recommendation; the core cap is $100.
- **Model cost:** attributable inference, embeddings and routing/judge model calls, according to the declared coverage.
- **Experiment cost:** extra baseline/evaluation runs and offline grading work; disclose separately from projected serving traffic.
- **Infrastructure:** VM/container/OKE, database, storage, logging and network charges; not inferred from token usage.

Never label a token-only figure as total system cost. A virtual-key budget is an operational control, not a guarantee of exact billed spend under concurrency or incomplete provider usage.

## Ledger and price sources

Persist every actual attempt with task/run/attempt IDs, model identifier, region, price-source date and known usage. Track reported versus independently computed cost. If token pricing applies:

```text
attempt_model_cost = input_tokens * input_unit_price + output_tokens * output_unit_price
```

The configured units must be explicit (for example per token versus per million). Account for special/cache/reasoning categories when the actual provider pricing requires them. Do not substitute a generic public model price for the actual OCI deployment's price.

Keep failed/aborted attempts even when billability is uncertain; mark unknown until reconciled. Deduplicate stream replay and finalization. Do not sum a provider-reported total and a calculated token total for the same call. A missing cost header can sometimes be filled from complete usage and verified pricing, with the source labeled; missing usage cannot be invented.

## Matched comparison

Freeze case IDs, input assets, document/database snapshot, scope, tool definitions, output limits and rubric. Change only the intended model-selection policy. Record any exception, including unavailable baseline model/fallbacks. Include all attempts, model-based routing overhead and failures. For multiple cases:

```text
policy_cost = sum(all attributable model attempts in the evaluated workload)
quality = successful_tasks / attempted_tasks
cost_per_success = policy_cost / successful_tasks
```

Zero successes yields undefined cost per success. Compare quality and cost together. A savings percentage without its workload, sample size, price version and quality result is not a defensible claim.

## Difference and projection

For complete comparable observations and a nonzero baseline:

```text
model_cost_difference = baseline_cost - routed_cost
difference_percent = 100 * model_cost_difference / baseline_cost
projected_monthly_cost = monthly_task_volume * weighted_mean_task_cost
```

Negative differences are increases. Use a representative mix rather than projecting only easy prompts. Report small samples and variability; a single pair is illustrative. If task success differs, show the tradeoff rather than claiming equal-quality savings. Do not drop failed routed tasks from the denominator or cost total.

A counterfactual reprices the routed token trace at another model's rates. It assumes the other model would use the same tokens/tools/retries, which may be false. Label it **estimated counterfactual**. Measured comparisons require actual baseline runs.

## Synthetic arithmetic fixture

`files/scenario/cost-example.json` is synthetic teaching data. Three passing baseline tasks cost $0.030. The matched routed tasks cost $0.018 including one routing-model call. Difference is $0.012, or 40%. At 1,000 monthly tasks with exactly the same mix and assumed rates, projected serving-model costs are $10 and $6. These are not OCI prices or a forecast for this workshop.

## Acceptance checks

Test duplicate events, late usage, partial attempts, missing prices, cancelled calls, fallback chains, zero baseline and zero successes. The dashboard must not turn any of these into free successful work. Reconcile the pilot's ledger against gateway records and available provider accounting before financial claims are used externally.
