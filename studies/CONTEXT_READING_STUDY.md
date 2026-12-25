# Context reading — the stored energy said in words

## Tier 0 — the coarse read

**Question.** Can the capacitor context declare the reading of its stored energy in words, so the answer says what that energy is, without moving any other context, probe or coupling mark?

**Verdict.** Yes. The context `energy-stored-capacitor` now declares its reading in words: the energy after a steady current has charged the capacitor, with power taken at the final voltage. `derive_in_context` puts `says()` in the answer's frame description, so the stored-energy answers carry the reading while the delivered-energy answer and the other contexts carry none. The Phase 170 probes keep their grades and the five coupling marks K1-K5 stay met. The union table is unchanged and the path has no float site.

**Deciding figure.** 4 of 4 marks R1-R4 met: 1 capacitor context declaring the reading, 2 stored answers that say it and 1 delivered answer that does not, 0 moved old probes, 0 missed coupling marks, 0 float sites; 4 tests pass in `test_context_reading.py`.

**Recomputed by.** `glm_universal.engineering.context_reading.reading_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 340: declared before the code).*

## 1. The reading, declared first

`engineering/context_frames.py` gives `Context` an optional `reading` field. Only `energy-stored-capacitor` sets it:

> the energy after a steady current has charged the capacitor, with power taken at the final voltage

`Context.says()` adds `; reading: <the words>` when the field is set. `derive_in_context` already puts `says()` in the answer's frame description, so the stored-energy answers carry the reading while the delivered-energy answer and the other contexts carry none.

This fills the open item in `CONTEXT_FRAMES_STUDY.md` §6 and §7.5: the frame said the reading was in the certificate, not in words; now it is in words beside the certificate.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **R1** | only `energy-stored-capacitor` declares a reading; its `reading` field and `says()` carry the declared sentence | `reading_report()` and `test_context_reading.py` |
| **R2** | with *the energy is stored in a capacitor*, energy from power and time and from charge and voltage answer `1/2 * power * time` and `1/2 * charge * voltage` and say the reading; with *the energy is delivered over a time*, energy from power and time answers `power * time` and does not say it | `reading_report()["stored"]`, `["source"]`, `["delivered"]` and the tests |
| **R3** | the Phase 170 probes keep their grades and the five coupling marks K1-K5 stay met; the union table is unchanged | `old_ok` and the tests |
| **R4** | the path uses exact arithmetic with no float site, and no held check or Lean verification is claimed | `model_float_sites == {}`, `exact_path_ok`, the study and tests |

**Yes.** All four marks hold: R1-R4 met.

## 3. Files and checks

* The reading: `src/glm_universal/engineering/context_frames.py`.
* The report: `src/glm_universal/engineering/context_reading.py`.
* The tests: `src/glm_universal/tests/test_context_reading.py` (4 tests).
* Prior studies: `studies/CONTEXT_FRAMES_STUDY.md` §6, §7.5 and `studies/CONTEXT_COUPLINGS_STUDY.md`.
* This study: `studies/CONTEXT_READING_STUDY.md` and `studies/CONTEXT_READING_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_reading.py src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_frames.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 340).*
