# Third-party notices

LiteLLM and its dependencies retain their licenses. NVIDIA NeMo Switchyard and the pinned Python plugin are installed dependencies under their upstream terms; no Switchyard source is vendored here.

The small classifier artifact is trained from recorded outcome labels in `fede-kamel/oci-litellm-routing`, revision `99d6d0ab5d40b8a268ebd201ac1d41350799cdaa`. Its UPL-1.0 source license is included in `artifacts/SOURCE_LICENSE.txt`. Metadata records the data checksum and exclusions. The training method differs from the source encoder and its historic results do not establish current retail-model calibration.

The Harbor Retail tools, dashboard, gateway adapter and test provider are workshop implementation code. Synthetic provider outputs and synthetic price examples are explicitly labeled and are not measurements of OCI inference.
