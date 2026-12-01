# Prepared VM deployment

## Reviewed plan and current gate

Target the same training tenancy/compartment/region as the workshop-helper assets, using a **new dedicated VM**. Existing helper resources must remain unchanged. Private target IDs and SSH material stay outside this repository. The approved VM is now running the app and gateway, both healthy. Native instance-principal inference, forced automatic SDK refresh, all six core HTTP cases and the browser flow passed. See the [execution record](../../maintainer/validation/RUNTIME.md) for exact artifacts and remaining event gates.

The prepared plan creates:

- One Ubuntu `VM.Standard.A1.Flex`, 1 OCPU, 8 GB RAM, 50 GB boot volume and public IP, in the existing approved subnet.
- One new NSG permitting SSH from the two existing operator /32 CIDRs and outbound traffic. The subnet's security lists also apply; inspect them before deployment. Host firewall restricts SSH; app and gateway bind loopback.
- One tenancy-level dynamic group whose rule is exactly `ALL {instance.id = '<NEW_VM_OCID>'}`.
- One policy in the selected training compartment: `Allow dynamic-group id <NEW_DYNAMIC_GROUP_OCID> to use generative-ai-family in compartment id <TARGET_COMPARTMENT_OCID>`.
- A new SSH public key on that VM; the private key stays with the operator. No user OCI signing key enters the deployment.

The grant permits the new VM to use the GenAI family in the compartment, broader than a single model ID. Other host processes with metadata access share that identity boundary. The dynamic group and policy persist until removed.

The user approved **$25/day** total. Estimated A1 compute/RAM is $0.528/day at the reviewed rates; plan an infrastructure allowance of $1/day plus a default $2/day app inference allowance. Storage/network/prices and other callers can change actual billing. The cloud-init schedules shutdown after 24 hours, **not termination**: boot storage/public resources/IAM may persist. Track and clean them explicitly.

Automatic approval review initially rejected provisioning. The user then explicitly approved this exact scope, and the resources were created. The user later explicitly approved one current-operator /32 SSH addition to this pilot NSG; no shared rules or extra IAM were changed. Reuse the private state on resume; do not create another VM. Local builds and operator-auth inference tests remain independent of VM identity qualification.

## Operator provisioning

Copy `vm.example.json` to a protected directory outside the checkout. Fill discovered target IDs, approved Ubuntu image/availability domain, operator CIDRs and SSH/cloud-init paths. Review `cloud-init.example.yaml`, install a tested Compose provider in the prepared image, and restrict host ingress before the event. Run from an OCI SDK environment:

```bash
python provision_vm.py --config /protected/vm.json --state /protected/vm-state.json
# Only after exact resource/IAM scope approval:
python provision_vm.py --config /protected/vm.json --state /protected/vm-state.json --apply
```

The state records IDs as resources are created. After a partial failure, inspect state and OCI before retrying; never delete the state or launch a second VM blindly. IAM propagation and A1 capacity may delay readiness. Region selection for OCI control-plane identity operations must be appropriate to the tenancy's home region.

## Build and start on the VM

On the dedicated host, prepare Podman, a Compose provider, Python 3 with venv, Git, CA certificates, `ufw` and a writable non-root home. The reviewed Ubuntu 24.04 image did not include `ufw`; install it explicitly and verify SSH-only host rules before starting the app. Clone this workshop at the reviewed revision. Copy `models.example.json` outside the checkout and replace the compartment/model/region/price references with reviewed values. Keep `oci_auth` set to `instance_principal`.

```bash
export RETAIL_MODEL_CONFIG=/protected/models.json
export RETAIL_PRIVATE_DIR="$HOME/retail-private"
export RETAIL_REVISION="<reviewed-source-revision>"
bash runtime/deploy/bootstrap_vm.sh
```

The script builds the image, records its immutable local ID, creates private participant credentials on first run, and starts app/gateway containers with host networking, non-root UID, read-only rootfs, dropped capabilities and persistent private state. The gateway listens at `127.0.0.1:4000`; the app listens at `127.0.0.1:8080`. Host networking provides OCI metadata access; do not expose a generic metadata-fetch tool. The two services share a single training-host trust boundary. This is not a multi-host SQLite deployment.

For a private operator pilot, set `RETAIL_SECURE_COOKIE=0` **before bootstrap**, and connect over an SSH tunnel:

```bash
ssh -i /protected/pilot-key -L 8080:127.0.0.1:8080 ubuntu@<assigned-vm>
```

Open `http://127.0.0.1:8080`. For an event, prepare a reviewed HTTPS reverse proxy/access path and leave Secure cookies enabled. No proxy/certificate automation is included here. Never publish port 4000 or mount an operator `.oci` directory.

Read the generated `access.json` privately to distribute per-participant logins. Gateway tokens stay server-side. A new participant requires bootstrap before startup or a controlled restart to load the updated registry. These generated files are not workshop assets to publish.

## Verify deployment identity end to end

1. Inspect healthy services, the exact built image ID and frozen source/config.
2. Execute a real bridge call through the app. Correlate its native OCI attempt with the new VM principal and available OCI audit evidence. A configured identity label or `/health/live` is insufficient.
3. Verify all three routing policies, all five read tools, ledger usage/cost, browser SSE updates, scoped exports and the registered forbidden-group denial. Repeat the matched controlled recovery case. Prove instance signer refresh after the credential refresh interval.
4. Run `scripts/verify_e2e.py` against the tunnel with `--allow-live-oci` and the protected access file. Preserve failures alongside successful reruns.
5. Test container restart/recovery, dependency installation and runtime architecture on A1. Local Windows execution does not prove Linux/ARM deployment.

Native signing/forced refresh, ARM containers, healthy probes and the six core HTTP cases are now verified. Full natural-expiry soak, event HTTPS, two-participant VM isolation and logout/reboot autostart remain untested. Publish a registry image and prepared event bundle only after the relevant gates pass; [runtime evidence](../../maintainer/validation/RUNTIME.md) distinguishes the tests already executed.

## Stop and cleanup

Export approved evidence first. Use the same private env file and Compose path to stop only this project's app/gateway. Retain or remove its protected directory under the agreed retention plan; it contains credentials and paid usage records. Revocation requires updating the registry and restarting the gateway; clearing a shell variable does not revoke a token.

For cloud cleanup, use the private state ledger to verify each resource belongs to this pilot. Terminate only the recorded pilot instance and its boot volume, remove only its policy and dynamic group, and delete its unattached NSG. Verify VNIC/public IP/volume state afterward. Do not touch the helper's subnet, security lists, container instances, policies, volumes or other existing VMs. A stopped VM is not complete cleanup.

## Verified pilot corrections

- Determine the actual approved operator source before launch; stale home/VPN CIDRs caused the initial SSH failure. A /32 change affects only the pilot NSG and must follow the event owner's approved access scope. Keep matching operator rules in the host firewall.
- Include `ufw` explicitly in the cloud-init package list; the tested Ubuntu image omitted it. This VM was manually remediated and UFW verified active; its original cloud-init error is retained as history. Fresh replay of the corrected template is not yet qualified.
- Keep the Dockerfile public-file permission normalization and the single executable health probe. Old podman-compose 1.0.6 misquoted inline Python; do not substitute startup success for healthy HTTP probes.
- Allow several minutes for the first keep-id image ownership mapping. Preserve image/dependency caches and qualify the first start before a 90-minute class.
- The pilot uses its existing login and active SSH path. It does not enable user lingering or add an observer account. Prepare any approved persistent service setup separately and verify logout/reboot behavior before an event.

## Optional inventory summary

On the individual learner VM, prepare the loopback Qwen3-1.7B Q8_0 server using the [inventory pilot setup](../../maintainer/validation/qwen-inventory/start.sh) from its own working directory. Keep its model files there. For rootless Podman on the prepared Ubuntu VM, enable lingering for the workshop OS account with `sudo loginctl enable-linger ubuntu` so its services survive SSH logout. On reboot, start the existing container with `podman start inventory-qwen-pilot`. Check `curl -fsS http://127.0.0.1:18087/health` before handoff.

Add the numeric field `inventory_summary_vm_usd_hour` to the top level of the live instance-principal model configuration, using the full VM hourly compute rate for the prepared shape. The validated 1-OCPU, 8-GB A1 VM used 0.022 USD/hour. Recreate the app after updating a bind-mounted config file. The efficient model must be OCI GPT-OSS-20B. Each learner can reopen their latest optional comparison until the app restarts. These results are held separately from the guided run ledger. OCI requests reserve and settle against the shared daily model allowance.
