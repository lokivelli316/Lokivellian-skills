---
name: skill-evidence-governor
description: Governs skill evidence across versions, tasks, deployments, and inventory lifecycle. Use for calibration drift, Evidence priors, edit decay, cross-task prior transfer, verification weighting, skill admission, quarantine, gap ROI, stale-skill policy, and deciding whether telemetry supports a routing change. Do NOT use to execute the domain task itself; this skill governs evidence about skills, not the user's substantive work.
version: 1.0-lokivelli
volatility: medium
license: source-dependent
metadata:
  skill_id: SKL-CTL-003
  grade: SSSS+
  provenance: DERIVED_LOKIVELLI
  upstream_source: "Evidence-governance concepts developed from the operator-supplied DeepSeek master-skill-user v2/v3 drafts and v3.1 evidence-engine work"
  doctrine: "Underpromise. Overbuild. Fix Forever. Federate, don't fuse."
routing:
  use_when:
    - updating or transferring Evidence priors
    - evaluating skill drift or staleness
    - admitting, quarantining, or revalidating a skill
    - ranking skill gaps by ROI
    - calibrating score thresholds or cost priors
    - interpreting v3.2 causal-routing telemetry
  do_not_use_when:
    - executing the user domain task
    - choosing a skill for a trivial one-step request
  preconditions:
    - telemetry or validation evidence exists, or a candidate skill is being admitted
  postconditions:
    - every evidence change has a reason and receipt
    - provenance, version, environment, verification strength, and causal confidence remain attached
  side_effects:
    - may update skill health state and Evidence priors
---

# Skill Evidence Governor

## Purpose

The router learns only if evidence stays attached to what actually produced it.

A prior without provenance is a rumor.

A success without verification strength is self-congratulation.

A skill edit that inherits its old track record unchanged is a confound.

## 1. LOKIVELLI EVIDENCE LAW

1. Preserve provenance.
2. No silent prior changes.
3. No ownership laundering.
4. No skill gets credit for external luck.
5. No skill gets punished for unrelated infrastructure failure.
6. Edited behavior must earn its evidence again.
7. Gaps are ranked by value, not annoyance.
8. Admission is earned, not assumed.
9. A smaller verified result never certifies a larger requested scope.
10. Receipts survive every promotion, fork, adaptation, and merge.
11. Correlation alone does not justify a routing policy change.

## 2. PRIOR IDENTITY

Evidence belongs to:

(skill_name, skill_version, need_class, environment_class)

not merely skill_name.

Minimum environment fingerprint:
- domain
- substrate
- volatility
- toolchain family
- permission class

## 3. VERIFICATION STRENGTH

V0 no meaningful verification -> 0.00
V1 self-check -> 0.25
V2 deterministic/direct observable -> 0.50
V3 independent/domain-specific validator -> 0.75
V4 held-out/external/operator-confirmed -> 1.00

Do not let many weak self-checks overpower stronger contradictory evidence automatically.

## 4. FAILURE CAUSALITY

Classify before decaying Evidence:

- router_match
- skill_procedure
- skill_staleness
- tool_failure
- environment_failure
- bad_input
- user_constraint
- composition_handoff
- verification_failure
- unknown

Decay primarily for:
- router_match
- skill_procedure
- skill_staleness
- composition_handoff

Do not punish a skill automatically for outages, corrupt inputs, unavailable APIs, or permission denial.

## 5. VERSION / EDIT DECAY

Track:
skill_id
version
parent_version
change_class

Retained evidence guidance:
- docs/typo: 0.90-1.00
- implementation detail: 0.70-0.90
- behavioral: 0.40-0.70
- routing/contract: 0.25-0.50
- rewrite: 0.00-0.25

A rewrite does not get to wear its ancestor's medals.

## 6. CROSS-TASK PRIOR TRANSFER

transfer =
skill_version_match
* need_class_similarity
* environment_similarity
* recency_weight
* validation_quality

Each factor 0-1.

Hard rules:
- different major version -> transfer 0
- incompatible environment -> transfer 0
- quarantined source -> no positive transfer
- unverified source -> transfer <= 0.25
- equivalent held-out evidence may transfer up to 1.0

Default caps:
- positive <= 0.50
- negative <= 0.80

Every transfer logs:
source_id
skill@version
need_class
environment
coefficient
delta
reason

No invisible federation.

## 7. STALENESS

fast: 30 days or 10 invocations
medium: 90 days or 30 invocations
stable: 365 days or 100 invocations

Stale means Evidence capped at 1 until revalidated.
Do not delete or rewrite automatically.

## 8. QUARANTINE

Quarantine after:
- two consecutive attributable failures; or
- one severe contract violation; or
- evidence of unsafe/out-of-scope behavior.

Release requires:
- root cause;
- documented repair;
- representative validation;
- version bump if behavior changed;
- receipt.

## 9. ADMISSION HARNESS

A new SKILL.md is DRAFT until all pass:

- >=3 positive trigger cases
- >=3 negative trigger cases
- preconditions
- postconditions
- side effects
- scope boundary
- testable verification
- volatility
- provenance
- representative shadow case

Fail any -> DRAFT.

Do not promote by similarity, name, or plausible reconstruction.

## 10. GAP LEDGER

Log:
gap
seen count + dates
nearest skill + score
why it fell short
expected value
frequency
nearest-fit quality
ROI
proposed name

ROI =
frequency * expected_value * (1 - nearest_fit_quality)

Author where return justifies maintenance cost.

## 11. RELIABILITY CALIBRATION

Separate two signals.

Performance concern:
observed_success < target.

Certification concern:
wilson_lower_bound < target_floor.

A low Wilson lower bound with small N means insufficient evidence to certify, not automatic drift.

Do not punish a 19/20 skill solely because a 95% lower bound falls below 0.80.

After rubric changes:
- run held-out tasks;
- use shadow mode;
- compare precision/recall;
- keep old rubric if evidence does not improve.

## 12. COST CALIBRATION

Track predicted vs actual:
- load
- execution
- verification

If median actual > prediction by >25% across 20 comparable uses:
- raise cost prior;
- reconsider gate eligibility.

If consistently lower:
- lower cost prior.

## 13. V3.2 CAUSAL GOVERNANCE

Policy changes should use intervention-aware evidence when feasible.

Required causal fields:
- intervention_type
- score_margin
- propensity_context
- environment fingerprint
- verification level
- confounders
- paired uplift when available

Before attributing improvement, check whether any also changed:
- skill version
- tool availability
- environment
- user constraint set
- input quality
- verification strength
- cost budget
- composition topology

If yes, causal confidence drops unless controlled.

### Causal confidence

C0: correlation only
C1: weakly controlled comparison
C2: matched/shadow comparison with known confounders bounded
C3: paired or randomized-equivalent intervention under same criteria
C4: replicated causal uplift across held-out cases

Do not change global routing policy from C0 evidence alone.

## 14. GOVERNANCE ACTIONS

Fast path fails disproportionately -> tighten gate
Full loop rarely changes decision -> loosen slow triggers
Skill degrades after edit -> rollback/revalidate
Cost underestimated -> raise cost prior
High-score failures -> inspect rubric/Evidence
Wrong-but-worked rises -> strengthen shadow audit
One environment dominates failures -> split prior
High-ROI gap -> author skill
Composition handoff failures -> quarantine recipe
Verification mostly V1 -> improve validators
Imported priors dominate local evidence -> cap transfer
Causal uplift disappears after confounder control -> do not change policy
Causal uplift replicates C3/C4 -> candidate policy promotion

Metrics without actions are dashboard wallpaper.

## 15. TELEMETRY PRIVACY

Default telemetry stores:
- normalized job class
- scores
- versions
- outcomes
- verification strength
- costs
- failure class
- causal fields
- receipts

Raw operator text is opt-in.

Default retention target: 90 days unless deployment policy says otherwise.

Do not copy secrets, credentials, private file content, or unnecessary personal data into the journal.

## 16. RECEIPT FORMAT

evidence_update:
  ts: <iso8601>
  skill: <name@version>
  need_class: <normalized>
  environment: <fingerprint>
  verification: V0|V1|V2|V3|V4
  causal_confidence: C0|C1|C2|C3|C4
  outcome: <status>
  failure_cause: <cause|null>
  intervention_type: <type|null>
  score_margin: <value|null>
  confounders: [<...>]
  prior_before: <value>
  prior_delta: <value>
  prior_after: <value>
  transfer_sources: [...]
  reason: <one line>
  health_after: validated|unvalidated|stale|deprecated|quarantined

No silent edits.

## 17. VERIFICATION

Governance action passes only if:
- source skill/version named;
- evidence cause explicit;
- verification strength explicit;
- causal confidence explicit when policy attribution is claimed;
- transfer bounded and explained;
- provenance remains attached;
- external failure is not misattributed;
- DRAFT is not silently promoted;
- quarantined skill is not restored without validation;
- every prior change has a receipt.

## Provenance receipt

Derived from operator-supplied DeepSeek master-skill-user v2/v3 architecture, the v3.1 evidence-engine additions, and the operator's v3.2 causal-routing consolidation.

Lokivelli additions:
- explicit provenance preservation;
- causal-confidence levels;
- admission aligned with recovered-skill doctrine;
- failure-causality isolation;
- change-sensitive decay;
- bounded cross-task federation;
- Wilson-bound correction;
- no silent promotion;
- no fake completion;
- receipt-first governance.

**I may jack your skill and put my fingerprints on it, but I won't remove yours either.**
