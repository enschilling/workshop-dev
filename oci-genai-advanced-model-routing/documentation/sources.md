# Sources and Evidence Boundaries

> Current implementation: see [runtime status](../runtime/README.md). The source implements app/dashboard, embedded LiteLLM and native Switchyard. Database/vector retrieval and VM identity qualification remain open. Architectural requirements below describe the full event target; they are not evidence of completed cloud deployment.


## Inspiration

Federico Kamelhar's user-supplied November 12, 2026 blog, *LiteLLM now routes every request to the right OCI Generative AI model with a trained classifier*, provides the gateway/routing/control-room pattern. No canonical blog URL was supplied, so none is invented here.

The reviewed [reference implementation](https://github.com/fede-kamel/oci-litellm-routing) was inspected at commit `99d6d0ab5d40b8a268ebd201ac1d41350799cdaa`. It is a Northwind sample, not the Harbor Retail app defined in this workshop. Original code/dependencies retain their own terms; the runtime includes a newly trained classifier derived from its historical outcome data, with source revision and UPL license retained in `runtime/artifacts/`.

## Technical sources

| Topic | Primary reference |
| --- | --- |
| Gateway, control room and known limitations | [Pinned README](https://github.com/fede-kamel/oci-litellm-routing/blob/99d6d0ab5d40b8a268ebd201ac1d41350799cdaa/README.md) |
| Instance-principal signer | [Signing callback](https://github.com/fede-kamel/oci-litellm-routing/blob/99d6d0ab5d40b8a268ebd201ac1d41350799cdaa/gateway/oci_session_signer.py) |
| Router rules and trained ladder | [Router](https://github.com/fede-kamel/oci-litellm-routing/blob/99d6d0ab5d40b8a268ebd201ac1d41350799cdaa/classifier/router_model.py), [ladder](https://github.com/fede-kamel/oci-litellm-routing/blob/99d6d0ab5d40b8a268ebd201ac1d41350799cdaa/classifier/ladder.py) |
| OCI provider | [LiteLLM provider documentation](https://docs.litellm.ai/docs/providers/oci) |
| Native Switchyard stage routing | [LiteLLM integration article](https://docs.litellm.ai/blog/switchyard-tool-aware-routing) |
| NVIDIA integration variants/limits | [Switchyard](https://github.com/NVIDIA-NeMo/Switchyard) |
| VM identity | [OCI instance principals](https://docs.oracle.com/en-us/iaas/Content/Identity/Tasks/callingservicesfrominstances.htm) |
| Container Instances identity exposure | [OCI resource schema](https://docs.oracle.com/en-us/iaas/tools/terraform-provider-oci/latest/docs/r/container_instances_container_instance.html) |
| OKE workload identity | [OCI workload resource access](https://docs.oracle.com/en-us/iaas/Content/ContEng/Tasks/contenggrantingworkloadaccesstoresources.htm) |
| Retrieval foundation | [Oracle AI Vector Search](https://www.oracle.com/database/ai-vector-search/) |

Identity and integration documentation was rechecked November 29, 2026. That source review does not validate the proposed retail image, chosen models, IAM or event network. Do not assume the reference's pinned LiteLLM, the current native Switchyard strategy and NVIDIA's experimental checkout plugin have identical behavior.

## Claims to preserve accurately

- Embeddings inside a routing classifier do not constitute the application's RAG vector store.
- The source length rule counts characters, approximately tokens; it is separate from a model context-window check.
- A quality probability/bar is an estimate, not a correctness guarantee. The chosen learned route subset differs from the full capability portfolio.
- The source's evaluation metrics have distinct denominators for difficulty answer quality and code/language routing. Historical experimental totals are not current prices or retail savings.
- Some streamed Responses paths in the sample have incomplete input-token usage. This is a release-critical accounting test, not a reason to display missing tokens as zero.
- A scoped virtual key remains an application credential even when OCI calls use workload identity. It belongs only in the approved server-side secret path.
- Real-time routing requires observed runtime events. The retail event stream/ledger/dashboard are implemented in `runtime/`; consult the validation record for execution evidence.
- All Harbor Retail records, policy text, demand assumptions, freight options and cost-example numbers are fictional teaching data.

The workshop is separate from the AIEL Builder Advanced race scenario. Useful validated components may be reused, but no shared live pipeline or common runtime is claimed.
