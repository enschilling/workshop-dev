"""HTTP protocol regression. The scripted provider supplies no OCI evidence."""
import json
import os
from pathlib import Path
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

from advanced_track.client import CASE, QUESTION, ROOT


class HandoffTest(unittest.TestCase):
    def test_fresh_process_returns_fixture_rows_to_provider(self):
        bodies = []

        class Endpoint(BaseHTTPRequestHandler):
            def send_json(self, body):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps(body).encode())

            def do_GET(self):
                self.send_json({"requested_group": "oci-review-tools", "serving_model": "fixture",
                                "policy_revision": "test-revision", "origin": "scripted"})

            def do_POST(self):
                bodies.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                message = {"content": "Design B"}
                if len(bodies) == 1:
                    message = {"tool_calls": [{
                        "id": "call-1", "type": "function",
                        "function": {"name": "lookup_simulations", "arguments": json.dumps({"case_id": CASE})},
                    }]}
                self.send_json({"model": "fixture", "trace_id": str(len(bodies)), "choices": [{"message": message}]})

        with TemporaryDirectory() as path, ThreadingHTTPServer(("127.0.0.1", 0), Endpoint) as server:
            state = Path(path)
            route = {"policy_revision": "test-revision", "policy_file": "policy.json", "tool_route": "oci-review-tools"}
            (state / "handoff.json").write_text(json.dumps({"advanced": route}))
            (state / "policy.json").write_text(json.dumps({**route, "revision": "test-revision"}))
            worker = Thread(target=server.serve_forever, daemon=True)
            worker.start()
            try:
                result = subprocess.run(
                    [sys.executable, "-m", "advanced_track.client", str(state / "handoff.json")],
                    cwd=ROOT, check=True, capture_output=True, text=True, timeout=20,
                    env={**os.environ, "AIEL_GATEWAY_URL": f"http://127.0.0.1:{server.server_port}", "AIEL_GATEWAY_KEY": "fixture"},
                )
            finally:
                server.shutdown()
                worker.join()
        self.assertEqual(bodies[0]["messages"][-1]["content"], QUESTION)
        returned = bodies[1]["messages"][-1]
        self.assertEqual(returned["tool_call_id"], "call-1")
        self.assertEqual(json.loads(returned["content"])[1]["added_kg"], "0.4")
        self.assertEqual(json.loads(result.stdout)["traces"][1]["serving_model"], "fixture")
