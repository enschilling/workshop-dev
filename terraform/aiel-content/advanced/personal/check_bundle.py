"""Offline checks for operator handoff and rendered cloud-init with synthetic identity references."""
import ast
import hashlib
import json
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import zipfile
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent


def check_session():
    session = runpy.run_path(str(ROOT/"trek_session.py"))["session"]
    bundle = dict(user="trek", password="example", dsn="example", gateway_key="sk-"+"x"*32)
    assert session(bundle, "owner")["AIEL_DB_USER"] == "TREK"
    assert session(bundle, "owner")["AIEL_REVIEW_SCHEMA"] == "owner"
    for bad in [dict(user="admin"), dict(user="OWNER"), dict(user="SYS"),
                dict(password=""), dict(master_key="forbidden"), dict(gateway_key="")]:
        try:
            session({**bundle, **bad}, "owner")
        except ValueError:
            pass
        else:
            raise AssertionError("Accepted a malformed or privileged session")


def check_transfer(root):
    transfer = runpy.run_path(str(ROOT/"import.py"))["transfer"]
    env = dict(AIEL_LEARNER_ID="seat-a", AIEL_APP_URL="https://app.invalid",
               AIEL_GATEWAY_URL="https://gateway.invalid")
    source = root/"source"
    source.mkdir()
    target = root/"state"
    traces = [dict(deployment_id="fixed",gateway_call_id=i) for i in ("a","b")]
    policy = {"efficient":{"order":1,"weight":1},"capable":{"order":2,"weight":1}}
    profile = dict(tool_route="tools",learner_id="seat-a",gateway_url=env["AIEL_GATEWAY_URL"],
                   tool_deployment_id="fixed",text_policy=policy)
    result = dict(traces=traces,tool_call_id="call",saved_text_policy=policy)
    checkpoint = dict(tool_route="tools",review_id="review-a",app_url=env["AIEL_APP_URL"],
                      tool_call_id="call",traces=traces,text_policy=policy)
    for file,data in [("route-profile",profile),("launch-route-check",result),("advanced-checkpoint",checkpoint)]:
        (source/(file+".json")).write_text(json.dumps(data))
    transfer(source,target,env)
    assert all((target/file.name).read_bytes()==file.read_bytes() for file in source.iterdir())
    for invalid in [dict(learner_id="seat-b"),dict(simulated=True),dict(tool_deployment_id="wrong")]:
        (source/"route-profile.json").write_text(json.dumps({**profile,**invalid}))
        try:
            transfer(source,target,env)
        except ValueError:
            pass
        else:
            raise AssertionError("Accepted mismatched seat, simulated output or wrong deployment")
    assert json.loads((target/"route-profile.json").read_bytes())==profile


def render(root,terraform):
    # Evaluate the actual cloud-init locals with stub resource references only.
    for name in ["variables.tf","app.py","gateway.py","import.py","gateway.service","app.service",
                 "bootstrap.sh","install-app.sh","install-vps.sh","trek_session.py"]:
        shutil.copyfile(ROOT/name,root/name)
    (root/"assets").mkdir()
    release = ROOT/"assets/release.zip"
    shutil.copyfile(release, root/"assets/release.zip")
    digest = hashlib.sha256(release.read_bytes()).hexdigest()
    with zipfile.ZipFile(release) as archive:
        assert not archive.testzip()
        for required in ["gateway/__init__.py", "gateway/bootstrap.py", "tech-trek/trek.py",
                         "journey_web.py", "requirements.txt", "tech-trek/test_review.py"]:
            assert "asterion-launch/"+required in archive.namelist()
        assert not any("/terraform/" in name for name in archive.namelist())
    main = (ROOT/"main.tf").read_text()
    code = (ROOT/"compute.tf").read_text()
    hcl = "locals {"+main.split("locals {",1)[1].split('data "oci_identity',1)[0]
    hcl += code.split('resource "oci_file_storage_file_system"',1)[0]
    hcl += "locals {"+code.rsplit("locals {",1)[1].split('resource "terraform_data"',1)[0]
    hcl = re.sub(r"database_id\s+= local.new_db .*",'database_id = "database"',hcl)
    hcl = hcl.replace("oci_generative_ai_project.evidence.id",'"project"')
    hcl = hcl.replace("oci_objectstorage_bucket.evidence.namespace",'"namespace"')
    hcl = hcl.replace("oci_objectstorage_bucket.evidence.name",'"bucket"')
    hcl = hcl.replace("oci_objectstorage_object.release[0].object",'"release/asterion-launch.zip"')
    (root/"render.tf").write_text(hcl)
    for mode in ("event","personal"):
        for seat in ("seat-a","seat-b"):
            fixture = dict(ociRegionIdentifier="test-region-1",ociTenancyOcid="tenant",ociCompartmentOcid="compartment",
                           resId=seat,expires_at="2099-01-01T00:00:00Z",delivery_mode=mode,
                           vps_session_secret_id="session-ref",gateway_config_secret_id="private-operator-ref")
            (root/"example.auto.tfvars.json").write_text(json.dumps(fixture))
            expr = 'jsonencode({for k,v in local.init : k=>[yamldecode(yamlencode(v)), length(base64gzip(yamlencode(v)))]})'
            result = subprocess.run([terraform,"console","-no-color"],cwd=root,input=expr+"\n",
                                    capture_output=True,text=True)
            if result.returncode: raise RuntimeError(result.stderr)
            data = json.loads(json.loads(result.stdout.strip()).replace("$$" + "{","$"+"{"))
            if mode=="personal":
                assert not data
                continue
            assert set(data)=={"app","vps"}
            for role,(config,encoded_length) in data.items():
                assert encoded_length < 30000
                command, = config["runcmd"]
                assert command[0] == "/usr/local/sbin/bootstrap" and seat in command[1]
                assert command[3:] == ["test-region-1","namespace","bucket","release/asterion-launch.zip",digest]
                fields = {f["path"]:f["content"] for f in config["write_files"]}
                assert fields["/usr/local/sbin/install-role"] == (ROOT/f"install-{role}.sh").read_text()
                runtime = json.loads(fields["/etc/asterion/runtime.json"])
                assert runtime["AIEL_LEARNER_ID"]==seat
                if role=="vps":
                    assert "private-operator-ref" not in json.dumps(config)
                    assert command[2] == "ro"
                    assert config["users"][0]["name"] == "learner" and not config["users"][0].get("sudo")
                    assert runtime["VPS_SESSION_SECRET"] == "session-ref"
                    assert "/usr/local/bin/asterion-trek" in fields
                    assert fields["/usr/local/bin/asterion-import"].startswith("#!/usr/bin/env python3\\n".replace("\\n","\n"))
                else:
                    assert runtime["AIEL_CONFIG_NAMESPACE"]=="namespace"
                    assert runtime["AIEL_CONFIG_BUCKET"]=="bucket"
                    assert runtime["OCI_GENAI_PROJECT_OCID"]=="project"
                    assert command[2] == "rw"
                    assert json.loads(fields["/etc/asterion/models.json"])["vps_session_secret"] == "session-ref"


if __name__=="__main__":
    contract = json.loads((ROOT/"contract.json").read_text())
    terraform = "\n".join(path.read_text() for path in ROOT.glob("*.tf"))
    assert set(contract["inputs"]) == set(re.findall(r'^variable "(\w+)"', terraform, re.M))
    assert set(contract["outputs"]) == set(re.findall(r'^output "(\w+)"', terraform, re.M))
    assert "vps_session_secret_id" in contract["event_add"]
    assert "http://127.0.0.1:4000/ui/" in terraform
    for name in ("import.py","gateway.py","app.py"):
        ast.parse((ROOT/name).read_text())
    for name in ("ENG-RPT-01","SPEC-B","TP-B-01"):
        assert (ROOT/"assets"/(name+".pdf")).read_bytes().startswith(b"%PDF-")
    for path in ROOT.glob("*.tf"):
        assert "local-exec" not in path.read_text() and "remote-exec" not in path.read_text()
    with TemporaryDirectory() as temp:
        check_session()
        check_transfer(Path(temp))
        render(Path(temp),str(Path(sys.argv[1]).resolve()) if len(sys.argv)>1 else "terraform")
    print("Bundle syntax, assets, synthetic handoff and four cloud-init render cases passed.")

