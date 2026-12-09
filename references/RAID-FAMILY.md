# RAID Family — Coupled Skills

Two independent skills that form a tightly coupled loop. They are separate on disk, separate in invocation, and separate in responsibility. They share a single contract: **raidspray hunts, raidtraps remembers**.

| Skill | Verb | Responsibility | Certifies builds? |
|---|---|---|---|
| `raidspray` | hunt | adversarial self-audit of the thing being built, right now | yes (completion gate) |
| `raidtraps` | remember | durable repository-local failure memory across runs | **no** |

## Why coupled
- `raidspray` produces **findings** and **fix/retest receipts**. Every material finding is persisted as (or appended to) a `raidtrap`.
- `raidtraps` feeds future audits with known failure families, sibling locations, prior false-pass patterns, and stale traps requiring revalidation.
- Neither skill may silently skip fresh verification. `raidtraps` is context, never a substitute for evidence.

## Core loop

BUILD → STOP → LOOK BACK → TEST WHAT YOU JUST BUILT → FIND BUG → FIX BUG
→ RECHECK FIX → BUG-HOP TO ADJACENT FAILURE MODES → DOUBLE-VERIFY
→ REGRESSION → UPDATE RAIDTRAPS → COMPLETION GATE

## Hard boundary
- **NO SOURCE ACCESS = `RAIDSPRAY_DENIED: SOURCE_CODE_UNAVAILABLE`**
- There is no limited mode, no black-box fallback, no URL-target mode, no "scan what you can" substitute.
- Audit target MUST derive from currently authorized workspace / repo / source tree / build artifacts / project-approved local test surfaces.
- If only partial source is available: audit the source-visible portion; mark inaccessible external dependencies **out of scope**; never probe third-party external systems just because local integration code references them.

## Terminal states (`raidspray`)
| State | Meaning |
|---|---|
| `PASS` | full-scope verification complete; no open bugs; regression clean |
| `HOLD_BUGS_FOUND` | material bugs found and not yet fixed |
| `HOLD_FIX_UNVERIFIED` | fixes applied but original + neighbor + regression retest not all green |
| `HOLD_REGRESSION` | regression suite failed or missing where required |
| `HOLD_INCOMPLETE_SCOPE` | scope declared but not fully audited; no sample mode authorized |
| `HOLD_UNTESTABLE` | required surface cannot be exercised in the current environment |
| `RAIDSPRAY_DENIED` | source-access gate refused |

## Sample mode
- Sampling is allowed **only** when caller explicitly sets `RAIDSPRAY_SAMPLE_MODE`.
- Sample mode MUST record: included scope, excluded scope, selection basis, coverage limitations.
- Sample mode may **never** produce an unrestricted `PASS`. It can produce `PASS_SAMPLED` (see schema) or `HOLD_INCOMPLETE_SCOPE`.

## Provenance states
Every material finding must declare one: `OBSERVED`, `DETERMINISTICALLY_VERIFIED`, `INFERRED`, `HEURISTIC`, `UNVERIFIED`. Never present `HEURISTIC` or `INFERRED` as verified fact.

## Non-negotiables
- `NO COMPLETE SELF-AUDIT = NO COMPLETE CLAIM`
- `FIXED BUG = RETEST ORIGINAL + RETEST NEIGHBORS + REGRESSION`
- Two identical test runs are **not** double verification.
- A stale receipt cannot certify current code.
- A code edit after verification invalidates the affected `PASS` evidence.
