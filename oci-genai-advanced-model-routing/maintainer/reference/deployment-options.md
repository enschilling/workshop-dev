# Deployment Alternatives and OCI Identity

> Current implementation: see [runtime status](../../runtime/README.md). The source implements app/dashboard, embedded LiteLLM and native Switchyard. VM instance-principal inference and forced refresh passed on the pilot. Database/vector retrieval and full event-release gates remain open. The requirements below describe the full event target; the linked validation record identifies the completed pilot scope.


## Core choice: containers on a prepared VM

The Sandbox guide uses one assigned VM with a released Compose bundle. Images are built, scanned, pinned and prefetched before class. Learners inspect/start the stack and verify signed inference. IAM, network creation, database provisioning and registry bootstrap are organizer work.

The gateway is the OCI inference caller. Configure its provider/signing callback to use `InstancePrincipalsSecurityTokenSigner` with approved scoped IAM; do not mount a user's OCI configuration/private key into the container. Prove token refresh with a longer pilot. The blog's pinned gateway includes an instance-principal path, but adapting its runtime to the retail app still requires tests.

| Host | Runtime identity | Qualification needed |
| --- | --- | --- |
| OCI Compute VM | Instance principal at host boundary | Container metadata reachability, signer refresh, IAM and host isolation |
| OCI Container Instances | Container instance resource principal | Enable resource-principal exposure for the gateway container; use supported SDK signer and verify refresh |
| OKE | Prefer supported pod/workload identity | Qualify cluster/service-account/IAM/SDK requirements and the gateway's signer integration |

A VM process/container does not acquire its own isolated principal just because it has a different Unix user. All code able to use the host identity is within that trust boundary. Use a dedicated training VM and narrow service/compartment access.

## Organizer VM checklist

1. Provision the approved OS/architecture/shape and approved network path to OCI services. Check quota, capacity, current hourly costs and model entitlement before creating resources.
2. Create a dynamic group limited to the workshop gateway hosts and IAM grants sufficient for the selected inference APIs/models. Review the exact resource families/actions against the endpoint used. Do not copy broad tenancy-wide `manage all-resources` policies.
3. Prepare the database, schema/data isolation, document index and approved service connectivity. Database authentication is distinct from OCI GenAI authorization.
4. Prepare Podman/Compose, persistent ledger storage, HTTPS routing, participant auth, image digests and protected secret resolution.
5. Verify the gateway's identity using a real inference request and private audit/log correlation. Test that no API-key fallback masks a broken signer.
6. Test valid model permissions, forbidden registered groups, metadata protection, all exposed routes and long-running token renewal. Publish the nonsecret event handoff only after acceptance.

## Container Instances variant

Oracle's resource schema exposes `is_resource_principal_disabled` for each container. When qualifying this variant, explicitly enable the gateway container's access and use the OCI SDK resource-principal signer. The presence of a dynamic group alone is insufficient. Grant other containers principal access only if their own OCI calls require it.

The reviewed blog signer supports session/API-key/instance-principal modes, not a proven Container Instances resource-principal adaptation. Implement/test that signer branch, refresh, API/provider compatibility, registry access, health checks, logs, outbound networking and durable usage storage before publishing a learner variant. Do not relabel the VM guide as Container Instances without execution evidence.

## OKE variant

Prefer a gateway-specific service account and supported workload identity rather than granting every pod a node identity. Confirm the selected OKE cluster type, SDK and provider support the mechanism. The source blog stack uses the worker node's instance principal; that is a different security boundary and must be disclosed if retained.

Verify workload/service-account scoping, namespace isolation, secret resolution, database persistence, network policy and streamed event connectivity. Reuse an approved event cluster rather than asking 90-minute attendees to create one. No OKE manifest or tested OKE retail variant is supplied in this draft.

## Deployment artifact handoff

The release package must include a reviewed `compose.yaml`, nonsecret configuration template, digest-pinned images, participant paths, schema migration/bootstrap inputs, service readiness probes, policy/model mapping and cleanup instructions. Source artifacts are now in `runtime/deploy`; registry image release and the remaining event qualification gates are open. The guide intentionally avoids download links to nonexistent application artifacts.

## Cleanup responsibility

Stopping application containers preserves the VM and may preserve database/log/storage charges. Participant key revocation is separate. Organizers reconcile the resource ledger, retention needs and billing after class. Do not run destructive upstream teardown scripts against a different state/configuration or shared event stack.

## Primary references

- [Calling services from a VM](https://docs.oracle.com/en-us/iaas/Content/Identity/Tasks/callingservicesfrominstances.htm)
- [Container Instances resource schema](https://docs.oracle.com/en-us/iaas/tools/terraform-provider-oci/latest/docs/r/container_instances_container_instance.html)
- [Granting OKE workloads access](https://docs.oracle.com/en-us/iaas/Content/ContEng/Tasks/contenggrantingworkloadaccesstoresources.htm)
