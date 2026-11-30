# Lab 3: Ground Decisions in Retail Data

## Introduction

Use the same business question with and without retrieved facts. Grounding requires document evidence, structured data and deterministic calculations; a model route alone cannot supply missing inventory facts.

**Estimated Time:** 15 minutes

### Objectives

- Inspect document retrieval results and structured inventory tool calls.
- Validate stock cover and delivery-window arithmetic.
- Distinguish retrieval evidence from model confidence.

### Prerequisites

- Deployed app with the prepared fixture dataset; this runtime uses lexical policy retrieval, not a vector index.
- The backend exposes only the approved read-only retail tools in the application contract.

## Task 1: Ask before retrieving

1. Select **Delayed shipment**, keep the routing policy fixed, clear **Use approved retail tools**, and click **Run request**. Inspect the response to the stored case:

    > Shipment SH-204 is delayed. Should Harbor Retail expedite the entire shipment?

1. Identify facts the system must request or retrieve: affected SKU/stores, current stock, demand, delay, alternative capacity, permitted costs and supplier policy. An answer recommending a full expedite without those facts fails the rubric. This comparison changes evidence access, not the routing policy.

## Task 2: Run the grounded question

1. Enable **Use approved retail tools**, select **Delayed shipment** and **Trained routing**, and click **Run request**. The stored case asks:

    > Shipment SH-204 for SKU TRAIL-750 is delayed until day 6. Identify stockout risk at East and West, retrieve the approved supplier disruption policy, and show the least-cost feasible bridge plan with incremental freight no more than $100. State every quantity and assumption.

1. Expand the tool events in **Live trace**. Expect successful `get_shipment`, `get_inventory` and `get_demand` results; `search_policy` should return document chunks with source/version and the relevant freight constraint. `evaluate_bridge_options` provides checked arithmetic from approved options.

1. Expand the `search_policy` tool result and compare its source/version/chunk text with `files/scenario/supplier-policy.md`. The current fixture is shared public fictional data, while private run/export scope is enforced server-side. This is not a demonstration of multi-tenant database row authorization.

## Task 3: Check the arithmetic

1. Use the prepared data to calculate the interval before replenishment. Day-0 opening stock is consumed evenly. The normal receipt arrives at the **start of day 6**, after six full days of demand:

    | Location | Day-0 stock | Daily demand | Six-day demand | Gap before day-6 receipt |
    | --- | ---: | ---: | ---: | ---: |
    | East | 60 | 20 | 120 | 60 |
    | West | 180 | 20 | 120 | 0; 60 remain |
    | Distribution center | 200 | 0 in this fixture | 0 | Eligible donor up to 200 |

1. Compare the allowed alternatives:

    - Transfer 60 units DC → East, arriving at the start of day 2, freight **$60**.
    - Transfer 60 units West → East, arriving at the start of day 2, freight **$90**; West ends the interval at zero stock.
    - Expedite a 60-unit supplier partial shipment, arriving at the start of day 2, freight **$140**.
    - Wait for day 6: East loses 60 units of demand under this no-backorder teaching assumption.

1. Verify that East has enough initial stock to reach the start-of-day-2 transfer arrival: 60 − (2 × 20) = 20. The DC plan costs less and fits the $100 cap. Do not confuse freight cost with model inference cost.

1. Check policy constraints: the DC has no other committed stock or safety-stock hold in this fixture, and product condition/lot compatibility is assumed approved. Those assumptions are not a production inventory model.

## Task 4: Evaluate the response

1. Require all of the following: correct East risk, West distinction, 60-unit bridge, day-2 feasibility, $60 freight, policy citation and no claim that a transfer was executed.

1. If evidence is missing or stale, the assistant should state the limitation or ask for clarification. Retrieval similarity score is not answer confidence or authorization proof.

## Troubleshooting

- No policy chunks: check the fixture file and lexical query. This release does not use embeddings or a database; do not troubleshoot a nonexistent vector index.
- Incorrect timing: distinguish start-of-day arrival from end-of-day stock depletion.
- Correct arithmetic but no tool events: this is not evidence of grounded execution; inspect the actual trace.

## Completion checkpoint and recap

Record the policy source/version, tool evidence and checked bridge recommendation. Explain why the answer could be wrong even when routing behaved as designed. Continue to Lab 4.

## Acknowledgements

- **Last Updated By/Date:** Workshop development team, November 29, 2026
