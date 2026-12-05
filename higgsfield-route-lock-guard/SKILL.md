---
name: higgsfield-route-lock-guard
description: Enforces Higgsfield provider/model route preservation before generation. Use when a job must stay on Higgsfield, must remain on an unlimited-capable lane, or must not silently fall back to another provider/model. Verify the live provider and model schema, record substitutions explicitly, and HOLD rather than fake generation or silently downgrade.
license: MIT
metadata:
  skill_id: SKL-HGF-003
  grade: SSSS+
  provenance: LOKIVELLI_ADDITIVE
---

# Higgsfield-Route-Lock-Guard

Read `../references/HIGGSFIELD_RUNTIME_AUTHORITY.md`.

## Core mandate

Prevent silent provider/model substitution.

## Load-bearing invariants

1. Higgsfield-targeted work MUST verify the active Higgsfield connector/CLI/runtime surface before transmitting the production payload.
2. The exact chosen model ID and relevant schema MUST be recorded before submission.
3. If the operator specified unlimited-first, the route receipt MUST record whether the chosen model is currently unlimited-capable.
4. Silent substitution is a critical route defect.
5. If Higgsfield is unreachable, return HOLD and preserve the queued job. Do not fabricate output.
6. If only a paid-capable route satisfies the locked requirement, return `HOLD_PAID_GATE`.
7. A placeholder is explicitly labeled PLACEHOLDER and never presented as a generated asset.

## Receipt fields

```yaml
provider: HIGGSFIELD
provider_endpoint:
model_id:
schema_checked_at:
unlimited_capable:
substitution: NONE
status:
```

## Verification

Use `scripts/route_guard.py`.
