variable "ociTenancyOcid" { type = string }
variable "ociCompartmentOcid" { type = string }
variable "ociRegionIdentifier" { type = string }
variable "identity_region" { type = string }
variable "resId" { type = string }
variable "expires_at" { type = string }
variable "database_id" { type = string }
variable "namespace" { type = string }

provider "oci" {
  alias        = "home"
  tenancy_ocid = var.ociTenancyOcid
  region       = var.identity_region
}

locals {
  suffix    = substr(sha256(join("/", [var.ociTenancyOcid, var.ociCompartmentOcid, var.ociRegionIdentifier, var.resId])), 0, 12)
  name      = "aiel-fdn-${local.suffix}-ice"
  tags      = { owner = "aiel-foundation", allocation = var.resId, expires_at = var.expires_at }
  principal = "request.principal.type='autonomousdatabase', request.principal.id='${var.database_id}'"
  event_csv = "${path.module}/fuel_pump_telemetry.csv"
  assets    = fileset("${path.module}/ice", "bronze/fuel_pump_telemetry/**")
}

data "oci_database_autonomous_database" "assigned" {
  autonomous_database_id = var.database_id
}

resource "oci_objectstorage_bucket" "ice" {
  compartment_id = var.ociCompartmentOcid
  namespace      = var.namespace
  name           = local.name
  access_type    = "NoPublicAccess"
  freeform_tags  = local.tags
  lifecycle {
    precondition {
      condition     = try(filesha256(local.event_csv), "") == "2d0d37ec4a25357413da602d8f941f797b7c540373b6a7702cd4df6caea689d3"
      error_message = "Build the seat archive from the approved Asterion event CSV."
    }
    precondition {
      condition     = var.ociRegionIdentifier == "us-phoenix-1" && data.oci_database_autonomous_database.assigned.compartment_id == var.ociCompartmentOcid && data.oci_database_autonomous_database.assigned.freeform_tags["reservation"] == var.resId && data.oci_database_autonomous_database.assigned.display_name == "aiel-fdn-${local.suffix}" && length(local.assets) == 5
      error_message = "Check seat, region and Iceberg snapshot."
    }
  }
}

resource "oci_objectstorage_object" "bronze" {
  for_each  = local.assets
  namespace = var.namespace
  bucket    = oci_objectstorage_bucket.ice.name
  object    = each.value
  source    = "${path.module}/ice/${each.value}"
}

resource "oci_identity_policy" "seat" {
  provider       = oci.home
  compartment_id = var.ociCompartmentOcid
  name           = local.name
  freeform_tags  = local.tags
  description    = "Read one private telemetry bucket and invoke chat from the assigned Lakehouse"
  statements = [
    "Allow any-user to read objects in compartment id ${var.ociCompartmentOcid} where all {${local.principal}, target.bucket.name='${oci_objectstorage_bucket.ice.name}'}",
    "Allow any-user to use generative-ai-chat in compartment id ${var.ociCompartmentOcid} where all {${local.principal}, request.region='phx'}"
  ]
}

output "telemetry_sha256" {
  description = "Source CSV digest for the nine Foundation event laps"
  value       = filesha256(local.event_csv)
}
