# Workshop 1 · Optional Lab: Deploy Asterion in Your Own Tenancy

## Introduction

**During the event, skip to [Workshop 2](../02-00-workshop-transition/workshop-transition.md).** This take-home lab is outside the timed track. You will install the app on your laptop and connect it to resources in a personal OCI tenancy. You can also try the browser journey with simulated responses if you have no approved cloud environment.

Estimated Time: 120 minutes

Allow additional time for permissions, networking, provisioning and indexing. This estimate assumes an available gateway and approved database access.

> **Screenshot guide.** These Asterion screenshots come from a local rehearsal with simulated responses. Use your own session to verify the results.

### Objectives

- Provision an isolated evidence project, private dataset and database through OCI Resource Manager.
- Load and verify the 26ai data, configure managed retrieval and connect a local app.
- Verify a review, account for resource ownership and remove the disposable environment.

### Prerequisites

- Python 3.12, a terminal, a browser, a text editor and a private workspace on your laptop.
- For the live path, your own OCI tenancy, compartment and OCI SDK profile with approved access to Resource Manager, Object Storage, Generative AI, Database Tools, database resources and the necessary Vault secrets. Use a region with the required services and model access.
- An approved private network path from your laptop to the database and an HTTPS LiteLLM gateway. Use a VPN or approved private connectivity. The personal stack omits the classroom servers and does not create this gateway, IAM policies, shared network or Vault.
- A database owner who can prepare the isolated schema and credentials, plus an authorized operator for managed stores and the sync connector. If you own these roles, use your approved processes.
- Review potential database compute, storage, network, indexing, model usage and gateway charges first. Confirm spending limits and schedule cleanup. Never reuse the event reservation, keys, private links or learner data.

## Task 1: Inspect the package and choose a path

A local browser can exercise the workflow without reaching any live services. Check your installation before incurring cloud charges.

1. Download the [complete sample app](../01-02-build-asterion/files/asterion-launch.zip) and get the separate `asterion-orm.zip` from the personal deployment download supplied by your facilitator. Use the personal stack only. You can finish the local preview while waiting for the stack download. Extract only the sample app into a private working directory. Keep the Resource Manager ZIP intact.
2. Open the extracted `asterion-launch` directory. Find `personal.py`, `reservation.example.json`, `requirements.txt`, `journey/` and `assets/`. Read the sample app’s `README.md` before starting your local preview.
3. Open a terminal in this directory. Create and activate a virtual environment using the block for your laptop.

   **macOS or Linux**

   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   **Windows PowerShell**

   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

4. Start the local rehearsal and open the local app at `http://127.0.0.1:8818` in a browser.

   ```bash
   python -m uvicorn rehearsal:app --host 127.0.0.1 --port 8818 --no-access-log
   ```

5. Check for the simulated-response banner. Select **Run experiment**. Keep this process running while you explore the rehearsal.

   ![The Local preview banner identifies a rehearsal before you run the Enterprise experiment.](images/01-enterprise.png)

6. If you only want to explore the UI, follow the browser portions of Labs 2 and 3 in rehearsal mode. Skip OCI operations, external log checks and the remaining deployment tasks. Mark results simulated. When finished, stop the rehearsal with **Ctrl+C** and close its browser tab. Continue to Task 2 only for a live deployment.

**Expected result:** The browser opens on your machine. The local rehearsal demonstrates navigation without proving database access or model behavior.

**If needed:** Check that the terminal is in the directory containing `requirements.txt` and `python --version` reports 3.12. If activation is restricted, use the virtual environment's Python executable directly. Do not weaken system execution policies.

## Task 2: Provision the personal stack

Resource Manager tracks the cloud resources it creates. Check the plan before committing to an allocation.

1. Stop the rehearsal with **Ctrl+C** and close its browser tab. Sign in to your own OCI Console. Verify the tenancy name, region and target compartment. Have the tenancy and compartment OCIDs available. Confirm the Resource Manager execution identity has the necessary permissions.
2. Open the navigation menu, choose **Developer Services** → **Resource Manager** → **Stacks**, and select your compartment.
3. Select **Create stack** → **My configuration** → **.Zip file**. Upload `asterion-orm.zip`. Give the stack a recognizable personal name. Select the Terraform version matching the archive's `required_version` constraint. Choose **Next**.
4. On the variables page, set the following values. Use identifiers from your own tenancy. Keep private keys and password values out of the stack.

   | Input | Value |
   |---|---|
   | `delivery_mode` | `personal`. Verify this before proceeding. |
   | `ociTenancyOcid`, `ociCompartmentOcid`, `ociRegionIdentifier` | Verified target tenancy, compartment and canonical region identifier. |
   | `resId` | Unique lowercase label such as `my-asterion-01`. |
   | `expires_at` | Planned UTC end time in RFC 3339 format ending in `Z`. Schedule a reminder. A tag alone does not remove resources. |
   | `existing_database_id` | Approved available 26ai database OCID for reuse. Leave blank only if you are creating a new database. |
   | `ociPrivateSubnetOcid`, `database_nsg_id`, `db_admin_secret_id` | For a new database, use the approved private subnet, matching network security group and Vault secret OCID for its administrator password. |
   | `database_ecpus`, `database_storage_gb` | For a new database, confirm the approved size, quota and price before continuing. |
   | `inventory_verified` | Set true only after the owner verifies the target, access, dependencies, network, quota and cost. |

5. Select **Next**, review your settings and leave **Run apply** unchecked. Choose **Create**. Open the stack and choose **Plan**. Follow the job to completion and inspect its planned additions.
6. Confirm the plan includes the private bucket, three PDFs, configuration object and Generative AI project. Expect a database addition only if requested. Stop on any unrecognized replacement, removal or classroom compute.
7. With owner approval, open the stack, choose **Apply**, and under **Apply job plan resolution** select the exact successful plan you reviewed. Confirm **Apply**. When the job succeeds, record `project_id`, `bucket`, `namespace`, `database_id`, `memory_store_id` and `database_ownership` from the outputs.
8. Run a second plan and inspect any differences. In **Storage** → **Buckets**, open your bucket's **Objects** tab and verify the three PDFs under `evidence/`.

**Expected result:** Your own project and private evidence are available. The database is available and its ownership is explicit. A repeat plan has no unintended changes.

**If needed:** Inspect the failed job's logs, the selected region and Resource Manager permissions. Resolve the issue against the same stack. Do not create duplicate stacks or switch to public networking to work around access errors.

## Task 3: Load the case into Oracle AI Database 26ai

The app uses database vectors, graph relationships and learner-scoped memory alongside managed search. Uploading the PDFs to a bucket does not initialize these database objects.

1. Have the database owner prepare a dedicated schema with the table, view, graph, embedding and memory privileges in the separate operator runbook supplied to your database owner. Obtain a reachable TLS connection string and an approved credential source. Keep the database administrator account out of the application.
2. In the activated virtual environment, use your approved secret injector to populate `AIEL_DB_USER`, `AIEL_DB_PASSWORD` and `AIEL_DB_DSN` for this session. Replace `my-asterion-01` with your stack's `resId` and `AIEL_EXAMPLE` with its `memory_store_id` output. Keep these values and the embedding settings for your personal configuration.

   **macOS or Linux**

   ```bash
   export AIEL_LEARNER_ID=my-asterion-01 AIEL_MEMORY_STORE=AIEL_EXAMPLE
   export AIEL_DB_EMBED_MODEL=ALL_MINILM_L12_V2 AIEL_DB_EMBED_DIM=384
   ```

   **Windows PowerShell**

   ```powershell
   $env:AIEL_LEARNER_ID = 'my-asterion-01'
   $env:AIEL_MEMORY_STORE = 'AIEL_EXAMPLE'
   $env:AIEL_DB_EMBED_MODEL = 'ALL_MINILM_L12_V2'
   $env:AIEL_DB_EMBED_DIM = '384'
   ```

3. If the model is already loaded in this schema, run the following from the extracted app directory. The loader reads the included CSV and PDF assets, initializes memory, and tests the dataset.

   ```bash
   python -m journey.preload
   ```

4. If the model is absent, first follow Oracle's [embedding model guide](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/sql-quick-start-using-vector-embedding-model-uploaded-database.html). Use the Oracle-compatible ONNX file for the named model and pass its full path to `python -m journey.preload --onnx` instead of running the command above.
5. Check the returned lap, simulation identifiers and plan. Expect lap 46 with a 13 °C excess, `SIM-A` through `SIM-C` and `TP-B-01`.
6. As the schema owner, open a SQL worksheet connected to the same schema. Review `asterion.sql` and run it as a script once. It creates the governed projection and registers the restricted `ASTERION_SIMULATIONS` tool. Verify the rows with this read-only query.

   ```sql
   SELECT design, peak_pct, added_kg, source_id
   FROM asterion_gold_simulations
   ORDER BY design;
   ```

**Expected result:** A returns 112 and 0 kg, B returns 96 and 0.4 kg, and C returns 94 and 1.1 kg. The loader also confirms the graph link to `BRACKET-B`.

**If needed:** Check the active schema, network path, embedding model name and dimension. If tool registration fails, ask the database owner to verify supported features and grants before continuing. Avoid rerunning registration over an existing tool.

## Task 4: Connect managed search and governed SQL

The Resource Manager archive leaves the managed document store and connector to an approved operator. Use these steps to specify and verify the configuration through your tenancy's authorized provisioning process. If the required resources cannot be provisioned, stop the live path here.

1. In **Analytics & AI** → **Generative AI** → **Vector stores**, verify your compartment. For the approved document store request, use **Unstructured data**, a unique name and your retention policy. Record the resulting `vs_` ID.
2. On the store details page, verify the **Create data sync connector** settings with the operator. Specify the same compartment, your stack's bucket and only `evidence/`. Exclude `workshop/`. The connector identity needs read access to the approved source.
3. Under **Data sync connectors**, open the connector and verify **Data Bucket → Object Prefix** is `evidence/`. Select **Data Sync → Data Sync Jobs → Perform Data Sync** and name the job. Choose **Perform** once. Open the successful job to check for failures, then verify three completed entries on the store’s **Files** tab as in [Lab 2](../01-02-build-asterion/build-asterion.md). Check filenames in your bucket.
4. For the structured store request, use **Structured data** and the approved Database Tools enrichment and querying connections. Test both. Limit access to the governed simulation view and request enrichment on creation. Record the semantic store OCID after enrichment succeeds.
5. Have the operator verify the private [database MCP server](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/use-mcp-server.html) is enabled and the registered tool returns only the three approved rows. Test server authentication separately from running the underlying SQL.
6. Have the operator verify the HTTPS LiteLLM endpoint, model access, text policies, vision and tool routes in the operator runbook. Obtain references to the approved Vault secrets for the gateway, database and MCP credentials.

**Expected result:** You have a project OCID, a document store ID, a separate semantic store OCID, working model routes and secret references. Your laptop can reach the private services.

**If needed:** Confirm connector permissions and source prefix for missing documents. For SQL failures, verify the query connection can read the governed view. Do not expose the entire schema to solve an enrichment error.

## Task 5: Start the live app from the laptop

The app uses your OCI profile to fetch authorized secrets. Keep the personal configuration and generated state outside the source folder.

1. Create a private folder beside the extracted app directory named `asterion-private`. Copy `reservation.example.json` there as `personal.json`. Edit this copy in a text editor.
2. Set `OCI_CONFIG_FILE` to your OCI configuration file and `OCI_CONFIG_PROFILE` to your approved profile. Set `OCI_REGION` and `OCI_COMPARTMENT_ID` to the same values you used for the stack.
3. Enter `OCI_GENAI_PROJECT_OCID`, `OCI_GENAI_VECTOR_STORE_ID`, `OCI_GENAI_SEMANTIC_STORE_OCID` and `OCI_ADB_DATABASE_OCID` using the verified identifiers.
4. Set `ASTERION_SCHEMA`, `OCI_ADB_MCP_USERNAME` and `OCI_ADB_MCP_EXECUTE_TOOL` for the projection and registered tool. Fill `OCI_ADB_MCP_PASSWORD_SECRET_OCID`, `AIEL_DB_SECRET_OCID` and `AIEL_GATEWAY_KEY_SECRET_OCID` with Vault identifiers. Set `AIEL_GATEWAY_URL` to the approved HTTPS gateway base URL.
5. Copy the four non-secret `AIEL_` settings from Task 3 into the matching fields. Save valid JSON. From the app directory, run the personal launcher.

   ```bash
   python personal.py ../asterion-private/personal.json
   ```

6. Open Asterion at `http://127.0.0.1:8818` in a fresh browser tab. Run **Enterprise** and inspect document and simulation evidence. Continue through [Lab 2's browser stages](../01-02-build-asterion/build-asterion.md) and [Lab 3](../01-03-save-asterion-review/save-asterion-review.md). The personal launcher reads the IDs directly, so skip the classroom Cloud Shell step.

**Expected result:** The live app returns your own evidence and opens a saved B review with both current inspections. Run the three specialists on this review and check the handoff to Manufacturing against your own plan. A simulated-response banner indicates the rehearsal process is still serving the page.

**If needed:** Stop the server with **Ctrl+C**. Check any missing field names, the selected OCI profile, Vault permissions and private network connectivity. Keep secrets, local state and raw traces out of support messages.

## Task 6: Close the personal environment

Cloud resources may keep accruing charges after you stop the laptop process.

1. Keep any permitted redacted results, close the browser tab and stop the local process with **Ctrl+C**. Close the terminal that held temporary credentials.
2. Ask the owner to retire only the connector, managed stores and credentials dedicated to this exercise using their approved lifecycle. Confirm the owner of every external dependency before teardown.
3. Open **Resource Manager** → **Stacks** and verify the exact personal stack, region and compartment. Compare its tracked resources with your inventory. A newly created database can contain data you want to retain. Back it up as required and obtain approval before removal.
4. For an approved disposable stack, choose **Destroy**. Review the scope, submit the job and wait for completion. Check job logs for retained items or delayed cleanup. Never use this action on a shared stack.
5. Verify the dedicated bucket and project have been removed, the database disposition matches `database_ownership`, and any reused database remains available. Ask the owner to reconcile residual charges and shared dependencies.

**Expected result:** The laptop server is stopped, dedicated resources are accounted for and shared services remain intact.

**If needed:** If teardown is incomplete, keep the original stack and job identifiers. Review dependency errors with the owner before retrying. Removing a stack record alone does not establish resource cleanup.

## Completion check

Identify which resources belonged to the stack and which were external. Confirm the deployment result, evidence sources and cleanup outcome in your private notes. If you used rehearsal mode, label the results simulated.

[Next: Workshop 2 · Model Routing](../02-00-workshop-transition/workshop-transition.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

Adapted from Oracle LiveLabs WMS 12107 and WMS 12118. See [creating a Resource Manager stack](https://docs.oracle.com/en-us/iaas/Content/ResourceManager/Tasks/create-stack-local.htm), [applying a reviewed plan](https://docs.oracle.com/en-us/iaas/Content/ResourceManager/Tasks/create-job-apply.htm), [creating a vector store](https://docs.oracle.com/en-us/iaas/Content/generative-ai/create-vector-store.htm), [data sync](https://docs.oracle.com/en-us/iaas/Content/generative-ai/sync-data-vector-store.htm) and [Resource Manager teardown](https://docs.oracle.com/en-us/iaas/Content/ResourceManager/Tasks/create-job-destroy.htm).
