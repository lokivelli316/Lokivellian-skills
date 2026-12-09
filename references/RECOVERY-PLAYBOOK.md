# Recovery playbook — interrupted raidspray runs

## Detection
Interrupted when receipt missing/truncated/invalid, pending_phases non-empty, run_finished_at absent, or receipt_hash mismatch.

## Resume rules
1. Load recovery_state. Preserve run_id. Increment resume_index.
2. Recompute source hashes. Matching evidence survives; mismatches move to invalidated_evidence.
3. Resume at earliest pending phase.
4. Re-executed phases get new evidence hashes.
5. Never PASS if invalidated evidence covers a required surface.

## Failure-kind → resume phase map

| Failure kind | Resume phase |
|---|---|
| agent restart | earliest pending phase |
| test-runner crash | same test/phase |
| malformed test output | same phase |
| build failure | phase 14 then rerun 15–17 |
| fix caused new failure | phase 14 then 15–17 |
| rollback failure | phase 14 |
| dirty tree | phase 1 |
| concurrent edits | phase 1 |
| refactor mid-audit | phase 6 for moved surfaces |
| dependency disappears | requiring phase or HOLD_UNTESTABLE |
| missing tests | phase 17 or HOLD_INCOMPLETE_SCOPE |

## Never do
- Never drop invalidated_evidence.
- Never resume at phase 14 when phases 7/8 evidence was invalidated.
- Never claim PASS unless every pending phase reran and is green.
- Never trust prior receipt_hash against current source.
