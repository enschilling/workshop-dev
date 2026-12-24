"""Offline checks. Run python -B -m unittest test_foundation in this directory."""
import json
from pathlib import Path
import re
import sqlite3
from tempfile import TemporaryDirectory
import unittest

import handoff
import install
import save_f1
import stage_workspace

HERE = Path(__file__).resolve().parent
GUIDE = HERE.parents[3] / "aiel-content/foundation"


def blocks(pattern):
    guide = next(GUIDE.glob(pattern)).read_text(encoding="utf8")
    return re.findall(r"<copy>(.*?)</copy>", guide, re.S)


class FoundationTest(unittest.TestCase):
    def test_telemetry_and_agent_queries(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("""create table bronze_fuel_pump_iceberg(
            case_id text, car_id text, lap_no integer, pump_temp_c integer,
            limit_c integer, pressure_bar real, flow_lph integer, evidence_origin text)""")
        rows = install.expected_rows()
        self.assertEqual([r[2] for r in rows], list(range(41, 50)))
        self.assertEqual([r[2] for r in rows if r[-1] == "KIT_SUPPLIED"], [46])
        self.assertEqual(sum(r[-1] == "SYNTHETIC_CONTEXT" for r in rows), 8)
        self.assertEqual(sum(r[3] > r[4] for r in rows), 8)
        db.executemany("insert into bronze_fuel_pump_iceberg values (?,?,?,?,?,?,?,?)", rows)
        install.verify_telemetry(db.cursor())
        db.execute("update bronze_fuel_pump_iceberg set pressure_bar=null where lap_no=42")
        with self.assertRaisesRegex(RuntimeError, "lap 42"):
            install.verify_telemetry(db.cursor())
        db.execute("update bronze_fuel_pump_iceberg set pressure_bar=? where lap_no=42", (rows[1][5],))
        seed = (HERE / "seed.sql").read_text(encoding="utf8")
        db.executescript(seed.split("CREATE TABLE aiel3_kits")[0])
        recovery = blocks("01-01*/sql-reference.md")
        # Emulate the Oracle MERGE with the guide's exact projection and a keyed upsert.
        projection = recovery[0].split("USING (")[1].split(") s")[0]
        for _ in range(2):
            db.execute("insert or replace into aiel_pump_source " + projection)
            self.assertEqual(db.execute("select * from aiel_pump_source order by lap_no").fetchall(),
                             [r[:7] for r in rows])
        lab = blocks("01-02*/*.md")
        db.execute(next(sql for sql in lab if sql.startswith("CREATE VIEW")))
        self.assertEqual(db.execute(lab[-1]).fetchall(), [])
        self.assertEqual(db.execute("select count(*) from aiel_pump_laps").fetchone(), (9,))
        queries = [re.sub(r"{{(\w+)}}", r":\1", sql) for sql in blocks("02-01*/*.md")
                   if sql.startswith("SELECT")]
        lap, sims, req = queries
        for number, result in [(41, [("01", 41, 124, 125, -1)]), (46, [("01", 46, 138, 125, 13)]), (99, [])]:
            self.assertEqual(db.execute(lap, dict(case_id="ASTERION-R1", car_id="01", lap_no=number)).fetchall(), result)
        self.assertEqual(db.execute(sims).fetchall(), [("A",112,0,"SIM-A"), ("B",96,0.4,"SIM-B"), ("C",94,1.1,"SIM-C")])
        self.assertEqual([r[0] for r in db.execute(recovery[2])], ["B","C","A"])
        self.assertEqual(db.execute(req, dict(design="B")).fetchall(),
                         [("BRACKET-B","Leak test","TP-B-01"), ("BRACKET-B","Mounting inspection","TP-B-01")])

    def test_private_handoff(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "learner"
            stage_workspace.stage(folder, "test-seat", "aiel-fdn-abc123def456-ice")
            with self.assertRaises(FileExistsError):
                stage_workspace.stage(folder, "another", "aiel-fdn-abc123def456-ice")
            first = save_f1.save_f1(folder)
            self.assertEqual(first["foundation"], {"schema":"FDN_W1_ABC123DEF456", "view":"AIEL_PUMP_LAPS"})
            target = folder / "checkpoint.json"
            second = handoff.save(target, "test-seat", "F2", dict(external_catalog="test",
                                  flow_ref="https://example.invalid/flow", endpoint="https://example.invalid/chat"))
            self.assertEqual(second["completed"], ["F1","F2"])
            self.assertEqual(save_f1.save_f1(folder), second)
            for field, value in [("schema","FDN_W1_000000000000"), ("learner_id","another")]:
                bad = dict(learner_id="test-seat", schema="FDN_W1_ABC123DEF456")
                bad[field] = value
                (folder / "assignment.json").write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    save_f1.save_f1(folder)
                self.assertEqual(json.loads(target.read_text()), second)
