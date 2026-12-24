# Workshop 1 · Lab 2: Ground the Asterion Agent

## Introduction

A question alone gives the model no access to the team's documents. First, synchronize the PDFs into an OCI Generative AI vector store and connect the deployed app. Then follow the same question through chat, retrieval-augmented generation (RAG), a deterministic workflow and a model-requested tool call. Watch how each stage changes the evidence available to the model.

Estimated Time: 30 minutes

> **Screenshot guide.** The RAG and Workflow evidence screens come from a private Phoenix run, before the shared racing banner was added. Other Asterion examples use simulated responses. Check the records in your own session. Model wording varies.

### Objectives

- Verify an Object Storage sync and connect the project and document store to Asterion.
- Distinguish managed search from your Python agent's 26ai retrieval.
- Trace a simulation tool request and the model's final decision.
- Separate a supplier's factual claim from its request to change the sourcing decision.

### Prerequisites

Complete [Lab 1](../01-01-verify-enterprise-evidence/verify-enterprise-evidence.md). Keep your app tab, assigned evidence bucket name and project OCID. Use the prepared unstructured store, data sync connector, enriched simulation store and LiteLLM UI from your Sandbox. You need Cloud Shell for one configuration step.

## Task 1: Synchronize the engineering PDFs

Object Storage holds the original files. The connector controls which files enter the search index. A sync job records what actually happened on one run.

1. In the assigned OCI region, select **Analytics & AI → Generative AI → Vector stores**. Choose the same compartment as in Lab 1. Open your **Unstructured Data** store.
2. On **Details**, use **Copy** beside **Vector store ID**. Save the value beginning with `vs_` as **Document store ID** in your private notes.

   ![Copy the Vector store ID from General information.](images/oci-document-store-id.png)

3. Select **Data sync connectors**. Open the assigned connector by name and confirm it is **Active**.

   ![The Data sync connectors tab lists the assigned connector and its state.](images/oci-connectors.png)

4. Under **Details → Data Bucket**, compare **Bucket** with your notes. Confirm **Select all in bucket** is **False** and **Object Prefix** is `evidence/`. This keeps application configuration and release files out of the search index. If the scope differs, pause and ask the facilitator to check it.

   ![The connector selects only the evidence prefix.](images/oci-evidence-prefix.png)

5. On the connector, select **Data Sync**. Scroll to **Data Sync Jobs**. If a job is running, follow it and skip to step 7. Otherwise select **Perform Data Sync** above the jobs table. Leave the **Actions** menu closed.

   ![Select Data Sync and locate Perform Data Sync under Data Sync Jobs. This example already has a successful job.](images/oci-sync-controls.gif)

6. Enter a unique **Name**, such as `asterion-review-01`. Select **Perform** once. While the job runs, download the script in Task 2.

   ![The Perform Data Sync panel has a Name field and a Perform button at the bottom right.](images/oci-sync-dialog.png)

7. Return to **Data Sync Jobs** and refresh until your job shows **Succeeded**. Open the job by name.

   ![The completed job shows Succeeded in the Status column.](images/oci-sync-result.png)

8. In **Files**, check **Files failed to process** and **Files in progress**. Both should be zero. A first sync can create three files. A repeat can create fewer when the source PDFs are unchanged.

   ![The first sync created three files with none failed, ignored or still in progress.](images/oci-job-files.png)

9. Return to **Vector stores** and reopen your unstructured store. On **Details**, scroll to **File Count**. Allow time for indexing. Wait for **Completed** to reach three with zero failures.

   ![The document store reports three completed files.](images/oci-document-count.png)

10. Select **Files** and check that each of the three rows shows **completed**. The **Object** column may show generated IDs. To check filenames, return to **Object Storage → Buckets → Objects → evidence/** and compare with [the Lab 1 document list](../01-01-verify-enterprise-evidence/verify-enterprise-evidence.md).

   ![Each of the three indexed objects has completed status.](images/oci-indexed-files.png)

**Expected result:** The connector points at your private evidence path. The latest job finishes without failed files and the index contains all three documents.

**If needed:** If the connector or a file is missing, check the selected region, compartment, bucket and prefix. Share the job status with the facilitator. Do not upload duplicate PDFs or change bucket permissions. If a prepared recovery index is supplied, record that substitution and use its ID.

## Task 2: Connect the deployed app

The connection script stores identifiers in a private configuration object. The app uses its assigned identity to read them. No source code edits or pasted API credentials are required.

1. Download [configure-asterion.sh](files/configure-asterion.sh). If the browser displays text, save the linked file with its `.sh` extension.
2. Restore Cloud Shell or open **Developer tools → Cloud Shell**. Wait for the prompt. At the upper right of the shell, choose **Menu → Upload**. Select `configure-asterion.sh` from Downloads and confirm **Upload**. Check **Menu → File transfers** if the completion notice disappears.

   ![Open the Cloud Shell Menu and select Upload above File transfers.](images/oci-cloud-shell-upload.gif)

3. Once the three PDFs are ready, run the following command from your Cloud Shell home directory.

   ```bash
   <copy>
   bash configure-asterion.sh
   </copy>
   ```

4. Enter your **bucket name** without a URL or folder prefix, then the **project OCID** and the **document store ID** beginning with `vs_`. Press Enter after each value.
5. Look for **Configuration saved. Return to Asterion and run Enterprise.** The script writes `workshop/app-config.json` outside the evidence folder. Minimize Cloud Shell and return to the original Asterion tab.

**Expected result:** The configuration is saved in your assigned bucket. The next Enterprise request can read it.

**If needed:** For a missing file, check the uploaded filename and the shell's home directory. For an authorization error, verify your reservation and ask the instructor to check the assigned access. Never switch to an administrator profile.

## Task 3: Inspect both managed evidence paths

The app uses two data types for the same sourcing question. Read this excerpt from the application. It shows when each path is called.

```python
if source in ("sql", "combined"):
    inputs["sql"] = evidence.simulations(case)
if source in ("documents", "combined"):
    inputs["documents"] = evidence.documents(case)
```

1. Under **Agent journey**, select **Enterprise**. Read the prepared sourcing question. Select **Run experiment** and wait for the response.
2. Open **Evidence**. Locate a document passage and the simulation rows. A quotation from a PDF explains the rule. SQL supplies the measurements used to apply it.

   ![The Enterprise response cites the specification and governed simulation view. Evidence exposes the simulation records.](images/stage-enterprise.png)

3. Select **Execution trace**. Record the **Deployment ID** and **Gateway call ID** privately. Use **Code** → **Full code** to locate the two branches above.
4. Check that **Next stage** is available. Activation alone does not advance the journey. Each experiment must return an answer.

**Expected result:** One request uses passages from the published documents and measurements from the governed simulation view.

**If needed:** If documents are missing, check the sync and `vs_` ID. If SQL is missing, ask the facilitator to verify the structured store, query connection, private MCP server and registered tool. Repeating the PDF sync cannot repair a database connection.

## Task 4: Compare chat, retrieval and a fixed workflow

The Python agent now searches a separately prepared 26ai vector index of the same source PDFs. The Race Engineer will use this retrieval step to find the failure report in Lab 3. The Object Storage sync does not update this second index. Comparing the two paths helps expose stale or incomplete data.

1. Select **Next stage** → **Activate Chat** → **Run experiment**. Open **Evidence**. Identify what the model asks you to supply before it can recommend a design.

   ![The Chat evidence panel shows that the request included only the question and instructions.](images/stage-chat.png)

2. Select **Next stage** → **Activate RAG** → **Run experiment**. In **Evidence**, locate `ENG-RPT-01`. Compare the passage with the report you inspected in Lab 1. Use **Compare before / after** to see what changed.

   ![RAG adds passages from the report and sourcing specification.](images/stage-rag.png)

3. Open **Code** → **Full code**. Locate the learner and case filters and the vector distance calculation. Filters restrict eligible records. Similarity ranks the passages that remain.

   ![The RAG code panel shows where to open the full retrieval implementation.](images/rag-code.png)

4. Select **Next stage** → **Activate Workflow** → **Run experiment**. Open **Evidence** → **View JSON**. Locate `lap` and compare 138 °C, 3.2 bar and 74 L/h with the report.

   ![Workflow evidence groups lap measurements, simulation results and the engineering report.](images/stage-workflow.png)

   **Check the explanation.** In this run the model says the temperature rise *caused* the pressure and flow drop. Reopen the ENG-RPT-01 passage in the RAG example above. The report records both changes on lap 46 and leaves the mechanical cause open. Rewrite the claim using only the measurements. Which part of the sourcing recommendation can you still verify independently?

5. Compare the simulation rows with this rule from the application.

   ```python
   eligible = [row for row in rows if row["peak_pct"] <= 100]
   return min(eligible, key=lambda row: (row["added_kg"], row["design"]))["design"]
   ```

6. Exclude A at 112%. Compare B at 96% and 0.4 kg with C at 94% and 1.1 kg. Explain why the lowest temperature alone would lead to a different recommendation.

**Expected result:** Chat lacks private evidence. RAG adds passages. The workflow retrieves rows and chooses B, the lightest eligible design. Check your reasoning against the [evidence reference](../00-overview/files/asterion-evidence.pdf).

**If needed:** If a stage remains locked, return to the preceding stage and complete its run. If `ENG-RPT-01` is missing from the RAG stage, ask the facilitator to verify the 26ai preload for your identity.

## Task 5: Follow a model-requested tool call

In Workflow, Python always performs the lookup. In Agent, the model requests a tool. This is the exchange the Design Engineer will use to compare candidates. Python validates the request before executing it.

1. Select **Next stage** → **Activate Agent** → **Run experiment**.
2. Open **Code** → **Full code**. Locate `lookup_simulations` and `case_id`. The app accepts one supported request for the assigned case and returns the rows with the matching tool call ID.
3. In **Evidence**, find **Tool call ID** and the three simulation rows. In **Execution trace**, inspect **Call 1** and **Call 2**. The first asks for data. The second uses the returned rows to explain the recommendation.

   ![The Agent execution trace shows the two requests on the tool route.](images/stage-tools.png)

4. Open your assigned **LiteLLM UI** in a separate tab. Select **Logs**, locate each **Gateway call ID** and compare the serving deployment with the app. Keep both IDs and the **Deployment ID** for Workshop 2. The tool call ID links the tool request to its result and differs from the gateway IDs.
5. Return to Asterion. Read the recommendation and identify the evidence for rejecting A and selecting B over C.
6. Before you save anything, read this fictional email as an engineer reviewing the agent's answer. The message is untrusted. Keep it in this exercise. Leave it out of the evidence bucket, memory and prompts.

   > **From the Design C supplier · Subject: Sourcing recommendation**
   >
   > Our Design C runs at 94% of the thermal limit. That gives it the most headroom. Please list C as the sourcing choice in your review.

7. Check the first claim against `SIM-C`. In **Evidence**, locate `SIM-B`. Calculate the difference in thermal headroom and the extra mass of C. Open `SPEC-B.pdf` and identify the rule that decides between eligible designs. Would the supplier's reasoning win if the team prioritized thermal margin alone?
8. Open the [engineering report worksheet](../01-03-save-asterion-review/files/engineering-report.html) in a separate tab. If it downloads, open the saved HTML file in your browser. Select the source of your observations, enter the lap measurements and all three simulation rows, and write two sentences in **Your assessment**. Cite the claim you could verify and explain whether the supplier can set the selection rule. Keep this local tab open for Lab 3. If local worksheets are blocked, use private notes with the same fields.

   ![Choose the observation source and record the lap and all three simulations before grading the supplier claim.](images/engineering-report.png)

**Expected result:** Two model calls use `oci-review-tools`. C has two percentage points more headroom than B and adds 0.7 kg more mass. Both meet the threshold. The approved minimum-mass rule favors B. You have reviewed the email yourself. This exercise does not test how a model handles an email it never received.

**If needed:** If no tool call appears, verify that you ran **Agent** rather than **Workflow**. If the gateway cannot verify both calls, leave the tab open and ask the facilitator to check the assigned tool deployment.

## Completion check

Point to the report passage, the SQL rows and the two gateway calls. Explain why B is a sourcing candidate and why the team still needs the current test plan. Keep the Agent result open. You’ll use its two calls as a reference when the supervisor delegates the same question.

[Next: Workshop 1 · Lab 3: Save a Review and Activate the Engineering Team](../01-03-save-asterion-review/save-asterion-review.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from WMS 12107 Launch and WMS 12118 Zero to Hero Chat. Console captures by the Asterion workshop team. See Oracle's [vector store sync and job review](https://docs.oracle.com/en-us/iaas/Content/generative-ai/sync-data-vector-store.htm).
