# Scalar plus sparse cyclic wedge wheel — pre-registration

## Tier 0 — the coarse read

**Question.** Can an exact scalar-plus-sparse-cyclic-wedge wheel on 24-dimensional carriers pass its antisymmetry and exactness checks, recover semantic rows on the giant-decoy probe, and beat or match the shipped nearest and scalar-only selectors on the same 35 analogy items under a bar declared before any wheel code exists?

**Verdict.** Not measured. This document is the pre-registration of the wheel and its comparison; no wheel module, antisymmetry result, analogy score or reach/derive claim exists yet.

**Deciding figure.** Pre-registered bar: shifts `S0 = {1, 2, 4, 8}` with 96 exact wedge components per pair; all antisymmetry and exactness checks pass; giant decoy captured on at most 1 of 8 probes and semantic direction recovered on at least 7 of 8; wheel answers at least 27 of 35 analogy items to claim a gain over nearest, with scalar-only and nearest re-measured on the same 35 items.

**Recomputed by.** — (pre-registration; nothing to recompute yet)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 31 December 2026 (pre-registration before wheel code; no wheel module, result or Lean file exists yet).*

## 1. What this study pre-registers

This is a pre-registration (D13) for one cold wheel on exact 24-dimensional carriers. It follows the geometric-product idea `uv = u·v + u∧v` described in arXiv:2601.06793. It does not implement the wheel and does not change any answer path.

The supplied paper is not yet an intake item. Under D22 it must enter through the intake ledger before wheel code is added.

The scalar is the existing exact Griess inner product in [metric.py](../src/glm_universal/reasoning/metric.py). The existing Norton-Sakuma product in [product.py](../src/glm_universal/reasoning/product.py) is symmetric and is not this wheel. The comparison uses the existing 35 analogy items of [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md), the exact mixing scale of [REGISTER_MIX_STUDY.md](REGISTER_MIX_STUDY.md), and the scalar-only and nearest controls.

The wheel is exact (D7). Every scalar and every wedge component is an integer or a `Fraction`. No float enters the wheel or its report. Each declared constant has one definition (D21).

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

These checks are declared before code. They use exact rational vectors: the 24 standard basis vectors, the query-candidate pairs built from the 35 analogy items, and declared linear combinations of them.

| check | statement | pass condition |
|---|---|---|
| A1 | Scalar symmetry | `s(u, v) == s(v, u)` on every declared pair |
| A2 | Wedge antisymmetry | `w[k, i](u, v) == -w[k, i](v, u)` for every component, every declared pair and every `k` in `S0` |
| A3 | Alternating property | `w[k, i](u, u) == 0` for every component and every declared vector |
| A4 | Bilinearity | `w(u + u', v) == w(u, v) + w(u', v)`, `w(alpha * u, v) == alpha * w(u, v)` for rational `alpha`, and the same in the second argument |
| A5 | Parallel and orthogonal pairs | `w(u, 2u) == 0`; for `u = e_0` and `v = e_1`, `w[1, 0](u, v) == 1` and the other components at `k = 1` are zero |
| A6 | Cyclic rotation | rotating both arguments by the same cyclic coordinate shift leaves `s(u, v)` and `N_S(u, v)` unchanged exactly |
| A7 | Exactness | every output is an `int` or `Fraction`; the wheel and report have zero float sites and zero certain float divisions |

A mismatch in A1 to A7 fails the wheel. The exactness instrument is the repository's own exactness check, not a reading by eye.

## 4. Controls

1. **Scalar-only control.** Rank candidates by `s(q, x)` with no wedge term, and break ties by label. This is the scalar-only selector. It must run on the same 35 items through the same harness.
2. **Nearest control.** Use the shipped `metric.nearest` selector: least squared Griess distance, then label. Re-measure it on the same 35 items. [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md) records 26 of 35 for this selector; the old figure is context, not a new result.
3. **Chance baseline.** Pick a candidate at a fixed cyclic label position for each item. Report its count against the expected 1 of 35.
4. **Giant-decoy control.** Use the planted register of [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md): eight pairwise-orthogonal semantic directions at radii 1, 8, 64 and 512, plus four giant decoys at radius 1,000,000. The wheel must recover the semantic direction on at least 7 of 8 top-1 reads and capture a giant decoy on at most 1 of 8. The scalar-only inner-product family in that study recovered 0 of 8 and captured a giant decoy on 8 of 8.
5. **Parallel, orthogonal and zero controls.** For nonzero `u`, `w(u, 2u) = 0` and `s(u, u) != 0`. For `e_0` and `e_1`, `s(e_0, e_1) = 0` and the declared `k = 1` component is nonzero. A zero vector is refused by the selection readout, not scored.
6. **Invariance controls.** A positive rational scaling of one argument leaves `Q_S` unchanged exactly. A cyclic coordinate rotation of both arguments leaves `s` and `N_S` unchanged exactly. A permutation of the candidate list leaves the winner unchanged because ties use the label.
7. **Order control.** Candidate order is shuffled by a fixed deterministic permutation. No winner may change.

## 5. Comparison on the same 35 analogy items

The comparison uses the same construction as [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md): 35 items across chemistry (12), lexicon (10) and physics (13); target `D* = C + (B - A)` over full carriers, projected onto the session's default subspace for the domain; `A`, `B` and `C` excluded from the candidate pool.

Only the retrieval scoring changes. Three selectors run on the same items and the same candidate pools:

* **nearest**: the shipped `metric.nearest` selector;
* **scalar-only**: the exact inner-product score `s(q, x)`, with label tie-break;
* **wheel**: the exact readout `Q_S(q, x)` above, with label tie-break.

For each selector the report gives the count correct, the count refused and the count of wrong non-refused rows, by domain and in total. A selected candidate other than the expected one is counted wrong, not hidden as a refusal.

The declared bar is:

* a **gain** is claimed only when the wheel answers at least 27 of 35 correctly and its count is strictly higher than both re-measured controls;
* a result at 26 of 35 is a **tie** with the old nearest figure and is not claimed as a gain;
* a result below 26 is a **miss**, and the study records it as a negative result.

No result is run before this pre-registration is committed.

## 6. Marks declared before code

None of these marks is marked met before measurement.

| mark | what must hold | met when |
|---|---|---|
| W1 | pre-registration before code | this document and its manifest are committed before any wheel module exists, and the baseline controls are recorded on the same 35 items |
| W2 | exact sparse wheel | `S0 = {1, 2, 4, 8}` is declared once; the wheel returns `s`, 96 wedge components and `N_S`; all outputs are exact rationals and the float-site check is clean |
| W3 | antisymmetry and bilinearity | checks A1 to A4 pass on every declared pair, component and rational combination |
| W4 | geometry and invariance controls | checks A5 to A7 and the parallel, orthogonal, zero, scaling, rotation and order controls pass with zero mismatches |
| W5 | sparse structure | the primary path has exactly 96 wedge components and uses only shifts in `S0`; it does not scan the 276 full pairs |
| W6 | baselines and giant decoy | scalar-only, nearest and chance are re-measured on the same 35 items; the wheel recovers at least 7 of 8 semantic directions and captures at most 1 of 8 giant decoys |
| W7 | comparison gain | wheel answers at least 27 of 35 items and strictly beats both re-measured scalar-only and nearest controls |
| W8 | record and scope | the result is reported as gain, tie or miss with all counts; no reach/derive claim is made without a separate measurement; no held check, stored retake or Lean claim runs |

## 7. What this study does not claim

* It does not implement the wheel. No wheel module, test, report or stored result exists at pre-registration.
* It does not build a full Clifford algebra. It tests one exact scalar form plus one sparse cyclic wedge signature on 24-dimensional carriers.
* It does not use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim a reach or derive gain. If W7 holds, the open follow-up is a separate measurement on the existing reach and derive probes.
* It does not claim Lean verification. A Lean specification is owed if the wheel is built, and no Lean toolchain is available here.
* It does not bypass the intake gate (D22) for the supplied paper.
* It does not run a held check, a stored retake or a Lean build.

## 8. Files and status

* This pre-registration: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing symmetric product, not this wheel: `src/glm_universal/reasoning/product.py`.
* Existing exact mix scale: `src/glm_universal/reasoning/register_mix.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md), [ATTENTION_SIMULATOR_STUDY.md](ATTENTION_SIMULATOR_STUDY.md), [REGISTER_MIX_STUDY.md](REGISTER_MIX_STUDY.md).

No wheel code, test file, Lean file or stored measurement is created by this draft.
