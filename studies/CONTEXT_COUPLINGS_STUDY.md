# Context couplings — the wave-driven oscillator and the generator-driven LC circuit

## Tier 0 — the coarse read

**Question.** Can the contextual domain frame declare the two couplings still left open by Phase 170 — a wave driving an oscillator, and a generator driving an LC circuit — without moving any answer given by the original six contexts?

**Verdict.** Yes. The frame adds two contexts to the six of Phase 170: `wave-drive` (a wave drives the oscillator), which joins `angle` across W9/W13 for this question, and `generator-lc` (a generator drives the lc circuit), which joins `angular_frequency` across W13/W14 for this question. With the context *a wave drives the oscillator*, angular frequency from angular velocity gives `angular_frequency = angular_velocity`, its reverse gives `angular_velocity = angular_frequency`, and angular frequency from power and torque gives `angular_frequency = power / torque`; all three are refused without the context. With the context *a generator drives the lc circuit*, spring constant from mass, inductance and capacitance gives `spring_constant = mass / inductance / capacitance`, and angular frequency from inductance and capacitance keeps `(1 / inductance / capacitance)^(1/2)`; the spring-constant question is refused without the context. The union's junction table is unchanged, and the old six contexts keep their Phase 170 probe outcomes.

**Deciding figure.** 5 of 5 marks K1-K5 met: 8 contexts (6 old, 2 new), 3 wave-drive answers and 3 without-context refusals, 1 generator-lc cross-wheel answer and 1 unchanged LC answer, 0 moved old probes, 0 float sites; 5 tests pass in `test_context_couplings.py`.

**Recomputed by.** `glm_universal.engineering.context_couplings.couplings_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026: this study is Phase 338, declared before the code.*

## 1. The two new contexts, declared first

`engineering/context_frames.py` keeps the six contexts of Phase 170 unchanged and adds two `Context` records:

| context | phrase | join | reason |
|---|---|---|---|
| `wave-drive` | *a wave drives the oscillator* | `angle` across W9/W13 for this question | the oscillator is driven by the wave, so the oscillator's turn and the wave's turn are one for this question |
| `generator-lc` | *a generator drives the lc circuit* | `angular_frequency` across W13/W14 for this question | the LC circuit is driven at the mechanical oscillator's frequency, so the mechanical and electrical angular frequencies are one for this question |

The wave coupling uses the same W9/W13 `angle` bridge as `rotating-drive`, read in the other direction. The generator coupling crosses the W13/W14 `angular_frequency` non-identity only for the question that asks for it; the fifteen-wheel union and its non-identities are not modified.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **K1** | eight contexts are declared; the old six keep their pins, joins and phrases; the two new joins are `(('W9', 'W13'), ('angle',))` and `(('W13', 'W14'), ('angular_frequency',))` | `couplings_report()` and `test_context_couplings.py` |
| **K2** | with *a wave drives the oscillator*, `angular_frequency` from `angular_velocity` gives `angular_frequency = angular_velocity`, its reverse gives `angular_velocity = angular_frequency`, and `angular_frequency` from `power` and `torque` gives `angular_frequency = power / torque`; all three are refused without the context | `couplings_report()["wave"]` and the tests |
| **K3** | with *a generator drives the lc circuit*, `spring_constant` from `mass`, `inductance` and `capacitance` gives `spring_constant = mass / inductance / capacitance`, and `angular_frequency` from `inductance` and `capacitance` keeps `(1 / inductance / capacitance)^(1/2)`; the spring-constant question is refused without the context | `couplings_report()["generator"]` and the tests |
| **K4** | the union's junction table is unchanged by every context, and the old six contexts keep their Phase 170 probe outcomes | `union_unchanged`, `old_probes_ok` and `context_frames.py` tests |
| **K5** | the path uses exact arithmetic with no float site, and no held check or Lean verification is claimed | `model_float_sites == {}`, `exact_path_ok`, the study and tests |

**Yes.** All five marks hold: K1-K5 met.

## 3. Files and checks

* The contexts: `src/glm_universal/engineering/context_frames.py`.
* The report: `src/glm_universal/engineering/context_couplings.py`.
* The tests: `src/glm_universal/tests/test_context_couplings.py` (5 tests) and the updated `src/glm_universal/tests/test_context_frames.py` (eight declared contexts).
* The prior study: `studies/CONTEXT_FRAMES_STUDY.md` (the six original contexts).
* This study: `studies/CONTEXT_COUPLINGS_STUDY.md` and `studies/CONTEXT_COUPLINGS_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_frames.py src/glm_universal/tests/test_domains.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 339 review: dates and the module note fixed, the two answer helpers become one summary helper; 5 of 5 marks K1-K5 still met).*

*Last altered 18 December 2026 (Phase 338).*
