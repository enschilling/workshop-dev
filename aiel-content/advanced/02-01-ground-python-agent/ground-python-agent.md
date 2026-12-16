# Workshop 2 Lab 1: Ground the Python Agent

## Introduction

In **Build AI Agents in Python with Oracle AI Database for RAG and Memory**, you reuse the route from Workshop 1. The Python agent retrieves the engineering report using document vectors in Oracle AI Database 26ai, calls a real simulation lookup, and sends the tool result to an on-demand OCI Generative AI model through LiteLLM.

Estimated Time: 25 minutes of the 75-minute workshop

### Objectives

- Reopen the saved LiteLLM policy in a fresh notebook kernel.
- Retrieve report evidence and execute the model's simulation tool call.

### Prerequisites

Use the same Sandbox and extracted Asterion project from Workshop 1. Your notebook kernel, Oracle schema, report embeddings, and Agent Memory store are provisioned in that reservation. Keep your private policy files under `state/`. If the active policy changed, restore the tested recovery policy with the facilitator and rerun the check in [Workshop 1 Lab 3](../01-03-verify-fallback/verify-fallback.md).

## Task 1: Reopen the tested route

1. In Jupyter, open `02-rag-memory/Asterion.ipynb`. Start a fresh kernel for the exercise.
2. Run the first code cell. It loads your checkpoint and sends the same sourcing question through the saved tool group.
3. Match the gateway policy revision and serving OCI deployment to the two traces saved at the end of Workshop 1.

## Task 2: Retrieve the report and run the SQL tool

1. Find the notebook's **Ground the agent in Oracle AI Database** section. Open `advanced_track/database.py` in the project and inspect `Evidence.retrieve`.
2. Identify the learner and case filters, the Oracle `VECTOR_EMBEDDING` call, and the cosine distance used for ranking.
3. Run the grounding cell. Find the `ENG-RPT-01` passage and its source version.
4. Inspect the tool-call ID and `lookup_simulations` output. Follow the tool response back to the model in the continuation. Confirm that the A/B/C rows came from the Oracle SQL tool.
5. Read the answer and compare its cited evidence with the report and the simulation rows.

Continue to [Lab 2](../02-02-compare-durable-recall/compare-durable-recall.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
