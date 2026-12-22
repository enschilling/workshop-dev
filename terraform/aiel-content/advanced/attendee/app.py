"""Start the live service with the seat's generated database and gateway credentials."""
import base64
from contextlib import ExitStack
import json
import os
from pathlib import Path
import sys


def virtual_key(value):
    if len(value) < 32:
        raise ValueError("Invalid virtual key seed")
    return "sk-" + base64.urlsafe_b64encode(value.encode("utf-8")).decode("ascii").rstrip("=")


def start():
    os.umask(0o077)
    config = json.loads(Path("/etc/asterion/runtime.json").read_text())
    state = config["AIEL_STATE_DIR"]
    if not os.path.ismount(state) or not os.access(state, os.W_OK):
        raise RuntimeError("Missing reservation state export")
    if not config["AIEL_DB_DSN"] or config["AIEL_DB_USER"] != config["ASTERION_SCHEMA"]:
        raise RuntimeError("Invalid seat database binding")
    os.environ.update(config)
    sys.path.insert(0, "/opt/asterion")
    import uvicorn
    from journey_web import Gateway, Journey, Managed, Store, create_app, memory_client, pool

    managed = Managed.from_environment()
    key = virtual_key(managed.secret(config["AIEL_GATEWAY_KEY_SECRET_OCID"]))
    with ExitStack() as resources:
        # Only pool creation needs the password in the current process environment.
        os.environ["AIEL_DB_PASSWORD"] = managed.secret(config["AIEL_DB_PASSWORD_SECRET_OCID"])
        try:
            connections = pool()
        finally:
            os.environ.pop("AIEL_DB_PASSWORD", None)
        resources.callback(connections.close)
        memory = memory_client(connections)
        resources.callback(memory.close)
        gateway = Gateway(config["AIEL_GATEWAY_URL"], key)
        resources.callback(gateway.client.close)
        # Keep live request handling and route verification. The generic lifespan
        # expects a combined JSON credential, so this adapter owns the lifecycle.
        app = create_app()
        app.state.journey = Journey(Store(connections, config["AIEL_LEARNER_ID"]), memory, gateway, managed)
        uvicorn.run(app, host="0.0.0.0", port=8080, lifespan="off", access_log=False)


if __name__ == "__main__":
    try:
        start()
    except Exception as exc:
        raise SystemExit(f"Seat startup failed ({type(exc).__name__}). Check private setup.") from None
