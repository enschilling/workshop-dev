# Workshop 2: Build AI Agents in Python with Oracle AI Database for RAG and Memory

## Introduction

Workshop 1 measured which OCI Generative AI deployment served each request and verified that the saved LiteLLM route completed a tool exchange. Workshop 2 uses that same route to answer with Oracle AI Database evidence, save the sourcing decision, and reopen the review with current test-plan information.

Estimated Time: 3 minutes during the workshop transition.

### Objectives

- Locate the tested route and confirm it is ready for the Python agent.

### Prerequisites

Complete Workshop 1 or obtain the approved recovery route. Use the same Sandbox, learner identity, and Python workspace.

## Task 1: Check what you saved

1. In your private project workspace, find `state/handoff.json`, `state/policy.json`, and `state/route-check.json`.
2. Confirm that your route check shows the simulation tool call, the tool's return, and the final model answer. Keep the saved policy revision and both gateway traces available for the notebook.
3. If the route is missing or unusable, use the facilitator-approved recovery policy and repeat the [fresh-client verification](../01-03-verify-fallback/verify-fallback.md) before continuing.

## Task 2: Open the notebook

Find `02-rag-memory/Asterion.ipynb` in your assigned Jupyter workspace. Start the fresh kernel when you begin [Workshop 2 Lab 1](../02-01-ground-python-agent/ground-python-agent.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
