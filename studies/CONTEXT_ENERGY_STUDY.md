# Context energy — the moving body's kinetic energy and the heated body's thermal energy

## Tier 0 — the coarse read

**Question.** Can the contextual domain frame also declare which energy is meant when the energy is a moving body's kinetic energy or a heated body's thermal energy, so the question names the wheel and its reading without moving any old context, answer or mark?

**Verdict.** Yes. The frame now declares ten contexts: the six of Phase 170, the two couplings of Phase 338 and two new energy contexts. `energy-kinetic` pins `energy` to W5 (the kinetic energy of a moving body) and `energy-thermal` pins `energy` to W8 (the thermal energy of a heated body). Each carries its reading in words. Energy from mass and velocity answers with W5 and its reading; energy from mass, specific heat capacity and temperature answers with W8 and its reading. The cross-pin questions are refused with no derivation remaining. A declared four-input tie is ambiguous without a context and resolves to W5 under the kinetic context and W8 under the thermal context; both contexts together are refused as disagreeing. The union table is unchanged, the old probes, coupling marks and reading marks stay met, and the path has no float site.

**Deciding figure.** 4 of 4 marks E1-E4 met: 10 contexts (8 old, 2 new), 2 kinetic answers with W5, 2 thermal answers with W8, 2 cross-pin refusals, 1 four-input tie resolved both ways, 0 moved old marks, 0 float sites; 4 tests pass in `test_context_energy.py`.

**Recomputed by.** `glm_universal.engineering.context_energy.energy_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 548: declared and measured in one round).*

## 1. The two new contexts, declared first

`engineering/context_frames.py` keeps the eight declared contexts unchanged and declares 10 contexts in all: the six of Phase 170, the two couplings of Phase 338 and the two new `Context` records below, each with its reading in words:

| context | phrase | pin | reading |
|---|---|---|---|
| `energy-kinetic` | *the energy is the kinetic energy of a moving body* | `energy` to W5 | the kinetic energy of a moving body, one half of mass times velocity squared |
| `energy-thermal` | *the energy is the thermal energy of a heated body* | `energy` to W8 | the thermal energy of a heated body, mass times specific heat capacity times temperature |

W5 is linear dynamics and work-energy; its energy axiom is `energy = 1/2 * mass * velocity^2`. W8 is thermal physics and heat transfer; its energy axiom is `energy = mass * specific_heat_capacity * temperature`. The declared non-identity table already splits W5 from W8 (`kinetic energy against stored heat`), so this round adds question-level pins, not a new global junction. The fifteen-wheel union and its junction table are not changed.

## 2. What the contexts answer

| question | context | answer | wheel |
|---|---|---|---|
| energy from mass and velocity | kinetic | `energy = 1/2 * mass * velocity^2` | W5 |
| energy from momentum and mass | kinetic | `energy = 1/2 * momentum^2 / mass` | W5 |
| energy from mass, specific heat capacity and temperature | thermal | `energy = mass * specific_heat_capacity * temperature` | W8 |
| energy from temperature and entropy | thermal | `energy = temperature * entropy` | W8 |

Both kinetic answers carry the kinetic reading, and both thermal answers carry the thermal reading in the frame description. The cross-pin controls are refused: the kinetic context on the thermal inputs and the thermal context on the kinetic inputs each report `no derivation remains in this frame`, so no remaining derivation answers. The old probes, coupling marks and reading marks stay met.

The declared tie control takes four inputs, `energy` from `mass`, `velocity`, `specific_heat_capacity` and `temperature`. Without a context the licensed union finds two formulas and refuses as ambiguous: `energy = 1/2 * mass * velocity^2` (W5) and `energy = mass * specific_heat_capacity * temperature` (W8). With the kinetic context it answers the W5 formula; with the thermal context it answers the W8 formula. Both contexts together are refused because they say different things about `energy`. The described English question shape carries up to three inputs, so this four-input tie is an exact module control rather than an English question.

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **E1** | two energy contexts are declared with pins W5 and W8 and their readings; the old eight are unchanged and the union table is untouched | `energy_report()["checks"]["declared_ok"]` and `["union_unchanged"]` |
| **E2** | the kinetic and thermal questions answer with their wheel and reading, and the cross-pin questions are refused | `energy_report()["kinetic"]`, `["thermal"]`, `["cross"]` |
| **E3** | the declared four-input energy tie is ambiguous without a context and resolves to W5 under kinetic and W8 under thermal; both contexts together are refused as disagreeing | `energy_report()["tie"]` |
| **E4** | the old probes, coupling marks and reading marks hold; the path has no float site and no held check or Lean claim is made | `["old_ok"]`, `["exact_path_ok"]`, the study and tests |

**Yes.** All four marks hold: E1-E4 met.

## 4. Files and checks

* The contexts and readings: `src/glm_universal/engineering/context_frames.py`.
* The report: `src/glm_universal/engineering/context_energy.py`.
* The tests: `src/glm_universal/tests/test_context_energy.py` (4 tests), with updated context counts in `test_context_frames.py`, `test_context_couplings.py`, `test_context_language.py` and `test_context_reading.py`.
* Prior studies: `studies/CONTEXT_FRAMES_STUDY.md` §7.5, `studies/CONTEXT_COUPLINGS_STUDY.md`, `studies/CONTEXT_READING_STUDY.md`.
* This study: `studies/CONTEXT_ENERGY_STUDY.md` and `studies/CONTEXT_ENERGY_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_energy.py src/glm_universal/tests/test_context_frames.py src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_language.py src/glm_universal/tests/test_context_reading.py src/glm_universal/tests/test_context_offer.py -q`, `tools brief --check`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
