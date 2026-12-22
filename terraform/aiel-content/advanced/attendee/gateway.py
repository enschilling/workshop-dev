"""Configure only this VM's gateway. No OCI management operations."""
import base64
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

import requests

sys.path.insert(0, "/opt/asterion")
from gateway.bootstrap import GROUPS, Management, configure
from oci_iam_auth import make_iam_auth
from oci_vault_secrets import read_secret_value


def virtual_key(value):
    if len(value) < 32:
        raise ValueError("Invalid virtual key seed")
    return "sk-" + base64.urlsafe_b64encode(value.encode("utf-8")).decode("ascii").rstrip("=")


def ensure_key(api, key, alias, groups, budget):
    """Create a missing key once. Refuse an existing key with a different scope."""
    headers = {"Authorization": "Bearer " + key}
    response = requests.get(api.base + "/v1/models", headers=headers, timeout=10)
    if response.status_code == 401:
        api.post("/key/generate", json={
            "key": key, "models": list(groups), "key_alias": alias,
            "duration": "24h", "max_budget": budget, "rpm_limit": 20,
        })
    elif not response.ok:
        raise RuntimeError("Cannot confirm existing virtual key status")
    # Allow proxy caches to converge without ever requesting a second key.
    for _ in range(30):
        response = requests.get(api.base + "/v1/models", headers=headers, timeout=10)
        if response.ok and {m["id"] for m in response.json()["data"]} == set(groups):
            return
        time.sleep(2)
    raise RuntimeError("Verify exact virtual key model permissions")


def start():
    env = json.loads(Path("/etc/asterion/runtime.json").read_text())
    spec = json.loads(Path("/etc/asterion/models.json").read_text())
    mount = env["AIEL_STATE_DIR"]
    if not os.path.ismount(mount):
        raise RuntimeError("No FSS export")
    os.chown(mount,1001,1001)
    os.chmod(mount,0o700)
    auth = make_iam_auth(region=env["OCI_REGION"],auth_mode="instance_principal")
    refs = spec["gateway_secret_ids"]
    fields = {
        "LITELLM_MASTER_KEY": "master", "LITELLM_SALT_KEY": "salt",
        "UI_USERNAME": "ui_user", "UI_PASSWORD": "ui_password", "POSTGRES_PASSWORD": "postgres",
    }
    if (set(refs) != set(fields.values()) | {"app", "trek"}
            or len(set(refs.values())) != len(refs)
            or refs["app"] != env["AIEL_GATEWAY_KEY_SECRET_OCID"]):
        raise ValueError("Missing or repeated gateway secret reference")
    values = {role: read_secret_value(ref, auth) for role, ref in refs.items()}
    if len(set(values.values())) != len(values) or not all(values.values()):
        raise ValueError("Invalid gateway credentials")
    appkey, vpskey = virtual_key(values["app"]), virtual_key(values["trek"])
    private = {field: values[role] for field, role in fields.items()}
    private["LITELLM_MASTER_KEY"] = virtual_key(values["master"])
    os.environ.update(private)
    pw = quote(private["POSTGRES_PASSWORD"],safe="")
    os.environ["DATABASE_URL"] = f"postgresql://litellm:{pw}@db:5432/litellm"
    subprocess.run(["docker","compose","-p","asterion","up","-d","--no-build","--pull","never"],
                   check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=150)
    api = Management()
    for _ in range(60):
        try:
            if requests.get(api.base+"/health/liveliness",timeout=2).ok:
                break
        except requests.RequestException:
            pass
        time.sleep(2)
    else:
        raise RuntimeError("Gateway unavailable")
    configure(spec,api)
    budget = float(spec["app_budget_usd"])
    ensure_key(api,appkey,"asterion-app",GROUPS,budget * 0.75)
    ensure_key(api,vpskey,"asterion-trek",("oci-review-tools",),budget * 0.25)
    headers = {"Authorization":"Bearer "+appkey}
    response = requests.get(api.base+"/model/info",headers=headers,timeout=10)
    if not response.ok or not set(GROUPS).issubset({m["model_name"] for m in response.json()["data"]}):
        raise RuntimeError("Verify virtual key group permissions")


if __name__ == "__main__":
    try:
        start()
    except Exception as exc:
        # SDK and subprocess exceptions can contain sensitive data.
        raise SystemExit(f"Gateway preflight failed ({type(exc).__name__}). Check private operator setup.") from None
