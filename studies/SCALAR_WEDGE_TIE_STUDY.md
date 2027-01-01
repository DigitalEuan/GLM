# Scalar wedge wheel — top-score tie handling for the readout: measured result

## Tier 0 — the coarse read

**Question.** When the exact scalar-plus-sparse-cyclic-wedge readout ranks candidates after the zero-projected filter and gives exact score 0 to a zero-denominator candidate, does a top-score tie rule that does not use the label, or a top-tie refusal, reduce the 17 wrong answers of `SCALAR_WEDGE_READOUT_STUDY` without editing the parent, skip-zero or readout records?

**Verdict.** Measured miss on the gain bar for both arms. Arm R answers 10 of 35 items with 18 refusals and 7 wrong; arm K answers 11 of 35 items with 10 refusals and 14 wrong. Both are below the 26 tie bar and below nearest at 26. Both arms report fewer wrong answers than the readout's 17, but they also answer fewer items correctly than the readout's 18. Arm R refuses every top tie, including all 8 giant-decoy probes, so the declared giant-decoy control fails for arm R. Marks T1, T2, T3, T5, T6 and T8 are met; T4 and T7 are missed. The parent, skip-zero and readout records are unchanged.

**Deciding figure.** 10 of 35 items for arm R (chemistry 4/12, lexicon 5/10, physics 1/13 with 18 refusals and 7 wrong) and 11 of 35 for arm K (chemistry 5/12, lexicon 5/10, physics 1/13 with 10 refusals and 14 wrong), against readout 18 of 35 (0 refusals, 17 wrong), skip-wheel 17 of 35 (5 refusals), wheel 9 of 35 (13 refusals), nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35; 18 top-tie rows, all 8 recorded top-tie wrong rows among them; 17 unique-top rows with 0 mismatches under both arms; the giant-decoy probe has 8 top-tie queries, arm R refuses all 8 and arm K keeps 8 of 8 semantic with 0 giant capture and 0 refusals; order permutation 0 changes; all checks A1-A7 pass; 0 float sites; 6 of 8 marks T1, T2, T3, T5, T6 and T8 met, T4 and T7 missed.

**Recomputed by.** `glm_universal.runtime.scalar_wedge_tie_report.scalar_wedge_tie_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 1 January 2027 (pre-registration before any top-tie rule, tie ranking, report or result code exists, committed as 943a351f). Last altered 1 January 2027 (review pass: simplified the tie ranking and report and pointed the probe zero-denominator count at all eight queries; measurement and marks unchanged).*

## 1. What this study pre-registers

This study is pre-registered (D13) for one follow-up to the measured miss in [SCALAR_WEDGE_READOUT_STUDY.md](SCALAR_WEDGE_READOUT_STUDY.md), committed as `3e8cdbc1` before readout code and measured as `148cec4f`. The readout selector answers 18 of 35 items with 0 refusals and 17 wrong. Its recorded post-hoc diagnostic (section 6 of that study) finds that 8 of the 17 wrong rows are top-score ties at `Q_R = 1` lost by the label tie-break, and 9 have the expected candidate outranked.

This study was pre-registered as commit `943a351f` before any tie code existed. This study tests only the top-score tie handling. It keeps the scalar, the sparse wedge, the shifts `S0 = {1, 2, 4, 8}`, the 96 components, the zero-projected filter, the declared zero-score readout `Q_R` and the 35 analogy items unchanged. It does not change the parent study [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), the skip-zero study [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md) or the readout study [SCALAR_WEDGE_READOUT_STUDY.md](SCALAR_WEDGE_READOUT_STUDY.md), nor their manifests, wheels, filters, reports or stored results.

The wheel is exact (D7). Every score, key and filter test uses an integer or a `Fraction`, with no float on the path. The existing wheel is [scalar_wedge.py](../src/glm_universal/wheels/scalar_wedge.py), the existing skip filter is [scalar_wedge_skip.py](../src/glm_universal/wheels/scalar_wedge_skip.py), the existing readout rule is [scalar_wedge_readout.py](../src/glm_universal/wheels/scalar_wedge_readout.py) and its report is [scalar_wedge_readout_report.py](../src/glm_universal/runtime/scalar_wedge_readout_report.py). The comparison uses the same 35 analogy items and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md). Each declared constant keeps one definition (D21).

No new intake material is needed; the supplied paper of the parent study remains at `cliffordnet_2601_06793` under the intake gate (D22).

## 2. Declared top-tie rules and ranking

Let `D = 24`, and let `q` and `x` be the exact projected vectors in `Q^24` for one declared analogy item and one candidate. Keep the declared skip filter and the declared readout `Q_R` from `SCALAR_WEDGE_READOUT_STUDY`:

```text
C_skip = ((name, x) in C : not (x_i == 0 for all i = 0, ..., 23))
Q_R(q, x) = sign(s(q, x)) * s(q, x)^2 / (s(q, x)^2 + N_S(q, x))   if denominator != 0
Q_R(q, x) = 0                                                if denominator == 0
```

For one item, let:

```text
M = max { Q_R(q, x) : (name, x) in C_skip }
T = { (name, x) in C_skip : Q_R(q, x) = M }
```

A **top tie** occurs when `|T| >= 2`. A tie below the top score never changes the winner and is not changed by this study. Both declared arms keep the unchanged skip filter and the unchanged `Q_R` scores:

* **Arm R — top-tie refusal.** If `|T| = 1`, select the single candidate in `T`. If `|T| >= 2`, refuse the row with the named reason `top_tie` and the count `|T|`. No label breaks a top tie. An empty `C_skip` refuses with the unchanged reason `empty_filtered_pool`.
* **Arm K — label-free top-tie key.** If `|T| = 1`, select the single candidate in `T`. If `|T| >= 2`, narrow `T` by three exact keys in this fixed order:
  1. keep the candidates with the largest candidate norm `N(x) = x · x`, the exact Griess inner product of `x` with itself;
  2. keep the candidates with the largest absolute exact scalar `|s(q, x)|`;
  3. keep the candidates with the smallest exact sparse wedge norm `N_S(q, x)`.

  If exactly one candidate remains, select it. If two or more remain, refuse the row with the named reason `top_tie_unresolved` and the count of remaining candidates. An empty `C_skip` refuses with the unchanged reason `empty_filtered_pool`.

No arm uses the label to break a top tie. The zero-projected candidates are still skipped and are never scored or selected. No coefficient, shift, component or other readout term is changed. The wheel still returns the full 96-component signature.

The readout study's recorded 8 top-tie wrong rows lie at `Q_R = 1`, where `s > 0` and `N_S = 0` for each tied candidate. The declared keys are exact properties of `q` and `x` and do not use the label. This study declares both arms before any code exists and reports both. Neither arm is chosen after the result.

## 3. Controls

1. **Tie-rule controls.** All pass on declared exact synthetic 24-vector pools. A unique top returns the same winner as `rank_by_readout` under both arms. In a top tie of two at `Q_R = 1` with different candidate norms, arm R refuses as `top_tie` and arm K selects the larger-norm candidate even when its label is alphabetically later. In a top tie with equal norms and different `|s|`, arm K selects the larger `|s|`. In a top tie with equal norms, equal `|s|` and different `N_S`, arm K selects the smaller `N_S`. In a full tie on all three keys, arm K refuses as `top_tie_unresolved` and arm R refuses as `top_tie`. A lower-score tie leaves the unique top winner unchanged under both arms. In a top tie at score 0 with two zero-denominator candidates and one negative candidate, both arms handle the top tie without selecting the negative candidate or a zero-projected candidate. An empty filtered pool and an all-zero-projected pool refuse under both arms. All outputs are exact.
2. **Preservation of the recorded studies.** The parent `SCALAR_WEDGE_STUDY` remains 9 of 35 with 13 refusals, 13 wrong and W7 missed. `SCALAR_WEDGE_SKIP_STUDY` remains 17 of 35 (chemistry 4/12, lexicon 5/10, physics 8/13 with 5 refusals and 0 wrong), with 1,937 zero-projected candidates skipped, marks F1-F6 and F8 met and F7 missed. `SCALAR_WEDGE_READOUT_STUDY` remains 18 of 35 (chemistry 4/12, lexicon 5/10, physics 9/13 with 0 refusals and 4 wrong), with R1-R6 and R8 met and R7 missed. None of those study documents, manifests, wheels, filters, reports, tests or stored results is edited. Every row whose readout top score is unique keeps its exact readout outcome under both arms; the report gives the count and requires 0 mismatches.
3. **Unchanged wheel checks.** Checks A1 to A7 keep their recorded pass on the unchanged wheel. The exactness scan on the wheel, its report, the skip filter and report, the readout rule and report, and the new tie modules finds 0 float sites and 0 certain float divisions.
4. **Baselines on the same 35 items.** Current wheel, skip-wheel, readout, nearest, scalar-only and chance are re-measured on the same 35 items and the same candidate pools. The recorded values are wheel 9 of 35 with 13 refusals, skip-wheel 17 of 35 with 5 refusals, readout 18 of 35 with 0 refusals, nearest 26 of 35, scalar-only 0 of 35 and chance 0 of 35.
5. **Giant-decoy control.** On the planted giant-decoy probe, both arms keep the semantic direction on at least 7 of 8 probes and capture at most 1 of 8 giant decoys, with 0 refusals. The report gives the count of top-tie rows and zero-projected and zero-denominator candidates in the probe.
6. **Order control.** A fixed deterministic permutation of the candidate list (odd then even positions in label order) leaves each arm's winner or refusal unchanged on all 35 items, with 0 changes. No top-tie handling uses the label, so the result does not depend on candidate order.

## 4. Comparison on the same 35 analogy items

The comparison uses the same 35 items across chemistry (12), lexicon (10) and physics (13), with the same full-carrier analogy target, the same default domain subspaces and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md). The expected candidate stays excluded from its pool.

Eight selectors run on the same items:

* **arm R**: the zero-projected filter, the exact `Q_R` scores and the declared top-tie refusal;
* **arm K**: the zero-projected filter, the exact `Q_R` scores and the declared label-free top-tie keys with refusal on a full tie;
* **readout**: the unchanged zero-projected filter and `Q_R` ranking with label ties;
* **skip-wheel**: the zero-projected filter and the unchanged `Q_S` ranking from `SCALAR_WEDGE_SKIP_STUDY`;
* **wheel**: the current exact `Q_S` ranking without the filter;
* **nearest**: the shipped `metric.nearest` selector;
* **scalar-only**: the exact scalar score `s(q, x)` with label tie-break;
* **chance**: the fixed cyclic label-position picker of the parent study.

For each selector the report gives the count correct, refused and wrong by domain and in total. A selected candidate other than the expected one is counted wrong, not hidden as a refusal. For every item the report gives the exact top score `M`, the top-tie size `|T|`, the top-tie candidate count, and each arm's winner or named refusal reason. Every row with a top tie is reported individually, including the 8 top-tie rows recorded by the readout diagnostic.

The inherited bar is unchanged:

* a **gain** is claimed for an arm only when that arm answers at least 27 of 35 correctly and its count is strictly higher than both re-measured nearest and scalar-only controls;
* a result at 26 of 35 is a **tie** and is not claimed as a gain;
* a result below 26 is a **miss**.

The decided bound, from the recorded readout result, is 26 of 35. Only the 8 recorded top-tie wrong rows can change from wrong to correct without changing a non-tie row, so neither arm can answer more than `18 + 8 = 26` items correctly. The gain mark T7 is declared and is expected to be missed; the measure this study can move is the wrong-answer count. Turning a wrong answer into a refusal counts as fewer wrong answers, not as a correct answer.

**Error condition.** At least one arm must report strictly fewer wrong rows than the readout's 17, with its correct and refused counts reported. No arm with fewer wrong rows is adopted as a gain unless it also meets the gain bar. No result was run before this pre-registration was committed.

**Measured result.** Both arms are a **miss** on the inherited bar. Arm R answers 10 of 35, refuses 18 and is wrong on 7; arm K answers 11 of 35, refuses 10 and is wrong on 14. Both are below the 26 tie bar and below nearest at 26. The readout re-measures at 18 of 35 with 0 refusals and 17 wrong. The error condition is met by both arms: each has fewer wrong answers than 17, but neither turns those into correct answers, because arm R answers 8 fewer rows correctly than the readout and arm K answers 7 fewer.

| selector | chemistry correct/refused/wrong (12) | lexicon correct/refused/wrong (10) | physics correct/refused/wrong (13) | total correct/refused/wrong (35) |
|---|---|---|---|---|
| arm R | 4/7/1 | 5/0/5 | 1/11/1 | 10/18/7 |
| arm K | 5/0/7 | 5/0/5 | 1/10/2 | 11/10/14 |
| readout | 4/0/8 | 5/0/5 | 9/0/4 | 18/0/17 |
| skip-wheel | 4/0/8 | 5/0/5 | 8/5/0 | 17/5/13 |
| wheel | 4/0/8 | 5/0/5 | 0/13/0 | 9/13/13 |
| nearest | 9/0/3 | 5/0/5 | 12/0/1 | 26/0/9 |
| scalar-only | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |
| chance | 0/0/12 | 0/0/10 | 0/0/13 | 0/0/35 |

**Tie census.** 18 of the 35 rows have a top-score tie, all at `Q_R = 1`. All 8 recorded top-tie wrong rows are among them. Arm R refuses all 18 rows with the named reason `top_tie`. Arm K resolves 8 rows by its keys and refuses 10 with `top_tie_unresolved`; of the 8 resolved rows, 1 is correct and 7 are wrong. The 17 rows with a unique top keep their exact readout outcome under both arms, with 0 mismatches. The 8 resolved rows include the chemistry row `F : Cl :: O : ?` where arm K picks the expected `S`, and rows where it picks `Og`, `Cd` or `Ba`; the 10 unresolved rows include the 8 physics top-tie rows with expected `force`, `volume`, `area`, `acceleration`, `momentum`, `surface_tension`, `mass_flow` and `entropy_production_rate`.

**Giant-decoy control.** The probe has 36 rows and 8 queries, with 0 zero-projected and 0 zero-denominator candidates. Every probe query has a top tie of size 4 (the four semantic radii 1, 8, 64 and 512). Arm R refuses all 8 queries as `top_tie`, so it keeps 0 of 8 semantic directions and fails the declared control. Arm K resolves all 8 by the larger candidate norm (radius 512), keeps 8 of 8 semantic directions, captures 0 of 8 giants and has 0 refusals. The pre-registered control required both arms to keep at least 7 of 8 semantic directions with 0 refusals, so T4 is missed. The control is not changed or retaken after the result.

The candidate order permutation changes 0 of 35 winners or refusals for both arms. Checks A1 to A7 pass. All baselines match their recorded values, and the parent, skip-zero and readout totals are unchanged. The exactness scan finds 0 float sites and 0 certain float divisions.

**Review pass.** A review pass simplifies `rank_arm` to one scoring pass and drops duplicate synthetic control vectors in the report. It also counts the probe zero-denominator rows over all eight queries instead of query 0 only; the count stays 0. The measurement, tie census, giant-decoy counts and marks are unchanged. The giant-decoy failure of arm R comes from its declared rule (refuse every top tie) meeting the probe's size-4 top ties; it cannot be fixed inside this closed pre-registered study without changing a declared arm or control after measurement, and it was not changed or retaken.

## 5. Marks declared before code

None of these marks was marked met before measurement. The measured result is 6 of 8 marks met: T1, T2, T3, T5, T6 and T8 hold; T4 and T7 are missed.

| mark | what must hold | met when |
|---|---|---|
| T1 | pre-registration before code | this document and its manifest are committed before any top-tie module, combined ranking, report or result code exists, and the parent, skip-zero and readout records are unchanged |
| T2 | exact tie arms | arm R and arm K implement the declared top-tie rules exactly; unique tops keep the readout winner; no top tie uses the label; lower-score ties leave the winner unchanged; zero-projected candidates are skipped and `Q_R` is unchanged; all outputs are exact and the path has 0 float sites | met: both arms follow the declared rules on the synthetic controls; 0 float sites; 17 unique-top rows keep the readout winner |
| T3 | rule controls | the declared synthetic tie controls pass for both arms, including the norm, `|s|`, `N_S` and full-tie cases, the unique top, the lower tie, the top tie at 0, all-zero-projected and empty pools, with no zero-projected candidate selected | met: all declared rule controls pass for both arms |
| T4 | preservation and controls | the parent, skip-zero and readout records are unchanged; every row with a unique readout top keeps its exact readout outcome under both arms with 0 mismatches; checks A1 to A7 pass; baselines match recorded; giant-decoy semantic at least 7 of 8 and giant at most 1 of 8 with 0 refusals; candidate order has 0 changes for both arms | missed: preservation, unique-top 0 mismatches, A1-A7, baselines and order 0 changes hold, but arm R refuses all 8 giant-decoy queries as `top_tie` with 0 of 8 semantic, so the giant-decoy control fails for arm R; arm K passes it with 8 of 8 semantic, 0 giants and 0 refusals |
| T5 | tie census and named refusals | all 35 items report the exact top score, top-tie size and each arm's winner or named refusal reason; every top-tie row is reported individually, including the 8 recorded top-tie rows | met: 35 items reported; 18 top-tie rows reported individually; all 8 recorded top-tie wrong rows are among them |
| T6 | comparison recorded | both arms plus readout, skip-wheel, wheel, nearest, scalar-only and chance are reported on all 35 items with correct, refused and wrong counts by domain and total, and a separate verdict of gain, tie or miss for each arm under the inherited bar | met: all eight selectors reported on all 35 items; both arms are a miss |
| T7 | gain condition | at least one arm answers at least 27 of 35 items and strictly beats both re-measured nearest and scalar-only controls | missed: arm R 10 of 35 and arm K 11 of 35, both below 26 and below nearest 26 |
| T8 | error condition, scope and record | at least one arm has strictly fewer wrong answers than the readout's 17, with its correct and refused counts reported; the parent, skip-zero and readout records are unchanged; no answer path is wired; no reach or derive claim is made; no held check, stored retake or Lean verification claim runs; no float enters the tie rules or report | met: both arms have fewer wrong answers than 17 (arm R 7, arm K 14) with correct and refused counts reported; recorded studies unchanged; cold tie modules; no reach/derive, held check, retake or Lean claim; 0 float sites |

## 6. What this study does not claim

* It does not claim a gain for either arm. T7 is missed, and the giant-decoy control T4 is missed for arm R. Fewer wrong answers from refusals are not claimed as more correct answers.
* It does not change the parent study, the skip-zero study, the readout study, their recorded misses, their reports, their manifests, their tests or their stored results.
* It does not change the scalar, the sparse shifts, the 96 wedge components, the zero-projected filter, the readout zero-score rule, the analogy items or the expected labels.
* It does not wire the wheel, the skip filter, the readout selector or either tie arm into any answer path. All remain cold.
* It does not tune the declared tie keys after seeing a result. Both arms are fixed here and both are reported.
* It does not build a full Clifford algebra or use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim Lean verification. The Lean specification owed for the parent wheel is unchanged; no Lean toolchain is available here.
* It does not run a held check, a stored retake or a Lean build.

## 7. Files and status

* This study: `studies/SCALAR_WEDGE_TIE_STUDY.md` and `studies/SCALAR_WEDGE_TIE_STUDY.yaml`.
* Parent study, left unchanged: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Skip-zero study, left unchanged: `studies/SCALAR_WEDGE_SKIP_STUDY.md` and `studies/SCALAR_WEDGE_SKIP_STUDY.yaml`.
* Readout study, left unchanged: `studies/SCALAR_WEDGE_READOUT_STUDY.md` and `studies/SCALAR_WEDGE_READOUT_STUDY.yaml`.
* Existing wheel and report, unchanged: `src/glm_universal/wheels/scalar_wedge.py` and `src/glm_universal/runtime/scalar_wedge_report.py`.
* Existing skip filter and report, unchanged: `src/glm_universal/wheels/scalar_wedge_skip.py` and `src/glm_universal/runtime/scalar_wedge_skip_report.py`.
* Existing readout rule and report, unchanged: `src/glm_universal/wheels/scalar_wedge_readout.py` and `src/glm_universal/runtime/scalar_wedge_readout_report.py`.
* New exact top-tie arms: `src/glm_universal/wheels/scalar_wedge_tie.py`.
* New report and comparison: `src/glm_universal/runtime/scalar_wedge_tie_report.py`.
* Tests: `src/glm_universal/tests/test_scalar_wedge_tie.py` (4 tests pass).
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [SCALAR_WEDGE_READOUT_STUDY.md](SCALAR_WEDGE_READOUT_STUDY.md), [SCALAR_WEDGE_SKIP_STUDY.md](SCALAR_WEDGE_SKIP_STUDY.md), [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md).

Focused checks: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_scalar_wedge_tie.py -q` (4 passed), `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
