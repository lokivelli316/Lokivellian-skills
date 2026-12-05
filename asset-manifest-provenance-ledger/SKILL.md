---
name: asset-manifest-provenance-ledger
description: Maintains cryptographic lineage for generated/downloaded assets. Use whenever Higgsfield or another generator creates files that will be referenced in code, production, or future prompts. Record exact prompt, model, source/result URL, target path, SHA-256, prior versions, and supersession lineage before an asset is treated as production-ready.
license: MIT
metadata:
  skill_id: SKL-HGF-004
  grade: SSSS+
  provenance: LOKIVELLI_ADDITIVE
---

# Asset-Manifest-Provenance-Ledger

## Core mandate

No production asset without a receipt.

## Load-bearing invariants

1. Every production asset MUST have a manifest entry before code or downstream workflows treat it as accepted.
2. Record exact prompt or prompt-file hash, model identity, result/source URL, target path, and SHA-256.
3. Preserve previous entries when an asset is regenerated or modified.
4. Superseded files remain lineage, not erased history.
5. Default filename law for generated production assets: lowercase, hyphenated, no spaces. Version lineage belongs in the manifest unless the operator explicitly requires versioned filenames.
6. Do not infer a hash. Compute it from the actual bytes.
7. Do not claim provenance for an asset whose source is unknown.

## Suggested manifest record

```yaml
asset_id:
path:
sha256:
bytes:
created_at:
generator:
model:
job_id:
source_url:
prompt_sha256:
prompt_path:
status:
supersedes:
notes:
```

## Failure classes hunted

- orphan assets;
- unreproducible generations;
- broken references;
- overwritten history;
- fake source claims;
- asset bloat with no lineage.

## Verification

Use `scripts/asset_receipt.py` to calculate a receipt from actual bytes.
