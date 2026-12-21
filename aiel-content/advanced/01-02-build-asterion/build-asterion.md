# Workshop 1 Lab 2 — Build the Asterion Agent

## Introduction

Launch the Asterion app using the Construction Engineering Launch pattern from WMS 12107. Its Agent journey follows the WMS 12118 Zero to Hero Chat: click a stage, run it, and inspect **Code**, **Evidence**, and **Execution trace**. The included notebook uses the same Python functions as the browser.

Estimated Time: 30 minutes.

### Objectives

- Launch the unified Asterion app and execute its learner-scoped SQL tool.

### Prerequisites

Your assigned Sandbox, ready Enterprise AI stores from Lab 1, and the provisioned Python workspace.

## Task 1: Launch the app

1. In the Sandbox, open the prepared Python workspace and LiteLLM UI. Verify that **Model Management** lists `oci-review-tools` with one tool-capable on-demand OCI deployment. Keep its model and settings fixed throughout this workshop.
2. From the extracted [Asterion Launch package](files/asterion-launch.zip), use your assigned reservation configuration and the structured store OCID you created.

    ```bash
    <copy>
    python launch.py --reservation reservation.json --semantic-store '<structured-semantic-store-ocid>'
    </copy>
    ```

3. Wait for the Container Instance to become **Active**. Open the printed **Browser URL** and keep the instance OCID in your private notes. If Launch fails, share the error and OCID with the facilitator before rerunning it.
4. In **Agent journey**, start at **Enterprise** and click **Run experiment**. A successful run unlocks the next stage. Keep this tab open through both workshops so it retains your progress. Under **Evidence**, find the PDF passages, the governed simulation view, and the returned rows. Verify the reservation's managed retrieval path before starting the Python agent.

## Task 2: Add grounding and a workflow

1. Click **Next stage**, then **Activate Chat** and **Run experiment**. Note the evidence requested by the model.
2. Choose **RAG**, click **Activate RAG**, and run the same sourcing question. Verify `ENG-RPT-01` in Evidence. Open the notebook `asterion-journey.ipynb` and run through **Vector retrieval**. Find the learner and case filters before the cosine-distance ranking. Change the notebook's probe question to “What happened to the pump at lap 46?” and inspect the passage order. Restore the original sourcing question before running Agent tools.
3. Activate **Workflow** and click **Run experiment**. Inspect **Evidence** for lap 46 and the three simulation rows. A exceeds the 100% limit at 112%. B and C qualify, and B advances for sourcing because it adds 0.4 kg versus 1.1 kg for C.

In **Workflow**, open **Evidence → View JSON** and find `lap`. Compare the pressure and flow with the report. Use the [Advanced evidence reference](../00-overview/files/asterion-evidence.pdf) to check your interpretation after the run.

## Task 3: Let the model call the tool

1. Select **Agent**, click **Activate Agent**, and run the experiment. Compare the two calls in **Execution trace**. In **Evidence**, find the simulation tool call ID and the SQL rows that Python returned to the model.
2. In LiteLLM **Logs**, match both gateway call IDs and deployment IDs. Check the configured upstream OCI model. The response model field can contain the public group alias.
3. Confirm that the answer recommends Design B and cites the engineering evidence. Keep the app open for the saved-decision exercise.

## Check your work

The tool returns three SQL simulation rows. Both gateway calls resolve to the reserved tool-capable deployment.

Continue to [Lab 3](../01-03-save-asterion-review/save-asterion-review.md).

## Acknowledgements

This lab adapts WMS 12107 Launch and the WMS 12118 Zero to Hero Chat journey.
