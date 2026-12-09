# Glossary

**acceptance_claim** — one line of what the build claims to do. Raidspray maps each claim to source and to tests.

**bug class** — controlled vocabulary in `bug-finding.schema.json`.

**bug family** — a set of findings sharing root cause + shared mechanism + affected component family + failure signature. Materialized as a trap.

**bug-hop** — mandatory adjacency probe after any found bug. Bug-hop follows shared mechanism, not coincidence.

**double verification** — primary path + a materially different second path. Two copies of the same test are NOT double verification.

**evidence_hash** — SHA-256 binding a test result to the source hashes it exercised. Receipts are rejected if any evidence hash no longer matches current source.

**execution-receipt** — the only artifact a router/orchestrator may consume to decide build completion.

**false positive** — a trap reported then disproven. Preserved forever, with reversal evidence if later reversed.

**provenance** — one of `OBSERVED`, `DETERMINISTICALLY_VERIFIED`, `INFERRED`, `HEURISTIC`, `UNVERIFIED`.

**sample mode** — a scope reduction explicitly requested via `RAIDSPRAY_SAMPLE_MODE`. Never produces `PASS`, only `PASS_SAMPLED`.

**source-access gate** — hard refusal when the workspace/source tree is not readable.

**stale receipt** — a receipt whose `evidence_hashes` no longer match current source.

**STALE_REVERIFY** — trap state after a material mechanism change.

**trap** — durable failure-family memory record with a stable ID. Never certifies a build.

**trap occurrence** — repeat discovery of the same failure family; appends to existing history.

**verification pair** — primary + second-path pair on the same surface, with explicit `difference_axis`.
