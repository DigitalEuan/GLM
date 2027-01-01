# Frame operators in 3+1 dimensions — the full family set: improper maps, units and eigenvalue -1 maps

## Tier 0 — the coarse read

**Question.** Can `tool frame` in 3+1 dimensions on exact rational four-component states `E,px,py,pz` answer improper Lorentz maps, maps times a change of units, and proper orthochronous maps with eigenvalue -1 (the full 13-family set of `frame_plane.py` carried to 3+1), with 0 wrong answers, without changing any earlier 3+1, 1+2 or 1+1 answer, and refusing every task it cannot decide?

**Verdict.** Yes, within the declared full family set and on the declared cases. `tool frame` in 3+1 dimensions now uses the 13 families of `frame_plane.py`: the four Lorentz components (`lorentz`, `lorentz_parity`, `lorentz_time`, `lorentz_pt`), `reflection`, their unit scalings, plus identity, units, rotation and boost. A proper factor `B` is fitted through four Cayley charts (identity and the three π rotations), so proper orthochronous maps with eigenvalue -1 are answered. All declared cases H1a-H4c give the declared answers with 0 wrong (H1a `2,1,-1,-1`; H1b `-2,1,1,1`; H1c `-2,-1,-1,-1`; H1d `2,1,1,-1`; H2a `28/3,26/3,0,0`; H2b `4,-2,-2,0`; H3a `2,-1,-1,0`; H3b `2,1,-1,1`), the shear, outside-span, one-pair, irrational-scale and two-pair sets are refused, the Phase 590 report is unchanged, and 5 focused tests pass.

**Deciding figure.** 5 of 5 marks H1-H5 met: H1a-H1d improper answers 2,1,-1,-1 / -2,1,1,1 / -2,-1,-1,-1 / 2,1,1,-1; H2a-H2b units answers 28/3,26/3,0,0 and 4,-2,-2,0 with norm scale 4; H3a-H3b eigenvalue -1 answers 2,-1,-1,0 and 2,1,-1,1; H2c, H3c, H4a-H4c refused; 0 wrong; Phase 590 report marks all met; 0 float sites; 5 focused tests pass.

**Recomputed by.** `glm_universal.reasoning.frame_three_plus_one.full_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any 3+1 full-family code, report or measurement exists; Phase 592). Last altered 1 January 2027 (Phase 593: measured result; marks H1-H5 met).*

## 1. What this study pre-registers

`WORK.yaml` keeps the `frame-operators` row open. Phase 590 made `tool frame` work in 3+1 dimensions for five families (`identity`, `units`, `rotation`, `boost`, `lorentz`) fitted by the Cayley form `M = (I + A)(I - A)^-1`, which excludes improper maps and maps with eigenvalue -1, and Phase 591 settled the κ name and tick budget. This study pre-registers the remaining 3+1 families, matching the full family set of `frame_plane.py` in 1+2 dimensions.

**Declared mechanism.**

1. `glm_universal/reasoning/frame_three_plus_one.py` keeps the Phase 590 family set as `PHASE_590_FAMILIES` for the old report, and adds the full family set: `identity`, `units`, `rotation`, `boost`, `lorentz`, `lorentz_units`, `reflection`, `lorentz_parity`, `lorentz_time`, `lorentz_pt`, `lorentz_parity_units`, `lorentz_time_units`, `lorentz_pt_units`.
2. Every family is written as `M = s · B · D`, where `s > 0` is a rational change of units (s = 1 when the family is not a units family), `D` is one of the four component representatives `I`, `P = diag(1,-1,-1,-1)`, `T = diag(-1,1,1,1)`, `P T = -I`, and `B` is proper orthochronous (or a proper rotation for `rotation` and `reflection`, or a pure boost for `boost`). A pair `x -> y` becomes `B (D x) = y / s`.
3. A proper orthochronous or rotation factor `B` is fitted by Cayley charts: the direct chart `C = B` and the three charts `C = B J_k`, where `J_x = diag(1,1,-1,-1)`, `J_y = diag(1,-1,1,-1)` and `J_z = diag(1,-1,-1,1)` are the three π rotations. At least one chart avoids eigenvalue -1 for every rational proper orthochronous `B` (the spinor trace argument: a Lorentz map has eigenvalue -1 exactly when its spinor is traceless, and the three π-rotation spinors span the traceless spinor space). In each chart the linear equation `A (u + w) = w - u` is solved exactly over the rationals; `C = (I + A)(I - A)^-1`; then `B = C J_k`.
4. A units family derives `s` from the Minkowski Gram ratio of its pairs: `mink(y_i, y_j) = s² mink(x_i, x_j)` for every pair; `s > 0` must be a rational number (an irrational or non-positive scale is refused), as in `frame_plane.py`. When no pair determines the scale, the family stays `free`.
5. The gate keeps the Phase 590 rules: a family counts as tested when it fits uniquely and its equations outnumber its parameters (`4 · pairs > parameters`), a query outside the span is refused with an ask, free families outside the span are refused, disagreeing families are refused with the tied answers, and families that agree but are not tested are refused as untested. No new tool and no new phrase opening is added; 4-component tasks still route to `frame_three_plus_one.four_text`, 3-component tasks to `frame_plane`, 2-component tasks to `frame_operators`.
6. The old `three_plus_one_report()` runs the Phase 590 cases with `PHASE_590_FAMILIES` unchanged. The new `full_report()` computes the cases below and marks H1-H5.

**Declared stored change.** No stored measurement is re-taken. If a changed module is named in a frozen record's `_SOURCES`, only that record's stored `source_digest` moves with the source and its payload stays as stored.

## 2. Declared cases

| case | turn or call | declared result |
|---|---|---|
| H1a | four pairs of `M = B_x(1/2) · P` (`P = diag(1,-1,-1,-1)`), query `2,1,1,1` | answered `2,1,-1,-1`, Minkowski norm kept (1 against 1); `lorentz_parity` fits |
| H1b | four pairs of `T = diag(-1,1,1,1)`, query `2,1,1,1` | answered `-2,1,1,1`, norm kept; `lorentz_time` fits |
| H1c | four pairs of `P T = -I`, query `2,1,1,1` | answered `-2,-1,-1,-1`, norm kept; `lorentz_pt` fits |
| H1d | four pairs of the reflection `R_z(π) · P = diag(1,1,1,-1)`, query `2,1,1,1` | answered `2,1,1,-1`, norm kept; `reflection` fits |
| H2a | three pairs of `2 · B_x(1/2)`, query `2,1,0,0` | answered `28/3,26/3,0,0`, norm scaled by 4 (12 against 3); `lorentz_units` fits |
| H2b | four pairs of `2 · P`, query `2,1,1,0` | answered `4,-2,-2,0`, norm scaled by 4 (8 against 2); `lorentz_parity_units` fits |
| H2c | pairs `1,0,0,0 -> 3/2,1/2,0,0` and `0,1,0,0 -> 1/2,3/2,0,0` (scale squared 2, irrational) | refused; no answer |
| H3a | three pairs of the π rotation `R_z(π) = diag(1,-1,-1,1)`, query `2,1,1,0` | answered `2,-1,-1,0`, norm kept; `rotation` fits with matrix `R_z(π)` |
| H3b | four pairs of `M = B_x(1/2) · R_z(π)` (proper orthochronous with eigenvalue -1), query `2,1,1,1` | answered `2,1,-1,1`, norm kept; `lorentz` fits |
| H3c | two pairs `1,0,0,0 -> 1,0,0,0` and `0,1,0,0 -> 0,-1,0,0`, query `2,1,0,0` | refused (not answered) with an ask; no answer |
| H4a | pairs of the spatial shear `e_2 -> e_1 + e_2` with `e_0,e_1,e_3` fixed, query `2,1,1,0` | refused as unfit; no answer |
| H4b | case H2a pairs, query `0,0,0,1` outside the span | refused outside the span with an ask; no answer |
| H4c | one pair `1,0,0,0 -> 5/3,4/3,0,0`, query `2,1,0,0` | refused (not answered) with an ask; no answer |

## 3. Marks declared before code

| mark | what it measures | how it is measured |
|---|---|---|
| **H1** | improper families fit and answer: cases H1a-H1d answer the exact declared rationals with 0 wrong and keep `E^2-px^2-py^2-pz^2`; the named component fits | `full_report()` and the focused tests |
| **H2** | units families fit and answer: cases H2a-H2b answer the exact declared rationals with 0 wrong and scale the Minkowski norm by `s^2`; the irrational-scale case H2c is refused | `full_report()` and the focused tests |
| **H3** | eigenvalue -1 maps: cases H3a-H3b answer the exact declared rationals with 0 wrong; the two-pair parity-like set H3c is refused with an ask, not answered | `full_report()` and the focused tests |
| **H4** | refusal safety: shear (H4a), outside the span (H4b) and one pair (H4c) are refused with a reason or an ask; 0 wrong | `full_report()` and the focused tests |
| **H5** | integrity and routing: the Phase 590 report still meets G1-G5 with its cases unchanged under `PHASE_590_FAMILIES`; 1+2 and 1+1 routing unchanged; 0 float sites in the changed module; 5 focused tests pass; no stored measurement re-taken, no held check, no Lean build or Lean claim | `full_report()`, the focused tests and the record |

**Declared before code.** Marks H1-H5 and cases H1a-H4c were declared before any full-family code, report or test existed. **Yes.** All 5 marks hold: H1-H5 met.

**Result (measured 1 January 2027).** Cases H1a-H1d answer `2,1,-1,-1`, `-2,1,1,1`, `-2,-1,-1,-1` and `2,1,1,-1` with the Minkowski norm kept and the named component fitting. Cases H2a-H2b answer `28/3,26/3,0,0` and `4,-2,-2,0` with the Minkowski norm scaled by 4; the irrational-scale case H2c is refused. Cases H3a-H3b answer `2,-1,-1,0` and `2,1,-1,1`, with the `rotation` family fitting the π rotation matrix and the `lorentz` family fitting the eigenvalue -1 proper map; the two-pair set H3c is refused with an ask. The shear H4a is refused as unfit, the outside-span H4b and one-pair H4c refusals carry an ask, and the wrong-answer count is 0. The Phase 590 report still meets all marks G1-G5 with its cases unchanged under `PHASE_590_FAMILIES`, the exactness scan finds 0 float sites, and the 5 focused tests pass.

## 4. What this study does not claim

* It does not settle gate G3 (the tax spectrum); it does not test the TAX refractive-index law and runs no calibration measurement.
* It does not change the 1+2 or 1+1 families, their outputs or any conversation rule.
* It does not re-take any stored measurement, run any held check or claim Lean verification; no Lean file is added for this round (Q-003).

## 5. Files and status

* Changed module: `src/glm_universal/reasoning/frame_three_plus_one.py`.
* Tests: `src/glm_universal/tests/test_frame_three_plus_one_full.py` (5 tests pass).
* Prior study: `studies/FRAME_THREE_PLUS_ONE_STUDY.md`.
* This study: `studies/FRAME_THREE_PLUS_ONE_FULL_STUDY.md` and `studies/FRAME_THREE_PLUS_ONE_FULL_STUDY.yaml`.
