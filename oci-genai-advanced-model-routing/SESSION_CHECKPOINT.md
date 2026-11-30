# Workshop runtime checkpoint

Standalone Harbor Retail workshop in `oci-genai-advanced-model-routing`; one Sandbox variant, 90-minute planned guided session. Preserve both LiteLLM and native Switchyard, with the trained classifier as a separate comparison policy. AIEL Builder Advanced content remains separate.

Implemented under `runtime/`: app/UI, real routing engines, native OCI provider, read-only fixture tools, authentication/authorization, durable SSE/attempt ledger, cost projections, tests, dependency lock and VM source artifacts. [Execution evidence](validation/RUNTIME.md) records local and live operator-auth results, including failures and honest cost limits.

Target discovery matched the helper assets' existing training tenancy/compartment/host region, with OCI inference in Chicago. User authorized $25/day. Private target IDs, keys, operator config, access files and raw runtime databases remain outside this public package. Existing helper assets were untouched.

User subsequently approved the exact VM/NSG/SSH-key/dynamic-group/GenAI-policy scope. Resources are now created, the VM is RUNNING, and the exact single-VM rule and compartment GenAI statement are verified. Private IDs/host/keys remain in the operator ledger. Existing helper resources were untouched.

Guest deployment is blocked by SSH reachability from the operator machine. Boot console proves SSH listening; WSL reports refused and native Windows times out. No ingress was broadened. The operator was asked for the approved SSH network/proxy. Run Command has no existing execution policy; its unexecuted read-only probe was canceled, with no new IAM added. Cloud-init shutdown is scheduled November 30, 2026, 8:22 PM PST. Firewall setup failed because `ufw` was missing; template corrected, running host correction pending access. App bundle remains local; no VM inference occurred. Resume on this same VM, do not create a duplicate.

Remaining: VM principal/refresh, Linux/ARM build/Compose (Docker Hub timeout blocked local build), immutable release image, Oracle 26ai vector retrieval (current retrieval is fixture-lexical), HTTPS/restart/cleanup qualification, repeated quality benchmark and timed human pilot. No commits or pushes are authorized by this checkpoint.
