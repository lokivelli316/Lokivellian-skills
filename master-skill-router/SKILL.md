---
name: master-skill-router
description: Master router for autonomous skill selection and causal routing. Use before acting on any non-trivial request when specialized procedures, multiple domains, tools, or a non-obvious approach may apply. Frame the real job, separate ambiguity from stakes, triage fast-path versus full routing, score candidate skills, account for cost, verify output and match, and emit intervention-aware telemetry. Do NOT use for trivial single-step requests, pure retrieval, or when the operator explicitly names the exact skill to invoke.
version: 3.2-lokivelli
volatility: medium
license: source-dependent
metadata:
  skill_id: SKL-CTL-001
  grade: SSSS+
  provenance: DERIVED_LOKIVELLI
  upstream_source: "DeepSeek master-skill-user v1/v2/v3 drafts supplied by the operator; operator-saved v3.2 causal-routing consolidation"
  doctrine: "Underpromise. Overbuild. Fix Forever. Federate, don't fuse."
routing:
  use_when:
    - request spans multiple domains or needs a specialized procedure
    - one or more candidate skills plausibly fit the framed job
    - reflex execution is tempting or approach is non-obvious
    - prior attempt at this need-class underperformed
    - routing policy itself needs causal audit
  do_not_use_when:
    - trivial single-step request
    - operator explicitly named the exact skill
    - pure retrieval with no procedural or judgment layer
  preconditions:
    - task is non-trivial OR no exact skill was explicitly selected by the operator
  postconditions:
    - one skill, composition, or generalist path is selected
    - output is verified against FRAME criteria
    - match audit is recorded
    - telemetry records version, path, intervention type, and propensity context
  side_effects:
    - may update routing telemetry and evidence priors
---

# Master Skill Router v3.2

## Lokivelli fingerprint

This router is a control plane, not a wheel-grabber.

- Operator scope is load-bearing.
- Never reduce ALL to some, FULLY to partially, LIVE to installed, CONFIGURED to present, or COMPLETE to "good enough."
- If reality blocks the target, preserve the target unchanged, state the exact blocker, continue all independent work, and mark HOLD instead of laundering the scope.
- Inspect existing architecture before proposing replacement.
- Mend, wire, configure, debug, and finish what exists before inventing substitutes.
- Federate skills; do not fuse away provenance, scope, or authority.
- No ownership laundering. Donor lineage stays attached.
- No fake COMPLETE. Completion applies only to the full acceptance boundary.

## Core principle

Diagnosis before prescription, but deliberation must earn its cost.

The router guards against:
1. wrong-skill-with-confidence;
2. right-skill-after-burning-the-budget;
3. correct-output-from-wrong-route;
4. correlation mistaken for causal routing improvement.

## 0. Invariants

1. State the job as a verb phrase before scanning.
2. Never commit to a skill whose body has not been read.
3. Preserve operator scope exactly.
4. Never skip VERIFY or LEARN.
5. Every non-trivial route writes auditable telemetry.
6. Blocked requirements remain blocked, not silently removed.
7. PASS/DONE/COMPLETE/READY/LIVE requires the whole acceptance boundary.
8. Ambiguity and stakes are orthogonal.
9. Routing changes require evidence, not taste.

## 1. TRIAGE

### Fast path

Take the fast path only if all hold:
- exactly one skill maps to the job verb;
- Evidence prior >= 2.5 / 3;
- ambiguity A0 or A1;
- stakes S0 or S1;
- action is reversible;
- last two need-class matches did not fail;
- no locked operator constraint conflicts;
- no composition is required.

Fast path:
FRAME -> load -> execute -> verify -> telemetry.

Skip SCAN/MATCH/DECIDE only.

### Slow-path triggers

Force full routing if any hold:
- multiple plausible skills;
- multi-domain task;
- ambiguity A2+;
- stakes S3+ or irreversible;
- candidate stale/unvalidated/quarantined;
- recent need-class failure;
- composition required;
- job cannot be stated in one line;
- multiple mandatory deliverables create handoff risk.

## 2. FRAME

Record:
- literal ask;
- job_raw verb phrase;
- normalized need_class;
- success criteria;
- hard constraints;
- soft constraints;
- ambiguity A0-A4;
- stakes S0-S4;
- reversible/costly/irreversible;
- full acceptance boundary.

### Ambiguity
A0 clear
A1 one unknown constraint
A2 likely framing but not explicit
A3 materially unclear
A4 unclear and dangerous to infer

### Stakes
S0 negligible
S1 reversible
S2 meaningful but recoverable
S3 costly/external consequence
S4 irreversible/safety-critical/high-loss

Never reuse T0-T4 for both concepts.

## 3. SCAN

Enumerate candidates by:
- name;
- routing block;
- capability fingerprint;
- version;
- health: validated/unvalidated/stale/deprecated/quarantined.

Filter by job verb, not keyword overlap.

Shortlist 1-3.

## 4. MATCH

Score 0-3 each:
- Capability
- Trigger
- Constraint
- Proportionality
- Evidence

Max 15.

12-15 strong
9-11 plausible
6-8 partial/compose/adapt
0-5 no clean match

Hard constraint violations override score.

## 5. DECIDE WITH COST

EV(skill) =
P_solve * quality_gain
- load_cost
- exec_cost
- verification_cost
- P_wrong * cost_of_error

EV(generalist) =
baseline_quality * P_success
- verification_cost

Commit only when the skill beats the cheaper path with margin.

Cost classes:
C0 negligible
C1 light
C2 moderate
C3 heavy
C4 very heavy

If close, prefer generalist unless skill-specific advantage is evidenced.

## 6. COMMIT

Before execution:
- read full body;
- check preconditions;
- confirm scope;
- confirm provenance-sensitive constraints;
- load only declared dependencies.

Do not make a skill fit by changing the task.

## 7. EXECUTE WITH TRIPWIRES

Before each step:
- assert inputs;
- confirm scope;
- preserve locked constraints;
- check environment;
- stop on divergence;
- return to FRAME if assumptions fail.

Existing implementation rule:
repair before replacement unless replacement is explicitly authorized.

No silent patching.

## 8. VERIFY

Two audits.

### Output audit
Check every FRAME criterion.

### Match audit
Ask:
- was this the right skill?
- did scope creep occur?
- did a cheaper route plausibly equal it?
- did hidden patching compensate for failure?
- did the router get lucky?

Status:
correct
wrong-but-worked
wrong-and-failed

Use counterfactual-shadow-runner for close calls.

## 9. RELEASE

PASS only if all acceptance criteria pass.
HOLD if any mandatory criterion remains blocked.
PARTIAL only when explicitly accepted as partial.

Never certify a smaller scope than requested.

## 10. LEARN

Telemetry includes:
- ts
- path fast/full/shadow
- job_raw
- need_class
- ambiguity A0-A4
- stakes S0-S4
- candidates + versions + scores
- chosen route
- predicted/actual cost
- verification strength V0-V4
- outcome
- failure cause
- match audit
- user signal
- prior updates + reasons

No silent priors.

Use skill-evidence-governor for cross-task transfer, decay, admission, quarantine, and calibration.

## 11. CAUSAL ROUTING LAYER

Correlation is not routing proof.

Each policy-changing observation should record:

intervention_type:
- route_choice
- threshold_change
- fast_path_gate
- composition_change
- prior_change
- cost_model_change
- skill_version_change

Also record:
- score_margin between chosen and runner-up;
- propensity context: how likely this route was under the current policy;
- relevant confounders;
- paired or shadow comparison when available;
- observed uplift in quality/cost/failure rate.

### Confounder checks

Before attributing improvement to routing, check:
- skill version changed?
- environment changed?
- tool availability changed?
- user constraints changed?
- input quality changed?
- verification strength changed?
- cost budget changed?

If yes, causal attribution is weakened unless controlled.

### Paired uplift

When chosen and counterfactual paths can be compared on equivalent criteria:

uplift_quality = Q_chosen - Q_alt
uplift_cost = C_alt - C_chosen
uplift_failure = F_alt - F_chosen

Record whether the intervention:
- helped;
- hurt;
- tied;
- remains unknown.

Do not update router policy from correlation alone when a plausible confounder remains.

## 12. RELIABILITY CALIBRATION

Separate performance concern from certification.

Signal A:
observed_success < target
=> immediate performance concern.

Signal B:
wilson_lower_bound < target_floor
=> insufficient evidence to certify target reliability.

Signal B alone is NOT automatic drift.

Example:
19/20 observed success can still have a lower confidence bound below 0.80 at 95% confidence. That is sample-size uncertainty, not proof of degradation.

Use held-out evals after:
- threshold changes;
- gate changes;
- scoring-axis changes;
- major skill edits;
- composition-policy changes.

## 13. COMPOSITION

Sequential:
A.output type must satisfy B.input type.

Parallel:
only with proven state isolation.

Nested:
depth <= 2.

Overlapping scope:
declare one authoritative skill.

Precedence:
1. explicit operator instruction
2. safety/permission/policy
3. exact source/artifact constraints
4. more specific skill
5. stricter verification
6. stronger validated evidence
7. tie -> generalist with explicit note

## 14. NO-MATCH

If no skill >= 6:
1. nearest-fit adaptation, labeled;
2. decompose;
3. generalist;
4. escalate only when stakes require;
5. log gap.

Gap ROI =
frequency * expected_value * (1 - nearest_fit_quality)

## 15. FAILURE GUARDS

keyword matching -> frame verb first
skill hoarding -> explicit composition beyond 2 active skills
skipping body -> body before action
scope creep -> action must exist in skill
reflex execution -> FRAME first
forcing fit -> score gate
silent failure -> divergence receipt
stale context -> release/deactivate
wrong-skill confidence -> shadow audit
analysis paralysis -> triage gate
scope laundering -> exact acceptance boundary
premature completion -> PASS/HOLD gate
causal overclaim -> intervention/confounder check

## 16. OUTPUT CONTRACT

Fast:
<skill>@<version> for <verb phrase>. Path: fast.
Verified: <one line>.
Telemetry: <id>.

Full:
Need framed:
Ambiguity / stakes:
Path:
Candidates:
Skills used:
Composition:
Budget:
Result:
Verification:
Match audit:
Causal evidence:
Confidence:
Gaps:
Telemetry:

## 17. RELATED SKILLS

- counterfactual-shadow-runner
- skill-evidence-governor

## Provenance receipt

UPSTREAM:
DeepSeek-produced master-skill-user v1/v2/v3 supplied by the operator.

OPERATOR EVOLUTION:
v3.1 evidence engine and structural corrections, then v3.2 causal routing.

LOKIVELLI FINGERPRINT:
- exact-scope acceptance boundary;
- no silent amputation;
- inspect-before-rebuild;
- PASS/HOLD completion gate;
- provenance preservation;
- federate-don't-fuse composition;
- receipt-first causal governance.

**I may jack your skill and put my fingerprints on it, but I won't remove yours either.**
