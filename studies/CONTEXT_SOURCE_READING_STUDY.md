# Context source reading — the delivered energy and the inductor's stored energy said in words

## Tier 0 — the coarse read

**Question.** Can the contextual domain frame also declare in words the reading of the energy delivered over a time and the energy stored in an inductor, so every energy pin tells what its energy is without moving any old context, answer or mark?

**Verdict.** Yes. The frame's two remaining energy pin contexts now declare their readings in words: `energy-delivered` pins `energy` to W15 and `energy-stored-inductor` pins `energy` to W14. Energy from power and time answers `energy = power * time` and energy from charge and voltage answers `energy = charge * voltage`, each with the delivered reading; energy from inductance and current answers `energy = 1/2 * inductance * current^2` with the inductor reading. The cross-pin questions are refused with no derivation remaining. Five of the ten declared contexts now carry a reading, the five energy pins, and the two oscillator pins and three joins carry none. The union table is unchanged, and the old probes, coupling marks, reading marks and energy marks stay met.

**Deciding figure.** 4 of 4 marks S1-S4 met: 2 remaining energy contexts now with readings (5 of 10 contexts read, 5 energy pins), 2 delivered answers and 1 inductor answer with their readings, 4 cross-pin refusals, 0 moved old marks, 0 float sites; 4 tests pass in `test_context_source_reading.py`.

**Recomputed by.** `glm_universal.engineering.context_source_reading.source_reading_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 549: declared and measured in one round).*

## 1. The two readings, declared first

`engineering/context_frames.py` keeps the ten declared contexts, the pins and the joins unchanged, and gives the two remaining energy pin contexts their readings in words:

| context | phrase | pin | reading |
|---|---|---|---|
| `energy-delivered` | *the energy is delivered over a time* | `energy` to W15 | the energy delivered over a time, power times that time, or charge times voltage |
| `energy-stored-inductor` | *the energy is stored in an inductor* | `energy` to W14 | the energy stored in an inductor, one half of inductance times current squared |

W15 is charge and energy over time; its energy axiom is `energy = power * time`, and the delivered energy from charge and voltage is `charge * voltage` through W1 and W15. W14 is inductors and the LC circuit; its energy axiom is `energy = 1/2 * inductance * current^2`. The declared context count stays at 10. With the stored-capacitor reading of Phase 340 and the kinetic and thermal readings of Phase 548, all 5 energy pins declare a reading in words. The 2 oscillator pins (`oscillator-spring` and `oscillator-lc`) and the 3 joins (`rotating-drive`, `wave-drive` and `generator-lc`) carry no reading. The fifteen-wheel union and its junction table are not changed.

## 2. What the contexts answer

| question | context | answer | wheel |
|---|---|---|---|
| energy from power and time | delivered | `energy = power * time` | W15 |
| energy from charge and voltage | delivered | `energy = charge * voltage` | W1+W15 |
| energy from inductance and current | inductor | `energy = 1/2 * inductance * current^2` | W14 |

Each answer carries its context's reading in the frame description. The cross-pin controls are refused with `no derivation remains in this frame`: the delivered context on the inductor inputs, the inductor context on the delivered inputs, the inductor context on the stored-charge inputs, and the delivered context on the kinetic inputs. The old probes, coupling marks, reading marks and energy marks stay met.

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **S1** | `energy-delivered` and `energy-stored-inductor` declare their readings in words; the five energy pins read and the oscillator pins and joins carry none; the union table is untouched | `source_reading_report()["checks"]["declared_ok"]` and `["union_unchanged"]` |
| **S2** | the delivered and inductor questions answer with their wheel and reading, and the cross-pin questions are refused | `source_reading_report()["delivered"]`, `["inductor"]`, `["cross"]` |
| **S3** | the old probes, coupling marks, reading marks and energy marks still hold | `["old_ok"]` |
| **S4** | the path has no float site and no held check or Lean claim is made | `["exact_path_ok"]`, the study and tests |

**Yes.** All 4 marks hold: S1-S4 met.

## 4. The closing read, files and checks

Yes. The frame's two remaining energy pin contexts now declare their readings in words: `energy-delivered` pins `energy` to W15 and `energy-stored-inductor` pins `energy` to W14. Energy from power and time answers `energy = power * time` and energy from charge and voltage answers `energy = charge * voltage`, each with the delivered reading; energy from inductance and current answers `energy = 1/2 * inductance * current^2` with the inductor reading. The cross-pin questions are refused with no derivation remaining. Five of the ten declared contexts now carry a reading, the five energy pins, and the two oscillator pins and three joins carry none. The union table is unchanged, and the old probes, coupling marks, reading marks and energy marks stay met.

* The contexts and readings: `src/glm_universal/engineering/context_frames.py`.
* The report: `src/glm_universal/engineering/context_source_reading.py`.
* The tests: `src/glm_universal/tests/test_context_source_reading.py` (4 tests), with the updated reading count in `test_context_reading.py`.
* Prior studies: `studies/CONTEXT_FRAMES_STUDY.md` §7.5, `studies/CONTEXT_READING_STUDY.md`, `studies/CONTEXT_ENERGY_STUDY.md`.
* This study: `studies/CONTEXT_SOURCE_READING_STUDY.md` and `studies/CONTEXT_SOURCE_READING_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_source_reading.py src/glm_universal/tests/test_context_energy.py src/glm_universal/tests/test_context_frames.py src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_language.py src/glm_universal/tests/test_context_reading.py src/glm_universal/tests/test_context_offer.py -q`, `tools brief --check`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
