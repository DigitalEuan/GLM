# Typed planner ordinary element group-block questions: category derived from periodic position

## Tier 0 — the coarse read

**Question.** On ordinary element group-block questions — recall `table` on both probe wordings, six held-out paraphrases and one stress row, all read by the typed planner's `field` plan and answering the element's `group_block` category — can the typed planner derive that category from the element's declared atomic number `z` and periodic position through an exact classification rule, with the existing `group_block` field plan agreeing, unchanged refusals, no new wrong answers, and the projected reach, reader, plan and held-out counts checked against the baseline before pre-registration?

**Verdict.** Measured 2 January 2027 (Phase 619): all six marks G1–G6 are met. The typed planner's `group-block` plan derives an element's `group_block` category from its declared atomic number `z` through `periodic_table.position_of` and the exact lanthanide/actinide and staircase rule, without reading the stored `group_block` field. All nine declared target rows and four new wordings answer the exact category string with the first licensed plan `group-block`, reader `typed planner`, faculty `derive`, 0 wrong, and the existing `group_block` field plan still licenses the same value on every target row. The triangle and silence controls stay refused and get no `group-block` plan. The rule matches all 118 element categories. Every count projected from the baseline before pre-registration matched exactly: reach stays 33 correct, 0 wrong, 1 refused on both sides with 34/34 stable; the reader split stays typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 on both sides; `by_faculty` becomes derive 26 / table 4 on both sides; `plans_named` stays 31/31; `by_frame` drops `field` from 4 to 3 and adds `group-block` 1 on both sides; the held-out language live split becomes 87 answers: derive 60, table 20, no plan 7, 3 refused, scoring 89/90 with only the iron catch test wrong; stress `s-block-iron` answers `Transition metal` with `group-block`/derive. The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, wider benchmark rows and stored scored sets are unchanged.

**Deciding figure.** 6 of 6 marks met (G1–G6): live reach 33/34 correct, 0 wrong, 1 refused and 34/34 stable on both sides; `by_surface` planner 33/0/1 both sides; `by_reader` typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 both sides; `by_faculty` derive 26 / table 4 / 4 no plan both sides; `plans_named` 31/31; `by_frame` `field` 3 and `group-block` 1 both sides; nine declared target rows and four new wordings all exact with `group-block`/derive and the field plan agreeing, 0 wrong; refusal controls triangle and silence stay refused with no `group-block` plan; held-out language live split 87 answers derive 60 / table 20 / no plan 7, 3 refused, 89/90 with only the iron catch test wrong; rule matches all 118 element categories; focused tests 158 passed with 17 subtests and wiring availability 1 passed.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.reach_on_the_question_path`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 619 pre-registration only, before any runtime edit or target measurement). Last altered 2 January 2027 (Phase 619 measurement: `group-block` plan implemented in `runtime/semantic_plan.py`, measured against G1–G6; all six marks met and every pre-registered count matched the live measurement exactly; focused tests pass after language harvest pins were leveled to the live 1,917 records and 582 YAML; no stored scored-set retake, held check or Lean build).*

## 1. What this study pre-registers

Pre-registered only; no runtime code is edited and no target row is measured in this round (D13). This study continues D-035 item (2): reduce the no-plan and recall answers on ordinary questions by extending the typed planner wherever a derivation is licensed, without changing the fixed 30-task key, `derivation_tasks.py` or `derive_tasks.py`.

The baseline on the current tree, before any edit in this round:

| measure | baseline |
|---|---|
| reach canonical, live | 33 correct, 0 wrong, 1 refused of 34; paraphrased same; 34 of 34 stable; grammar alone 2 correct, 1 wrong, 31 refused |
| reach canonical readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach paraphrased readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach canonical `by_faculty` | derive 25, table 5; 4 with no typed plan (2 nl composition, 1 grammar, 1 refused source-refusal) |
| reach paraphrased `by_faculty` | derive 25, table 5; 4 with no typed plan |
| reach `plans_named` | 31 canonical, 31 paraphrased |
| reach `by_frame` canonical and paraphrased | `field` 4 on each side; `returns-derive` 1 and `rung-count` 1 on each side |
| probe `chem-group` (live) | canonical `which block of the periodic table is chlorine in?` and paraphrase `what block does chlorine belong to?`: surface `planner`, reader `typed planner`, plan `field`, faculty `table`, value `Halogen`; answer says the value is read from the element table as held |
| held-out language live split (not a stored retake) | 90 items (paraphrases 60 + compositions 30), 87 answered: derive 54, table 26, no plan 7, 3 refused; 86 correct + 3 correct refusals = 89/90 with only the iron catch test wrong (D-021) |
| held-out group-block rows (live) | `p-chem-group-1` `what block is chlorine in?`, `p-chem-group-2` `which group does chlorine belong to?`, `p-chem-group-3` `what kind of element is chlorine?`: plan `field`, faculty `table`, value `Halogen`, correct; `c-block-sodium` `which block of the periodic table is sodium in?`: value `Alkali metal`; `c-block-neon` `what group does neon belong to?`: value `Noble gas`; `c-block-fluorine` `which block is fluorine in?`: value `Halogen`; all correct |
| stress group-block row (live) | `s-block-iron` `which block is iron in?`: plan `field`, faculty `table`, reader `typed planner`, value `Transition metal`, correct |
| group-block refusal controls (live) | `which block is the triangle in?` and `what kind of element is silence?` get no plan and are refused by the grammar; `what is the atomic weight of carbon?` keeps its `field`/table reading |
| periodic position rule (live pre-check) | `periodic_table.position_of(z)` from `z` and `PERIOD_BOUNDS`, with the lanthanide range 57..71 and actinide range 89..103 and the p-block staircase, matches the register's `group_block` value for all 118 elements with 0 mismatches |
| fixed 30-task key and wider benchmark | unchanged (6/6 solvable exact, 24/24 controls held; `WIDER_DERIVATION_STUDY` 6/6 marks met) |
| stored scored sets (22 December 2026) | unchanged (not retaken, Q-002) |
| language harvest pins | 1,916 records and 581 YAML before this study manifest; this manifest adds one YAML record |

### Projected counts checked against the baseline before pre-registration

The class is exactly two reach probe texts (`chem-group` canonical and paraphrase), six held-out language texts (`p-chem-group-1/2/3`, `c-block-sodium`, `c-block-neon`, `c-block-fluorine`) and one stress text (`s-block-iron`). All nine are already read by the typed planner on the `field` frame for the element row's `group_block` field. The projection reads each affected row from the baseline above:

| measure | baseline | projected | why |
|---|---|---|---|
| reach totals | 33 correct, 0 wrong, 1 refused; 34/34 stable | unchanged | same target answers, same correct verdicts; no other row matches the new frame |
| `by_reader` canonical and paraphrased | typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 | unchanged on both sides | both probe wordings already use the typed planner; the change moves the plan and faculty inside that reader, not the reader |
| `by_faculty` canonical and paraphrased | derive 25 / table 5 / 4 no plan | derive 26 / table 4 / 4 no plan on both sides | one `chem-group` row on each side moves table to derive |
| `plans_named` | 31 canonical, 31 paraphrased | 31/31 unchanged | both rows already carry a plan; the plan name changes, not whether one is named |
| `by_frame` canonical and paraphrased | `field` 4 on each side | `field` 3, `group-block` 1 on each side | the one group-block field plan on each side is replaced by the licensed derive plan |
| probe `chem-group` plan and faculty | `field` / table, `Halogen` | `group-block` / derive, `Halogen` | predicted exactly; no reader count changes |
| held-out language split | 87 answers: derive 54, table 26, no plan 7; 3 refused | 87 answers: derive 60, table 20, no plan 7; 3 refused | six held-out group-block rows move table to derive; no plan and refused rows do not change |
| held-out score | 89/90, only iron catch wrong | 89/90 unchanged, only iron catch wrong | all six rows already answer the element category correctly |
| stress `s-block-iron` | `field` / table, `Transition metal` | `group-block` / derive, `Transition metal` | same one-row move inside the stress set |

## 2. The extension declared before code

`reasoning/periodic_table.py` gives every atomic number `Z` its period, group and block from `Z` and the declared `PERIOD_BOUNDS`. The element register also stores a `group_block` category (`Halogen`, `Metalloid`, ...). The typed planner currently answers group-block questions through the `field` frame, which reads the stored `group_block` value as recall (faculty `table`).

The extension adds one typed planner frame, `group-block`, placed before `field`, that reads the ordinary group-block wordings and computes the category from the row's declared atomic number `z`, without reading the stored `group_block` field. The exact classification rule is:

* Lanthanide when `57 <= z <= 71`; Actinide when `89 <= z <= 103` (these ranges include Lu at 71 and Lr at 103, which `position_of` places in block d).
* Otherwise take `position_of(z)` with period, group and block:
  * block `s`: `z = 1` is Nonmetal; group 18 is Noble gas; group 1 is Alkali metal; group 2 is Alkaline earth metal.
  * block `d`: Transition metal.
  * block `f`: period 6 is Lanthanide; period 7 is Actinide.
  * block `p`: group 18 is Noble gas; group 17 is Halogen; group 13 is Metalloid in period 2 and Post-transition metal otherwise; group 14 is Nonmetal in period 2, Metalloid in periods 3 and 4, and Post-transition metal otherwise; group 15 is Nonmetal in periods 2 and 3, Metalloid in periods 4 and 5, and Post-transition metal otherwise; group 16 is Nonmetal in periods 2, 3 and 4, Metalloid in periods 5 and 6, and Post-transition metal in period 7.
* Any position outside these rules is refused.

The rule was checked before pre-registration against all 118 register rows: 0 mismatches. The computation reads `z` through the field surface, calls `periodic_table.position_of`, applies the rule, and returns the exact category string. A wrong field name is refused with the field named, and a row without a declared atomic number is refused with the row named. The existing `group_block` field plan remains an independent candidate and agrees on the value.

The frame matches the ordinary group-block wordings already used by the field reader: `which/what block/group ... is/does ROW in/belong to`, `what kind of element is ROW`, `what is the block/group/family/kind of element of/for ROW`, `ROW's block/group/family/kind of element`, and `what block/group/family/kind of element does ROW have`. Rows whose field is not `group_block` keep no `group-block` plan.

## 3. Marks declared before code

* **G1 — pre-registration before edit.** This study, its manifest, the register rows and the study census pins are committed before any runtime edit or target measurement. The projected counts above are read from the live baseline before the edit.
* **G2 — target values exact and agreeing.** The nine declared target rows answer the exact category string with first licensed plan `group-block`, reader `typed planner`, faculty `derive`, 0 wrong: `chem-group` canonical and paraphrase (`Halogen`), `p-chem-group-1/2/3` (`Halogen`), `c-block-sodium` (`Alkali metal`), `c-block-neon` (`Noble gas`), `c-block-fluorine` (`Halogen`), and `s-block-iron` (`Transition metal`). Four new wordings answer with the same plan: `what is the block of iron?` (`Transition metal`), `what is the family of neon?` (`Noble gas`), `what block does carbon have?` (`Nonmetal`), and `sodium's group?` (`Alkali metal`). On every target row the existing `group_block` field plan is still licensed and agrees on the same value. The classification rule matches all 118 element categories on the live register. No non-target answer changes.
* **G3 — refusals held and no false match.** `which block is the triangle in?` and `what kind of element is silence?` get no `group-block` plan and stay refused with 0 answered. `_compute_group_block(session, "silence", "group_block")` is refused with the row named, and `_compute_group_block(session, "chlorine", "atomic_weight_u")` is refused with the field named. `what is the atomic weight of carbon?` keeps its `field`/table reading with no `group-block` plan.
* **G4 — reach projection exact.** Reach is 33 correct, 0 wrong and 1 refused on both canonical and paraphrased sides, 34/34 stable; canonical `by_surface` is planner 33/0/1; canonical and paraphrased `by_reader` are typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 (unchanged, as projected); `by_faculty` is derive 26 / table 4 / 4 no plan on both sides; `plans_named` is 31/31; `by_frame` replaces one `field` with `group-block` on both sides; probe `chem-group` on both wordings is surface `planner`, reader `typed planner`, plan `group-block`, faculty `derive`, value `Halogen`.
* **G5 — held-out language and non-target answers unchanged except the class.** Held-out language live split is 87 answers: derive 60, table 20, no plan 7; 3 refused; scoring stays 86 correct + 3 correct refusals = 89/90 with only the iron catch test wrong (D-021). The six held-out group-block rows are correct with plan `group-block` and faculty `derive`; stress `s-block-iron` is correct `Transition metal` with `group-block`/derive; every other held-out and stress row keeps its previous verdict, reader, plan, faculty and body.
* **G6 — scope and checks.** The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and the recorded wider benchmark rows are unchanged; stored scored sets are unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build is run. Focused tests pass: `test_semantic_plan.py`, `test_source_refusal.py`, `test_derive_dashboard.py`, `test_nl_composition.py` (after levelling the language harvest pins from 1,916 records / 581 YAML to 1,917 / 582 for this manifest and refreshing the module report) and `test_wiring_round.py -k availability`; `tools dates`, `tools brief --check` and `git diff --check` exit 0; `typed_plans.json` and the `nl_composition_study.json` module report are refreshed; study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and `DIGEST.md` are updated.

## 4. Controls and exact protocol

1. Commit the pre-registration: this file, its manifest, `WORK.yaml`, `STATUS.md` and the study census pins in `test_wiring_round.py`.
2. Implement `_group_block_category` / `_compute_group_block`, `frame_group_block`, the `group-block` compute branch and its place before `field` in `FRAMES` in `runtime/semantic_plan.py`.
3. Run the target and control questions through `route`, and check candidate plans, licensed outcomes and agreement with the existing `group_block` field plan. Measure live reach with `derive_dashboard.reach_on_the_question_path`, the held-out language split on `PARAPHRASES + COMPOSITIONS`, and stress `s-block-iron` on `STRESS`.
4. Refresh `typed_plans.json` with `tools plans --write`, level the language harvest pins for the new manifest and refresh the `nl_composition_study.json` module report (module caches, not scored-set retakes).
5. Update the tests, record the result in §7, set the manifest marks, and update the register, status, system, paper, master plan and digest. Run the focused tests and the dates, brief and diff checks.

## 5. What would count against

* A wrong target value or any new wrong answer.
* A target row whose existing `group_block` field plan disagrees with the derived category.
* A `by_reader`, `by_faculty`, `by_frame`, `plans_named`, held-out or stress figure that differs from the projection above; any difference is recorded as a missed mark and not amended after measurement (D13).
* A refusal control answered, or an unrelated question's reader, plan, faculty or body changed.
* An edit to the fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` or the recorded wider benchmark rows; a stored scored-set retake; a held check or Lean claim.

## 6. Files and scope

* `studies/GROUP_BLOCK_DERIVATION_STUDY.md`, `studies/GROUP_BLOCK_DERIVATION_STUDY.yaml`
* `src/glm_universal/runtime/semantic_plan.py`
* `src/glm_universal/reasoning/_data/typed_plans.json`
* `src/glm_universal/reasoning/nl_composition_tasks.py`, `src/glm_universal/reasoning/_data/nl_composition_study.json` (language harvest pins and module report only)
* `src/glm_universal/tests/test_semantic_plan.py`, `test_derive_dashboard.py`, `test_source_refusal.py`, `test_nl_composition.py`, `test_wiring_round.py`
* `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, `MASTER_PLAN.md`, `studies/GLM_ACADEMIC_PAPER.md`, `DIGEST.md`

Out of scope: `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py`, the stored scored sets, held checks, and Lean.

## 7. Result

Measured 2 January 2027 (Phase 619), after pre-registration commit `4ca5b340` (D13). Outcome: **all six marks met (G1–G6)**; every projected count matched the live measurement exactly.

* **G1 — met.** This study, its manifest, `WORK.yaml`, `STATUS.md` and the study census pins in `test_wiring_round.py` were committed before any runtime edit or target measurement (commit `4ca5b340`). The projected counts in §1 were read from the live baseline before the edit.
* **G2 — met.** The nine declared target rows answer the exact category string with first licensed plan `group-block`, reader `typed planner`, faculty `derive`, 0 wrong: `chem-group` canonical (`which block of the periodic table is chlorine in?`) and paraphrase (`what block does chlorine belong to?`), `p-chem-group-1` (`what block is chlorine in?`), `p-chem-group-2` (`which group does chlorine belong to?`), `p-chem-group-3` (`what kind of element is chlorine?`) all answer `Halogen`; `c-block-sodium` (`which block of the periodic table is sodium in?`) answers `Alkali metal`; `c-block-neon` (`what group does neon belong to?`) answers `Noble gas`; `c-block-fluorine` (`which block is fluorine in?`) answers `Halogen`; `s-block-iron` (`which block is iron in?`) answers `Transition metal`. The four new wordings also answer with `group-block`/derive: `what is the block of iron?` (`Transition metal`), `what is the family of neon?` (`Noble gas`), `what block does carbon have?` (`Nonmetal`), and `sodium's group?` (`Alkali metal`). On every target row the existing `group_block` field plan is licensed and agrees on the same value. The classification rule matches all 118 element categories on the live register. No non-target answer changes.
* **G3 — met.** `which block is the triangle in?` and `what kind of element is silence?` get no `group-block` plan, are refused by the grammar and answer nothing. `_compute_group_block(session, "silence", "group_block")` is refused with the row named, and `_compute_group_block(session, "chlorine", "atomic_weight_u")` is refused with the field named. `what is the atomic weight of carbon?` keeps its `field`/table reading with no `group-block` plan.
* **G4 — met.** Reach is 33 correct, 0 wrong and 1 refused on both sides, 34/34 stable; canonical `by_surface` is planner 33/0/1; canonical and paraphrased `by_reader` are typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1, exactly as projected; `by_faculty` is derive 26 / table 4 / 4 no plan on both sides; `plans_named` is 31/31; `by_frame` drops `field` from 4 to 3 and adds `group-block` 1 on both sides; probe `chem-group` on both wordings is surface `planner`, reader `typed planner`, plan `group-block`, faculty `derive`, value `Halogen`.
* **G5 — met.** Held-out language live split is 87 answers: derive 60, table 20, no plan 7; 3 refused; scoring is 86 correct plus 3 correct refusals = 89/90 with only the iron catch test wrong (D-021). The six held-out group-block rows are correct with plan `group-block` and faculty `derive`; stress `s-block-iron` is correct `Transition metal` with `group-block`/derive; every other held-out and stress row keeps its previous verdict, reader, plan, faculty and body.
* **G6 — met.** The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and the recorded wider benchmark rows are unchanged; stored scored sets are unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build was run. Focused tests pass: `test_semantic_plan.py`, `test_source_refusal.py`, `test_derive_dashboard.py` and `test_nl_composition.py` (158 passed, 17 subtests), and `test_wiring_round.py -k availability` (1 passed, 7 deselected); `tools dates`, `tools brief --check` and `git diff --check` exit 0. Study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and `DIGEST.md` are updated.

The typed planner cache `reasoning/_data/typed_plans.json` was refreshed with `python3 -m glm_universal.tools plans --write` after the `semantic_plan.py` change, because it is keyed by the source digest (digest `4ecd1d2f5836223457043493c249dfeb1220611957ddaf0a57a37cf1c2c3f55e`). The language harvest pins in `reasoning/nl_composition_tasks.py` and `test_nl_composition.py` were leveled from 1,916 records / 581 YAML to 1,917 / 582 for this study manifest, and the `nl_composition_study.json` module report was rewritten with `python3 -m glm_universal.reasoning.nl_composition`. Neither cache is a stored scored-set retake. The extension adds no float site (D7); the category is an exact string from the position rule.
