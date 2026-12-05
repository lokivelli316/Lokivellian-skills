#!/usr/bin/env python3
import argparse, json, pathlib

p=argparse.ArgumentParser()
p.add_argument("state")
a=p.parse_args()
data=json.loads(pathlib.Path(a.state).read_text())

items=data.get("items",[])
inflight=[x for x in items if x.get("status")=="IN_FLIGHT"]
if len(inflight)>1:
    raise SystemExit(f"HOLD single-flight violation: {len(inflight)} in flight")

ids=[x.get("manifest_id") for x in items if x.get("manifest_id")]
if len(ids)!=len(set(ids)):
    raise SystemExit("HOLD duplicate manifest_id")

for x in items:
    if x.get("status") in {"RELEASED","IN_FLIGHT","SUCCEEDED"} and not x.get("released_by"):
        raise SystemExit(f"HOLD missing released_by: {x.get('manifest_id')}")

print("PASS queue single-flight/idempotency guard")
