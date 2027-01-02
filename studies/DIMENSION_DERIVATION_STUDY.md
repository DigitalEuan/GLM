# Typed planner ordinary dimension questions: dimension derived from the declared unit

## Tier 0 — the coarse read

**Question.** On ordinary dimension questions for a named physical quantity — now no-plan on canonical and held-out wording and recall `table` on one paraphrase — can the typed planner derive the SI7 dimension from the row's declared unit string through the declared base-unit definitions and the exact unit parser, with the existing `dimension` field plan agreeing, exact values, unchanged refusals, no new wrong answers, and the reach probe, stored scored sets, fixed 30-task key and recorded wider benchmark rows unchanged?

**Verdict.** Pre-registered only; no code edit and no measurement in this round.

**Deciding figure.** Pre-registered: live reach canonical `by_reader` typed planner 29 correct / 0 wrong / 1 refused, nl composition 3, grammar 1; paraphrased typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1; canonical `by_faculty` derive 22 / table 7 / 5 with no typed plan, paraphrased derive 22 / table 8 / 4 with no typed plan; `plans_named` 30 canonical and 31 paraphrased; held-out language live split 87 answers: derive 43 / table 33 / no plan 11, 3 refused.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.reach_on_the_question_path`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 616 pre-registration only, before any runtime edit or target measurement).*

## 1. What this study pre-registers

Pre-registered only; no runtime code is edited and no target row is measured in this round (D13). This study continues D-035 item (2): reduce the no-plan and recall answers on ordinary questions by extending the typed planner wherever a derivation is licensed, without changing the fixed 30-task key, `derivation_tasks.py` or `derive_tasks.py`.

The baseline on the current tree, before any edit in this round:

| measure | baseline |
|---|---|
| reach canonical, live | 33 correct, 0 wrong, 1 refused of 34; paraphrased same; 34 of 34 stable; grammar alone 2 correct, 1 wrong, 31 refused |
| reach canonical readers | typed planner 29 correct, 0 wrong, 1 refused; nl composition 3; grammar 1 |
| reach paraphrased readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach canonical `by_faculty` | derive 22, table 7; 5 with no typed plan (2 nl composition, 1 grammar, 1 refused source-refusal, 1 no-plan dimension question counted as no typed plan) |
| reach paraphrased `by_faculty` | derive 22, table 8; 4 with no typed plan |
| reach `plans_named` | 30 canonical, 31 paraphrased |
| probe `phys-dimension` (live) | canonical surface `planner`, reader `nl composition`, no plan, faculty empty; paraphrased surface `planner`, reader `typed planner`, plan `dimension`, faculty `table`; both answer `force has dimension L M T^-2` or the stored field with value `L M T^-2` |
| held-out language live split (not a stored retake) | 90 items, 87 answers: derive 43, table 33, no plan 11, 3 refused; still 89/90 with only the iron catch test wrong (D-021) |
| dimension held-out rows (live) | `p-phys-dimension-1`, `p-phys-dimension-2`, `c-dim-energy`, `c-dim-pressure`: no plan, reader `nl composition`, correct values `L M T^-2`, `L M T^-2`, `L^2 M T^-2`, `L^-1 M T^-2`; `p-phys-dimension-3`: plan `dimension`, faculty `table`, value `L M T^-2` |
| dimension refusal controls (live) | `what is the dimension of silence?`: no typed plan, refused `no harvested definition`; `what is the dimension of carbon?`: no typed plan, refused `underivable: carbon has no harvested dimension` |
| fixed 30-task key and wider benchmark | unchanged (6/6 solvable exact, 24/24 controls held; `WIDER_DERIVATION_STUDY` 6/6 marks met) |
| stored scored sets (22 December 2026) | unchanged (not retaken, Q-002) |

## 2. The extension declared before code

The physics register declares every physical quantity with a `unit` string and a stored `dimension_si7`. `reasoning/units.py` already parses a unit string into exact EXT10 exponents from the ten stored base units and the declared derived-unit definitions (`N = kg*m/s^2`, `J = N*m`, `Pa = N/m^2` and the rest); `data_objects/physics.py` declares SI7 as the first seven EXT10 axes. The typed planner today only reads the stored `dimension` field with plan `dimension`, faculty `table`; canonical dimension questions are answered by the natural-language composition reader with no typed plan, and the held-out live split has four dimension answers with no plan and one with the recall plan.

The round adds a typed `dimension-derive` plan placed before `dimension` in the planner frame order:

1. **The frame.** `frame_dimension_derive` reads the same ordinary dimension shapes as `frame_dimension` (`what is/are the dimensions of X`, `give/give me/state the dimensions or dimensional formula of X`, `what dimensions does X have`) and grounds one named row that declares both a `unit` field and a `dimension_si7` field. It returns a `dimension-derive` compute plan with the row name and declared unit string; a row without a declared unit field, an unresolved name or a non-dimension phrase yields no plan.
2. **The computation.** `_compute_dimension_derivation` parses the declared unit string with `reasoning.units.parse_unit` into exact rational EXT10 exponents, checks that the unit is readable (an unreadable unit is refused with the unit named), takes the SI7 projection as the first seven EXT10 axes, and formats the value with `data_objects.physics.dimension_string(..., "SI7")`. The answer names the row, the declared unit, the parsed EXT10 vector and the derived SI7 value. All arithmetic is exact `Fraction`; no float is used (D7).
3. **The field agreement.** The existing `dimension` field plan stays and must license the same value on the target rows; the `dimension-derive` plan is placed before `dimension`, so the chosen plan is the derive plan. If the two licensed plans disagree, the licensing rule refuses.
4. **The router.** In `runtime/router.py` the natural-language composition reader runs before the typed planner for ordinary questions. A helper will skip that first reader only when the text has a dimension shape and the typed planner answers it with a licensed `dimension-derive` plan; every other natural-language composition question keeps its current reader and answer, and the refusal controls keep their current no-plan refusals.

No other ordinary question class changes. Questions whose answer is recall only (definitions, lexicon relations, register fields, source lookups) keep their existing readers and faculty.

## 3. Marks declared before code

| mark | met when |
|---|---|
| **P1** | this study and its manifest are committed, with the manifest census pins, before any runtime edit or target measurement |
| **P2** | dimension derivation: the five held-out language dimension rows answer with plan `dimension-derive`, faculty `derive`, values `L M T^-2` for `p-phys-dimension-1`, `p-phys-dimension-2` and `p-phys-dimension-3`, `L^2 M T^-2` for `c-dim-energy` and `L^-1 M T^-2` for `c-dim-pressure`, 0 wrong; four new questions `what is the dimension of velocity?`, `what is the dimension of acceleration?`, `what is the dimension of power?` and `what is the dimension of density?` answer `L T^-1`, `L T^-2`, `L^2 M T^-3` and `L^-3 M` with 0 wrong; the existing `dimension` field plan still licenses the same value for all nine rows and the first licensed outcome is `dimension-derive`; no non-target answer changes |
| **P3** | dimension refusal and no-plan controls: `what is the dimension of silence?` and `what is the dimension of carbon?` keep no typed dimension plan and stay refused with their existing reasons, 0 answered; `_compute_dimension_derivation` refuses an unreadable declared unit with the unit named; a non-dimension phrase gets no dimension-derive plan |
| **P4** | reach and held-out stability: reach canonical and paraphrased each 33 correct, 0 wrong, 1 refused, 34/34 stable; canonical `by_surface` planner 33 correct, 0 wrong, 1 refused and no frames answers; canonical `by_reader` typed planner 30 correct, 0 wrong, 1 refused, nl composition 2, grammar 1; paraphrased typed planner 31 correct, 0 wrong, 1 refused, nl composition 1, grammar 1; canonical `by_faculty` derive 23, table 7, 4 with no typed plan; paraphrased derive 23, table 7, 4 with no typed plan; `plans_named` 31 canonical and 31 paraphrased; probe `phys-dimension` canonical and paraphrased both surface `planner`, reader `typed planner`, plan `dimension-derive`, faculty `derive`; canonical `by_frame` gains `dimension-derive` 1 and paraphrased replaces `dimension` 1 with `dimension-derive` 1; held-out language live split 87 answers: derive 48, table 32, no plan 7, still 89/90 with only the iron catch test wrong (D-021) |
| **P5** | ordinary-path preservation: the four remaining natural-language composition answers (canonical nl composition 2, paraphrased nl composition 1) keep their readers, plans and bodies; the four derivation-law probe rows, prime-limit rows and all other probe rows keep their Phase 615 plan, faculty and answer figures except for the declared dimension rows; the stored scored sets are unchanged and not retaken (Q-002) |
| **P6** | invariants and closure: fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and recorded wider benchmark rows unchanged; no held check, cache census, pinned take, sign-off gate or Lean build; focused tests pass; `tools dates`, `tools brief --check` and `git diff --check` exit 0; study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and digest updated |

**Confident-wrong rule.** Any wrong answer on the five held-out dimension rows, the four new dimension rows or the reach probe fails the study as a whole. A miss is kept as a miss.

## 4. Controls and exact protocol

* The reach figures are read live through `derive_dashboard.reach_on_the_question_path`; the grammar-alone figure stays unchanged (2 correct, 1 wrong, 31 refused canonical; 31 stable).
* The held-out language figures are measured live by routing the 60 paraphrase items and 30 composition items in one session; this is not a stored scored-set retake. The stored reports stay as taken (22 December 2026).
* The new compute plan and the existing field plan are both run through `semantic_plan.plan_question`: both must license the same value on the nine target rows, and the first licensed outcome in frame order must be `dimension-derive`.
* The refusal controls are routed through `router.route` before and after: both keep no typed plan, stay refused, and keep their existing refusal reason.
* The focused tests are `test_semantic_plan.py` (new dimension tests), `test_derive_dashboard.py`, `test_source_refusal.py`, `test_nl_composition.py` and `test_wiring_round.py -k availability`; each touched file is checked.
* No held check, stored scored-set retake, cache write, iron catch change (D-021) or Lean verification is made (Q-002, Q-003).

## 5. What would count against

Any wrong answer, any changed non-target answer, any refusal control answered, any disagreement between the derive plan and the stored field plan, any stored report edited or retaken, any edit to the fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` or `wider_derivation_tasks.py`, or any float on the new path voids the affected mark. Changing the declared classes, marks, controls or counts after measurement begins voids the affected measurement (D13).

## 6. Files and scope

Pre-registration touches `studies/DIMENSION_DERIVATION_STUDY.md`, its manifest `studies/DIMENSION_DERIVATION_STUDY.yaml`, the active task card and platform row in `WORK.yaml`, `STATUS.md`, and the manifest census pins in `src/glm_universal/tests/test_wiring_round.py`. No runtime code, test code or measurement is written in this round.

The measurement round plans to edit `src/glm_universal/runtime/semantic_plan.py` (the `dimension-derive` frame, exact unit-derived SI7 computation and helper), `src/glm_universal/runtime/router.py` (skip the first natural-language composition reader only for an answered licensed `dimension-derive` plan), and the pins in `test_semantic_plan.py`, `test_derive_dashboard.py`, `test_source_refusal.py` and `test_wiring_round.py`; it records the result in §7.

## 7. Result

Not measured yet.
