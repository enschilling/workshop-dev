#!/opt/oci-cli/bin/python -I
"""Load only the seat's Tech Trek credentials for one invocation."""
import base64
import json
import os
from pathlib import Path
import re
import sys


def virtual_key(value):
    if len(value) < 32:
        raise ValueError("Invalid virtual key seed")
    return "sk-" + base64.urlsafe_b64encode(value.encode("utf-8")).decode("ascii").rstrip("=")


def session(bundle, schema):
    if set(bundle) != {"user", "password", "dsn", "gateway_key"} or not all(
            isinstance(x, str) and x.strip() for x in bundle.values()):
        raise ValueError("Invalid Tech Trek secret")
    user = bundle["user"].upper()
    if (not re.fullmatch(r"[A-Z][A-Z0-9_]{0,29}", user)
            or user in {"ADMIN", "SYS", "SYSTEM", "PDBADMIN", schema.upper()}
            or not bundle["gateway_key"].startswith("sk-") or len(bundle["gateway_key"]) < 32):
        raise ValueError("Expected a dedicated learner identity and virtual key")
    return dict(AIEL_REVIEW_SCHEMA=schema, AIEL_DB_USER=user, AIEL_DB_PASSWORD=bundle["password"],
                AIEL_DB_DSN=bundle["dsn"], AIEL_GATEWAY_KEY=bundle["gateway_key"])


if __name__ == "__main__":
    if os.getuid() != 1001 or len(sys.argv) != 2 or sys.argv[1] not in {"bind", "serve", "baseline", "verify"}:
        raise SystemExit("Run as learner: asterion-trek bind|serve|baseline|verify")
    import oci
    os.umask(0o077)
    os.chdir("/home/learner/asterion-launch")
    config = json.loads(Path("/etc/asterion/runtime.json").read_text())
    try:
        client = oci.secrets.SecretsClient({"region": config["OCI_REGION"]},
                    signer=oci.auth.signers.InstancePrincipalsSecurityTokenSigner())
        def read(name):
            value = client.get_secret_bundle(config.pop(name), stage="CURRENT").data
            return base64.b64decode(value.secret_bundle_content.content, validate=True).decode("utf-8").strip()

        bundle = {
            "user": config.pop("TREK_DB_USER"),
            "dsn": config.pop("TREK_DB_DSN"),
            "password": read("TREK_DB_PASSWORD_SECRET_OCID"),
            "gateway_key": virtual_key(read("TREK_GATEWAY_KEY_SECRET_OCID")),
        }
        config.update(session(bundle, config.pop("APP_SCHEMA")))
    except Exception:
        raise SystemExit("Check this seat's restricted Tech Trek session with your facilitator.") from None
    python = "/opt/trek/bin/python"
    os.execve(python, [python, "tech-trek/trek.py", sys.argv[1]],
              dict(HOME="/home/learner", PATH="/usr/local/bin:/usr/bin:/bin", **config))
