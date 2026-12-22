terraform {
  required_version = "~> 1.5.0"
  required_providers {
    oci = {
      source  = "oracle/oci"
      version = "= 9.16.0"
    }
  }
}

provider "oci" {
  region       = var.ociRegionIdentifier
  tenancy_ocid = var.ociTenancyOcid
}

locals {
  event       = var.delivery_mode == "event"
  new_db      = var.existing_database_id == ""
  network     = local.event || local.new_db
  slug        = "asterion-${var.resId}"
  hash        = substr(sha256(join("/", [var.ociTenancyOcid, var.ociCompartmentOcid, var.resId])), 0, 11)
  labels      = { reservation = var.resId, expires_at = var.expires_at, owner = "aiel-advanced" }
  documents   = toset(["ENG-RPT-01.pdf", "SPEC-B.pdf", "TP-B-01.pdf"])
  database_id = local.new_db ? oci_database_autonomous_database.seat[0].id : data.oci_database_autonomous_database.existing[0].id
  nsgs        = merge(local.event ? { app = var.app_nsg_id, vps = var.vps_nsg_id, fss = var.fss_nsg_id } : {}, local.new_db ? { adb = var.database_nsg_id } : {})
  ips         = [var.app_ip, var.vps_ip, var.fss_ip]
}

data "oci_identity_tenancy" "target" { tenancy_id = var.ociTenancyOcid }
data "oci_identity_compartment" "seat" { id = var.ociCompartmentOcid }
data "oci_objectstorage_namespace" "target" { compartment_id = var.ociCompartmentOcid }
data "oci_core_subnet" "private" {
  count     = local.network ? 1 : 0
  subnet_id = var.ociPrivateSubnetOcid
}
data "oci_core_network_security_group" "approved" {
  for_each                  = local.nsgs
  network_security_group_id = each.value
}
data "oci_database_autonomous_database" "existing" {
  count                  = local.new_db ? 0 : 1
  autonomous_database_id = var.existing_database_id
}
data "oci_generative_ai_semantic_store" "prepared" {
  count             = local.event ? 1 : 0
  semantic_store_id = var.semantic_store_id
}

resource "terraform_data" "scope" {
  input = local.slug
  lifecycle {
    precondition {
      condition     = var.inventory_verified && data.oci_identity_tenancy.target.id == var.ociTenancyOcid && data.oci_identity_compartment.seat.state == "ACTIVE" && timecmp(var.expires_at, plantimestamp()) > 0
      error_message = "Confirm target identity, approved inventory, active compartment and future expiry."
    }
    precondition {
      condition     = local.network ? (data.oci_core_subnet.private[0].state == "AVAILABLE" && data.oci_core_subnet.private[0].prohibit_public_ip_on_vnic && alltrue([for g in data.oci_core_network_security_group.approved : g.vcn_id == data.oci_core_subnet.private[0].vcn_id && g.state == "AVAILABLE"])) : true
      error_message = "Require a private subnet and approved network groups in its VCN."
    }
    precondition {
      condition     = local.new_db ? startswith(var.db_admin_secret_id, "ocid1.vaultsecret.") : (data.oci_database_autonomous_database.existing[0].state == "AVAILABLE" && data.oci_database_autonomous_database.existing[0].db_version == "26ai")
      error_message = "Supply a Vault admin secret OCID for the seat DB or a verified available 26ai database."
    }
    precondition {
      condition = !local.event || (
        alltrue([for endpoint in [var.app_url, var.gateway_url, var.preview_url, var.vps_url] : can(regex("^https://[a-zA-Z0-9.-]+(:[0-9]+)?/?$", endpoint))]) &&
        alltrue([for id in [var.db_secret_id, var.gateway_key_secret_id, var.gateway_config_secret_id, var.mcp_secret_id] : startswith(id, "ocid1.vaultsecret.")]) &&
        can(regex("^(ssh-rsa|ssh-ed25519|ecdsa-sha2-[^ ]+) [A-Za-z0-9+/=]+( [^\\n\\r]*)?$", trimspace(var.resUserPublicKey))) &&
        length(distinct(local.ips)) == 3 && alltrue([for ip in local.ips : can(cidrnetmask("${ip}/32"))]) &&
        can(regex("^[A-Za-z][A-Za-z0-9_]{0,29}$", var.schema_name)) && var.mcp_user != "" &&
        var.availability_domain != "" && startswith(var.vps_session_secret_id, "ocid1.vaultsecret.") &&
        !contains([var.db_admin_secret_id, var.db_secret_id, var.gateway_key_secret_id, var.gateway_config_secret_id, var.mcp_secret_id], var.vps_session_secret_id) &&
      startswith(var.efficient_model, "oci/") && startswith(var.capable_model, "oci/") && var.capable_model != var.efficient_model)
      error_message = "Event mode requires HTTPS origins, distinct learner Vault reference, network allocations, models, schema and a learner SSH public key."
    }
  }
}

resource "oci_database_autonomous_database" "seat" {
  count                               = local.new_db ? 1 : 0
  depends_on                          = [terraform_data.scope]
  compartment_id                      = var.ociCompartmentOcid
  db_name                             = upper("A${local.hash}")
  display_name                        = local.slug
  db_version                          = "26ai"
  db_workload                         = "OLTP"
  compute_model                       = "ECPU"
  compute_count                       = var.database_ecpus
  data_storage_size_in_gb             = var.database_storage_gb
  license_model                       = "LICENSE_INCLUDED"
  is_auto_scaling_enabled             = false
  is_auto_scaling_for_storage_enabled = false
  subnet_id                           = var.ociPrivateSubnetOcid
  private_endpoint_label              = "a${local.hash}"
  nsg_ids                             = [var.database_nsg_id]
  is_mtls_connection_required         = false
  secret_id                           = var.db_admin_secret_id
  freeform_tags                       = local.labels
}

resource "oci_generative_ai_project" "evidence" {
  depends_on     = [terraform_data.scope]
  compartment_id = var.ociCompartmentOcid
  display_name   = local.slug
  description    = "Asterion engineering evidence"
  freeform_tags  = local.labels
}

resource "oci_objectstorage_bucket" "evidence" {
  depends_on     = [terraform_data.scope]
  compartment_id = var.ociCompartmentOcid
  namespace      = data.oci_objectstorage_namespace.target.namespace
  name           = "${local.slug}-${local.hash}"
  access_type    = "NoPublicAccess"
  freeform_tags  = local.labels
}

resource "oci_objectstorage_object" "pdf" {
  for_each     = local.documents
  namespace    = oci_objectstorage_bucket.evidence.namespace
  bucket       = oci_objectstorage_bucket.evidence.name
  object       = "evidence/${each.key}"
  source       = "${path.module}/assets/${each.key}"
  content_type = "application/pdf"
  metadata     = { sha256 = filesha256("${path.module}/assets/${each.key}") }
}

resource "oci_objectstorage_object" "config" {
  namespace    = oci_objectstorage_bucket.evidence.namespace
  bucket       = oci_objectstorage_bucket.evidence.name
  object       = "workshop/app-config.json"
  content      = jsonencode({ project_id = oci_generative_ai_project.evidence.id })
  content_type = "application/json"
  # Cloud Shell overwrites only this object. Keep it in ORM state for teardown.
  lifecycle { ignore_changes = [content, content_md5] }
}

