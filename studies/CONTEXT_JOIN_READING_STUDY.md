# Context join reading — the three joins said in words

## Tier 0 — the coarse read

**Question.** Can the contextual domain frame also declare in words the reading of its three join contexts — `rotating-drive`, `wave-drive` and `generator-lc` — so all ten declared contexts carry a reading without moving any old answer, pin or held mark?

**Verdict.** Pre-registered only; no code, answer or mark edit yet. The three join contexts carry no reading after Phase 550; all seven pin contexts already carry one. This study declares marks J1–J4 before the code, adds the three readings to one definition in `context_frames.py`, and reports them through `context_join_reading.py`.

**Deciding figure.** Pre-registered only: 3 join contexts with no reading, 7 pin contexts with one, 10 declared contexts, 0 code and 0 tests written yet.

**Recomputed by.** `glm_universal.engineering.context_join_reading.join_reading_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 607; pre-registration before any code or measurement).*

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

## 3. What this study does not claim

It changes no pin, no join pair, no answer formula and no union junction. It runs no held check, stored retake or Lean build (Q-002, Q-003) and claims no Lean verification. It does not touch `source_material/`.

## 4. Files and scope

The pre-registration touches only this study and its manifest. The later edit changes `engineering/context_frames.py`, `engineering/context_join_reading.py`, `engineering/context_source_reading.py`, `engineering/context_oscillator_reading.py`, their focused tests, the wiring census pins, `DIGEST.md`, `WORK.yaml`, `STATUS.md`, this study and its manifest.
