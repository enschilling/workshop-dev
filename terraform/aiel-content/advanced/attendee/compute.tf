# Each reservation has a private app/gateway node and a separate non-admin learner node.
locals {
  nodes = local.event ? {
    app = { ip = var.app_ip, ocpus = var.app_ocpus, memory = var.app_memory_gb }
    vps = { ip = var.vps_ip, ocpus = var.vps_ocpus, memory = var.vps_memory_gb }
  } : {}
  shared = {
    OCI_REGION          = var.ociRegionIdentifier
    OCI_COMPARTMENT_ID  = var.ociCompartmentOcid
    OCI_CLI_AUTH        = "instance_principal"
    OCI_CLI_REGION      = var.ociRegionIdentifier
    AIEL_LEARNER_ID     = var.resId
    AIEL_MEMORY_STORE   = "AIEL_${upper(local.hash)}"
    AIEL_DB_EMBED_MODEL = "ALL_MINILM_L12_V2"
    AIEL_DB_EMBED_DIM   = "384"
    AIEL_GATEWAY_URL    = trimsuffix(var.gateway_url, "/")
    AIEL_APP_URL        = trimsuffix(var.app_url, "/")
  }
  server = merge(local.shared, local.gateway_app_env, {
    OCI_AUTH_MODE                 = "instance_principal"
    OCI_GENAI_PROJECT_OCID        = oci_generative_ai_project.evidence.id
    OCI_GENAI_SEMANTIC_STORE_OCID = one(oci_generative_ai_semantic_store.rehearsal[*].id)
    OCI_ADB_DATABASE_OCID         = local.database_id
    AIEL_ADB_HOST_PREFIX          = oci_database_autonomous_database.rehearsal.private_endpoint_label
    OCI_ADB_MCP_EXECUTE_TOOL      = "ASTERION_SIMULATIONS"
    AIEL_CONFIG_BUCKET            = oci_objectstorage_bucket.evidence.name
    AIEL_CONFIG_NAMESPACE         = oci_objectstorage_bucket.evidence.namespace
    AIEL_STATE_DIR                = "/mnt/asterion"
  })
  runtime = merge(local.gateway_operator_spec, {
    region         = var.ociRegionIdentifier
    compartment_id = var.ociCompartmentOcid
    app_budget_usd = var.gateway_budget_usd
    models         = { capable = { model = var.capable_model }, efficient = { model = var.efficient_model } }
  })
}

resource "oci_file_storage_file_system" "handoff" {
  count               = local.event ? 1 : 0
  depends_on          = [terraform_data.scope]
  availability_domain = var.availability_domain
  compartment_id      = var.ociCompartmentOcid
  display_name        = "${local.slug}-checkpoint"
  freeform_tags       = local.labels
}
resource "oci_file_storage_mount_target" "handoff" {
  count               = local.event ? 1 : 0
  depends_on          = [terraform_data.scope]
  availability_domain = var.availability_domain
  compartment_id      = var.ociCompartmentOcid
  subnet_id           = var.ociPrivateSubnetOcid
  ip_address          = var.fss_ip
  nsg_ids             = [var.fss_nsg_id]
  display_name        = "${local.slug}-mount"
  freeform_tags       = local.labels
}
resource "oci_file_storage_export" "handoff" {
  count          = local.event ? 1 : 0
  file_system_id = oci_file_storage_file_system.handoff[0].id
  export_set_id  = oci_file_storage_mount_target.handoff[0].export_set_id
  path           = "/${local.slug}"
  dynamic "export_options" {
    for_each = local.nodes
    content {
      source                         = "${export_options.value.ip}/32"
      access                         = export_options.key == "app" ? "READ_WRITE" : "READ_ONLY"
      identity_squash                = export_options.key == "app" ? "NONE" : "ALL"
      anonymous_uid                  = 1001
      anonymous_gid                  = 1001
      require_privileged_source_port = true
    }
  }
}

resource "oci_core_instance" "node" {
  for_each            = local.nodes
  depends_on          = [oci_objectstorage_object.pdf, oci_objectstorage_object.config, oci_file_storage_export.handoff, oci_generative_ai_semantic_store.rehearsal]
  availability_domain = var.availability_domain
  compartment_id      = var.ociCompartmentOcid
  display_name        = "${local.slug}-${each.key}"
  shape               = var.shape
  shape_config {
    ocpus         = each.value.ocpus
    memory_in_gbs = each.value.memory
  }
  freeform_tags = merge(local.labels, { role = each.key })
  create_vnic_details {
    subnet_id        = var.ociPrivateSubnetOcid
    assign_public_ip = false
    private_ip       = each.value.ip
    nsg_ids          = [local.nsgs[each.key]]
  }
  instance_options { are_legacy_imds_endpoints_disabled = true }
  source_details {
    source_type = "image"
    source_id   = data.oci_core_image.selected[0].id
  }
  metadata = {
    user_data = base64gzip("#cloud-config\n${yamlencode(local.init[each.key])}")
  }
  lifecycle {
    # OCI only runs cloud-init on first boot. Never silently update live user_data.
    replace_triggered_by = [terraform_data.bootstrap[each.key]]
  }
}

locals {
  init = {
    for role, node in local.nodes : role => {
      users      = role == "vps" ? [{ name = "learner", uid = 1001, lock_passwd = true, shell = "/bin/bash", ssh_authorized_keys = [trimspace(var.resUserPublicKey)] }] : []
      ssh_pwauth = false
      write_files = concat([
        { path = "/usr/local/sbin/bootstrap", permissions = "0700", content = file("${path.module}/bootstrap.sh") },
        { path = "/usr/local/sbin/install-role", permissions = "0700", content = file("${path.module}/install-${role}.sh") },
        { path = "/etc/asterion/runtime.json", permissions = "0644", content = jsonencode(role == "app" ? tomap(local.server) : tomap(merge(local.shared, local.gateway_vps_env))) }
        ], role == "app" ? [
        { path = "/etc/asterion/models.json", permissions = "0600", content = jsonencode(local.runtime) },
        { path = "/usr/local/sbin/asterion-gateway", permissions = "0700", content = file("${path.module}/gateway.py") },
        { path = "/usr/local/sbin/asterion-service", permissions = "0755", content = file("${path.module}/app.py") },
        { path = "/etc/systemd/system/asterion-gateway.service", permissions = "0644", content = file("${path.module}/gateway.service") },
        { path = "/etc/systemd/system/asterion.service", permissions = "0644", content = file("${path.module}/app.service") }
        ] : [
        { path = "/usr/local/bin/asterion-import", permissions = "0755", content = file("${path.module}/import.py") },
        { path = "/usr/local/bin/asterion-trek", permissions = "0755", content = file("${path.module}/trek_session.py") },
        { path = "/etc/profile.d/asterion.sh", permissions = "0644", content = "export OCI_CLI_AUTH=instance_principal\nexport OCI_CLI_REGION=${jsonencode(var.ociRegionIdentifier)}\n" }
      ])
      runcmd = [[
        "/usr/local/sbin/bootstrap", "${var.fss_ip}:/${local.slug}", role == "vps" ? "ro" : "rw",
        var.ociRegionIdentifier, oci_objectstorage_bucket.evidence.namespace, oci_objectstorage_bucket.evidence.name,
        oci_objectstorage_object.release[0].object, filesha256("${path.module}/assets/release.zip")
      ]]
    }
  }
}
resource "terraform_data" "bootstrap" {
  for_each         = local.nodes
  triggers_replace = sha256(yamlencode(local.init[each.key]))
}

# Only the assigned application may call the private database MCP service.
resource "oci_core_network_security_group_security_rule" "mcp_app" {
  count                     = local.event ? 1 : 0
  network_security_group_id = oci_core_network_security_group.rehearsal_ingress.id
  direction                 = "INGRESS"
  source                    = "${var.app_ip}/32"
  source_type               = "CIDR_BLOCK"
  protocol                  = "6"
  tcp_options {
    destination_port_range {
      min = 443
      max = 443
    }
  }
}
