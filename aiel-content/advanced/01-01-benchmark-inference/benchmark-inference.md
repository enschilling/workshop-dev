# Workshop 1 Lab 1: Verify Evidence and Create the Structured Store

## Introduction

In **Optimize AI Inference Cost and Performance with LiteLLM on OCI**, you launch an Asterion engineering review app and compare routing configurations on the same engineering requests. The app reads PDF passages from OCI Generative AI and simulation rows from a governed Oracle AI Database view. LiteLLM selects the OCI deployment that generates the answer.

The managed unstructured store lets the Launch app search its small PDF collection without a custom embedding pipeline. The structured semantic store helps the app generate SQL against the governed simulation view. The resulting rows still come from Oracle AI Database. Keep those two evidence paths fixed as you change the inference route. In Workshop 2, you’ll use the same engineering sources and implement retrieval and memory in the Python agent. [OCI Generative AI vector stores](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-vector-store.htm)

Estimated Time: 20 minutes of the 75-minute workshop.

### Objectives

- Verify the project, evidence bucket, and three indexed Asterion PDFs in your reservation.
- Create a structured semantic store and confirm that its database connections and enrichment are ready for the app.

### Prerequisites

Open the assigned Sandbox. Use the supplied project and vector store details, Database Tools connections, and the facilitator’s finished reference app.

## Task 1: Explore the finished app

Spend the first five minutes in the facilitator's **Finished reference app**.

1. Select **Pump chart** under **Try a prompt** and click **Send**. Find 138 °C at lap 46 and the 125 °C limit in the displayed chart.
2. Select **Sourcing recommendation**. Expand **Engineering evidence** and see which passage and simulation rows the app supplied to the model.
3. Find the deployment ID and gateway call ID under **Inference metrics and gateway trace identifiers**. You will use those values to identify the serving deployment during your own tests.

## Task 2: Verify the Terraform resources

Open the assigned region and the reservation compartment in the OCI Console. These resources are provisioned before class.

1. In **Generative AI**, open **Projects** and find the project named for your Asterion reservation. Verify it is **Active** and keep the project OCID from the resource list.
2. In **Object Storage**, open the reservation's private evidence bucket. Check that it contains `ENG-RPT-01.pdf`, `SPEC-B.pdf`, and `TP-B-01.pdf`. The report captures the pump event. The specification records the design comparison and sourcing rule. The test plan defines the checks required before engineering release.
3. In **Generative AI → Vector stores**, open the unstructured evidence store from the resource list. Verify it is **Completed**, with three completed files. Check their names under **Files**, then match the store's `vs_` ID to the one supplied for Launch.
4. If ingestion is still running, keep the resource IDs and ask the facilitator to check the existing ingestion. Use the reservation's prepared workspace once the three files are complete.

## Task 3: Create the structured semantic store

1. In **Generative AI → Vector stores**, select **Create vector store** in your reservation compartment.
2. Enter `asterion-simulations-semantic` as the name. Choose **Structured data** and **OCI Database tool**.
3. Enter the **Database Tools Enrichment connection OCID** and **Database Tools Query connection OCID** from your Sandbox Resource List. Select the assigned Asterion schema. Select **On create** for enrichment.
4. Test both connections, then create the store. Wait until the store is **Active** and semantic enrichment is complete. The Asterion schema exposes `ASTERION_GOLD_SIMULATIONS` to the semantic store.
5. Copy the full structured semantic store OCID from its details page. It begins with `ocid1.generativeaisemanticstore`. Keep it with the project OCID and unstructured vector store ID in your reservation notes.

[Oracle documentation for creating vector stores](https://docs.oracle.com/en-us/iaas/Content/generative-ai/create-vector-store.htm)

Continue to [Lab 2](../01-02-edit-routing-policy/edit-routing-policy.md).

## Acknowledgements

This lab adapts the WMS 12107 Construction Engineering evidence and semantic-store exercises from Oracle LiveLabs.
