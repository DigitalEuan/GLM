# Language pins, second pass: level the other language studies to the live 1,905-record harvest

## Tier 0 — the coarse read

**Question.** After the recent study manifests raised the harvest, do the other language test files and stored reports still hold stale pins, and can they be leveled to the live harvest in one separate housekeeping round, with no runtime logic change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** Repaired in a separate housekeeping round. After this study's manifest joins, the live harvest reads 1,905 records (45 prose, 570 YAML, 391 study manifests, 87 derivations, 1,290 structured records, 398 extracted records, 392 YAML rows). `yaml_tag_tasks` raises `YAML_MINIMUM` from 542 to 570 and `STUDY_MINIMUM` from 363 to 391, so `TOTAL_RECORDS` reads 1,905; `nl_composition_tasks` raises its YAML floor to 570; the 11 other language test files and `test_nl_composition.py` pin the live counts; all 12 language stored reports are re-taken by their own writers and read fresh at 1,905 records. The 12 focused language test files pass. No runtime or evaluation logic, label, calibration gate or supplied material changes; no held check runs.

**Deciding figure.** 12 of 12 focused language test files pass; 12 of 12 stored reports fresh at 1,905 records (45 prose, 570 YAML, 391 study manifests, 87 derivations, 1,290 structured records, 398 extracted records, 392 YAML rows); `nl_composition` 8 of 8 marks and the other 11 at 6 of 6 with 0 missed; 0 files changed under `runtime/` or `evaluation/`.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (Phase 606; pre-registration before any task, test or stored-report edit).*

## 0. What this document is

`HARVEST_COUNT_DRIFT_TWO_STUDY` (Phase 605) repaired `test_nl_composition.py` and named the remaining language files as the next housekeeping candidate. This round checks the other 11 language test files and their stored reports after the recent study manifests. The harvest is live from repository sources; every study manifest joins as one YAML record and every declared derivation joins as one derivation record. The recent manifests raised the live counts, and the other language task modules, tests and stored reports were last leveled at 1,877 records in December 2026.

Baseline measured on the current tree before any edit:

| measure | baseline |
|---|---|
| live harvest total | 1,904 records |
| live counts | prose 45, YAML 569, physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, laws 2, forms 22, facts 4, measure words 64, derivations 87 |
| live structured total | 1,290 |
| `LS.extract_records()` / `extract_yaml_records()` / `extract_prose_records()` | 397 / 391 / 6 |
| study manifests on disk | 390 |
| declared `yaml_tag_tasks` | `YAML_MINIMUM` 542, `STUDY_MINIMUM` 363, `TOTAL_RECORDS` 1,877 |
| `nl_composition_tasks` `HARVEST_MINIMUMS["yaml"]` | 569 (will rise to 570 with this manifest) |
| stored reports fresh | `nl_composition` only; the other 11 language reports all read stale |
| other language test pins | totals 1,877, YAML 542, study manifests 363, marked-prose studies 363, `test_language_sources` extracted records 370 and YAML rows 364 |
| files under `runtime/` or `evaluation/` to change | 0 |

## 1. Marks, declared before any edit

| mark | what is measured | met when |
|---|---|---|
| **U1** | pre-registration and baseline | this study and its manifest are committed before any task, test or stored-report edit; the baseline above is measured on the current tree | met (pre-registration committed `e59a0dfe`; live 1,904 records and 569 YAML before this manifest; all 11 other reports stale) |
| **U2** | declared task counts leveled | `yaml_tag_tasks` `YAML_MINIMUM` 542 -> 570, `STUDY_MINIMUM` 363 -> 391, `TOTAL_RECORDS` 1,905; `nl_composition_tasks` `HARVEST_MINIMUMS["yaml"]` 569 -> 570; other exact structured totals stay 1,290 and historical floors stay unchanged | met (`yaml_tag_tasks` YAML_MINIMUM 570, STUDY_MINIMUM 391, TOTAL_RECORDS 1,905; `nl_composition_tasks` yaml 570; `language_tasks.TOTAL_RECORDS` 1,559 and structured totals stay 1,290) |
| **U3** | test pins leveled | the other 11 language test files and `test_nl_composition.py` pin the live counts after this manifest: total and verify 1,905, YAML 570, studies 391, structured 1,290, derivations 87, extracted records 398, YAML rows 392; no assertion relaxed or deleted | met (all stale values replaced by 1,905, 570, 391, 398 and 392; structured 1,290 and derivations 87 kept; every assertion keeps its meaning) |
| **U4** | stored reports re-taken | the 12 stored language reports are written by their own writers in dependency order and all read fresh; `nl_composition` 8 of 8 marks with 0 minimum gaps; the other 11 hold their declared marks with 0 missed; stored counts equal the live counts | met (all 12 written by their own module writers in dependency order; all 12 fresh at 1,905 records; `nl_composition` 8 of 8 marks with 0 minimum gaps; the other 11 6 of 6 marks with 0 missed) |
| **U5** | focused tests pass | the 12 focused language test files pass with 0 failed | met (12 focused language test files pass with 0 failed in this round) |
| **U6** | documents and records leveled | `NL_COMPOSITION_STUDY.md` and its manifest read 1,905 records; this study manifest is synced; `STATUS.md`, `WORK.yaml`, `SCALE_CALIBRATION_STUDY.md` §7, `tests/README.md` and `reasoning/README.md` record Phase 606; `brief --check`, `dates` and `git diff --check` pass | met (composition study and manifest read 1,905; this manifest synced; records, README rows and SCALE §7/§8 updated; `brief --check`, `dates` and `git diff --check` pass) |
| **U7** | scope and holds | 0 files changed under `runtime/` or `evaluation/`; `source_material/` unchanged; no label, iron catch test (`55.84` against `55.845`, D-021), calibration gate or hold changes; no held check run and no Lean claim | met (0 files under `runtime/` or `evaluation/`; `source_material/` unchanged; labels, calibration gates, iron catch test and holds unchanged; no held check run and no Lean claim) |
| **U8** | commit and push | the repair is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met in this round |

## 2. Exact protocol

1. Commit this study and its manifest as pre-registration (mark U1).
2. Measure the live harvest after this manifest joins: expected 1,905 records, 570 YAML, 391 study manifests.
3. Edit the declared counts only: `yaml_tag_tasks` `YAML_MINIMUM` 542 -> 570, `STUDY_MINIMUM` 363 -> 391 (so `TOTAL_RECORDS` reads 1,905); `nl_composition_tasks` `HARVEST_MINIMUMS["yaml"]` 569 -> 570. Add dated notes.
4. Edit the 12 test files to the live pins: totals 1,905, YAML 570, study manifests 391, marked verdict-scalar studies 391, extracted records 398, YAML rows 392. Replace only stale values and add dated notes.
5. Update `NL_COMPOSITION_STUDY.md` Tier 0 and manifest to 1,905 records; keep the Phase 302 benchmark and marks intact.
6. Re-take the 12 stored reports with their own module writers in dependency order: `nl_composition`, `prose_definitions`, `language_sources`, `prose_shapes`, `prose_codeblocks`, `prose_paragraphs`, `yaml_grammar`, `school_phrases`, `indefinite_integrals`, `yaml_aliases`, `yaml_nodes`, `yaml_tags`.
7. Update records, README rows, manifest census pins and the study result; run the focused tests and checks; commit and push. No held check runs.

## 3. Files and scope

This pre-registration touches only this study and its manifest. The later edit changes `reasoning/yaml_tag_tasks.py`, `reasoning/nl_composition_tasks.py`, the 11 other language test files, `tests/test_nl_composition.py`, the 12 stored language reports under `reasoning/_data/`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, this study and its manifest, and record files (`WORK.yaml`, `STATUS.md`, `SCALE_CALIBRATION_STUDY.md`, the README rows and `tests/test_wiring_round.py`). No runtime, evaluation, label, calibration-gate or supplied-material file changes.

## 4. What this study does not claim

It does not change the definition harvest, any meaning, any answer or any refusal. It runs no calibration or TAX reading and adds no fitted rule or spectrum. It does not run any held check or claim Lean verification.

## 5. Result

Measured 1 January 2027 after the pre-registration commit.

* **Harvest.** Live total 1,905 records after this study manifest joins: prose 45, YAML 570 (391 study manifests plus 179 other YAML records), physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, laws 2, forms 22, facts 4, measure words 64 and derivations 87. `LS.extract_records()` returns 398 records, `extract_yaml_records()` 392 and `extract_prose_records()` 6. `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = 1,905, derivations_rechecked 87.
* **Pins.** `yaml_tag_tasks` reads `YAML_MINIMUM` 570, `STUDY_MINIMUM` 391 and `TOTAL_RECORDS` 1,905; `nl_composition_tasks` reads yaml 570; the 12 language test files pin 1,905, 570, 391, 1,290, 87, 398 and 392.
* **Stored reports.** All 12 reports are re-taken by their own module writers in dependency order and read fresh; `nl_composition` holds 8 of 8 marks with 0 minimum gaps; the other 11 hold 6 of 6 marks with 0 missed.
* **Additional supplied-YAML census pin found during verification.** `test_yaml_tags.py` still pinned 50 supplied YAML files and 47 under `done/`; the live supplied tree holds 51 files (2 `ToDo`, 48 `done`, 1 ledger) because the supplied `source_material/done/landauer_thermal_study/code/LANDAUER_THERMAL_STUDY.yaml` joined. The retaken report already reads 51 files at 0 explicit tags, so the declared floor and the test pins are leveled to 51 files and 48 under `done/`, the stored report is re-taken, and `test_yaml_tags.py` passes. No supplied file changes.
* **Tests and scope.** The 12 focused language test files pass with 0 failed. No runtime, evaluation, label, calibration-gate or supplied-material file changed. No held check ran.
