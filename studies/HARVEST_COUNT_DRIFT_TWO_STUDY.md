# Harvest count drift, second pass: level the nl_composition pins and stored report to the live harvest

## Tier 0 — the coarse read

**Question.** Can the queued `test_nl_composition.py` harvest count drift — the live harvest count of 1,903 records and 568 YAML records against pins of 1,877 and 542, plus a stale stored measurement — be repaired as a separate housekeeping round, with no runtime logic change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** Repaired. The live harvest after this study's manifest joins reads 1,904 records (45 prose, 569 YAML, 87 derivations, 1,203 structured records). `HARVEST_MINIMUMS["yaml"]` is raised from 542 to 569, the `test_nl_composition.py` total pins are raised from 1,877 to 1,904, and the stored report is re-taken by its own writer. The test file passes 26 of 26 tests (baseline 23 passed, 3 failed); the stored report is fresh with 8 of 8 marks, 0 failed source checks and 0 minimum gaps. No runtime or evaluation logic, label, calibration gate or supplied material changes; no held check runs.

**Deciding figure.** 26 of 26 tests pass in `test_nl_composition.py` (baseline 23 passed, 3 failed); 1,904 harvested records with 0 failed source checks and 87 derivations re-checked; stored report fresh with 8 of 8 marks and 0 minimum gaps; 0 files changed under `runtime/` or `evaluation/`.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (Phase 605; pre-registration before any edit to the tasks module, test file or stored report).*

## 0. What this document is

`SCALE_CALIBRATION_STUDY.md` §7 queued this housekeeping item: the `test_nl_composition.py` harvest count drift is separate from calibration, and its repair belongs in its own round. Phases 602 and 603 added two study manifests to `studies/`, so the live definition harvest grew by 26 records without raising the pins in `reasoning/nl_composition_tasks.py` or `tests/test_nl_composition.py`. The stored `nl_composition_study.json` measurement also became stale. This is a bookkeeping fault, not a runtime or reasoning regression.

Baseline on the current tree before any edit in this round:

| measure | baseline |
|---|---|
| `pytest src/glm_universal/tests/test_nl_composition.py -q` | 23 passed, 3 failed |
| live harvest total | 1,903 records |
| live harvest counts | prose 45, yaml 568, physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, law 2, form 22, fact 4, measure 64, derivation 87 |
| declared `HARVEST_MINIMUMS` in `reasoning/nl_composition_tasks.py` | yaml 542, derivations 87 (the other 12 entries match the live counts) |
| `test_nl_composition.py` pins | total and verify totals 1,877; derivations rechecked 87 |
| `NC.state()` | stale; `NC.current()` is `None` |
| live `NC.nl_composition_report()` | 8 of 8 marks; all five groups pass |

The three failing tests are `TestTheHarvest::test_the_declared_minimum_counts_exactly`, `TestTheHarvest::test_every_record_passes_the_live_source_check`, and `TestTheRuntimeAndTheMeasurement::test_the_declared_benchmark_and_stored_measurement_hold`.

## 1. Marks, declared before any edit

| mark | what is measured | met when |
|---|---|---|
| **T1** | pre-registration and baseline | this study and its manifest are committed before any edit to the tasks module, test file or stored report; the baseline above is measured on the current tree | met (pre-registration committed `6b0adc00` before any other edit; baseline 23 passed, 3 failed; live 1,903 records and 568 YAML before this manifest) |
| **T2** | harvest count pins repaired | `HARVEST_MINIMUMS["yaml"]` is raised from 542 to the live count after this manifest joins; the exact total and verify totals in `test_nl_composition.py` are raised from 1,877 to that live count; derivations stay 87; other entries and assertions unchanged | met (`HARVEST_MINIMUMS["yaml"]` 542 -> 569; test pins 1,877 -> 1,904 in all four assertions; derivations stay 87; other entries and assertions unchanged) |
| **T3** | stored measurement re-taken | `src/glm_universal/reasoning/_data/nl_composition_study.json` is written by `python -m glm_universal.reasoning.nl_composition`; `NC.current()` is not `None`; stored digest equals live digest; stored report reads 8 of 8 marks, 0 missed, 0 failed source checks, checked = fresh_total = total, derivations_rechecked 87, and 0 minimum gaps | met (stored report re-taken by its own writer; `NC.current()` is present; state fresh with digest `5bce61b3...8de0a3` equal to live; report 8 of 8 marks, 0 missed, 0 failed source checks, checked = fresh_total = 1,904, derivations_rechecked 87, minimum gaps 0) |
| **T4** | live check and composition hold | `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = total and derivations_rechecked 87; all five groups pass; `test_nl_composition.py` passes 26 of 26 | met (`DH.verify_harvest` ok True, 0 failed, checked = fresh_total = 1,904, derivations_rechecked 87; five groups pass; `26 passed in 53.28s`) |
| **T5** | minimal scope | the round changes only `reasoning/nl_composition_tasks.py`, `tests/test_nl_composition.py`, `reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, this study and its manifest, and record files; 0 files under `runtime/` or `evaluation/` change | met (only the declared task module, test file, stored report, composition study md/yaml, this study md/yaml and record/pin files changed; 0 files under `runtime/` or `evaluation/`) |
| **T6** | non-interference and holds | no other stored report, cache, label, calibration gate or iron catch test (`55.84` against `55.845`, D-021) changes; `source_material/` is unchanged; no held check runs and no Lean claim is made | met (no other stored report, cache, label, calibration gate or iron catch test changed; `source_material/` unchanged; no held check ran and no Lean claim is made) |
| **T7** | record and checks | `studies/NL_COMPOSITION_STUDY.md` and its manifest carry the live harvest count; `STATUS.md`, `WORK.yaml`, `SCALE_CALIBRATION_STUDY.md` §7 and the study manifest carry the result; `brief --check`, `dates`, `git diff --check` and `test_nl_composition.py` pass | met (composition study and manifest read 1,904; `STATUS.md`, `WORK.yaml`, `SCALE_CALIBRATION_STUDY.md` §7 and this manifest updated; `brief --check`, `dates`, `git diff --check` and `test_nl_composition.py` pass) |
| **T8** | commit and push | the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met in this round |

## 2. Exact protocol

1. Commit this study and its manifest before any other edit (mark T1).
2. Measure the live harvest after this manifest joins: expected 1,904 records with 569 YAML and 87 derivations.
3. Edit `reasoning/nl_composition_tasks.py` `HARVEST_MINIMUMS["yaml"]` to the live count and add a dated note.
4. Edit `src/glm_universal/tests/test_nl_composition.py` exact total pins to the live count and add a dated note; keep every assertion and the benchmark unchanged.
5. Edit `studies/NL_COMPOSITION_STUDY.md` Tier 0 verdict/deciding figure and its manifest to the live total and YAML count; keep the Phase 302 benchmark and marks intact.
6. Re-take `nl_composition_study.json` with `python -m glm_universal.reasoning.nl_composition` after all source and study edits.
7. Update `WORK.yaml` (active task, T12/row note or a new tag as appropriate), `STATUS.md` item 10 and `SCALE_CALIBRATION_STUDY.md` §7 to close the queued housekeeping item; update `test_wiring_round.py` pins for the new manifest.
8. Run `test_nl_composition.py`, `brief --check`, `dates`, `git diff --check`; commit and push. No held check runs.

## 3. Files and scope

This pre-registration touches only this study and its manifest. The later edit changes `src/glm_universal/reasoning/nl_composition_tasks.py`, `src/glm_universal/tests/test_nl_composition.py`, `src/glm_universal/reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and `studies/NL_COMPOSITION_STUDY.yaml`, and the records `WORK.yaml`, `STATUS.md`, `SCALE_CALIBRATION_STUDY.md` and `src/glm_universal/tests/test_wiring_round.py`. No runtime, evaluation, label, calibration-gate or supplied-material file changes.

## 4. What this study does not claim

It does not change the definition harvest, any meaning, any answer or any refusal. It does not repair the other language test files that may still hold older harvest pins. It runs no calibration or TAX reading and adds no fitted rule or spectrum. It does not run any held check or claim Lean verification.

## 5. Result

Measured 1 January 2027 after the pre-registration commit.

* **Harvest.** Live total 1,904 records: prose 45, YAML 569 (390 study manifests plus 179 other YAML records), physics 726, chemistry 118, molecules 51, mathematics 22, harmonics 28, lexicon 149, units 17, laws 2, forms 22, facts 4, measure words 64 and derivations 87. This study's manifest raised the YAML count by 1 against the 1,903 baseline. `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = 1,904, derivations_rechecked 87.
* **Pins.** `HARVEST_MINIMUMS["yaml"]` reads 569; `test_nl_composition.py` pins total and verify totals to 1,904; derivations stay 87. Minimum gaps are 0.
* **Stored report.** `python -m glm_universal.reasoning.nl_composition` wrote `reasoning/_data/nl_composition_study.json`; `NC.state()` reads fresh with digest `5bce61b34ebeef42c63eec28bd842d3d1b37870371ebe485a789a7a88d8de0a3`; `NC.current()` is present; 8 of 8 marks, 0 missed, 0 failed source checks, checked = fresh_total = 1,904, derivations_rechecked 87, minimum gaps 0.
* **Tests.** `test_nl_composition.py` reads 26 passed in 53.28s (baseline 23 passed, 3 failed).
* **Records and scope.** `NL_COMPOSITION_STUDY.md` and manifest read 1,904 records; `tests/README.md` row reads 1,904; `reasoning/README.md` records the raised YAML minimum. No runtime, evaluation, label, calibration-gate or supplied-material file changed. No held check ran.
