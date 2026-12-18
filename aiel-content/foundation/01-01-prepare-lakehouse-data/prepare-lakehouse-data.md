# Workshop 1 Lab 1: Prepare Lakehouse Data

## Introduction

In **Prepare and Explore Data with SQL and AI in Oracle AI Lakehouse**, you investigate an overheated Asterion Racing fuel pump. Transform Iceberg telemetry, compare the observed lap with the engineering report, and use Select AI and SQL to recommend a design. In Workshop 2, your agent will query the exact view you save here.

Estimated Time: 75 minutes, including a five-minute finished-product preview

### Objectives

- Transform Iceberg telemetry and save `AIEL_PUMP_LAPS` in your own schema.
- Verify the measured temperature and operating limit for car 01 on lap 46.
- Explain why Design B advances for sourcing and locate your view in the AIDP external catalog.

### Prerequisites

Open your assigned Sandbox. Keep the reservation through Workshop 2 and Tech Trek. Use the supplied Lakehouse login, Data Transforms flow, Select AI profile, and AIDP workspace and catalog. Keep your work in the reservation's private workspace.

## Task 1: Explore the finished agent

Spend the first five minutes with the finished reference flow.

1. Ask for car 01 on lap 46. Find the observed reading, operating limit, and SQL tool in the answer and trace.
2. Ask which design advances for sourcing and what checks each kit needs. Find the simulation IDs and the test-plan citation.
3. If the reference flow is unavailable, review the [prepared results](sql-reference.md#prepared-evidence). Identify the lap and view you will reproduce.

## Task 2: Run the Iceberg transform

1. In LiveLabs, click **View Login Info**. Locate the assigned OCI region, compartment, Lakehouse database name, and database login. If a direct Lakehouse link is provided, open it and continue at step 4.
2. In the OCI Console, select the assigned **Region** in the header. Open the navigation menu and select **Oracle AI Database**, then **Autonomous AI Database**.

    ![OCI navigation with Oracle AI Database and Autonomous AI Database highlighted](images/oci-autonomous-ai-database-menu.png)

3. On **Autonomous AI Databases**, check the **Compartment** under **Applied filters**. Select the compartment from your reservation if it differs, then click your assigned database name. Confirm the workload type is **Lakehouse** and the database is **Available**.
4. On the database details page, click **Database Actions**, then **SQL**. In the new tab, sign in with your assigned database user if prompted. Keep this worksheet open.
5. Paste the queries below into the worksheet and click **Run Script**. In **Script Output**, confirm that your session user matches the assigned schema and that the row for lap 46 contains raw car number `1`.

    ![Run Script button in the Database Actions SQL worksheet toolbar](images/database-actions-run-script.png)

    ```sql
    <copy>SELECT SYS_CONTEXT('USERENV', 'SESSION_USER') AS learner_schema FROM dual;

    SELECT case_id, car_number, lap_no, pump_temp_c, limit_c
    FROM aiel_pump_iceberg
    WHERE case_id = 'ASTERION-R1' AND lap_no = 46;</copy>
    ```

6. From the **Database Actions** selector, open **Data Studio**, then **Data Transforms**. If prompted, sign in with your assigned database credentials.
7. In **Data Transforms**, select **Projects**. Open your assigned project and select **Data Flows**. Find the assigned flow and choose **Actions → Edit** to inspect it.
8. In the flow editor, select the source and target on the canvas. Verify that the source is `AIEL_PUMP_ICEBERG` and the target is `AIEL_PUMP_TRANSFORMED` in your schema. Inspect the target column mapping that trims the car number and pads it to two characters as text.
9. Run the flow from the editor. Check the status panel at the bottom right and open the job link if you need the execution details. When the job succeeds, return to the SQL worksheet and run the query below. Confirm that car `01` retains the zero and the readings match the source. [Oracle Data Transforms flow editor](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/about-data-flow.html)

    ```sql
    <copy>SELECT case_id, car_id, lap_no, pump_temp_c, limit_c, pressure_bar, flow_lph
    FROM aiel_pump_transformed
    WHERE case_id = 'ASTERION-R1' AND car_id = '01' AND lap_no = 46;</copy>
    ```

    If the flow stalls, share the job status with the facilitator. If Iceberg remains readable, use the [SQL transform](sql-reference.md#sql-transform) and record that you used it. If Iceberg is unavailable, use the prepared rows supplied for your learner and record that you used seed recovery.

## Task 3: Save and check your telemetry view

1. From the **Database Actions** selector, open **Data Studio → Catalog**. Locate `AIEL_PUMP_TRANSFORMED` in your assigned schema and inspect its columns. Check that `CAR_ID` is text.
2. Return to the SQL worksheet. Use AI Assist if available to draft a view over `AIEL_PUMP_TRANSFORMED`. Keep all seven source columns and calculate `delta_c` as `pump_temp_c - limit_c`.
3. Compare the draft with the [reviewed view SQL](sql-reference.md#create-the-pump-laps-view). Run the view definition as your assigned database user. If the view exists, confirm its owner and source with the facilitator before proceeding.
4. In the worksheet, run the first three [evidence queries](sql-reference.md#verify-the-engineering-evidence). Check that the dependency is your `AIEL_PUMP_TRANSFORMED` table and that the result includes car `01`, lap 46, 138 °C, a 125 °C limit, and a 13 °C excess.

## Task 4: Find the report evidence

1. Return to the SQL worksheet for your assigned schema. Paste the query below and run it to search the indexed engineering passages for pressure and flow.

    ```sql
    <copy>SELECT report_id, passage
    FROM aiel_report_passages
    WHERE CONTAINS(passage, 'pressure AND flow') > 0;</copy>
    ```

2. Open [ENG-RPT-01](../02-02-validate-evidence/files/ENG-RPT-01.pdf). Match the report's pressure of 3.2 bar and flow of 74 L/h to your SQL row. Explain why those observations warrant investigation and what evidence would be needed to establish a cause. If the index is unavailable, use the PDF and record the recovery.

## Task 5: Compare the simulated designs

1. In your SQL worksheet, replace `ASSIGNED_PROFILE` with the reservation's Select AI profile. Generate SQL for the qualifying designs.

    ```sql
    <copy>SELECT DBMS_CLOUD_AI.GENERATE(
        prompt => 'Use AIEL_SIMS. Return design, peak_pct, added_kg and source_id for all designs at or below 100 percent of the operating limit. Order by added mass ascending, then design.',
        profile_name => 'ASSIGNED_PROFILE',
        action => 'showsql'
    ) AS proposed_sql
    FROM dual;</copy>
    ```

2. Check that the proposed query filters `peak_pct <= 100` and orders by added mass ascending. Run it after review. Use the last two [evidence queries](sql-reference.md#verify-the-engineering-evidence) to verify the comparison or recover if generation is unavailable.
3. Use the simulation IDs and [SPEC-B](../02-02-validate-evidence/files/SPEC-B.pdf) to explain why A exceeds the limit and B adds 0.7 kg less than C. Identify `EC-204` as the sourcing approval.

## Task 6: Find your view in AIDP

1. In your reservation's private notes, record the case, your database schema, `AIEL_PUMP_LAPS`, and how you populated the target.
2. Return to the OCI Console tab. Confirm its **Region** matches the LiveLabs reservation. Open the navigation menu at the top left, select **Analytics & AI**, then select **AI Data Platform**. The entry may appear as **AI Data Platform Workbench**. If **View Login Info** gives you a direct Workbench link, you can use it and continue at step 5.

    ![OCI Analytics and AI menu with AI Data Platform Workbench highlighted](images/oci-ai-data-platform-menu.png)

3. On the AI Data Platform list page, open the **Compartment** selector under **List scope** or in the list filters. Select the compartment from your LiveLabs reservation.

    ![Compartment selector under List scope on the AI Data Platform list page](images/aidp-compartment-filter.png)

4. Find the assigned AI Data Platform by name and check that its state is **Active**. Click its name. If the instance details page opens, click **Go To** to launch Workbench in a new tab.
5. In Workbench, open the workspace selector in the left pane and select your assigned workspace. Then click **Data → Master catalog**. If **Master catalog** appears directly in the left pane, click it there.

    ![Workbench left navigation showing Master catalog and the workspace selector](images/aidp-master-catalog-navigation.png)

6. In the **Catalogs** list, click the assigned catalog with type **External catalog**. Under **Schemas**, click your own saved schema, then click **Tables**. You can also expand the external catalog and schema in the catalog tree to reach **Tables**.

    ![Tables link on the Workbench schema page](images/aidp-schema-tables.png)

7. In **Tables**, find `AIEL_PUMP_LAPS` and confirm the catalog and schema in the breadcrumb. If the view is missing, ask the facilitator to refresh the external catalog. Reopen the same schema and check again after refresh. Record the catalog alongside the schema and view. [Oracle AIDP external catalog navigation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/external-catalogs.html)

Keep the reservation and continue to the [Workshop 2 transition](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
