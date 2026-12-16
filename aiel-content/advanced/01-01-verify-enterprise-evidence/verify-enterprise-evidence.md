# Workshop 1 Lab 1 — Verify OCI Enterprise AI Evidence

## Introduction

In **Build AI Agents in Python with Oracle AI Database for RAG and Memory**, you build one Asterion engineering review app. Start by giving it a managed path to the private Asterion PDFs and a governed simulation view. The unstructured vector store handles document ingestion and search. The structured semantic store generates SQL from the view semantics, and Oracle AI Database supplies the rows. These same paths will remain fixed for the Workshop 2 model routing experiment. [OCI Generative AI vector stores](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-vector-store.htm)

Estimated Time: 20 minutes of the 75-minute workshop.

### Objectives

- Verify the project, evidence bucket, and three indexed Asterion PDFs in your reservation.
- Create a structured semantic store and confirm that its database connections and enrichment are ready for the app.

### Prerequisites

Open the assigned Sandbox. Use the supplied project and vector store details, Database Tools connections, and the facilitator’s finished reference app.

## Task 1: Explore the finished app

Spend the first five minutes in the facilitator's **Finished reference app**.

1. Open **Agent journey**. Run **OCI Enterprise AI** and inspect its two evidence paths.
2. Run **Saved review** using the facilitator's sample review link. Inspect the selected design, current test plan, and the two release checks.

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

6. If enrichment is still pending when Lab 2 begins, use the facilitator's enriched recovery store for the same reservation schema. Record the store OCID you actually use.

[Oracle documentation for creating vector stores](https://docs.oracle.com/en-us/iaas/Content/generative-ai/create-vector-store.htm)

## Check your work

You have an active project, three completed document files, and an enriched structured store. Keep both store IDs and the project OCID with your private Launch configuration.

Continue to [Lab 2](../01-02-build-asterion/build-asterion.md).

## Acknowledgements

This lab adapts the WMS 12107 Construction Engineering evidence and semantic-store exercises from Oracle LiveLabs.
