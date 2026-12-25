# Harvest count drift: bring the test_nl_composition.py pins and stored report level

## Tier 0 — the coarse read

**Question.** Can the queued `test_nl_composition.py` harvest count drift — the live harvest count against stale 1,704-record pins and a stale stored measurement — be repaired as a separate housekeeping round, with no runtime change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** The queued `test_nl_composition.py` harvest count drift is repaired as a separate housekeeping round. The live harvest now holds 1,868 records (45 prose, 533 YAML, 87 derivations and the same 1,213 structured records across the other sources); the declared minima, the test pins and the stored `nl_composition_study.json` are level with the live harvest. `test_nl_composition.py` passes 26 of 26 tests (baseline 23 passed, 3 failed), the stored report is fresh with 8 of 8 marks and 0 failed source checks, and no runtime or evaluation code, label, iron catch test or hold changes.

**Deciding figure.** 26 of 26 tests pass in `test_nl_composition.py` (was 23 passed, 3 failed); 1,868 harvested records with 0 failed source checks and 87 derivations re-derived; stored report fresh with 8 of 8 marks and 0 minimum gaps; 0 files changed under `runtime/` or `evaluation/`.

**Recomputed by.** `glm_universal.reasoning.nl_composition.nl_composition_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 477 (directives D7 and D13; owner direction D-021, D-022 and D-024): the queued `test_nl_composition.py` harvest count drift is pre-registered here before any test, task or stored-report edit.*

*Measured 22 December 2026 (Phase 477): pre-registration commit `e323d509`; the stale harvest pins in `reasoning/nl_composition_tasks.py` and `tests/test_nl_composition.py` are leveled to the live harvest, the stored report is re-taken, and marks T1-T8 are met 8 of 8.*

*Last altered 25 December 2026 (repository check: the tier-0 verdict is grounded in the body and names one recomputing function).*

## 0. What this document is

The queued development task is the `test_nl_composition.py` harvest count drift, recorded as `1863` against `1704` in Phases 475 and 476. The round repairs it as a separate housekeeping round. The harvest is live from the repository sources: every study manifest in `studies/*.yaml` joins it as a `yaml` record, and every declared derivation in `derive_rule.DECLARED` joins it as a `derivation` record. Phases since 17 December 2026 (Phase 319) added study manifests and derivations without raising the pins in `test_nl_composition.py` and `reasoning/nl_composition_tasks.py`, so the stored measurement is now stale and three tests fail.

The baseline on the current tree, measured before any edit in this round:

| measure | baseline |
|---|---|
| `pytest src/glm_universal/tests/test_nl_composition.py -q` | 23 passed, 3 failed (47.13 s) |
| live harvest total | 1,867 records |
| live harvest counts | prose 45, yaml 532, physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, law 2, form 22, fact 4, measure 64, derivation 87 |
| declared `HARVEST_MINIMUMS` in `reasoning/nl_composition_tasks.py` | yaml 445, derivations 11 (the other 12 entries match the live counts) |
| `test_nl_composition.py` pins | total and verify totals 1,704; derivations re-checked 11 |
| `DH.verify_harvest` on the live harvest | ok True, 0 failed, checked 1,867, fresh_total 1,867, derivations_rechecked 87 |
| `NC.state()` | `verdict: stale`; stored digest `585cc43439ff9e7e17fdb65bc8681fc61eded4c64b5a8e17aa4bf5811029ecff` against live `b0cd56044459fed4a7d633cbf656b1aea881d2531c36892748345fb239cc2392` |
| live `NC.nl_composition_report()` | 8 of 8 marks met; dialogue 10/10, composition 14/14, paraphrase 14/14, refusal 8/8, old 8/8; minimum gaps all 0 |

The queued figure `1863` was the live total when the drift was first recorded; the current tree reads 1,867, and this round's own study manifest adds one more `yaml` record. The failing tests are:

* `TestTheHarvest::test_the_declared_minimum_counts_exactly`: live counts differ at `yaml` (532 against 445) and `derivations` (87 against 11), and totals read 1,704.
* `TestTheHarvest::test_every_record_passes_the_live_source_check`: `checked` reads 1,867 against the pinned 1,704.
* `TestTheRuntimeAndTheMeasurement::test_the_declared_benchmark_and_stored_measurement_hold`: the stored measurement is stale (`NC.current()` is `None`).

The live answer, refusal and old-control groups all pass; no answer or refusal is wrong. This is a stale pin and stored-report housekeeping fault, not a runtime or reasoning regression.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused.

## 1. The marks, declared before any edit

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **T1** | pre-registration and baseline | this study and its manifest are committed before any edit to the tasks module, test file or stored report; the baseline of §0 is measured on the current tree | met (study and manifest committed `e323d509` before any edit; baseline 23 passed, 3 failed; live harvest 1,867 records before this manifest) |
| **T2** | harvest count pins repaired | `HARVEST_MINIMUMS` is raised to the measured `yaml` and `derivations` counts with the other 12 entries unchanged; `test_nl_composition.py` pins total, verify totals and derivations re-checked to the measured counts; the counts assertion passes exactly with 0 minimum gaps | met (`HARVEST_MINIMUMS` yaml 445 -> 533 and derivations 11 -> 87, other 12 entries unchanged; test pins total and verify totals 1,704 -> 1,868 and derivations rechecked 11 -> 87; the counts assertion passes exactly; 0 minimum gaps) |
| **T3** | stored measurement re-taken | `src/glm_universal/reasoning/_data/nl_composition_study.json` is written by its own writer `python -m glm_universal.reasoning.nl_composition`; `NC.current()` is not `None`; the stored digest equals the live digest; the stored report reads 8 of 8 marks held, 0 missed, 0 failed source checks, verification checked = fresh_total = total, derivations_rechecked 87 and 0 minimum gaps | met (stored report re-taken by its own writer; digest `537b2bd8...af08` equals live and `NC.current()` is present; stored report reads 8 of 8 marks, 0 missed, 0 failed source checks, checked = fresh_total = records_total = 1,868, derivations_rechecked 87, minimum gaps 0) |
| **T4** | live check and composition hold | `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = total and derivations_rechecked 87; all five groups pass (10 dialogue, 14 composition, 14 paraphrase, 8 refusal, 8 old); `test_nl_composition.py` passes 26 of 26 | met (`DH.verify_harvest` ok True, 0 failed, checked = fresh_total = 1,868, derivations_rechecked 87; dialogue 10/10, composition 14/14, paraphrase 14/14, refusal 8/8, old 8/8; `26 passed in 46.90s`) |
| **T5** | minimal scope | the round changes only `reasoning/nl_composition_tasks.py`, `tests/test_nl_composition.py`, the stored report `reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, this study and its manifest, and the records; 0 files under `runtime/` or `evaluation/` change and the Stepwise path is unchanged | met (only the declared tasks, test, stored report, `NL_COMPOSITION_STUDY` md/yaml, this study md/yaml and the record files changed; 0 files under `runtime/` or `evaluation/`; the Stepwise path is unchanged) |
| **T6** | non-interference and holds | no other stored report, cache, label, calibration gate or the iron catch test (`55.84` against `55.845`, D-021) changes; no held check runs and no Lean verification is claimed; other language test files that still pin 1,704 are not edited and are named as the next task | met (no other stored report, cache, label, calibration gate or iron catch test changed; no held check ran and no Lean verification is claimed; the other language test files still pin 1,704, were not edited and are named in §6) |
| **T7** | record and checks | this study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and `reasoning/README.md` carry the result, the benefit note and the next-task note; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; the tier report adds no new failure class (its pre-existing repo-wide failures and the shared verdict-vocabulary note stay recorded) | met (all six records updated; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; the tier report still carries the repo's 119 pre-existing failures, with our study showing the same verdict-vocabulary and recomputed-by notes as earlier studies) |
| **T8** | commit and push | the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (work committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` in this round) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

* **Counts, declared from the live harvest.** The update uses the measured live counts after this study's manifest has joined the harvest: `yaml` (445 raised to the measured count) and `derivations` (11 raised to 87). The other 12 entries of `HARVEST_MINIMUMS` stay as written because they already match the live harvest. No record is removed from or added to the harvest by this round except this study's own manifest.
* **`reasoning/nl_composition_tasks.py`.** Raise the `yaml` and `derivations` entries of `HARVEST_MINIMUMS` to the measured counts, add a dated `Last altered` note, and leave the declared dialogues, compositions, paraphrases, refusal controls, old controls and marks unchanged.
* **`tests/test_nl_composition.py`.** Set the exact total in `test_the_declared_minimum_counts_exactly` (records_total and `len(all_records())`), the `checked` and `fresh_total` pins in `test_every_record_passes_the_live_source_check`, and the `derivations_rechecked` pin to the measured values. Add a dated note. No other test in the file changes.
* **Stored measurement.** Re-take `reasoning/_data/nl_composition_study.json` with `python -m glm_universal.reasoning.nl_composition` (its own writer). Do not re-take any other stored report.
* **`studies/NL_COMPOSITION_STUDY.md`.** Bring its Tier 0 verdict and deciding figure to the current harvest total and derivation count, record the dated note and keep the Phase 302 declared benchmark, marks and historical first-run miss intact; sync its manifest.
* **Nothing else changes.** No `runtime/` or `evaluation/` file; no Stepwise path; no other stored report or cache; no label file; no iron catch test; no held check. Other language test files (`test_language_sources.py`, `test_prose_*.py`, `test_yaml_*.py`) still pin 1,704 and are deliberately out of this queued item; they are named as the next task.
* **Check.** Run `.venv/bin/python -m pytest src/glm_universal/tests/test_nl_composition.py -q`; run `study_manifest --check`, `brief --check`, `dates`, `intake check`, the tier report and `git diff --check`. No held check runs.

## 3. Reference counts and controls

* **Baseline counts.** 1,867 = 45 prose + 532 YAML + 726 physics + 118 chemistry + 51 molecules + 22 mathematics + 28 harmonics + 149 lexicon + 17 units + 2 laws + 22 forms + 4 facts + 64 measure words + 87 derivations. The YAML 532 is 353 study manifests, 1 witness, 75 slice scalars, 2 slice aliases, 61 scalar paths and 40 non-scalar nodes. This round's manifest raises the study-manifest count by 1 and the YAML count by 1; the derivation count stays 87.
* **No-guess control.** The harvest and its live check are unchanged; the round only updates stale pins and the stored report. Every answer, refusal and old control must keep its text and verdict.
* **Minimal-scope control.** `git diff --stat` must show 0 files under `runtime/` or `evaluation/`; only the declared task, test, stored report, composition study, new study and record files change.
* **Non-interference and hold control.** No other stored report, cache or label is edited; the iron catch test stays `55.84` against `55.845` (D-021); no held command runs; no Lean verification is claimed.

## 4. The result

Measured 22 December 2026 after pre-registration commit `e323d509`.

* **Harvest.** Live total 1,868 records: prose 45, yaml 533 (354 study manifests, 1 witness, 75 slice scalars, 2 slice aliases, 61 scalar paths and 40 non-scalar nodes), physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, laws 2, forms 22, facts 4, measure words 64 and derivations 87. This round's manifest raised only the YAML count by 1 against the 1,867 baseline; the derivation count is 87. The structured records across the other sources are unchanged. `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = 1,868 and derivations_rechecked 87.
* **Pins.** `HARVEST_MINIMUMS` now reads yaml 533 and derivations 87 with the other 12 entries unchanged. `test_nl_composition.py` pins the total and verify totals to 1,868 and derivations rechecked to 87. The minimum gaps are all 0.
* **Stored report.** `python -m glm_universal.reasoning.nl_composition` wrote `reasoning/_data/nl_composition_study.json`. `NC.state()` reads `verdict: fresh` with digest `537b2bd883118b50e17cb1654f2eeac3305b8c1c559bde20e2b1551ba87faf08` equal to the live digest; `NC.current()` is present. The stored report reads 8 of 8 marks, 0 missed, blocked minimum gaps 0, 0 failed source checks, checked = fresh_total = records_total = 1,868 and derivations_rechecked 87. The five groups pass: dialogue 10/10, composition 14/14, paraphrase 14/14, refusal 8/8, old 8/8.
* **Tests.** `.venv/bin/python -m pytest src/glm_universal/tests/test_nl_composition.py -q` reads **26 passed in 46.90s** (baseline 23 passed, 3 failed). Both changed Python files have 0 float sites.
* **Scope.** `git diff --stat` shows only `reasoning/nl_composition_tasks.py`, `tests/test_nl_composition.py`, `reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and `studies/NL_COMPOSITION_STUDY.yaml`, plus this study and its manifest and the record files; 0 files under `runtime/` or `evaluation/`. No label, other stored report, cache, calibration gate or the iron catch test (`55.84` against `55.845`, D-021) changed. No runtime or evaluation code changed. No held check ran and no Lean verification is claimed.
* **Checks.** `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. The tier report still carries the repository's pre-existing failures (119 across many documents); our study shows the same two classes of note as earlier studies (verdict vocabulary and recomputed-by resolution).
* **Out of scope, named for later.** `test_language_sources.py`, `test_prose_*.py` and `test_yaml_*.py` also pin 1,704 and their stored reports still hold the old count; they are not part of this queued item and were not edited.

## 5. Files and scope

This pre-registration touches only this study and its manifest. The later housekeeping round will change `src/glm_universal/reasoning/nl_composition_tasks.py`, `src/glm_universal/tests/test_nl_composition.py`, `src/glm_universal/reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, and the records `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `src/glm_universal/tests/README.md` and `src/glm_universal/reasoning/README.md`. No other file changes.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** The harvest is the machine's live meaning store, and its tests must tell a real regression from a stale pin. With the pins and stored report level again, `test_nl_composition.py` guards the harvest, the live source check and all eight composition marks instead of failing on counts that grew as studies and derivations were added.

**Why the next tasks are next.** This queued item is the `test_nl_composition.py` drift only. The other language test files that still pin 1,704 carry the same stale style and are the next housekeeping candidate; no runtime change is made unless a declared case needs one.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Level the other language tests that still pin 1,704** — the same stale-style housekeeping for `test_language_sources.py`, `test_prose_*.py` and `test_yaml_*.py` and their stored reports, only if the owner or the queue asks.
2. **Extend the Stepwise gap probe only if needed** — add a new declared case only when a later change touches a multi-step path or the owner names a missing case; keep the existing 12 questions unchanged.
3. **Parked owner items** — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
