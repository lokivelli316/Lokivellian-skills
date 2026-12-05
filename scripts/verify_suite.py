#!/usr/bin/env python3
from pathlib import Path
import re, sys

root=Path(__file__).resolve().parents[1]
expected=[
"higgsfield-mcsla-prompt-engine",
"whenchatdontlisten-queue-orchestrator",
"higgsfield-route-lock-guard",
"asset-manifest-provenance-ledger",
"kinetic-cinematic-seamless-looper",
]
errors=[]
for name in expected:
    p=root/name/"SKILL.md"
    if not p.exists():
        errors.append(f"missing {p}")
        continue
    text=p.read_text()
    if not text.startswith("---\n"):
        errors.append(f"{name}: missing YAML frontmatter")
    m=re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$",text)
    if not m or m.group(1)!=name:
        errors.append(f"{name}: frontmatter name mismatch")
    if not re.search(r"(?m)^description:\s*.+",text):
        errors.append(f"{name}: missing description")
if errors:
    print("HOLD")
    print("\n".join("- "+e for e in errors))
    sys.exit(1)
print("PASS")
print(f"skills={len(expected)}")
print("\n".join(expected))
