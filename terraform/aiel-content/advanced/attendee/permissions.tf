# ID supplied only after the seat's document connector exists.
variable "identity_region" {
  type        = string
  description = "Home region of this tenancy, for policy administration."
}
variable "connector_id" {
  type        = string
  default     = ""
  description = "Approved vector store connector for this reservation only."
  validation {
    condition     = var.connector_id == "" || can(regex("^ocid1[.]generativeaivectorconnector[.][a-z0-9.-]+$", var.connector_id))
    error_message = "Expected a single Generative AI vector connector OCID."
  }
}
provider "oci" {
  alias        = "home"
  tenancy_ocid = var.ociTenancyOcid
  region       = var.identity_region
}
locals {
  connector_scope = "request.principal.type='generativeaivectorconnector', request.principal.id='${var.connector_id}', target.bucket.name='${oci_objectstorage_bucket.evidence.name}'"
}
resource "oci_identity_policy" "evidence_reader" {
  count          = var.connector_id == "" ? 0 : 1
  provider       = oci.home
  compartment_id = var.ociCompartmentOcid
  name           = "${local.slug}-evidence-${local.hash}"
  description    = "List this seat's private evidence bucket and retrieve only the three published PDFs."
  statements = concat([
    "Allow any-user to read buckets in compartment id ${var.ociCompartmentOcid} where all {${local.connector_scope}}",
    "Allow any-user to inspect objects in compartment id ${var.ociCompartmentOcid} where all {${local.connector_scope}}"
  ], [for doc in sort(tolist(local.documents)) : "Allow any-user to read objects in compartment id ${var.ociCompartmentOcid} where all {${local.connector_scope}, target.object.name='evidence/${doc}'}"])
  freeform_tags = local.labels
}
