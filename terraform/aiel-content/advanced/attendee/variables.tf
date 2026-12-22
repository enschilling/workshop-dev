variable "ociTenancyOcid" {
  type        = string
  nullable    = false
  description = "Tenancy verified by the controller and ORM execution principal."
}

variable "ociCompartmentOcid" {
  type        = string
  nullable    = false
  description = "Approved seat compartment."
}

variable "ociRegionIdentifier" {
  type        = string
  nullable    = false
  description = "Canonical approved region."
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]+-[0-9]+$", var.ociRegionIdentifier))
    error_message = "Use a canonical region identifier."
  }
}

variable "resId" {
  type        = string
  nullable    = false
  description = "Unique lowercase reservation slug."
  validation {
    condition     = can(regex("^[a-z0-9][a-z0-9-]{2,35}$", var.resId))
    error_message = "Invalid resId. Unique lowercase reservation slug."
  }
}

variable "expires_at" {
  type        = string
  nullable    = false
  description = "UTC expiry used by the WMS reconciler."
  validation {
    condition     = can(timecmp(var.expires_at, var.expires_at)) && endswith(var.expires_at, "Z")
    error_message = "Invalid expires_at. UTC expiry used by the WMS reconciler."
  }
}

variable "inventory_verified" {
  type        = bool
  nullable    = false
  description = "Controller assertion after inventory, IAM, ownership and capacity preflight."
  default     = false
}

variable "delivery_mode" {
  type        = string
  nullable    = false
  description = "Use evidence for the private seat database, credentials and staged ingestion. Event adds the app, gateway, handoff and learner VM."
  default     = "evidence"
  validation {
    condition     = contains(["evidence", "event"], var.delivery_mode)
    error_message = "Choose evidence or event."
  }
}

variable "ociPrivateSubnetOcid" {
  type        = string
  nullable    = false
  description = "Private VCN subnet for the seat."
}

variable "database_nsg_id" {
  type        = string
  nullable    = false
  description = "Preapproved database network security group."
}

variable "database_ecpus" {
  type        = number
  nullable    = false
  description = "Provisioned ECPUs for a new 26ai database."
  default     = 2
  validation {
    condition     = var.database_ecpus >= 2 && floor(var.database_ecpus) == var.database_ecpus
    error_message = "Invalid database_ecpus. Provisioned ECPUs for a new 26ai database."
  }
}

variable "database_storage_gb" {
  type        = number
  nullable    = false
  description = "Provisioned storage GB for a new 26ai database."
  default     = 20
  validation {
    condition     = var.database_storage_gb >= 20 && floor(var.database_storage_gb) == var.database_storage_gb
    error_message = "Invalid database_storage_gb. Provisioned storage GB for a new 26ai database."
  }
}

variable "availability_domain" {
  type        = string
  nullable    = false
  description = "Availability domain for both nodes and private File Storage."
  default     = ""
}

variable "resUserPublicKey" {
  type        = string
  nullable    = false
  description = "Reservation user OpenSSH public key on the isolated learner VM only."
  default     = ""
}

variable "stock_image_id" {
  type        = string
  nullable    = false
  description = "Optional regional Oracle Linux 9 x86_64 platform image pin. Otherwise freeze newest compatible release at first apply."
  default     = ""
}

variable "app_nsg_id" {
  type        = string
  nullable    = false
  description = "Approved network group for the app and gateway node."
  default     = ""
}

variable "vps_nsg_id" {
  type        = string
  nullable    = false
  description = "Approved network group for the learner node."
  default     = ""
}

variable "fss_nsg_id" {
  type        = string
  nullable    = false
  description = "Approved group for the private checkpoint mount target."
  default     = ""
}

variable "app_ip" {
  type        = string
  nullable    = false
  description = "Reserved seat app private IPv4 address."
  default     = ""
}

variable "vps_ip" {
  type        = string
  nullable    = false
  description = "Reserved learner VPS private IPv4 address."
  default     = ""
}

variable "fss_ip" {
  type        = string
  nullable    = false
  description = "Reserved mount target IPv4 address."
  default     = ""
}

variable "shape" {
  type        = string
  nullable    = false
  description = "Approved x86_64 flexible VM shape."
  default     = "VM.Standard.E5.Flex"
  validation {
    condition     = can(regex("^VM[.]Standard[.]E[0-9]+[.]Flex$", var.shape))
    error_message = "Use an approved x86_64 E-series flexible shape."
  }
}

variable "app_ocpus" {
  type        = number
  nullable    = false
  description = "App VM OCPUs."
  default     = 2
  validation {
    condition     = var.app_ocpus >= 1
    error_message = "Invalid app_ocpus. App VM OCPUs."
  }
}

variable "app_memory_gb" {
  type        = number
  nullable    = false
  description = "App VM RAM in GB."
  default     = 16
  validation {
    condition     = var.app_memory_gb >= 1
    error_message = "Invalid app_memory_gb. App VM RAM in GB."
  }
}

variable "vps_ocpus" {
  type        = number
  nullable    = false
  description = "VPS OCPUs."
  default     = 1
  validation {
    condition     = var.vps_ocpus >= 1
    error_message = "Invalid vps_ocpus. VPS OCPUs."
  }
}

variable "vps_memory_gb" {
  type        = number
  nullable    = false
  description = "VPS RAM in GB."
  default     = 8
  validation {
    condition     = var.vps_memory_gb >= 1
    error_message = "Invalid vps_memory_gb. VPS RAM in GB."
  }
}

variable "app_url" {
  type        = string
  nullable    = false
  description = "Authenticated HTTPS app URL for this seat."
  default     = ""
}

variable "gateway_url" {
  type        = string
  nullable    = false
  description = "Authenticated HTTPS LiteLLM endpoint accepting the seat API key."
  default     = ""
}

variable "vps_url" {
  type        = string
  nullable    = false
  description = "Authenticated WMS browser terminal URL for the VPS."
  default     = ""
}

variable "preview_url" {
  type        = string
  nullable    = false
  description = "Authenticated WMS HTTPS preview of Tech Trek on the VPS."
  default     = ""
}

variable "schema_name" {
  type        = string
  nullable    = false
  description = "Isolated learner schema for 26ai and the governed view."
  default     = ""
}

variable "mcp_user" {
  type        = string
  nullable    = false
  description = "Bounded Database MCP principal."
  default     = ""
}

variable "capable_model" {
  type        = string
  nullable    = false
  description = "Verified OCI model with tool and image support, prefixed oci/."
  default     = ""
}

variable "efficient_model" {
  type        = string
  nullable    = false
  description = "Verified text model prefixed oci/."
  default     = ""
}

variable "gateway_budget_usd" {
  type        = number
  nullable    = false
  description = "LiteLLM budget in USD split 75% app and 25% learner tool key, subject to model cost support."
  default     = 2
  validation {
    condition     = var.gateway_budget_usd > 0
    error_message = "Invalid gateway_budget_usd. Maximum LiteLLM key budget in USD, subject to model cost support."
  }
}
