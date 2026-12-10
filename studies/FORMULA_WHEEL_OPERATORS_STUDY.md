# formula_wheel — Priority 5, the typed operators

## Tier 0 — the coarse read

**Question.** The item's Priority 5 asks for *typed dot products, cross products, tensor contractions, conjugation, real and imaginary projections, complex magnitude and phase, and frame assumptions*, and says in the same breath that **ordinary multiplication must not stand for every physical operator**. Does the tree hold those operators, with the conjugation and the projections kept distinct from a plain product, and with no float where the exact answer does not exist?

**Verdict.** **Built.** One module, `engineering/operators.py`, holds them over the tree's exact complex number `GaussQ` (a pair of rationals), and `operator_checks()` returns **17** named checks, each a definition held against the operator; 21 tests pass. The operator that carries the difference is complex power: for `V = 1` and `I = j`, `V·conj(I) = -j` and `V·I = +j`, so the two differ in the **sign of the reactive part**, the defect the item's W2 wheel names, where dimensions cannot tell real, reactive, apparent and complex power apart: the conjugation makes the difference. Where an answer is not rational the operator **refused** it, because an operator that invented an answer would break D7: `|1 + j|` and `sqrt(1 + j)` are refused, while `|3 + 4j| = 5` and `sqrt(3 + 4j) = 2 + j` are exact.

**Deciding figure.** **The pair (reactive power, plain imaginary part) for `V = 1`, `I = j`: `-1` and `+1`.** One operator carries the conjugation; the other does not; the sign is the whole difference. Exact integers (D7).

**Recomputed by.** `glm_universal.engineering.operators.operator_checks`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 9 December 2026 (the formula-wheel round, Priority 5; directive D22).*

*Last altered 10 December 2026 (the corpus sweep: the tier-0 verdict reworded to the words of its own body, and the Recomputed-by cell made a name that resolves).*

## 0. What this document is

The second open part of the `formula_wheel` item: *Priority 5, typed operators with complex power and conjugation*. The other open part, the blind ranking, is measured in `FORMULA_WHEEL_RANKING_STUDY.md` and stays open for data.

The item's own wording, from its session record §"Priority 5: explicit physical operators":

> Introduce typed dot products, cross products, tensor contractions, conjugation, real/imaginary projections, complex magnitude/phase, and frame/orientation assumptions. Ordinary multiplication must not stand for every physical operator.

## 1. What was built

One module, `engineering/operators.py`, over `engineering/smith.GaussQ` — the tree's exact complex number, a pair of rationals. No new number type; the operators are named for what they compute, and the caller must pick the one that matches the physics.

| operator | what it computes | exact answer always? |
|---|---|---|
| `conjugate(z)` | `conj(z)` | yes |
| `real_part(z)`, `imaginary_part(z)` | the two projections | yes |
| `magnitude_squared(z)` | `re² + im²` | yes |
| `magnitude(z)` | `|z|` | yes, or **refused** |
| `quarter_turn_phase(z)` | the phase in quarter turns | yes, or **refused** |
| `power(z, n)` | `z**n`, integer `n` | yes |
| `rational_power(z, p, q)` | `z**(p/q)` | yes, or **refused** |
| `dot(u, v)` | the real dot product | yes; **refused** on a complex vector |
| `inner_product(u, v)` | `Σ conj(u_k)·v_k` | yes |
| `cross(u, v)` | the right-hand-rule product of two real 3-vectors | yes |
| `matvec(M, v)` | a tensor contraction | yes |
| `apparent_power(V, I)` | `V·conj(I)` | yes |
| `active_power`, `reactive_power` | its real and imaginary parts | yes |
| `plain_product(V, I)` | `V·I`, kept only to compare | yes |

## 2. The operator that carries the difference

Complex power is `S = V·conj(I)`. For `V = 1` and a purely reactive current `I = j`:

| operator | answer |
|---|---|
| `apparent_power(1, j)` | `-j` |
| `plain_product(1, j)` | `+j` |
| `reactive_power(1, j)` | `-1` |
| `imaginary_part(plain_product(1, j))` | `+1` |
| `active_power(1, j)` | `0` |

The two products have the same symbol in careless working and opposite signs here. This is the defect the item's own W2 wheel records: *"dimensions cannot tell P, Q, S or conjugation apart"*. The typed operator makes the conjugation explicit, so the sign cannot be lost by using the wrong multiplication.

## 3. The refusals are part of the operator

An operator that invented an answer would break D7 and would be worse than no operator. So:

| asked for | answer |
|---|---|
| `magnitude(1 + j)` | **refused** — `|z|² = 2`, and `sqrt(2)` is not rational |
| `quarter_turn_phase(1 + j)` | **refused** — the phase is not a whole number of quarter turns |
| `rational_power(1 + j, 1, 2)` | **refused** — no Gaussian rational square root |
| `dot([1 + j], [1])` | **refused** — a complex vector has no real dot product; use `inner_product` |
| `cross([1, 0], [0, 1])` | **refused** — the product is defined on two 3-vectors |
| `power(1 + j, 1/2)` | **refused** — an integer exponent is required; use `rational_power` |

And the exact ones that do pass: `magnitude(3 + 4j) = 5`, `rational_power(3 + 4j, 1, 2) = 2 + j`, `power(1 + j, 4) = -4`, `power(1 + j, -1) = 1/2 - j/2`.

## 4. The checks

`operator_checks()` returns 17 named checks, each a definition held against the operator:

- conjugation, and conjugation twice;
- the exact magnitude, and an irrational one refused;
- the quarter-turn phase on all four axes, and off the axes refused;
- `(1 + j)² = 2j`, `(1 + j)⁴ = -4`, `(1 + j)⁻¹ = 1/2 - j/2`;
- `sqrt(3 + 4j) = 2 + j`, and `sqrt(1 + j)` refused;
- `dot` refused on a complex vector, and `inner_product` conjugating;
- `cross(e₁, e₂) = e₃`, and a matrix-vector contraction;
- `S = V·conj(I) = -j`, `V·I = +j`, the reactive sign, and zero active power.

All 17 hold. `tests/test_operators.py` holds 21 tests over the same ground, including the rule that the two products differ for every purely reactive current tried.

## 5. What is left

- **Lean.** The operators are Python only. A Lean file for them is not written, so the item's Lean stages are untouched by this part.
- **Frame or orientation assumptions.** The item's list names them; this round does not supply a frame object. A dot product and a cross product already carry the right-hand rule, which is the assumption that most often goes missing, but an explicit frame is left for the part that needs it.
- **Absorption.** The module is in the package and tested. It is not absorbed through the intake gates; the record carries the measurement and the part stays open until the gates move it.
