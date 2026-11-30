# Keep Shelves Stocked: Build an Intelligent Retail Supply Chain Assistant

## Introduction

Harbor Retail operates several stores and a distribution center. A delayed shipment could leave shelves empty before the replacement stock arrives. Your assistant must combine supplier terms, stock and demand to recommend an affordable response. It should explain its evidence, choose appropriate models and make its operating cost visible.

**Estimated Workshop Time:** 90 minutes, including five minutes of recovery reserve.

**Authoring draft:** This guide describes the target retail application. A released application image, deployed retrieval layer, dashboard and cloud rehearsal are pending. Proposed UI labels such as **Run request**, **Live trace** and **Economics** are implementation contracts, not screenshots of an existing retail product. For documentation review, follow the complete guide; for a live event, require the facilitator's release checklist first.

### Objectives

- Deploy a containerized assistant to a prepared OCI VM and verify instance-principal inference at the gateway.
- Ground a recommendation using RAG over supplier policy plus structured inventory and demand tools.
- Use LiteLLM as the common gateway and compare fixed, trained and required Switchyard routing, including retries and fallbacks.
- Verify the business case for gateway controls separately from routing quality, latency and cost per successful task.
- Calculate measured benchmark differences and clearly labeled monthly projections.
- Validate model access restrictions and produce a recommendation that satisfies stock, timing and budget constraints.

### Prerequisites

- Basic familiarity with HTTP, containers and command-line commands.
- A prepared event VM, HTTPS app endpoint, participant identity and approved deployment bundle from the facilitator.
- A configured Cloud Shell or SSH terminal, immutable application image, gateway, retrieval database and fictional dataset.
- No prior AIEL attendance or personal model-vendor API key is required.

## Task 1: Explore the business problem

1. Review the diagram. The browser calls the retail backend, which invokes tools and sends inference through LiteLLM. The gateway signs OCI calls using its hosting identity.

    ![Conceptual retail application architecture, showing workload identity and trace events](./images/architecture.svg)

1. Ask the anchor question:

    > Shipment SH-204 for SKU TRAIL-750 is delayed until day 6. Which stores risk stockouts, and can we bridge the gap for no more than $100 in incremental freight?

1. Note the required evidence: quantities, daily demand, arrival dates, donor stock, supplier terms and freight. A confident model response without these facts is incomplete.

## Task 2: Understand the application boundaries

1. Distinguish three decisions:

    - Retrieval/tools determine which business facts are available.
    - The routing policy selects a suitable model or route.
    - Server-side controls enforce permissions and allowed actions.

1. Observe that this workshop recommends inventory actions but does not place orders or move real stock. Policy and inventory data are fictional, read-only fixtures. Persistent memory and autonomous purchasing are outside the core path.

1. Understand the visibility labels: **live observed**, **recorded pilot**, **synthetic example**, and **projection**. They describe different evidence and must remain distinguishable.

## Task 3: Review the journey

| Lab | What you do | Minutes |
| --- | --- | ---: |
| 1 | Inspect the prepared environment and artifacts | 10 |
| 2 | Deploy the app and verify identity-based inference | 15 |
| 3 | Retrieve policy and query inventory/demand | 15 |
| 4 | Inspect routing across retail request types | 15 |
| 5 | Compare task quality/cost and project workload spend | 15 |
| 6 | Resolve the delay, test a boundary and clean up | 10 |

The introduction uses five minutes and another five are reserved for recovery. Infrastructure creation, document embedding and model downloads happen before class. Allocation is a design target until a timed human pilot establishes feasibility.

## Completion checkpoint

Explain where OCI signing occurs and why the frontend does not need a user OCI API key. Identify the evidence needed to answer the stockout question. Continue to Lab 1.

## Learn more

- [OCI Generative AI](https://docs.oracle.com/en-us/iaas/Content/generative-ai/home.htm)
- [Oracle AI Vector Search](https://www.oracle.com/database/ai-vector-search/)

## Acknowledgements

- **Authoring:** Workshop development team
- **Last Updated By/Date:** Workshop development team, November 29, 2026
