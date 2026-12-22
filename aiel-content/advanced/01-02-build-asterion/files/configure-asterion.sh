#!/usr/bin/env bash
# Run in OCI Cloud Shell with the assigned reservation identity and selected region.
set -euo pipefail
umask 077
command -v oci >/dev/null || { echo 'Use OCI Cloud Shell.' >&2; exit 1; }
command -v python3 >/dev/null
read -r -p 'Reservation evidence bucket name: ' bucket
read -r -p 'GenAI project OCID: ' project
read -r -p 'Unstructured vector store ID (vs_...): ' store
[[ $bucket =~ ^[[:alnum:]_.-]+$ && $bucket != -* ]] || { echo 'Check the bucket name.' >&2; exit 2; }
[[ $project =~ ^ocid1\.generativeaiproject\.oc[[:alnum:]]+\.[[:alnum:]-]*\.[[:alnum:]._-]+$ ]] ||
    { echo 'Use the full GenAI project OCID.' >&2; exit 2; }
[[ $store =~ ^vs_[[:alnum:]_-]+$ ]] || { echo 'Use the document store ID, starting vs_.' >&2; exit 2; }
tmp=$(mktemp -d)
trap 'rm -f "$tmp/config.json" "$tmp/current.json" "$tmp/project.json" "$tmp/connectors.json"; rmdir "$tmp"' EXIT
key=workshop/app-config.json
ns=$(oci os ns get --query data --raw-output)
osargs=(--namespace-name "$ns" --bucket-name "$bucket" --name "$key")
compartment=$(oci os bucket get --namespace-name "$ns" --bucket-name "$bucket" --query 'data."compartment-id"' --raw-output)
oci generative-ai generative-ai-project get --generative-ai-project-id "$project" >"$tmp/project.json"
oci generative-ai vector-store-connector-collection list-vector-store-connectors --compartment-id "$compartment" --vector-store-id "$store" --lifecycle-state ACTIVE >"$tmp/connectors.json"
etag=$(oci os object head "${osargs[@]}" --query etag --raw-output)
[[ -n $etag && $etag != null ]] || { echo 'Missing reservation configuration. Ask the facilitator.' >&2; exit 3; }
oci os object get "${osargs[@]}" --file "$tmp/current.json" >/dev/null
python3 - "$tmp" "$compartment" "$project" "$store" "$bucket" <<'PY'
import json,sys
from pathlib import Path
folder,compartment,project,store,bucket = sys.argv[1:]
def read(name):
    return json.loads((Path(folder)/name).read_text())
p=read("project.json")["data"]
if p["id"]!=project or p["compartment-id"]!=compartment or p["lifecycle-state"]!="ACTIVE":
    raise SystemExit("Select the active project in this reservation's compartment and region.")
items=read("connectors.json")["data"]["items"]
if not any(row.get("vector-store-id")==store and row.get("lifecycle-state")=="ACTIVE"
           and row.get("compartment-id")==compartment
           and len(sources := (row.get("configuration") or {}).get("storage-config-list") or []) == 1
           and sources[0].get("bucket-name")==bucket
           and sources[0].get("prefix-list")==["evidence/"] for row in items):
    raise SystemExit("No matching active connector. Check region, store ID and sync status.")
old=read("current.json")
if not isinstance(old,dict) or old.get("project_id")!=project or set(old)-{"project_id","vector_store_id"}:
    raise SystemExit("The selected bucket is not initialized for this project. Ask the facilitator.")
(Path(folder)/"config.json").write_text(json.dumps(dict(project_id=project,vector_store_id=store)))
PY
oci os object put "${osargs[@]}" --file "$tmp/config.json" --content-type application/json --if-match "$etag" --force --verify-checksum >/dev/null
echo 'Configuration saved. Return to Asterion and run Enterprise.'
