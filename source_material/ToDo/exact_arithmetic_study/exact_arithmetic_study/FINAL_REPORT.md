# Final Report — Does exact arithmetic reveal what floats hide?

**Exact-Arithmetic Visibility Study** — 2026-12-02
Runner: `exact_arithmetic_study.py` (stdlib-only) at 250 and 2 000 steps,
12 cases × 6 semantics; control battery `controls.py`; independent implementation
`independent_check.js` (Node.js). Full data in `results/`, figures in `plots/`,
per-candidate detail in `DISCOVERY_LEDGER.md`, controls in `CONTROL_REPORT.md`.

## Abstract — the hypothesis, answered

> *Floats, approximation, rounding and other disruptive computational operations
> obscure interesting insights where exact arithmetic would reveal and explain them.*

**Yes — but not where a naive study would look, and not in the way "more digits"
would suggest.** In five screening domains:

1. **Where the value gap is small, the insight is hidden.** Every discrete insight we
   found (stability regimes, convergence vs stagnation, absorbing states, activation
   decisions, conservation) lives at trajectory-gap ≈ 0: the float and exact *values*
   are indistinguishable while the *decisions* are opposite. Gap-based screening ranks
   the domains exactly backwards.
2. **Where the value gap is large (chaos), the float story is not just "noisy" — it is
   a different dynamical system.** Roundoff replaces chaotic attractors with fabricated
   cycles and absorbing states, at timescales that follow clean precision laws.
3. **Exact arithmetic's real product is not better numbers but certificates**:
   aperiodicity (denominator growth), strict invariance (no absorbing state exists),
   an exact stability threshold η = 2/a, an exact conservation identity, and exact
   cost boundaries (when exactness becomes infeasible, precisely).
4. **The root cause is method, not precision** (the user's 1/3 observation, formalised
   as D9): no materialised expansion of a value round-trips to its exact self — more
   digits move the failure but never remove it; only keeping the value as its
   generating *process* (ratio, expression, certificate) makes the identity exact.
5. **And an honest limit**: for long chaotic horizons, *no* finite precision (not even
   320-bit) can certify basin decisions; exact rational arithmetic cannot either beyond
   its denominator-growth window (~15–20 steps for quadratic maps). There the correct
   output is "inconclusive", not a claim.

## What the floats were hiding (findings, ranked)

| # | hidden insight | domain | category | where |
|---|---|---|---|---|
| D3 | the exact stability threshold η = 2/a and correct converge/diverge classification; float64 answers "marginal" on **both** wrong sides (43/100 errors across δ = 1e-10…1e-21); precision needed = log2(1/δ) bits | GD | `semantic_instability` + `exact_structure_candidate` | `plots/regime_precision_map.png` |
| D4 | "converged" is three different things: float stagnation with nonzero gradient, decimal exact convergence to a silently changed optimum, exact never-converges; freeze step ≈ precision bits (25/54/83/168/334 at 24/53/83/165/332 bits) | GD | `semantic_instability` | `plots/stagnation_scaling.png` |
| D5 | float underflow creates an **absorbing state that does not exist** (x→0 at step 1 058–1 065 in f64, 100/100 perturbed ICs; 133 in f32); exact keeps 0<x<1 forever; exact odds law odds_t = odds_0(f1/f2)^t | replicator | `semantic_instability` + exact invariant | `plots/replicator_absorption.png` |
| D1/D2 | float32/float64 logistic maps are **not chaotic**: roundoff cycles (periods 4 344/836/436 at f32; 5 638 349 / 14 632 801 at f64, entries 1.4e6–9.8e7) + collapse-to-zero channel (18–21% of f32 orbits); exact certifies aperiodicity by denominator growth; entry/period ≈ 2^(p/2) across 4 precisions | logistic | `semantic_instability` + exact certificate | `plots/logistic_roundoff_structure.png` |
| D9 | **the round-trip identity fails for every materialised representation** ((n/d)·d ≠ n case-by-case at all precisions; decimal fails on 1/3 at 25/50/100 digits alike; binary sometimes "accidentally" repairs it, which is worse); only process-representation (exact rational) is uniformly exact — the method change, not more digits | all | `exact_structure_candidate` (root) | `results/controls/roundtrip_battery.json` |
| D7 | exact conservation identity for the piecewise-affine corrected diffusion vs float drift (median 8.9e-16/250 steps); exact ReLU-activation decisions (99/100 ICs change pattern); affine-vs-quadratic **exact-cost dichotomy** (linear vs doubly-exponential denominator growth) | diffusion | `exact_structure_candidate` | `plots/diffusion_conservation.png` |
| D6 | Hénon basin fate at the crisis (a = 1.427) flips between semantics — and **between high precisions**: 1 000-IC paired law 9.4%→51.0% (T = 500→6 000, Wilson CIs ±3%), certified decision horizon ≈ 400 steps at 100 digits | Hénon | `model sensitivity` / `inconclusive` at long horizon | `plots/henon_fate_map.png` |

Plus the adversarial controls that correctly show **nothing** (D8): the dyadic
logistic orbit is bit-identical in all six semantics (gap 0.0); clean geometric
convergence agrees across semantics until benign underflow; the float64 logistic
short-run statistics match the arcsine law to ~1%.

## Separating the three kinds of result (the note the protocol asks for)

**A. Numerical artifacts (precision-dependent; disappear or move with more digits).**
Trajectory decorrelation in the chaotic maps (gap curves cross 1e-6 at steps 36–66,
then saturate at O(1)); float drift of the diffusion mass (~1e-16/250 steps);
stagnation floors (2.98e-8 at float32, 5.55e-17 at float64) and freeze *steps*
(shift ≤5 steps under re-association). These are real but they are properties of the
arithmetic, not of the models.

**B. Model dynamics (survive all precisions; visible only with the right instrument).**
The GD stability boundary at η = 2/a and the multiplier law x_t = (1−ηa)^t x_0; the
exact conservation identity of the telescoping correction; the strict invariance
0 < x < 1 of both the logistic orbit and the replicator frequency; the replicator odds
law. These are model truths that floats *hide inside identical-looking values*.

**C. Genuinely new-looking mathematical observations (labelled, not claimed as theorems).**
(i) the precision-scaling laws: regime misclassification window ~ ulp(η_c) and
required precision log2(1/δ) bits (validated on 4 cases × 6 precisions);
(ii) freeze-step ≈ precision-bits line across 5 precisions;
(iii) roundoff attractor scale 2^(p/2) (2 precisions sampled);
(iv) the horizon law for basin classification (4 horizons sampled);
(v) the cost dichotomy for exact execution (proved for these update forms by the
degree of the recurrence). Each is a **labelled conjecture** with a minimal case,
controls and independent implementation — ready for mathematical follow-up.

## Per-domain conclusion categories (ANALYSIS_CHECKLIST §6)

| domain | category | one-line justification |
|---|---|---|
| logistic map | `semantic_instability` | roundoff fabricates cycles + collapse; exact certifies aperiodicity; short-run statistics faithful |
| Hénon map | `inconclusive` (with `semantic_instability`) | fate flips across semantics **and** across high precisions; precision must scale with horizon; exact window too short to adjudicate |
| GD quadratic | `exact_structure_candidate` + `semantic_instability` | exact threshold/law exposed; float misclassifies regimes and fakes convergence |
| replicator | `semantic_instability` + `exact_structure_candidate` | absorbing-state creation vs exact invariance; exact odds law |
| diffusion | `exact_structure_candidate` | exact conservation + activation decisions + exact-cost law |

No aggregate score is reported (protocol requirement); domain-level results stand alone.

## Falsification check

The study was designed to conclude "nothing is hiding". It did not have to: the
pre-registered predictions P1–P6 all survived their confirmatory batteries, and — more
importantly — the **no-effect controls behaved exactly as theory demands** (D8), and
the exact/high-precision controls *disagreed with each other* exactly where the study
predicted limits (D6). The claims that would have been falsified are already narrowed:
D1/D2's cycle phenomenon is prior art (Galias 2021; Velichko & Pham 2026 — cited in
the ledger), and D6 is reported as a limit-of-precision result, not an exact-structure
discovery.

## Practical upshot (why this matters beyond the toy battery)

1. **Never let floats answer discrete questions** (zero, sign, rank, regime, absorption,
   activation) without an exact or certified check. They will answer confidently and
   sometimes wrongly — with gap = 0.
2. **"Use higher precision" is a budget, not a fix.** For decisions whose margin is δ
   you need ≥ log2(1/δ) bits *now*, and for chaotic fates you need precision linear in
   the horizon. Exactness, not precision, is the only oracle for decisions — and it is
   affordable exactly where the update is affine/rational (D7's dichotomy predicts
   where).
3. **Instrument studies with pre-registered events, not gap curves.** Our gap metrics
   would have concluded "floats are fine" in 4 of 5 domains while the decisions were
   wrong in all of them.

## Deliverables checklist

- [x] `results/summary.json` (per run directory) + per-domain CSVs (250/2 000 steps,
      evaluation-order variant b)
- [x] discovery ledger with minimal cases (`DISCOVERY_LEDGER.md`)
- [x] plots of gap, invariant/residual, and event labels (`plots/`, 8 figures)
- [x] control report covering high precision and interval arithmetic (`CONTROL_REPORT.md`)
- [x] short note separating numerical artifacts / model dynamics / new observations (above)
- [x] pre-registration written before confirmatory runs (`PREREGISTRATION.md`)
- [x] independent second-language implementation (`independent_check.js`)
- [x] raw pilots archived (`results/pilots.md`)

## Second pass — limitations run-through (same day)

Prompted by the question "can we eliminate the limitations so the stage isn't
rounded off into new noise" — and by the 1/3 observation that became D9.
Eliminated: float32 double-rounding caveat (2·10⁶ ops + full-battery bitwise
agreement with numpy), rational-only intervals (directed-rounding decimal
intervals now certify divergence/escape/decision-horizon), Hénon sampling
variance (1 000-IC paired battery, Wilson CIs ±3%), f64-cycle n = 1 (n = 5,
two distinct cycles), step-convention drift (normalised), 2^(p/2) law coverage
(2 → 4 precisions). Quantified but intrinsic: the exact branch's short window
(+1 step per 2 denominator bits — a property of the models), graded oracles at
long horizons (interval certificates reach ~400 steps at 100 digits), and
sampled cycle statistics. Full audit: `CONTROL_REPORT.md` §8.

## Appendix — ANALYSIS_CHECKLIST §2 (screen table, filled)

| field | logistic | Hénon | GD threshold | GD stagnation | replicator | diffusion |
|---|---|---|---|---|---|---|
| first gap > 1e-12 (f64 vs exact) | 17 | never (max 3.6e-13) | 0.0 always | never (max 5.6e-17) | never (max 4.2e-22) | never (max 2.2e-16) |
| first gap > 1e-6 (f64 vs dec100) | 36 | 51 | never | never | never | never |
| maximum gap (f64 vs dec100, 2 000 steps) | 0.999 | 2.58 | 0.0 | 5.6e-17 | 1.1e-16 | 5.3e-16 |
| qualitative event | collapse/cycle | escape (basin) | regime class | false convergence | absorbing state | conservation/activation |
| event step, exact | never (certified) | n/a (window ends 17) | threshold η=2/a | never (certified) | never (certified) | 0 drift all steps |
| event step, float64 | cycle entry 8.7e7 | 181 (minimal case) | "marginal" (wrong) | 54 | 1 058 | drift median 8.9e-16/250 |
| event survives 160-bit? | shifts out (scaling law holds) | **yes** (dec50 vs mp320 flip 50% at T=6 000) | no (mp160 correct) | yes (freeze ~bits) | shifts out (scaling) | drift shrinks with precision |
| event survives perturbations? | yes (18–21% collapse) | yes (9.4–51.0% by horizon, 1 000 ICs, CI ±3%) | yes (43/100) | yes (all 5 precisions) | yes (100/100) | yes (99/100 patterns) |
| candidate explanation | rounding to 1.0 + finite state space | crisis + Lyapunov amplification | correctly-rounded parsing of η_c | half-ulp stagnation floor | gradual underflow | telescoping identity + ReLU boundary |
| new theorem/conjecture? | 2^(p/2) cycle law (conj.) | horizon law (conj.) | log2(1/δ) precision law (proved) | freeze step ≈ bits (conj.) | absorption scaling (conj.) | cost dichotomy (proved for forms) |

## Limitations and next steps

- Exact branch is a local oracle for nonlinear maps (cap law: +1 step per 2 bits);
  long-horizon claims rest on graded oracles and are labelled so.
- n = 1 full Brent run for the float64 cycle; the 2^(p/2) law needs float16/bfloat16
  emulation to sharpen.
- Hénon flip-rate sampling variance is high; the horizon trend is the robust signal.
- Phase 2 (protocol §Recommended second phase) that this battery motivates, in order:
  (1) Lorenz-63 with rational RK + interval validation; (2) PageRank/power iteration
  rank-reversal decisions; (3) rational ReLU networks (dead-ReLU transitions as exact
  decisions); (4) the "exact-arithmetic shadow execution + Arithmetic Causality Profile"
  learned-PDE proposal from `out_IDEA.md`, using D7-style conservative corrections as
  the test bed and the cost dichotomy to place checkpoints.
