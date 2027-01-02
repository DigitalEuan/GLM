# Context join reading — the three joins said in words

## Tier 0 — the coarse read

**Question.** Can the contextual domain frame also declare in words the reading of its three join contexts — `rotating-drive`, `wave-drive` and `generator-lc` — so all ten declared contexts carry a reading without moving any old answer, pin or held mark?

**Verdict.** Yes. The frame's three join contexts now declare their readings in words: `rotating-drive` and `wave-drive` join `angle` across W9/W13, and `generator-lc` joins `angular_frequency` across W13/W14. Rotating-drive and wave-drive angular frequency from angular velocity answer `angular_frequency = angular_velocity`, wave-drive angular velocity from angular frequency answers `angular_velocity = angular_frequency`, and generator-lc spring constant from mass, inductance and capacitance answers `spring_constant = mass / inductance / capacitance`, each with its join, wheel and reading; the same questions are refused without the context. All ten declared contexts now carry ten distinct readings. The union table is unchanged, and the old probes, coupling marks, reading marks, energy marks, source readings and oscillator readings stay met.

**Deciding figure.** 4 of 4 marks J1-J4 met: 3 join contexts now with readings (10 of 10 contexts read, 10 distinct readings), 4 join answers with their join, wheel and reading, 3 without-context refusals, 0 moved old marks, 0 float sites; 4 tests pass in `test_context_join_reading.py`.

**Recomputed by.** `glm_universal.engineering.context_join_reading.join_reading_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 607: pre-registered in `ab72b008` before any code or measurement, then implemented and measured in one round).*

## 1. The three readings, declared first

The three joins keep their phrases, their joins and the fifteen-wheel union unchanged, and each gets one reading in words:

| context | phrase | join | reading |
|---|---|---|---|
| `rotating-drive` | *a rotating body drives the wave* | joins `angle` across W9/W13 | the wave's angle is the rotating body's angle, so the wave's angular frequency is the body's angular velocity |
| `wave-drive` | *a wave drives the oscillator* | joins `angle` across W9/W13 | the oscillator's angle is the wave's angle, so the oscillator's angular frequency or angular velocity is the wave's |
| `generator-lc` | *a generator drives the lc circuit* | joins `angular_frequency` across W13/W14 | the lc circuit is driven at the mechanical oscillator's angular frequency, so the two angular frequencies and the spring constant relation are one |

W9 is wave kinematics, W13 is period and the mass-spring oscillator, W14 is inductors and the LC circuit. The declared contexts stay 10 in number, and each of the ten carries its own reading.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **J1** | the three joins declare their readings in words; all ten declared contexts read, ten distinct readings; the union table is untouched | `join_reading_report()["checks"]["declared_ok"]` and `["union_unchanged"]` |
| **J2** | the join questions answer with their join, wheel and reading, and the same questions are refused without the context | `join_reading_report()["joins"]`, `["without"]` |
| **J3** | the old probes, coupling marks, reading marks, energy marks, source readings and oscillator readings still hold | `["old_ok"]` |
| **J4** | the path has no float site and no held check or Lean claim is made | `["exact_path_ok"]`, the study and tests |

## 3. Result

Measured 2 January 2027 after the pre-registration commit `ab72b008`.

* **J1 met.** `context_frames.py` defines `ROTATING_DRIVE_READING`, `WAVE_DRIVE_READING` and `GENERATOR_LC_READING` once and attaches them to the three join contexts; all ten contexts carry ten distinct readings and the union junction table is unchanged.
* **J2 met.** Four join answers carry their join (`angle (W9=W13)` or `angular_frequency (W13=W14)`), their wheels and their reading; the rotating-drive angular-frequency, wave-drive reverse angular-velocity and generator-lc spring-constant controls are all refused without the context with `no union of the declared wheels derives`.
* **J3 met.** The Phase 170 probes, coupling marks K1-K5, reading marks R1-R4, energy marks E1-E4, source readings S1-S4 and oscillator readings O1-O4 all stay met; the old source and oscillator marks accept the later readings without losing their own marks.
* **J4 met.** `context_join_reading.py` and `context_frames.py` have 0 float sites and 0 certain float divisions; no held check, stored retake or Lean build ran and no Lean verification is claimed.
* **Tests.** `test_context_join_reading.py` passes 4 tests; the focused context tests pass with the updated reading counts in `test_context_reading.py`, `test_context_source_reading.py` and `test_context_oscillator_reading.py`.

## 4. What this study does not claim

It changes no pin, no join pair, no answer formula and no union junction. It runs no held check, stored retake or Lean build (Q-002, Q-003) and claims no Lean verification. It does not touch `source_material/`.

## 5. Files and scope

The pre-registration touched only this study and its manifest. The later edit changes `engineering/context_frames.py`, `engineering/context_join_reading.py`, `engineering/context_source_reading.py`, `engineering/context_oscillator_reading.py`, their focused tests, the wiring census pins, `DIGEST.md`, `WORK.yaml`, `STATUS.md`, this study and its manifest.
