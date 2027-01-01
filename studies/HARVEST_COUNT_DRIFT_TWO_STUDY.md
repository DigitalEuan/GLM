# Harvest count drift, second pass: level the nl_composition pins and stored report to the live harvest

## Tier 0 — the coarse read

**Question.** Can the queued `test_nl_composition.py` harvest count drift — the live harvest count of 1,903 records and 568 YAML records against pins of 1,877 and 542, plus a stale stored measurement — be repaired as a separate housekeeping round, with no runtime logic change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** Pre-registered only; no pin, task, test or stored-report edit yet. The live harvest on the current tree reads 1,903 records, with 568 YAML records and 87 derivations. Two later study manifests gave the growth from the pinned 1,877 records (542 YAML). The `test_nl_composition.py` baseline fails 3 of 26 tests: count pins, live-check count pins and the stale stored measurement. This round will raise `HARVEST_MINIMUMS` for `yaml` to the live count, update the exact total pins in the test file, re-take the stored report with its own writer, and bring `NL_COMPOSITION_STUDY.md` and its manifest level. This study's own manifest adds one YAML record, so the pins will use the measured counts after the manifest joins.

**Deciding figure.** Baseline 23 passed, 3 failed in `test_nl_composition.py`; live harvest 1,903 records (45 prose, 568 YAML, 87 derivations, 1,203 structured records); declared minima yaml 542, derivations 87; test pins 1,877; stored report stale; 0 files to change under `runtime/` or `evaluation/`.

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
| **T1** | pre-registration and baseline | this study and its manifest are committed before any edit to the tasks module, test file or stored report; the baseline above is measured on the current tree |
| **T2** | harvest count pins repaired | `HARVEST_MINIMUMS["yaml"]` is raised from 542 to the live count after this manifest joins; the exact total and verify totals in `test_nl_composition.py` are raised from 1,877 to that live count; derivations stay 87; other entries and assertions unchanged |
| **T3** | stored measurement re-taken | `src/glm_universal/reasoning/_data/nl_composition_study.json` is written by `python -m glm_universal.reasoning.nl_composition`; `NC.current()` is not `None`; stored digest equals live digest; stored report reads 8 of 8 marks, 0 missed, 0 failed source checks, checked = fresh_total = total, derivations_rechecked 87, and 0 minimum gaps |
| **T4** | live check and composition hold | `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = total and derivations_rechecked 87; all five groups pass; `test_nl_composition.py` passes 26 of 26 |
| **T5** | minimal scope | the round changes only `reasoning/nl_composition_tasks.py`, `tests/test_nl_composition.py`, `reasoning/_data/nl_composition_study.json`, `studies/NL_COMPOSITION_STUDY.md` and its manifest, this study and its manifest, and record files; 0 files under `runtime/` or `evaluation/` change |
| **T6** | non-interference and holds | no other stored report, cache, label, calibration gate or iron catch test (`55.84` against `55.845`, D-021) changes; `source_material/` is unchanged; no held check runs and no Lean claim is made |
| **T7** | record and checks | `studies/NL_COMPOSITION_STUDY.md` and its manifest carry the live harvest count; `STATUS.md`, `WORK.yaml`, `SCALE_CALIBRATION_STUDY.md` §7 and the study manifest carry the result; `brief --check`, `dates`, `git diff --check` and `test_nl_composition.py` pass |
| **T8** | commit and push | the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` |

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
