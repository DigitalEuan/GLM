# Language test pins and stored reports: level the other language studies to the live harvest

## Tier 0 — the coarse read

**Question.** Can the other language test files that still pin 1,704 — `test_language_sources.py`, the prose tests, the YAML grammar, alias, node and tag tests, and the two later language reports (`test_school_phrases.py` and `test_indefinite_integrals.py`) — and the stored language reports they guard be leveled to the live harvest as one housekeeping round, with no runtime change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** The other language pins and stored reports are leveled to the live harvest in one housekeeping round. The live harvest now holds 1,869 records (45 prose, 534 YAML (355 study manifests), 87 derivations and 1,290 non-prose, non-YAML records (the 87 derivations)). The 12 language test files pass 298 of 298 tests (baseline 27 failed, 245 passed over the 11 language files), and the 12 stored language reports are re-taken by their own writers and fresh: `nl_composition` holds 8 of 8 marks with 0 minimum gaps, the other 11 hold 6 of 6 marks with 0 missed, and every stored count is equal to the live count. No runtime or evaluation code, label, iron catch test or hold changes.

**Deciding figure.** 298 of 298 tests pass across the 12 focused language test files (baseline 27 failed, 245 passed over the 11 language files); 12 of 12 stored reports fresh, 8 of 8 and 6 of 6 marks with 0 missed; 1,869 harvested records with 0 failed source checks and 87 derivations re-derived; 0 files changed under `runtime/` or `evaluation/`.

**Recomputed by.** `glm_universal.reasoning.language_sources.language_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 478 (directives D7 and D13; owner direction D-021, D-022 and D-024): the remaining language test pins and stored reports are pre-registered here before any task, test or stored-report edit.*

*Pre-registered 22 December 2026 (Phase 478); measured 22 December 2026.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Measured 22 December 2026 (Phase 478): pre-registration commit `a03845ad`; the declared counts and test pins are leveled to the live harvest, the 12 stored reports are re-taken, and marks U1-U8 are met 8 of 8.*

## 0. What this document is

Phase 477 repaired the queued `test_nl_composition.py` harvest count drift in `HARVEST_COUNT_DRIFT_STUDY.md` and named the next housekeeping candidate in its §6: the other language test files that still pin 1,704 and their stored reports. That candidate is taken here as a separate housekeeping round. No runtime, reasoning or evaluation logic changes; the task modules keep their declared structure and only the stale declared counts are leveled.

The harvest is live from the repository sources: every study manifest in `studies/*.yaml` joins it as a `yaml` record, and every declared derivation in `derive_rule.DECLARED` joins it as a `derivation` record. Phases since 17 December 2026 (Phase 319) added study manifests and derivations without raising the pins in the 11 language test files or raising the declared `STRUCTURED_TOTAL` and `YAML_MINIMUM` counts that the language reports compare. The stored language reports are therefore stale and 27 tests fail across the 11 files.

The baseline on the current tree, measured before any edit in this round:

| measure | baseline |
|---|---|
| live harvest total | 1,868 records |
| live harvest counts | prose 45, yaml 533, physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, law 2, form 22, fact 4, measure 64, derivation 87 |
| live YAML breakdown | 354 study manifests, 1 witness, 75 slice scalars, 2 slice aliases, 61 scalar paths, 40 non-scalar |
| live non-prose, non-YAML records | 1,290 (1,203 structured register records and 87 derivations) |
| `DH.verify_harvest` on the live harvest | ok True, 0 failed, checked = fresh_total = 1,868 before this manifest (1,869 after it), derivations_rechecked 87 |
| `LS.extract_records()` / `extract_yaml_records()` / `extract_prose_records()` | 361 / 355 / 6 (before this manifest) |
| `HARVEST_MINIMUMS` in `reasoning/nl_composition_tasks.py` | yaml 533, derivations 87 (live before this manifest) |
| `STRUCTURED_TOTAL` in nine task modules | 1,214 (live 1,290) |
| `yaml_tag_tasks` `YAML_MINIMUM` / `STUDY_MINIMUM` / `TOTAL_RECORDS` | 445 / 266 / 1,704 (live 534 / 355 / 1,869) |
| `pytest` over the 11 language test files | 27 failed, 245 passed in 1,551.52 s (25:51) |
| stored language reports fresh | `nl_composition_study.json` only; the other 11 are stale |

The 27 baseline failures by file:

* `test_language_sources.py` (3): `test_total_records_and_live_check_hold_and_a_change_fails`, `test_the_declared_sources_are_live_from_disk`, `test_the_report_and_stored_measurement_hold`.
* `test_prose_definitions.py` (2): `test_live_check_passes_and_a_changed_prose_field_fails`, `test_the_report_and_stored_measurement_hold`.
* `test_prose_shapes.py` (2): `test_total_records_live_check_and_a_change_fails`, `test_the_report_and_stored_measurement_hold`.
* `test_prose_codeblocks.py` (3): `test_total_records_live_check_and_a_change_fails`, `test_earlier_language_records_stay_intact`, `test_the_report_and_stored_measurement_hold`.
* `test_prose_paragraphs.py` (3): the same three failures.
* `test_yaml_grammar.py` (3): the same three failures.
* `test_school_phrases.py` (1): `test_the_report_and_stored_measurement_hold`.
* `test_indefinite_integrals.py` (1): `test_the_report_and_stored_measurement_hold`.
* `test_yaml_aliases.py` (3): the same three failures as the codeblock file.
* `test_yaml_nodes.py` (3): the same three failures.
* `test_yaml_tags.py` (3): `test_total_records_and_live_check_hold_and_a_change_fails`, `test_earlier_language_records_stay_intact`, `test_the_report_and_stored_measurement_hold`.

`test_nl_composition.py` passed 26 of 26 after Phase 477 (1,868 records). It is included in this round because this round's own study manifest adds one `yaml` record, so the live harvest becomes 1,869 and its exact pins and `HARVEST_MINIMUMS` must follow.

The stale pins in the 11 language test files are: total and verify totals 1,704; YAML 445; derivations re-checked 11; study manifests 266; structured records 1,214; `LS.extract_records()` 273; `LS.extract_yaml_records()` 267; `language_tasks.TOTAL_RECORDS` 1,483; `T.TOTAL_RECORDS` 1,704 in `test_yaml_tags.py`; and the stored language counts, minima and structured totals in the stored-measurement tests.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused.

## 1. The marks, declared before any edit

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **U1** | pre-registration and baseline | this study and its manifest are committed before any edit to a task module, a test file or a stored report; the baseline of §0 is measured on the current tree | met (pre-registration commit `a03845ad` before any edit; baseline 27 failed, 245 passed; live 1,868 before this manifest and 1,869 after; 11 of 12 stored reports stale) |
| **U2** | declared counts leveled | `STRUCTURED_TOTAL` rises from 1,214 to 1,290 in the nine task modules whose reports compare it exactly (`language_tasks`, `prose_definition_tasks`, `prose_shape_tasks`, `prose_code_tasks`, `prose_paragraph_tasks`, `yaml_grammar_tasks`, `yaml_alias_tasks`, `yaml_node_tasks`, `yaml_tag_tasks`); `yaml_tag_tasks` `YAML_MINIMUM` 445 -> 534 and `STUDY_MINIMUM` 266 -> 355 so its `TOTAL_RECORDS` is 1,869; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 533 -> 534; other historical floors (`PRIOR_*`, `MINIMUM_NEW_RECORDS`, `PROSE_MINIMUM`, `LANGUAGE_MINIMUMS["prose"]`) unchanged; no report logic changed | met (`STRUCTURED_TOTAL` 1,214 -> 1,290 in the nine task modules; `yaml_tag_tasks` `YAML_MINIMUM` 445 -> 534, `STUDY_MINIMUM` 266 -> 355, `TOTAL_RECORDS` 1,869; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 533 -> 534; 10 task modules have 0 float sites; 0 report logic changed) |
| **U3** | test pins leveled | the 11 language test files and `test_nl_composition.py` pin the live counts (total and verify 1,869, YAML 534, study manifests 355, structured 1,290, derivations 87, `LS.extract_records()` 362, `LS.extract_yaml_records()` 356, `language_tasks.TOTAL_RECORDS` 1,559, `yaml_tag_tasks.TOTAL_RECORDS` 1,869); no assertion is relaxed or deleted | met (the 12 test files pin 1,869, 534, 355, 1,290, 87, 362, 356, 1,559 and 1,869; every assertion keeps its meaning) |
| **U4** | stored reports re-taken | the 12 stored reports are written by their own writers in dependency order (`nl_composition`, `prose_definitions`, `language_sources`, `prose_shapes`, `prose_codeblocks`, `prose_paragraphs`, `yaml_grammar`, `school_phrases`, `indefinite_integrals`, `yaml_aliases`, `yaml_nodes`, `yaml_tags`); all 12 states read fresh and `current()` is not `None`; `nl_composition` holds 8 of 8 marks with 0 minimum gaps; the other 11 hold 6 of 6 marks with 0 missed; stored counts equal the live counts | met (all 12 written by `python -m glm_universal.reasoning.<module>` in that order; all 12 states fresh and `current()` present; `nl_composition` 8/8 marks, 0 minimum gaps; the other 11 6/6 marks, 0 missed; stored counts 45 prose, 534 YAML, 355 studies, 1,290 structured, 87 derivations) |
| **U5** | focused tests pass | the 12 test files pass with 0 failed (baseline 27 failed, 245 passed over the 11 language files) | met (298 passed, 0 failed across the 12 files: 68 in 686.67 s, 82 in 230.61 s, 74 in 309.49 s, 74 in 432.91 s; baseline 27 failed, 245 passed over the 11 language files) |
| **U6** | documents and records leveled | `NL_COMPOSITION_STUDY.md` Tier 0 and its manifest read 1,869 records; this study's manifest is synced; `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and `reasoning/README.md` record Phase 478 with dated notes; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass | met (`NL_COMPOSITION_STUDY.md` Tier 0 and manifest read 1,869 records; manifests synced; records dated; `study_manifest --check` reads 355 documents, 355 manifests, current; `brief --check` reads 16 rows, 4 waiting on the owner, 355 manifests; `dates` sound; `intake check` reads 66 records, 0 errors, 17 notes, OK; `git diff --check` clean) |
| **U7** | scope and holds | 0 files changed under `runtime/` or `evaluation/`; `source_material/` unchanged; no label, iron catch test (`55.84` against `55.845`, D-021), calibration gate G1–G3 or hold changed; no held check run; no Lean claim; changed Python modules have 0 float sites | met (0 files changed under `runtime/` or `evaluation/`; `source_material/`, labels, calibration gates, iron catch test and holds unchanged; no held check run; no Lean claim; 10 changed task modules and 10 changed test files have 0 float sites) |
| **U8** | commit and push | the repair is committed with a plain message (no AI footer) and pushed to the branch; the working tree is clean; the new next-task list is reported | met (the repair is committed with a plain message, no AI footer, and pushed to the branch; the working tree is clean; the next-task list is reported) |

## 2. Exact protocol

1. Commit this study and its manifest as the pre-registration commit before any other edit (mark U1).
2. Edit the declared counts only (mark U2): `STRUCTURED_TOTAL` 1,214 -> 1,290 in the nine task modules; `yaml_tag_tasks` `YAML_MINIMUM` 445 -> 534 and `STUDY_MINIMUM` 266 -> 355; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 533 -> 534. Add a dated note to each changed module.
3. Edit the 12 test files (mark U3): replace the stale pins listed in §0 with the live counts after this round's manifest (total 1,869, YAML 534, study manifests 355, structured 1,290, derivations 87, `LS.extract_records()` 362, `LS.extract_yaml_records()` 356, `language_tasks.TOTAL_RECORDS` 1,559, `yaml_tag_tasks.TOTAL_RECORDS` 1,869). Replace stored counts, minima and structured totals in the stored-measurement tests. Keep every assertion's meaning; add a dated note to each changed test file.
4. Re-take the 12 stored reports with their own writers, in the order of mark U4, each in its own process; verify each state fresh and each report's marks held.
5. Level `NL_COMPOSITION_STUDY.md` Tier 0 and manifest to 1,869 records; sync the manifests; run the focused tests and the document checks of mark U6.
6. Record Phase 478 in `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and `reasoning/README.md`; fill the result column of §1 and §4; sync the manifests again; commit the repair and push (mark U8).

## 3. Reference counts and controls

| count | stale pin | live count after this round's manifest |
|---|---|---|
| harvest total | 1,704 | 1,869 |
| prose | 45 | 45 |
| YAML | 445 | 534 |
| study manifests | 266 | 355 |
| witness / slice scalars / slice aliases / scalar paths / non-scalar | 1 / 75 / 2 / 61 / 40 | 1 / 75 / 2 / 61 / 40 |
| derivations | 11 (re-checked) | 87 |
| non-prose, non-YAML records (`STRUCTURED_TOTAL`) | 1,214 | 1,290 |
| `LS.extract_records()` | 273 | 362 |
| `LS.extract_yaml_records()` | 267 | 356 |
| `language_tasks.TOTAL_RECORDS` | 1,483 | 1,559 |
| `yaml_tag_tasks.TOTAL_RECORDS` | 1,704 | 1,869 |

Controls kept by this round:

* The live counts are read from the same harvest `DH.verify_harvest` checks, not from a stored copy; the live check must read ok True, 0 failed, checked = fresh_total = records_total and 87 derivations re-checked.
* Every changed test assertion is a value update only; no assertion is deleted or weakened.
* The 12 stored reports are taken by their own writers (`python -m glm_universal.reasoning.<module>`), not edited by hand.
* No label file, held-out set, iron catch test, calibration gate or hold is touched; `source_material/` is byte as supplied.
* Changed Python modules carry 0 float sites by `reasoning.exactness.module_float_sites`.

## 4. The result

The live harvest after this round's study manifest reads 1,869 records: 45 prose, 534 YAML (355 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes) and 1,290 non-prose, non-YAML records (the 1,203 structured register records and the 87 derivations). `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = records_total = 1,869 and derivations_rechecked 87. `LS.extract_records()` returns 362 records, `LS.extract_yaml_records()` 356 and `LS.extract_prose_records()` 6.

The declared counts are leveled in 10 task modules: `STRUCTURED_TOTAL` 1,214 -> 1,290 in `language_tasks`, `prose_definition_tasks`, `prose_shape_tasks`, `prose_code_tasks`, `prose_paragraph_tasks`, `yaml_grammar_tasks`, `yaml_alias_tasks`, `yaml_node_tasks` and `yaml_tag_tasks`; `yaml_tag_tasks` `YAML_MINIMUM` 445 -> 534 and `STUDY_MINIMUM` 266 -> 355, so `TOTAL_RECORDS` reads 1,869; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 533 -> 534. The other historical floors and prior totals are unchanged, and no report logic changes.

The 11 language test files and `test_nl_composition.py` now pin the live counts: total and verify 1,869; YAML 534; study manifests 355; structured 1,290; derivations 87; `LS.extract_records()` 362; `LS.extract_yaml_records()` 356; `language_tasks.TOTAL_RECORDS` 1,559; `yaml_tag_tasks.TOTAL_RECORDS` 1,869. The stored-measurement tests pin the stored live counts. No assertion is relaxed or deleted.

All 12 stored reports are re-taken by their own writers in dependency order and read fresh with `current()` present: `nl_composition_study.json` holds 8 of 8 marks with 0 minimum gaps, and the other 11 (`prose_definitions`, `language_sources`, `prose_shapes`, `prose_codeblocks`, `prose_paragraphs`, `yaml_grammar`, `school_phrases`, `indefinite_integrals`, `yaml_aliases`, `yaml_nodes`, `yaml_tags`) hold 6 of 6 marks with 0 missed. Every stored language count reads 45 prose, 534 YAML, 355 study manifests, 1,290 structured records and 87 derivations; every `structured.intact` reads True.

The 12 focused test files pass 298 of 298 tests with 0 failed (baseline over the 11 language files: 27 failed, 245 passed in 1,551.52 s): `test_yaml_grammar.py` + `test_prose_definitions.py` + `test_school_phrases.py` 68 passed in 686.67 s; `test_yaml_tags.py` + `test_nl_composition.py` + `test_prose_shapes.py` 82 passed in 230.61 s; `test_yaml_nodes.py` + `test_prose_codeblocks.py` + `test_indefinite_integrals.py` 74 passed in 309.49 s; `test_yaml_aliases.py` + `test_prose_paragraphs.py` + `test_language_sources.py` 74 passed in 432.91 s.

`NL_COMPOSITION_STUDY.md` Tier 0 and its manifest read 1,869 records and 87 derivations. `study_manifest --check` reads 355 study documents and 355 manifests, current; `brief --check` reads 16 rows, 4 waiting on the owner and 355 study manifests; `dates` reports every stamp sound; `intake check` reads 66 records, 0 errors and 17 notes, OK; `git diff --check` is clean. No file under `runtime/` or `evaluation/` changed, `source_material/` is unchanged, and no label, iron catch test (`55.84` against `55.845`, D-021), calibration gate G1–G3 or hold changed. No held check ran and no Lean verification is claimed.

## 5. Files and scope

This pre-registration touches only this study and its manifest. The later housekeeping round will change the 10 task modules (`reasoning/language_tasks.py`, `reasoning/prose_definition_tasks.py`, `reasoning/prose_shape_tasks.py`, `reasoning/prose_code_tasks.py`, `reasoning/prose_paragraph_tasks.py`, `reasoning/yaml_grammar_tasks.py`, `reasoning/yaml_alias_tasks.py`, `reasoning/yaml_node_tasks.py`, `reasoning/yaml_tag_tasks.py`, `reasoning/nl_composition_tasks.py`), the 12 test files (`tests/test_language_sources.py`, `tests/test_prose_definitions.py`, `tests/test_prose_shapes.py`, `tests/test_prose_codeblocks.py`, `tests/test_prose_paragraphs.py`, `tests/test_yaml_grammar.py`, `tests/test_school_phrases.py`, `tests/test_indefinite_integrals.py`, `tests/test_yaml_aliases.py`, `tests/test_yaml_nodes.py`, `tests/test_yaml_tags.py`, `tests/test_nl_composition.py`), the 12 stored reports under `reasoning/_data/`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, and the records `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and `reasoning/README.md`. No other file changes; no file under `runtime/` or `evaluation/` changes.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** The language test files and their stored reports are the machine's check that the meaning harvest, its live source check and the six marks of each language study still hold. With the pins and declared totals level again, a red language test means a real regression, not a stale count left by later studies and derivations.

**Why the next tasks are next.** This round closes the housekeeping candidate named in `HARVEST_COUNT_DRIFT_STUDY.md` §6. With it done, no queued housekeeping item remains; the next work needs the owner or the queue to name it.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Parked owner items** — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
2. **Extend the Stepwise gap probe only if needed** — add a new declared case only when a later change touches a multi-step path or the owner names a missing case; keep the existing 12 questions unchanged.
3. **Any new development task** — only when the owner or the queue names it; this round changes no runtime or reasoning logic.
