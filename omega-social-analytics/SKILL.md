---
name: omega-social-analytics
description: >
  Normalize, compare, attribute, and visualize social-media performance without inventing missing metrics.
  Designed for Lokivelli Omega/Nemotron dashboards, APK surfaces, MCP seats, and federated site modules.
metadata:
  provenance: LOKIVELLI_ADDITIVE
  donor_artifact: Omega Hazard Analytics Dashboard 2x Weekly
  donor_sha256: 1948c598e10d8da342d25cf7466e06ee01e7efcf250a3ef1da021202bc6b7c63
  companion_skills:
    - data-analysis
    - data-visualization
---

# omega-social-analytics

## Purpose

Use one social-performance contract across dashboards, Android surfaces, Nemo/Nemotron builds, and MCP-connected seats without flattening their native architecture.

This skill is additive. It does not replace `data-analysis`, `data-visualization`, Omega analytics, provider-specific exporters, or platform-native analytics.

## Core rules

1. Preserve raw exports. Normalize into a separate derived dataset.
2. Missing is `null`, not zero. Zero means the source explicitly reported zero.
3. Record the source platform, account/profile when available, source file, source row hash, and import timestamp.
4. Never claim cross-platform equivalence where platforms define metrics differently.
5. Dedupe before period rollups.
6. Keep observed metrics separate from estimates, derived values, and operator annotations.
7. Tie performance back to provenance where possible: project, prompt ID, creative/asset ID, model/route, campaign, post URL/content ID.
8. For Parallel Space or other multi-instance APK surfaces, key analytics by `app_package + instance_slot`; never merge distinct logged-in instances unless explicitly requested.
9. For Nemo/Omega, preserve project and prompt lineage so analytics can answer not only "what performed?" but "which creative recipe produced it?"
10. Every export or recommendation carries a truth state: `OBSERVED`, `DERIVED`, `ESTIMATED`, `ANNOTATED`, or `UNKNOWN`.

## Normalized record

Recommended fields:

- `platform`
- `account`
- `content_id`
- `content_type`
- `published_at`
- `views`
- `reach`
- `likes`
- `comments`
- `shares`
- `saves`
- `clicks`
- `watch_time_seconds`
- `followers_delta`
- `project`
- `prompt_id`
- `asset_id`
- `campaign`
- `post_url`
- `app_package`
- `instance_slot`
- `truth_state`
- `source_file`
- `source_row_sha256`
- `notes`

Unknown fields remain null.

## Workflow

### 1. Intake

Accept CSV or JSON exports and identify platform/account, period covered, row grain, available metrics, metric definitions if supplied, duplicate candidates, and time zone. Do not silently coerce ambiguous columns.

### 2. Normalize

Use `scripts/normalize_social_export.py` for portable CSV/JSON normalization when the source is conventional enough to map safely.

If a source uses platform-specific semantics that cannot be mapped without losing meaning, preserve the raw field in an extension object and mark the normalized metric `null`.

### 3. Reconcile

Before analysis identify duplicates, preserve explicit zeros, preserve missing values, flag conflicting values for the same content ID/time period, separate lifetime metrics from period metrics, and separate observed platform values from manual annotations.

### 4. Analyze

Useful comparisons include period over period, content type, platform/account, campaign, project, prompt/creative lineage, app instance slot, model/provider route, and posting cadence. Calculate interaction ratios only when numerator and denominator definitions are compatible.

### 5. Attribute

When provenance is available, join analytics to prompt IDs, asset hashes, creative recipe, source model/provider, project/build, and publication route. Do not infer a causal relationship from correlation alone.

### 6. Present

Use `data-visualization` for charts. Prefer time-series for trends, grouped bars for platform/content comparisons, heatmaps for prompt/creative families, funnel views only when stages are actually measured, per-instance grids for Parallel Space, and receipt-linked tables for MCP execution paths.

## Surface adapters

### Lokivelli Parallel Space

Analytics belongs beside each configured instance, not in a global merged bucket.

Primary key: `app_package + instance_slot + platform/account + content_id`.

A slot can show account label, last import/sync time, recent posts, rolling views/interactions, best-performing creative, and export/import state.

Do not add Android `INTERNET` permission merely to make the UI look live. A live adapter must be separately configured and verified.

### Nemo / Nemotron / Omega

Use the existing project and prompt registries as lineage anchors. Add prompt-to-post performance, creative family rollups, route/model comparison, post cadence, failure/hold receipts, and "best performer" only when the comparison window and metric are explicit.

### Lokivelli-try2stopme-mcp

Use MCP/Composio only as the connector lane. Keep credentials in the existing seat-specific credential boundary.

Recommended flow: `seat -> connector/tool -> raw export/result -> normalized record -> analysis -> receipt`.

Tool discovery is not execution. Connected does not mean analytics access is authorized.

### Lokivellian-site-whole-shebang

Expose analytics as a federated department/module. Preserve the private Omega corpus boundary.

The site may render normalized datasets and receipts, but should not claim direct access to ChatGPT-installed plugins or provider accounts without a configured bridge.

## Acceptance gate

Do not call the analytics layer complete until at least one real export is normalized; duplicate handling is tested; missing-vs-zero behavior is verified; one period comparison is reproduced from source values; provenance join works for at least one creative/post; per-instance separation is verified if Parallel Space is in scope; and exported normalized data can be reloaded without loss of truth-state metadata.
