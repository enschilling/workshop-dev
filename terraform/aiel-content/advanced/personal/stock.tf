# Freeze the initial platform image. New Oracle Linux builds do not rotate running seats.
data "oci_core_images" "stock" {
  count            = local.event && var.stock_image_id == "" ? 1 : 0
  compartment_id   = var.ociCompartmentOcid
  operating_system = "Oracle Linux"
  shape            = var.shape
  state            = "AVAILABLE"
  sort_by          = "TIMECREATED"
  sort_order       = "DESC"
  filter {
    name   = "display_name"
    regex  = true
    values = ["^Oracle-Linux-9[.][0-9]+-[0-9.]+-[0-9]+$"]
  }
}

resource "terraform_data" "stock" {
  count            = local.event ? 1 : 0
  input            = var.stock_image_id != "" ? var.stock_image_id : data.oci_core_images.stock[0].images[0].id
  triggers_replace = [var.stock_image_id, var.shape]
  lifecycle {
    ignore_changes = [input]
  }
}

data "oci_core_image" "selected" {
  count    = local.event ? 1 : 0
  image_id = terraform_data.stock[0].output
  lifecycle {
    postcondition {
      condition     = self.operating_system == "Oracle Linux" && can(regex("^Oracle-Linux-9[.][0-9]+-[0-9.]+-[0-9]+$", self.display_name)) && self.state == "AVAILABLE"
      error_message = "Supply a current regional Oracle Linux 9 x86_64 platform image."
    }
  }
}

resource "oci_objectstorage_object" "release" {
  count        = local.event ? 1 : 0
  namespace    = oci_objectstorage_bucket.evidence.namespace
  bucket       = oci_objectstorage_bucket.evidence.name
  object       = "release/asterion-launch.zip"
  source       = "${path.module}/assets/release.zip"
  content_type = "application/zip"
  metadata     = { sha256 = filesha256("${path.module}/assets/release.zip") }
  lifecycle {
    replace_triggered_by = [terraform_data.release]
  }
}

resource "terraform_data" "release" {
  input = local.event ? filesha256("${path.module}/assets/release.zip") : null
}

output "stock_image_id" { value = local.event ? data.oci_core_image.selected[0].id : null }
output "release_sha256" { value = terraform_data.release.output }
