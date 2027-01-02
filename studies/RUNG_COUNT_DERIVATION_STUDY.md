# Typed planner ordinary norm-family rung count: count derived from generated rungs

## Tier 0 — the coarse read

**Question.** On ordinary count questions for the rungs of the norm family — recall `table` on both probe wordings, three held-out paraphrases and one stress row, all read by the typed planner's `count` plan and answering 25 — can the typed planner derive the count from the generated `norm_family.family_rungs()` keys through the declared bases and scaling rule, with the existing `count`/`rungs` field plan agreeing, an exact integer, unchanged refusals, no new wrong answers, and the projected reach, reader, plan and held-out counts checked against the baseline before pre-registration?

**Verdict.** Pre-registered only; no code edit and no measurement in this round.

**Deciding figure.** Pre-registered counts checked against the live baseline: live reach 33 correct, 0 wrong, 1 refused of 34 and 34/34 stable on both sides; canonical `by_reader` typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1; paraphrased the same; canonical `by_faculty` derive 23 / table 7, paraphrased derive 23 / table 7; `plans_named` 31/31; `by_frame` count 1 canonical and 1 paraphrased. Projection after the change: reach totals unchanged 33/0/1 with 34/34 stable; reader counts unchanged typed planner 30/1 refused, nl composition 2, grammar 1 on both sides because the two target probe wordings already read by the typed planner; `by_faculty` derive 24 / table 6 on both sides; `plans_named` 31/31 unchanged; `by_frame` count 1 replaced by rung-count 1 on both sides; probe `prog-count` canonical and paraphrase move from `count`/table to `rung-count`/derive at value 25; held-out language live split baseline 87 answers (derive 48 / table 32 / no plan 7), 3 refused, 89/90 with only the iron catch test wrong; projection 87 answers (derive 51 / table 29 / no plan 7), 3 refused, score unchanged 89/90; stress `s-rungs-ladder` table to derive at 25.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.reach_on_the_question_path`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 617 pre-registration only, before any runtime edit or target measurement).*

## 1. What this study pre-registers

Pre-registered only; no runtime code is edited and no target row is measured in this round (D13). This study continues D-035 item (2): reduce the no-plan and recall answers on ordinary questions by extending the typed planner wherever a derivation is licensed, without changing the fixed 30-task key, `derivation_tasks.py` or `derive_tasks.py`.

The baseline on the current tree, before any edit in this round:

| measure | baseline |
|---|---|
| reach canonical, live | 33 correct, 0 wrong, 1 refused of 34; paraphrased same; 34 of 34 stable; grammar alone 2 correct, 1 wrong, 31 refused |
| reach canonical readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach paraphrased readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach canonical `by_faculty` | derive 23, table 7; 4 with no typed plan (2 nl composition, 1 grammar, 1 refused source-refusal) |
| reach paraphrased `by_faculty` | derive 23, table 7; 4 with no typed plan |
| reach `plans_named` | 31 canonical, 31 paraphrased |
| reach `by_frame` canonical | `count` 1 (only `prog-count`); paraphrased the same |
| probe `prog-count` (live) | canonical and paraphrase: surface `planner`, reader `typed planner`, plan `count`, faculty `table`, value `25`, answer `rungs of glm_universal.substrate.norm_family.completeness = 25 -- from the function table (function), read as it is held; nothing on this path computes it` |
| held-out language live split (not a stored retake) | 90 items (paraphrases 60 + compositions 30), 87 answered: derive 48, table 32, no plan 7, 3 refused; 86 correct + 3 correct refusals = 89/90 with only the iron catch test wrong (D-021) |
| held-out `prog-count` rows (live) | `p-prog-count-1` `how many rungs are in the norm family?`, `p-prog-count-2` `what is the number of rungs of the norm family?`, `p-prog-count-3` `the norm family has how many rungs?`: plan `count`, faculty `table`, reader `typed planner`, value `25`, all correct |
| stress rung row (live) | `s-rungs-ladder` `how many rungs does the norm family ladder have?`: plan `count`, faculty `table`, reader `typed planner`, value `25`, correct |
| count refusal controls (live) | `how many rungs does the triangle have?`: no plan, grammar refusal; `count the rungs of silence`: no plan, grammar refusal; `how many rungs does the norm family have at max_log2 5?`: school plan refused, 0 answered |
| generated count (live) | `norm_family.family_rungs()` returns 25 keys; `norm_family.completeness()["rungs"]` is 25 |
| fixed 30-task key and wider benchmark | unchanged (6/6 solvable exact, 24/24 controls held; `WIDER_DERIVATION_STUDY` 6/6 marks met) |
| stored scored sets (22 December 2026) | unchanged (not retaken, Q-002) |
| language harvest pins | 1,914 records and 579 YAML before this study manifest; this manifest adds one YAML record |

### Projected counts checked against the baseline before pre-registration

The class is exactly two reach probe texts (`prog-count` canonical and paraphrase) and four held-out language texts (`p-prog-count-1`, `p-prog-count-2`, `p-prog-count-3`, `s-rungs-ladder`). All six are already read by the typed planner on the `count` frame and answer 25 from the function table. The projection reads each affected row from the baseline above:

| measure | baseline | projected | why |
|---|---|---|---|
| reach totals | 33 correct, 0 wrong, 1 refused; 34/34 stable | unchanged | same six target answers, same correct verdicts; no other row matches the new frame |
| `by_reader` canonical and paraphrased | typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 | unchanged on both sides | both probe wordings already use the typed planner; the change moves the plan and faculty inside that reader, not the reader |
| `by_faculty` canonical and paraphrased | derive 23 / table 7 / 4 no plan | derive 24 / table 6 / 4 no plan on both sides | one `prog-count` row on each side moves table to derive |
| `plans_named` | 31 canonical, 31 paraphrased | 31/31 unchanged | both rows already carry a plan; the plan name changes, not whether one is named |
| `by_frame` canonical and paraphrased | `count` 1 on each side | `count` 0, `rung-count` 1 on each side | the one count plan on each side is replaced by the licensed derive plan |
| probe `prog-count` plan and faculty | `count` / table, 25 | `rung-count` / derive, 25 | predicted exactly; no reader count changes |
| held-out language split | 87 answers: derive 48, table 32, no plan 7; 3 refused | 87 answers: derive 51, table 29, no plan 7; 3 refused | three held-out rows `p-prog-count-1/2/3` move table to derive; no plan and refused rows do not change |
| held-out score | 89/90, only iron catch wrong | 89/90 unchanged, only iron catch wrong | all three rows already answer 25 correctly |
| stress `s-rungs-ladder` | `count` / table, 25 | `rung-count` / derive, 25 | same one-row move inside the stress set |

## 2. The extension declared before code

`substrate/norm_family.py` generates the family's rungs from the declared bases (`Z`, `D`, `A`, `B`, `C`), the declared scaling rule and `MAX_LOG2 = 11`. `family_rungs()` returns the 25 generated keys; `completeness()` computes `"rungs": len(family_rungs(max_log2))` but the typed planner currently answers the count through the field frame's `count` plan, which reads the function-table field `rungs` as recall (faculty `table`).

The extension adds one typed planner frame, `rung-count`, placed before `field`, that reads the ordinary count wordings for the norm family's rungs and computes the count directly from the generated `norm_family.family_rungs()` keys. The computation is exact integer arithmetic, imports only the declared `norm_family` module, and checks the existing field surface's `rungs` value of `glm_universal.substrate.norm_family.completeness` for agreement. The plan's value is the exact integer `25`; the answer says the count is derived from the generated family rungs and names the bases, scaling and bound. The existing `count`/`rungs` field plan remains an independent candidate and agrees on the value. The frame matches the four declared counting shapes already used by the field reader for the norm family (probe canonical and paraphrase, three held-out paraphrases, and the stress row with its trailing `ladder` word), and does not match rows or fields outside the norm family's `rungs`.

## 3. Marks declared before code

* **P1 — pre-registration before edit.** This study, its manifest, the register rows and the study census pins are committed before any runtime edit or target measurement. The projected counts above are read from the live baseline before the edit.
* **P2 — target values exact and agreeing.** The six declared target rows answer `25` with first licensed plan `rung-count`, reader `typed planner`, faculty `derive`, 0 wrong: `prog-count` canonical and paraphrase, `p-prog-count-1`, `p-prog-count-2`, `p-prog-count-3`, and `s-rungs-ladder`. Four new wordings answer `25` with the same plan: `how many rungs are there in the norm family?`, `what is the number of rungs in the norm family?`, `count the rungs of the norm family ladder`, and `the norm family ladder has how many rungs?`. On every target row the existing `count` field plan is still licensed and agrees on `25`. No non-target answer changes.
* **P3 — refusals held and no false match.** `how many rungs does the triangle have?` and `count the rungs of silence` get no `rung-count` plan and stay refused with 0 answered. `how many rungs does the norm family have at max_log2 5?` keeps its current refused school reading and gets no `rung-count` plan (0 answered). `_compute_rung_count(session, "silence", "rungs")` is refused with the row named, and `_compute_rung_count(session, "glm_universal.substrate.norm_family.completeness", "gaps")` is refused with the field named.
* **P4 — reach projection exact.** Reach is 33 correct, 0 wrong and 1 refused on both canonical and paraphrased sides, 34/34 stable; canonical `by_surface` is planner 33/0/1; canonical and paraphrased `by_reader` are typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 (unchanged, as projected); `by_faculty` is derive 24 / table 6 / 4 no plan on both sides; `plans_named` is 31/31; `by_frame` replaces `count` 1 with `rung-count` 1 on both sides; probe `prog-count` on both wordings is surface `planner`, reader `typed planner`, plan `rung-count`, faculty `derive`, value `25`.
* **P5 — held-out language and non-target answers unchanged except the class.** Held-out language live split is 87 answers: derive 51, table 29, no plan 7; 3 refused; scoring stays 86 correct + 3 correct refusals = 89/90 with only the iron catch test wrong (D-021). The three held-out `p-prog-count-1/2/3` rows are correct with plan `rung-count` and faculty `derive`; stress `s-rungs-ladder` is correct 25 with `rung-count`/derive; every other held-out and stress row keeps its previous verdict, reader, plan, faculty and body.
* **P6 — scope and checks.** The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and the recorded wider benchmark rows are unchanged; stored scored sets are unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build is run. Focused tests pass: `test_semantic_plan.py`, `test_source_refusal.py`, `test_derive_dashboard.py`, `test_nl_composition.py` (after levelling the language harvest pins from 1,914 records / 579 YAML to 1,915 / 580 for this manifest and refreshing the module report) and `test_wiring_round.py -k availability`; `tools dates`, `tools brief --check` and `git diff --check` exit 0; `typed_plans.json` and the `nl_composition_study.json` module report are refreshed; study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and `DIGEST.md` are updated.

## 4. Controls and exact protocol

1. Commit the pre-registration: this file, its manifest, `WORK.yaml`, `STATUS.md` and the study census pins in `test_wiring_round.py`.
2. Implement `_compute_rung_count`, `frame_rung_count`, the `rung-count` compute branch and its place before `field` in `FRAMES` in `runtime/semantic_plan.py`.
3. Run the target and control questions through `route`, and check candidate plans, licensed outcomes and agreement with the existing `count` field plan. Measure live reach with `derive_dashboard.reach_on_the_question_path`, the held-out language split on `PARAPHRASES + COMPOSITIONS`, and the stress rung row on `STRESS`.
4. Refresh `typed_plans.json` with `tools plans --write`, level the language harvest pins for the new manifest and refresh the `nl_composition_study.json` module report (module caches, not scored-set retakes).
5. Update the tests, record the result in §7, set the manifest marks, and update the register, status, system, paper, master plan and digest. Run the focused tests and the dates, brief and diff checks.

## 5. What would count against

* A wrong target value or any new wrong answer.
* A target row whose existing `count` field plan disagrees with the derived count.
* A `by_reader`, `by_faculty`, `by_frame`, `plans_named`, held-out or stress figure that differs from the projection above; any difference is recorded as a missed mark and not amended after measurement (D13).
* A refusal control answered, or an unrelated question's reader, plan, faculty or body changed.
* An edit to the fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` or the recorded wider benchmark rows; a stored scored-set retake; a held check or Lean claim.

## 6. Files and scope

* `studies/RUNG_COUNT_DERIVATION_STUDY.md`, `studies/RUNG_COUNT_DERIVATION_STUDY.yaml`
* `src/glm_universal/runtime/semantic_plan.py`
* `src/glm_universal/reasoning/_data/typed_plans.json`
* `src/glm_universal/reasoning/nl_composition_tasks.py`, `src/glm_universal/reasoning/_data/nl_composition_study.json` (language harvest pins and module report only)
* `src/glm_universal/tests/test_semantic_plan.py`, `test_derive_dashboard.py`, `test_source_refusal.py`, `test_nl_composition.py`, `test_wiring_round.py`
* `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, `MASTER_PLAN.md`, `studies/GLM_ACADEMIC_PAPER.md`, `DIGEST.md`

Out of scope: `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py`, the stored scored sets, held checks, and Lean.

## 7. Result

Not measured yet.
