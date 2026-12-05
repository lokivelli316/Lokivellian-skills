#!/usr/bin/env python3
import argparse, json, pathlib

p=argparse.ArgumentParser()
p.add_argument("receipt")
a=p.parse_args()
r=json.loads(pathlib.Path(a.receipt).read_text())

dur=float(r.get("duration_seconds",0))
if not 10 <= dur <= 15:
    raise SystemExit(f"HOLD duration outside 10–15s: {dur}")
if not r.get("model_schema_verified"):
    raise SystemExit("HOLD model duration/resolution schema not verified")
if not r.get("head_tail_inspected"):
    raise SystemExit("HOLD seamless loop not visually inspected")
if not r.get("muted_background_delivery"):
    raise SystemExit("HOLD autoplay-safe muted delivery not verified")

print("PASS kinetic loop specification")
