"""Offline release parity checks. Run python -B -m unittest test_explorer here."""
import csv
from io import StringIO
from pathlib import Path
import re
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[3]
CONTENT = ROOT / "aiel-content"
TF = ROOT / "terraform/aiel-content"
APP = "asterion-launch/"


def records(data):
    return list(csv.DictReader(StringIO(data.decode("utf8"))))


class ExplorerTest(unittest.TestCase):
    def test_releases_and_case_evidence(self):
        hero = CONTENT / "foundation/00-start/images/asterion-engineering-operations.png"
        event = TF / "foundation/workshop1/fuel_pump_telemetry.csv"
        rows = records(event.read_bytes())
        self.assertEqual([r["lap_no"] for r in rows], [str(n) for n in range(41, 50)])
        supplied, = [r for r in rows if r["evidence_origin"] == "KIT_SUPPLIED"]
        self.assertEqual(supplied["lap_no"], "46")
        download = CONTENT / "advanced/01-02-build-asterion/files/asterion-launch.zip"
        with ZipFile(download) as z:
            html = z.read(APP + "web/index.html")
            self.assertEqual(z.read(APP + "web/asterion-case.png"), hero.read_bytes())
            telemetry = z.read(APP + "assets/telemetry.csv")
            # The agent still sees exactly one supplied observation.
            self.assertEqual(records(telemetry), [{k:v for k,v in supplied.items() if k != "evidence_origin"}])
            panel = html.decode("utf8").split('id="lakehouse">')[1].split('<div class="workspace">')[0]
            self.assertNotRegex(panel, r"<(?:script|form|iframe)\b")
            tables = re.findall(r"<tbody>(.*?)</tbody>", panel, re.S)
            self.assertEqual(len(tables), 2)
            measurements, designs = [
                [re.findall(r"<t[dh][^>]*>([^<]*)</t[dh]>", row) for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)]
                for table in tables
            ]
            self.assertEqual(measurements, [
                [r["lap_no"], r["pump_temp_c"], r["limit_c"],
                 f"{int(r['pump_temp_c']) - int(r['limit_c']):+}", r["pressure_bar"], r["flow_lph"],
                 "Supplied" if r == supplied else "Synthetic"] for r in rows
            ])
            self.assertEqual(designs, [
                [r["source_id"], r["design"], r["peak_pct"] + "%", r["added_kg"] + " kg"]
                for r in records(z.read(APP + "assets/simulations.csv"))
            ])
            for edition, stack in [("personal", "asterion-orm.zip"), ("attendee", "asterion-attendee-orm.zip")]:
                release = TF / "advanced" / edition / "assets/release.zip"
                with ZipFile(TF / "advanced" / stack) as archive:
                    self.assertEqual(archive.read("assets/release.zip"), release.read_bytes())
                with ZipFile(release) as archive:
                    for name in z.namelist():
                        if name.startswith((APP + "web/", APP + "assets/")):
                            self.assertEqual(z.read(name), archive.read(name), name)
