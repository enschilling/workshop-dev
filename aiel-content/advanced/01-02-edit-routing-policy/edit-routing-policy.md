# Workshop 1 Lab 2: Launch the Asterion Sample App

## Introduction

Launch the prebuilt Gradio app on OCI Container Instances using the Construction Engineering Launch pattern from WMS 12107. The Container Instance uses OCI resource-principal authentication to read the two configured Vault secrets and call the evidence services. The separately prepared LiteLLM gateway gets a scoped application key and manages model routing.

**Estimated time** | 20 minutes

## Task 1: Confirm readiness

1. Verify that the project is active, that all three PDFs are complete in the unstructured store, and that the structured store is active with completed enrichment.
2. Open the Sandbox's **LiteLLM UI** link. In **Model Management**, locate the two deployments for `asterion-text`, the deployment for `asterion-vision`, and `oci-review-tools`. Leave their starting settings in place until Lab 3.
3. Open **Developer tools → Cloud Shell** in the OCI Console. Use the prepared workspace with the extracted Launch package and your **Reservation configuration** JSON. Compare the project's OCID and the `vs_` store ID in that JSON with the values you verified. Keep the reservation's private URL and OCIR image settings.

## Task 2: Run the Launch helper

1. From the extracted project root, run the helper using the file supplied with your reservation and the structured semantic store OCID you created.

    ```bash
    <copy>
    python launch.py --reservation reservation.json --semantic-store '<structured-semantic-store-ocid>'
    </copy>
    ```

2. Wait for the existing or newly created Container Instance to become **Active**. Open the printed **Browser URL**. The private backend address is for the reservation ingress.
3. Keep the Container Instance OCID from the helper output. The same command checks the existing instance on rerun. If the launch fails, give the facilitator that OCID and the error before starting a replacement.

## Task 3: Verify both evidence paths

1. Run **Current inspection requirements**. Under **Engineering evidence**, find a passage from `TP-B-01`. Compare the answer with the two checks in the passage: mounting inspection and leak test.
2. Run **Design B mass lookup**. Look for SQL evidence from `ASTERION_GOLD_SIMULATIONS`, the NL2SQL request ID, and the returned `SIM-B` row. Verify the answer reports +0.4 kg.
3. Run **Sourcing recommendation**. Confirm both PDF and SQL evidence are present. A at 112% fails the thermal limit. B at 96% and C at 94% qualify. B advances for sourcing because it adds +0.4 kg, compared with C's +1.1 kg.
4. Under **Inference metrics and gateway trace identifiers**, copy one gateway call ID and paste it into **Search logs by ID** in LiteLLM **Logs**. Use the deployment ID and its configured model to identify which OCI model served the call. The response model field can show the public group alias.

The [Asterion Launch package](files/asterion-launch.zip) contains the sample app, Terraform, and gateway configuration. The facilitator supplies the published image and reservation-specific values.

[WMS 12107 Construction Engineering Launch source](https://github.com/enschilling/oci/blob/ens-consteng-direct-ingest-launch-first/oci-model-optimize-enterprise-ai/7-sample-application/sample-application-launch-sandbox-consteng.md)

Continue to [Lab 3](../01-03-verify-fallback/verify-fallback.md).
