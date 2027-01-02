# Context oscillator reading — the spring and LC angular frequencies said in words

## Tier 0 — the coarse read

**Question.** Can the contextual domain frame also declare in words the reading of the angular frequency of a mass on a spring and of an lc circuit, so all ten declared contexts carry a reading without moving any old context, answer or mark?

**Verdict.** Yes. The frame's two oscillator pin contexts now declare their readings in words: `oscillator-spring` pins `angular_frequency` to W13 and `oscillator-lc` pins `angular_frequency` to W14. Angular frequency from spring constant and mass answers `angular_frequency = (spring_constant / mass)^(1/2)` with the spring reading, and angular frequency from inductance and capacitance answers `angular_frequency = (1 / inductance / capacitance)^(1/2)` with the lc reading; reactance and inductance answer `angular_frequency = reactance / inductance`. The cross-pin questions are refused with no derivation remaining. All ten declared contexts now carry a reading, the five energy pins and the two oscillator pins, and the three joins carry none. The union table is unchanged, and the old probes, coupling marks, reading marks, energy marks and source readings stay met.

**Deciding figure.** 4 of 4 marks O1-O4 met: 2 remaining oscillator contexts now with readings (10 of 10 contexts read, 5 energy pins and 2 oscillator pins), 2 spring and 2 lc answers with their readings, 2 cross-pin refusals, 0 moved old marks, 0 float sites; 4 tests pass in `test_context_oscillator_reading.py`.

**Recomputed by.** `glm_universal.engineering.context_oscillator_reading.oscillator_reading_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 550: declared and measured in one round).*

## 1. The two readings, declared first

`engineering/context_frames.py` keeps the ten declared contexts, the pins and the joins unchanged, and gives the two oscillator pin contexts their readings in words:

| context | phrase | pin | reading |
|---|---|---|---|
| `oscillator-spring` | *the oscillator is a mass on a spring* | `angular_frequency` to W13 | the angular frequency of a mass on a spring, the square root of spring constant over mass |
| `oscillator-lc` | *the oscillator is an lc circuit* | `angular_frequency` to W14 | the angular frequency of an lc circuit, one over the square root of inductance times capacitance, or reactance over inductance |

W13 is period and the mass-spring oscillator; its angular frequency from spring constant and mass is `(spring_constant / mass)^(1/2)`. W14 is inductors and the LC circuit; its angular frequency from inductance and capacitance is `(1 / inductance / capacitance)^(1/2)`, and from reactance and inductance is `reactance / inductance`. The declared contexts stay 10 in number. With the five energy readings of Phases 340, 548 and 549, all 7 pin contexts declare a reading in words and all 10 contexts carry one. The 3 joins (`rotating-drive`, `wave-drive` and `generator-lc`) carry no reading. The fifteen-wheel union and its junction table are not changed.

## 2. What the contexts answer

| question | context | answer | wheel |
|---|---|---|---|
| angular frequency from spring constant and mass | spring | `angular_frequency = (spring_constant / mass)^(1/2)` | W13 |
| angular frequency from inductance and capacitance | lc | `angular_frequency = (1 / inductance / capacitance)^(1/2)` | W14 |
| angular frequency from reactance and inductance | lc | `angular_frequency = reactance / inductance` | W14 |

Each answer carries its context's reading in the frame description. The cross-pin controls are refused with `no derivation remains in this frame`: the spring context on the lc inputs and the lc context on the spring inputs. The old probes, coupling marks, reading marks, energy marks and source reading marks stay met.

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **O1** | `oscillator-spring` and `oscillator-lc` declare their readings in words; all ten declared contexts read and the three joins carry none; the union table is untouched | `oscillator_reading_report()["checks"]["declared_ok"]` and `["union_unchanged"]` |
| **O2** | the spring and lc angular-frequency questions answer with their wheel and reading, and the cross-pin questions are refused | `oscillator_reading_report()["spring"]`, `["lc"]`, `["cross"]` |
| **O3** | the old probes, coupling marks, reading marks, energy marks and source readings still hold | `["old_ok"]` |
| **O4** | the path has no float site and no held check or Lean claim is made | `["exact_path_ok"]`, the study and tests |

**Yes.** All 4 marks hold: O1-O4 met. There are 2 cross-pin refusals, 5 energy pins read, 2 oscillator pins read, 10 of 10 contexts read, 0 moved old marks and 0 float sites.

## 4. The closing read, files and checks

Yes. The frame's two oscillator pin contexts now declare their readings in words: `oscillator-spring` pins `angular_frequency` to W13 and `oscillator-lc` pins `angular_frequency` to W14. Angular frequency from spring constant and mass answers `angular_frequency = (spring_constant / mass)^(1/2)` with the spring reading, and angular frequency from inductance and capacitance answers `angular_frequency = (1 / inductance / capacitance)^(1/2)` with the lc reading; reactance and inductance answer `angular_frequency = reactance / inductance`. The cross-pin questions are refused with no derivation remaining. All ten declared contexts now carry a reading, the five energy pins and the two oscillator pins, and the three joins carry none. The union table is unchanged, and the old probes, coupling marks, reading marks, energy marks and source readings stay met.

* The contexts and readings: `src/glm_universal/engineering/context_frames.py`.
* The report: `src/glm_universal/engineering/context_oscillator_reading.py`.
* The tests: `src/glm_universal/tests/test_context_oscillator_reading.py` (4 tests), with the updated reading counts in `test_context_reading.py` and `test_context_source_reading.py`.
* Prior studies: `studies/CONTEXT_FRAMES_STUDY.md` §7.5, `studies/CONTEXT_READING_STUDY.md`, `studies/CONTEXT_ENERGY_STUDY.md`, `studies/CONTEXT_SOURCE_READING_STUDY.md`.
* This study: `studies/CONTEXT_OSCILLATOR_READING_STUDY.md` and `studies/CONTEXT_OSCILLATOR_READING_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_oscillator_reading.py src/glm_universal/tests/test_context_source_reading.py src/glm_universal/tests/test_context_energy.py src/glm_universal/tests/test_context_frames.py src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_language.py src/glm_universal/tests/test_context_reading.py src/glm_universal/tests/test_context_offer.py -q`, `tools brief --check`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
