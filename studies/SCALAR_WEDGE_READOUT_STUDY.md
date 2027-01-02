# Scalar wedge wheel — zero-score rule for zero-denominator candidates: measured result

## Tier 0 — the coarse read

**Question.** When the exact scalar-plus-sparse-cyclic-wedge wheel skips zero-projected candidates and gives score 0 to a nonzero candidate whose `Q_S` denominator is zero, do the 5 remaining refused physics rows answer, and does the new selector meet the inherited 27-of-35 gain bar without changing the parent or skip-zero records?

**Verdict.** Measured miss on the gain bar. The zero-score readout answers all 5 remaining physics rows that skip-wheel refused and leaves 0 readout refusals. The readout selector answers 18 of 35 items, below the inherited 27-of-35 bar and below nearest at 26. It changes no chemistry or lexicon row and no already-answered physics row. Marks R1-R6 and R8 are met; R7 is missed.

**Deciding figure.** 18 of 35 items for readout (chemistry 4/12, lexicon 5/10, physics 9/13 with 0 refusals and 4 wrong), against skip-wheel 17 of 35 (5 refusals), current wheel 9 of 35 (13 refusals), nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; all 13 physics rows skip 149 zero-projected candidates each (1,937 in total) and score 71 nonzero zero-denominator candidates as 0; all 5 skip-wheel refusals now answer; 30 preserved rows have 0 mismatches; all checks A1-A7 pass; 0 float sites; 7 of 8 marks R1-R6 and R8 met, R7 missed.

**Recomputed by.** `glm_universal.runtime.scalar_wedge_readout_report.scalar_wedge_readout_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 31 December 2026 (pre-registration before any readout, filter combination, report or result code, committed as 3e8cdbc1). Last altered 1 January 2027 (review pass: simplified report, added post-hoc wrong-answer diagnostic; measurement and marks unchanged).*

## 1. What this study pre-registers and what followed

This study was pre-registered (D13) for one follow-up to the measured miss in [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md), committed as `3e8cdbc1` before any readout code existed. That skip-zero study skipped zero-projected candidates and raised the wheel from 9 of 35 to 17 of 35. It resolved 8 of the 13 physics rows and left 5 physics rows refused because a nonzero candidate has both `s(q, x) = 0` and `N_S(q, x) = 0`, so the readout denominator is zero. The parent study [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and the skip-zero study remain measured records. Neither is edited, re-run or re-scored here.

This study tests one declared change in the readout only. It gives exact score 0 to a nonzero candidate whose denominator is zero. It does not change the scalar, the sparse wedge, the shifts `S0 = {1, 2, 4, 8}`, the 96 components, the zero-projected filter, the tie rule or the analogy items.

The wheel is exact (D7). Every score and every filter test uses an integer or a `Fraction`, with no float on the path. The existing wheel is [scalar_wedge.py](../src/glm_universal/wheels/scalar_wedge.py), the existing report is [scalar_wedge_report.py](../src/glm_universal/runtime/scalar_wedge_report.py), the existing skip filter is [scalar_wedge_skip.py](../src/glm_universal/wheels/scalar_wedge_skip.py) and its report is [scalar_wedge_skip_report.py](../src/glm_universal/runtime/scalar_wedge_skip_report.py). The new readout rule is [scalar_wedge_readout.py](../src/glm_universal/wheels/scalar_wedge_readout.py) and its report is [scalar_wedge_readout_report.py](../src/glm_universal/runtime/scalar_wedge_readout_report.py). The comparison uses the same 35 analogy items and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md). Each declared constant keeps one definition (D21).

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

1. **Readout rule controls.** All pass on the declared exact synthetic pools. For every tested pair with a nonzero denominator, `Q_R` equals `Q_S` exactly. For `q = e_0` and `x = e_6`, `s = 0`, `N_S = 0`, `Q_S` refuses and `Q_R = 0` exactly. In a pool with `2 * e_0` (score 1), `e_6` (score 0) and `-2 * e_0` (score -1), the ranking is the positive candidate, then the zero-score candidate, then the negative candidate. In an all-zero-denominator pool, both candidates score 0 and the label tie-break picks the first label. A pool whose candidates are all zero-projected still refuses, and an empty pool still refuses. No zero-projected candidate is selected. All outputs are exact.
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

The result also reports whether all 5 remaining physics refusals became answered rows. Answering those rows is not itself a claim of a gain. No result was run before this pre-registration was committed.

**Measured result.** The readout selector is a **miss** on the inherited bar. It answers 18 of 35 items and does not meet the bar of 27; R7 is missed. All 13 physics rows skip 149 zero-projected candidates each (1,937 in total), and all 13 have a non-empty filtered pool. The readout scores 71 nonzero zero-denominator candidates as 0 across physics (20, 20, 15, 1 and 15 in the 5 rows that skip-wheel refused). All 5 physics rows that skip-wheel refused now answer: 1 is correct and 4 are wrong. Physics rises from 8 of 13 with 5 refusals to 9 of 13 with 0 refusals and 4 wrong. The 22 chemistry and lexicon rows and the 8 already-answered physics rows keep their skip-wheel outcome exactly, with 0 mismatches in 30 rows. The giant-decoy probe has 0 zero-projected and 0 zero-denominator candidates; the readout keeps 8 of 8 semantic directions and captures 0 of 8 giants with 0 refusals. The candidate order permutation changes 0 of 35 winners or refusals.

| selector | chemistry correct/refused/wrong (12) | lexicon correct/refused/wrong (10) | physics correct/refused/wrong (13) | total correct/refused/wrong (35) |
|---|---|---|---|---|
| readout | 4/0/8 | 5/0/5 | 9/0/4 | 18/0/17 |
| skip-wheel | 4/0/8 | 5/0/5 | 8/5/0 | 17/5/13 |
| wheel | 4/0/8 | 5/0/5 | 0/13/0 | 9/13/13 |
| nearest | 9/0/3 | 5/0/5 | 12/0/1 | 26/0/9 |
| scalar-only | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |
| chance | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |

**Verdict.** Measured miss on the gain bar. The zero-score readout answers all 5 remaining physics rows that skip-wheel refused and leaves 0 readout refusals. The readout selector answers 18 of 35 items, below the inherited 27-of-35 bar and below nearest at 26. It changes no chemistry or lexicon row and no already-answered physics row. Marks R1-R6 and R8 are met; R7 is missed.

**Deciding figure.** 18 of 35 items for readout (chemistry 4/12, lexicon 5/10, physics 9/13 with 0 refusals and 4 wrong), against skip-wheel 17 of 35 (5 refusals), current wheel 9 of 35 (13 refusals), nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; all 13 physics rows skip 149 zero-projected candidates each (1,937 in total) and score 71 nonzero zero-denominator candidates as 0; all 5 skip-wheel refusals now answer; 30 preserved rows have 0 mismatches; all checks A1-A7 pass; 0 float sites; 7 of 8 marks R1-R6 and R8 met, R7 missed.

## 5. Marks declared before code

None of these marks was marked met before measurement. The measured result is 7 of 8 marks met: R1-R6 and R8 hold, R7 is missed.

| mark | what must hold | met when | result |
|---|---|---|---|
| R1 | pre-registration before code | this document and its manifest are committed before any readout, combined filter-readout, report or result code exists, and the parent and skip-zero records are unchanged | met: commit 3e8cdbc1 precedes the readout rule; parent stays 9 of 35 and skip-zero stays 17 of 35 |
| R2 | exact readout rule | `Q_R` equals `Q_S` for a nonzero denominator; a nonzero zero-denominator candidate gets exact 0; zero-projected candidates are still skipped; an empty filtered pool refuses; ties are by label; all outputs are exact and the path has 0 float sites | met: `Q_R` equals `Q_S` on every tested nonzero denominator, `e_0`/`e_6` scores exact 0 while `Q_S` refuses, zero-projected candidates stay skipped, empty pool refuses, ties by label, 0 float sites |
| R3 | rule controls | the declared synthetic controls pass: `e_0`/`e_6` scores 0; `Q_S` refuses it; the positive/zero/negative pool ranks in that order; an all-zero-denominator pool chooses by label; all-zero-projected and empty pools refuse; no zero-projected candidate is selected | met: all declared rule controls pass |
| R4 | preservation | the parent and skip-zero records are unchanged; the 22 non-physics rows and 8 already-answered physics rows have 0 outcome mismatches against skip-wheel; checks A1 to A7 pass; giant-decoy semantic at least 7 of 8 and giant at most 1 of 8; candidate order has 0 changes | met: parent and skip records unchanged; 30 rows have 0 mismatches; A1-A7 pass; baselines match recorded; giant semantic 8 of 8 and giant capture 0 of 8 with 0 refusals; order 0 changes |
| R5 | remaining physics refusals resolved | all 5 physics rows refused by skip-wheel are reported with zero-denominator counts and now answer; all 13 physics rows are reported; 0 physics rows refuse under the readout selector | met: 13 physics rows reported; 5 previously refused rows reported with zero-denominator counts 20, 20, 15, 1 and 15 (71 total) and all 5 now answer; 0 readout refusals |
| R6 | comparison recorded | readout, skip-wheel, wheel, nearest, scalar-only and chance are reported on all 35 items with correct, refused and wrong counts by domain and total, and a verdict of gain, tie or miss under the inherited bar | met: all six selectors reported on all 35 items; verdict miss |
| R7 | gain condition | the readout selector answers at least 27 of 35 items and strictly beats both re-measured nearest and scalar-only controls | missed: readout 18 of 35, below 27 and below nearest 26 |
| R8 | scope and record | the parent and skip-zero miss records are unchanged; no answer path is wired; no reach or derive claim is made; no held check, stored retake or Lean verification claim runs; no float enters the readout or report | met: parent and skip records unchanged; cold readout and report; no reach/derive, held check, retake or Lean claim; 0 float sites |

## 6. Why the 17 wrong answers happen (post-hoc diagnostic)

This section is a post-hoc diagnostic on the recorded result. No pre-registered mark or verdict uses it, and it claims no gain. The report exposes it as `error_analysis_report`, which lists each wrong readout row with the expected and observed exact scores.

Of the 17 wrong rows, none is a refusal and none has a zero-projected expected candidate. The wrong rows split into two causes:

* **Top-score tie lost by label (8 of 17: 5 chemistry, 3 physics).** The expected candidate and the winner both have exact score `Q_R = 1`. The score saturates at `1` whenever `s > 0` and `N_S = 0` or `s = 0`, so many candidates share the top score, and the label tie-break picks the alphabetically earlier name. No candidate strictly outranks the expected one in these rows.
* **Expected candidate outranked (9 of 17: 3 chemistry, 5 lexicon, 1 physics).** At least one candidate has a strictly greater `Q_R` than the expected one. In 1 physics row the expected candidate has negative `s`, so `Q_R = -1/193`, while the winner has `Q_R = 1`. In the 3 chemistry rows the expected score is below 1 (for example `2209/2273` or `73441/87841`), so near-parallel candidates beat it.

Two further facts are recorded but overlap the two causes. In 2 rows the expected label is excluded from the pool by the declared input-exclusion rule, so no selector that reads only the pool can answer them. In 1 row the expected candidate has a negative score.

The key is the tie-break, not the zero-score rule. The declared zero-score rule changed 5 refused physics rows into 1 correct and 4 wrong rows, and it never selected the expected row in those 4. The diagnostic says the next declared follow-up should either break top-score ties without a label rule or report a tie as a refusal, under its own pre-registration. This study does not test that rule.

## 7. What this study does not claim

* It does not claim a gain. R7 is missed, so the zero-score readout is not adopted as a gain.
* It does not change the parent study, the skip-zero study, their recorded misses, their reports, their manifests or their stored results.
* It does not change the scalar, the sparse shifts, the 96 wedge components, the zero-projected filter, the analogy items or the expected labels.
* It does not wire the wheel, the skip filter or the readout selector into any answer path. All remain cold.
* It does not build a full Clifford algebra or use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim Lean verification. The Lean specification owed for the parent wheel is unchanged; no Lean toolchain is available here.
* It does not run a held check, a stored retake or a Lean build.

## 8. Files and status

* This study: `studies/SCALAR_WEDGE_READOUT_STUDY.md` and `studies/SCALAR_WEDGE_READOUT_STUDY.yaml`.
* Parent study, left unchanged: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Skip-zero study, left unchanged: `studies/SCALAR_WEDGE_SKIP_STUDY.md` and `studies/SCALAR_WEDGE_SKIP_STUDY.yaml`.
* Existing wheel and report, unchanged: `src/glm_universal/wheels/scalar_wedge.py` and `src/glm_universal/runtime/scalar_wedge_report.py`.
* Existing skip filter and report, unchanged: `src/glm_universal/wheels/scalar_wedge_skip.py` and `src/glm_universal/runtime/scalar_wedge_skip_report.py`.
* New exact readout rule: `src/glm_universal/wheels/scalar_wedge_readout.py`.
* New report and comparison: `src/glm_universal/runtime/scalar_wedge_readout_report.py`.
* Tests: `src/glm_universal/tests/test_scalar_wedge_readout.py` (4 tests pass).
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md), [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md).

Focused checks: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_scalar_wedge_readout.py -q` (4 passed), `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
