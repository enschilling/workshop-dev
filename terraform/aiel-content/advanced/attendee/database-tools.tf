# Provision secrets first, private connections after DB
# bootstrap, then semantic store only after both connections are validated.
variable "enable_database_tools" {
  description = "Provision both private Database Tools connections after database users are ready."
  type        = bool
  default     = false
}
variable "dbtools_endpoint_service_id" {
  type        = string
  default     = ""
  description = "Regional Oracle Database Tools endpoint service OCID."
}
variable "enable_semantic_store" {
  type        = bool
  default     = false
  description = "Enable after verifying the two DB Tools identities and the ASTERION_GOLD_SIMULATIONS grants."
}

locals {
  rehearsal_users = {
    app        = upper(coalesce(var.schema_name, "ASTERION"))
    mcp        = upper(coalesce(var.mcp_user, "ASTERION_MCP"))
    trek       = "ASTERION_TREK"
    enrichment = "ASTERION_ENRICH"
    querying   = "ASTERION_QUERY"
  }
  rehearsal_tool_users = var.enable_database_tools ? toset(["enrichment", "querying"]) : toset([])
  # Preserve the DNS name and TLS security settings in the original OCI descriptor.
  rehearsal_tls_dsn = try([for p in local.rehearsal_profiles : p.value if p.host_format == "FQDN" && p.consumer_group == "LOW"][0], "")
}

resource "terraform_data" "rehearsal_users" {
  depends_on = [terraform_data.rehearsal]
  lifecycle {
    precondition {
      condition = (length(distinct(values(local.rehearsal_users))) == length(local.rehearsal_users) &&
        alltrue([for user in values(local.rehearsal_users) : can(regex("^[A-Z][A-Z0-9_]{0,29}$", user)) &&
      !contains(["ADMIN", "SYS", "SYSTEM", "PDBADMIN", "DBSNMP", "ORDS_PUBLIC_USER"], user)]))
      error_message = "Use separate nonadministrative application and workshop accounts."
    }
    precondition {
      condition     = !var.enable_database_tools || startswith(var.dbtools_endpoint_service_id, "ocid1.")
      error_message = "Select the regional Oracle Database Tools endpoint service before enabling private connections."
    }
    precondition {
      condition     = !var.enable_semantic_store || var.enable_database_tools
      error_message = "Enable and test Database Tools connections before creating the semantic store."
    }
  }
}

resource "oci_vault_secret" "rehearsal_user" {
  for_each               = local.rehearsal_users
  depends_on             = [terraform_data.rehearsal_users]
  compartment_id         = var.ociCompartmentOcid
  key_id                 = var.key_id
  vault_id               = var.vault_id
  secret_name            = "${local.slug}-db-${each.key}"
  enable_auto_generation = true
  secret_generation_context {
    generation_type     = "PASSPHRASE"
    generation_template = "DBAAS_DEFAULT_PASSWORD"
    passphrase_length   = 24
  }
  freeform_tags = local.labels
}

# Reuse the isolated outbound policy, which can only reach this seat's ADB:1521.
resource "oci_database_tools_database_tools_private_endpoint" "rehearsal" {
  count               = var.enable_database_tools ? 1 : 0
  depends_on          = [terraform_data.rehearsal_users]
  compartment_id      = var.ociCompartmentOcid
  display_name        = "${local.slug}-dbtools"
  endpoint_service_id = var.dbtools_endpoint_service_id
  subnet_id           = oci_core_subnet.operator.id
  freeform_tags       = local.labels
}
# Connections originate from the reverse-connection addresses, not the listener.
locals {
  dbtools_sources = var.enable_database_tools ? sort(distinct([
    for source in oci_database_tools_database_tools_private_endpoint.rehearsal[0].reverse_connection_configuration[0].reverse_connections_source_ips : source.source_ip
  ])) : []
}
resource "oci_core_network_security_group_security_rule" "dbtools" {
  count = var.enable_database_tools ? 2 : 0
  lifecycle {
    precondition {
      condition     = length(local.dbtools_sources) == 2
      error_message = "Verify the region's Database Tools reverse connection addresses before provisioning."
    }
  }
  network_security_group_id = oci_core_network_security_group.rehearsal_ingress.id
  direction                 = "INGRESS"
  source                    = "${local.dbtools_sources[count.index]}/32"
  source_type               = "CIDR_BLOCK"
  protocol                  = "6"
  tcp_options {
    destination_port_range {
      min = 1521
      max = 1521
    }
  }
}

resource "oci_database_tools_database_tools_connection" "rehearsal" {
  for_each            = local.rehearsal_tool_users
  depends_on          = [oci_core_network_security_group_security_rule.dbtools]
  compartment_id      = var.ociCompartmentOcid
  display_name        = "${local.slug}-${each.key}"
  type                = "ORACLE_DATABASE"
  authentication_type = "PASSWORD"
  connection_string   = local.rehearsal_tls_dsn
  private_endpoint_id = oci_database_tools_database_tools_private_endpoint.rehearsal[0].id
  user_name           = local.rehearsal_users[each.key]
  user_password {
    value_type = "SECRETID"
    secret_id  = oci_vault_secret.rehearsal_user[each.key].id
  }
  freeform_tags = local.labels
  lifecycle {
    precondition {
      condition     = local.rehearsal_tls_dsn != ""
      error_message = "No LOW FQDN TCPS server-authenticated profile on port 1521. Verify the ADB TLS profiles."
    }
  }
}

resource "oci_generative_ai_semantic_store" "rehearsal" {
  count          = var.enable_semantic_store ? 1 : 0
  compartment_id = var.ociCompartmentOcid
  display_name   = "${local.slug}-simulations"
  description    = "Read the approved ASTERION_GOLD_SIMULATIONS view using separate enrichment and querying identities."
  data_source {
    connection_type          = "DATABASE_TOOLS_CONNECTION"
    enrichment_connection_id = oci_database_tools_database_tools_connection.rehearsal["enrichment"].id
    querying_connection_id   = oci_database_tools_database_tools_connection.rehearsal["querying"].id
  }
  schemas {
    connection_type = "DATABASE_TOOLS_CONNECTION"
    schemas { name = local.rehearsal_users.app }
  }
  freeform_tags = local.labels
}

output "rehearsal_users" { value = local.rehearsal_users }
output "rehearsal_user_secret_ids" { value = { for k, v in oci_vault_secret.rehearsal_user : k => v.id } }
output "rehearsal_tls_dsn" { value = local.rehearsal_tls_dsn }
output "rehearsal_connection_ids" { value = { for k, v in oci_database_tools_database_tools_connection.rehearsal : k => v.id } }
output "rehearsal_semantic_store_id" { value = one(oci_generative_ai_semantic_store.rehearsal[*].id) }

