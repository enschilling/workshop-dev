variable "ociTenancyOcid" {
  description = "Event tenancy OCID"
  type        = string
  validation {
    condition     = startswith(var.ociTenancyOcid, "ocid1.tenancy.")
    error_message = "Required input: Event tenancy OCID."
  }
}

variable "ociCompartmentOcid" {
  description = "Target attendee compartment OCID"
  type        = string
  validation {
    condition     = startswith(var.ociCompartmentOcid, "ocid1.compartment.")
    error_message = "Required input: Target attendee compartment OCID."
  }
}

variable "ociRegionIdentifier" {
  description = "Subscribed deployment region"
  type        = string
  validation {
    condition     = can(regex("^[a-z]+-[a-z0-9-]+-[0-9]+$", var.ociRegionIdentifier))
    error_message = "Required input: Subscribed deployment region."
  }
}

variable "resId" {
  description = "Unique reservation handle without personal data"
  type        = string
  validation {
    condition     = can(regex("^[a-zA-Z0-9_-]{1,64}$", var.resId))
    error_message = "Required input: Unique reservation handle without personal data."
  }
}

variable "vault_id" {
  description = "Existing regional Vault in the target compartment"
  type        = string
  validation {
    condition     = startswith(var.vault_id, "ocid1.vault.")
    error_message = "Required input: Existing regional Vault in the target compartment."
  }
}

variable "key_id" {
  description = "Existing enabled AES key in this Vault"
  type        = string
  validation {
    condition     = startswith(var.key_id, "ocid1.key.")
    error_message = "Required input: Existing enabled AES key in this Vault."
  }
}

variable "expires_at" {
  description = "UTC expiry for operator cleanup (RFC3339)"
  type        = string
  validation {
    condition     = can(timecmp(var.expires_at, var.expires_at))
    error_message = "Required input: UTC expiry for operator cleanup (RFC3339)."
  }
}

variable "allow_public_endpoints" {
  description = "Explicitly approve authenticated AIDP and wallet-only Lakehouse endpoints"
  type        = bool
  default     = false
  validation {
    condition     = var.allow_public_endpoints
    error_message = "Required input: Explicitly approve authenticated AIDP and wallet-only Lakehouse endpoints."
  }
}
