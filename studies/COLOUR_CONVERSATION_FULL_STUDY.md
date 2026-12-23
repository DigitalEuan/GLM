# The colour conversation after the route fix, and the language pins leveled to the live harvest

## Tier 0 — the coarse read

**Question.** After Phase 486 routes a shape-mixed task to the colour solver, does the full colour conversation over the 1,080 in-vocabulary queries answer 1,060 right with 0 wrong and 20 refused, and do the language test pins and stored reports go back level with the live harvest of 1,876 records, with the holds, calibration gates and iron catch test unchanged?

**Verdict.** Pre-registered on 23 December 2026 before any code edit; the measurement of record is pending under marks M1–M8, P1–P4 and E1.

**Deciding figure.** Pending; the probe predicts 1,060 right, 0 wrong and 20 refused through the conversation (938 answered right before any question, 122 answered right after 123 replies), with the Phase 485 report unchanged at 1,059 right, 0 wrong and 21 refused.

**Recomputed by.** `glm_universal.evaluation.colour_conversation_full.colour_conversation_full_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 23 December 2026 by the development round of Phase 487 (directives D7 and D13): the conversation measurement over the 1,080 queries after the route fix, and the language pin level to the live harvest, are pre-registered here before any code edit and before the measurement of record.*

*Last altered 23 December 2026 (Phase 487 pre-registration).*

## 0. What this document is

Phase 486 (`COLOUR_ROUTE_STUDY.md`) changed `is_colour_task` so a task whose grids do not all share one shape counts as a colour task, and `tool induce` now answers `enclosed_fill` seed 3008 at three demonstrations right with the colour solver (`0001110/0001110/0001110/0001110/0001110/0001110`). It left two things open.

**Part A: the full conversation was not re-measured after the route fix.** Phase 485 (`COLOUR_CONVERSATION_STUDY.md`) measured the conversation over the 1,080 in-vocabulary queries before the route fix and read 123 questions, 122 right replies, 1,059 right, 0 wrong and 21 refused through `tool induce`: the 21st refusal was `enclosed_fill` seed 3008, sent to the binary pipeline kit. Its stored report stays as the record of that round. On the current tree, a probe ran `python3 -m glm_universal.evaluation.colour_conversation` (12.5 s) and read 1,080 queries; baseline statuses 938 answered, 98 ambiguous, 24 unread, 15 untested and 5 unsolved; 123 questions held on 122 tasks (111 to settle, 12 to read), all 123 matching `ask_choice`, 0 on the 958 non-refusals; 123 replies, 122 right, 0 wrong, 0 still refused (121 one-reply, 1 two-reply); 123 of 123 bindings and rewrites clean; **1,060 right, 0 wrong and 20 refused through the conversation** (938 answered right before any question, 122 answered right after 123 replies); the 20 refused are the governed 15 `untested` and 5 `unsolved`; ask loop 122 right, 0 wrong, 123 asks; largest pool 23; marks H1–H8 all met. The probe shapes the marks below; the measurement of record re-runs the declared protocol in the new module after the pre-registration commit.

Pre-registered on 23 December 2026 before any code edit; the measurement of record is pending under marks M1–M8, P1–P4 and E1. The probe predicts 1,060 right, 0 wrong and 20 refused through the conversation (938 answered right before any question, 122 answered right after 123 replies), with the Phase 485 report unchanged at 1,059 right, 0 wrong and 21 refused.

**Part B: the language pins are five study manifests behind the live harvest.** Phases 482–486 each added a study manifest without raising the pinned counts, so the live harvest currently reads 1,875 records: 45 prose, 540 YAML including 361 study manifests, 87 derivations and 1,290 structured records. Eleven of the twelve stored language reports are stale (`prose_definitions` is fresh). `pytest test_yaml_tags.py` alone fails 3 tests and passes 27 in 44.09 s. This round adds one study manifest, so the live harvest becomes 1,876 records (45 prose, 541 YAML including 362 study manifests, 87 derivations and 1,290 structured records). Part B levels the declared counts, the test pins and the 12 stored reports to that live harvest, as Phase 478 did in `LANGUAGE_PIN_LEVEL_STUDY.md`.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused. The 50 stored ARC tasks are seen tasks; this round makes no held-out claim.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | the named task and the answered baseline | over the 1,080 in-vocabulary queries the baseline statuses are 938 answered, 98 ambiguous, 24 unread, 15 untested and 5 unsolved; `enclosed_fill` seed 3008 at three demonstrations is answered right in a fresh `Conversation` with no question (`0001110/0001110/0001110/0001110/0001110/0001110`, solver colour, no `ask` figure); the answered-baseline block reads 938 right, 0 wrong, 0 refused (Phase 485: 937 right, 0 wrong, 1 refused, the named task) | pending |
| **M2** | the questions held | 123 questions held on 122 tasks (111 to settle, 12 to read), all 123 matching `ask_choice` input and mode, and 0 questions on the 958 non-refusals | pending |
| **M3** | the replies | 123 replies; 122 right, 0 wrong, 0 still refused; 121 right in one reply; exactly one task right in two replies (`mirror_h` seed 2024 at two demonstrations); `recolour_by_size` seed 2023 right in one reply | pending |
| **M4** | bindings and rewrites | 123 of 123 replies bind to the immediately preceding turn as shape `reply`, and 123 of 123 rewritten turns parse clean to the previous demonstrations plus the one new pair with the same query; 0 binding exceptions and 0 rewrite exceptions | pending |
| **M5** | the total through the conversation | over the 1,080 queries through the conversation: 1,060 right, 0 wrong, 20 refused; the 20 refusals are the governed 15 `untested` and 5 `unsolved`; 0 queries answer wrong | pending |
| **M6** | fixed checks unchanged | the four fixed dialogues hold; the ask loop reads 122 right, 0 wrong, 123 asks; the largest pool is 23 grids; the four fixed tool checks and the answered recolour task hold; the Phase 173 stack scripts and the non-grid controls hold | pending |
| **M7** | stored reports | the new report `_derived/colour_conversation_full_report.json` is written by its own writer (`python3 -m glm_universal.evaluation.colour_conversation_full --store`) with day 2026-12-23; the Phase 485 report stays unchanged (taken 2026-12-23, stored, 123 questions, 122 right, 0 wrong, 0 still refused, 1,059 right, 0 wrong, 21 refused); the Phase 486 report stays unchanged (8 of 9 marks, N3 not met, named task answered right, tool tally 938 right, 0 wrong, 142 refused); the Phase 481 report is fresh with figures unchanged (in 938 right, 0 wrong, 142 refused of 1,080; out 28 right, 10 wrong, 322 refused of 360; binary `same_router` 200 and `same_tool` 200; ARC 5 right, 0 wrong, 45 refused; 9 of 12 marks, missed C3, C4 and L); the Phase 482, 483 and 484 reports stay unchanged | pending |
| **M8** | scope of Part A | the colour solver and conversation modules are unchanged (`reasoning/colour_induction.py`, `reasoning/colour_induction_study.py`, `reasoning/pipeline_kit.py`, `runtime/toolbox.py`, `runtime/colour_question.py`, `runtime/conversation.py`, `evaluation/colour_conversation.py`); the new evaluation module and its test are the only colour code added; the new module has 0 float sites and 0 certain float divisions | pending |
| **P1** | the declared counts leveled | after this round's manifest the live harvest reads 1,876 records: 45 prose, 541 YAML (362 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes), 87 derivations and 1,290 structured records; `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = 1,876, derivations re-checked 87; `yaml_tag_tasks` `YAML_MINIMUM` 535 -> 541, `STUDY_MINIMUM` 356 -> 362 and `TOTAL_RECORDS` 1,876; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 535 -> 541; the other floors stay unchanged and no report logic changes | pending |
| **P2** | the test pins leveled | the 12 language test files and `test_wiring_round.py` pin the live counts (total and verify 1,876; YAML 541; study manifests 362; `yaml:verdict` 362; `LS.extract_yaml_records()` 363; `LS.extract_records()` 369; wiring manifests 362 and resolvable names 335), and the stored-measurement tests pin the stored live counts; no assertion is relaxed or deleted; every changed file is dated | pending |
| **P3** | the stored language reports re-taken | the 12 stored language reports are written by their own writers in the Phase 478 order (`nl_composition`, `prose_definitions`, `language_sources`, `prose_shapes`, `prose_codeblocks`, `prose_paragraphs`, `yaml_grammar`, `school_phrases`, `indefinite_integrals`, `yaml_aliases`, `yaml_nodes`, `yaml_tags`); all 12 states read fresh with `current()` present; `nl_composition` holds 8 of 8 marks with 0 minimum gaps; the other 11 hold 6 of 6 marks with 0 missed; stored counts equal the live counts | pending |
| **P4** | the language tests pass | the 12 language test files pass with 0 failed (baseline sample before pre-registration: `test_yaml_tags.py` 3 failed, 27 passed in 44.09 s) | pending |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in the changed code modules (`evaluation/colour_conversation_full.py`, `reasoning/yaml_tag_tasks.py`, `reasoning/nl_composition_tasks.py`, `tests/test_colour_conversation_full.py`); `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | pending |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 Part A: the conversation measurement

The new module `glm_universal.evaluation.colour_conversation_full` loops over the stored colour-induction generator of `reasoning/colour_induction_study.py`: the 12 in-vocabulary families, 30 queries each at 2, 3 and 4 demonstrations (1,080 queries, seeds `q + 1000*d`). For each query it records the baseline `ci.solve` status and asks the task as the turn `tool induce <demonstrations> ? <query>` in a fresh `Conversation`. A query whose baseline status is `answered` is graded on that turn; a query whose baseline status is `ambiguous` or `unread` holds colour questions, and the measurement replies with the task's own true-rule output grid for the question input, up to three replies, grading the final answer against the stored truth. It records the questions, the replies, the bindings, the rewritten turns, the fixed dialogues of Phase 485, the Phase 173 stack scripts, the non-grid controls, the four fixed tool tasks, the ask loop with the true rule as oracle, and the largest candidate pool. The fixed named task `enclosed_fill` seed 3008 at three demonstrations runs through a fresh `Conversation` and holds no question.

Beside the measurement the module checks the stored reports: Phase 485 (`_derived/colour_conversation_report.json`) unchanged, Phase 486 (`_derived/colour_route_report.json`) unchanged, Phase 481 (`reasoning/_data/colour_induction_study.json`) fresh and figures unchanged, and Phases 482, 483 and 484 unchanged.

### 2.2 Part B: the pin level

After the pre-registration commit, the declared counts of `reasoning/yaml_tag_tasks.py` (`YAML_MINIMUM` 535 -> 541, `STUDY_MINIMUM` 356 -> 362, `TOTAL_RECORDS` 1,876) and `reasoning/nl_composition_tasks.py` (`HARVEST_MINIMUMS` yaml 535 -> 541) are raised to the live harvest after this round's manifest. The 12 language test files and `test_wiring_round.py` pin the live counts, and the stored-measurement tests pin the stored live counts; no assertion is relaxed or deleted. The 12 stored language reports are re-taken by their own writers in the Phase 478 order, each in its own process; each state must read fresh with `current()` present, `nl_composition` 8 of 8 marks with 0 minimum gaps, the other 11 6 of 6 marks with 0 missed. The 12 language test files then run with 0 failed. `studies/NL_COMPOSITION_STUDY.md` Tier 0 and manifest are leveled to 1,876 records and 87 derivations if they name the harvest count.

### 2.3 Stored reports and the command line

The new module declares the marks M1–M8, P1–P4 and E1, renders the measurement, and stores the report at `_derived/colour_conversation_full_report.json` with day 2026-12-23 (`python3 -m glm_universal.evaluation.colour_conversation_full --store`); `--json PATH` writes a copy. The Phase 485, 486, 482, 483 and 484 reports are read and left as the records of those rounds. The Phase 481 report is retaken by its own writer only if its source digest moves; it is checked fresh with its figures unchanged. The 12 stored language reports are re-taken by `python -m glm_universal.reasoning.<module>` in the Phase 478 order.

### 2.4 What this does not do

It makes no held-out claim; it does not widen the vocabulary; it does not change `is_colour_task`, the ask choice, the ask loop, the candidate pool, the fallback pool, the conversation, the Phase 173 stack rules, the binary pipeline kit or any colour solver; it does not change any language report logic; it does not change `source_material/`.

## 3. Files

* `studies/COLOUR_CONVERSATION_FULL_STUDY.md` — this study; `studies/COLOUR_CONVERSATION_FULL_STUDY.yaml` — its manifest.
* `src/glm_universal/evaluation/colour_conversation_full.py` — the declared Part A measurement, marks, report and command line.
* `src/glm_universal/_derived/colour_conversation_full_report.json` — the stored Part A report.
* `src/glm_universal/tests/test_colour_conversation_full.py` — focused tests for Part A, the named task, the stored reports and the exactness.
* `src/glm_universal/reasoning/yaml_tag_tasks.py` and `src/glm_universal/reasoning/nl_composition_tasks.py` — the declared counts leveled (Part B).
* `src/glm_universal/reasoning/_data/` — the 12 stored language reports re-taken by their own writers.
* the 12 language test files (`tests/test_language_sources.py`, `tests/test_prose_definitions.py`, `tests/test_prose_shapes.py`, `tests/test_prose_codeblocks.py`, `tests/test_prose_paragraphs.py`, `tests/test_yaml_grammar.py`, `tests/test_school_phrases.py`, `tests/test_indefinite_integrals.py`, `tests/test_yaml_aliases.py`, `tests/test_yaml_nodes.py`, `tests/test_yaml_tags.py`, `tests/test_nl_composition.py`) and `tests/test_wiring_round.py` — the pins leveled.
* records: `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md`, `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `src/glm_universal/reasoning/README.md`, and `studies/NL_COMPOSITION_STUDY.md` with its manifest if the harvest count is named there.

## 4. The result

Not measured yet; this document was committed as the pre-registration before any code edit.

## 5. Controls and refusals

* **Named task (M1).** `enclosed_fill` seed 3008 at three demonstrations was refused by the binary pipeline kit in Phase 485; after the Phase 486 route fix it is answered right by the colour solver with no question.
* **The governed refusals (M5).** The 20 refusals left over the 1,080 queries after the conversation are the 15 `untested` and 5 `unsolved` baseline refusals; no query answers wrong.
* **Fixed checks (M6).** The four fixed dialogues, the stack scripts, the non-grid controls, the fixed tool tasks and the ask loop (122 right, 0 wrong, 123 asks) are the unchanged controls of Phase 485.
* **Live counts (P1).** The live counts are read from the same harvest `DH.verify_harvest` checks, not from a stored copy; the live check must read ok True, 0 failed, checked = fresh_total = records_total and 87 derivations re-checked.
* **Pins and reports (P2, P3).** Every changed test assertion is a value update only; no assertion is deleted or weakened; the 12 stored reports are taken by their own writers, not edited by hand.
* **Scope and holds (E1).** `source_material/` bytes are unchanged; no label, stored ARC task, calibration gate G1–G3 or iron catch test (`55.84` against `55.845`, D-021) is edited; no held check runs; no Lean verification is claimed.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM:** the measurement of record now shows what the GLM does on all 1,080 in-vocabulary colour-induction queries through the conversation after the route fix: 1,060 right, 0 wrong and 20 governed refusals, with the 122 earlier refusals answered right by asking. The language test pins and stored reports go back level with the live harvest, so a red language test means a real regression and not a stale count left by later studies.

**Next upcoming tasks (from `COLOUR_ROUTE_STUDY.md` §6 and the colour studies):**
(1) a wider vocabulary that pays its way on real grids (per-object operators, line drawing, local rules), measured on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), the span-rule family set and chains of three or more steps under a declared cost bound per step;
(2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
