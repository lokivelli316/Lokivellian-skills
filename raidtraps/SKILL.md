---
name: raidtraps
description: >
  Durable repository memory for failures discovered by raidspray or normal development.
  Stores stable bug-family records, root causes, affected components, reproduction,
  fixes, regression tests, verification state, false-positive history, refactor migration,
  and historical lineage without duplicating the same trap on every run.
metadata:
  version: 0.1.0
  provenance: LOKIVELLI_ORIGINAL
  family: raid
  role: repository-memory
---

# raidtraps

## Purpose

raidtraps is repository memory.

raidspray hunts.
raidtraps remembers what bit the project before.

The goal is not an ever-growing junk list. The goal is a normalized active view backed by preserved historical evidence.

## Core laws

1. Stable trap IDs.
2. Deduplicate by root cause/shared mechanism, not merely matching wording.
3. Preserve append-only historical evidence.
4. Maintain a normalized active view.
5. Never silently delete resolved history.
6. Refactors migrate traps; they do not erase them.
7. False positives remain recorded with reason.
8. Stale traps are detected and revalidated.
9. Current claims use current evidence.
10. Trap memory MUST NOT become permission to skip fresh verification.

## Trap states

- ACTIVE
- RESOLVED
- SUPERSEDED
- RETIRED
- FALSE_POSITIVE
- STALE_REVERIFY
- UNKNOWN

## Trap classes

A trap may be:
- architecture;
- regression;
- historical;
- security;
- state/persistence;
- API/schema;
- UI/backend wiring;
- migration;
- path/filesystem;
- concurrency/race;
- validation/input;
- permission/auth;
- cleanup/rollback/idempotency/retry;
- placeholder/mock/silent-fallback.

## Required trap record

Every trap MUST carry:
- trap_id;
- title;
- bug_family;
- root_cause;
- affected_components;
- severity/impact;
- deterministic vs heuristic origin;
- reproduction;
- expected vs observed;
- evidence;
- source_locations;
- shared_mechanism;
- likely_sibling_locations;
- bug_hop_search;
- fix history;
- original-failure retest;
- neighbor retest;
- regression added;
- false-positive history;
- last verified version/commit;
- run IDs/timestamps when available;
- status;
- uncertainty.

## Deduplication

Before adding a new trap:

1. Search active and historical traps.
2. Compare root cause/shared mechanism.
3. Compare component family.
4. Compare reproduction/failure signature.
5. If same bug family, append evidence/run occurrence to the existing trap.
6. If materially different, create a new stable trap ID.
7. If uncertain, link as POSSIBLE_RELATIVE instead of merging.

Do not dedupe solely because titles sound alike.

## Evolution across refactors

When code moves:
- keep the same trap ID when the underlying failure family remains the same;
- update current source locations;
- preserve previous locations in history;
- mark last verified commit/version;
- trigger STALE_REVERIFY if the relevant mechanism changed materially.

## Interaction with raidspray

raidspray writes or updates raidtraps after:
- verified bug discovery;
- verified fix;
- regression addition;
- false-positive resolution;
- scope migration.

raidtraps feeds future raidspray runs:
- known failure families;
- sibling locations;
- prior false-pass patterns;
- regression expectations;
- stale traps needing revalidation.

raidtraps MUST NOT cause raidspray to skip fresh inspection.

## Manifest

A repository can keep:
- raidtraps/manifest.json for the normalized active view;
- raidtraps/history.jsonl for append-only events;
- raidtraps/traps/TRAP-XXXX.json for individual durable records.

Projects may choose another storage layout if they preserve the same semantics.

## Idempotency

Repeated ingestion of the same run receipt MUST NOT:
- create duplicate trap IDs;
- duplicate the same evidence event;
- reset resolved status;
- erase false-positive history;
- move last_verified backward.

## Completion

raidtraps itself does not certify a build.

It provides repository memory consumed by raidspray, CI, maintainers and agents.

Schemas are in schemas/.
