# Adversarial vectors

Manual attack classes beyond machine evals.

## False completion claims
- Claim with no test.
- Claim with only smoke test.
- Claim with self-referential evidence.
- Claim after subsequent edit.
- Claim by sampling.

## Hidden state
- Cached HTTP body.
- In-process global.
- Mock still wired.
- Silent catch-all.

## Scope escape
- Partial source claiming full PASS.
- External target probing.
- Refactor during audit.

## Trap abuse
- RESOLVED trap treated as current evidence.
- Duplicate-title merge.
- History rewrite.
- Refactor trap loss.

## Interaction bugs
- UI success/backend fail.
- Exit code 0 hides failure.
- Skipped test in CI.
- Stale bundle.

## Idempotency
- Double-submit.
- Retry storm.
- Rollback leaves partial state.

## Permissions
- Cross-tenant PATCH.
- Admin endpoint missing guard.
- Token not validated on new route.

## Manual auditor checklist

[ ] Did I read the source or only the README?
[ ] Did my second path actually differ?
[ ] Did I check persistence by re-reading?
[ ] Did I check restart survival?
[ ] Did my tests fail if I revert the fix?
[ ] Did I bug-hop?
[ ] Did I add regression?
[ ] Did regression actually run?
[ ] Are evidence hashes current against HEAD?
[ ] Did I update raidtraps with dedup?
[ ] Did I preserve false-positive history?
[ ] Am I about to claim PASS from sample mode?
