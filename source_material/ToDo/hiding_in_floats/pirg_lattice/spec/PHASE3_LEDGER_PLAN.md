# Phase 3 ledger specification

## Purpose

This document converts the open items in `THEOREM_LEDGER.md` into executable
checks or explicit experiment plans. It does not promote an empirical law to a
theorem. It distinguishes the evidence available in this project subtree from
the source definitions that are still missing.

## T2 — tri-graded confluence

### Available evidence

The ledger records a Round-3 result of 500/500 agreeing diamonds across heights
`2^8` and `2^10`, with zero conflicts and zero soundness violations across
6,000 certified cases.

### Reproducible proxy in this package

`phase3_regression.py` checks height-refinement consistency for the available
`decide()` interface. For a fixed rational input and boundary, it compares caps
`2^8` and `2^10` and requires:

- every certificate to agree with the exact comparison;
- a certificate at the lower cap to remain the same certificate at the higher cap;
- every returned bracket to have Farey determinant one.

This is a **height-refinement proxy**, not the original tri-graded diamond test.

### Blocker

The subtree contains neither the original rewrite operators nor the generator
for the recorded diamonds. The original T2 claim remains computationally
recorded but cannot be promoted to a reproducible full T2 test from this copy.

A future recovery must provide the three grades, the two paths through each
diamond, the input distribution, and the exact equality relation used at the
join.

## T3 — rational similarity and `det = c^2`

### Working hypotheses

For a rational similarity represented by a two-dimensional rational matrix `M`,
the squared scale factor is `c^2`, and therefore `det(M) = c^2` under the
orientation-preserving convention. The hypotheses require:

- all matrix entries and `c` are exact rationals;
- the matrix is nonsingular;
- orientation is specified rather than inferred from absolute determinant;
- the claimed scale is checked independently from the matrix determinant.

### Reproducible checks in this package

The existing anchor machinery checks modular embeddings and Hensel levels. The
Phase 3 regression adds a 200-case audit of congruence preservation for exact
rational anchors. This validates the modular precondition and audit path only.
It does not validate the similarity theorem because no matrix-similarity API or
formal statement exists in the subtree.

### Falsifier

A single nonsingular exact matrix satisfying the declared similarity premises
but violating `det(M) = c^2` falsifies the stated theorem. A failed modular
congruence audit falsifies the implementation contract, not the theorem.

## P7 — quadratic horizon law

### Working hypothesis

For a perturbation or arithmetic error of size `eps`, initial separation or
boundary margin `delta`, and local growth rate `lambda > 0`, the certifiable
horizon is expected to scale as

```text
T <= log(delta / eps) / lambda
```

up to model- and threshold-dependent constants. This is a labelled empirical
law, not a theorem.

### Battery design

Use the preregistered Hénon crisis case `a=1.427`, `b=0.3`, escape threshold
`|x| > 100`, with the existing paired IC protocol and seed `20261205`.
Run horizons `T = 500, 1000, 2000, 4000, 6000` for:

- float64 versus decimal-60;
- decimal-50 versus 320-bit binary arithmetic;
- a certified directed-rounding interval branch for the early window.

Record per case:

- first disagreement horizon;
- escape-step difference;
- interval enclosure width;
- whether the exact or interval branch remains decisive;
- the precision gap used as `eps`.

Fit the median decision horizon against `log(1/eps)`. Report the slope,
bootstrap interval, model, and residuals. Do not call a monotone flip-rate
curve a proof of the logarithmic formula.

### Falsifiers

The hypothesis is weakened or falsified if the fitted relationship is absent,
its slope is incompatible with the independently estimated growth rate, or the
relationship disappears under the second precision pair and the certified
interval control. The existing result is evidence for horizon dependence only.

## C1–C4 — provisional conjecture mapping

The original C1–C4 draft is not present in the project subtree. The mapping
below uses the parent discovery ledger and is provisional until the missing
draft is recovered.

| ID | Provisional statement | Minimum battery | Falsifier |
|---|---|---|---|
| C1 | Logistic cycle-entry scale follows `2^(p/2)` across precision `p`. | Independent float state-graph or seeded orbit batteries at bfloat16, float16, float32, and float64; report entry and period separately. | A prespecified precision shows systematic scale failure after controls, or an independent implementation disagrees. |
| C2 | Binary state-freeze step is `p + O(1)` bits for the GD stagnation model. | Exact decimal-string optimum, `eta=1/2`, and float32/64 plus binary and decimal controls; record first repeated state and residual. | Regression slope differs materially from one, or the effect disappears under algebraic re-association. |
| C3 | Replicator absorption timing scales with precision bits while exact arithmetic preserves strict interiority. | Constant-payoff replicator battery across low and standard precisions, held-out initial conditions, and exact invariant check. | Exact branch reaches `{0,1}`, or absorption timing does not grow with precision under controlled semantics. |
| C4 | Hénon fate disagreement grows with horizon and with the precision gap. | Paired ICs at the five horizons and two precision pairs specified for P7, with Wilson intervals and interval early-window controls. | Flip rates do not increase with horizon, or the effect is absent for the second precision pair. |

These are empirical conjectures. The minimum batteries and falsifiers must be
frozen before new confirmatory runs.

## Evidence labels

- **Validated computational check:** an executable test passes its stated
  invariant on its stated finite case set.
- **Empirical result:** a battery reports an observed rate or scaling.
- **Conjecture:** a proposed generalisation that remains open to falsification.
- **Blocked:** the source definition needed to reproduce a recorded result is
  absent from this project copy.
