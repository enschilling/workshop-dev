# Workshop 2: Build AI Agents in Python with Oracle AI Database for RAG and Memory

## Introduction

The Foundation team built an AIDP flow over the Asterion case. In this workshop, you build the Python version using the same case and source IDs. Workshop 1 showed how to ground a hosted app with OCI Generative AI retrieval services and change its inference route in LiteLLM. Here you’ll control the evidence queries and review state directly in Oracle AI Database 26ai and continue to use OCI for model inference. [Oracle AI Database 26ai feature highlights](https://docs.oracle.com/en/database/oracle/oracle-database/26/nfcoa/intro_feature_highlights.html)

Estimated Time: 3 minutes during the workshop transition.

### Objectives

- Locate the Workshop 1 Proxy evidence and the checkpoint used by the current notebook.
- Identify the common Asterion evidence used by the AIDP flow and the Python agent.

### Prerequisites

Complete Workshop 1 or obtain the approved recovery route. Use the same Sandbox, learner identity, and Python workspace.

## Task 1: Check what you saved

1. In the Launch workspace, open `state/launch-route-check.json`. Confirm that it shows the simulation call, returned rows, final model answer, and both LiteLLM deployment IDs. Keep it with your routing notes. See the [fresh-client verification](../01-03-verify-fallback/verify-fallback.md).
2. In the Jupyter workspace, confirm the facilitator has supplied the notebook-compatible `state/handoff.json` and its referenced policy file. Use the approved recovery route if the notebook checkpoint is missing.
3. Check that the notebook uses case `ASTERION-R1`. The expected engineering sources include `ENG-RPT-01`, simulations `SIM-A` through `SIM-C`, and `TP-B-01`.

## Task 2: Open the notebook

Find `02-rag-memory/Asterion.ipynb` in your assigned Jupyter workspace. Start the fresh kernel when you begin [Workshop 2 Lab 1](../02-01-ground-python-agent/ground-python-agent.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
