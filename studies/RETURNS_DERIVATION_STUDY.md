# Typed planner ordinary returned-field questions: returned fields derived from the function source

## Tier 0 — the coarse read

**Question.** On ordinary program-behaviour questions asking what a declared function returns — recall `table` on both probe wordings, three held-out paraphrases, all read by the typed planner's `returns` plan and answering the function's field list — can the typed planner derive those returned field names from the return mapping in the declared function's source, with the existing `returns` field plan agreeing, unchanged refusals, no new wrong answers, and the projected reach, reader, plan and held-out counts checked against the baseline before pre-registration?

**Verdict.** Measured 2 January 2027 (Phase 618): all six marks R1–R6 are met. The typed planner's `returns-derive` plan derives the field names returned by each declared function surface from the return mapping written in that function's source, without executing it. All five declared target rows and three new wordings answer the exact returned field list with the first licensed plan `returns-derive`, reader `typed planner`, faculty `derive`, 0 wrong, and the existing `returns` field plan still licenses the same value on every target row. The silence control stays refused and gets no `returns-derive` plan. Every count projected from the baseline before pre-registration matched exactly: reach stays 33 correct, 0 wrong, 1 refused on both sides with 34/34 stable; the reader split stays typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 on both sides; `by_faculty` becomes derive 25 / table 5 on both sides; `plans_named` stays 31/31; `by_frame` replaces `returns` 1 with `returns-derive` 1 on both sides; the held-out language live split becomes 87 answers: derive 54, table 26, no plan 7, 3 refused, scoring 89/90 with only the iron catch test wrong. The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, wider benchmark rows and stored scored sets are unchanged.

**Deciding figure.** 6 of 6 marks met (R1–R6): live reach 33/34 correct, 0 wrong, 1 refused and 34/34 stable on both sides; `by_surface` planner 33/0/1 both sides; `by_reader` typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 both sides; `by_faculty` derive 25 / table 5 / 4 no plan both sides; `plans_named` 31/31; `by_frame` `returns` 0 and `returns-derive` 1 both sides; five declared target rows and three new wordings all exact with `returns-derive`/derive and the `returns` field plan agreeing, 0 wrong; refusal control silence stays refused with no `returns-derive` plan; held-out language live split 87 answers derive 54 / table 26 / no plan 7, 3 refused, 89/90 with only the iron catch test wrong; focused tests 139 passed with 17 subtests and wiring availability 1 passed.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.reach_on_the_question_path`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 618 pre-registration only, before any runtime edit or target measurement). Last altered 2 January 2027 (Phase 618 measurement: `returns-derive` plan implemented in `runtime/semantic_plan.py`, measured against R1–R6; all six marks met and every pre-registered count matched the live measurement exactly; focused tests pass after language harvest pins were leveled to the live 1,916 records and 581 YAML; no stored scored-set retake, held check or Lean build).*

## 1. What this study pre-registers

Pre-registered only; no runtime code is edited and no target row is measured in this round (D13). This study continues D-035 item (2): reduce the no-plan and recall answers on ordinary questions by extending the typed planner wherever a derivation is licensed, without changing the fixed 30-task key, `derivation_tasks.py` or `derive_tasks.py`.

The baseline on the current tree, before any edit in this round:

| measure | baseline |
|---|---|
| reach canonical, live | 33 correct, 0 wrong, 1 refused of 34; paraphrased same; 34 of 34 stable; grammar alone 2 correct, 1 wrong, 31 refused |
| reach canonical readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach paraphrased readers | typed planner 30 correct, 0 wrong, 1 refused; nl composition 2; grammar 1 |
| reach canonical `by_faculty` | derive 24, table 6; 4 with no typed plan (2 nl composition, 1 grammar, 1 refused source-refusal) |
| reach paraphrased `by_faculty` | derive 24, table 6; 4 with no typed plan |
| reach `plans_named` | 31 canonical, 31 paraphrased |
| reach `by_frame` canonical and paraphrased | `returns` 1 on each side (only `prog-behaviour`) |
| probe `prog-behaviour` (live) | canonical `what does glm_universal.substrate.norm_family.completeness return?` and paraphrase `describe what completeness returns`: surface `planner`, reader `typed planner`, plan `returns`, faculty `table`, value `bases_used_by_the_chain, complete, filled, gaps, max_log2, norms, rungs, why_interleaving_is_needed`; answer says the row answers to 8 fields held by function |
| held-out language live split (not a stored retake) | 90 items (paraphrases 60 + compositions 30), 87 answered: derive 51, table 29, no plan 7, 3 refused; 86 correct + 3 correct refusals = 89/90 with only the iron catch test wrong (D-021) |
| held-out `prog-behaviour` rows (live) | `p-prog-behaviour-1` `what does completeness return?`, `p-prog-behaviour-2` `what fields does glm_universal.substrate.norm_family.completeness return?`, `p-prog-behaviour-3` `what is returned by glm_universal.substrate.norm_family.completeness?`: plan `returns`, faculty `table`, reader `typed planner`, value the completeness field list, all correct |
| stress returns rows (live) | none |
| declared function surfaces (live) | `glm_universal.substrate.norm_family.completeness` returns 8 fields (`bases_used_by_the_chain, complete, filled, gaps, max_log2, norms, rungs, why_interleaving_is_needed`); `glm_universal.data_objects.molecules.molecules_report` returns 11 (`charged, collisions, coordinates, derived_fields, distinct_elements_used, elements_used, largest_by_atom_count, largest_by_mass, method, missing_by_field, molecules`); `glm_universal.reasoning.element_coverage.coverage_table` returns 7 (`complete_fields, counts, elements, filled_cells, sparse_fields, sparsest, total_cells`); each returns one literal dictionary |
| returns refusal controls (live) | `what does silence return?` gets no plan and is refused by the grammar |
| fixed 30-task key and wider benchmark | unchanged (6/6 solvable exact, 24/24 controls held; `WIDER_DERIVATION_STUDY` 6/6 marks met) |
| stored scored sets (22 December 2026) | unchanged (not retaken, Q-002) |
| language harvest pins | 1,915 records and 580 YAML before this study manifest; this manifest adds one YAML record |

### Projected counts checked against the baseline before pre-registration

The class is exactly two reach probe texts (`prog-behaviour` canonical and paraphrase) and three held-out language texts (`p-prog-behaviour-1`, `p-prog-behaviour-2`, `p-prog-behaviour-3`). All five are already read by the typed planner on the `returns` frame and answer the returned field list from the function table. The projection reads each affected row from the baseline above:

| measure | baseline | projected | why |
|---|---|---|---|
| reach totals | 33 correct, 0 wrong, 1 refused; 34/34 stable | unchanged | same target answers, same correct verdicts; no other row matches the new frame |
| `by_reader` canonical and paraphrased | typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 | unchanged on both sides | both probe wordings already use the typed planner; the change moves the plan and faculty inside that reader, not the reader |
| `by_faculty` canonical and paraphrased | derive 24 / table 6 / 4 no plan | derive 25 / table 5 / 4 no plan on both sides | one `prog-behaviour` row on each side moves table to derive |
| `plans_named` | 31 canonical, 31 paraphrased | 31/31 unchanged | both rows already carry a plan; the plan name changes, not whether one is named |
| `by_frame` canonical and paraphrased | `returns` 1 on each side | `returns` 0, `returns-derive` 1 on each side | the one returns plan on each side is replaced by the licensed derive plan |
| probe `prog-behaviour` plan and faculty | `returns` / table, 8 fields | `returns-derive` / derive, 8 fields | predicted exactly; no reader count changes |
| held-out language split | 87 answers: derive 51, table 29, no plan 7; 3 refused | 87 answers: derive 54, table 26, no plan 7; 3 refused | three held-out rows `p-prog-behaviour-1/2/3` move table to derive; no plan and refused rows do not change |
| held-out score | 89/90, only iron catch wrong | 89/90 unchanged, only iron catch wrong | all three rows already answer the field list correctly |
| stress set | no returns rows | unchanged | no stress row matches returns or returns-derive |

## 2. The extension declared before code

Each declared function surface in `runtime/fields.py` executes a zero-argument function and exposes its returned mapping as a function-table row. The typed planner currently answers "what does X return?" through the `returns` frame, which reads the table row's fields as recall (faculty `table`). The three declared function surfaces each return one literal dictionary written in their source.

The extension adds one typed planner frame, `returns-derive`, placed before `returns`, that matches the same ordinary returned-field wordings already used by the returns reader and computes the returned field names directly from the return mapping written in the declared function's source. The computation reads the dotted row name, imports the declared module, parses the named function's source with `ast`, takes the string keys of every returned dictionary literal, sorts them, and joins them with `, `. If a function surface returns something other than a literal dictionary, or the row is not a declared function surface, the computation refuses and names the row. The plan's value is the exact sorted field list; the answer says the fields are derived from the return mapping keys written in the function source and names the count. The existing `returns` frame remains an independent candidate and agrees on the value.

## 3. Marks declared before code

* **R1 — pre-registration before edit.** This study, its manifest, the register rows and the study census pins are committed before any runtime edit or target measurement. The projected counts above are read from the live baseline before the edit.
* **R2 — target values exact and agreeing.** The five declared target rows answer the exact returned field list with first licensed plan `returns-derive`, reader `typed planner`, faculty `derive`, 0 wrong: `prog-behaviour` canonical and paraphrase, `p-prog-behaviour-1`, `p-prog-behaviour-2`, `p-prog-behaviour-3`. Three new wordings answer with the same plan: `what keys does completeness return?` gives the 8 completeness fields, `what does molecules_report return?` gives the 11 molecules_report fields, and `what is returned by coverage_table?` gives the 7 coverage_table fields. On every target row the existing `returns` field plan is still licensed and agrees on the same value. No non-target answer changes.
* **R3 — refusals held and no false match.** `what does silence return?` gets no `returns-derive` plan and stays refused with 0 answered. `_compute_returned_fields(session, "silence")` and `_compute_returned_fields(session, "glm_universal.substrate.norm_family.silence")` are refused with the row named. A non-returns field question (`what is the atomic weight of carbon?`) keeps its `field`/table reading with no `returns-derive` plan.
* **R4 — reach projection exact.** Reach is 33 correct, 0 wrong and 1 refused on both canonical and paraphrased sides, 34/34 stable; canonical `by_surface` is planner 33/0/1; canonical and paraphrased `by_reader` are typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1 (unchanged, as projected); `by_faculty` is derive 25 / table 5 / 4 no plan on both sides; `plans_named` is 31/31; `by_frame` replaces `returns` 1 with `returns-derive` 1 on both sides; probe `prog-behaviour` on both wordings is surface `planner`, reader `typed planner`, plan `returns-derive`, faculty `derive`, value the 8 completeness fields.
* **R5 — held-out language and non-target answers unchanged except the class.** Held-out language live split is 87 answers: derive 54, table 26, no plan 7; 3 refused; scoring stays 86 correct + 3 correct refusals = 89/90 with only the iron catch test wrong (D-021). The three held-out `p-prog-behaviour-1/2/3` rows are correct with plan `returns-derive` and faculty `derive`; every other held-out and stress row keeps its previous verdict, reader, plan, faculty and body.
* **R6 — scope and checks.** The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and the recorded wider benchmark rows are unchanged; stored scored sets are unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build is run. Focused tests pass: `test_semantic_plan.py`, `test_source_refusal.py`, `test_derive_dashboard.py`, `test_nl_composition.py` (after levelling the language harvest pins from 1,915 records / 580 YAML to 1,916 / 581 for this manifest and refreshing the module report) and `test_wiring_round.py -k availability`; `tools dates`, `tools brief --check` and `git diff --check` exit 0; `typed_plans.json` and the `nl_composition_study.json` module report are refreshed; study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and `DIGEST.md` are updated.

## 4. Controls and exact protocol

1. Commit the pre-registration: this file, its manifest, `WORK.yaml`, `STATUS.md` and the study census pins in `test_wiring_round.py`.
2. Implement `_compute_returned_fields`, `frame_returns_derive`, the `returns-derive` compute branch and its place before `returns` in `FRAMES` in `runtime/semantic_plan.py`.
3. Run the target and control questions through `route`, and check candidate plans, licensed outcomes and agreement with the existing `returns` field plan. Measure live reach with `derive_dashboard.reach_on_the_question_path` and the held-out language split on `PARAPHRASES + COMPOSITIONS`.
4. Refresh `typed_plans.json` with `tools plans --write`, level the language harvest pins for the new manifest and refresh the `nl_composition_study.json` module report (module caches, not scored-set retakes).
5. Update the tests, record the result in §7, set the manifest marks, and update the register, status, system, paper, master plan and digest. Run the focused tests and the dates, brief and diff checks.

## 5. What would count against

* A wrong target value or any new wrong answer.
* A target row whose existing `returns` field plan disagrees with the derived field list.
* A `by_reader`, `by_faculty`, `by_frame`, `plans_named`, held-out or stress figure that differs from the projection above; any difference is recorded as a missed mark and not amended after measurement (D13).
* A refusal control answered, or an unrelated question's reader, plan, faculty or body changed.
* An edit to the fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` or the recorded wider benchmark rows; a stored scored-set retake; a held check or Lean claim.

## 6. Files and scope

* `studies/RETURNS_DERIVATION_STUDY.md`, `studies/RETURNS_DERIVATION_STUDY.yaml`
* `src/glm_universal/runtime/semantic_plan.py`
* `src/glm_universal/reasoning/_data/typed_plans.json`
* `src/glm_universal/reasoning/nl_composition_tasks.py`, `src/glm_universal/reasoning/_data/nl_composition_study.json` (language harvest pins and module report only)
* `src/glm_universal/tests/test_semantic_plan.py`, `test_derive_dashboard.py`, `test_source_refusal.py`, `test_nl_composition.py`, `test_wiring_round.py`
* `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, `MASTER_PLAN.md`, `studies/GLM_ACADEMIC_PAPER.md`, `DIGEST.md`

Out of scope: `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py`, the stored scored sets, held checks, and Lean.

## 7. Result

Measured 2 January 2027 (Phase 618), after pre-registration commit `8a0bcd9e` (D13). Outcome: **all six marks met (R1–R6)**; every projected count matched the live measurement exactly.

* **R1 — met.** This study, its manifest, `WORK.yaml`, `STATUS.md` and the study census pins in `test_wiring_round.py` were committed before any runtime edit or target measurement (commit `8a0bcd9e`). The projected counts in §1 were read from the live baseline before the edit.
* **R2 — met.** The five declared target rows answer the exact returned field list with first licensed plan `returns-derive`, reader `typed planner`, faculty `derive`, 0 wrong: `prog-behaviour` canonical (`what does glm_universal.substrate.norm_family.completeness return?`) and paraphrase (`describe what completeness returns`), `p-prog-behaviour-1` (`what does completeness return?`), `p-prog-behaviour-2` (`what fields does glm_universal.substrate.norm_family.completeness return?`) and `p-prog-behaviour-3` (`what is returned by glm_universal.substrate.norm_family.completeness?`). The three new wordings also answer with `returns-derive`/derive: `what keys does completeness return?` gives the 8 completeness fields (`bases_used_by_the_chain, complete, filled, gaps, max_log2, norms, rungs, why_interleaving_is_needed`), `what does molecules_report return?` gives the 11 molecules_report fields (`charged, collisions, coordinates, derived_fields, distinct_elements_used, elements_used, largest_by_atom_count, largest_by_mass, method, missing_by_field, molecules`), and `what is returned by coverage_table?` gives the 7 coverage_table fields (`complete_fields, counts, elements, filled_cells, sparse_fields, sparsest, total_cells`). On every target row the existing `returns` field plan is licensed and agrees on the same value. The answer states the fields are derived from the return mapping keys written in the function's source and names the field count. No non-target answer changes.
* **R3 — met.** `what does silence return?` gets no `returns-derive` plan, is refused by the grammar and answers nothing. `_compute_returned_fields(session, "silence")` and `_compute_returned_fields(session, "glm_universal.substrate.norm_family.silence")` are refused with the row named. `what is the atomic weight of carbon?` keeps its `field`/table reading with no `returns-derive` plan.
* **R4 — met.** Reach is 33 correct, 0 wrong and 1 refused on both sides, 34/34 stable; canonical `by_surface` is planner 33/0/1; canonical and paraphrased `by_reader` are typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1, exactly as projected; `by_faculty` is derive 25 / table 5 / 4 no plan on both sides; `plans_named` is 31/31; `by_frame` replaces `returns` 1 with `returns-derive` 1 on both sides; probe `prog-behaviour` on both wordings is surface `planner`, reader `typed planner`, plan `returns-derive`, faculty `derive`, value the 8 completeness fields.
* **R5 — met.** Held-out language live split is 87 answers: derive 54, table 26, no plan 7; 3 refused; scoring is 86 correct plus 3 correct refusals = 89/90 with only the iron catch test wrong (D-021). `p-prog-behaviour-1/2/3` are correct with plan `returns-derive` and faculty `derive`; the stress set has no returns rows and is unchanged; every other held-out and stress row keeps its previous verdict, reader, plan, faculty and body.
* **R6 — met.** The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and the recorded wider benchmark rows are unchanged; stored scored sets are unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build was run. Focused tests pass: `test_semantic_plan.py`, `test_source_refusal.py`, `test_derive_dashboard.py` and `test_nl_composition.py` (139 passed, 17 subtests), and `test_wiring_round.py -k availability` (1 passed, 7 deselected); `tools dates`, `tools brief --check` and `git diff --check` exit 0. Study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and `DIGEST.md` are updated.

The typed planner cache `reasoning/_data/typed_plans.json` was refreshed with `python3 -m glm_universal.tools plans --write` after the `semantic_plan.py` change, because it is keyed by the source digest (digest `995f6224991558142beae3cc357c787f7441b6b2d095fb63c7f9d19d1e2a1bcf`). The language harvest pins in `reasoning/nl_composition_tasks.py` and `test_nl_composition.py` were leveled from 1,915 records / 580 YAML to 1,916 / 581 for this study manifest, and the `nl_composition_study.json` module report was rewritten with `python3 -m glm_universal.reasoning.nl_composition`. Neither cache is a stored scored-set retake. The extension adds no float site (D7); the returned field names are read from the source return mapping without executing the function.
