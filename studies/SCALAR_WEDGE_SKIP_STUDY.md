# Scalar wedge wheel — skip zero-projected candidates (pre-registration)

## Tier 0 — the coarse read

**Question.** When the exact scalar-plus-sparse-cyclic-wedge wheel skips zero-projected candidates before ranking, do the 13 refused physics rows become scored, and does the filtered wheel meet the original 27-of-35 gain bar without changing any non-physics row?

**Verdict.** Not measured. This document pre-registers a follow-up to `SCALAR_WEDGE_STUDY`; no skip filter, filtered ranking or new score exists yet, and the current pre-registered miss is unchanged.

**Deciding figure.** Pre-registered follow-up: skip only candidates whose projected 24-vector is exactly zero before ranking with the unchanged readout `Q_S`; all 13 physics rows must no longer be refused by a zero-projected candidate; the inherited bar stays 27 of 35 for a gain, 26 for a tie and below 26 for a miss; the 22 chemistry and lexicon rows must keep the current wheel outcome.

**Recomputed by.** — (pre-registration; nothing to recompute yet)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 31 December 2026 (pre-registration before any skip filter or filtered ranking code; the existing `SCALAR_WEDGE_STUDY` miss is unchanged).*

## 1. What this study pre-registers

This is a pre-registration (D13) for one follow-up to the measured miss in [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md). That study remains a measured miss: the wheel answers 9 of 35 analogy items, with 13 physics rows refused and W7 missed. It is not edited, re-run or re-scored here.

The follow-up tests one declared change in candidate treatment only. It asks whether the wheel ranking should skip candidates whose projected vector is exactly zero instead of refusing every physics row that contains one. It does not change the scalar, the sparse wedge, the shifts `S0 = {1, 2, 4, 8}`, the 96 components, the readout `Q_S` or the tie rule.

The wheel is exact (D7). Every score and every filter test uses an integer or a `Fraction`, with no float on the path. The existing wheel is [scalar_wedge.py](../src/glm_universal/wheels/scalar_wedge.py) and the existing report is [scalar_wedge_report.py](../src/glm_universal/runtime/scalar_wedge_report.py). The comparison uses the same 35 analogy items and the same candidate pools as [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md) and [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md). Each declared constant keeps one definition (D21).

No skip filter or filtered ranking code exists at pre-registration. No new intake material is needed; the supplied paper of the parent study remains at `cliffordnet_2601_06793` under the intake gate (D22).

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

1. **Zero-filter controls.** On declared exact synthetic pools:
   * a mixed pool of zero-projected and nonzero candidates gives the same winner as the nonzero-only pool;
   * an all-zero pool refuses;
   * a zero-projected candidate is never selected;
   * a nonzero candidate with `s(q, x) = 0` and `N_S(q, x) = 0` still causes a refusal. For example, `q = e_0` and `x = e_6` have zero scalar and zero sparse wedge under `S0`, so the readout still refuses.
2. **Preservation of the current result.** The parent study is not altered: `SCALAR_WEDGE_STUDY` keeps its recorded 9 of 35, 13 refusals and W7 missed. The skip-wheel outcomes on the 22 chemistry and lexicon rows must equal the current wheel outcomes exactly. The existing wheel and report have no answer-path caller.
3. **Unchanged wheel checks.** The existing checks A1 to A7 keep their recorded pass on the unchanged wheel; the exactness scan still finds zero float sites and zero certain float divisions. The filter code and its report are added to the same exactness check.
4. **Baselines on the same 35 items.** Current wheel, nearest, scalar-only and chance are reported on the same 35 items and the same candidate pools through the same harness. The old counts are context; the follow-up re-measures them.
5. **Giant-decoy control.** The planted giant-decoy probe is unchanged: the skip-wheel selector must keep the semantic direction on at least 7 of 8 probes and capture at most 1 of 8 giant decoys, because the probe has no zero-projected candidate.
6. **Order control.** A fixed deterministic permutation of the candidate list leaves the skip-wheel winner or refusal unchanged on all 35 items. Ties remain by label.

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

The result also reports whether all 13 physics rows stopped refusing because of a zero-projected candidate. Resolving those refusals is not itself a claim of a gain. No result is run before this pre-registration is committed.

## 5. Marks declared before code

None of these marks is marked met before measurement.

| mark | what must hold | met when |
|---|---|---|
| F1 | pre-registration before code | this document and its manifest are committed before any skip filter or filtered ranking code exists, and the parent `SCALAR_WEDGE_STUDY` miss is unchanged |
| F2 | exact skip rule | only candidates whose projected 24-vector is exactly zero are skipped; nonzero candidates keep `Q_S`; ties are by label; an empty filtered pool refuses; a nonzero zero-denominator candidate still refuses; the path is exact |
| F3 | filter controls | the mixed, all-zero and nonzero zero-denominator controls pass; no zero-projected candidate is selected; the mixed pool matches the nonzero-only ranking exactly |
| F4 | preservation | the 22 chemistry and lexicon rows keep the current wheel outcome exactly; checks A1 to A7 still pass; the giant-decoy control keeps at least 7 of 8 semantic and at most 1 of 8 giant; candidate order does not change a winner or refusal |
| F5 | physics refusal check | all 13 physics rows are reported with skipped-zero counts and pool sizes; none refuses solely because of a zero-projected candidate; each row either scores or names a nonzero refusal reason |
| F6 | comparison recorded | skip-wheel, wheel, nearest, scalar-only and chance are reported on all 35 items with correct, refused and wrong counts by domain and total, and a verdict of gain, tie or miss under the inherited bar |
| F7 | gain condition | skip-wheel answers at least 27 of 35 items and strictly beats both re-measured nearest and scalar-only controls |
| F8 | scope and record | the parent miss is unchanged; no answer path is wired; no reach or derive claim is made; no held check, stored retake or Lean verification claim runs; no float enters the filter or report |

## 6. What this study does not claim

* It does not claim a gain or a refusal fix before measurement. It does not claim that skipping zero-projected candidates is adopted.
* It does not change the parent study, its recorded miss, its report or its stored result.
* It does not change the scalar, the sparse shifts, the 96 wedge components, the readout `Q_S`, the analogy items or the expected labels.
* It does not wire the wheel or the skip filter into any answer path. Both remain cold.
* It does not build a full Clifford algebra or use learned projections, activations, normalisation layers, gates or dense feed-forward layers.
* It does not claim Lean verification. The Lean specification owed for the parent wheel is unchanged by this pre-registration; no Lean toolchain is available here.
* It does not run a held check, a stored retake or a Lean build.

## 7. Files and status

* This pre-registration: `studies/SCALAR_WEDGE_SKIP_STUDY.md` and `studies/SCALAR_WEDGE_SKIP_STUDY.yaml`.
* Parent study, left unchanged: `studies/SCALAR_WEDGE_STUDY.md` and `studies/SCALAR_WEDGE_STUDY.yaml`.
* Existing wheel: `src/glm_universal/wheels/scalar_wedge.py`.
* Existing report and comparison: `src/glm_universal/runtime/scalar_wedge_report.py`.
* Existing exact form: `src/glm_universal/reasoning/metric.py`.
* Existing benchmark and controls: `src/glm_universal/sandbox/aggregation_bench.py`.
* Related studies: [SCALAR_WEDGE_STUDY.md](SCALAR_WEDGE_STUDY.md), [AGGREGATION_BENCH_STUDY.md](AGGREGATION_BENCH_STUDY.md).

No skip filter code, test, report or stored measurement is created by this pre-registration.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
