---
name: whenchatdontlisten-queue-orchestrator
description: Orchestrates a Termux-hosted Higgsfield browser/job bridge with single-flight execution, idempotency keys, origin checks, restart-safe receipts, and duplicate-run protection. Use when feeding queued prompts through WhenChatDontListen or another local browser bridge where retries must not burn duplicate generations or lose established session state.
license: MIT
metadata:
  skill_id: SKL-HGF-002
  grade: SSSS+
  provenance: LOKIVELLI_ADDITIVE
---

# WhenChatDontListen-Queue-Orchestrator

## Core mandate

Feed queued generation prompts one at a time to the active Higgsfield execution surface while preserving session state and preventing duplicate submissions.

## Load-bearing invariants

1. **Single-flight lock:** no more than one generation may be in-flight unless the operator explicitly authorizes concurrency.
2. Every queued item carries a unique `manifest_id`.
3. Every release records a `released_by` seat tag.
4. Network retries MUST consult the receipt/idempotency ledger before resubmission.
5. Browser-origin calls MUST be restricted to explicitly configured local/trusted origins.
6. A new source document inside an established operation is registered into that operation; it does not automatically create a new mission.
7. Never claim a job ran unless a submission/result receipt exists.

## State statuses

`QUEUED | RELEASED | IN_FLIGHT | SUCCEEDED | FAILED | HOLD | RETRY_BLOCKED_DUPLICATE`

## Failure classes hunted

- duplicate credit burn;
- browser reconnect duplication;
- lost queue state;
- CORS/origin exposure;
- re-submitting after ambiguous timeout;
- forgetting the established job when another file arrives.

## Verification

Use `scripts/queue_guard.py` against the queue-state JSON.
