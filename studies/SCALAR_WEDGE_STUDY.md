# Scalar plus sparse cyclic wedge wheel — pre-registered comparison and miss

## Tier 0 — the coarse read

**Question.** Can an exact scalar-plus-sparse-cyclic-wedge wheel on 24-dimensional carriers pass its antisymmetry and exactness checks, recover semantic rows on the giant-decoy probe, and beat or match the shipped nearest and scalar-only selectors on the same 35 analogy items under a bar declared before any wheel code exists?

**Verdict.** Measured miss. The exact scalar-plus-sparse-cyclic-wedge wheel passes checks A1-A7 and every geometry, invariance and giant-decoy control, recovering the semantic direction on 8 of 8 planted probes and capturing 0 of 8 giant decoys, but it answers 9 of 35 analogy items with 13 refusals and 13 wrong non-refused rows, below the declared gain bar of 27 of 35. Nearest re-measures at 26 of 35, scalar-only at 0 of 35 and chance at 0 of 35. Marks W1-W6 and W8 are met; W7 is missed.

**Deciding figure.** 9 of 35 analogy items for the wheel (chemistry 4/12, lexicon 5/10, physics 0/13 with all 13 physics rows refused and 0 wrong; 13 refusals and 13 wrong in total), against nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; all checks A1-A7 pass; giant decoy semantic 8 of 8 and giant capture 0 of 8; 0 float sites and 0 certain float divisions; 7 of 8 marks W1-W6 and W8 met, W7 missed.

**Recomputed by.** `glm_universal.runtime.scalar_wedge_report.scalar_wedge_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 31 December 2026 (pre-registration before wheel code, committed as e2fb4b21). Last altered 31 December 2026 (Phase 555: wheel, report and tests implemented; result measured and W7 missed).*

## 1. What this study pre-registers and what followed

This study was pre-registered (D13) for one cold wheel on exact 24-dimensional carriers, before any wheel code existed. The pre-registration commit `e2fb4b21` precedes the wheel module, its report and its tests. It follows the geometric-product idea `uv = u·v + u∧v` described in arXiv:2601.06793. It does not change any answer path.

At pre-registration the supplied paper was not yet an intake item. It has since entered the intake ledger as `cliffordnet_2601_06793` at `triaged`, with offers, `glm_gain` and a passing `glm_use` of the cold report recorded. The supplied PDF is stored byte-identical at `source_material/ToDo/2601.06793v1.pdf` (463,812 bytes, PDF 1.7, 6 pages) under D22. `SCALAR_WEDGE_STUDY` is a separate pre-registered wheel study, not the item's scaffolded study.

The scalar is the existing exact Griess inner product in [metric.py](../src/glm_universal/reasoning/metric.py). The existing Norton-Sakuma product in [product.py](../src/glm_universal/reasoning/product.py) is symmetric and is not this wheel. The comparison uses the existing 35 analogy items of [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md), the exact mixing scale of [REGISTER_MIX_STUDY.md](REGISTER_MIX_STUDY.md), and the scalar-only and nearest controls.

The wheel is exact (D7). Every scalar and every wedge component is an integer or a `Fraction`. No float enters the wheel or its report. Each declared constant has one definition (D21). The cold implementation is [scalar_wedge.py](../src/glm_universal/wheels/scalar_wedge.py) and its report is [scalar_wedge_report.py](../src/glm_universal/runtime/scalar_wedge_report.py).

## 2. Exact wheel definition

Let `D = 24` and let `u` and `v` be vectors in `Q^24`.

Declare the sparse shift set:

```text
S0 = {1, 2, 4, 8}
```

The scalar part is the Griess inner product:

```text
s(u, v) = <u, v> = (1/8) * sum_{i=0}^{23} u_i * v_i
```

For each shift `k` in `S0` and each index `i` from 0 to 23, define one sparse cyclic wedge component:

```text
w[k, i](u, v) = u_i * v_{(i + k) mod 24} - u_{(i + k) mod 24} * v_i
```

The wheel returns:

1. the scalar `s(u, v)`;
2. the 96 components `w[k, i](u, v)`, in fixed order: `k` ascending, then `i` ascending;
3. the exact sparse wedge norm `N_S(u, v) = sum_{k in S0} sum_{i=0}^{23} w[k, i](u, v)^2`.

`S0` is fixed before any measurement. The primary path uses only these 96 components. It does not scan all 276 unordered coordinate pairs of the full wedge.

For the comparison only, declare one wheel readout:

```text
Q_S(q, x) = sign(s(q, x)) * s(q, x)^2 / (s(q, x)^2 + N_S(q, x))
```

Here `sign(t)` is `-1`, `0` or `+1` by the sign of the exact rational `t`. If the denominator is zero, the readout refuses. Ties are broken by label. No coefficient is tuned. The wheel itself still returns the full 96-component signature.

## 3. Antisymmetry and exactness checks

These checks were declared before code. They use exact rational vectors: the 24 standard basis vectors, the query-candidate pairs built from the 35 analogy items, and declared linear combinations of them.

| check | statement | pass condition |
|---|---|---|
| A1 | Scalar symmetry | `s(u, v) == s(v, u)` on every declared pair |
| A2 | Wedge antisymmetry | `w[k, i](u, v) == -w[k, i](v, u)` for every component, every declared pair and every `k` in `S0` |
| A3 | Alternating property | `w[k, i](u, u) == 0` for every component and every declared vector |
| A4 | Bilinearity | `w(u + u', v) == w(u, v) + w(u', v)`, `w(alpha * u, v) == alpha * w(u, v)` for rational `alpha`, and the same in the second argument |
| A5 | Parallel and orthogonal pairs | `w(u, 2u) == 0`; for `u = e_0` and `v = e_1`, `w[1, 0](u, v) == 1` and the other components at `k = 1` are zero |
| A6 | Cyclic rotation | rotating both arguments by the same cyclic coordinate shift leaves `s(u, v)` and `N_S(u, v)` unchanged exactly |
| A7 | Exactness | every output is an `int` or `Fraction`; the wheel and report have zero float sites and zero certain float divisions |

All seven pass on the implementation. A1 and A2 pass on every declared pair, A3 on every declared vector, A4 on the ten declared vectors and four declared rational scalars, A5 on the parallel and orthogonal pairs, A6 over every rotation, and A7 on every output and on the repository exactness scan. The wheel and its report have 0 float sites and 0 certain float divisions. A mismatch in A1 to A7 would fail the wheel; none is measured.

## 4. Controls

1. **Scalar-only control.** Rank candidates by `s(q, x)` with no wedge term, and break ties by label. This is the scalar-only selector. It ran on the same 35 items through the same harness and answered 0 of 35.
2. **Nearest control.** Use the shipped `metric.nearest` selector: least squared Griess distance, then label. It was re-measured on the same 35 items and answered 26 of 35: chemistry 9/12, lexicon 5/10, physics 12/13. [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md) records the same 26 of 35 for this selector; the old figure is context, not a new result.
3. **Chance baseline.** Pick a candidate at a fixed cyclic label position for each item. It answered 0 of 35 against the expected 1 of 35.
4. **Giant-decoy control.** Use the planted register of [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md): eight pairwise-orthogonal semantic directions at radii 1, 8, 64 and 512, plus four giant decoys at radius 1,000,000. The wheel recovers the semantic direction on 8 of 8 top-1 reads and captures 0 of 8 giant decoys, with 0 refusals. The scalar-only inner-product family in that study recovered 0 of 8 and captured a giant decoy on 8 of 8.
5. **Parallel, orthogonal and zero controls.** For every declared nonzero `u`, `w(u, 2u) = 0` and `s(u, u) != 0`. For `e_0` and `e_1`, `s(e_0, e_1) = 0` and `w[1, 0](e_0, e_1) = 1` with the other `k = 1` components zero. The zero vector is refused by the readout, not scored. All pass.
6. **Invariance controls.** A positive rational scaling (`5/3`) of either argument leaves `Q_S` unchanged exactly on all declared pairs. A cyclic coordinate rotation of both arguments leaves `s` and `N_S` unchanged exactly. A reversal of the candidate list leaves the winner unchanged for nearest, scalar-only and wheel. All pass.
7. **Order control.** Candidate order is shuffled by a fixed deterministic permutation (odd then even positions in label order). No winner changes for nearest, scalar-only or wheel. The control passes.

## 5. Comparison on the same 35 analogy items

The comparison uses the same construction as [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md): 35 items across chemistry (12), lexicon (10) and physics (13); target `D* = C + (B - A)` over full carriers, projected onto the session's default subspace for the domain; `A`, `B` and `C` excluded from the candidate pool.

Only the retrieval scoring changes. Three selectors ran on the same items and the same candidate pools:

* **nearest**: the shipped `metric.nearest` selector;
* **scalar-only**: the exact inner-product score `s(q, x)`, with label tie-break;
* **wheel**: the exact readout `Q_S(q, x)` above, with label tie-break.

For each selector the report gives the count correct, the count refused and the count of wrong non-refused rows, by domain and in total. A selected candidate other than the expected one is counted wrong, not hidden as a refusal.

The declared bar was:

* a **gain** is claimed only when the wheel answers at least 27 of 35 correctly and its count is strictly higher than both re-measured controls;
* a result at 26 of 35 is a **tie** with the old nearest figure and is not claimed as a gain;
* a result below 26 is a **miss**, and the study records it as a negative result.

No result was run before this pre-registration was committed.

**Measured result.** The wheel is a **miss**. It answers 9 of 35 and does not meet the bar of 27; W7 is missed. All 13 physics rows are refused because their `physics.dimension` candidate pools include zero-projected carriers and `Q_S` refuses a zero denominator; the 22 scored rows are 9 correct and 13 wrong. This refusal matches the cosine-family refusal on the same 13 physics items in [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md).

| selector | chemistry correct/refused/wrong (12) | lexicon correct/refused/wrong (10) | physics correct/refused/wrong (13) | total correct/refused/wrong (35) |
|---|---|---|---|---|
| nearest | 9/0/3 | 5/0/5 | 12/0/1 | 26/0/9 |
| scalar-only | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |
| wheel | 4/0/8 | 5/0/5 | 0/13/0 | 9/13/13 |
| chance | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |

**Verdict.** Measured miss. The exact scalar-plus-sparse-cyclic-wedge wheel passes checks A1-A7 and every geometry, invariance and giant-decoy control, recovering the semantic direction on 8 of 8 planted probes and capturing 0 of 8 giant decoys, but it answers 9 of 35 analogy items with 13 refusals and 13 wrong non-refused rows, below the declared gain bar of 27 of 35. Nearest re-measures at 26 of 35, scalar-only at 0 of 35 and chance at 0 of 35. Marks W1-W6 and W8 are met; W7 is missed.

**Deciding figure.** 9 of 35 analogy items for the wheel (chemistry 4/12, lexicon 5/10, physics 0/13 with all 13 physics rows refused and 0 wrong; 13 refusals and 13 wrong in total), against nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; all checks A1-A7 pass; giant decoy semantic 8 of 8 and giant capture 0 of 8; 0 float sites and 0 certain float divisions; 7 of 8 marks W1-W6 and W8 met, W7 missed.

## 6. Marks declared before code

None of these marks was marked met before measurement. The measured result is 7 of 8 marks met: W1-W6 and W8 hold, W7 is missed.

| mark | what must hold | met when | result |
|---|---|---|---|
| W1 | pre-registration before code | this document and its manifest are committed before any wheel module exists, and the baseline controls are recorded on the same 35 items | met: commit e2fb4b21 precedes the wheel; baselines re-measured on all 35 items |
| W2 | exact sparse wheel | `S0 = {1, 2, 4, 8}` is declared once; the wheel returns `s`, 96 wedge components and `N_S`; all outputs are exact rationals and the float-site check is clean | met: 96 components, exact outputs, 0 float sites, 0 certain float divisions |
| W3 | antisymmetry and bilinearity | checks A1 to A4 pass on every declared pair, component and rational combination | met: A1-A4 all pass |
| W4 | geometry and invariance controls | checks A5 to A7 and the parallel, orthogonal, zero, scaling, rotation and order controls pass with zero mismatches | met: A5-A7 and all controls pass |
| W5 | sparse structure | the primary path has exactly 96 wedge components and uses only shifts in `S0`; it does not scan the 276 full pairs | met: shifts 1, 2, 4, 8; 96 components against 276 full pairs |
| W6 | baselines and giant decoy | scalar-only, nearest and chance are re-measured on the same 35 items; the wheel recovers at least 7 of 8 semantic directions and captures at most 1 of 8 giant decoys | met: baselines 26, 0 and 0 of 35; giant semantic 8 of 8, giant capture 0 of 8 |
| W7 | comparison gain | wheel answers at least 27 of 35 items and strictly beats both re-measured scalar-only and nearest controls | missed: wheel 9 of 35, below 27 and below nearest 26 |
| W8 | record and scope | the result is reported as gain, tie or miss with all counts; no reach/derive claim is made without a separate measurement; no held check, stored retake or Lean claim runs | met: miss recorded with all counts; no reach/derive or Lean claim; no held check or retake |

## 7. What this study does not claim

* It does not wire the wheel into any answer path. The wheel is cold; the gain is missed and no reach or derive improvement is claimed.
* It does not build a full Clifford algebra. It tests one exact scalar form plus one sparse cyclic wedge signature on 24-dimensional carriers.
* It does not use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim a reach or derive gain. Because W7 is missed, the declared follow-up of measuring reach and derive does not apply; a revised readout or candidate treatment is a separate question.
* It does not claim Lean verification. A Lean specification is owed because the wheel was built, and no Lean toolchain is available here; no Lean file was written or built.
* It does not bypass the intake gate (D22) for the supplied paper.
* It does not run a held check, a stored retake or a Lean build.

## 8. Files and status

* This study: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Cold wheel: `src/glm_universal/wheels/scalar_wedge.py`.
* Report and comparison: `src/glm_universal/runtime/scalar_wedge_report.py`.
* Tests: `src/glm_universal/tests/test_scalar_wedge.py` (5 tests pass).
* Intake item: `cliffordnet_2601_06793` with `source_material/ToDo/2601.06793v1.pdf`, at `triaged` with `glm_gain` and a passing `glm_use` recorded.
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing symmetric product, not this wheel: `src/glm_universal/reasoning/product.py`.
* Existing exact mix scale: `src/glm_universal/reasoning/register_mix.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md), [ATTENTION_SIMULATOR_STUDY.md](ATTENTION_SIMULATOR_STUDY.md), [REGISTER_MIX_STUDY.md](REGISTER_MIX_STUDY.md).

Focused checks: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_scalar_wedge.py -q` (5 passed), `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_wiring_round.py -k availability -q`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
