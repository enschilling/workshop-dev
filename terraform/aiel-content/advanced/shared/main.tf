terraform {
  required_version = "~> 1.5.0"
  required_providers {
    oci = {
      source  = "oracle/oci"
      version = "= 9.16.0"
    }
  }
}
variable "tenancy_id" { type = string }
variable "region" { type = string }
variable "compartment_id" { type = string }
variable "alias" {
  type = string
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,35}$", var.alias))
    error_message = "Provide a unique short allocation alias."
  }
}
variable "network" {
  type = string
  validation {
    condition     = can(cidrnetmask(var.network)) && can(regex("^(10\\.|192\\.168\\.|172\\.(1[6-9]|2[0-9]|3[01])\\.).*/24$", var.network))
    error_message = "Review a private IPv4 /24 network before planning."
  }
}
variable "inventory_verified" {
  type    = bool
  default = false
}
provider "oci" {
  tenancy_ocid = var.tenancy_id
  region       = var.region
}
data "oci_identity_tenancy" "target" { tenancy_id = var.tenancy_id }
data "oci_identity_compartment" "target" { id = var.compartment_id }
resource "terraform_data" "gate" {
  input = var.alias
  lifecycle {
    precondition {
      condition     = var.inventory_verified && data.oci_identity_compartment.target.state == "ACTIVE" && data.oci_identity_tenancy.target.id == var.tenancy_id
      error_message = "Verify dedicated scope, compartment ancestry, IAM, region, alias and CIDR availability before planning."
    }
  }
}
locals {
  tags   = { application = "asterion", allocation = var.alias, role = "foundation" }
  subnet = cidrsubnet(var.network, 1, 0)
}
resource "oci_core_vcn" "private" {
  depends_on     = [terraform_data.gate]
  compartment_id = var.compartment_id
  cidr_blocks    = [var.network]
  dns_label      = "asterion"
  display_name   = var.alias
  freeform_tags  = local.tags
}
resource "oci_core_nat_gateway" "egress" {
  compartment_id = var.compartment_id
  vcn_id         = oci_core_vcn.private.id
  display_name   = var.alias
  freeform_tags  = local.tags
}
resource "oci_core_route_table" "private" {
  compartment_id = var.compartment_id
  vcn_id         = oci_core_vcn.private.id
  display_name   = var.alias
  route_rules {
    destination       = "0.0.0.0/0"
    destination_type  = "CIDR_BLOCK"
    network_entity_id = oci_core_nat_gateway.egress.id
  }
  freeform_tags = local.tags
}
resource "oci_core_security_list" "private" {
  compartment_id = var.compartment_id
  vcn_id         = oci_core_vcn.private.id
  display_name   = var.alias
  # No default VCN rules. Grant private access separately through the role NSGs.
  freeform_tags = local.tags
}
resource "oci_core_subnet" "seat" {
  compartment_id             = var.compartment_id
  vcn_id                     = oci_core_vcn.private.id
  cidr_block                 = local.subnet
  dns_label                  = "seat"
  display_name               = var.alias
  route_table_id             = oci_core_route_table.private.id
  security_list_ids          = [oci_core_security_list.private.id]
  prohibit_public_ip_on_vnic = true
  freeform_tags              = local.tags
}
resource "oci_core_network_security_group" "seat" {
  for_each       = toset(["app", "vps", "fss", "adb"])
  compartment_id = var.compartment_id
  vcn_id         = oci_core_vcn.private.id
  display_name   = format("%s-%s", var.alias, each.key)
  freeform_tags  = local.tags
}
locals {
  # One rehearsal seat per network. No Internet ingress, public IPs or SSH rules.
  paths = {
    rpc    = { protocol = "6", lo = 111, hi = 111, target = "fss" }
    nfs    = { protocol = "6", lo = 2048, hi = 2050, target = "fss" }
    rpcudp = { protocol = "17", lo = 111, hi = 111, target = "fss" }
    nfsudp = { protocol = "17", lo = 2048, hi = 2050, target = "fss" }
    tls    = { protocol = "6", lo = 1521, hi = 1522, target = "adb" }
  }
  rules = { for pair in setproduct(["app", "vps"], keys(local.paths), ["INGRESS", "EGRESS"]) :
  join("-", pair) => merge(local.paths[pair[1]], { client = pair[0], direction = pair[2] }) }
}
resource "oci_core_network_security_group_security_rule" "seat" {
  for_each                  = local.rules
  network_security_group_id = oci_core_network_security_group.seat[each.value.direction == "INGRESS" ? each.value.target : each.value.client].id
  direction                 = each.value.direction
  protocol                  = each.value.protocol
  source_type               = each.value.direction == "INGRESS" ? "NETWORK_SECURITY_GROUP" : null
  source                    = each.value.direction == "INGRESS" ? oci_core_network_security_group.seat[each.value.client].id : null
  destination_type          = each.value.direction == "EGRESS" ? "NETWORK_SECURITY_GROUP" : null
  destination               = each.value.direction == "EGRESS" ? oci_core_network_security_group.seat[each.value.target].id : null
  dynamic "tcp_options" {
    for_each = each.value.protocol == "6" ? [1] : []
    content {
      destination_port_range {
        min = each.value.lo
        max = each.value.hi
      }
    }
  }
  dynamic "udp_options" {
    for_each = each.value.protocol == "17" ? [1] : []
    content {
      destination_port_range {
        min = each.value.lo
        max = each.value.hi
      }
    }
  }
}
resource "oci_core_network_security_group_security_rule" "packages" {
  for_each                  = toset(["app", "vps"])
  network_security_group_id = oci_core_network_security_group.seat[each.key].id
  direction                 = "EGRESS"
  destination               = "0.0.0.0/0"
  destination_type          = "CIDR_BLOCK"
  protocol                  = "6"
  tcp_options {
    destination_port_range {
      min = 443
      max = 443
    }
  }
}
resource "oci_kms_vault" "app" {
  depends_on     = [terraform_data.gate]
  compartment_id = var.compartment_id
  display_name   = var.alias
  vault_type     = "DEFAULT"
  freeform_tags  = local.tags
  lifecycle { prevent_destroy = true }
}
resource "oci_kms_key" "app" {
  compartment_id      = var.compartment_id
  display_name        = var.alias
  management_endpoint = oci_kms_vault.app.management_endpoint
  protection_mode     = "SOFTWARE"
  key_shape {
    algorithm = "AES"
    length    = 32
  }
  freeform_tags = local.tags
  lifecycle { prevent_destroy = true }
}
output "seat_network" {
  value = {
    ociPrivateSubnetOcid = oci_core_subnet.seat.id
    database_nsg_id      = oci_core_network_security_group.seat["adb"].id
    app_nsg_id           = oci_core_network_security_group.seat["app"].id
    vps_nsg_id           = oci_core_network_security_group.seat["vps"].id
    fss_nsg_id           = oci_core_network_security_group.seat["fss"].id
    app_ip               = cidrhost(local.subnet, 10)
    vps_ip               = cidrhost(local.subnet, 11)
    fss_ip               = cidrhost(local.subnet, 12)
  }
}
output "vault_id" { value = oci_kms_vault.app.id }
output "key_id" { value = oci_kms_key.app.id }
