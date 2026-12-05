---
name: kinetic-cinematic-seamless-looper
description: Designs 10–15 second cinematic hero-background loops for Higgsfield with controlled camera drift, volumetric atmosphere, head/tail continuity, and autoplay-safe web delivery. Use for UI hero loops, ambient architectural backgrounds, kinetic system visuals, or any loop where a harsh restart, fast camera jerk, or autoplay failure would break the presentation.
license: MIT
metadata:
  skill_id: SKL-HGF-005
  grade: SSSS+
  provenance: LOKIVELLI_ADDITIVE
---

# Kinetic-Cinematic-Seamless-Looper

## Core mandate

Create 10–15 second hero loops whose motion can return to the opening state without a jarring seam.

## Load-bearing invariants

1. Target duration is 10–15 seconds unless the operator explicitly changes it.
2. Verify the selected live Higgsfield model actually supports the requested duration/resolution before generation.
3. Camera/motion language should favor controlled cyclical or slowly drifting behavior suitable for looping.
4. Specify a compatible starting and ending visual state.
5. Avoid one-way reveals or irreversible motion unless the loop design includes a deliberate return.
6. Web delivery for silent background loops uses `autoplay loop muted playsinline`.
7. Do not claim a loop is seamless until the rendered head/tail transition is inspected.
8. Resolution claims come from the actual generated asset/receipt, not the prompt.

## Useful motion families

- volumetric light drift;
- slow orbital movement;
- architecture float;
- subtle parallax breathing;
- cyclical particle circulation;
- controlled mechanical oscillation;
- reversible environmental motion.

## Failure classes hunted

- hard seam;
- irreversible camera travel;
- rapid jerk at loop boundary;
- mobile autoplay block;
- incorrect resolution claim;
- fake seamless certification.

## Verification

Use `scripts/loop_spec_check.py` on the loop receipt.
