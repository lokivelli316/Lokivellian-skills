#!/usr/bin/env python3
"""Normalize conventional social analytics CSV/JSON into a portable JSON array.

Stdlib only. Missing metrics remain null. Source rows are SHA-256 fingerprinted.
This intentionally does not guess provider-specific semantics.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Any

ALIASES = {
    "platform": ["platform", "network", "channel"],
    "account": ["account", "profile", "page", "username", "handle"],
    "content_id": ["content_id", "post_id", "video_id", "id"],
    "content_type": ["content_type", "post_type", "media_type", "type"],
    "published_at": ["published_at", "published", "created_at", "date", "timestamp"],
    "views": ["views", "video_views", "impressions"],
    "reach": ["reach", "accounts_reached"],
    "likes": ["likes", "reactions"],
    "comments": ["comments", "replies"],
    "shares": ["shares", "reposts", "retweets"],
    "saves": ["saves", "bookmarks"],
    "clicks": ["clicks", "link_clicks"],
    "watch_time_seconds": ["watch_time_seconds", "watch_time", "seconds_watched"],
    "followers_delta": ["followers_delta", "follows", "new_followers"],
    "project": ["project"],
    "prompt_id": ["prompt_id", "prompt"],
    "asset_id": ["asset_id", "creative_id"],
    "campaign": ["campaign"],
    "post_url": ["post_url", "url", "permalink"],
    "app_package": ["app_package", "package"],
    "instance_slot": ["instance_slot", "slot"],
    "notes": ["notes", "note"],
}

METRICS = {
    "views", "reach", "likes", "comments", "shares", "saves",
    "clicks", "watch_time_seconds", "followers_delta", "instance_slot",
}

def canon_key(key: str) -> str:
    return "".join(ch for ch in key.strip().lower() if ch.isalnum())

def compact_map(row: dict[str, Any]) -> dict[str, Any]:
    return {canon_key(str(k)): v for k, v in row.items()}

def first(row: dict[str, Any], names: list[str]) -> Any:
    for name in names:
        key = canon_key(name)
        if key in row and row[key] not in (None, ""):
            return row[key]
    return None

def number(value: Any) -> Any:
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if isinstance(value, float) and math.isnan(value):
            return None
        return value
    s = str(value).strip().replace(",", "")
    mult = 1
    if s and s[-1:].lower() in {"k", "m", "b"}:
        mult = {"k": 1_000, "m": 1_000_000, "b": 1_000_000_000}[s[-1].lower()]
        s = s[:-1].strip()
    try:
        n = float(s) * mult
        return int(n) if n.is_integer() else n
    except ValueError:
        return None

def row_hash(raw: dict[str, Any]) -> str:
    blob = json.dumps(raw, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()

def normalize(raw: dict[str, Any], source_file: str, forced_platform: str | None) -> dict[str, Any]:
    row = compact_map(raw)
    out: dict[str, Any] = {}
    used = set()

    for field, aliases in ALIASES.items():
        val = first(row, aliases)
        if field in METRICS:
            val = number(val)
        out[field] = val
        for alias in aliases:
            k = canon_key(alias)
            if k in row:
                used.add(k)

    if forced_platform:
        out["platform"] = forced_platform

    out["truth_state"] = "OBSERVED"
    out["source_file"] = source_file
    out["source_row_sha256"] = row_hash(raw)
    out["extensions"] = {k: v for k, v in row.items() if k not in used}
    return out

def load(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            return list(csv.DictReader(fh))
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            rows = data
        elif isinstance(data, dict) and isinstance(data.get("records"), list):
            rows = data["records"]
        else:
            raise SystemExit("JSON must be an array or an object containing a records array")
        if not all(isinstance(x, dict) for x in rows):
            raise SystemExit("Every input record must be an object")
        return rows
    raise SystemExit("Input must be .csv or .json")

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("-o", "--output")
    ap.add_argument("--platform")
    args = ap.parse_args()

    src = Path(args.input)
    rows = load(src)
    normalized = [normalize(r, src.name, args.platform) for r in rows]
    payload = json.dumps(normalized, ensure_ascii=False, indent=2) + "\n"

    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")

if __name__ == "__main__":
    main()
