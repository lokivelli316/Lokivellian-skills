---
name: raidspray
description: >
  Adversarial self-audit skill for builders. After building, stop creator-mode,
  inspect the actual source and changed artifacts, independently verify behavior,
  bug-hop from every discovered failure into adjacent code, fix, retest original
  and neighboring paths, run regression, update raidtraps, and only then permit
  completion claims. HARD GATE: NO SOURCE ACCESS = RAIDSPRAY_DENIED.
metadata:
  version: 0.1.0
  provenance: LOKIVELLI_ORIGINAL
  family: raid
  command: /raidspray
---

# raidspray

## EXECUTION MANDATE

BUILD -> STOP -> LOOK BACK -> TEST WHAT YOU JUST BUILT -> FIND BUG -> FIX BUG -> RECHECK FIX -> BUG-HOP TO ADJACENT FAILURE MODES -> DOUBLE-VERIFY -> REGRESSION -> UPDATE RAIDTRAPS -> COMPLETION GATE

The builder MUST hunt bugs in the thing it is currently building before it is allowed to claim the build is complete.

## HARD AUTHORIZATION BOUNDARY

NO SOURCE ACCESS = RAIDSPRAY_DENIED

Return exactly this state when the current builder cannot inspect the relevant source tree:

RAIDSPRAY_DENIED: SOURCE_CODE_UNAVAILABLE

There is NO limited mode, NO black-box fallback, NO arbitrary target URL/IP mode, and NO "scan what you can" substitute.

Target scope derives from the current authorized workspace/repository/source/build artifacts and project-approved local test environment.

Partial source:
- audit the source-visible portion;
- mark inaccessible external dependencies out of scope;
- never auto-probe a third-party service merely because integration code references it.

## Required source gate

Before auditing, establish:
- current repo/workspace identity;
- source-root visibility;
- changed files / build artifacts if available;
- dirty-tree state;
- project-approved test commands or test surfaces;
- current build intent and acceptance boundary.

If these cannot be established, HOLD rather than invent.

## Provenance states

Every material finding MUST use one:
- OBSERVED
- DETERMINISTICALLY_VERIFIED
- INFERRED
- HEURISTIC
- UNVERIFIED

Never present HEURISTIC or INFERRED as verified fact.

## Execution phases

1. Scope lock.
2. Source access gate.
3. Recover build intent and acceptance requirements.
4. Inventory implementation and changed surfaces.
5. Requirement-to-implementation diff.
6. Static inspection.
7. First-path verification.
8. Independent second-path verification.
9. Negative testing.
10. Boundary testing.
11. Safe failure injection where authorized and appropriate.
12. Classify findings.
13. Bug-hop.
14. Fix.
15. Retest original failure.
16. Retest adjacent failure family.
17. Regression test.
18. Update raidtraps.
19. Completion gate.
20. Execution receipt.

## Double verification

The first verification proves intended behavior.

The second verification MUST be meaningfully different and attempt to invalidate the first pass.

Second-pass questions include:
- Was the first pass cached?
- Was a mock or fixture returning the expected answer?
- Did the test actually execute the changed code?
- Did only the happy path run?
- Did UI report success while backend failed?
- Did state persist across restart?
- Did an exit code hide internal failure?
- Were tests skipped?
- Did generated output differ from inspected source?
- Was code edited after verification without rerun?

Two copies of the same test are not double verification.

## Bug-hop rule

ONE FOUND BUG = BUG-HOP INTO ADJACENT CODE

Examples:
- missing auth check -> inspect sibling endpoints using the same guard;
- stale state -> inspect adjacent reads, writes, cache, persistence, restart;
- path bug -> inspect rename, move, delete, duplicate, symlink, relative-path and race variants;
- UI wiring failure -> inspect shared handlers, sibling controls and backend agreement;
- malformed payload -> inspect all consumers of the same validator/schema;
- race -> inspect all users of the shared mutable resource.

The inspection radius expands by shared mechanism/root cause, not by arbitrary repo-wide panic.

## Required bug classes

Hunt for:
- missing/dead/partial wiring;
- stale state/references/imports;
- bad assumptions;
- incomplete error handling;
- permissions/auth failures;
- path mistakes;
- race conditions;
- malformed inputs;
- dead buttons/event wiring;
- unhandled branches;
- API/schema mismatch;
- regressions;
- weak-test false passes;
- old/new implementations coexisting;
- mock/temporary/placeholder values surviving;
- missing persistence/restart behavior;
- one layer updated without dependent layers;
- UI/backend disagreement;
- partial migrations;
- silent fallback;
- cleanup/rollback/idempotency/retry failures.

## Sample mode

Full-scope claims require full-scope evidence.

Sampling is allowed only when explicitly enabled as RAIDSPRAY_SAMPLE_MODE.

Sample mode MUST record:
- exact included scope;
- exact exclusions;
- sample selection basis;
- coverage limitations.

Sample mode may NEVER produce unrestricted PASS.

## Idempotency

Repeated runs MUST NOT:
- duplicate raidtraps;
- duplicate regression tests unnecessarily;
- treat prior audit artifacts as product source;
- reapply the same fix blindly;
- confuse stale verification receipts with current code state.

## Interruption and recovery

Persist enough state to resume after:
- agent restart;
- test-runner crash;
- malformed output;
- build failure;
- fix causing new failure;
- rollback failure;
- dirty tree;
- concurrent edits;
- refactor during audit;
- dependency disappearance;
- missing tests.

On resume:
- identify completed phases;
- identify invalidated evidence;
- rerun any verification invalidated by code changes or dependency changes.

## Completion states

Allowed terminal states:
- PASS
- HOLD_BUGS_FOUND
- HOLD_FIX_UNVERIFIED
- HOLD_REGRESSION
- HOLD_INCOMPLETE_SCOPE
- HOLD_UNTESTABLE
- RAIDSPRAY_DENIED

Hard claim rules:

NO COMPLETE SELF-AUDIT = NO COMPLETE CLAIM

FIXED BUG = RETEST ORIGINAL + RETEST NEIGHBORS + REGRESSION

Any code edit after the last verification invalidates affected PASS evidence.

## Output

A run MUST emit:
- scope;
- source-access decision;
- build-intent summary;
- verification pair;
- findings;
- bug-hop graph;
- fixes;
- retest results;
- regression results;
- raidtraps updates;
- final gate state;
- receipt with provenance states and unresolved holds.

Schemas are in schemas/.
