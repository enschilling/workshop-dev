"""Exercise real gateway routing and the review boundary without cloud credentials."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from advanced_track.client import ROOT
from advanced_track.gateway import create_app
from advanced_track.review_app import create_app as create_review_app


class RuntimeTest(unittest.TestCase):
    def test_litellm_selects_deployments_and_recovers(self):
        models = json.loads((ROOT / "models.example.json").read_text())
        for role, entry in models.items():
            entry["params"]["mock_response"] = role
            entry["params"]["oci_region"] = "us-chicago-1"
        headers = {"Authorization": "Bearer fixture"}
        with TemporaryDirectory() as tmp, patch.dict("os.environ", {"AIEL_OCI_AUTH": "test"}):
            policy = Path(tmp, "active.json")
            config = Path(tmp, "models.json")
            config.write_text(json.dumps(models))
            policy.write_text((ROOT / "01-model-routing/policy.starter.json").read_text())
            app = create_app(config, policy, Path(tmp, "trace.sqlite"), "fixture")
            with TestClient(app) as client:
                def complete(group, content, metadata=None):
                    reply = client.post("/v1/chat/completions", headers=headers, json={
                        "model": group, "messages": [{"role": "user", "content": content}], "metadata": metadata,
                    })
                    self.assertEqual(reply.status_code, 200, reply.text)
                    trace = client.get("/traces/" + reply.json()["trace_id"], headers=headers).json()
                    return reply.json()["choices"][0]["message"]["content"], trace

                question = "What is the added mass for Design B?"
                answer, baseline = complete("asterion-baseline", question)
                self.assertEqual(answer, "capable")
                policy.write_text((ROOT / "01-model-routing/policy.recovery.json").read_text())
                answer, changed = complete("asterion", question)
                self.assertEqual(answer, "efficient")
                self.assertNotEqual(changed["policy_revision"], baseline["policy_revision"])
                self.assertEqual(changed["serving_model"], models["efficient"]["params"]["model"])
                chart = [{"type": "image_url", "image_url": {"url": "data:image/png;base64,AA=="}}]
                answer, fallback = complete("asterion", chart, {"fallback_drill": True})
                self.assertEqual(answer, "fallback")
                self.assertEqual(fallback["attempts"][0]["status"], "injected_before_dispatch")

    def test_review_resolves_authenticated_learner_on_every_read(self):
        from contextlib import nullcontext
        from types import SimpleNamespace
        import oracledb

        review_id = "a" * 32

        class Cursor:
            def execute(self, sql, **bindings):
                self.row = None
                if "aiel_adv_reviews" in sql:
                    if bindings["learner"] == "learner-a" and bindings["review_id"] == review_id:
                        self.row = ("B", '["SIM-B","ENG-RPT-01"]')
                elif state == "unavailable":
                    raise oracledb.DatabaseError("scripted plan lookup error")
                elif state == "found" and bindings["learner"] == "learner-a" and bindings["design"] == "B":
                    self.row = ("TP-B-01", 1, '["Mounting inspection","Leak test"]', "plan passage")

            def fetchone(self):
                return self.row

        conn = SimpleNamespace(cursor=lambda: nullcontext(Cursor()))
        connections = SimpleNamespace(acquire=lambda: nullcontext(conn))
        app = create_review_app(connections=connections, principals={"learner-a": "a", "learner-b": "b"})
        with TestClient(app) as client:
            url = "/api/reviews/" + review_id
            owner = ("learner-a", "a")
            self.assertEqual(client.get(url).status_code, 401)
            self.assertEqual(client.get("/review?id=" + review_id, auth=owner).status_code, 200)
            for state in ("found", "absent", "unavailable"):
                review = client.get(url, auth=owner).json()
                self.assertEqual(review["design"], "B")
                self.assertEqual(review["decision_sources"], ["SIM-B", "ENG-RPT-01"])
                self.assertEqual(review["plan_status"], state)
                self.assertEqual(review["required_checks"], ["Mounting inspection", "Leak test"] if state == "found" else [])
            self.assertEqual(client.get(url, auth=("learner-b", "b")).status_code, 404)
