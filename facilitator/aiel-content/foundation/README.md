# Foundation attendee stack 1.0.0

Use [the Resource Manager upload](../../../terraform/aiel-content/foundation/AIEL-Foundation-attendee-1.0.0.zip) for a single AI Builders Foundation reservation. The [input and output manifest](../../../terraform/aiel-content/foundation/attendee-manifest.json) includes its checksum. Do not upload the content archive as a stack.

## Before planning

1. In the event mapping, supply the tenancy, active compartment, subscribed region and unique reservation handle. Avoid personal data. Reserve one new stack and keep this mapping stable until teardown. Confirm the actual WMS variable mapping in a pilot.
2. Resolve `vault_id` and `key_id` separately. Use an active Vault and enabled AES key in that region and compartment. Shared resources stay in their existing stack. The operator needs access to read these dependencies, use the key to protect a generated secret, manage reservation secrets and provision both services through Resource Manager. Restrict secret-bundle access to the intended setup identities. Verify the [AIDP service policies](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/iam-policies-oracle-ai-data-platform.html) for the target compartment. The stack changes no policies.
3. Verify Lakehouse 26ai, 2 ECPUs and 1 TB of available storage, AIDP capacity, service access and model availability. Budget for the license-included database, storage, backups, secrets and AI Data Platform consumption. Compute and storage autoscaling are disabled. Supply `expires_at` as an RFC3339 timestamp. Expiry labels do not stop billing.
4. Set `allow_public_endpoints` to true only when the event permits a public AIDP service with authenticated access and a public Lakehouse requiring mutual TLS. The [provider resource](https://docs.oracle.com/en-us/iaas/tools/terraform-provider-oci/latest/docs/r/ai_data_platform_ai_data_platform.html) does not expose the [private network wizard](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/get-started-oracle-ai-data-platform.html). This package does not create private endpoints, ingress rules or an AIDP compute cluster.

## Deploy and verify

- Have the factory submit a Resource Manager plan with Terraform 1.5.x. Check the three creates in the manifest, no updates and no deletions. Apply only the reviewed plan for that exact stack and hash. Password generation is native to Vault. No credential belongs in WMS inputs, Terraform outputs, logs or handoff files.
- Check the Lakehouse is available and the AI features are enabled on the intended instance. Open the assigned workspace. Verify a second plan shows no changes. Keep the administrative wallet and secret out of the learner environment.
- For the workshop, separately validate the learner identity, source Iceberg table, SQL mapping or optional Data Transforms flow, SQL schema and views, AI profiles, external catalog permissions, workspace roles, AI Compute, models, knowledge base, four-tool agent, private checkpoint client and deployed endpoint. A workspace alone does not establish these prerequisites.
- Use the assigned learner to perform the three labs in each workshop. Check the lap 46 delta (+13 °C), Design B, evidence references and the initial, late and reset ledgers. Record any use of the SQL recovery procedure or prepared evidence.
- At expiry obtain a seat-only destroy plan through Resource Manager. Verify the reservation tags, resource IDs, any workspace dependencies and scheduled secret deletion. Stop for shared dependencies or foreign objects. Confirm removal after authorized teardown. Do not reuse an old reservation handle while its secret is pending deletion.

## Foundation app and data

Use the [operator instructions](setup/OPERATOR.md) after the three-resource attendee stack. Read `OPERATOR.md` before generating the reservation-specific Resource Manager archive. Use the hosted Asterion Racing app, stage the private F1/F2 workspace and confirm the visual pump flow and assigned AI profiles before class. The [recovery ZIP](setup/recovery/Asterion-Foundation-App.zip) is for facilitator use only. The hosted app and Data Transforms project must be supplied separately.

The supplied coolant laps are a separate demo. Only the pump reading at lap 46 is supplied incident evidence. The remaining eight pump rows are labeled synthetic.

The [OCI Terraform resource](https://docs.oracle.com/en-us/iaas/tools/terraform-provider-oci/latest/docs/r/ai_data_platform_ai_data_platform.html) in the pinned provider (9.16.0) exposes `is_enable_ai_feature` for general AI features. It has no separate DI Agent setting. After provisioning each instance, check **Workbench → Home → Enable DI Agent** before class. Follow the [operator steps](setup/OPERATOR.md) to verify both ontology deployments and a live simulation answer before assigning the workspace. The local **Design relationships** exercise uses the two supplied CSVs and supports the reasoning exercise if the managed service fails. Record native ontology and Deep Insights as pending in that case. If AI Compute has been stopped, check the deployment again. Verify the four-tool endpoint before allowing the fifth tool in the draft.
