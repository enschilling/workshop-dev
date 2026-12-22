output "project_id" { value = oci_generative_ai_project.evidence.id }
output "bucket" { value = oci_objectstorage_bucket.evidence.name }
output "namespace" { value = oci_objectstorage_bucket.evidence.namespace }
output "config_object" { value = oci_objectstorage_object.config.object }
output "evidence_prefix" { value = "evidence/" }
output "database_id" { value = local.database_id }
output "database_ownership" { value = local.new_db ? "seat" : "external" }
output "database_private_endpoint" { value = local.new_db ? oci_database_autonomous_database.seat[0].private_endpoint : data.oci_database_autonomous_database.existing[0].private_endpoint }
output "app_loc" { value = local.event ? var.app_url : null }
output "litellm_ui" {
  description = "Operator only. Forward local port 4000 to the private app VM loopback port 4000 before opening."
  value       = local.event ? "http://127.0.0.1:4000/ui/" : null
}
output "vps_terminal" { value = local.event ? var.vps_url : null }
output "tech_trek_preview" { value = local.event ? var.preview_url : null }
output "seat_instances" { value = { for role, node in oci_core_instance.node : role => node.id } }
output "expires_at" { value = var.expires_at }
output "memory_store_id" { value = local.shared.AIEL_MEMORY_STORE }
