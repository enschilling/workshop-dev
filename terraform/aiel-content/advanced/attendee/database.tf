# The same private database and native secrets persist across both phases.
variable "vault_id" {
  description = "Foundation Vault OCID for this allocation."
  type        = string
  validation {
    condition     = startswith(var.vault_id, "ocid1.vault.")
    error_message = "Supply the foundation Vault OCID."
  }
}
variable "key_id" {
  description = "Foundation AES key OCID used to protect generated secrets."
  type        = string
  validation {
    condition     = startswith(var.key_id, "ocid1.key.")
    error_message = "Supply the matching AES key OCID."
  }
}
variable "operator_ip" {
  default     = ""
  type        = string
  description = "Current single public egress IPv4 of the authorized operator, without CIDR suffix."
  validation {
    condition     = var.operator_ip == "" || (can(cidrnetmask("${var.operator_ip}/32")) && !can(regex("^(0|10|127|169[.]254|172[.](1[6-9]|2[0-9]|3[01])|192[.]168|22[4-9]|23[0-9]|24[0-9]|25[0-5])[.]", var.operator_ip)))
    error_message = "Set one public operator IPv4 address, without a mask."
  }
}
variable "operator_subnet_cidr" {
  description = "Unused /28 for the seat Database Tools endpoint and optional Bastion."
  type        = string
  validation {
    condition     = can(cidrnetmask(var.operator_subnet_cidr)) && can(regex("^(10[.]|172[.](1[6-9]|2[0-9]|3[01])[.]|192[.]168[.]).*/28$", var.operator_subnet_cidr))
    error_message = "Reserve one unused private /28 sibling subnet in the seat VCN."
  }
}
variable "operator_public_key" {
  type        = string
  description = "Short-lived operator SSH public key. Empty keeps the forwarding session closed."
  default     = ""
  validation {
    condition     = var.operator_public_key == "" || can(regex("^(ssh-rsa|ssh-ed25519) [A-Za-z0-9+/=]+( [^\\n\\r]*)?$", trimspace(var.operator_public_key)))
    error_message = "Pass only one authorized operator SSH public key."
  }
}

data "oci_core_subnet" "rehearsal" {
  subnet_id = var.ociPrivateSubnetOcid
}
data "oci_core_network_security_group" "rehearsal" {
  network_security_group_id = var.database_nsg_id
}

resource "terraform_data" "rehearsal" {
  depends_on = [terraform_data.scope]
  lifecycle {
    precondition {
      condition     = var.operator_public_key == "" || var.operator_ip != ""
      error_message = "A rehearsal SSH public key also requires one operator egress address."
    }
    precondition {
      condition = (data.oci_core_subnet.rehearsal.prohibit_public_ip_on_vnic &&
        data.oci_core_subnet.rehearsal.state == "AVAILABLE" &&
        data.oci_core_network_security_group.rehearsal.state == "AVAILABLE" &&
      data.oci_core_subnet.rehearsal.vcn_id == data.oci_core_network_security_group.rehearsal.vcn_id)
      error_message = "Verify the private seat subnet and ADB NSG in its VCN."
    }
  }
}

# Native password generation. Never use a secret bundle data source here.
resource "oci_vault_secret" "rehearsal_admin" {
  depends_on             = [terraform_data.rehearsal]
  compartment_id         = var.ociCompartmentOcid
  vault_id               = var.vault_id
  key_id                 = var.key_id
  secret_name            = "${local.slug}-adb-admin"
  enable_auto_generation = true
  secret_generation_context {
    generation_type     = "PASSPHRASE"
    generation_template = "DBAAS_DEFAULT_PASSWORD"
    passphrase_length   = 24
  }
  freeform_tags = local.labels
}

resource "oci_core_network_security_group" "rehearsal_ingress" {
  depends_on     = [terraform_data.rehearsal]
  compartment_id = var.ociCompartmentOcid
  vcn_id         = data.oci_core_subnet.rehearsal.vcn_id
  display_name   = "${local.slug}-db-operator"
  freeform_tags  = local.labels
}

resource "oci_database_autonomous_database" "rehearsal" {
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
  nsg_ids                             = [var.database_nsg_id, oci_core_network_security_group.rehearsal_ingress.id]
  is_mtls_connection_required         = false
  secret_id                           = oci_vault_secret.rehearsal_admin.id
  freeform_tags                       = local.labels
}

# Bastion requires an Oracle Services Network gateway and a route in the VCN.
# The isolated rehearsal VCN defaults to no service gateway. Pass an existing
# regional all-services gateway OCID to reuse infrastructure owned elsewhere.
variable "existing_service_gateway_id" {
  type        = string
  default     = ""
  description = "Approved existing VCN gateway for all regional Oracle services. Empty creates one for this isolated rehearsal VCN."
}

data "oci_core_services" "regional" {
  filter {
    name   = "cidr_block"
    values = ["^all-.*-services-in-oracle-services-network$"]
    regex  = true
  }
}
locals {
  rehearsal_osn = one(data.oci_core_services.regional.services)
}
resource "oci_core_service_gateway" "operator" {
  count          = var.existing_service_gateway_id == "" ? 1 : 0
  depends_on     = [terraform_data.rehearsal]
  compartment_id = var.ociCompartmentOcid
  vcn_id         = data.oci_core_subnet.rehearsal.vcn_id
  display_name   = "${local.slug}-services"
  services { service_id = local.rehearsal_osn.id }
  freeform_tags = local.labels
}
resource "oci_core_route_table" "operator" {
  depends_on     = [terraform_data.rehearsal]
  compartment_id = var.ociCompartmentOcid
  vcn_id         = data.oci_core_subnet.rehearsal.vcn_id
  display_name   = "${local.slug}-private-services"
  route_rules {
    destination       = local.rehearsal_osn.cidr_block
    destination_type  = "SERVICE_CIDR_BLOCK"
    network_entity_id = var.existing_service_gateway_id == "" ? oci_core_service_gateway.operator[0].id : var.existing_service_gateway_id
  }
  freeform_tags = local.labels
}

# The foundation subnet security list has no outbound rules. Isolate the
# service VNIC in a sibling with a single stateful egress destination.
resource "oci_core_security_list" "operator" {
  compartment_id = var.ociCompartmentOcid
  vcn_id         = data.oci_core_subnet.rehearsal.vcn_id
  display_name   = "${local.slug}-db-only"
  freeform_tags  = local.labels
  egress_security_rules {
    protocol    = "6"
    destination = "${oci_database_autonomous_database.rehearsal.private_endpoint_ip}/32"
    tcp_options {
      min = 1521
      max = 1521
    }
  }
}
resource "oci_core_subnet" "operator" {
  compartment_id             = var.ociCompartmentOcid
  vcn_id                     = data.oci_core_subnet.rehearsal.vcn_id
  cidr_block                 = var.operator_subnet_cidr
  route_table_id             = oci_core_route_table.operator.id
  dns_label                  = "op${local.hash}"
  display_name               = "${local.slug}-operator"
  prohibit_public_ip_on_vnic = true
  security_list_ids          = [oci_core_security_list.operator.id]
  freeform_tags              = local.labels
}
# Keep prior rehearsal state when migrating from the stack with a permanent bastion.
moved {
  from = oci_bastion_bastion.operator
  to   = oci_bastion_bastion.operator[0]
}
moved {
  from = oci_core_network_security_group_security_rule.operator
  to   = oci_core_network_security_group_security_rule.operator[0]
}
resource "oci_bastion_bastion" "operator" {
  count                        = var.operator_ip != "" ? 1 : 0
  compartment_id               = var.ociCompartmentOcid
  name                         = "${local.slug}-db"
  target_subnet_id             = oci_core_subnet.operator.id
  bastion_type                 = "STANDARD"
  client_cidr_block_allow_list = ["${var.operator_ip}/32"]
  max_session_ttl_in_seconds   = 1800
  freeform_tags                = local.labels
}
resource "oci_core_network_security_group_security_rule" "operator" {
  count                     = var.operator_ip != "" ? 1 : 0
  network_security_group_id = oci_core_network_security_group.rehearsal_ingress.id
  direction                 = "INGRESS"
  source                    = "${oci_bastion_bastion.operator[0].private_endpoint_ip_address}/32"
  source_type               = "CIDR_BLOCK"
  protocol                  = "6"
  tcp_options {
    destination_port_range {
      min = 1521
      max = 1521
    }
  }
}
variable "renew_operator_session" {
  type        = bool
  default     = false
  description = "Open a second short-lived forwarding session after changing the operator address."
}

resource "oci_bastion_session" "operator" {
  count                  = var.operator_public_key == "" || var.operator_ip == "" ? 0 : (var.renew_operator_session ? 2 : 1)
  depends_on             = [oci_core_network_security_group_security_rule.operator]
  bastion_id             = oci_bastion_bastion.operator[0].id
  display_name           = count.index == 0 ? "${local.slug}-tcps" : "${local.slug}-tcps-renewed"
  session_ttl_in_seconds = 1800
  key_type               = "PUB"
  key_details { public_key_content = trimspace(var.operator_public_key) }
  target_resource_details {
    session_type                       = "PORT_FORWARDING"
    target_resource_private_ip_address = oci_database_autonomous_database.rehearsal.private_endpoint_ip
    target_resource_port               = 1521
  }
}

locals {
  rehearsal_profiles = [for p in oci_database_autonomous_database.rehearsal.connection_strings[0].profiles : p
  if p.tls_authentication == "SERVER" && p.protocol == "TCPS" && can(regex("(?i)port\\s*=\\s*1521", p.value))]
}
output "rehearsal_database_id" { value = oci_database_autonomous_database.rehearsal.id }
output "rehearsal_admin_secret_id" { value = oci_vault_secret.rehearsal_admin.id }
output "rehearsal_database_host" { value = oci_database_autonomous_database.rehearsal.private_endpoint }
output "rehearsal_database_ip" { value = oci_database_autonomous_database.rehearsal.private_endpoint_ip }
output "rehearsal_tls_profiles" { value = local.rehearsal_profiles }
output "rehearsal_bastion_id" { value = one(oci_bastion_bastion.operator[*].id) }
output "rehearsal_session_ssh" { value = try(reverse(oci_bastion_session.operator[*].ssh_metadata)[0], null) }

