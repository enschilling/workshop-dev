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
    tools = (ROOT/"database-tools.tf").read_text()
    gateway = (ROOT/"gateway-secrets.tf").read_text()
    hcl = "locals {"+main.split("locals {", 1)[1].split('data "oci_identity', 1)[0]
    hcl += tools.split('resource "terraform_data"', 1)[0]
    hcl += "locals {"+gateway.split("locals {", 1)[1].split('output "gateway_secret_ids"', 1)[0]
    hcl += code.split('resource "oci_file_storage_file_system"',1)[0]
    hcl += "locals {"+code.rsplit("locals {",1)[1].split('resource "terraform_data"',1)[0]
    # Substitute only cloud responses. Keep real credential mappings and role-specific files.
    substitutions = {
        "oci_database_autonomous_database.rehearsal.private_endpoint_label": '"private-test"',
        "oci_database_autonomous_database.rehearsal.id": '"database"',
        "oci_generative_ai_project.evidence.id": '"project"',
        "oci_objectstorage_bucket.evidence.namespace": '"namespace"',
        "oci_objectstorage_bucket.evidence.name": '"bucket"',
        "oci_objectstorage_object.release[0].object": '"release/asterion-launch.zip"',
        "oci_generative_ai_semantic_store.rehearsal[*].id": 'var.enable_semantic_store ? ["semantic"] : []',
        "oci_vault_secret.rehearsal_user": "local.db_refs",
        "oci_vault_secret.gateway": "local.gateway_refs",
    }
    for reference, value in substitutions.items():
        assert reference in hcl, reference
        hcl = hcl.replace(reference, value)
    roles = re.search(r'for_each\s*= toset\((\[.+\])\)',gateway)[1]
    hcl += '''
locals {
  rehearsal_profiles = [{host_format="FQDN",consumer_group="LOW",value="private-tcps"}]
  db_refs = {for role in keys(local.rehearsal_users) : role => {id = "${var.resId}-db-${role}"}}
  gateway_refs = {for role in ROLES : role => {id = "${var.resId}-gateway-${role}"}}
}
'''.replace("ROLES", roles)
    (root/"render.tf").write_text(hcl)
    for mode,tools_on,store_on in (("evidence",False,False), ("evidence",True,False),
                                   ("evidence",True,True), ("event",True,True)):
        for seat in ("seat-a","seat-b"):
            fixture = dict(ociRegionIdentifier="test-region-1",ociTenancyOcid="tenant",ociCompartmentOcid="compartment",
                           ociPrivateSubnetOcid="subnet", database_nsg_id="nsg",
                           resId=seat,expires_at="2099-01-01T00:00:00Z",delivery_mode=mode,
                           enable_database_tools=tools_on, enable_semantic_store=store_on,
                           dbtools_endpoint_service_id="ocid1.test" if tools_on else "")
            (root/"example.auto.tfvars.json").write_text(json.dumps(fixture))
            expr = ('jsonencode({users=local.rehearsal_users,tools=local.rehearsal_tool_users,'
                    'dsn=local.rehearsal_tls_dsn,db=local.database_id,'
                    'nodes={for k,v in local.init : k=>[yamldecode(yamlencode(v)),length(base64gzip(yamlencode(v)))]}})')
            result = subprocess.run([terraform,"console","-no-color"],cwd=root,input=expr+"\n",
                                    capture_output=True,text=True)
            if result.returncode: raise RuntimeError(result.stderr)
            evaluated = json.loads(json.loads(result.stdout.strip()).replace("$$" + "{","$"+"{"))
            assert evaluated["dsn"]=="private-tcps" and evaluated["db"]=="database"
            assert set(evaluated["users"]) == {"app","trek","mcp","querying","enrichment"}
            assert len(set(evaluated["users"].values()))==5
            assert set(evaluated["tools"]) == ({"enrichment","querying"} if tools_on else set())
            data=evaluated["nodes"]
            if mode!="event":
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
                assert "seat-b" not in json.dumps(config) if seat == "seat-a" else "seat-a" not in json.dumps(config)
                if role=="vps":
                    assert command[2] == "ro"
                    assert config["users"][0]["name"] == "learner" and not config["users"][0].get("sudo")
                    assert runtime["APP_SCHEMA"] == "ASTERION" and runtime["TREK_DB_USER"] == "ASTERION_TREK"
                    assert runtime["TREK_DB_DSN"] == "private-tcps"
                    assert runtime["TREK_DB_PASSWORD_SECRET_OCID"] == seat+"-db-trek"
                    assert runtime["TREK_GATEWAY_KEY_SECRET_OCID"] == seat+"-gateway-trek"
                    assert set(k for k in runtime if "SECRET" in k) == {"TREK_DB_PASSWORD_SECRET_OCID","TREK_GATEWAY_KEY_SECRET_OCID"}
                    assert "/etc/asterion/models.json" not in fields
                    assert "/usr/local/bin/asterion-trek" in fields
                    assert fields["/usr/local/bin/asterion-import"].startswith("#!/usr/bin/env python3\n")
                else:
                    assert runtime["AIEL_CONFIG_NAMESPACE"]=="namespace"
                    assert runtime["AIEL_CONFIG_BUCKET"]=="bucket"
                    assert runtime["OCI_GENAI_PROJECT_OCID"]=="project"
                    assert runtime["OCI_GENAI_SEMANTIC_STORE_OCID"]=="semantic"
                    assert runtime["OCI_ADB_DATABASE_OCID"]=="database"
                    assert runtime["AIEL_DB_DSN"] == "private-tcps"
                    assert runtime["AIEL_DB_USER"] == runtime["ASTERION_SCHEMA"] == "ASTERION"
                    assert runtime["AIEL_DB_PASSWORD_SECRET_OCID"] == seat+"-db-app"
                    assert runtime["OCI_ADB_MCP_PASSWORD_SECRET_OCID"] == seat+"-db-mcp"
                    assert runtime["AIEL_GATEWAY_KEY_SECRET_OCID"] == seat+"-gateway-app"
                    assert command[2] == "rw"
                    refs = json.loads(fields["/etc/asterion/models.json"])["gateway_secret_ids"]
                    assert refs == {k:seat+"-gateway-"+k for k in ("master","app","trek","postgres","salt","ui_user","ui_password")}
                    assert next(f for f in config["write_files"] if f["path"]=="/etc/asterion/models.json")["permissions"]=="0600"


if __name__=="__main__":
    contract = json.loads((ROOT/"contract.json").read_text())
    terraform = "\n".join(path.read_text() for path in ROOT.glob("*.tf"))
    assert set(contract["inputs"]) == set(re.findall(r'^variable "(\w+)"', terraform, re.M))
    assert set(contract["outputs"]) == set(re.findall(r'^output "(\w+)"', terraform, re.M))
    assert not any(name.endswith("secret_id") for name in contract["inputs"])
    assert not {"existing_database_id","semantic_store_id"} & set(contract["inputs"])
    assert contract["inputs"]["delivery_mode"]["default"] == "evidence"
    assert contract["inputs"]["operator_public_key"]["default"] == ""
    assert contract["inputs"]["operator_ip"]["default"] == ""
    assert set(contract["required"] + contract["event_add"]) <= set(contract["inputs"])
    assert terraform.count('resource "oci_database_autonomous_database"') == 1
    assert 'resource "oci_database_autonomous_database" "rehearsal"' in terraform
    assert 'data "oci_secrets_secretbundle"' not in terraform and "secret_content {" not in terraform
    assert terraform.count("enable_auto_generation") == 3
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
    print("Bundle syntax, assets, synthetic handoff and eight phase and cloud-init render cases passed.")

