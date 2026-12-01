#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
umask 077
python3 - <<'PY'
import json, urllib.request, pathlib
repo = 'Qwen/Qwen3-1.7B-GGUF'
meta = json.load(urllib.request.urlopen('https://huggingface.co/api/models/'+repo+'?blobs=true', timeout=45))
file = next(f for f in meta['siblings'] if f['rfilename']=='Qwen3-1.7B-Q8_0.gguf')
pathlib.Path('model-source.json').write_text(json.dumps(dict(repo=repo,revision=meta['sha'],file=file['rfilename'],sha256=file['lfs']['sha256']),indent=2))
PY
read -r url sha < <(python3 -c 'import json; m=json.load(open("model-source.json")); print("https://huggingface.co/"+m["repo"]+"/resolve/"+m["revision"]+"/"+m["file"],m["sha256"])')
if ! test -f model.gguf; then
  curl -fLsS --retry 3 "$url" -o model.partial
  echo "$sha  model.partial" | sha256sum --check
  mv model.partial model.gguf
fi
echo "$sha  model.gguf" | sha256sum --check
image=ghcr.io/ggml-org/llama.cpp:server
podman pull --arch arm64 "$image"
digest=$(podman image inspect "$image" --format '{{.Digest}}')
echo "$digest" > engine-digest.txt
podman run -d --name inventory-qwen-pilot --read-only --cap-drop=all --security-opt=no-new-privileges --memory=4g --user 0 --tmpfs /tmp -p 127.0.0.1:18087:8080 -v "$PWD/model.gguf:/pilot.gguf:ro" "ghcr.io/ggml-org/llama.cpp@$digest" -m /pilot.gguf --host 0.0.0.0 --port 8080 --threads 1 --threads-batch 1 -c 2048 -np 1 --jinja --alias qwen3-1.7b
for i in $(seq 1 120); do
  if curl -fs http://127.0.0.1:18087/health; then exit 0; fi
  sleep 1
done
podman logs --tail 12 inventory-qwen-pilot
exit 1
