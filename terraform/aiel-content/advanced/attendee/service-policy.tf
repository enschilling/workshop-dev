variable "isolated_vm_policies" {
  type        = bool
  default     = false
  description = "Enable scoped app and VPS service permissions exclusively in a dedicated attendee compartment. Never enable in a shared compartment."
}

variable "enable_semantic_policy" {
  type        = bool
  default     = false
  description = "Grant the assigned semantic store scoped database and inference service access after approval."
}

# Include alongside integrated/permissions.tf. No principal until the owning
# resource exists. Never make a store, VM or its bootstrap depend on these policies.
locals {
  service_policy_location = "in compartment id ${var.ociCompartmentOcid}"
  semantic_condition = var.enable_semantic_store ? join(", ", [
    "request.principal.type='generativeaisemanticstore'",
    "request.principal.id='${oci_generative_ai_semantic_store.rehearsal[0].id}'"
  ]) : null
  vm_condition = {
    for role, node in oci_core_instance.node : role =>
    "request.principal.type='instance', request.principal.id='${node.id}'"
  }

  # The app VM also runs LiteLLM provisioning, so it must read both virtual
  # key seeds. The VPS only needs its two dedicated runtime secrets.
  vm_bundle_ids = {
    app = concat([
      for key in ["app", "trek", "master", "salt", "ui_user", "ui_password", "postgres"] :
      local.gateway_secret_ids[key]
      ], [
      oci_vault_secret.rehearsal_user["app"].id,
      oci_vault_secret.rehearsal_user["mcp"].id
    ])
    vps = [
      local.gateway_secret_ids.trek,
      oci_vault_secret.rehearsal_user["trek"].id
    ]
  }
  chat_model_ids = [for model in [var.capable_model, var.efficient_model] : trimprefix(model, "oci/")]
}

# The semantic store can use only the enrichment and query connections. The
# ADB is the sole database target. No ordinary DB systems or wallet generation.
resource "oci_identity_policy" "semantic_service" {
  count          = var.enable_semantic_store && var.enable_semantic_policy ? 1 : 0
  provider       = oci.home
  compartment_id = var.ociCompartmentOcid
  name           = "${local.slug}-semantic-${local.hash}"
  description    = "Allow the assigned semantic store to enrich the approved simulation view."
  freeform_tags  = local.labels
  statements = concat(
    [for key in ["enrichment", "querying"] :
      "Allow any-user to use database-tools-connections ${local.service_policy_location} where all {${local.semantic_condition}, target.resource.id='${oci_database_tools_database_tools_connection.rehearsal[key].id}'}"
    ],
    [for key in ["enrichment", "querying"] :
      "Allow any-user to {SECRET_READ, SECRET_BUNDLE_READ} ${local.service_policy_location} where all {${local.semantic_condition}, target.secret.id='${oci_vault_secret.rehearsal_user[key].id}'}"
    ],
    [
      "Allow any-user to read autonomous-databases ${local.service_policy_location} where all {${local.semantic_condition}, target.database.id='${oci_database_autonomous_database.rehearsal.id}', request.operation='GetAutonomousDatabase'}",
      # Semantic enrichment uses service-selected models, not the LiteLLM route.
      "Allow any-user to use generative-ai-chat ${local.service_policy_location} where all {${local.semantic_condition}}",
      "Allow any-user to use generative-ai-text-embedding ${local.service_policy_location} where all {${local.semantic_condition}}"
    ]
  )
}

resource "oci_identity_policy" "seat_vm" {
  for_each       = { for role, node in local.nodes : role => node if var.isolated_vm_policies }
  provider       = oci.home
  compartment_id = var.ociCompartmentOcid
  name           = "${local.slug}-${each.key}-${local.hash}"
  description    = "Runtime access for one assigned ${each.key} instance."
  freeform_tags  = local.labels
  statements = concat(
    [for secret in local.vm_bundle_ids[each.key] :
      "Allow any-user to {SECRET_BUNDLE_READ} ${local.service_policy_location} where all {${local.vm_condition[each.key]}, target.secret.id='${secret}'}"
    ],
    [for object in(each.key == "app" ? [oci_objectstorage_object.release[0].object, oci_objectstorage_object.config.object] : [oci_objectstorage_object.release[0].object]) :
      "Allow any-user to {OBJECT_READ} ${local.service_policy_location} where all {${local.vm_condition[each.key]}, target.bucket.name='${oci_objectstorage_bucket.evidence.name}', target.object.name='${object}'}"
    ],
    each.key == "app" ? [for model in local.chat_model_ids :
      "Allow any-user to use generative-ai-chat ${local.service_policy_location} where all {${local.vm_condition[each.key]}, target.model.id='${model}'}"
    ] : [],
    # These APIs expose compartment-level permissions. Keep the seat isolated.
    each.key == "app" ? [
      "Allow any-user to {GENERATIVE_AI_VECTORSTORE_READ, GENERATIVE_AI_SEMANTIC_STORE_READ, GENERATIVE_AI_SQL_FROM_NL_GENERATE} ${local.service_policy_location} where all {${local.vm_condition[each.key]}}"
    ] : []
  )
  lifecycle {
    precondition {
      condition     = alltrue([for id in local.chat_model_ids : can(regex("^[a-zA-Z0-9][a-zA-Z0-9._:-]*$", id))])
      error_message = "Use two native OCI model identifiers safe for exact IAM conditions."
    }
  }
}

