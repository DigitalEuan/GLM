# Pre-registration — Exact-Arithmetic Visibility Study

Date: 2026-12-02. Written **before** the confirmatory runs (`--steps 250`, `--steps 2000`,
perturbation battery, controls). Pilot probes used to design event definitions are listed
explicitly below and are **not** counted as confirmatory evidence.

## Hypothesis under test (user's)

> Floats, approximation, rounding and other disruptive computational operations obscure
> interesting insights that exact arithmetic would reveal and explain.

The study is adversarial: per-domain conclusions may be `no_effect`, `precision_effect`,
`semantic_instability`, `exact_structure_candidate`, or `inconclusive`.
No aggregate "exact wins" score will be reported.

## Pilot probes (excluded from confirmation; used only to fix definitions)

Run 2026-12-02, scripts inline in shell (see `results/pilots.md` for raw numbers):

1. Logistic r=4, float64: no collapse and no cycle within 2e6 steps (3 orbits).
2. Logistic r=4, float32 emulation: 42/200 orbits collapsed to x=1.0 -> 0.0 within 20k
   steps (median ~1.2e3); 158/200 entered a cycle of period **4344**.
3. Logistic invariant density: float64 (1e6 steps) and decimal-50 (2e5 steps) histograms
   both match the arcsine law to ~1%.
4. Hénon b=0.3: bounded orbit from (0,0) for a <= 1.42; escapes for a >= 1.44 (crisis band
   a ≈ 1.415–1.445). In that band, 21/960 random ICs showed float64-vs-decimal-60
   **escape-decision flips** (both directions); 203/960 showed escape-time gaps > 50 steps.
5. Gradient descent, quadratic, threshold η = '2.00000000000000000001', a = 1:
   exact multiplier m = −1.00000000000000000001 (|m| > 1, divergent); float64 parses
   η as 2.0 → m = −1.0 (marginal oscillation). **Regime classification differs.**
6. GD stagnation (optimum c = 1/3, η = 1/2): float64 stagnates at |x−c| ≈ 5.6e-17,
   float32 at 2.98e-8 = 2^-25 (half-ulp scale). Exact: x_t − c = (1−η)^t (x0−c) ≠ 0 always.
7. Replicator (anti-coordination [[2,1],[1,2]]): x0 = 1e-5 reached **exactly 0.0** at step
   1058 in float64 (absorbing state created by underflow); exact keeps 0 < x_t < 1 forever.
   Constant-fitness odds law (odds_t = odds_0·(f1/f2)^t) verified exactly for 30 steps.
8. Diffusion probe: float mass drift of 0.45 for a *non-conservative* correction (probe bug),
   prompting the conservative telescoping correction design below.

## Domains, cases, semantics

Semantics (same ICs/parameters, decimal-string inputs):

- `exact` — `fractions.Fraction`, denominator-bit cap 2^20 (record death step);
- `f64` — Python binary64;
- `f32` — binary32 via single-rounding struct emulation (validated against numpy float32);
- `dec25 / dec50 / dec100` — `decimal` module at 25/50/100 significant digits
  (≈ 83/165/332 bits; controls also run mpmath binary at exactly 80/160/320 bits).

Cases (12): logistic {r=4,x0=1/10; r=4,x0=1/4 dyadic control; r=3.9,x0=1/7};
Hénon {a=1.427 crisis; a=1.4 bounded control}; GD {η=2+1e-20 (a=1); η=2/3+1e-27 (a=3);
η=2+1e-40 (a=1); stagnation c=1/3,η=1/2; clean η=1/2 control}; replicator
{absorption x0=1e-5; odds-law x0=1/10 constant fitness; stagnation x0=0.999};
diffusion {8 cells, κ=1/5, conservative piecewise-affine correction, θ=3/10, c=1/20}.

## Pre-registered event definitions and thresholds

| id | domain | event | threshold / definition |
|----|--------|-------|------------------------|
| L1 | logistic | boundary landing / collapse | x_t ∈ {0,1} exactly → orbit collapses to fixed point 0 |
| L2 | logistic | cycle entry | repeat of state (Brent); record entry step + period |
| L3 | logistic | exact non-periodicity certificate | denominator bit-length strictly increasing ⇒ all visited states distinct |
| H1 | Hénon | escape (basin change) | |x_t| > 100 within 6000 steps |
| G1 | GD | regime misclassification | sign of |m|−1, m = 1−ηa, differs between semantics |
| G2 | GD | stagnation (false convergence) | x_{t+1} == x_t while gradient ≠ 0; record residual floor |
| G3 | GD | underflow to zero | x_t == 0 with m ≠ 0 |
| R1 | replicator | absorbing state created | x_t ∈ {0,1} exactly (impossible exactly) |
| R2 | replicator | odds-law deviation | |odds_t − odds_0 (f1/f2)^t| vs exact law |
| P1 | diffusion | conservation violation | |Σu_t − Σu_0| > 1e-12 (float); exact must be identically 0 |
| P2 | diffusion | activation misclassification | sign(u_i − θ) differs from exact; record first step |
| P3 | diffusion | max/principle drift | u outside [min u_0, max u_0] vs exact bounds |

Gap thresholds (from ANALYSIS_CHECKLIST): first step with gap > 1e-12; first > 1e-6;
maximum gap. Gap = ‖state(f64) − project(state(exact))‖_∞ while exact alive; also
gap(f64, dec100) tracked at all steps.

## Pre-registered primary predictions

P1. **Logistic r=4**: float32 is structurally non-chaotic (roundoff attractor + collapse
channel); float64 collapse hazard per step ≈ 2·sqrt(ulp(1)/2)·(2/π) ≈ 3.3e-8, i.e. mean
collapse time ~3e7 steps and cycle entry scale ~2^(p/2) (p = mantissa bits: 4.3e3 measured
at f32, ≈1e8 predicted at f64). Exact branch certifies strict invariance 0 < x < 1 and
strictly growing denominators (non-periodicity in the certified window).
**Falsified if**: float32 shows arcsine statistics and no cycles/collapse at scale;
or exact denominators do not grow.

P2. **Hénon crisis band (a = 1.427)**: escape-decision flips between float64 and
high-precision occur at rate > 1% over perturbed ICs, in both directions; divergence step
precedes the event. **Falsified if**: flip rate bootstrap 95% CI includes 0.

P3. **GD threshold**: at η = 2/a + δ with δ below float64 resolution, float64's regime
classification is wrong in both directions (converge↔diverge across the threshold), and
the precision needed to classify correctly scales with 1/δ (dec25 fails for δ=1e-20,
dec100 succeeds; dec50 fails for δ=1e-40). Exact gives the compact threshold η = 2/a and
law x_t = (1−ηa)^t x_0 exactly. **Falsified if**: float64 classifies correctly at δ=1e-20.

P4. **GD stagnation**: residual floor scales linearly with precision (≈ ulp(c)/2); exact
certifies non-convergence (residual ≠ 0 for all t). **Falsified if**: floors do not scale.

P5. **Replicator**: float64 creates an absorbing state (x → exactly 0) at a predictable
scale (underflow), exact keeps 0 < x < 1 strictly; odds law exact in ℚ, drifts in float.

P6. **Diffusion**: exact update conserves Σu identically (telescoping identity); float
drift grows; activation-boundary cells show step-timing misclassification.

## Confirmatory battery

- Nominal runs: 250 and 2000 steps, all 12 cases × 6 semantics (runner).
- Perturbations: 100 ICs per domain family (protocol §Statistical discipline), 250-step
  horizon; report rates with bootstrap 95% CIs (2000 resamples, seed 20261202).
- Controls: float32 (numpy true ops) vs emulation; mpmath 80/160/320 bits vs decimal;
  two algebraic evaluation orders per model; denominator caps 2^16/2^20/2^24;
  rational interval branch (feasibility + width explosion); independent Node.js
  BigInt-rational implementation of every minimal case in the discovery ledger.
- Hold-out: perturbation ICs are disjoint from pilot ICs (seeded 20261202; pilot seeds
  0/1/3/5/7/11/17 excluded).

## Discovery standard (per ANALYSIS_CHECKLIST)

A candidate insight needs: precise statement + minimal case + controls + perturbation test +
independent implementation + literature check + proof/labelled conjecture. Anything less is
reported as an observation, not an insight.
