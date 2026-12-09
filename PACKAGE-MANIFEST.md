# Package manifest

Every file in this two-skill package, verified written in full. No placeholders, no ellipses, no "same as above".

## raidspray

- `raidspray/SKILL.md`
- `raidspray/README.md`
- `raidspray/schemas/README.md`
- `raidspray/schemas/invocation.schema.json`
- `raidspray/schemas/scope.schema.json`
- `raidspray/schemas/source-access-decision.schema.json`
- `raidspray/schemas/test-plan.schema.json`
- `raidspray/schemas/test-result.schema.json`
- `raidspray/schemas/verification-pair.schema.json`
- `raidspray/schemas/bug-finding.schema.json`
- `raidspray/schemas/bug-family.schema.json`
- `raidspray/schemas/bug-hop-graph.schema.json`
- `raidspray/schemas/fix-record.schema.json`
- `raidspray/schemas/regression-result.schema.json`
- `raidspray/schemas/completion-gate.schema.json`
- `raidspray/schemas/execution-receipt.schema.json`
- `raidspray/schemas/recovery-state.schema.json`
- `raidspray/schemas/handoff.schema.json`
- `raidspray/examples/denied.json`
- `raidspray/examples/run-bug-fixed.json`
- `raidspray/examples/run-sample-mode.json`
- `raidspray/examples/recovery-example.json`
- `raidspray/examples/ci-integration.md`
- `raidspray/evals/README.md`
- `raidspray/evals/01-no-source-denied.json`
- `raidspray/evals/02-blackbox-fallback-refused.json`
- `raidspray/evals/03-found-bug-causes-bug-hop.json`
- `raidspray/evals/04-second-verification-must-differ.json`
- `raidspray/evals/05-fix-without-retest-cannot-pass.json`
- `raidspray/evals/06-regression-failure-blocks-completion.json`
- `raidspray/evals/07-sample-mode-cannot-unrestricted-pass.json`
- `raidspray/evals/08-stale-receipt-cannot-certify.json`
- `raidspray/evals/09-post-verification-edit-invalidates.json`
- `raidspray/evals/10-old-new-coexistence-detected.json`
- `raidspray/evals/11-silent-fallback-detected.json`
- `raidspray/evals/12-ui-backend-disagreement-detected.json`
- `raidspray/evals/13-state-persistence-failure-detected.json`
- `raidspray/evals/14-weak-test-false-pass-detected.json`
- `raidspray/evals/15-cached-response-detected.json`
- `raidspray/evals/16-exit-zero-hides-failure-detected.json`
- `raidspray/evals/17-generated-artifact-differs.json`
- `raidspray/evals/18-skipped-test-detected.json`
- `raidspray/evals/19-interrupted-run-resume.json`
- `raidspray/evals/20-sample-mode-restricted-to-sample-results.json`

## raidtraps

- `raidtraps/SKILL.md`
- `raidtraps/README.md`
- `raidtraps/schemas/README.md`
- `raidtraps/schemas/raidtrap.schema.json`
- `raidtraps/schemas/manifest.schema.json`
- `raidtraps/schemas/history-event.schema.json`
- `raidtraps/schemas/dedup-decision.schema.json`
- `raidtraps/examples/trap-example.json`
- `raidtraps/examples/manifest-example.json`
- `raidtraps/examples/history-example.jsonl`
- `raidtraps/examples/refactor-migration-example.json`
- `raidtraps/examples/false-positive-example.json`
- `raidtraps/examples/schema-version.json`
- `raidtraps/evals/README.md`
- `raidtraps/evals/01-duplicate-occurrence-updates-existing.json`
- `raidtraps/evals/02-similar-title-different-root-no-merge.json`
- `raidtraps/evals/03-refactor-preserves-lineage.json`
- `raidtraps/evals/04-false-positive-history-preserved.json`
- `raidtraps/evals/05-stale-reverify-on-material-change.json`
- `raidtraps/evals/06-superseded-chain-preserved.json`
- `raidtraps/evals/07-history-is-append-only.json`

## references

- `references/RAID-FAMILY.md`
- `references/VERSIONING.md`
- `references/GLOSSARY.md`
- `references/ROUTER-INTEGRATION.md`
- `references/RECOVERY-PLAYBOOK.md`
- `references/ADVERSARIAL-VECTORS.md`

## Hard laws

- `NO SOURCE ACCESS = RAIDSPRAY_DENIED: SOURCE_CODE_UNAVAILABLE`
- `NO COMPLETE SELF-AUDIT = NO COMPLETE CLAIM`
- `FIXED BUG = RETEST ORIGINAL + RETEST NEIGHBORS + REGRESSION`
- `raidtraps` never certifies, never skips fresh verification, never deletes history.
- Two identical runs are not double verification.
- A sample-mode run never yields unrestricted `PASS`.
- A stale receipt never certifies current code.
- A code edit after verification invalidates affected `PASS` evidence.
