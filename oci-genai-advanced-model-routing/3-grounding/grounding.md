# Lab 3: Ground Decisions in Retail Data

## Introduction

Identify the facts needed for the decision, then retrieve and verify them. Grounding requires document evidence, structured data and deterministic calculations; a model route alone cannot supply missing inventory facts.

**Estimated Time:** 15 minutes

### Objectives

- Inspect document retrieval results and structured inventory tool calls.
- Validate stock cover and delivery-window arithmetic.
- Distinguish retrieval evidence from model confidence.

### Prerequisites

- Deployed app with the supplied policy, lexical retrieval and fictional inventory/demand snapshots.
- Access to the five approved read-only retail tools shown below.

## Task 1: Identify the required evidence

1. Select **Delayed shipment · SH-204** and **Trained routing**. Keep **Use approved retail tools** selected.

1. Before clicking **Run request →**, list the facts you need in **Learner Worksheet**: shipment timing, stock, demand, donor capacity, policy and freight. Discuss which claims would be unsupported without retrieval.

1. Keep tool access unchanged for the live comparison. Running an extra tools-off bridge request would mix a different experiment into the same dashboard cohort.

## Task 2: Run the grounded question

1. Enable **Use approved retail tools**, select **Delayed shipment · SH-204** and **Trained routing**, and click **Run request →**. The stored case asks:

    > Shipment SH-204 for SKU TRAIL-750 is delayed until day 6. Identify East/West stockout risk and recommend the lowest-cost feasible bridge under $100 incremental freight. Cite policy and show quantities and timing. Do not execute a transfer.

1. Expand the tool events in **Live trace**. Expect successful `get_shipment`, `get_inventory` and `get_demand` results; `search_policy` should return document chunks with source/version and the relevant freight constraint. `evaluate_bridge_options` provides checked arithmetic from approved options.

1. Find **Evidence retrieved**, expand **Inspect event** and click inside the JSON if needed to bring the details into view. Read the `chunks` source/version/text; you can also expand the `search_policy` tool result. Compare its source/version/chunk text with `files/scenario/supplier-policy.md`. All participants use the same fictional business snapshot; your run history and exports are scoped to your login.

    ![Retrieved policy source, version and lexical backend](images/policy-evidence.jpg)

    This is an example from the running app. Event IDs, model calls and timestamps will vary.

## Task 3: Check the arithmetic

1. Use the prepared data to calculate the interval before replenishment. Day-0 opening stock is consumed evenly. The normal receipt arrives at the **start of day 6**, after six full days of demand:

    | Location | Day-0 stock | Daily demand | Six-day demand | Gap before day-6 receipt |
    | --- | ---: | ---: | ---: | ---: |
    | East | 60 | 20 | 120 | 60 |
    | West | 180 | 20 | 120 | 0; 60 remain |
    | Distribution center | 200 | 0 in this fixture | 0 | Eligible donor up to 200 |

1. Compare the allowed alternatives:

    - Transfer 60 units DC to East, arriving at the start of day 2, freight **$60**.
    - Transfer 60 units West to East, arriving at the start of day 2, freight **$90**; West ends the interval at zero stock.
    - Expedite a 60-unit supplier partial shipment, arriving at the start of day 2, freight **$140**.
    - Wait for day 6: East loses 60 units of demand under this no-backorder teaching assumption.

1. East's opening stock covers **three days**: 60 ÷ 20 = 3. Check this independently if the model's prose describes a different depletion day.

1. Verify that East has enough initial stock to reach the start-of-day-2 transfer arrival: 60 - (2 * 20) = 20. The DC plan costs less and fits the $100 cap. Do not confuse freight cost with model inference cost.

1. Check policy constraints: the DC has no other committed stock or safety-stock hold in this fixture, and product condition/lot compatibility is assumed approved. Those assumptions are not a production inventory model.

## Task 4: Evaluate the response

1. Require all of the following: correct East risk, West distinction, 60-unit bridge, day-2 feasibility, $60 freight, policy citation and no claim that a transfer was executed.

1. Inspect **Recommendation & evidence** and the checks beneath it. The key quantities can pass while an assumption in the explanation is wrong. In the example below, the prose says stock lasts until day 4; your calculation shows three days. Flag that statement in the worksheet instead of accepting the green checks as complete prose validation.

    ![Recommendation fields and an assumption that needs human review](images/grounded-answer-review.jpg)

1. If evidence is missing or stale, the assistant should state the limitation or ask for clarification. Retrieval similarity score is not answer confidence or authorization proof.

## Troubleshooting

- If the answer appears as raw text and the JSON check fails, record the failed check and keep the run and its costs for Lab 5. Compare the raw answer with the five tool results and the business arithmetic above.
- No policy chunks: confirm tools are enabled and the supplied policy fixture is available; ask the instructor if it is missing.
- Incorrect timing: distinguish start-of-day arrival from end-of-day stock depletion.
- Correct arithmetic but no tool events: this is not evidence of grounded execution; inspect the actual trace.

## Completion checkpoint and recap

Record the policy source/version, tool evidence and checked bridge recommendation. Explain why the answer could be wrong even when routing behaved as designed. Continue to Lab 4.
