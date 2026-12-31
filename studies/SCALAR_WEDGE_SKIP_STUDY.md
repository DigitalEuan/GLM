# Scalar wedge wheel — skip zero-projected candidates: measured result

## Tier 0 — the coarse read

**Question.** When the exact scalar-plus-sparse-cyclic-wedge wheel skips zero-projected candidates before ranking, do the 13 refused physics rows become scored, and does the filtered wheel meet the original 27-of-35 gain bar without changing any non-physics row?

**Verdict.** Measured miss on the gain bar. Skipping zero-projected candidates resolves 8 of the 13 physics rows and leaves 5 physics refusals caused by nonzero zero-denominator candidates. It changes no chemistry or lexicon row. Skip-wheel answers 17 of 35 items, below the inherited 27-of-35 bar and below nearest at 26. Marks F1-F6 and F8 are met; F7 is missed.

**Deciding figure.** 17 of 35 items for skip-wheel (chemistry 4/12, lexicon 5/10, physics 8/13 with 5 refusals and 0 wrong), against current wheel 9 of 35, nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; all 13 physics rows skip 149 zero-projected candidates each (1,937 in total); 0 zero-caused refusals remain and 5 physics rows still refuse for a nonzero zero denominator; all checks A1-A7 pass; 0 float sites; 7 of 8 marks F1-F6 and F8 met, F7 missed.

**Recomputed by.** `glm_universal.runtime.scalar_wedge_skip_report.scalar_wedge_skip_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 31 December 2026 (pre-registration before any skip filter or filtered ranking code, committed as bd421098). Last altered 31 December 2026 (Phase 557: skip filter, report and tests implemented; result measured and F7 missed).*

## 1. What this study pre-registers and what followed

This study was pre-registered (D13) for one follow-up to the measured miss in [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), committed as `bd421098` before any skip filter code existed. That parent study remains a measured miss: the wheel answers 9 of 35 analogy items, with 13 physics rows refused and W7 missed. It is not edited, re-run or re-scored here.

The follow-up tests one declared change in candidate treatment only. It asks whether the wheel ranking should skip candidates whose projected vector is exactly zero instead of refusing every physics row that contains one. It does not change the scalar, the sparse wedge, the shifts `S0 = {1, 2, 4, 8}`, the 96 components, the readout `Q_S` or the tie rule.

The wheel is exact (D7). Every score and every filter test uses an integer or a `Fraction`, with no float on the path. The existing wheel is [scalar_wedge.py](../src/glm_universal/wheels/scalar_wedge.py) and the existing report is [scalar_wedge_report.py](../src/glm_universal/runtime/scalar_wedge_report.py). The new filter is [scalar_wedge_skip.py](../src/glm_universal/wheels/scalar_wedge_skip.py) and its report is [scalar_wedge_skip_report.py](../src/glm_universal/runtime/scalar_wedge_skip_report.py). The comparison uses the same 35 analogy items and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md). Each declared constant keeps one definition (D21).

No new intake material is needed; the supplied paper of the parent study remains at `cliffordnet_2601_06793` under the intake gate (D22).

## 2. Declared candidate filter and ranking

Let `D = 24`, and let `q` and `x` be the exact projected vectors in `Q^24` for one declared analogy item and one candidate. A candidate `x` is **zero-projected** when every projected coordinate is exactly zero:

```text
x_0 = x_1 = ... = x_23 = 0
```

For the candidate pool `C` of an item, define the filtered pool:

```text
C_skip = ((name, x) in C : not (x_i == 0 for all i = 0, ..., 23))
```

The **skip-wheel** selector then does exactly this:

1. If `C_skip` is empty, refuse the row.
2. Otherwise, score every candidate in `C_skip` by the unchanged exact readout:

```text
Q_S(q, x) = sign(s(q, x)) * s(q, x)^2 / (s(q, x)^2 + N_S(q, x))
```

3. Rank by decreasing `Q_S`, with ties broken by label.
4. If any nonzero candidate in `C_skip` has denominator zero, the row still refuses, exactly as the current wheel does for a zero denominator. Only zero-projected candidates are skipped.

A skipped candidate is excluded before scoring. It is not given a low score, a zero score or a tie. No coefficient, shift, component or readout term is changed. The wheel still returns the full 96-component signature.

## 3. Controls

1. **Zero-filter controls.** All pass on the declared exact synthetic pools: the mixed zero/nonzero pool gives the same ranking and winner as the nonzero-only pool, the all-zero pool refuses, no zero-projected candidate is selected, and the nonzero pair `q = e_0`, `x = e_6` still refuses because `s(q, x) = 0` and `N_S(q, x) = 0` with both outputs exact. The tie-by-label control passes.
2. **Preservation of the current result.** The parent study is not altered: `SCALAR_WEDGE_STUDY` keeps its recorded 9 of 35, 13 refusals and W7 missed. The 22 chemistry and lexicon rows keep the current wheel outcome exactly, with 0 mismatches. The existing wheel and report have no answer-path caller.
3. **Unchanged wheel checks.** Checks A1 to A7 keep their recorded pass on the unchanged wheel. The exactness scan on the existing wheel and report and the new filter and report finds 0 float sites and 0 certain float divisions.
4. **Baselines on the same 35 items.** Current wheel, nearest, scalar-only and chance are re-measured on the same 35 items and the same candidate pools: wheel 9 of 35 with 13 refusals, nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35.
5. **Giant-decoy control.** The planted giant-decoy probe has 0 zero-projected candidates. The skip-wheel selector keeps the semantic direction on 8 of 8 probes and captures 0 of 8 giant decoys, with 0 refusals.
6. **Order control.** The fixed deterministic permutation of the candidate list leaves the skip-wheel winner or refusal unchanged on all 35 items, with 0 changes. Ties remain by label.

## 4. Comparison on the same 35 analogy items

The comparison uses the same 35 items across chemistry (12), lexicon (10) and physics (13), with the same full-carrier analogy target, the same default domain subspaces and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md). The expected candidate stays excluded from its pool.

Five selectors run on the same items:

* **skip-wheel**: the declared filter above, then unchanged `Q_S`;
* **wheel**: the current exact `Q_S` ranking without the filter;
* **nearest**: the shipped `metric.nearest` selector;
* **scalar-only**: the exact scalar score `s(q, x)` with label tie-break;
* **chance**: the fixed cyclic label-position picker of the parent study.

For each selector the report gives the count correct, refused and wrong by domain and in total. A selected candidate other than the expected one is counted wrong, not hidden as a refusal. For every physics row the report also gives the number of zero-projected candidates skipped, the filtered pool size and the outcome or the named refusal reason.

The inherited bar is unchanged:

* a **gain** is claimed only when the skip-wheel selector answers at least 27 of 35 correctly and its count is strictly higher than both re-measured nearest and scalar-only controls;
* a result at 26 of 35 is a **tie** and is not claimed as a gain;
* a result below 26 is a **miss**.

The result also reports whether all 13 physics rows stopped refusing because of a zero-projected candidate. Resolving those refusals is not itself a claim of a gain. No result was run before this pre-registration was committed.

**Measured result.** The skip-wheel selector is a **miss** on the inherited bar. It answers 17 of 35 items and does not meet the bar of 27; F7 is missed. All 13 physics rows skip 149 zero-projected candidates each (1,937 in total), and all 13 have a non-empty filtered pool. Eight physics rows now answer correctly, and 5 physics rows still refuse because a nonzero candidate has a zero denominator under the unchanged readout. No physics row refuses solely because of a zero-projected candidate. The 22 chemistry and lexicon rows keep the current wheel outcome exactly.

| selector | chemistry correct/refused/wrong (12) | lexicon correct/refused/wrong (10) | physics correct/refused/wrong (13) | total correct/refused/wrong (35) |
|---|---|---|---|---|
| skip-wheel | 4/0/8 | 5/0/5 | 8/5/0 | 17/5/13 |
| wheel | 4/0/8 | 5/0/5 | 0/13/0 | 9/13/13 |
| nearest | 9/0/3 | 5/0/5 | 12/0/1 | 26/0/9 |
| scalar-only | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |
| chance | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |

**Verdict.** Measured miss on the gain bar. Skipping zero-projected candidates resolves 8 of the 13 physics rows and leaves 5 physics refusals caused by nonzero zero-denominator candidates. It changes no chemistry or lexicon row. Skip-wheel answers 17 of 35 items, below the inherited 27-of-35 bar and below nearest at 26. Marks F1-F6 and F8 are met; F7 is missed.

**Deciding figure.** 17 of 35 items for skip-wheel (chemistry 4/12, lexicon 5/10, physics 8/13 with 5 refusals and 0 wrong), against current wheel 9 of 35, nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; all 13 physics rows skip 149 zero-projected candidates each (1,937 in total); 0 zero-caused refusals remain and 5 physics rows still refuse for a nonzero zero denominator; all checks A1-A7 pass; 0 float sites; 7 of 8 marks F1-F6 and F8 met, F7 missed.

## 5. Marks declared before code

None of these marks was marked met before measurement. The measured result is 7 of 8 marks met: F1-F6 and F8 hold, F7 is missed.

| mark | what must hold | met when | result |
|---|---|---|---|
| F1 | pre-registration before code | this document and its manifest are committed before any skip filter or filtered ranking code exists, and the parent `SCALAR_WEDGE_STUDY` miss is unchanged | met: commit bd421098 precedes the filter; parent stays 9 of 35 with 13 refusals and W7 missed |
| F2 | exact skip rule | only candidates whose projected 24-vector is exactly zero are skipped; nonzero candidates keep `Q_S`; ties are by label; an empty filtered pool refuses; a nonzero zero-denominator candidate still refuses; the path is exact | met: exact filter rule and tie check pass; empty pool and `e_0`/`e_6` zero-denominator refusal pass; 0 float sites |
| F3 | filter controls | the mixed, all-zero and nonzero zero-denominator controls pass; no zero-projected candidate is selected; the mixed pool matches the nonzero-only ranking exactly | met: mixed ranking equals nonzero-only, all-zero refuses, zero never selected, nonzero zero-denominator still refuses |
| F4 | preservation | the 22 chemistry and lexicon rows keep the current wheel outcome exactly; checks A1 to A7 still pass; the giant-decoy control keeps at least 7 of 8 semantic and at most 1 of 8 giant; candidate order does not change a winner or refusal | met: 22 rows have 0 mismatches; A1-A7 pass; giant semantic 8 of 8 and giant capture 0 of 8; order 0 changes |
| F5 | physics refusal check | all 13 physics rows are reported with skipped-zero counts and pool sizes; none refuses solely because of a zero-projected candidate; each row either scores or names a nonzero refusal reason | met: 13 rows reported with 149 skipped each (1,937 total); 8 score, 5 name a nonzero zero-denominator refusal, 0 zero-caused refusals |
| F6 | comparison recorded | skip-wheel, wheel, nearest, scalar-only and chance are reported on all 35 items with correct, refused and wrong counts by domain and total, and a verdict of gain, tie or miss under the inherited bar | met: all five selectors reported on all 35 items; verdict miss |
| F7 | gain condition | skip-wheel answers at least 27 of 35 items and strictly beats both re-measured nearest and scalar-only controls | missed: skip-wheel 17 of 35, below 27 and below nearest 26 |
| F8 | scope and record | the parent miss is unchanged; no answer path is wired; no reach or derive claim is made; no held check, stored retake or Lean verification claim runs; no float enters the filter or report | met: parent unchanged; cold filter and report; no reach/derive, held check, retake or Lean claim; 0 float sites |

## 6. What this study does not claim

* It does not claim a gain. F7 is missed, so skipping zero-projected candidates is not adopted as a gain.
* It does not change the parent study, its recorded miss, its report or its stored result.
* It does not change the scalar, the sparse shifts, the 96 wedge components, the readout `Q_S`, the analogy items or the expected labels.
* It does not wire the wheel or the skip filter into any answer path. Both remain cold.
* It does not build a full Clifford algebra or use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim Lean verification. The Lean specification owed for the parent wheel is unchanged by this follow-up; no Lean toolchain is available here.
* It does not run a held check, a stored retake or a Lean build.

## 7. Files and status

* This study: `studies/SCALAR_WEDGE_SKIP_STUDY.md` and `studies/SCALAR_WEDGE_SKIP_STUDY.yaml`.
* Parent study, left unchanged: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Existing wheel, unchanged: `src/glm_universal/wheels/scalar_wedge.py`.
* Existing report, unchanged: `src/glm_universal/runtime/scalar_wedge_report.py`.
* New exact skip filter: `src/glm_universal/wheels/scalar_wedge_skip.py`.
* New report and comparison: `src/glm_universal/runtime/scalar_wedge_skip_report.py`.
* Tests: `src/glm_universal/tests/test_scalar_wedge_skip.py` (4 tests pass).
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md).

Focused checks: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_scalar_wedge_skip.py -q` (4 passed), `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
