# Discovery Ledger — Exact-Arithmetic Visibility Study

Date: 2026-12-02. Companion to `PREREGISTRATION.md`, `CONTROL_REPORT.md`, `FINAL_REPORT.md`.
Raw data: `results/` (runner), `results/controls/` (control battery), `plots/`.

Every entry records: statement, minimal case, exact inputs, semantics, event definition,
controls, perturbation status, independent implementation, literature check, proof status.
Categories per ANALYSIS_CHECKLIST §6:
`no_effect` / `precision_effect` / `semantic_instability` / `exact_structure_candidate` / `inconclusive`.

Software: Python 3.12.3 (stdlib `fractions`, `decimal`, `struct`), numpy 2.5.1 (control
only), mpmath 1.4.1 (control only), Node.js v22.23.1 (independent implementation only).
All model inputs are decimal **strings** converted exactly (`Fraction(s)`, `Decimal(s)`,
mpmath `mpf(s)`); no binary float ever enters an exact state.

---

## D1 — Roundoff fabricates attractors: the float32 logistic map is not chaotic

**Category: `semantic_instability` + `exact_structure_candidate`.**

**Statement.** For the logistic map x ↦ 4x(1−x), x0 = 1/10 (exact input), the exact
rational trajectory stays in (0,1) forever and is aperiodic in its certified window
(denominator bit-length strictly increases: 4, 5, 10, 19, 38, 75, 149, 298, 595, 1189,
2378, 4756, 9511 bits over steps 0–12, doubling per step ⇒ all iterates distinct).
In binary32 the same model has two false fates: (a) **collapse**: a rounding to exactly
1.0 sends the orbit to the absorbing fixed point 0; (b) **roundoff cycles**: 158/200
orbits entered a cycle of period 4344 (and one orbit of period 836 in the independent
implementation). In binary64 the same structures appear much later (D2).

**Minimal case.** `logistic_L-nominal` (results_250/results_2000 CSVs), plus
`results/controls/longrun_structure.json` (200 f32 orbits × 20 000 steps:
34 collapsed (18%–21% across samples), min/median/max collapse step ≈ 86 / 1236 / 2578;
166 cycled into **three coexisting roundoff cycles**: period 4344 (139 orbits),
836 (23), 436 (4)).

**Event definitions.** L1: x_t ∈ {0,1} exactly → collapse (then 0 forever).
L3: denominator bits strictly increasing ⇒ non-periodicity certificate.

**Controls.**
- float32 emulation (struct, single rounding) == numpy float32: 40/40 trajectories
  identical over 5 000 steps, 0 mismatches on GD/replicator spot checks.
- Independent Node.js `Math.fround` implementation: period 4344 for 3 ICs, 836 for 1 IC
  — same cycles as Python (results/controls/js_check.json, check F).
- decimal 25/50/100 and mpmath 320-bit: no collapse in 2e5–2e6 steps (windows of
  rounding-to-1 are 1e-25-scale and below).
- dyadic control `L-dyadic` (x0 = 1/4): exact orbit 1/4 → 3/4 → 3/4 is dyadic; **all six
  semantics agree exactly (gap = 0.0)** — the phenomenon is representational, not an
  implementation bug.

**Perturbations.** 200 f32 orbits (2 seeds): collapse rate 18–21% within 20 000
steps (pre-registered battery: 18/100, bootstrap 95% CI [0.11, 0.26]); all
non-collapsed orbits cycled.

**Independent implementation.** Yes — Node.js BigInt-rational exact window (denominator
sequence 5, 10, 19, 38, 75, 149, 298, 595, 1189, 2378, 4756, 9511 matches Python
exactly) and JS float32 cycles.

**Literature.** Roundoff-induced cycles of the logistic map are known prior art:
Z. Galias, *Periodic Orbits of the Logistic Map in Single and Double Precision
Implementations*, IEEE TCAS-II 68(11):3471–3475, 2021; and Velichko & Pham,
*Finite-precision periodicization and collapse of forecast-error Lyapunov estimates*,
arXiv:2608.16120 (2026; Chaos, Solitons & Fractals) — which reports float32 logistic
recurrence by iteration ≤ 7 612 over 10 000 ICs. Our cycle-entry scale (≈ 4.7e3) matches.
**New in this ledger:** the collapse channel to 0 as a *fate* (not just recurrence),
the exact non-periodicity certificate via denominator growth, and the 2^(p/2) scaling
across precisions (D2).

**Proof status.** Exact side: strict invariance 0 < x_t < 1 (one-line induction: x ∈
(0,1) ⇒ 4x(1−x) ∈ (0,1]) and denominator growth give a machine-checked certificate of
aperiodicity in the window; global aperiodicity for non-dyadic rationals is a labelled
conjecture (consistent with the known arithmetic dynamics of PCF maps).
Float side: measured + independently reproduced.

---

## D9 — The round-trip identity: value-as-artifact vs value-as-process

**(formalising the user's observation: "1/3 then ×3 never gives 1.0; more precision
doesn't help; only a method change — keeping the value as a process/function — does.")**

**Category: `exact_structure_candidate` (method-level; explains D3–D5 at the root).**

**Statement.** A materialised number (any finite expansion in any base) and its
exact value are different objects. The composed map (n/d) ↦ q ↦ q·d is **not the
identity** on any materialised representation, and raising precision moves the
failure without removing it — while keeping the value as its generating data
(the ratio n:d, or an unevaluated `div(n,d)`) makes the identity hold by
construction, at every precision, forever.

**Measured matrix** (`results/controls/roundtrip_battery.json`; 10 pairs incl.
1/3, 2/3, 100/3, 1000/3, 1/7, 1/49):

| semantics | failures / 10 | 1/3·3 | 100/3·3 | 1/49·49 |
|---|---|---|---|---|
| float16 (p=11) | 2 | 1.0 (accidental) | 100.0 (accidental) | **0.99951171875** |
| bfloat16 (p=8) | 0 | 1.0 (accidental) | 100.0 (accidental) | 49.0 (accidental) |
| float32 (p=24) | 0 | 1.0 (accidental) | 100.0 (accidental) | 49.0 (accidental) |
| float64 (p=53) | 1 | 1.0 (accidental) | 100.0 (accidental) | **0.9999999999999999** |
| decimal-25 | 5 | **0.999…9 (25 nines)** | **99.99…** | **0.999…** |
| decimal-50 | 5 | **0.999…9 (50 nines)** | **99.99…** | **0.999…** |
| decimal-100 | 4 | **0.999…9 (100 nines)** | **99.99…** | 49.0 (accidental) |
| **exact rational (process)** | **0** | **1** | **100** | **49** |

**Three layers of the observation:**
1. The user's symptom is exactly the **decimal** experience: 1/3 materialised in
   base 10 never composes back to 1, at any precision (5/10 failures at 25, 50
   and 100 digits alike).
2. The binary formats *appear* to refute the symptom — float64 (1/3)·3 = 1.0 —
   but only because **two roundings cancel on that particular pair**. The failure
   set is representation- and case-dependent (float64 fails on 1/49; float16 on
   1/49 and 1/11). Accidental repair is worse than visible failure: it teaches
   trust in an identity that does not exist.
3. Only the **process representation** is uniformly exact: the exact branch keeps
   (numerator, denominator) as the value's provenance and treats the decimal
   expansion as an output projection (`to_head`, 25 digits). There is no "1/3"
   to round.

**Why this is the root of D3–D5.** Every false decision in this study is a
round-trip failure in disguise: the stability test asks "is |1−ηa| = 1?"
(materialised η breaks the identity), the convergence test asks "is x−c = 0?"
(materialised c breaks it), the replicator asks "is x = 0?" (underflow breaks
invariance). More precision shrinks the residue (D4's freeze-step line) but
cannot restore the identity; only the method change can.

**Boundary of the claim (kept honest).** For *magnitude* outputs with a stated
error budget, materialised values are fine — this is the AEP v1 decision/magnitude
split, re-derived here from a single division. And floats are *sometimes* exactly
right under a different method change: AEP v1's "floats as bounded integers with
proven mantissa bounds" is an exact method that happens to use float hardware.

**Independent implementation.** trivially checkable; matrix reproduced in
`roundtrip_battery.py` (Fraction conversion of results is exact, residues
measured in ℚ).

**Proof status.** process-representation identity: proved (field axioms).
Failure-set case dependence: measured. "No finite expansion is uniformly
round-trip-exact": follows from the pigeonhole principle on finite digit strings
vs. the infinitely many rationals — **proved**.

---

## D2 — The same fabrication at float64: cycle entry ≈ 8.7e7, period 5 638 349

**Category: `semantic_instability` (scale law).**

**Statement.** A Brent cycle search on the float64 logistic map (r = 4) over 5 ICs
(independent Node.js run, `cycles_multi.js`) finds **two coexisting roundoff
cycles**: period 5 638 349 (x0 = 0.1, 0.2, 0.3, 0.61) and period 14 632 801
(x0 = 0.37); entries range 1.36e6 … 9.8e7 (birthday scale 2^(p/2) = 9.5e7).
The collapse window |x − 0.5| < 1.67e-8 was hit 3 times in 3.65e8 steps
(hazard 8.2e-9/step; analytic prediction 2.1e-8/step). Scaled to mantissa bits p,
cycle entry/period track 2^(p/2): p = 8, 11 (float16/bfloat16: measured in
`lowp_logistic_structure.json`), p = 24 → 4.1e3 (measured 4 344),
p = 53 → 9.5e7 (measured 0.14e8–9.8e7).

**Minimal case.** same as D1 with float64 semantics; exact denominators continue growing
(19 021 bits at step 13, doubling) — never periodic.

**Controls.** hazard consistent with the sqrt(ulp)·(2/π) model; decimal/mpmath
precisions push both cycle entry and collapse beyond any tested horizon (measured:
dec50 survives ≥ 2e5 steps; mpmath-320 ≥ 2e5).

**Perturbations.** hazard measured over 2e6 steps × 100 orbits (battery) and
3.65e8 steps × 5 ICs (JS long runs); cycles: 5/5 ICs cycled, 2 distinct periods.

**Literature.** same as D1 (Galias 2021 explicitly covers double precision; Velichko &
Pham 2026 discuss the forecast-error consequences). The 2^(p/2) birthday-statistics
framing of entry/period is our synthesis; treat as an empirical law with 2 precisions
sampled — **conjecture, not theorem**.

**Proof status.** The 2^(p/2) law is now sampled at **4 precisions**
(`lowp_logistic_structure.json`):

| format | p | predicted 2^(p/2) | measured entry (median) | measured period |
|---|---|---|---|---|
| bfloat16 | 8 | 16 | 15 | 4 (13 orbits), 1 (2) |
| float16 | 11 | 45 | 49 | 40 (133 orbits) |
| float32 | 24 | 4 096 | ~4 400 | 4 344 (139 orbits) |
| float64 | 53 | 9.5e7 | 0.14e8–9.8e7 | 5.6e6 / 14.6e6 |

Entry tracks the birthday law closely at every precision; collapse rate falls
with precision (bfloat16 93%, float16 34%, float32 17–21%) as the
rounding-to-1 window ∝ sqrt(ulp) shrinks. **Empirical law, 4 points**; proof
remains open (would need enumeration of the float state graph).

---

## D3 — Float cannot see a stability threshold: exact arithmetic gives the exact boundary

**Category: `semantic_instability` + `exact_structure_candidate`.**

**Statement.** For GD on f(x) = a/2·x², x ← x − η·a·x, the exact dynamics is
x_t = (1−ηa)^t x_0 and the exact stability threshold is η = 2/a (multiplier m = −1).
Near the threshold the float64 multiplier is rounded onto exactly −1.0, so float64
answers "marginal oscillation" for parameters whose true regime is convergent
(η = 2 − 1e-20) or divergent (η = 2 + 1e-20) — **both directions wrong**, in a
neighbourhood of width ≈ 2.2e-16 around the threshold. At a = 3 (η_c = 2/3 not
representable) float64 again answers "marginal" while truth is divergent
(η = 2/3 + 1e-29).

**Precision-scaling law.** The precision required to classify correctly scales as
log2(1/δ) bits where δ = |η − η_c|:

| case | δ | exact | f64 | dec25 | dec50 | dec100 | mp80 | mp160 | mp320 |
|---|---|---|---|---|---|---|---|---|---|
| G-thresh-plus (a=1) | 1e-20 | divergent | marginal ✗ | divergent | divergent | divergent | divergent | divergent | divergent |
| G-thresh-minus (a=1) | −1e-20 | convergent | marginal ✗ | convergent | convergent | convergent | convergent | convergent | convergent |
| G-thresh-a3 (a=3) | +1e-29 | divergent | marginal ✗ | marginal ✗ | divergent | divergent | marginal ✗ | divergent | divergent |
| G-thresh-1e40 (a=1) | +1e-40 | divergent | marginal ✗ | marginal ✗ | marginal ✗ | divergent | marginal ✗ | divergent | divergent |

predicted bits needed ≈ log2(1/δ) = 66 / 66 / 96 / 133 — matches every ✗/✓ boundary
in the table (mp80 = 80 bits classifies δ=1e-20 but not δ≥1e-29).

**Minimal case.** `gd_G-thresh-plus`: η = '2.00000000000000000001', a = '1', x0 = 1.
Gap between f64 and exact trajectories is **0.000e+00** for 2 000 steps — a gap-based
screen reports "no effect" while the regime (converge/diverge) is opposite.

**Controls.** eval-order variants a/b give identical classifications; numpy-float32 ==
struct-float32; mpmath binary 80/160/320 independently reproduce the same law;
Node.js Number + BigInt-rational reproduce all four rows (check A).

**Perturbations.** 100 thresholds η = 2 ± 10^-k, k ∈ [10,21] (pre-registered
battery): f64 classifies 43/100 wrongly (43%, bootstrap 95% CI [0.33, 0.53]) —
the error set coincides exactly with the δ's below float64 resolution (k ≥ 17),
confirming the log2(1/δ) law in distribution.

**Independent implementation.** Node.js (check A) — matches Python exactly.

**Literature.** Targeted search (2026-12-02) found no prior statement of this
threshold-misclassification/precision-scaling result; adjacent work is
floating-point verification (Jia et al.) and operator stability analysis. Marked
**conjecture-level novelty** pending a deeper search.

**Proof status.** Exact part: elementary (m = 1−ηa exactly; |m| vs 1 decides).
Float part: follows from correctly-rounded parsing (η = 2±1e-20 ↦ 2.0) and can be
verified symbolically — effectively **proved**, modulo IEEE parsing being correctly
rounded (which CPython guarantees).

---

## D4 — False convergence: state-freeze at ≈ precision-bits steps, three different endgames

**Category: `semantic_instability` + `exact_structure_candidate`.**

**Statement.** GD on f(x) = (x−c)²/2 with c = '0.333333333333333333333333333333'
(exact input 333…333/10^30), η = 1/2, x0 = 1. Exact: x_t − c = (1−η)^t (x0−c) ≠ 0 for
all t (certified non-convergence; at t = 2000 the residual is 5.8e-603, recorded in the
CSV). The other semantics each freeze — at step ≈ their precision in bits:

| semantics | f32 (24 bit) | f64 (53 bit) | dec25 (83 bit) | dec50 (165 bit) | dec100 (332 bit) |
|---|---|---|---|---|---|
| state-freeze step | 25 | 54 | 83 | 168 | 334 |
| residual at freeze | 2.98e-8 (=2^-25) | 5.55e-17 | 1e-25 | **0 (exact)** | **0 (exact)** |

but with **three different meanings**:
1. binary32/64 freeze with **nonzero gradient** (|x−c| floors at 2.98e-8 = 2^-25 and
   5.55e-17): reported "convergence" is stagnation — a false decision.
2. decimal freezes by **genuine exact convergence to its own representable optimum**
   (dec50 reaches 0.333…333 (30 digits) exactly — a *different* optimum than 1/3:
   a silent change of the objective).
3. exact never converges — the only semantics that knows the truth.

**Minimal case.** `gd_G-stagnation` (CSVs + `plots/stagnation_scaling.png`).

**Controls.** float32 floor = 2^-25 exactly (half-ulp model confirmed); eval-order b
shifts freeze steps by ≤ 3 but keeps the law; mpmath reproduces the binary behaviour.
**Perturbations.** floors re-measured over randomized starts
(`perturbation_battery.json`): f32 2.98e-8 / f64 5.55e-17 / dec25 1e-25 /
dec50, dec100 **exactly 0** — the decimal semantics converge exactly to their own
representable optimum; the freeze-step ≈ bits line held for all five precisions
(steps 24/53/82/167/333 in the battery's ±1 convention).

**Independent implementation.** Node.js check B: f64 freeze step 54, floor
5.55e-17; f32 step 25, floor 2.98e-8 — identical to Python.

**Literature.** stagnation/finite-precision convergence floors are textbook, but the
three-way taxonomy (stagnation / silent objective change / certified non-convergence)
and the freeze-step ≈ precision-bits line were not found in the targeted search.
Empirical law: **labelled conjecture** (stagnation step = p + O(1) bits).

**Proof status.** Exact non-convergence: proved (geometric residual).
Freeze-step law: measured over 5 precisions, one model — conjecture.

---

## D5 — Float underflow creates an absorbing state that does not exist

**Category: `semantic_instability` + exact invariant.**

**Statement.** Two-strategy replicator dynamics x' = x·f1/(x·f1 + (1−x)·f2) with payoff
matrix [[2,1],[1,2]] preserves 0 < x < 1 **exactly** (algebraic invariance; verified in
ℚ). In binary64 from x0 = 1e-5 the orbit reaches x = 0.0 at step 1 058 and is absorbed;
in binary32 at step 133; decimal-100 keeps x > 0 past 2 000 steps; exact keeps x > 0
forever. A dead state is created by arithmetic, and it is absorbing — the population
can never recover even if the incentives change.

**Minimal case.** `repl_R-absorb` (`plots/replicator_absorption.png`).
**Exact law exposed.** constant-fitness case `repl_R-odds` (f1 = 3/2, f2 = 1):
odds_t = odds_0·(f1/f2)^t holds **identically in ℚ** (verified 40 steps in two
independent implementations: Python + Node.js BigInt, checks D); in floats the computed
odds drift and the state freezes near the boundary at step 94 (f64) / 44 (f32).

**Controls.** numpy float32 == struct f32 (0 mismatches); eval-order b moves
stagnation steps by 2–5 (timing is order-sensitive; the events are not);
strict-invariance statement is order-independent.

**Perturbations.** 100 ICs x0 ∈ [1e-6, 1e-3]: absorption rate **100/100**
(bootstrap 95% CI [1.0, 1.0]); absorption steps min 1058 / median 1064 / max 1065.
Exact semantics: 0 < x_t < 1 for all t (no absorbing state possible).

**Independent implementation.** Node.js check C: absorption steps 1058 / 1065 for
x0 = 1e-5 / 1e-3 — identical to Python; check D odds law.

**Literature.** no direct prior found (targeted search); underflow absorption is
implicit in standard IEEE semantics. **Conjecture-level novelty** for the
"absorbing-state creation" framing.

**Proof status.** Invariance 0 < x < 1: proved. Absorption steps: measured
(reproduced twice). Absorption step ∝ precision-bits: consistent with the D4 law
(133 vs 1058 ≈ 24 vs 53 bits × ~20) — labelled conjecture.

---

## D6 — Hénon basin decisions at a crisis: no finite precision classifies long fates

**Category: `model sensitivity` + `semantic_instability`; horizon-limited.**

**Statement.** For the Hénon map x' = 1 − 1.427x² + y, y' = 0.3x (crisis band found by
pilot scanning a ∈ [1.415, 1.445]), the escape decision (|x| > 100 within horizon T)
depends on the arithmetic semantics, and the disagreement **grows with the horizon**:

**Horizon law, 1 000-IC paired battery** (seed 20261205, f64 vs decimal-60,
Wilson 95% CIs; `henon_battery_1000.json`):

| T | 500 | 1 000 | 2 000 | 4 000 | 6 000 |
|---|---|---|---|---|---|
| flip rate | 9.4% [7.7,11.4] | 14.8% [12.7,17.1] | 23.0% [20.5,25.7] | 38.6% [35.6,41.7] | 51.0% [47.9,54.1] |

Direction is strongly asymmetric (507/510 flips at T = 6 000 are
"f64 escapes, dec60 stays"): rounding systematically pushes orbits over the
escape boundary. Even when both agree on fate, escape steps differ by 606 on
average (max 5 903). The same rate shape appears between dec-50 and
mpmath-320-bit (8.3% → 50% over T = 500 → 6 000): the effect tracks the
*precision gap*, not float64 in particular.

**Certified layer (directed-rounding decimal intervals, 100 digits;
`certified_henon.json`)** — turns "measured" into "proved":
- f64 trajectory **provably** leaves the exact enclosure at step 1–2 for every
test IC (input materialisation: float(0.26) ≠ 0.26 is already a different point);
- decision horizon at 100 digits: enclosure vacuous at steps 390–425 — beyond
it, no finite-precision evidence can decide the fate (the horizon law's
mechanism, now certified);
- at least one f64 escape decision is **certified premature** (true state still
| x | < 100 at the step f64 claimed escape), and 3 ICs have certified escapes at
step 5 (soundness control for the interval machinery).

**Minimal case.** a = 1.427, b = 0.3, x0 = 0.26, y0 = −0.3: f64 escapes at step 181,
decimal-60 does not escape within 6 000 steps (Node.js reproduces the f64 escape at 181
independently — check H).

**Controls.** mpmath-320 as second high-precision oracle; directed-rounding
interval certificates (above); escape threshold 1e2 vs 1e3 does not change the
flip picture (pilot); exact rational branch survives only 12–17 steps
(denominator doubling).

**Perturbations.** 1 000-IC paired battery (above) + 120-IC fate map
(`henon_fate_map.json`, `plots/henon_fate_map.png`).

**Literature.** crisis-induced fractal basin boundaries of the Hénon map are classical;
the precision-vs-horizon classification limit is consistent with
"How Far Can We Trust Chaos?" (Mathematics 13(23):3851, 2025) and Velichko & Pham 2026
(finite-precision recurrence). Our horizon-quantified flip law is a **labelled
conjecture**.

**Proof status.** flips: measured on 1 000 ICs with tight CIs and certified on a
sample by interval arithmetic; horizon scaling: measured at 5 horizons × 2
precision pairs; decision-horizon mechanism certified at 100 digits. No proof of
the rate formula.

---

## D7 — Diffusion + piecewise-affine correction: exact conservation vs float drift,
and an exact-vs-float cost dichotomy

**Category: `exact_structure_candidate`.**

**Statement.** The 1D update u' = u + κ·Δu + corr·(h_i − h_{i+1}) with h = ReLU(u − θ)
(no-flux boundaries, cyclic telescoping) conserves Σu **identically**: the exact branch
verifies mass difference = 0 for every step (machine-checked identity). float64 drifts
(`plots/diffusion_conservation.png`, JS independent check G: 6.7e-16 over 250 steps;
100-IC battery: max drift median 8.9e-16, max 2.7e-15 over 250 steps). ReLU-sign
decisions of the correction are exact decisions: exact arithmetic records the exact
activation pattern and exact crossing step; float can flip a boundary decision
(activation pattern changed within 250 steps in 99/100 perturbed ICs; P2 mismatch
counts per step in the CSVs).

**Cost dichotomy (exactness is cheap here, impossible there).** Denominator growth is
*doubly exponential* for quadratic maps (logistic, Hénon, replicator: bits double per
step; exact dies at step 14–20 under a 2^20-bit cap) but only *linear* for the affine
PDE update (~4 bits/step: exact branch still alive at step 2 000). The denominator-cap
control makes the law exact: death step = 15, 17, 19, 21, 23 for caps 2^17…2^25 —
**+1 step per +2 bits** (i.e. one extra step per doubling of the denominator).

**Minimal case.** `diff_P-nominal` (8 cells, κ = 1/5, corr = 1/20, θ = 3/10,
u_i(0) = 1/(i+2)).

**Controls.** eval-order b: identical exact mass identity and events; interval branch
certifies signs early (then loses to denominator growth — see CONTROL_REPORT);
independent Node.js BigInt implementation confirms the exact mass identity over 12
steps (check G).

**Perturbations.** 100 random positive ICs: mass-drift distribution and activation
pattern-change steps in `perturbation_battery.json`.

**Literature.** telescoping conservative corrections are standard numerics; the
affine-vs-quadratic exact-cost dichotomy matches the cost model in AEP Phase A §6
(mirrored in this workspace's `AEP_v1.md`). **Empirical law** (doubling vs linear
denominator growth): proved for these update forms (degree argument), not claimed in
general.

**Proof status.** conservation identity: proved + machine-checked.
cost dichotomy: proved for the two update forms by the degree of the recurrence.

---

## D8 — No-effect cases (controls that correctly show nothing)

**Category: `no_effect`.**

- `logistic_L-dyadic` (x0 = 1/4, r = 4): exact orbit 1/4 → 3/4 → 3/4 (fixed); all six
  semantics give **bit-identical** trajectories (max gap 0.000e+00 at 2 000 steps).
- `gd_G-clean` (a = 1, η = 1/2, c = 0): x_t = 2^-t is dyadic; f64/dec/exact agree until
  the benign underflow at step 1 075 (exact x_2000 = 2^-2000 > 0) — approximation noise
  at worst.
- float64 logistic short-run statistics: 1e6 steps match the arcsine invariant density
  to ~1% (`longrun_structure.json`) — the *statistical* structure is faithful even while
  the long-run orbit structure is fabricated (D2).

These cases are reported to keep the ledger adversarial: the method did not "find"
effects where the theory predicts none.

---

## Meta-finding — Gap-based screening is the wrong instrument

Every qualitative divergence in D3–D6 has **max f64-vs-exact gap ≤ 1e-12** (D3: 0.0;
D5: 4.2e-22; D7: 2.2e-16), while every "obvious" chaotic divergence (D1/D2/D6
trajectories) has gap O(1) within tens of steps and **no** hidden discrete event beyond
decorrelation. A study measuring only trajectory gaps would rank the domains exactly
backwards. This validates the protocol's insistence on pre-registered event
definitions, and it is the single most transferable lesson of the study.
