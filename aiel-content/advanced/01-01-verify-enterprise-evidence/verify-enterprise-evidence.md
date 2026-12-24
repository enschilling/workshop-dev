# Workshop 1 · Lab 1: Explore Asterion and Verify the Evidence

## Introduction

Before trusting a recommendation, identify what happened on the track. Then separate that observation from simulated performance. You'll inspect the app, find the source documents in Object Storage and confirm which OCI Generative AI project belongs to your reservation.

Estimated Time: 15 minutes

> **Screenshot guide.** The opening screen is from the private Phoenix rehearsal, before the shared racing banner was added. Check the lap chart against your own evidence before running a request.

### Objectives

- Calculate how far the fuel pump exceeded its operating limit.
- Identify the report, specification and test plan supporting the review.
- Locate your project OCID, evidence bucket and prepared structured data source.

### Prerequisites

Complete the [Workshop 1 preview](../01-00-workshop-transition/start-asterion.md). Have the assigned region, compartment, project name, evidence bucket and learner app URL from **View Login Info** or the facilitator's resource list. Keep your reservation notes private.

## Task 1: Read the lap before asking the model

The chart gives you an independent way to judge the model's answer later.

1. Open your Asterion app. Select **Agent journey**. Confirm **Car 01 · Lap 46** and the first stage **Enterprise**.

   ![The Enterprise stage opens with a sourcing question, a Run experiment button and the code panel.](images/01-enterprise.png)

2. Read **Try this request**. It asks which design should advance for sourcing. Before running it, inspect the peak and operating limit on the chart.

   ![Car 01 pump reaches 138 degrees Celsius on lap 46 against a 125 degree limit](../02-01-open-routing-app/images/pump-lap-46.png)

3. Subtract the limit from the observed peak. Keep your result as a check on the Race Engineer’s evidence and the **Pump chart** request in Workshop 2.
4. Under **Your build journey**, select **Code**, then **Full code**. Find the document and SQL branches. Managed document search supplies passages. A separate structured store translates a request into SQL for a governed view. The app validates the query and uses a database tool to retrieve measurements.
5. Leave the experiment ready to run after the next lab's sync. If a banner says **Local preview · Simulated responses**, you are viewing a rehearsal. Use the assigned live app for verification against OCI.

**Expected result:** The pump reached 138 °C against a 125 °C limit, an excess of 13 °C. The chart establishes a problem but contains no comparison of replacement parts.

**If needed:** If the app opens a saved review instead of the journey, open the original app URL from your reservation. If **Enterprise** is already complete, keep the tab and ask the facilitator to check your starting state.

## Task 2: Verify the private source files

A correct search on the wrong dataset can produce a convincing answer. Check the bucket before you connect it to search. Later you’ll trace each specialist’s conclusion back to one of these records or to a simulation row.

1. Open the OCI Console from the same reservation. In the region selector at the top, select the region shown in your resource list.
2. Open the navigation menu. Select **Storage**, then **Buckets** under **Object Storage & Archive Storage**.

   ![Follow Storage to Buckets in the Console navigation menu.](images/oci-open-buckets.gif)

3. Under **Applied filters**, select **Compartment** and choose your reservation compartment. Open the bucket named in your resource list. Save its name in your private notes.
4. Select **Objects**, clear any old name filter and open `evidence/`. Match all three filenames to the table. Leave `release/` and `workshop/` untouched.

   ![On the Objects tab, open evidence to find the engineering report, specification and test plan.](images/oci-find-evidence.gif)

   | Document | Question to ask |
   |---|---|
   | `ENG-RPT-01.pdf` | What did the sensors record, and when? |
   | `SPEC-B.pdf` | Which thermal limit and mass rule govern sourcing? |
   | `TP-B-01.pdf` | Which checks must be completed before release? |

5. Open the actions menu for `ENG-RPT-01.pdf` and select **Download** if permitted. Compare the report to the chart. Repeat for `SPEC-B.pdf`. Find the rule that filters designs for eligibility before comparing mass.

**Expected result:** The bucket contains three engineering PDFs. You can explain why telemetry alone cannot authorize sourcing or release.

**If needed:** Check your region, compartment and object prefix. If a file is absent, ask the instructor to verify the supplied dataset. Leave bucket access private and avoid adding another copy.

## Task 3: Match the project and the two evidence paths

The app needs a project identifier and a document store identifier. Each identifies a different resource.

1. Open the navigation menu. Choose **Analytics & AI** and locate **AI Services**. Select **Generative AI**.

   ![Find Generative AI under AI Services in Analytics and AI.](images/oci-open-generative-ai.gif)

2. Expand the service navigation if it is collapsed. Select **Projects** and recheck the **Compartment** filter. Open the assigned project and check that its state is **Active**.

   ![Projects and Vector stores are separate entries in the Generative AI navigation.](images/oci-project-and-stores.png)

3. On **Details**, select **Copy** beside **OCID**. Save the full value as **Project OCID** in your private notes. The configuration script uses it to identify the project.

   ![On the project Details tab, Copy is beside the OCID under General information.](images/oci-project-ocid.png)

4. Return to **Generative AI** using the back arrow in the service navigation. Select **Vector stores** and choose your assigned compartment. Compare **Store type** and **State**. The **Structured Data** store should be **Active**. The **Unstructured Data** store holds documents and may still be empty before Lab 2.

   ![The two store types appear on separate rows. This example shows the document store after indexing.](images/oci-store-types.png)

5. Open the structured store. Compare its OCID with your resource list, then select **Sync connector**. Locate **Querying connection id** and **Enrichment connection id**. Enrichment describes the approved view to the service. The querying connection reads the measurements. Leave both settings unchanged.

   ![Sync connector shows separate querying and enrichment connections.](images/oci-structured-connector.png)

6. If the page shows only **Active**, ask the facilitator to confirm enrichment for `ASTERION_GOLD_SIMULATIONS`. Lab 2 tests that view with a live question. Keep the structured store OCID separate from the document store ID beginning with `vs_`.

**Expected result:** You have the project OCID and bucket name. You can identify which store handles simulation queries and which resource needs the PDFs.

**If needed:** If enrichment is incomplete or the structured store is missing, give the facilitator the reservation name and status. Continue inspecting the documents while the facilitator checks the prepared connection. Avoid creating a second store.

## Completion check

State the lap and temperature excess. Show where you found the source files and confirm that your notes contain the bucket name and project OCID. These are the first two inputs for the connection script.

[Next: Workshop 1 · Lab 2: Ground the Asterion Agent](../01-02-build-asterion/build-asterion.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from WMS 12107 Construction Engineering evidence and semantic-store exercises. See [listing Object Storage objects](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/managingobjects_topic-To_list_objects_in_a_bucket.htm) and [using a vector store](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-vector-store.htm).
