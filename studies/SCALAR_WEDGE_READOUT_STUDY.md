# Scalar wedge wheel — zero-score rule for zero-denominator candidates (pre-registration)

## Tier 0 — the coarse read

**Question.** When the exact scalar-plus-sparse-cyclic-wedge wheel skips zero-projected candidates and gives score 0 to a nonzero candidate whose `Q_S` denominator is zero, do the 5 remaining refused physics rows answer, and does the new selector meet the inherited 27-of-35 gain bar without changing the parent or skip-zero records?

**Verdict.** Not measured. This document pre-registers a follow-up to `SCALAR_WEDGE_SKIP_STUDY`; no readout code, new ranking or new score exists yet, and the parent and skip-zero records are unchanged.

**Deciding figure.** Pre-registered follow-up: skip zero-projected candidates as in `SCALAR_WEDGE_SKIP_STUDY`, then give exact score 0 to a nonzero candidate whose denominator `s^2 + N_S` is zero; all 5 physics rows that skip-wheel refused must now answer; the 22 non-physics rows and the 8 physics rows already answered by skip-wheel must keep their exact skip-wheel outcome; the inherited bar stays 27 of 35 for a gain, 26 for a tie and below 26 for a miss.

**Recomputed by.** — (pre-registration; nothing to recompute yet)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 31 December 2026 (pre-registration before any readout, filter combination, report or result code).*

## 1. What this study pre-registers

This study is pre-registered (D13) for one follow-up to the measured miss in [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md). That study skipped zero-projected candidates and raised the wheel from 9 of 35 to 17 of 35. It resolved 8 of the 13 physics rows and left 5 physics rows refused because a nonzero candidate has both `s(q, x) = 0` and `N_S(q, x) = 0`, so the readout denominator is zero.

This study tests one declared change in the readout only. It gives exact score 0 to a nonzero candidate whose denominator is zero. It does not change the scalar, the sparse wedge, the shifts `S0 = {1, 2, 4, 8}`, the 96 components, the zero-projected filter, the tie rule or the analogy items. The parent study [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and the skip-zero study remain measured records. Neither is edited, re-run or re-scored here.

The wheel is exact (D7). Every score and every filter test uses an integer or a `Fraction`, with no float on the path. The existing wheel is [scalar_wedge.py](../src/glm_universal/wheels/scalar_wedge.py), the existing report is [scalar_wedge_report.py](../src/glm_universal/runtime/scalar_wedge_report.py), the existing skip filter is [scalar_wedge_skip.py](../src/glm_universal/wheels/scalar_wedge_skip.py) and its report is [scalar_wedge_skip_report.py](../src/glm_universal/runtime/scalar_wedge_skip_report.py). The comparison uses the same 35 analogy items and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md). Each declared constant keeps one definition (D21).

No new intake material is needed; the supplied paper of the parent study remains at `cliffordnet_2601_06793` under the intake gate (D22).

## 2. Declared readout rule and ranking

Let `D = 24`, and let `q` and `x` be the exact projected vectors in `Q^24` for one declared analogy item and one candidate. Keep the declared skip filter from [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md). For the candidate pool `C` of an item:

```text
C_skip = ((name, x) in C : not (x_i == 0 for all i = 0, ..., 23))
```

For a nonzero candidate `x` in `C_skip`, compute the unchanged exact `s(q, x)` and `N_S(q, x)`. Let `denominator = s(q, x)^2 + N_S(q, x)`. Declare the readout `Q_R`:

```text
Q_R(q, x) = sign(s(q, x)) * s(q, x)^2 / (s(q, x)^2 + N_S(q, x))   if denominator != 0
Q_R(q, x) = 0                                                if denominator == 0
```

The **readout selector** does exactly this:

1. Form `C_skip` as declared above.
2. If `C_skip` is empty, refuse the row.
3. Otherwise, score every candidate in `C_skip` by `Q_R`.
4. Rank by decreasing `Q_R`, with ties broken by label.

This is a declared zero-score rule, not a computed limit. The formula is unchanged whenever the denominator is nonzero. When `s = 0` and `N_S > 0`, `Q_S` already returns 0. The rule extends that same value 0 to the case `s = 0` and `N_S = 0`. A nonzero zero-denominator candidate is scored 0 and does not refuse the row. A zero-projected candidate is still skipped and is not scored. Because ranking is by decreasing `Q_R`, a score-0 candidate ranks below any positive score and above any negative score; ties at 0 are broken by label. No coefficient, shift, component or other readout term is changed. The wheel still returns the full 96-component signature.

## 3. Controls

1. **Readout rule controls.** All must pass on the declared exact synthetic pools. For every tested pair with a nonzero denominator, `Q_R` equals `Q_S` exactly. For `q = e_0` and `x = e_6`, `s = 0`, `N_S = 0`, `Q_S` refuses and `Q_R = 0` exactly. In a pool with `2 * e_0` (score 1), `e_6` (score 0) and `-2 * e_0` (score -1), the ranking is the positive candidate, then the zero-score candidate, then the negative candidate. In an all-zero-denominator pool, both candidates score 0 and the label tie-break picks the first label. A pool whose candidates are all zero-projected still refuses, and an empty pool still refuses. No zero-projected candidate is selected. All outputs are exact.
2. **Preservation of the recorded studies.** The parent `SCALAR_WEDGE_STUDY` remains 9 of 35 with 13 refusals, 13 wrong and W7 missed. `SCALAR_WEDGE_SKIP_STUDY` remains 17 of 35 (chemistry 4/12, lexicon 5/10, physics 8/13 with 5 refusals and 0 wrong), with 149 zero-projected candidates skipped in each of 13 physics rows (1,937 in total), marks F1-F6 and F8 met and F7 missed. Neither study document, manifest, wheel, filter nor report is edited. The 22 chemistry and lexicon rows keep their exact skip-wheel outcome. The 8 physics rows that skip-wheel answered keep their exact skip-wheel outcome. Those 30 rows must show 0 outcome mismatches.
3. **Unchanged wheel checks.** Checks A1 to A7 keep their recorded pass on the unchanged wheel. The exactness scan on the wheel, its report, the skip filter, its report and the new readout modules finds 0 float sites and 0 certain float divisions.
4. **Baselines on the same 35 items.** Current wheel, skip-wheel, nearest, scalar-only and chance are re-measured on the same 35 items and the same candidate pools. The recorded values are wheel 9 of 35 with 13 refusals, skip-wheel 17 of 35 with 5 refusals, nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35.
5. **Giant-decoy control.** On the planted giant-decoy probe, the readout selector keeps the semantic direction on at least 7 of 8 probes and captures at most 1 of 8 giant decoys, with 0 refusals. The report gives the count of zero-projected and zero-denominator candidates in the probe.
6. **Order control.** A fixed deterministic permutation of the candidate list (odd then even positions in label order) leaves the readout selector winner or refusal unchanged on all 35 items, with 0 changes. Ties remain by label.

## 4. Comparison on the same 35 analogy items

The comparison uses the same 35 items across chemistry (12), lexicon (10) and physics (13), with the same full-carrier analogy target, the same default domain subspaces and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md). The expected candidate stays excluded from its pool.

Six selectors run on the same items:

* **readout**: the zero-projected filter and the declared `Q_R` rule above;
* **skip-wheel**: the zero-projected filter and the unchanged `Q_S` ranking from `SCALAR_WEDGE_SKIP_STUDY`;
* **wheel**: the current exact `Q_S` ranking without the filter;
* **nearest**: the shipped `metric.nearest` selector;
* **scalar-only**: the exact scalar score `s(q, x)` with label tie-break;
* **chance**: the fixed cyclic label-position picker of the parent study.

For each selector the report gives the count correct, refused and wrong by domain and in total. A selected candidate other than the expected one is counted wrong, not hidden as a refusal. For every physics row the report also gives the number of zero-projected candidates skipped, the number of nonzero zero-denominator candidates scored 0, the pool size, the filtered pool size and the outcome or the named refusal reason. All 5 physics rows that skip-wheel refused must now answer, with 0 readout refusals in physics.

The inherited bar is unchanged:

* a **gain** is claimed only when the readout selector answers at least 27 of 35 correctly and its count is strictly higher than both re-measured nearest and scalar-only controls;
* a result at 26 of 35 is a **tie** and is not claimed as a gain;
* a result below 26 is a **miss**.

The result also reports whether all 5 remaining physics refusals became answered rows. Answering those rows is not itself a claim of a gain. No result is run before this pre-registration is committed.

## 5. Marks declared before code

None of these marks is marked met before measurement. The manifest records them as declared with empty met and missed lists.

| mark | what must hold | met when |
|---|---|---|
| R1 | pre-registration before code | this document and its manifest are committed before any readout, combined filter-readout, report or result code exists, and the parent and skip-zero records are unchanged |
| R2 | exact readout rule | `Q_R` equals `Q_S` for a nonzero denominator; a nonzero zero-denominator candidate gets exact 0; zero-projected candidates are still skipped; an empty filtered pool refuses; ties are by label; all outputs are exact and the path has 0 float sites |
| R3 | rule controls | the declared synthetic controls pass: `e_0`/`e_6` scores 0; `Q_S` refuses it; the positive/zero/negative pool ranks in that order; an all-zero-denominator pool chooses by label; all-zero-projected and empty pools refuse; no zero-projected candidate is selected |
| R4 | preservation | the parent and skip-zero records are unchanged; the 22 non-physics rows and 8 already-answered physics rows have 0 outcome mismatches against skip-wheel; checks A1 to A7 pass; giant-decoy semantic at least 7 of 8 and giant at most 1 of 8; candidate order has 0 changes |
| R5 | remaining physics refusals resolved | all 5 physics rows refused by skip-wheel are reported with zero-denominator counts and now answer; all 13 physics rows are reported; 0 physics rows refuse under the readout selector |
| R6 | comparison recorded | readout, skip-wheel, wheel, nearest, scalar-only and chance are reported on all 35 items with correct, refused and wrong counts by domain and total, and a verdict of gain, tie or miss under the inherited bar |
| R7 | gain condition | the readout selector answers at least 27 of 35 items and strictly beats both re-measured nearest and scalar-only controls |
| R8 | scope and record | the parent and skip-zero miss records are unchanged; no answer path is wired; no reach or derive claim is made; no held check, stored retake or Lean verification claim runs; no float enters the readout or report |

## 6. What this study does not claim

* It does not claim a gain or any measured result. No result is run before pre-registration.
* It does not change the parent study, the skip-zero study, their recorded misses, their reports, their manifests or their stored results.
* It does not change the scalar, the sparse shifts, the 96 wedge components, the zero-projected filter, the analogy items or the expected labels.
* It does not wire the wheel, the skip filter or the readout selector into any answer path. All remain cold.
* It does not build a full Clifford algebra or use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim Lean verification. The Lean specification owed for the parent wheel is unchanged; no Lean toolchain is available here.
* It does not run a held check, a stored retake or a Lean build.

## 7. Files and status

* This study: `studies/SCALAR_WEDGE_READOUT_STUDY.md` and `studies/SCALAR_WEDGE_READOUT_STUDY.yaml`.
* Parent study, left unchanged: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Skip-zero study, left unchanged: `studies/SCALAR_WEDGE_SKIP_STUDY.md` and `studies/SCALAR_WEDGE_SKIP_STUDY.yaml`.
* Existing wheel and report, unchanged: `src/glm_universal/wheels/scalar_wedge.py` and `src/glm_universal/runtime/scalar_wedge_report.py`.
* Existing skip filter and report, unchanged: `src/glm_universal/wheels/scalar_wedge_skip.py` and `src/glm_universal/runtime/scalar_wedge_skip_report.py`.
* Planned new readout, report and test, to be written only after this pre-registration is committed: `src/glm_universal/wheels/scalar_wedge_readout.py`, `src/glm_universal/runtime/scalar_wedge_readout_report.py` and `src/glm_universal/tests/test_scalar_wedge_readout.py`.
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md), [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md).

No new code module or measurement exists at pre-registration. No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
