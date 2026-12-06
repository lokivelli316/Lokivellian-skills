# Omega Social Analytics normalized contract

This is a portable interchange contract, not a claim that every platform exposes every field.

## Truth states

- `OBSERVED`: directly present in the source export/API result.
- `DERIVED`: calculated from observed values.
- `ESTIMATED`: explicitly estimated by a source or calculation.
- `ANNOTATED`: manually supplied operator context.
- `UNKNOWN`: unavailable or unresolved.

## Identity dimensions

A record may be scoped by any combination of platform, account, content_id, project, prompt_id, asset_id, campaign, app_package, and instance_slot.

For a multi-instance Android surface, never collapse `instance_slot` unless explicitly requested.

## Metric semantics

Fields such as `views`, `reach`, and `watch_time_seconds` are not assumed equivalent across providers. Preserve provider-specific raw fields when needed.

Missing data is JSON `null`. Never convert a missing metric to numeric zero.

## Suggested JSON object

```json
{
  "platform": "facebook",
  "account": "example-page",
  "content_id": "123",
  "content_type": "image",
  "published_at": "2026-12-05T18:00:00-05:00",
  "views": 1200,
  "reach": null,
  "likes": 48,
  "comments": 9,
  "shares": 4,
  "saves": null,
  "clicks": null,
  "watch_time_seconds": null,
  "followers_delta": null,
  "project": "Lokivellian-Skills",
  "prompt_id": "SKL-HGF-001",
  "asset_id": null,
  "campaign": "public-launch",
  "post_url": null,
  "app_package": null,
  "instance_slot": null,
  "truth_state": "OBSERVED",
  "source_file": "facebook-export.csv",
  "source_row_sha256": "...",
  "notes": null,
  "extensions": {}
}
```

## Dedupe guidance

Prefer provider content ID where present. Otherwise build a stable candidate key from platform, account, publish timestamp, post URL, and text/title fingerprint. Never delete a conflict silently; retain or quarantine it with a receipt.
