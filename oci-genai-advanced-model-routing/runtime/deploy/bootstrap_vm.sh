#!/usr/bin/env bash
set -euo pipefail
# Run on the dedicated prepared Ubuntu VM; no user OCI key is mounted.
WORKSHOP_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
PRIVATE_DIR="${RETAIL_PRIVATE_DIR:-$HOME/retail-private}"
MODEL_CONFIG="${RETAIL_MODEL_CONFIG:?Set path to reviewed instance-principal models.json}"
command -v podman >/dev/null
podman compose version
umask 077
mkdir -p "$PRIVATE_DIR"
chmod 700 "$PRIVATE_DIR"
python3 -m venv "$WORKSHOP_DIR/runtime/.bootstrap-venv"
if [[ ! -f "$PRIVATE_DIR/users.json" ]]; then
  "$WORKSHOP_DIR/runtime/.bootstrap-venv/bin/python" "$WORKSHOP_DIR/runtime/scripts/bootstrap.py" --directory "$PRIVATE_DIR" --participant workshop
fi
test -s "$PRIVATE_DIR/users.json"
test -s "$PRIVATE_DIR/gateway-keys.json"
podman build -f "$WORKSHOP_DIR/runtime/deploy/Dockerfile" -t localhost/retail-routing:pilot "$WORKSHOP_DIR"
IMAGE_ID="$(podman image inspect localhost/retail-routing:pilot --format '{{.Id}}')"
cat > "$PRIVATE_DIR/event.env" <<EOF
RETAIL_PROJECT=retail-routing
RETAIL_IMAGE=$IMAGE_ID
RETAIL_UID=$(id -u)
RETAIL_GID=$(id -g)
RETAIL_PRIVATE_DIR=$PRIVATE_DIR
RETAIL_MODEL_CONFIG=$MODEL_CONFIG
RETAIL_SECURE_COOKIE=${RETAIL_SECURE_COOKIE:-1}
RETAIL_RETRIEVAL=fixture-lexical
RETAIL_REVISION=${RETAIL_REVISION:-pilot}
RETAIL_IDENTITY=${RETAIL_IDENTITY:-instance_principal-configured-not-yet-verified}
EOF
chmod 600 "$PRIVATE_DIR/event.env"
podman compose --env-file "$PRIVATE_DIR/event.env" -f "$WORKSHOP_DIR/runtime/deploy/compose.yaml" up -d
podman compose --env-file "$PRIVATE_DIR/event.env" -f "$WORKSHOP_DIR/runtime/deploy/compose.yaml" ps
printf '%s\n' 'Stack started on VM loopback. Verify inference/identity; liveness alone is insufficient.'
