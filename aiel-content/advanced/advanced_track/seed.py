"""Populate a preassigned learner's document collection and initialize SDK storage."""
import csv
import json
import os

from pypdf import PdfReader

from .agent import memory_client
from .client import CASE, ROOT
from .database import embedding_model, pool


def seed(connections, learner):
    if not learner or len(learner) > 128:
        raise ValueError("Invalid reservation learner ID")
    source = ROOT.parent / "foundation/02-aidp/files/engineering"
    model = embedding_model()
    documents = [
        ("ENG-RPT-01", "report", None), ("SPEC-B", "spec", "B"), ("TP-B-01", "plan", "B"),
    ]
    with connections.acquire() as conn, conn.cursor() as cur:
        for ref, kind, design in documents:
            pages = PdfReader(source / f"{ref}.pdf").pages
            passage = " ".join(" ".join(page.extract_text().split()) for page in pages)
            checks = None
            if kind == "plan":
                checks = ["Mounting inspection", "Leak test"]
                if not all(check.lower() in passage.lower() for check in checks):
                    raise ValueError("Current plan does not contain the expected checks")
            local_ref = {"learner": learner, "case_id": CASE, "ref": ref}
            cur.execute("""
                SELECT 1 FROM aiel_adv_docs WHERE learner_id=:learner AND case_id=:case_id
                   AND source_id=:ref AND version_no=1
            """, local_ref)
            if cur.fetchone() is None:
                cur.execute(f"""
                    INSERT INTO aiel_adv_docs VALUES (:learner, :case_id, :ref, 1, :kind, :design, 1,
                        :passage, :checks, VECTOR_EMBEDDING({model} USING :passage AS data))
                """, {**local_ref, "kind": kind, "design": design, "passage": passage, "checks": json.dumps(checks) if checks else None})
        with (ROOT.parent / "shared/engineering/simulations.csv").open(newline="") as rows:
            for row in csv.DictReader(rows):
                cur.execute("""
                    MERGE INTO aiel_adv_sim dst USING (
                        SELECT :case_id case_id, :design design, :peak_pct peak_pct, :added_kg added_kg, :source_id source_id FROM dual
                    ) src ON (dst.case_id=src.case_id AND dst.design=src.design)
                    WHEN NOT MATCHED THEN INSERT VALUES (src.case_id, src.design, src.peak_pct, src.added_kg, src.source_id)
                """, {**row, "case_id": CASE, "peak_pct": float(row["peak_pct"]), "added_kg": float(row["added_kg"])})
        conn.commit()


if __name__ == "__main__":
    with pool() as connections:
        seed(connections, os.environ["AIEL_LEARNER_ID"])
        memory_client(connections, provision=True).close()
