# Seat-only credentials. Vault generates each value independently and Terraform
# records only resource metadata. Read CURRENT from the relevant VM at startup.
resource "oci_vault_secret" "gateway" {
  for_each               = toset(["app", "trek", "master", "salt", "ui_user", "ui_password", "postgres"])
  depends_on             = [terraform_data.rehearsal]
  compartment_id         = var.ociCompartmentOcid
  vault_id               = var.vault_id
  key_id                 = var.key_id
  secret_name            = "${local.slug}-gateway-${replace(each.key, "_", "-")}"
  enable_auto_generation = true
  secret_generation_context {
    generation_type     = "PASSPHRASE"
    generation_template = "SECRETS_DEFAULT_PASSWORD"
    passphrase_length   = each.key == "ui_user" ? 24 : 32
  }
  freeform_tags = local.labels
}

locals {
  gateway_secret_ids = { for role, secret in oci_vault_secret.gateway : role => secret.id }
  gateway_operator_spec = {
    gateway_secret_ids = local.gateway_secret_ids
  }
  # The web process only consumes its own key and its own DB + MCP identities.
  gateway_app_env = {
    AIEL_GATEWAY_KEY_SECRET_OCID     = local.gateway_secret_ids.app
    AIEL_DB_USER                     = local.rehearsal_users.app
    AIEL_DB_PASSWORD_SECRET_OCID     = oci_vault_secret.rehearsal_user["app"].id
    AIEL_DB_DSN                      = local.rehearsal_tls_dsn
    ASTERION_SCHEMA                  = local.rehearsal_users.app
    OCI_ADB_MCP_USERNAME             = local.rehearsal_users.mcp
    OCI_ADB_MCP_PASSWORD_SECRET_OCID = oci_vault_secret.rehearsal_user["mcp"].id
  }
  # Authorize the VPS principal for just these two secret OCIDs.
  gateway_vps_env = {
    APP_SCHEMA                   = local.rehearsal_users.app
    TREK_DB_USER                 = local.rehearsal_users.trek
    TREK_DB_DSN                  = local.rehearsal_tls_dsn
    TREK_DB_PASSWORD_SECRET_OCID = oci_vault_secret.rehearsal_user["trek"].id
    TREK_GATEWAY_KEY_SECRET_OCID = local.gateway_secret_ids.trek
  }
}

output "gateway_secret_ids" {
  description = "Gateway Vault secret OCIDs only. Restrict bundle access by principal and role."
  value       = local.gateway_secret_ids
}
