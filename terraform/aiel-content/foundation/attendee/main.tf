locals {
  suffix = substr(sha256(join("/", [var.ociTenancyOcid, var.ociCompartmentOcid, var.ociRegionIdentifier, var.resId])), 0, 12)
  name   = "aiel-fdn-${local.suffix}"
  tags   = { owner = "aiel-foundation", reservation = var.resId, expires_at = var.expires_at }
}

data "oci_kms_vault" "shared" {
  vault_id = var.vault_id
}

data "oci_kms_key" "shared" {
  management_endpoint = data.oci_kms_vault.shared.management_endpoint
  key_id              = var.key_id
}

resource "oci_vault_secret" "admin" {
  compartment_id         = var.ociCompartmentOcid
  vault_id               = data.oci_kms_vault.shared.id
  key_id                 = data.oci_kms_key.shared.id
  secret_name            = "${local.name}-admin"
  enable_auto_generation = true
  secret_generation_context {
    generation_type     = "PASSPHRASE"
    generation_template = "DBAAS_DEFAULT_PASSWORD"
    passphrase_length   = 24
  }
  freeform_tags = local.tags
  lifecycle {
    precondition {
      condition     = data.oci_kms_vault.shared.compartment_id == var.ociCompartmentOcid && data.oci_kms_vault.shared.state == "ACTIVE" && data.oci_kms_key.shared.compartment_id == var.ociCompartmentOcid && data.oci_kms_key.shared.state == "ENABLED" && data.oci_kms_key.shared.key_shape[0].algorithm == "AES"
      error_message = "Verify shared Vault, key, compartment and lifecycle."
    }
  }
}

resource "oci_database_autonomous_database" "lakehouse" {
  compartment_id                      = var.ociCompartmentOcid
  display_name                        = local.name
  db_name                             = upper("F${local.suffix}")
  db_version                          = "26ai"
  db_workload                         = "LH"
  compute_model                       = "ECPU"
  compute_count                       = 2
  data_storage_size_in_tbs            = 1
  license_model                       = "LICENSE_INCLUDED"
  is_auto_scaling_enabled             = false
  is_auto_scaling_for_storage_enabled = false
  is_mtls_connection_required         = true
  secret_id                           = oci_vault_secret.admin.id
  freeform_tags                       = local.tags
}

resource "oci_ai_data_platform_ai_data_platform" "workbench" {
  compartment_id            = var.ociCompartmentOcid
  display_name              = local.name
  default_workspace_name    = "Asterion${local.suffix}"
  is_enable_ai_feature      = true
  vector_db_admin_secret_id = oci_vault_secret.admin.id
  vector_db_id              = oci_database_autonomous_database.lakehouse.id
  freeform_tags             = local.tags
}

output "lakehouse_id" {
  value = oci_database_autonomous_database.lakehouse.id
}
output "aidp_id" {
  value = oci_ai_data_platform_ai_data_platform.workbench.id
}
output "workspace_name" {
  value = oci_ai_data_platform_ai_data_platform.workbench.default_workspace_name
}
output "ai_status" {
  value = oci_ai_data_platform_ai_data_platform.workbench.ai_feature_status
}
