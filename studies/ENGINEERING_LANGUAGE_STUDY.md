# Engineering languages — formula wheels, the Smith chart, analogies and delta-sigma

## Tier 0 — the coarse read

**Question.** The formula-wheel session record built three standalone engineering studies and named, as its first priority, running them against the GLM's own substrate. Can the GLM be asked electrical and mechanical questions in words — derive a formula-wheel spoke, check a formula at two dimensional layers, move a load onto the Smith chart, carry a problem between a spring and a circuit, say what a delta-sigma loop does — and answer them exactly, or refuse with a reason, without a wrong answer?

**Verdict.** Through the engineering surface the GLM answers every preregistered engineering question it was asked and refuses every one whose right outcome is a refusal, with no wrong answer, where both existing paths refused all of them; the register agrees with the corrected formula study on all 41 cases at both layers, and the rules that license the answers are proved.

**Deciding figure.** Of 63 preregistered questions the surface answers 53 correctly and refuses 10 correctly with 0 wrong, against 0 correct and 53 refused through both existing paths; the stress set written after the first run scored 27 correct, 10 correct refusals and 1 scored wrong on its first run.

**Recomputed by.** `glm_universal.engineering.study.engineering_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 13 December 2026 (Phase 245: the field §19 named is written for the five records that lacked it, from each item's own study, and the intake stands at 0 errors and 21 notes (`INTAKE_CAPABILITY_STUDY.md` §8).  Phase 244: §21 — the `intake gain` command writes a record's `glm_gain`; hidden_memory's field is written and the check's note is gone; and the frame of §20 was read again and lost an unread key, two unneeded phrasings, a sentence and four tests.  Phase 243: §19 declared the next development task and §20 took it — the hidden-memory benchmark in use, 8 checks of the frame and 6 of the 8 declared questions answered with 2 refused by name.  Phase 240: §16 declared and §17 taken — the
typed phasor operators across wheel W4's rotational pair, 4 statements and 7 of
10 declared questions answered, all seven marks met, and §15's *not read* line
closed.  Phase 239: §14 and §15, wheel W5.)*

---

## 1. What this round took, and from where

Not a candidate of [`STATUS.md`](../STATUS.md) §3.4. The round took the
supplied session record,
`source_material/formula_wheel/GLM_formula_wheel_study_session_record.md`,
with the three scripts and the candidate table supplied beside it
(`02_glm_formula_wheel_study_v2.py`, `06_glm_formula_wheel_suite.py`,
`08_glm_multidomain_evidence_suite.py`, `glm_smith_matching_candidates.csv`).
The record's own Priority 1 is *integrate the real GLM substrate*: run the
same cases through the register, read-only, with the same labels. Its
figures — 41/41, 16/16, 6/6 — measure standalone scripts against their own
expectations, and none of them measures a question put to the machine.

The Smith-chart and delta-sigma scripts the record names
(`glm_smith_chart_study.py`, `glm_smith_chart_extensions.py`,
`glm_delta_sigma_audio_study.py`) were not supplied. They were not needed:
the record describes each protocol closely enough to rebuild it exactly, and
the rebuilt versions are exact (`Fraction`) where the originals used floats.
The originals would be needed only to reproduce the record's float figures
byte for byte, which is not a goal of this round.

Before any engineering code existed the question set was committed on its
own (`evaluation/engineering_heldout.py`, 63 questions, labels written from
textbook physics), and both existing paths were run against it:
`GeometricSession.ask` and `ask_planned` each scored **0 correct, 0 wrong,
53 refused, 10 correct refusals**. The machine could not be asked any of it.

## 2. What was built

`glm_universal/engineering/`, standard library only, exact
throughout:

| module | what it does |
|---|---|
| `wheels.py` | formula wheels as rational spans of relation vectors, with a certificate for every derivation; the ten wheels and 41 cases of the corrected study verbatim; dimensions read at three layers |
| `smith.py` | the Smith chart over Gaussian rationals; 16 checks; an exact L-section match over a rational band with a bypass candidate and ±5 % corners |
| `analogy.py` | the force-voltage and force-current analogies as maps on laws, a structure check, a scrambled control and a degeneracy guard |
| `delta_sigma.py` | periodicity by theorem; first-order, second-order and memoryless one-bit loops measured exactly through a `sinc^3` decimator; six checks declared before they were computed |
| `speak.py` | the question surface: seven frames, refusal with a reason, fall-through to the typed planner |
| `study.py` | the whole measurement, evidence envelopes in the record's recommended shape |

It is opt-in: `python3 GLM.py --eng -q "…"`, or
`GeometricSession.ask_engineering`. A question no engineering frame reads is
answered exactly as `ask_planned` answers it, so the surface only adds. The
default command line and the 177-case evaluation are unchanged.
`python3 -m glm_universal.tools engineering` prints every figure below.

## 3. Formula wheels — the register against the corrected study

A formula `cL·∏l = cR·∏r` is read as its relation vector (quantity
exponents, left minus right, plus the prime factorisation of `cL/cR`). It
follows from a wheel exactly when that vector is in the rational span of the
axioms' vectors, and the combination found is the certificate.

| layer | agrees with the preregistered expectation |
|---|---:|
| reference registry, SI policy | 41 / 41 |
| reference registry, explicit-angle policy | 41 / 41 |
| GLM register, SI7 | 41 / 41 |
| GLM register, EXT10 | 41 / 41 |
| derivability from the wheel's axioms | 41 / 41 |

All 41 cases are held by the register (six names through declared synonyms:
`volume_flow_rate` is `volumetric_flow`, `acoustic_pressure` is
`sound_pressure`, and so on). EXT10 plays the part of the corrected study's
experimental explicit-angle policy exactly: `angular_velocity = frequency` is
consistent at SI7 and inconsistent at EXT10 with residual `A^1`, as the study
expected. One register difference was found outside the cases: the register
gives `reduced_planck_constant` no plane-angle exponent where the reference
gives it `A^-1`; no case uses it, and it is recorded rather than changed.

**Generating wheels.** Solving for the combination that leaves only a target
and two named inputs produces the wheel rather than looking it up. The Ohm
wheel's two axioms generate all **12** textbook spokes, including the two
square-root ones (`voltage = (resistance * power)^(1/2)`,
`current = (power / resistance)^(1/2)`); the ten wheels generate **108**
spokes. Some are less familiar and still right —
`power = angular_acceleration * angular_momentum` for a rigid body on a fixed
axis, `power = acceleration * momentum` — because they are rational
consequences of the declared axioms and nothing else.

**Across wheels.** Asked of the union of all ten wheels' axioms, one case
changes: **W6-03**, `power = pressure * volume_flow_rate`, which the study
marks *not derivable* inside W6 (no hydraulic-power axiom), follows from W5's
`power = force * velocity` with W6's `force = pressure * area` and
`volume_flow_rate = area * velocity`. That is hydraulic power, derived by
composing two domains. The question surface keeps the study's per-wheel
protocol (the preregistered label is a refusal), and the cross-wheel reading
is reported here as a finding, not used to answer.

## 4. The Smith chart

`Z` and `Z0` are checked to share a dimension against the register before
`z = Z/Z0` is formed — a farad reference is refused, not normalised. Then
`Γ = (z − 1)/(z + 1)` over Gaussian rationals: **16 / 16** checks hold
(matched, short, real and complex loads, inverse, two round trips, admittance
duality, passive, lossless and active loads, reflected power, one resistance
and one reactance circle, and an exact VSWR). A VSWR is exact where `|Γ|` is
rational and is given as a closed radical otherwise; `|Γ| ≥ 1` is refused.

The exact L-section search (a series R-L-C load, 25 Ω, 20 nH, 2 pF, eleven
rational angular frequencies from 4.5 to 5.5 × 10^9 rad/s, 50 Ω, a 20-value
grid per component kind, 1601 candidates with the bypass) selects series L
5 nH, shunt C 3 pF, taking the worst `|Γ|²` from 3469/19669 (bypass) to
42365/290173; the ±5 % corners give 4788226353409/29569026353409. These are
ideal lumped components on a synthetic load, exactly as the record's own
limits say of its float version.

### 4.1 A lossless line, and its two refusals (13 December 2026)

The record's RF extension list has a *reference-plane rotation*: a lossless
line of electrical length turns the reflection coefficient by
`Gamma -> Gamma * exp(-2 j beta l)`. The tree did not have it. It has it now,
and it is exact only where the arithmetic can state the angle.

| what was asked | what the machine does |
|---|---|
| one eighth of a wavelength | one quarter turn: `Gamma` is multiplied by `-j` |
| one quarter of a wavelength | two quarter turns: the load is inverted, `z -> 1/z` |
| one half or one whole wavelength | four or eight quarter turns: the load repeats |
| a length that is not a whole number of quarter turns | **refused**, `LINE_NOT_QUARTER_TURN`, and the refusal carries the exact count it would need (one third of a wavelength is `8/3` turns) |
| a float-like length (`0.125`) | **refused**, `LINE_NOT_EXACT`, before any conversion (D7) |

One wavelength is eight quarter turns. The two names are declared once in
`smith.LINE_REFUSALS`, so a refusal is data and can be counted.
`smith.line_checks()` holds **8 of 8**: the eighth, quarter, half and whole
wavelengths; the one-quarter-turn product; four turns as the identity; the
reflected power kept at every turn; and a matched load matched at every turn.
`smith_report()` carries the result as its `line` figure, and 10 tests in
`tests/test_engineering.py` hold the same ground, the refusals included.

**The line has words (Phase 236).** `speak` gains the `line` frame, so the
module's capability is also a capability of the answer path:

| what is asked | what the machine does |
|---|---|
| *rotate reflection coefficient 1/3 by an eighth of a wavelength* | answered: `Gamma = -1/3j`, one quarter turn, `|Gamma|^2 = 1/9` kept |
| *rotate the load 2 - 3j ohm by a quarter of a wavelength on a 50 ohm line* | answered: `Z = 5000/13 + 7500/13j`, the load inverted and mapped back |
| *how many quarter turns are in a quarter of a wavelength* | answered: 2 |
| *rotate reflection coefficient 1/3 by one third of a wavelength* | **refused**, `LINE_NOT_QUARTER_TURN`, and the text names `8/3` |
| *rotate reflection coefficient 1/3 by 0.125 of a wavelength* | **refused**, `LINE_NOT_EXACT`, before any conversion (D7) |

A refusal now carries its declared name first in its reason, so a caller can
count it. `speak.LINE_QUESTIONS` is the frame's 12-question set, and
`speak.line_surface()` scores it: **9** answered with the exact figure the
line checks state, **3** refused by the name `smith` declares, **0** wrong.
`tools engineering` prints the figure, `engineering_report()` carries it as
`line_language`, and eight tests hold the words, both names and the set. It is
a coverage set, not a held-out one: it was written with the frame. The 63
preregistered questions are untouched and still score 53 correct, 10 correct
refusals, 0 wrong; the frame reads none of the 374 questions the machine
already answers.

### 4.2 A lossy line (13 December 2026)

A lossy line adds attenuation, and attenuation is a **real factor** on the
reflection coefficient: `Gamma -> Gamma * (-j)^k * f`. The factor `f` is the
part of `|Gamma|` the line *keeps* -- one minus the part it loses -- and it is
taken as an exact fraction, so a loss of `1/4` leaves `3/4`.

| asked | answered |
|---|---|
| *rotate reflection coefficient 1/3 by a half of a wavelength with a loss of 1/4* | `Gamma = 1/4` (the phase repeats, the magnitude shrinks) |
| *… by a quarter of a wavelength with a loss of 1/4* | `Gamma = -1/4` (inverted and shrunk) |
| *rotate the load 2 ohm by a half of a wavelength on a 50 ohm line with a loss of 1/4* | `z = 2/11`, `Z = 100/11 ohm` (from `z = 1/25`, `Gamma = -12/13`, `-9/13`) |
| *… with a loss of 1* | `z = 1`, `Z = 50 ohm`: no reflection left, so the input looks like the reference |
| *… with a loss of 3/2* | **refused**, `LINE_LOSS_NOT_IN_RANGE`: a factor of `-1/2` is not a passive line |
| *… with a loss of 0.25* | **refused**, `LINE_NOT_EXACT`, before conversion (D7) |
| *… by one third of a wavelength with a loss of 1/4* | **refused** first as `LINE_NOT_QUARTER_TURN`: the length is checked before the loss |

`LINE_REFUSALS` now holds **three** names, and the third is this one.
`smith.lossy_checks()` holds **10 of 10**: the lossless case at zero, the
matched input at a loss of one, the square scaling of `|Gamma|^2`, the half-
and quarter-wavelength values (`5/3` and `5/7` for `z = 2`), the move toward
the centre, the matched load at every turn, and the three refusals by name.
`smith_report()['line']['lossy']` carries the figure and `tools engineering`
prints it.

**The declared set.** `LOSSY_LINE`, 10 questions, committed alone in `5fd1d9da`
before the words could read a loss: **7 answered, 3 correct refusals, 0
wrong**. Before the clause existed, measured once and frozen in `LOSSY_BEFORE`,
the same ten gave **1 answered, 6 refused, 3 unread** -- and the one that
answered is the lossless control, which this round left where it was.
`tests/test_engineering.py`: **67 passed**, 11 of them new.

**Not claimed.** The loss is *given* as a fraction of the reflected wave; it is
not derived from an attenuation `alpha` and a length, because `e^(-2 alpha l)`
is not rational in general and the tree states no irrational exponent. A loss
stated in nepers is therefore not read. The line stays ideal in every other
way: one mode, no dispersion, no frequency dependence.

## 5. Electro-mechanical analogies

Each analogy is a map on quantity names with an exponent (spring constant ↦
capacitance⁻¹ under force-voltage), extended multiplicatively to formulas.
Structure is checked, not assumed: every axiom of one lumped wheel is
translated and tested for derivability in the other.

| dictionary | electrical → mechanical | mechanical → electrical |
|---|---:|---:|
| force-voltage | 9 / 9 | 9 / 9 |
| force-current | 8 / 9 | 8 / 9 |
| scrambled control (mass and damping images exchanged) | 4 / 9 | 4 / 9 |

Seven of the fifteen name pairs change dimension, so the check is about laws,
not a dimensional identity in disguise. The force-current failures are both
the quality factor: the electrical wheel's `Q = ω0 L / R` is the *series*
R-L-C one, and the mobility analogy maps a mass-spring-damper onto a
*parallel* circuit, whose `Q` is the reciprocal. The structure check found
the topology dependence by itself.

**A negative result, kept.** The first version of both wheels wrote the two
stored energies as one quantity, `energy`. With `voltage = current *
resistance` that forces `inductance = capacitance * resistance^2` — every
circuit critically tuned at `Q = 1` — and the surface's uniqueness check
refused to derive `Q` from `R, L, C` because the inputs had become dependent.
The energies were named apart (`magnetic_energy`, `electric_energy`,
`kinetic_energy`, `potential_energy`) and `analogy.degeneracy` now guards the
wheels against implying any relation between element parameters.

**Cross-domain answers.** A resonance, quality-factor or damping-ratio
question is derived twice: in the components' own wheel, and again after the
components are carried through the force-voltage analogy into the other
wheel. It is answered only when both routes give the same exact value
(`omega0 = 5 rad/s` for 4 kg on 100 N/m; `(1/2)^(1/2) rad/s` for 2 kg on
1 N/m). The two routes agree by `translate_derivable`; the check is kept
because a wrong dictionary entry would make them disagree.

An analogy left unnamed is ambiguous where the two dictionaries disagree —
*what is the electrical analogue of mass?* is refused with both readings
named — and answered where they agree (power is power).

## 6. Delta-sigma

Periodicity is decided by theorem rather than by looking:
`ds_bits_periodic_iff` proves that `P` is a period of the first-order
bitstream of `t ∈ [0,1)` exactly when `P·t` is an integer. So a rational
`p/q` in lowest terms has least period `q`, and an irrational input is never
periodic. The surface answers both from the theorem; `detect_period` is the
executable control.

The six checks declared in `delta_sigma.CHECKS` all hold (**6 / 6**): rational
DC 1/16 has period 16; triangular dither breaks it within the window;
`sqrt(2) − 1`, run with integer arithmetic only, shows no period; the
second-order loop's in-band error is below the first-order loop's; both
beat the memoryless baseline; and every second-order state stays within
`|x| ≤ 8`. In whole decibels by exact comparison, the second-order loop gains
at least 21 dB over the first on both tones, and the first gains at least
56 dB over the memoryless baseline.

**Two failed runs, recorded.** The fourth check failed on its first two runs,
both times for an implementation reason: the second integrator read the
*updated* first state (the wrong noise transfer), and then the in-band error
compared the output with the undelayed input (a loop's signal transfer is
`z^-1` or `z^-2`, and a pure delay was being scored as error). After both
corrections the check holds by a wide margin. The checks were not changed.

## 7. The language measurement

| set | questions | correct | wrong | refused | correct refusals |
|---|---:|---:|---:|---:|---:|
| wheels | 12 | 12 | 0 | 0 | 0 |
| checks | 6 | 6 | 0 | 0 | 0 |
| smith | 11 | 11 | 0 | 0 | 0 |
| analogy | 11 | 11 | 0 | 0 | 0 |
| delta-sigma | 5 | 5 | 0 | 0 | 0 |
| tricks | 10 | 0 | 0 | 0 | 10 |
| paraphrases | 8 | 8 | 0 | 0 | 0 |
| **all 63** | 63 | **53** | **0** | 0 | **10** |
| both existing paths, before | 63 | 0 | 0 | 53 | 10 |

The scoring rule is stricter than the earlier held-out sets': every group of
a label must appear, so a wheel answer that names one spoke of three is
wrong.

**The caveat that matters.** The 63 were committed before the code, but by
the same author, and the code was then written knowing them. The stress set
is the control for that: 38 hostile questions written after the first run
and committed before being run once. Its first run is frozen in
`STRESS_FIRST_RUN`: **27 correct, 10 correct refusals, 1 scored wrong, 0
refused**. The one scored wrong, `x-smith-cap`, is a scoring artifact: the
answer `Gamma = 1/5 - 2/5j` is right and the label's fragment `-2/5` does not
match the rendering `- 2/5j`. Neither the label nor the renderer was changed.

**It only adds.** Every question the machine already answers — the 177
contract cases, the frozen probe in both phrasings, the earlier held-out
sets, 374 in all — was offered to the engineering frames; none was read.

**D15.** Of the 53 correct answers, 48 are `derive` (a spoke solved from
axioms, a check at two layers, a reflection coefficient, a resonance through
two wheels, a period by theorem — no register holds any of them) and 5 are
`address` (a counterpart read off a declared dictionary). None is `table`.
On the stress set: 23 derive and 4 address.

## 8. What is proved

`RequestProject/GLM/EngineeringWheels.lean`, 11 theorems, no `sorry`, only the
standard axioms:

* `derivable_consistent` — a formula derived from dimensionally consistent
  axioms is consistent (so consistency is necessary for derivability);
* `ohm_power_derivable`, `ohm_negative_control_not_derivable` — `P = V²/R` is
  in the span of the Ohm axioms and `P = V·R` is not;
* `translate_derivable` — a linear translation sending every axiom into the
  target span sends every derivation there;
* `smith_round_trip`, `smith_admittance_dual`, `smith_passive`,
  `smith_lossless_iff` — the Möbius map, its inverse, duality, and the
  passive disc with its lossless boundary;
* `ds_bits_periodic_iff`, `ds_rational_period_iff`, `ds_irrational_aperiodic`
  — the periods of the first-order bitstream.

## 9. What is not claimed

* No Golay–Leech advantage. The surface reads the register's exact
  dimension vectors — the EXT10 and SI7 coordinates of the 24-coordinate
  physics carrier — and does its own exact algebra. Whether the Golay or
  Leech layers add anything to engineering reasoning is not measured here;
  the record's blind-ranking protocol (a `glm_score` column over the 3,370
  candidate table) is the way to measure it, and it needs the load model of
  the unsupplied extensions script.
* **The wheels are monomial laws only** — that limit stands. §13's `phasors`
  module carries phase and conjugation beside them, and one sum at one
  frequency, so `W2-03`'s *P, Q, S* is answered there and not by a wheel.
  Sums of different quantities, dot and cross products and tensor contraction
  are still outside both.
* Dimensional consistency is not physical truth, and derivability is relative
  to the declared axioms: the surface refuses what the axioms do not reach.
* The RF and delta-sigma models are idealised, as the record states of its
  own.

## 10. Verdict

Through the engineering surface the GLM answers every preregistered
engineering question it was asked and refuses every one whose right outcome
is a refusal, with no wrong answer, where both existing paths refused all of
them; the register agrees with the corrected formula study on all 41 cases
at both layers, and the rules that license the answers are proved.

## 11. Next

* The cross-wheel derivation of W6-03 suggests a second mode — derive across
  a *declared* union of wheels, with the union named in the answer — and a
  preregistered set to measure what it gains and what it gets wrong.
* Typed operators (the record's Priority 5): complex power with conjugation
  would let W2 separate *P*, *Q* and *S* instead of refusing.
* The blind ranking of the record's candidate table, once the load model is
  supplied.
* The line's own surface is **taken**: the `line` frame answers 9 of its 12
  questions and refuses 3 by name (§4.1, Phase 236), and the lossy line is
  taken too (§4.2, Phase 238) -- 10 checks, and 7 of 10 declared questions
  answered with 3 correct refusals. What it still cannot do is state an
  attenuation in nepers, because no irrational exponent is held here.
* The typed phasor operators are taken (§13), and across wheel W5 too (§15):
  the same functions answer for `(force, velocity)`, and 4 statements plus 10
declared questions show it. The rotational pair of W4 is the next obvious one.
* The two Lean statements §12 promised are still owed.

## 12. The next round, declared (13 December 2026)

**The question.** §9 states this study's largest limit: the wheels read
monomial laws only, so *sums, signs, phase, conjugation* are outside them, and
`W2-03` — active, reactive and apparent power — is untouched. The record's
Priority 5 asks for the same thing. Can the GLM reason with **phase**, exactly,
and separate `P`, `Q` and `S` where the wheel now refuses?

**Why this and not another intake item.** It is the one gap the tree can close
with arithmetic it already holds: a phase that is a whole number of quarter
turns is exact in the same way the lossless line is, and `smith.GaussQ` is
already the algebra. The alternative — the record's blind ranking — needs VNA
traces the item does not ship, so it stays blocked.

**What will be built.** `engineering/phasors.py`: an exact phasor over
`GaussQ` (rms magnitude convention, `e^{+j omega t}`, so `S = V I*`), the typed
operators `conjugate`, `magnitude_squared` and `sum` at one frequency, and the
complex power `S = P + jQ` with `P` in watt and `Q` in volt-ampere reactive. A
`phasor` frame in `speak` reads *what is the active power of 10 V rms across an
impedance of 2 + 2j ohm* and *what is the reactive power of 10 V rms and 2 A
rms at a quarter of a cycle lagging*. The phase is read in quarter turns,
because the tree holds no irrational angle;
`smith.quarter_turns_of_wavelengths`'s rule is the pattern.

*Amended 13 December 2026, before the frame was run.* The example declared here
first said *by an eighth of a cycle out of phase*. That is 45 degrees -- half a
quarter turn -- so it has no exact cosine and is the first thing the frame must
refuse. The declared set keeps it as its first refusal (`q-ref-phase`) and asks
the answerable questions at a quarter, a half and a whole cycle.

**The marks, declared before any of it is measured.**

| mark | what it asks | what would meet it |
|---|---|---|
| P1 | the typed identities are exact | `S = P + jQ`, `P = |V||I| cos phi`, `Q = |V||I| sin phi`, `|S|^2 = P^2 + Q^2` on **5** declared cases at phase 0, one, two and three quarter turns |
| P2 | the wheel's refusal is closed | `W2-03`'s three questions (active, reactive, apparent) answered where the surface now refuses all three |
| P3 | still no float | a phase that is not a whole quarter turn refused `PHASE_NOT_QUARTER_TURN`; a decimal magnitude refused `PHASE_NOT_EXACT` |
| P4 | nothing else moves | the frame reads **0** of the 374 questions the machine already answers; the 63 score 53 / 10 / 0 and the line's set 9 / 3 / 0, unchanged |
| P5 | declared, then run | 12 AC questions with labels written from textbook AC theory, committed **alone** before the frame is run against them |
| P6 | the degeneracy control | with the phase set to zero the frame reproduces the wheel's own `power = voltage * current`; any other value fails the mark |
| P7 | the convention is not smuggled | the sign convention is declared (rms, `e^{+j omega t}`); a question that names the other convention is answered under the named one, and an unnamed disagreement is refused as ambiguous |

**Controls.** P6 is the degeneracy control: a capability that changes a
resistive answer has broken the wheel, not extended it. P7 is the convention
control: `S = V I*` and `S = V* I` swap the sign of `Q`, so a frame that does
not notice the convention is relabelling, not reasoning.

**What it would decide.** Whether the machine can answer an AC power question
exactly — the record's Priority 5 and this study's stated limit — or whether
phase stays outside it. Either answer is a result and goes in §5 here.

**Cost.** One module, one frame, one test file, one section of this study, one
phase of `MASTER_PLAN.md`. No corpus check, census, pinned take or sign-off
gate is needed, so the owner's hold is not touched. The Lean statements
(`S = P + jQ`, `|S|^2 = P^2 + Q^2`) are written and checked statically; the
build is the owner's, as §8 says.

## 13. AC power, exact — the round taken (13 December 2026)

**What was built.** `engineering/phasors.py`: a phasor `|X| e^(j k pi/2)` that
is a Gaussian rational because its angle is a whole number of quarter turns;
the typed operators `conjugate`, `magnitude_squared` and `sum_phasors` (one
frequency); `complex_power` `S = V I*` under `e^(+j omega t)` with rms
magnitudes; `power_of_impedance` `S = |V|^2 / Z*` as the second route; and
`components` and `apparent` for `P`, `Q` and `|S|`. A phase that is not a whole
quarter turn is refused `PHASE_NOT_QUARTER_TURN` with the count it would need;
a decimal phase is refused `PHASE_NOT_EXACT` before conversion (D7). The
`phasor` frame reads

| asked | answered |
|---|---|
| *the active power of 10 volts rms across an impedance of 2 + 2j ohm* | `P = 25 W` |
| *the reactive power of 10 volts rms across an impedance of 2 - 2j ohm* | `Q = -25 var` |
| *the apparent power of 10 volts rms across an impedance of 3 + 4j ohm* | the magnitude is `20 VA` |
| *the apparent power of 10 volts rms across an impedance of 1 + 1j ohm* | the magnitude is `(5000)^(1/2) VA` |
| *the reactive power of 10 volts rms and 2 amps rms at a quarter of a cycle lagging* | `Q = 20 var` |
| *the same, leading* | `Q = -20 var` |
| *an eighth of a cycle lagging* | **refused** `PHASE_NOT_QUARTER_TURN` (half a quarter turn) |
| *0.25 of a cycle lagging* | **refused** `PHASE_NOT_EXACT` |
| *a quarter of a cycle out of phase* (no direction) | **refused** ambiguous: the sign of `Q` follows it |

**Measured.** `phasors.phasor_report()`: **17 / 17** checks — the four quarter
turns, the power triangle `|S|^2 = P^2 + Q^2` at each, the 3-4-5 triangle, the
radical, both routes, the zero-phase degeneracy, the conjugate, the sum, the
other convention, and the three refusals by name. The declared set
(`PHASORS`, 12 questions, committed alone in `d6d56952` before the frame
existed) scores on its first run **10 correct, 2 correct refusals, 0 wrong**,
against **0 answered, 12 refused** for the same 12 questions on the surface
without the frame. `tests/test_engineering.py`: **56 passed**, 12 of them new.

**The marks, one by one.**

| mark | verdict | what was seen |
|---|---|---|
| P1 exact identities | **met** | the four phases, the triangle, the radical: 17 / 17 |
| P2 `W2-03` closed | **met** | active, reactive and apparent answered where all three refused before |
| P3 no float | **met** | both names raised, by the module and through the words |
| P4 nothing else moves | **met** | the frame reads 0 of 374; 63 stay 53 / 10 / 0; the line's set 9 / 3 / 0 |
| P5 declared, then run | **met** | the set was committed alone first; this is its first run |
| P6 zero-phase control | **met** | `P = V I` at zero phase: 10 V across 2 ohm is 50 W by both routes |
| P7 convention | **met in part** | the convention is stated in every answer and `other_convention` is the exact conjugate; a phase with no direction refuses as ambiguous. The frame reads **no** question that names the other convention — a grammar this round did not pay for |

**Not claimed.** Two frequencies never add (`sum_phasors` is one frequency);
no harmonic, no transient, no waveform: the rms magnitudes are given, not
derived. The impedance route is ideal lumped. The seven marks are this
round's own declarations, written last round by the same author, so they are
weaker evidence than the 63 §7 reports. The two Lean statements §12's cost
line promised (`S = P + jQ`, `|S|^2 = P^2 + Q^2`) were **not written**: the
Smith section of `EngineeringWheels.lean` is where they belong, the build is
the owner's, and an unbuilt statement is worth less than a named gap.

**Next.** The same typed operators over the other wheels — the apparent power
of a mechanical drive, say — which needs a declared correspondence before it
can be exact; and the two Lean statements §12 promised, which are still owed.

## 14. The same operators across another wheel, declared (13 December 2026)

**The question.** §13's operators were written for the electrical pair
`(voltage, current)`. Are they *domain-free* — do they answer for the
mechanical pair `(force, velocity)` of wheel **W5**, whose own axiom is
`power = force * velocity` — exactly, and do the wheel and the force-voltage
analogy agree with them? Or were they only ever electrical?

**What will be built.** No new algebra. `phasors.cross_wheel_checks()` holds
the four statements that license the pair, and the `phasor` frame gains one
arm that reads *what is the active power of a 10 newton force and a 2 metre per
second velocity at a quarter of a cycle lagging*. The quadrature component is
worded in watt and **not** named in volt-ampere reactive: mechanics has no such
quantity, and the analogy is a correspondence of laws, not a renaming of units.

**The marks, declared before any of it is measured.**

| mark | what it asks | what would meet it |
|---|---|---|
| M1 | the operators are domain-free | the same `complex_power`, `components` and `apparent` answer the force/velocity pair, and 4 cross-wheel checks hold |
| M2 | the wheel agrees at zero phase | a 10 N force and a 2 m/s velocity in step give 20 W, and W5 derives `power = force * velocity` from its own axioms |
| M3 | the analogy carries the pair | force maps to voltage and velocity to current under force-voltage, and `power = force * velocity` translates to `power = voltage * current` |
| M4 | the refusals are domain-free | an eighth of a cycle refuses `PHASE_NOT_QUARTER_TURN`, a decimal `PHASE_NOT_EXACT`, and a phase with no direction refuses as ambiguous |
| M5 | nothing else moves | the 63 stay 53 / 10 / 0, the line 9 / 3 / 0, the lossy set 7 / 3 / 0, the AC set 10 / 2 / 0; the frame reads 0 of the 374 |
| M6 | declared, then run | 10 mechanical questions committed **alone** before the frame reads a mechanical pair, then scored on their first run |
| M7 | exactness holds | no float; every component a `Fraction`; a quadrature part of zero printed as `0` and not as a rounded decimal |

**Controls.** M2 is the degeneracy control: at zero phase the typed operator
must give the wheel's own answer, and a wheel that did not derive its power law
would fail the mark, not the operator. The second control is the analogy: the
scrambled dictionary (mass and damping images exchanged) must **not** carry the
pair, so a frame that answered identically under both dictionaries would be
relabelling rather than mapping.

**What it would decide.** Whether the typed operators extend to a second wheel
at all — and with them, whether the surface can price a mechanical drive the
way it prices a circuit.

**Cost.** One check list and one arm of an existing frame, one test class, one
section here, one phase of `MASTER_PLAN.md`. No corpus check, census, pinned
take or sign-off gate is needed, so the owner's hold is not touched.

## 15. The typed operators across W5, taken (13 December 2026)

**What was built.** No new algebra at all. `phasors.cross_wheel_checks()` holds
the four statements that license the pair — the wheel states the law, the
dictionary carries it, and the other dictionary would put the pair elsewhere —
and the `phasor` frame gained one arm that reads *what is the active power of a
10 newton force and a 2 metre per second velocity at a quarter of a cycle
lagging*. The quadrature part is worded in watt and is not named in
volt-ampere reactive.

| asked | answered |
|---|---|
| *10 N and 2 m/s in phase* | `P = 20 W` |
| *… at a quarter of a cycle lagging* | `the quadrature part = 20 W`, `P = 0 W` |
| *… at a quarter of a cycle leading* | `the quadrature part = -20 W` |
| *… at a half of a cycle lagging* | `P = -20 W`: the drive gives power back |
| *the complex power of 10 N and 2 m/s a quarter of a cycle lagging* | `S = 20j W` |
| *3 N and 4 m/s in phase* | `P = 12 W` |
| *… at an eighth of a cycle lagging* | **refused** `PHASE_NOT_QUARTER_TURN` |
| *… at 0.25 of a cycle lagging* | **refused** `PHASE_NOT_EXACT` |
| *… a quarter of a cycle out of phase* | **refused** ambiguous: the sign of the quadrature part follows the direction |

**Measured.** `phasors.cross_wheel_report()`: **4 / 4** statements. The
declared set (`CROSS_WHEEL`, 10 questions, committed alone in `81f5ac40` before
the frame read a mechanical pair) scores on its first run **7 correct, 3
correct refusals, 0 wrong**. `tests/test_engineering.py`: **75 passed**, 8 of
them new. Nothing else moved: the 63 stay 53 / 10 / 0, the line 9 / 3 / 0, the
lossy set 7 / 3 / 0, the AC set 10 / 2 / 0, and the frame reads none of the 374
questions the machine already answers.

**The marks, one by one.**

| mark | verdict | what was seen |
|---|---|---|
| M1 domain-free operators | **met** | the same `complex_power`, `components` and `apparent`; 4 / 4 statements |
| M2 the wheel agrees at zero phase | **met** | 10 N and 2 m/s in step give `P = 20 W` with no quadrature part; W5 derives its law |
| M3 the analogy carries the pair | **met** | force ↦ voltage, velocity ↦ current; the law translates to `power = voltage * current` |
| M4 domain-free refusals | **met** | both names, and the ambiguous phase, on the mechanical pair |
| M5 nothing else moves | **met** | 63, line, lossy and AC figures unchanged; 0 of 374 read |
| M6 declared, then run | **met** | `81f5ac40` is the declaration; this is the first run |
| M7 exactness holds | **met** | every component a `Fraction`; a zero quadrature part prints `0` |

**The controls.** The zero-phase control came out as the wheel's own law, which
is what M2 asked: the operator adds the phase, not the power. The second
control holds too — the force-current dictionary sends force to current, so the
pair is the *named* analogy's and not a property of the names.

**Not claimed.** The mechanical quadrature part is a **correspondence**, not a
named physical quantity: the tree does not say that a drive stores something
called reactive power. The rotational pair `(torque, angular_velocity)` of W4
obeys the same arithmetic and is **not** read: the frame has no words for it
yet. The units are words only — newton, metre per second, watt — and no
dimension algebra is run across the pair. And the seven marks are this round's
own, so they weigh less than the 63 of §7.

## 16. The rotational pair, declared (13 December 2026)

**The question.** §15 carried the typed operators to W5's `(force, velocity)`
pair and found them domain-free there. Wheel **W4** states
`power = torque * angular_velocity` as one of its own axioms. Do the same
operators answer for the rotational pair, exactly, and does the *wheel's law*
license it? Or is a dictionary needed every time?

**What will be built.** No new algebra. `phasors.rotating_checks()` will hold
the four statements that license the pair, and the `phasor` frame's mechanical
arm gains the words *a 10 newton metre torque and a 2 radian per second angular
velocity at a quarter of a cycle lagging*. Two things differ from §15, and they
are declared here rather than found afterwards:

* the licence is the **wheel's own law**. The force-voltage dictionary has no
torque and no angular velocity — its table names force, velocity, mass,
damping, spring constant and the two energies — so no dictionary carries this
pair. What carries it is W4's axiom `power = torque * angular velocity`, read
by :func:`wheels.is_derivable`, and the other product of the same two names,
`moment_of_inertia * angular_velocity`, is angular momentum and is not power.
* the dimension settles the word. Torque is `L^2 M T^-2 A^-1` and angular
velocity `T^-1 A` at EXT10; the plane-angle exponents `-1` and `+1` cancel and
the product is `L^2 M T^-3`, the dimension of power. So the answer is in watt,
and the quadrature part is named in watt too: rotational mechanics holds no
volt-ampere reactive either.

**The marks, declared before any of it is measured.**

| mark | what it asks | what would meet it |
|---|---|---|
| M1 | the operators are domain-free on a third wheel | the same `complex_power`, `components` and `apparent` answer the torque/angular-velocity pair, and 4 rotational checks hold |
| M2 | the wheel agrees at zero phase | a 10 N m torque and a 2 rad/s angular velocity in step give 20 W with no quadrature part, and W4 derives `power = torque * angular_velocity` from its own axioms |
| M3 | the dimension licenses the watt | torque x angular velocity is power at EXT10, the plane angle cancels, and the wrong product is not power |
| M4 | the refusals are domain-free | an eighth of a cycle refuses `PHASE_NOT_QUARTER_TURN`, a decimal `PHASE_NOT_EXACT`, and a phase with no direction refuses as ambiguous |
| M5 | nothing else moves | the 63 stay 53 / 10 / 0, the line 9 / 3 / 0, the lossy set 7 / 3 / 0, the AC set 10 / 2 / 0, the W5 set 7 / 3 / 0; the frame reads 0 of the 374 |
| M6 | declared, then run | 10 rotational questions committed **alone** before the frame reads a torque, then scored on their first run |
| M7 | exactness holds | no float; every component a `Fraction`; a quadrature part of zero printed as `0` and not as a rounded decimal |

**Controls.** M2 is the degeneracy control: at zero phase the typed operator
must give the wheel's own answer. The second control is the **mixed pair**: a
question that puts a force with an angular velocity, or a torque with a metre
per second, must refuse, so a frame that read any two magnitudes as one pair
would fail the control and not the arithmetic. The declared set carries a third
check of its own: a whole cycle lagging is four quarter turns and must give the
same power as in phase.

**What it would decide.** Whether the operators reach a third wheel, and
whether a wheel's own law is enough licence where no dictionary reaches — the
same question §14 asked of the dictionary, asked of the wheel.

**Cost.** One check list, one branch of an existing arm of one frame, one test
class, one section here, one phase of `MASTER_PLAN.md`. No corpus check,
census, pinned take or sign-off gate is needed, so the owner's hold is not
touched.

## 17. The rotational pair, taken (13 December 2026)

**What was built.** No new algebra. `phasors.rotating_checks()` holds the four
statements that license the pair, and the `phasor` frame's mechanical arm now
reads both mechanical pairs — W5's `(force, velocity)` and W4's `(torque,
angular velocity)` — through one `_mech_answer`, which takes the written product
(`S = F v*` or `S = T omega*`) and the licence it names. A pair whose nouns and
unit words disagree is refused before any arithmetic, so *a force and a radian
per second angular velocity* is not read as one pair.

| asked | answered |
|---|---|
| *10 N m and 2 rad/s in phase* | `P = 20 W` |
| *… at a quarter of a cycle lagging* | `the quadrature part = 20 W`, `P = 0 W` |
| *… at a quarter of a cycle leading* | `the quadrature part = -20 W` |
| *… at a half of a cycle lagging* | `P = -20 W` |
| *the complex power at a quarter of a cycle lagging* | `S = 20j W` |
| *the apparent power at a quarter of a cycle lagging* | `the magnitude = 20 W` |
| *4 N m and 5 rad/s at a whole cycle lagging* | `P = 20 W`: four quarter turns return the phase |
| *… at an eighth of a cycle lagging* | **refused** `PHASE_NOT_QUARTER_TURN` |
| *… at 0.25 of a cycle lagging* | **refused** `PHASE_NOT_EXACT` |
| *… a quarter of a cycle out of phase* | **refused** ambiguous: the sign of the quadrature part follows the direction |

**Measured.** `phasors.rotating_report()`: **4 / 4** statements — W4 derives
`power = torque * angular_velocity` from its own axioms; torque alone is not
power and the product is, because the plane angle cancels; the other product of
the same two names, `moment_of_inertia * angular_velocity`, is angular momentum
and W4's `torque = moment_of_inertia * angular_velocity` does not follow; and at
zero phase the operator gives `10 x 2 = 20 W`. The declared set (`ROTATIONAL`,
10 questions, committed alone in `d27e57c3` before the frame read a torque)
scores on its first run **7 correct, 3 correct refusals, 0 wrong**.
`tests/test_engineering.py`: **87 passed**, 12 of them new. Nothing else moved:
the 63 stay 53 / 10 / 0, the line 9 / 3 / 0, the lossy set 7 / 3 / 0, the AC
set 10 / 2 / 0, the W5 set 7 / 3 / 0, and the frame reads none of the 374
questions the machine already answers.

**The marks, one by one.**

| mark | verdict | what was seen |
|---|---|---|
| M1 domain-free on a third wheel | **met** | the same `complex_power`, `components`, `apparent`; 4 / 4 statements |
| M2 the wheel agrees at zero phase | **met** | 10 N m and 2 rad/s in step give `P = 20 W`; W4 derives its law |
| M3 the dimension licenses the watt | **met** | torque is not power, torque x angular velocity is at EXT10, and the plane angle cancels |
| M4 domain-free refusals | **met** | both names and the ambiguous phase on the rotational pair |
| M5 nothing else moves | **met** | 63, line, lossy, AC and W5 figures unchanged; 0 of 374 read |
| M6 declared, then run | **met** | `d27e57c3` is the declaration; this is the first run |
| M7 exactness holds | **met** | every component a `Fraction`; a zero quadrature part prints `0` |

**The controls.** The zero-phase control came out as the wheel's own product, so
the operator adds the phase and not the power. The mixed-pair control refuses
both ways it can be mixed, which is what §16 asked: a frame that read any two
magnitudes as a pair would answer there. The declared set carries the wrap at
four quarter turns: a whole cycle lagging gives the power of zero phase.

**Not claimed.** The licence here is not a dictionary — the force-voltage table
names no torque — so the round does not say the analogy carries the rotational
pair; it says the wheel does. The quadrature part of a drive is a
**correspondence**, not a named physical quantity. The units are words (newton
metre, radian per second, watt) with one dimension check behind them, not a
dimension algebra over the pair. §15 recorded that the rotational pair was
*not read*: that is now closed, and §15 is left as it was written. The Lean
statements §12 promised (`S = P + jQ`, `|S|^2 = P^2 + Q^2`) are still owed. And
the seven marks are this round's own, so they weigh less than the 63 of §7.

**Next.** The Lean statements §12 promised; or another wheel whose power law is
its own — W6's *power = pressure * volume flow rate* would need a hydraulic
source before the pair can be read.

## 18. The two owed Lean statements, written (13 December 2026)

**What was owed.** §12 promised two statements and §13 recorded them as not
written: `S = P + jQ` and `|S|^2 = P^2 + Q^2`. They are now written in
`src/lean/RequestProject/GLM/EngineeringWheels.lean` §3, over `ℂ`:

| declaration | what it says |
|---|---|
| `complexPower V I` | `S = V I*` — the complex power under `e^(+j omega t)`, rms magnitudes |
| `complex_power_eq_components` | `S = P + jQ`, with `P = Re S` and `Q = Im S`, from `Complex.re_add_im` |
| `complex_power_triangle` | `|S|^2 = P^2 + Q^2`, from `Complex.sq_norm` and `Complex.normSq_apply` |

No quarter-turn restriction is needed over `ℂ`: the identity holds at every
phase, and the exact quarter-turn form is what `phasors.components` and
`phasors.apparent` compute. The definitions are new; the proofs are three lines
and use only Mathlib lemmas the Smith section already uses.

**Checked statically.** `python3 -m glm_universal.lean_check`: 434 files, 181
`module` files, **9,821 declarations** (three more than before), errors `[]`,
warnings `[]`, held `[]`, **OK**. That check reads the imports, the declaration
names and `sorry`; it does not elaborate a proof.

**No build ran.** Lean is not installed in this workspace. `lake build` and
`scripts/rebuild_lean.sh` are the owner's, so **this round Lean-verifies
nothing**: the two statements are written and statically checked, and the build
is the last check and not a gate this round can pass. `AxiomAuditAll.lean` was
left as it stood: the file was already imported, and a `--write-audit` run
reordered two unrelated import lines, so that change was reverted rather than
carried.

**Not claimed.** Static check is not a proof: a tactic the tree's Lean version
rejects would show up only in the owner's build. The statements say nothing
about a convention — `complexPower` is the `SI*` one, and the other convention
is its conjugate — and nothing about power at more than one frequency.

## 19. The next development task, declared (13 December 2026)

**The question.** Which supplied items are *tested and not in use* — absorbed,
with tests, but reached by nothing the machine does — and which one should the
next round put to work?

**The survey.** `python3 -m glm_universal.intake check` printed 64 records, 0
errors and 28 notes on 13 December 2026. The notes that name this condition:

| item | what the check says |
|---|---|
| `hidden_memory` | no `glm_gain` — nothing in the record says what it would give the GLM, where it would be reached or what would show it; and 1 test result not taken against the code as it now stands |
| `glm_wheels_bundle`, `Rule30_GLM_Study` | absorbed before the GLM-use gate; no `glm_use` recorded |
| `catenary_hodge_package`, `erdos_lefttosolve_study`, `ubp_lang_kb_combined_v4`, `ubp_system_kb`, `HISTORY_RECORDED_NOW_V4_STUDY` | no `glm_gain` — **written 13 December 2026** from each item's own study, `INTAKE_CAPABILITY_STUDY.md` §8 |
| `hiding_in_floats` (14), `GLM_IMPROVEMENT_ROADMAP` (6), `cent_compiler_v12` (6), `glm_vision_experiments_v14` (3), `squares_in_squares` (2), `exact_arithmetic_study` (2), `spatial_arithmetic_study` (2), `wobble` (2), `40_questions` (2), `school_facts` (2), `leechlean`, `pirg_lattice`, `attention`, `dimensions_aristotle` | test results not taken against the code as it now stands |
| `Rule30_GLM_Study`, `cent_compiler_v12`, `glm_wheels_bundle` | absorbed ahead of the build; the owner's `rebuild_lean.sh` must confirm their Lean files |

**The line, and why this one.** `hidden_memory` is the clearest case: it has a
module (`reasoning/hidden_memory.py`), a test file and a 9 December 2026 study,
and nothing calls it. `grep` over `src/glm_universal` finds it outside its own
module and test only in a date line. So it is absorbed, tested and unreachable —
the exact condition the question asks about. The stale-test items behind it are
recorded above as the queue, and a later round re-takes them with
`intake retest`; this round declares only the one.

**What will be built.** A `tool hidden-memory` line that prints the four
verification figures and the three register gains, a short frame that answers
the questions below in words, and an `intake use` record of what the tool shows.
No new benchmark is written.

**The marks, declared before any of it is measured.**

| mark | what it asks | what would meet it |
|---|---|---|
| H1 | the item is reached | `tools hidden-memory` prints the verification figures and the register gains, and `intake show hidden_memory` records the `glm_use` |
| H2 | the declared questions are answered | 8 questions: 6 correct, 2 correct refusals, **0 wrong** |
| H3 | nothing else moves | the 63, the line, the lossy, AC, W5 and rotational figures unchanged; the input questions neither frame reads is answered wrongly |
| H4 | the benchmark's verdict is not sugar-coated | the gain is printed beside its floor and marked **under** it; a frame that reports the gain as passing fails the mark |
| H5 | declared, then run | the 8 questions committed **alone** before the frame exists |
| H6 | exact on the path | no float; the gain printed as the exact fraction `235/49152` and not as a decimal |

**Controls.** The Markov control is the first: its separating count is 0, so a
frame that reported a separation there would be reading the hidden family
twice. The second is a question about a longer walk: it must **refuse**, because
no measurement is held of it, so a frame that invents an answer fails the
control rather than the arithmetic.

**What it would decide.** Whether an absorbed benchmark that nothing reaches can
be put to use at all — and whether the machine can say what such an item gives
it, which is what `glm_gain` asks for and what five other items above lack.

**Cost.** One tool line, one small frame, one test class, one section here, one
phase of `MASTER_PLAN.md`. No corpus check, census, pinned take or sign-off
gate is needed, so the owner's hold is not touched.

## 20. The hidden-memory benchmark in use, taken (13 December 2026)

**What was built.** `reasoning/hidden_memory_words.py` is the frame. It reads
the eight questions §19 declared and answers them from
`hidden_memory.verification()` — a quarter of a second — and from the module's
constant `MIN_GAIN`; one answer reads a **recorded** figure, the seven-bit
register's gain `235/49152`, with its date and the command that takes it, and
the frame compares that gain with the floor live. `tools hidden-memory` prints
the verification, the frame's checks and the declared set, and unless
`--verify-only` is given it re-takes the measurement of the triple register
and its two ablations (about 50 s).

| asked | answered |
|---|---|
| *how many rules does the benchmark enumerate* | `768`, from 3 x 8 x 8 x 4, counted and not sampled |
| *does the hidden family separate two configurations with the same visible state* | yes: `12288` cases, with the first witness |
| *does the markov control separate them* | no: `0` cases |
| *is the task solvable at all* | yes: the oracle is exact, `6144/6144` and `16/16` |
| *the smallest gain the study will call real* | `1/100`, declared 9 December 2026 with its reason |
| *did the seven-bit register clear the floor* | no: `235/49152` is **under** `1/100` |
| *what will the benchmark show on a longer walk* | **refused** `HIDDEN_MEMORY_NOT_MEASURED` |
| *which hidden state does the machine have after ten steps* | **refused** `HIDDEN_STATE_NOT_VISIBLE` |

**Measured.** The frame's own checks: **8 / 8**. The declared set: **6 correct,
2 correct refusals, 0 wrong**. The tool line, run in full:

```
  rules                768
  hidden separating    12288 cases (X equal, Y different, futures different)
  Markov separating    0 cases (must be 0)
  oracle exact         hidden True (6144/6144), Markov True (16/16)
  frame checks         8/8
  declared questions   6 correct, 2 correct refusals, 0 wrong of 8
  gain                 235/49152  (floor 1/100, not met)
  memory reset         11903/49152  (gain -527/24576)
  history shuffled     17431/98304  (gain -8483/98304)
```

`tests/test_hidden_memory.py`: **31 passed**, 10 of them new. `intake retest
--stale` re-ran the item's test against the code as it now stands and recorded
it. `intake use` recorded the line, so the item now has a `glm_use` with its
date and what the run showed.

**The marks, one by one.**

| mark | verdict | what was seen |
|---|---|---|
| H1 the item is reached | **met** | `tools hidden-memory` printed the verification, the checks and the set; `intake show hidden_memory` holds the `glm_use` of 13 December 2026 |
| H2 the declared questions | **met** | 6 correct, 2 correct refusals, 0 wrong |
| H3 nothing else moves | **met** | the 63 stay 53 / 10 / 0, the line 9 / 3 / 0, the lossy 7 / 3 / 0, AC 10 / 2 / 0, W5 7 / 3 / 0, rotational 7 / 3 / 0; `test_engineering.py` 87 passed |
| H4 the verdict is not sugar-coated | **met** | the tool prints `235/49152 (floor 1/100, not met)` and the frame says *under the floor*; the comparison is made live against `MIN_GAIN` |
| H5 declared, then run | **met** | the questions and marks were committed alone in `3cd82667`; this is the first build against them |
| H6 exact on the path | **met** | the recorded gain is a `Fraction` and prints as `235/49152`; every value the frame returns is a string |

**The controls.** The Markov control's zero came out as declared: `0` cases, and
the frame says so. The longer-walk question refused by name rather than
guessing, which is what §16's second control protects: a frame must not invent
a measurement it does not hold.

**One gap, named.** `intake check` still prints `hidden_memory: no glm_gain`.
The field wants three parts — *gives*, *reaches*, *shows* — and it lives in
`source_material/INTAKE.yaml`, which a session does not edit, and no command
writes it. The gain is written here and in the `glm_use` record instead: it
gives the machine a benchmark it can report on and a frame that reads it;
the machine reaches it through `tools hidden-memory`; and what shows it is
8 / 8 checks, 6 / 2 / 0 on the declared set, and the 27th of the intake notes
gone. A later round may add a command that writes the field. **§21 adds it and
closes the gap.**

**Not claimed.** The frame reads eight phrasings and no more; a question outside
them is `unread` and is left to the machine's other paths. The benchmark itself
is unchanged: no longer walk, no second-order register, and the study's own
reading stands — the register is load-bearing for its table and under the floor
on rules it has never seen. The Lean file `HiddenMemory.lean` is still owed, and
the owner's build is the gate for it.

## 21. The gain written, and the frame read again (13 December 2026)

**Question.** Can a command write a record's `glm_gain`, so that the check stops
noting it missing — and does the frame §20 built carry anything it does not
need?

**What was added.** `intake gain <id> --gives ... --reaches ... --shows ...`
(`intake/actions.py`, :func:`record_gain`). It writes the field's three parts,
refuses when any one of them is empty, refuses a closed item, and stamps the
record's `last_action`. Until now the field — added on 10 December 2026 — was
written by hand or not at all, and no command wrote it.

**What the round now shows.**

| seen | figure |
|---|---|
| the field written | `intake gain hidden_memory ...` wrote its three parts; `intake check` no longer prints `hidden_memory: no glm_gain` |
| the tests current again | `intake retest hidden_memory --stale` re-ran the item's test against the code as it now stands: **26 passed**, recorded |
| the intake's notes | **26** notes of 64 records, 0 errors, where the round opened at 27 |
| the tool line | `tools hidden-memory --verify-only` prints the verification, **8/8** frame checks and the set at **6 correct, 2 correct refusals, 0 wrong** |

**What the review took out.**

| taken out | why |
|---|---|
| the alternate spelling *seven bit* | no declared question writes it |
| the phrase *hidden family* in the family branch | the one question that asks it says *separate* |
| `RECORDED["command"]` | nothing read it |
| a sentence of the Markov answer, a line of the floor's working | neither carried a figure |
| the set-membership part of the frame's first check | the module's own test holds it |
| four tests of `TheBenchmarkInWords` | the rule count, the Markov control, the two refusals and the frame's float walk each restated a frame check or the declared set, which fail first |

The frame's checks stay at **8**: each one holds a figure that an answer prints,
and the two refusals are part of that count. The test class holds **5** tests
where it held 9.

**One definition per name (D21).** The two refusal reasons are now built from
:data:`REFUSALS`, so `HIDDEN_MEMORY_NOT_MEASURED` and
`HIDDEN_STATE_NOT_VISIBLE` are each written once instead of twice.

**Not claimed.** Nothing in the engineering surface moved: the frames and sets
of Phases 236 to 243 were not edited and were not re-run this round, so their
figures are the ones each recorded. The corpus check, the cache census, the
pinned takes and the sign-off gates did not run: the owner holds them.

## 22. Three modules reached, marks first (13 December 2026)

**Question.** §19 surveyed the supplied items that are tested and not in use,
and Phase 245 wrote five `glm_gain` fields. Three of those records said, in the
field's own words, that no tool line read their module. Can the machine reach
them without a new measurement — and can a line say what it found before it
reads a figure?

**What was added.** Three tool lines, one per module, each printing its marks
before its figures (D13):

| line | module | the item | cost | marks met |
|---|---|---|---:|---|
| `tool nowmoment-ladder` | `reasoning/nowmoment_ladder` | `HISTORY_RECORDED_NOW_V4_STUDY` | 0.2 s | **3/5** (N3, N4 missed) |
| `tool ghost-census` | `substrate/ghost_census` | `catenary_hodge_package` | 6 s | **2/4** (I3b, I4b missed) |
| `tool ubp-lexicon` | `reasoning/ubp_lexicon` | `ubp_lang_kb_combined_v4`, `ubp_system_kb` | 0.2 s | **3/4** (U3 missed) |

**The marks are written once.** Each module holds `MARKS` (the statement, as the
study states it), `marks()` (the statement read live, so a figure can move
without the text moving) and `marks_report()` (how many hold, and the names that
miss). The line prints them in that order and adds nothing of its own, which is
what D21 asks and what makes the missed marks the finding rather than a fault.

**Measured.** The three lines ran here, and `intake use` recorded a **pass** for
all four items; each record's `reaches` was written again to name its line
instead of *nothing yet*. `intake check`: 64 records, 0 errors, 21 notes. The
tests of the three files: 13, 21 and 12 passed.

**What it does not claim.** No query kind reads the three modules: a question
put to `GLM.py` does not route to them, so the reach is a line an operator or a
session runs, not yet an answering path. No held check ran.

*Last altered 13 December 2026 (Phase 246: §22 — the three lines, the marks
each prints first, and the run recorded in the intake).*

*Last altered 13 December 2026 (Phase 245: the field §19 named is written for the five records that lacked it, from each item's own study, and the intake stands at 0 errors and 21 notes (`INTAKE_CAPABILITY_STUDY.md` §8).  Phase 244: §21 — the `intake gain` command writes a record's `glm_gain`; hidden_memory's field is written and the check's note is gone; and the frame of §20 was read again and lost an unread key, two unneeded phrasings, a sentence and four tests.  Phase 243: §19 declared the next development task and §20 took it — the hidden-memory benchmark in use, 8 checks of the frame and 6 of the 8 declared questions answered with 2 refused by name.  Phase 240: §16 declared and §17 taken — the
