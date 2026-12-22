"""Run as the unprivileged Asterion user after private storage is mounted."""
import json
import os
import sys
from pathlib import Path

config = json.loads(Path("/etc/asterion/runtime.json").read_text())
os.environ.update(config)
state = config["AIEL_STATE_DIR"]
if not os.path.ismount(state) or not os.access(state,os.W_OK):
    raise SystemExit("Missing reservation state export")
os.umask(0o077)
os.execv(sys.executable,[sys.executable,"-m","uvicorn","journey_web:app","--host","0.0.0.0",
                        "--port","8080","--no-access-log"])
