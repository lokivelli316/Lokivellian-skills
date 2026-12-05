#!/usr/bin/env python3
import argparse, json, pathlib, sys

p=argparse.ArgumentParser()
p.add_argument("receipt")
p.add_argument("--palette", default="assets/brand/palette.json")
a=p.parse_args()

receipt=json.loads(pathlib.Path(a.receipt).read_text())
frame=receipt.get("lokivelli_visual_mcsla", {})
required=["model","composition","subject","lighting","aesthetic"]
missing=[k for k in required if not str(frame.get(k,"")).strip()]
if missing:
    raise SystemExit("HOLD missing MCSLA fields: "+", ".join(missing))

dest=str(receipt.get("destination",""))
if not (dest.startswith("assets/video/") or dest.startswith("assets/textures/") or dest.startswith("assets/images/")):
    raise SystemExit("HOLD invalid/unclassified destination")

palette_path=pathlib.Path(a.palette)
if palette_path.exists():
    palette=json.loads(palette_path.read_text())
    for key in ("primary","bg"):
        if key not in palette:
            raise SystemExit(f"HOLD palette missing {key}")

print("PASS Lokivelli visual MCSLA receipt")
