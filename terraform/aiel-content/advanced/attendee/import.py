#!/usr/bin/env python3
"""Validate the private handoff before copying it to the learner's workspace."""
import json
import os
import tempfile
from pathlib import Path


def transfer(source, target, env):
    names = ("route-profile.json","launch-route-check.json","advanced-checkpoint.json")
    files = [(source / name).read_bytes() for name in names]
    profile, probe, checkpoint = map(json.loads, files)
    traces = checkpoint["traces"]
    if (any(item.get("simulated") for item in (profile,probe,checkpoint))
        or profile["learner_id"] != env["AIEL_LEARNER_ID"]
        or profile["gateway_url"].rstrip("/") != env["AIEL_GATEWAY_URL"].rstrip("/")
        or checkpoint["app_url"].rstrip("/") != env["AIEL_APP_URL"].rstrip("/")
        or not checkpoint["review_id"] or checkpoint["tool_call_id"] != probe["tool_call_id"]
        or len(traces) != 2 or len(probe["traces"]) != 2
        or profile["tool_route"] != checkpoint["tool_route"]
        or any(c["deployment_id"]!=profile["tool_deployment_id"]
               or c["gateway_call_id"]!=p["gateway_call_id"] for c,p in zip(traces,probe["traces"]))
        or profile["text_policy"] != probe["saved_text_policy"]
        or profile["text_policy"] != checkpoint["text_policy"]):
        raise ValueError("Stale or mismatched seat")
    target.mkdir(mode=0o700,exist_ok=True)
    for name,data in zip(names,files):
        with tempfile.NamedTemporaryFile(dir=target,delete=False) as temp:
            temp.write(data)
        os.replace(temp.name,target/name)


if __name__=="__main__":
    if os.getuid()!=1001 or not os.path.ismount("/mnt/asterion"):
        raise SystemExit("Open the assigned VPS as learner and check the seat mount.")
    try:
        transfer(Path("/mnt/asterion"),Path.home()/"asterion-launch"/"state",
                 json.loads(Path("/etc/asterion/runtime.json").read_text()))
    except (OSError,ValueError,TypeError,KeyError):
        raise SystemExit("Check your reservation, save the routing profile again, then retry.") from None
    print("Imported the verified routing profile, tool check and checkpoint.")
