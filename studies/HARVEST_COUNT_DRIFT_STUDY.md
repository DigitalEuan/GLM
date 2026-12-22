# Harvest count drift: bring the test_nl_composition.py pins and stored report level

## Tier 0 — the coarse read

**Question.** Can the queued `test_nl_composition.py` harvest count drift — the live harvest count against stale 1,704-record pins and a stale stored measurement — be repaired as a separate housekeeping round, with no runtime change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** Pending measurement after pre-registration: this document declares a housekeeping repair before any file edit. The repair raises the stale harvest counts in `reasoning/nl_composition_tasks.py` and `test_nl_composition.py` to the live measured counts and re-takes the stored `nl_composition_study.json` with its own writer. No runtime or evaluation code changes, and the Stepwise path is not touched.

**Deciding figure.** This pre-registration declares 26 tests in `test_nl_composition.py` (baseline on the current tree: 23 passed, 3 failed), a live harvest of 1,867 records before this round's manifest (45 prose, 532 YAML, 87 derivations) and a stale stored measurement digest; after the repair all 26 tests must pass and the stored report must be fresh with 8 of 8 marks.

**Recomputed by.** `glm_universal.reasoning.nl_composition.nl_composition_report` and `test_nl_composition.py`; not re-taken in this pre-registration round.

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 477 (directives D7 and D13; owner direction D-021, D-022 and D-024): the queued `test_nl_composition.py` harvest count drift is pre-registered here before any test, task or stored-report edit.*

## 0. What this document is

The queued development task is the `test_nl_composition.py` harvest count drift, recorded as `1863` against `1704` in Phases 475 and 476. The harvest is live from the repository sources: every study manifest in `studies/*.yaml` joins it as a `yaml` record, and every declared derivation in `derive_rule.DECLARED` joins it as a `derivation` record. Phases since 17 December 2026 (Phase 319) added study manifests and derivations without raising the pins in `test_nl_composition.py` and `reasoning/nl_composition_tasks.py`, so the stored measurement is now stale and three tests fail.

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
| **T1** | pre-registration and baseline | this study and its manifest are committed before any edit to the tasks module, test file or stored report; the baseline of §0 is measured on the current tree | pending |
| **T2** | harvest count pins repaired | `HARVEST_MINIMUMS` is raised to the measured `yaml` and `derivations` counts with the other 12 entries unchanged; `test_nl_composition.py` pins total, verify totals and derivations re-checked to the measured counts; the counts assertion passes exactly with 0 minimum gaps | pending |
| **T3** | stored measurement re-taken | `src/glm_universal/reasoning/_data/nl_composition_study.json` is written by its own writer `python -m glm_universal.reasoning.nl_composition`; `NC.current()` is not `None`; the stored digest equals the live digest; the stored report reads 8 of 8 marks held, 0 missed, 0 failed source checks, verification checked = fresh_total = total, derivations_rechecked 87 and 0 minimum gaps | pending |
| **T4** | live check and composition hold | `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = total and derivations_rechecked 87; all five groups pass (10 dialogue, 14 composition, 14 paraphrase, 8 refusal, 8 old); `test_nl_composition.py` passes 26 of 26 | pending |
| **T5** | minimal scope | the round changes only `reasoning/nl_composition_tasks.py`, `tests/test_nl_composition.py`, the stored report `reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, this study and its manifest, and the records; 0 files under `runtime/` or `evaluation/` change and the Stepwise path is unchanged | pending |
| **T6** | non-interference and holds | no other stored report, cache, label, calibration gate or the iron catch test (`55.84` against `55.845`, D-021) changes; no held check runs and no Lean verification is claimed; other language test files that still pin 1,704 are not edited and are named as the next task | pending |
| **T7** | record and checks | this study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and `reasoning/README.md` carry the result, the benefit note and the next-task note; `study_manifest --check`, `brief --check`, `dates`, `intake check`, the tier report and `git diff --check` pass | pending |
| **T8** | commit and push | the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | pending |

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

Pending measurement after pre-registration. The later round records the final live counts, the test result (expected 26 passed, 0 failed), the stored report freshness and marks, the diff scope and the check results.

## 5. Files and scope

This pre-registration touches only this study and its manifest. The later housekeeping round will change `src/glm_universal/reasoning/nl_composition_tasks.py`, `src/glm_universal/tests/test_nl_composition.py`, `src/glm_universal/reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, and the records `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `src/glm_universal/tests/README.md` and `src/glm_universal/reasoning/README.md`. No other file changes.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** The harvest is the machine's live meaning store, and its tests must tell a real regression from a stale pin. With the pins and stored report level again, `test_nl_composition.py` guards the harvest, the live source check and all eight composition marks instead of failing on counts that grew as studies and derivations were added.

**Why the next tasks are next.** This queued item is the `test_nl_composition.py` drift only. The other language test files that still pin 1,704 carry the same stale style and are the next housekeeping candidate; no runtime change is made unless a declared case needs one.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Level the other language tests that still pin 1,704** — the same stale-style housekeeping for `test_language_sources.py`, `test_prose_*.py` and `test_yaml_*.py` and their stored reports, only if the owner or the queue asks.
2. **Extend the Stepwise gap probe only if needed** — add a new declared case only when a later change touches a multi-step path or the owner names a missing case; keep the existing 12 questions unchanged.
3. **Parked owner items** — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
