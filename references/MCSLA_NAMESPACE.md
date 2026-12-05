# MCSLA Namespace

Two different frames exist and MUST NOT be silently merged.

## O-Side MCSLA

From O-Side Media's Higgsfield prompt doctrine:

**Model · Camera · Subject · Look · Action**

Use this when routing through O-Side's `higgsfield-prompt` doctrine.

## Lokivelli visual MCSLA

Defined by `SKL-HGF-001`:

**Model · Composition · Subject · Lighting · Aesthetic**

Use this for the Lokivelli visual-frame compiler and palette/brand injection layer.

## Interop rule

When both layers are active, preserve both frames explicitly.

A combined prompt receipt may include:

```yaml
oside_mcsla:
  model:
  camera:
  subject:
  look:
  action:

lokivelli_visual_mcsla:
  model:
  composition:
  subject:
  lighting:
  aesthetic:
```

Do not rename fields to pretend the two systems are identical.
