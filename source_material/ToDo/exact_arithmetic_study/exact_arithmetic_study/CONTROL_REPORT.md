# Control Report — Exact-Arithmetic Visibility Study

Date: 2026-12-02. Covers ANALYSIS_CHECKLIST §3 and the protocol's "Required controls".
Raw outputs: `results/controls/*.json`, runner archives `results/results_250*`, `results/results_2000/`.

## 1. Precision ladder (float32 → float64 → 25/50/100-digit decimal → 80/160/320-bit binary → exact)

| semantics | implementation | role | verdict |
|---|---|---|---|
| binary32 | struct single-rounding emulation | main battery | validated against numpy float32: 40/40 orbits identical over 5 000 steps; 0/10 mismatches on GD and replicator spot checks (`f32_validation.json`) |
| binary32 (independent) | Node.js `Math.fround` | cross-implementation | identical collapse/cycle behaviour (period 4344 / 836) |
| binary64 | Python float | main battery | cross-checked against Node.js `Number` on all minimal cases (steps 1058/1065/181/3809/54/25 identical) |
| decimal 25/50/100 | `decimal` module (≈83/165/332 bits) | high-precision control | agrees with mpmath-320-bit to 15 digits until steps 38 / 121 / ≥200 respectively on the logistic map (`mpmath_controls.json`) — decorrelation time grows with precision as expected |
| mpmath 80/160/320-bit | binary MPFR-style | high-precision control | reproduces every regime classification; independently shows the precision-scaling law of D3 |
| exact rational | `fractions.Fraction` | oracle | cross-checked against a from-scratch BigInt-rational class in Node.js (denominator sequences bit-identical: 5,10,19,38,75,149,298,595,1189,2378,4756,9511) |

**Precision ≥ truth?** No. For the Hénon crisis (D6) even 50-digit decimal and
320-bit binary disagree on escape decisions at rates 8–50% depending on horizon.
High precision is a *graded* oracle; only exactness is a *decision* oracle, and only
inside its feasible window.

## 2. Algebraically equivalent evaluation orders

Runner runs `--eval-order a|b` (e.g. `r*x*(1-x)` vs `r*(x-x*x)`; GD `x - η(a(x-c))` vs
`c + (1-ηa)(x-c)`; diffusion grouped differently). Comparison at 250 steps:

- **Regime classifications (D3): identical** under both orders.
- **Exact branches: identical** (same death steps, same certificates).
- **All qualitative events persist** under re-association.
- **Event timing shifts**: replicator stagnation steps move by 2–5 steps
  (R-odds f64: 94 → 96; f32: 44 → 47; dec25: 143 → 148). The *step at which* a float
  freezes is a property of the operation order, not of the model.
- trajectory gaps change by factors of 2–10 (expected for chaotic cases only).

Conclusion: the study's qualitative claims are order-robust; any claim about exact
*event steps in float* must be reported with an order-uncertainty band.

## 3. Rational precision / denominator-growth caps

Exact branch with denominator-bit cap on `logistic_L-nominal` (`denominator_caps.json`):

| cap | 2^17 | 2^19 | 2^21 | 2^23 | 2^25 |
|---|---|---|---|---|---|
| exact death step | 15 | 17 | 19 | 21 | 23 |

Law: **+2 bits of budget = +1 step** (denominator bits double per step for quadratic
updates). Affine updates (D7 diffusion) grow ~4 bits/step and survive the full 2 000
steps. This is the cost boundary of the method and it is reproducible and predictable.

## 4. Interval arithmetic (rational endpoints)

`interval_arithmetic.json`:
- logistic from a 1e-30-wide enclosure: width grows ~4×/step; exact-endpoint
  representation becomes infeasible at step ~16–17 (denominator bits 3.2M+);
  analytic width extrapolation becomes vacuous (width > 1) near step ~50.
- Henon: same structure, infeasible slightly earlier.
- GD: certified sign of (x − c) until the interval straddles c (~step 1–3 from a
  1e-30 box); the exact branch gives the closed form anyway.

Verdict: for chaotic maps intervals do not replace exact rationals (wrapping effect +
doubly-exponential endpoint growth); for sign/zero decisions in stable windows they
are a cheap certificate. This matches the AEP v1 Phase-B note that rational intervals
are "enclosure, not value".

## 5. Perturbed initial conditions and parameters

Pre-registered battery (seed 20261202, disjoint from pilot seeds 0/1/3/5/7/11/17),
100 ICs per family, 250-step horizon unless noted (`perturbation_battery.json`):

| family | primary outcome | result |
|---|---|---|
| Hénon a=1.427 (6 000-step horizon) | f64-vs-dec60 escape-decision flips | **46/100**, bootstrap 95% CI [0.36, 0.56]; directions 45 f64-only vs 1 dec-only; second 120-IC sample 71/120 |
| Hénon horizon law | dec50 vs mp320 flips | 8.3% (T=500), 15% (1 000), 35% (2 000), 50% (6 000) — `henon_horizon_law.json` |
| logistic f32 (20 000 steps) | collapse rate | 18/100, 95% CI [0.11, 0.26] (pilot 21%); collapse steps cluster at 1e3 scale (median 1 236) |
| logistic f64 | window hazard per step | 0 hits in 2e6 steps (predicted 2.1e-8; long-run JS: 1 hit in 1.4e8 — consistent) |
| GD thresholds η=2±1e-k, k∈[10,21] | f64 classification error rate | **43/100**, 95% CI [0.33, 0.53]; errors = exactly the δ below float64 resolution |
| GD stagnation (c=1/3) | freeze floor vs precision | f32 2.98e-8 / f64 5.55e-17 / dec25 1e-25 / dec50, dec100 exactly 0 |
| replicator x0∈[1e-6,1e-3] | absorption rate + step | **100/100** absorbed (CI [1.0, 1.0]); steps min 1058 / median 1064 / max 1065 |
| diffusion 100 ICs | mass drift + activation changes | max drift median 8.9e-16 (max 2.7e-15) / 250 steps; activation pattern changed in 99/100 |

## 6. Independent implementation (second language)

`independent_check.js` (Node.js v22, own BigInt-rational class, `Math.fround` for
binary32, `Number` for binary64):

| check | result |
|---|---|
| A regime classifications | identical to Python (all 4 threshold cases) |
| B stagnation floors/steps | identical (54 / 25 steps; 5.55e-17 / 2.98e-8) |
| C replicator absorption | identical (1058 / 1065) |
| D odds law in ℚ | holds 40 steps (independent BigInt) |
| E logistic denominators | bit-identical to Python's exact branch |
| F float32 cycles | period 4344 / 836 (matches Python) |
| G diffusion mass identity | holds exactly (BigInt); f64 drift 6.7e-16/250 steps |
| H Henon flip case | f64 escape at step 181 (matches); exact window agrees to 1e-10 for 12 steps |
| I float64 long-run | Brent: entry μ = 86 675 177, period 5 638 349, 1 window hit in 1.4e8 steps |

## 7. Falsification-criteria audit (protocol §Falsification)

| criterion | status |
|---|---|
| exact and high precision agree on all qualitative outcomes | **holds for D3/D4/D5/D7** (they agree with each other and disagree with float64) — these survive. **Fails for D6**: 50-digit and 320-bit disagree at long horizons → D6 is reported as a *precision-limited* result, not an exact-structure claim |
| discrepancies do not predict later events after conditioning on state error | refuted in the direction of the hypothesis for D3/D5/D7: the events occur with state gap ≈ 0 |
| effects only for one hand-picked IC | perturbation batteries show rates 8–100% across held-out ICs |
| exact arithmetic changes only last displayed digits | false for D3–D6 (discrete decisions change) |
| result disappears under algebraically equivalent implementation | false (events persist); event *timing* shifts ≤5 steps (documented) |
| exact branch too slow | **true for quadratic maps** beyond ~15–20 steps; recorded as the cost dichotomy; study narrowed accordingly |
| stronger paper already contains the method | D1/D2: Galias 2021 + Velichko & Pham 2026 cover roundoff cycles/recurrence (recorded as prior art in the ledger). D3–D5: not found in targeted search; claims kept at "conjecture-level novelty" |

## 8. Limitations audit after the follow-up sweep (2026-12-02, second pass)

Original limitation → status:

1. **float32 emulation double-rounding** → **eliminated empirically**: 2·10⁶ random
   ops bitwise-identical between struct emulation and numpy float32, plus a
   full-battery replay (every case, 2 000 steps) in both paths (`f32_bitwise_validation.json`).
2. **Exact branch is a local oracle** → **unavoidable, now quantified and predicted**:
   the denominator-cap law (+1 step per 2 bits) is a property of the models
   (degree of the recurrence), not of our code. The study now carries *certified
   substitutes* for the missing long windows: strict-invariance proofs (logistic,
   replicator), exact identities (diffusion mass, GD multiplier law), and
   directed-rounding interval certificates (Hénon).
3. **Hénon flip-rate sampling variance** → **reduced to tight CIs**: 1 000-IC paired
   battery with Wilson intervals (9.4%–51.0% over T = 500–6 000, CI widths ≈ ±3%),
   plus stratified fate map.
4. **f64 logistic cycle n = 1** → **now n = 5**: two distinct roundoff cycles
   (5 638 349 × 4 ICs, 14 632 801 × 1), entries 1.4e6–9.8e7 (`js_cycles_multi.json`).
5. **Interval arithmetic rational-only** → **eliminated**: directed-rounding decimal
   intervals (ROUND_FLOOR/ROUND_CEILING, 100 digits) produce rigorous enclosures;
   used to certify divergence steps, certified escapes, certified-premature f64
   escapes, and the decision horizon (390–425 steps at 100 digits;
   `certified_henon.json`).
6. **Event-step convention ±1 across reports** → **normalized**: all freeze/absorption
   steps reported as “the step index of the first repeated state” (CSV convention).
7. **2^(p/2) cycle law sampled at 2 precisions** → **4 precisions** after the
   float16/bfloat16 sweep (`lowp_logistic_structure.json`).
8. **NEW (user's observation) round-trip identity** → formalised as D9:
   `roundtrip_battery.py` proves no materialised representation round-trips
   uniformly, only process-representation does.

Remaining, explicitly not eliminated:

1. The exact branch's short window for quadratic maps (intrinsic; see 2 above).
2. The 50-digit/320-bit oracles are graded, not certified, in the 1 000-IC Hénon
   battery (the interval certificates cover only the early window; the horizon law
   itself is measured, not proved).
3. Cycle statistics (5 ICs float64, 200 orbits float32/16) are samples of
   astronomically large state spaces; the birthday-law interpretation is a
   labelled conjecture.
4. All results are screening models (1–2-D maps, 8-cell PDE); transfer to the
   phase-2 domains (Lorenz, PageRank, learned solvers) is untested.
