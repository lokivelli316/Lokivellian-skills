---
name: counterfactual-shadow-runner
description: Audits a routing decision by evaluating a plausible path not taken without mutating live state. Use when two candidate skills are close, a fast path may have skipped useful deliberation, a full loop may have been unnecessary, a successful output may have come from the wrong skill, or the router needs evidence about whether a cheaper alternative would have performed as well. Do NOT use when the alternative requires irreversible side effects, user-mandated procedure leaves no routing choice, or shadow cost would exceed the configured exploration budget.
version: 1.0-lokivelli
volatility: medium
license: source-dependent
metadata:
  skill_id: SKL-CTL-002
  grade: SSSS+
  provenance: DERIVED_LOKIVELLI
  upstream_source: "Counterfactual-shadow concept developed from the operator-supplied DeepSeek router v3 discussion and v3.1 evidence-engine work"
  doctrine: "Underpromise. Overbuild. Fix Forever. Federate, don't fuse."
routing:
  use_when:
    - top two routing candidates are close
    - fast path or full path needs calibration evidence
    - match audit suspects wrong-but-worked
    - chosen path consumed materially more budget than predicted
    - v3.2 causal routing needs paired evidence
  do_not_use_when:
    - alternative path would mutate external state
    - operator explicitly required the chosen procedure
    - no plausible alternative scored at least 6
    - shadow cost exceeds 25 percent of original task budget
  preconditions:
    - chosen route and FRAME success criteria are available
    - at least one plausible alternative exists
  postconditions:
    - one counterfactual receipt compares chosen and alternate route
    - live operator state is unchanged by the shadow
    - intervention context is recorded when used for causal attribution
  side_effects:
    - writes audit telemetry only
---

# Counterfactual Shadow Runner

## Purpose

A successful route proves only that it worked.

It does not prove it was the best route.

This skill tests the road not taken without turning the operator's live project into an experiment.

## Lokivelli law

- Shadow work is subordinate to operator work.
- Never mutate live state merely to gather calibration evidence.
- Never weaken mandatory scope to make a cheaper route appear competitive.
- Never spend paid credits for a shadow unless explicitly authorized.
- Never present a shadow result as the production result.
- Preserve provenance for both routes.
- Federate the evidence; do not fuse away route identity.

## 1. ELIGIBILITY

Run when at least one holds:
- alternate score within 3 points;
- EV difference < 20%;
- fast/full policy needs calibration;
- match audit is uncertain;
- chosen cost > 125% prediction;
- chosen output succeeded but route quality is in doubt;
- v3.2 causal telemetry needs a paired comparison.

Reject when:
- external state would change;
- money/credits would be consumed without approval;
- operator explicitly selected the procedure;
- alternate is a forced bad fit;
- shadow cost > 25% of original budget;
- safety/policy blocks speculative execution.

Return:
SHADOW_HOLD: <exact reason>

when comparison cannot run safely.

## 2. MODES

### PLAN SHADOW
Construct the alternative execution plan only.

Record:
- candidate route;
- preconditions;
- steps;
- tools;
- predicted cost;
- verification;
- likely failures.

### DRY-RUN SHADOW
Execute read-only, simulated, copied, or sandboxed portions only.

### OUTPUT SHADOW
Produce a side-effect-free alternate candidate when cheap.

Use identical FRAME criteria for both outputs.

## 3. COST GATE

shadow_cost / original_task_budget

- <= 0.10 normally allowed
- 0.10-0.25 only when uncertainty is meaningful
- > 0.25 reject unless explicitly requested

The audit is not allowed to become the job.

## 4. RUN

Record chosen:
- route
- skill@version
- score
- predicted/actual cost
- verified quality

Record alternate:
- route
- skill@version
- mode
- score
- cost
- quality
- assumptions

Mandatory constraints are binary gates. A cheaper route that violates one loses immediately.

## 5. DOMINANCE

Chosen dominates if:
- higher verified quality; or
- uniquely satisfies mandatory constraints; or
- equal quality at equal/lower cost.

Alternate dominates if:
- equivalent-or-better verified quality;
- materially lower cost;
- no mandatory constraint loss.

Then mark:
match_audit: wrong-but-worked

Tie:
no material dominance.

Unknown:
evidence too weak.

Do not update strong priors from weak shadows.

## 6. V3.2 CAUSAL PAIRING

When this shadow feeds causal-routing telemetry, record:

intervention_type:
- route_choice
- fast_path_gate
- composition_change
- threshold_change
- cost_model_change
- skill_version_change
- prior_change

Also record:
- score_margin;
- propensity_context;
- shared FRAME criteria;
- shared environment fingerprint;
- confounders;
- verification level for each route.

Paired uplift:

uplift_quality = Q_chosen - Q_alt
uplift_cost = C_alt - C_chosen
uplift_failure = F_alt - F_chosen

Causal status:
- helped
- hurt
- tie
- unknown

If environment, skill version, input quality, budget, tool availability, or verification strength differs materially, downgrade attribution.

## 7. FAST-PATH AUDIT

For sampled fast-path tasks, shadow full routing.

Track:
- fast_saved_cost_without_quality_loss
- fast_path_would_have_failed
- full_loop_changed_decision
- full_loop_prevented_error

If full routing almost never changes the outcome, slow-path triggers are too broad.

If fast routing frequently disagrees with validated full routing, fast-path gates are too loose.

## 8. FULL-LOOP AUDIT

For sampled full-loop tasks, shadow the fast path.

Ask:
- would one high-Evidence skill suffice?
- did SCAN/MATCH change the decision?
- was composition actually necessary?
- did the full loop prevent a specific error?

If not, record:
analysis_paralysis or unnecessary_full_loop.

## 9. RECEIPT

counterfactual:
  eligible: true|false
  reason: <why>
  intervention_type: <type|null>
  score_margin: <value|null>
  propensity_context: <summary|null>
  chosen:
    route: <...>
    skill: <name@version|null>
    quality: <...>
    cost: <...>
    verification: V0|V1|V2|V3|V4
  alternative:
    route: <...>
    skill: <name@version|null>
    mode: plan|dry-run|output
    quality: <...>
    cost: <...>
    verification: V0|V1|V2|V3|V4
  confounders: [<...>]
  dominant: chosen|alternative|tie|unknown
  causal_status: helped|hurt|tie|unknown
  action: none|adjust-prior|adjust-gate|adjust-cost-model|flag-rubric

## 10. FAILURE MODES

- shadow mutates live state -> abort/report
- alternate gets easier criteria -> invalid audit
- mandatory scope ignored -> invalid audit
- output quality judged only by vibes -> weak evidence
- paid execution without authorization -> failure
- shadows run on every task -> analysis paralysis
- shadow overwrites production result -> authority collision
- correlation reported as causal uplift despite confounders -> invalid attribution

## 11. VERIFICATION

Pass only if:
- live state remained unchanged;
- same FRAME criteria were used;
- mandatory scope was preserved;
- cost was accounted for;
- verification strength stated;
- route and versions named;
- confounders checked for causal use;
- shadow result remains separate from production result.

## Provenance receipt

Derived from the counterfactual-routing extension created from the operator-supplied DeepSeek v3 router work and the v3.1 evidence engine.

Lokivelli additions:
- strict state isolation;
- no paid shadowing by default;
- mandatory-scope dominance;
- HOLD state instead of silent fallback;
- receipt-first paired uplift;
- v3.2 intervention and confounder fields.

**No fake COMPLETE. No silent amputation. Preserve receipts.**
