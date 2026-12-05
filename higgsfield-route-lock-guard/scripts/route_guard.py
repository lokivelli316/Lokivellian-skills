#!/usr/bin/env python3
import argparse, json, pathlib

p=argparse.ArgumentParser()
p.add_argument("receipt")
a=p.parse_args()
r=json.loads(pathlib.Path(a.receipt).read_text())

if r.get("provider")!="HIGGSFIELD":
    raise SystemExit(f"HOLD provider route violation: {r.get('provider')}")
if not r.get("model_id"):
    raise SystemExit("HOLD missing model_id")
if not r.get("schema_checked_at"):
    raise SystemExit("HOLD model schema not verified")
if r.get("substitution") not in (None,"NONE"):
    raise SystemExit(f"HOLD substitution detected: {r.get('substitution')}")
if r.get("status")=="COMPLETE" and not r.get("result_receipt"):
    raise SystemExit("HOLD COMPLETE without result receipt")

print("PASS Higgsfield route lock")
