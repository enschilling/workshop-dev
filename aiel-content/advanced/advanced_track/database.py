"""Oracle AI Database evidence and review operations."""
import json
import os
import re

import oracledb

from .client import CASE


def pool():
    options = {name: os.environ["AIEL_DB_" + name.upper()] for name in ("user", "password", "dsn")}
    if wallet := os.environ.get("AIEL_DB_WALLET"):
        options.update(config_dir=wallet, wallet_location=wallet, wallet_password=os.environ["AIEL_DB_WALLET_PASSWORD"])
    return oracledb.create_pool(**options, min=1, max=4, increment=1)


def embedding_model():
    name = os.environ["AIEL_DB_EMBED_MODEL"].upper()
    if not re.fullmatch(r"[A-Z][A-Z0-9_]{0,127}", name):
        raise ValueError("Expected an unquoted in-database embedding model name")
    return name


class Evidence:
    def __init__(self, connections, learner):
        self.connections = connections
        self.learner = learner

    def retrieve(self, question):
        """Learner exercise: constrain the candidate set before vector ranking."""
        model = embedding_model()
        sql = f"""
            SELECT source_id, version_no, passage
            FROM aiel_adv_docs
            WHERE learner_id=:learner AND case_id=:case_id
              AND kind IN ('report', 'spec') AND is_current=1
            ORDER BY VECTOR_DISTANCE(embedding, VECTOR_EMBEDDING({model} USING :question AS data), COSINE)
            FETCH FIRST 2 ROWS ONLY
        """
        with self.connections.acquire() as conn, conn.cursor() as cur:
            cur.execute(sql, learner=self.learner, case_id=CASE, question=question)
            return [{"source_id": ref, "version": version, "passage": passage} for ref, version, passage in cur]

    def simulations(self, case_id):
        if case_id != CASE:
            raise ValueError("Unsupported case")
        with self.connections.acquire() as conn, conn.cursor() as cur:
            cur.execute("""
                SELECT design, peak_pct, added_kg, source_id
                FROM aiel_adv_sim WHERE case_id=:case_id ORDER BY design
            """, case_id=case_id)
            return [dict(design=d, peak_pct=float(p), added_kg=float(m), source_id=s) for d, p, m, s in cur]

    def plan(self, design):
        try:
            with self.connections.acquire() as conn, conn.cursor() as cur:
                cur.execute("""
                    SELECT source_id, version_no, checks_json, passage FROM aiel_adv_docs
                    WHERE learner_id=:learner AND case_id=:case_id
                      AND kind='plan' AND is_current=1 AND design=:design
                """, learner=self.learner, case_id=CASE, design=design)
                row = cur.fetchone()
            if row:
                plan_id, version, checks, passage = row
                return {"plan_status": "found", "plan_id": plan_id, "required_checks": json.loads(checks),
                        "version": version, "passage": passage}
        except oracledb.Error:
            return {"plan_status": "unavailable", "plan_id": None, "required_checks": []}
        return {"plan_status": "absent", "plan_id": None, "required_checks": []}

    def save(self, review_id, design, sources):
        with self.connections.acquire() as conn, conn.cursor() as cur:
            cur.execute("""
                INSERT INTO aiel_adv_reviews (learner_id, review_id, case_id, design, sources_json)
                VALUES (:learner, :review_id, :case_id, :design, :sources)
            """, learner=self.learner, review_id=review_id, case_id=CASE, design=design, sources=json.dumps(sources))
            conn.commit()

    def review(self, review_id):
        with self.connections.acquire() as conn, conn.cursor() as cur:
            cur.execute("""
                SELECT design, sources_json FROM aiel_adv_reviews
                WHERE learner_id=:learner AND case_id=:case_id AND review_id=:review_id
            """, learner=self.learner, case_id=CASE, review_id=review_id)
            row = cur.fetchone()
        if row is None:
            raise LookupError("Review not found")
        design, sources = row
        return {"case_id": CASE, "learner_id": self.learner, "review_id": review_id,
                "design": design, "decision_sources": json.loads(sources)}
