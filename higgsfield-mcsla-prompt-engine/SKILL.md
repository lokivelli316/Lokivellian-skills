---
name: higgsfield-mcsla-prompt-engine
description: Compiles Higgsfield visual-generation prompts using the Lokivelli visual MCSLA frame: Model, Composition, Subject, Lighting, Aesthetic. Use for source-bound image/video prompt compilation, brand-palette injection, destination preclassification, or when visual identity must remain consistent across many Higgsfield generations. Preserve the separate O-Side MCSLA meaning when its prompt doctrine is also active.
license: MIT
metadata:
  skill_id: SKL-HGF-001
  grade: SSSS+
  provenance: LOKIVELLI_ADDITIVE
---

# Higgsfield-MCSLA-Prompt-Engine

Read:
- `../references/MCSLA_NAMESPACE.md`
- `../references/LOKIVELLI_CREATIVE_LAYER.md`
- `../references/HIGGSFIELD_RUNTIME_AUTHORITY.md`

## Core mandate

Compile structured visual generation prompts using the mandatory Lokivelli visual MCSLA frame:

1. **Model**
2. **Composition**
3. **Subject**
4. **Lighting**
5. **Aesthetic**

Inject brand palette bounds from the project palette into the generation prompt/receipt.

## Load-bearing invariants

1. Every compiled prompt MUST explicitly account for all five Lokivelli visual MCSLA dimensions.
2. Palette entries from the active project palette MUST be surfaced as explicit visual bounds where the target calls for brand continuity.
3. Every production prompt MUST identify its intended destination before submission, such as `assets/video/` or `assets/textures/`.
4. Do not claim that a model will obey literal hex values perfectly. Hex values are explicit color targets/constraints, not a guarantee of pixel-perfect model compliance.
5. If O-Side MCSLA is active, preserve its Model/Camera/Subject/Look/Action block separately.

## Creative exploration

For a new visual family, compile at least 3 structurally different candidate prompts before style lock unless the operator already supplied an accepted lock.

## Failure classes hunted

- off-brand color drift;
- generic stock aesthetics;
- truncated or flattened prompts;
- missing composition intent;
- lighting drift;
- destination ambiguity;
- semantic collision between the two MCSLA namespaces.

## Verification

Use `scripts/prompt_lint.py` against a prompt receipt before production submission.
