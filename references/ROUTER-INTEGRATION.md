# Router / orchestrator integration

A router may consume raid-family artifacts.

## Inputs
- raidspray execution-receipt
- raidtraps/manifest.json

## Router acceptance rules (MUST)

1. Receipt freshness.
2. Evidence currency.
3. Terminal state policy:
   - feature/*: allow PASS, PASS_SAMPLED.
   - main: PASS only.
   - release/*: PASS only.
4. PASS_SAMPLED carries a routing note.
5. completion_gate.result MUST equal terminal_state.
6. Optional trap policy for STALE_REVERIFY intersection.
7. Missing regression when configured → reject.

## Router MUST NOT

- swap receipts across run IDs;
- accept PASS when sample_mode=true;
- accept source_access != granted;
- accept open bugs;
- accept fix_records without all_pass retest.

## Recommended telemetry

Record run_id, terminal_state, receipt_hash, reason_codes, duration_ms.

## Handoff contract

Follow-up runs preserve prior recovery_state, increment resume_index, and revalidate last_green_evidence_hashes.
