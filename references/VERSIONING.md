# Versioning rules for the raid family

## Skill versions

Both skills use semantic versioning (`MAJOR.MINOR.PATCH`).

- **MAJOR** — breaking change to schema, storage layout semantics, or terminal states.
- **MINOR** — additive schema change.
- **PATCH** — doc or eval-only change.

The `version` field in `invocation.schema.json` and `execution-receipt.schema.json` MUST match.

## raidtraps schema-version

`raidtraps/schema-version.json` records the storage layout version.

Migration rules:
- Adding an optional trap field → schema_version minor bump.
- Renaming a required field → schema_version major bump and migration script.
- Removing a trap state or event kind → schema_version major bump.

## Receipt compatibility

`execution-receipt.schema.json` is frozen within a MAJOR version. A router that only understands MAJOR=1 MUST reject any receipt with `version` starting `2.`.

## Deprecation

Deprecated enum members MUST remain recognized for at least one MAJOR version before removal.

## Evals

Evals are versioned with the skill. A failing eval blocks the release.

## Version pairing

`raidspray` and `raidtraps` versions are independent, but `raidspray` declares the minimum compatible `raidtraps` schema_version it can read.

- `raidspray` v1.x reads `raidtraps` schema_version v1.x.
- `raidspray` v1.x MUST refuse to write to `raidtraps` with a higher MAJOR schema_version.
