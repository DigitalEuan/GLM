# Frame operators in 3+1 dimensions — exact rational Lorentz maps on four-component states

## Tier 0 — the coarse read

**Question.** Can `tool frame` work in 3+1 dimensions on exact rational four-component states `E,px,py,pz`, inferring a proper orthochronous Lorentz map (or a unit change, rotation or boost) from example pairs by exact rational arithmetic, keeping `E^2-px^2-py^2-pz^2`, and refusing every task it cannot decide, with no wrong answer and without moving any existing 1+2 or 1+1 answer?

**Verdict.** Yes, within the declared families and on the declared cases. `tool frame` now reads 3+1 states `E,px,py,pz` on exact rationals: a proper orthochronous Lorentz map is fitted by its Cayley form `M = (I + A)(I - A)^-1` with six rational parameters, from the linear equation `A (x + y) = y - x` each pair gives; the families identity, units, rotation, boost and lorentz answer the declared cases with 0 wrong and keep `E^2-px^2-py^2-pz^2`; an unfit (non-Lorentz or parity) pair set, a query outside the span of the demonstrations and an underdetermined fit are refused with a reason or an ask; 3-component and 2-component tasks are unchanged. All five declared marks G1-G5 are met, and 5 focused tests pass.

**Deciding figure.** 5 of 5 marks G1-G5 met: boost along x (u = 1/2) answers 14/3,13/3,0,0; rotation in the xy plane (r3 = 1/2) answers 0,6/5,8/5,0; the composition R_z * B_x answers 14/3,9/5,61/15,0 with `E^2-px^2-py^2-pz^2` held (2 against 2); a parity pair set is refused as unfit; a query outside the span of the inputs is refused with ask 2,0,1,0; a one-pair task is refused with ask 2,1,0,0; 0 wrong; 0 float sites; 5 focused tests pass.

**Recomputed by.** `glm_universal.reasoning.frame_three_plus_one.three_plus_one_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any 1+3 code, report or measurement exists; Phase 589). Last altered 1 January 2027 (Phase 590: measured result; marks G1-G5 met).*

## 1. What this study pre-registers

`WORK.yaml` keeps the `frame-operators` row open; Phase 587 held `tool frame`'s ask open in the conversation, and the row's next line names 3+1 dimensions. This study pre-registers exact rational frame operators on four-component states.

**Declared mechanism.**

1. New cold module `glm_universal/reasoning/frame_three_plus_one.py`: `parse_task(arg)` reads a task `E,px,py,pz -> E,px,py,pz ; ... ? E,px,py,pz` on exact rationals; a proper orthochronous map is fitted by its Cayley form `M = (I + A)(I - A)^-1` with `A` in the Lorentz Lie algebra written with six rational parameters (three boosts `b1,b2,b3` and three rotations `r1,r2,r3`), so each pair `x -> y` gives the linear equation `A (x + y) = y - x`; the declared families are `identity`, `units`, `rotation`, `boost` and `lorentz` (every proper orthochronous map whose Cayley form exists, which excludes maps with eigenvalue -1); the gate applies the span rule and the checked-family rule of `frame_plane.py`: a family counts as evidence only when it fits uniquely and its equations outnumber its parameters, a query outside the span of the demonstration inputs is refused with an ask, families that disagree are refused with the tied answers, families that agree but are not tested are refused as untested.
2. `glm_universal/runtime/toolbox.py` `_frame` routes a four-component task to `frame_three_plus_one.four_text`; every three-component task still goes to `frame_plane` and every two-component task to `frame_operators`, unchanged. No new tool, no new phrase opening, no change to the 1+2 or 1+1 output.
3. Refusals: an unfit task (no declared family fits), an improper or non-Lorentz map, a query outside the span of the inputs, an underdetermined fit and a tied fit are all refused with the reason; the layer gives no answer it cannot infer.
4. The cold report `three_plus_one_report()` computes the declared cases and marks G1-G5.

**Declared stored change.** No stored measurement is re-taken. If a changed module is named in a frozen record's `_SOURCES`, only that record's stored `source_digest` moves with the source and its payload stays as stored.

## 2. Declared cases

| case | turn or call | declared result |
|---|---|---|
| A | pairs `1,0,0,0 -> 5/3,4/3,0,0` and `0,1,0,0 -> 4/3,5/3,0,0` (boost along x, `u = 1/2`), query `2,1,0,0` | answered `14/3,13/3,0,0`, invariant `E^2-px^2-py^2-pz^2` held (3 against 3) |
| B | pairs `1,0,0,0 -> 1,0,0,0`, `0,1,0,0 -> 0,3/5,4/5,0` and `0,0,0,1 -> 0,0,0,1` (rotation in the xy plane, `r3 = 1/2`), query `0,2,0,0` | answered `0,6/5,8/5,0`, invariant held |
| C | three independent pairs of the map `M = R_z(r1 = 1/2) * B_x(u = 1/2)` and query `2,1,1,0` | answered with the exact rational output of `M`, invariant held (0 wrong) |
| D | pair set of a non-Lorentz (shear or parity) map | refused as unfit; no answer |
| E | case A's pairs with query `0,0,1,0` outside the span of the inputs (rank 2 of 4) | refused outside the span, with an ask input |
| F | one pair only, query `2,1,0,0` | refused (outside the span or undetermined), with an ask input; no answer |
| G | a 3-component task and a 2-component task | unchanged answers from `frame_plane` and `frame_operators` |

## 3. Marks declared before code

| mark | what it measures | how it is measured |
|---|---|---|
| **G1** | the families fit and answer: cases A, B and C answer the exact declared rationals with 0 wrong, and `E^2-px^2-py^2-pz^2` is kept on every answer | `three_plus_one_report()` and the focused tests |
| **G2** | refusal safety: unfit (case D), outside the span (case E), undetermined (case F) and tied fits are refused with a reason or an ask; 0 wrong | `three_plus_one_report()` and the focused tests |
| **G3** | routing: `tool frame` sends 4-component tasks to `frame_three_plus_one` and leaves 3-component and 2-component tasks unchanged (case G); no new tool or phrase opening | `three_plus_one_report()`, the toolbox census and the focused tests |
| **G4** | exactness: 0 float sites in the new module; focused tests pass | `reasoning.exactness.module_float_sites` and the focused tests |
| **G5** | integrity: no supplied byte edited; no stored measurement re-taken; no held check, Lean build or Lean claim; study, manifest, WORK.yaml and pins record the result | the focused tests and the record |

**Declared before code.** Marks G1-G5 were declared before any 1+3 code, report or test existed. **Yes.** All 5 marks hold: G1-G5 met.

## 4. What this study does not claim

* It does not settle what `κ` names or whether the tick budget is `27` or `24 + 8Q`; those stay open decisions of the `frame-operators` row.
* It does not test the TAX refractive-index law.
* It does not re-take any stored measurement, run any held check or claim Lean verification; no Lean file is added for this round (Q-003), and the 1+3 claims here are measurements on the declared cases, not a theorem.
* It does not change the 1+2 or 1+1 families, their outputs or any conversation rule.

## 5. Files and status

* New module: `src/glm_universal/reasoning/frame_three_plus_one.py`.
* Changed module: `src/glm_universal/runtime/toolbox.py` (`_frame` routing).
* Tests: `src/glm_universal/tests/test_frame_three_plus_one.py` (5 tests pass).
* Prior studies: `studies/FRAME_OPERATOR_STUDY.md`, `studies/FRAME_ASK_CONVERSATION_STUDY.md`, `studies/IMPROPER_FRAME_STUDY.md`.
* This study: `studies/FRAME_THREE_PLUS_ONE_STUDY.md` and `studies/FRAME_THREE_PLUS_ONE_STUDY.yaml`.
