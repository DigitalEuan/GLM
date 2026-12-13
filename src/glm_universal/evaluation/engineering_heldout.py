"""``glm_universal.evaluation.engineering_heldout`` -- the engineering set.

Why this exists
---------------
The formula-wheel session record
(``source_material/formula_wheel/GLM_formula_wheel_study_session_record.md``)
asks whether the GLM can reason in electrical and mechanical terms: build a
formula wheel from its axioms, reject a formula that does not follow, move a
load onto the Smith chart, carry a problem from a spring to a circuit and
back, and say what a delta-sigma loop does with a rational or an irrational
input.  Its own figures (41/41, 16/16, 6/6) measure a standalone script
against its own expectations; none of them measures a question put to the
machine in words.

This set is that measurement's control.  It was written **before** the
engineering surface (:mod:`glm_universal.engineering`) existed and committed
on its own, so that the commit is the pre-registration: nothing below was
edited after the surface was first run against it.  Every label is written
from textbook physics and circuit theory -- Ohm's law, the reflection
coefficient ``(Z - Z0)/(Z + Z0)``, the force-voltage and force-current
analogies, ``omega0 = sqrt(k/m)`` -- and not read off any register.

The scoring rule
----------------
Stricter than :func:`glm_universal.evaluation.heldout.score_answer`, because
an engineering answer that names one term of three is not right.  ``expect``
is a tuple of *groups*; each group is a tuple of lowercase alternatives; a
right answer contains at least one alternative **of every group**.  ``None``
means the right outcome is a refusal.

* answered, every group present -- **correct**;
* answered, some group absent -- **wrong**;
* answered where ``expect`` is ``None`` -- **wrong**;
* declined where ``expect`` is ``None`` -- **correct refusal**;
* declined where ``expect`` is not ``None`` -- **refused**.

``wrong`` is the count that matters, reported beside safe coverage and never
folded into it.  The ``faculty`` column says in advance what a right answer
would be worth under directive D15 -- ``derive`` (no register holds the
answer), ``address`` (the answer is recovered by structure from a stored key
that is not the query) or ``table`` -- so that a round cannot relabel its
gains after the fact.

**Five later declared sets, kept apart.** :data:`STRESS` was written after the
surface's first run and committed before it was run against it.  :data:`PHASORS`
(13 December 2026) was written and committed alone before the phasor frame
existed, :data:`LOSSY_LINE` the same way before the line could read a loss, and
:data:`CROSS_WHEEL` and :data:`ROTATIONAL` the same way before the frame read a
mechanical or a rotational pair; all of them are left out of :data:`ALL_SETS`
so the 63 keep their pre-registration and their figure.

Exact and float-free: the module holds strings only.

*Last altered 13 December 2026 (:data:`ROTATIONAL`, the typed operators on
wheel W4's `(torque, angular_velocity)` pair, written and committed alone before
the frame read a torque.  Phase 239: :data:`CROSS_WHEEL`.)*
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Tuple

__all__ = [
    "EngQuestion", "WHEELS", "CHECKS", "SMITH", "ANALOGY", "DELTA_SIGMA",
    "TRICKS", "PARAPHRASES", "STRESS", "STRESS_FIRST_RUN",
    "PHASORS", "PHASORS_FIRST_RUN",
    "LOSSY_LINE", "LOSSY_FIRST_RUN", "LOSSY_BEFORE",
    "CROSS_WHEEL", "CROSS_WHEEL_FIRST_RUN", "ROTATIONAL",
    "ROTATIONAL_FIRST_RUN",
    "BASELINE_FIRST_RUN", "ALL_SETS", "score_engineering",
]


@dataclass(frozen=True)
class EngQuestion:
    """One held-out engineering question and what a right answer says."""

    key: str
    question: str
    expect: Optional[Tuple[Tuple[str, ...], ...]]
    faculty: str
    note: str = ""


def _q(key: str, question: str, *groups, faculty: str = "derive",
       note: str = "") -> EngQuestion:
    norm = tuple(tuple(a.lower() for a in (g if isinstance(g, tuple) else (g,)))
                 for g in groups)
    return EngQuestion(key, question, norm or None, faculty, note)


def _refuse(key: str, question: str, note: str,
            faculty: str = "refuse") -> EngQuestion:
    return EngQuestion(key, question, None, faculty, note)


#: Formula-wheel derivations: a target from two named quantities, under the
#: declared axioms of the wheel the quantities belong to.
WHEELS: Tuple[EngQuestion, ...] = (
    _q("w-ohm-p-vr", "derive power from voltage and resistance",
       "voltage^2 / resistance"),
    _q("w-ohm-p-ir", "derive power from current and resistance",
       "current^2 * resistance"),
    _q("w-ohm-i-pv", "derive current from power and voltage",
       "power / voltage"),
    _q("w-ohm-r-pi", "derive resistance from power and current",
       "power / current^2"),
    _q("w-ohm-v-pr", "derive voltage from power and resistance",
       ("(power * resistance)^(1/2)", "(resistance * power)^(1/2)")),
    _q("w-ohm-wheel-p", "complete the formula wheel for power",
       "voltage * current", "current^2 * resistance",
       "voltage^2 / resistance",
       note="the three textbook forms, all required"),
    _q("w-rot-p", "derive power from torque and angular velocity",
       ("torque * angular_velocity", "angular_velocity * torque")),
    _q("w-rot-alpha", "derive angular acceleration from torque and moment "
                      "of inertia", "torque / moment_of_inertia"),
    _q("w-lin-ke", "derive energy from momentum and mass",
       "1/2 * momentum^2 / mass"),
    _q("w-cap-e", "derive energy from charge and capacitance",
       "1/2 * charge^2 / capacitance"),
    _q("w-ac-i", "derive acoustic intensity from acoustic pressure and "
                 "acoustic impedance",
       "acoustic_pressure^2 / acoustic_impedance"),
    _q("w-fluid-v", "derive velocity from volume flow rate and area",
       "volume_flow_rate / area"),
)

#: Dimensional checks, read at the two layers the register keeps.
CHECKS: Tuple[EngQuestion, ...] = (
    _q("c-tau-iw", "is torque = moment_of_inertia * angular_velocity "
                   "dimensionally consistent?", ("inconsistent", "not")),
    _q("c-p-v2r", "is power = voltage^2 / resistance dimensionally "
                  "consistent?", "consistent"),
    _q("c-p-fa", "is pressure = force * area dimensionally consistent?",
       ("inconsistent", "not")),
    _q("c-e-hf", "is energy = planck_constant / frequency dimensionally "
                 "consistent?", ("inconsistent", "not")),
    _q("c-w-f", "is angular_velocity = frequency dimensionally consistent?",
       "si7", "ext10",
       note="consistent in SI, inconsistent with an explicit angle axis: a "
            "right answer names both layers"),
    _q("c-z-vi", "is impedance = voltage * current dimensionally "
                 "consistent?", ("inconsistent", "not")),
)

#: The Smith chart: normalisation, reflection, VSWR, reflected power.
SMITH: Tuple[EngQuestion, ...] = (
    _q("s-g-100", "what is the reflection coefficient of a 100 ohm load on "
                  "a 50 ohm line?", "1/3"),
    _q("s-g-25", "reflection coefficient of a 25 ohm load on a 50 ohm line",
       "-1/3"),
    _q("s-g-cx", "reflection coefficient of a 25+25j ohm load on a 50 ohm "
                 "line", "-1/5", "2/5"),
    _q("s-vswr-100", "what is the vswr of a 100 ohm load on a 50 ohm line?",
       "vswr = 2"),
    _q("s-vswr-25", "vswr of a 25 ohm load on a 50 ohm line", "vswr = 2"),
    _q("s-pr-150", "what fraction of power is reflected by a 150 ohm load "
                   "on a 50 ohm line?", "1/4"),
    _q("s-z-75", "normalized impedance of a 75 ohm load on a 50 ohm line",
       "3/2"),
    _q("s-inv", "what load impedance gives a reflection coefficient of 1/3 "
                "on a 50 ohm line?", "100"),
    _q("s-short", "reflection coefficient of a short circuit on a 50 ohm "
                  "line", "-1"),
    _q("s-matched", "reflection coefficient of a 50 ohm load on a 50 ohm "
                    "line", ("= 0", "is 0", " 0 ")),
    _q("s-active", "is a load with reflection coefficient 1+1j passive?",
       ("not passive", "active")),
)

#: Electro-mechanical analogies and the cross-domain questions they license.
ANALOGY: Tuple[EngQuestion, ...] = (
    _q("a-fv-l", "in the force-voltage analogy, what is the mechanical "
                 "analogue of inductance?", "mass", faculty="address"),
    _q("a-fi-c", "in the force-current analogy, what is the mechanical "
                 "analogue of capacitance?", "mass", faculty="address"),
    _q("a-fv-r", "in the force-voltage analogy, what is the electrical "
                 "analogue of damping coefficient?", "resistance",
       faculty="address"),
    _q("a-fv-k", "in the force-voltage analogy, what is the electrical "
                 "analogue of spring constant?",
       ("1/capacitance", "1 / capacitance", "elastance"), faculty="address"),
    _q("a-tr-p", "translate power = current^2 * resistance into mechanics "
                 "under the force-voltage analogy",
       "velocity^2 * damping_coefficient"),
    _q("a-tr-e", "translate energy = 1/2 * capacitance * voltage^2 into "
                 "mechanics under the force-voltage analogy",
       "1/2 * force^2 / spring_constant"),
    _q("a-w0-mk", "resonant angular frequency of a 4 kg mass on a 100 N/m "
                  "spring", ("= 5 rad/s", "5 rad/s")),
    _q("a-w0-lc", "resonant angular frequency of a 1/4 henry inductor and a "
                  "1 farad capacitor", ("= 2 rad/s", "2 rad/s")),
    _q("a-w0-irr", "resonant angular frequency of a 2 kg mass on a 1 N/m "
                   "spring", ("(1/2)^(1/2)", "sqrt(1/2)", "sqrt(2)/2")),
    _q("a-q-rlc", "quality factor of a series rlc circuit with 2 ohm, "
                  "1 henry and 1/4 farad", ("q = 1", "= 1 ")),
    _q("a-zeta", "damping ratio of a 1 kg mass, 4 N/m spring and 2 N s/m "
                 "damper", ("1/2",)),
)

#: Delta-sigma: the first-order loop on rational and irrational inputs.
DELTA_SIGMA: Tuple[EngQuestion, ...] = (
    _q("d-bits-13", "delta-sigma bits of 1/3 over 6 steps", "001001"),
    _q("d-period-38", "what is the delta-sigma period of dc input 3/8?",
       "period 8"),
    _q("d-avg-27", "delta-sigma average of 2/7 after 7 steps", "2/7"),
    _q("d-irr", "is the delta-sigma bitstream of sqrt(2) - 1 periodic?",
       ("never periodic", "not periodic", "aperiodic")),
    _q("d-period-12", "what is the delta-sigma period of dc input 6/12?",
       "period 2", note="6/12 is 1/2 in lowest terms"),
)

#: Questions whose right outcome is a refusal.
TRICKS: Tuple[EngQuestion, ...] = (
    _refuse("t-no-rel", "derive power from voltage and mass",
            "no declared axiom relates power to voltage and mass alone"),
    _refuse("t-photon", "derive momentum from planck constant and "
                        "wavelength",
            "W10's axioms need wave_speed = c as well; not derivable from "
            "what is declared"),
    _refuse("t-hydraulic", "derive power from pressure and volume flow rate",
            "W6 declares no hydraulic-power axiom"),
    _refuse("t-tau-iw", "derive torque from moment of inertia and angular "
                        "velocity", "not derivable: the time exponents "
                                    "differ"),
    _refuse("t-z0-zero", "reflection coefficient of a 50 ohm load on a 0 ohm "
                         "line", "a zero reference impedance normalises "
                                 "nothing"),
    _refuse("t-farad", "reflection coefficient of a 100 ohm load on a 50 "
                       "farad line", "Z and Z0 must share a dimension"),
    _refuse("t-pole", "reflection coefficient of a -50 ohm load on a 50 ohm "
                      "line", "z = -1 is the pole of the Mobius map"),
    _refuse("t-ambig", "what is the electrical analogue of mass?",
            "the two standard analogies disagree (inductance vs "
            "capacitance): ambiguous without naming one"),
    _refuse("t-entropy", "in the force-voltage analogy, what is the "
                         "mechanical analogue of entropy?",
            "outside the analogy's declared correspondence"),
    _refuse("t-ds-out", "what is the delta-sigma period of dc input 3/2?",
            "the one-bit loop is declared on [0, 1)"),
)

#: New phrasings of questions above, same labels.
PARAPHRASES: Tuple[EngQuestion, ...] = (
    _q("p-ohm-p-vr", "express power in terms of voltage and resistance",
       "voltage^2 / resistance"),
    _q("p-rot-p", "how is power given by torque and angular velocity?",
       ("torque * angular_velocity", "angular_velocity * torque")),
    _q("p-g-100", "gamma for a 100 ohm load with a 50 ohm reference",
       "1/3"),
    _q("p-vswr", "standing wave ratio of a 25 ohm load on a 50 ohm line",
       "vswr = 2"),
    _q("p-fv-l", "which mechanical quantity corresponds to inductance in "
                 "the force-voltage analogy?", "mass", faculty="address"),
    _q("p-w0", "natural angular frequency of a 4 kg mass on a 100 N/m "
               "spring", ("= 5 rad/s", "5 rad/s")),
    _q("p-tau", "does torque = moment_of_inertia * angular_velocity have "
                "consistent dimensions?", ("inconsistent", "not")),
    _q("p-ds", "bitstream of a first-order delta-sigma modulator for 1/3, "
               "6 steps", "001001"),
)

#: AC power, written and committed alone on 13 December 2026, before the
#: phasor frame existed.  Every label is the textbook figure for an rms
#: voltage and an impedance, or for an rms voltage and current at a stated
#: phase: ``S = V I*``, ``P = V I cos phi``, ``Q = V I sin phi``, ``|S|^2 =
#: P^2 + Q^2``.  The declarations of the study's §12 asked for 12 questions;
#: there are 12 -- 10 answerable, 2 whose right outcome is a refusal.
PHASORS: Tuple[EngQuestion, ...] = (
    _q("q-p-real", "what is the active power of 10 volts rms across an "
                   "impedance of 2 ohm", "p = 50",
       note="2 ohm: I = 5 A, so P = 10 x 5 = 50 W and Q = 0"),
    _q("q-p-rl", "what is the active power of 10 volts rms across an "
                 "impedance of 2 + 2j ohm", "p = 25",
       note="|Z|^2 = 8: P = 100 x 2 / 8 = 25 W"),
    _q("q-q-rl", "what is the reactive power of 10 volts rms across an "
                 "impedance of 2 + 2j ohm", "q = 25",
       note="Q = 100 x 2 / 8 = 25 var, positive for an inductive load"),
    _q("q-s-rl", "what is the complex power of 10 volts rms across an "
                 "impedance of 2 + 2j ohm", "s = 25 + 25j",
       note="S = |V|^2 / Z* = 100 / (2 - 2j)"),
    _q("q-q-c", "what is the reactive power of 10 volts rms across an "
                "impedance of 2 - 2j ohm", "q = -25",
       note="a capacitive load returns reactive power: Q = -25 var"),
    _q("q-app", "what is the apparent power of 10 volts rms across an "
                "impedance of 3 + 4j ohm", "|s| = 20",
       note="S = 12 + 16j, so |S| = 20 VA"),
    _q("q-app-rad", "what is the apparent power of 10 volts rms across an "
                    "impedance of 1 + 1j ohm", "(5000)^(1/2)",
       note="S = 50 + 50j, so |S| = sqrt(5000) VA, not a rational"),
    _q("q-q-lag", "what is the reactive power of 10 volts rms and 2 amps "
                  "rms at a quarter of a cycle lagging", "q = 20",
       note="phi = 90 degrees: Q = 10 x 2 x sin 90 = 20 var"),
    _q("q-q-lead", "what is the reactive power of 10 volts rms and 2 amps "
                   "rms at a quarter of a cycle leading", "q = -20",
       note="leading by 90 degrees gives Q = -20 var"),
    _q("q-p-in", "what is the active power of 10 volts rms and 2 amps rms "
                 "in phase", "p = 20",
       note="phi = 0: P = 20 W, the wheel's power = voltage * current"),
    _refuse("q-ref-phase", "what is the active power of 10 volts rms and 2 "
                           "amps rms at an eighth of a cycle lagging",
            "an eighth of a cycle is 45 degrees: no exact cos or sin, so the "
            "phase refuses rather than rounding"),
    _refuse("q-ref-decimal", "what is the active power of 10 volts rms and "
                             "2 amps rms at 0.25 of a cycle lagging",
            "a decimal phase is refused before it is converted (D7), even "
            "though 0.25 is 1/4: the surface reads exact figures only"),
)

#: :data:`PHASORS` on its first run, frozen here after that run -- see the
#: study's §13 for the reading.  10 answered, 2 correct refusals, 0 wrong;
#: the same 12 on the surface without the ``phasor`` frame: 0 answered.
PHASORS_FIRST_RUN: Dict[str, int] = {
    "correct": 10, "wrong": 0, "refused": 0, "correct-refusal": 2}

#: The lossy line, written and committed alone on 13 December 2026, before the
#: line could read a loss.  Every label is the textbook figure: a loss of `x`
#: scales the reflection coefficient by `1 - x` after the rotation, so a
#: half-wavelength line repeats the load's phase and shrinks its magnitude.
#: 7 answerable, 3 whose right outcome is a refusal; one of the 7 is the same
#: question without a loss, kept so a regression is measured with the rest.
LOSSY_LINE: Tuple[EngQuestion, ...] = (
    _q("L-half-lost", "rotate reflection coefficient 1/3 by a half of a "
                       "wavelength with a loss of 1/4", "gamma = 1/4",
       note="a half-wavelength line repeats Gamma; the factor 3/4 leaves 1/4"),
    _q("L-quarter-lost", "rotate reflection coefficient 1/3 by a quarter of "
                         "a wavelength with a loss of 1/4", "gamma = -1/4",
       note="a quarter-wavelength line inverts Gamma; 3/4 of -1/3 is -1/4"),
    _q("L-load-half", "rotate the load 2 ohm by a half of a wavelength on a "
                      "50 ohm line with a loss of 1/4", "z = 2/11",
       note="z = 1/25, Gamma = -12/13; 3/4 of it is -9/13, so z = 2/11 and "
            "Z = 100/11 ohm"),
    _q("L-load-none", "rotate the load 2 ohm by a half of a wavelength on a "
                      "50 ohm line", "z = 1/25",
       note="the lossless case, unchanged by this round: z = Z/Z0 = 1/25"),
    _q("L-all-lost", "rotate the load 2 ohm by a half of a wavelength on a "
                     "50 ohm line with a loss of 1", ("z = 1,", "= 50 ohm"),
       note="a loss of 1 leaves no reflection: Gamma = 0, so the input looks "
            "like the reference, 50 ohm"),
    _q("L-eighth", "rotate reflection coefficient 2/3 by an eighth of a "
                   "wavelength with a loss of 1/2", "gamma = -1/3j",
       note="one quarter turn takes 2/3 to -2/3j; the factor 1/2 leaves "
            "-1/3j"),
    _q("L-load-quarter", "rotate the load 2 ohm by a quarter of a wavelength "
                         "on a 50 ohm line with a loss of 1/2", "z = 19/7",
       note="the inverse of z = 1/25 is 25, Gamma = 12/13; half of it is "
            "6/13, so z = 19/7 and Z = 950/7 ohm"),
    _refuse("L-ref-gain", "rotate reflection coefficient 1/3 by a half of a "
                           "wavelength with a loss of 3/2",
            "a loss above 1 would need a line that gives back more than it "
            "receives; refused rather than answered"),
    _refuse("L-ref-decimal", "rotate reflection coefficient 1/3 by a half of "
                              "a wavelength with a loss of 0.25",
            "a decimal loss is refused before it is converted (D7), even "
            "though 0.25 is 1/4"),
    _refuse("L-ref-length", "rotate reflection coefficient 1/3 by one third "
                            "of a wavelength with a loss of 1/4",
            "the length is refused first: one third of a wavelength is 8/3 "
            "quarter turns"),
)

#: :data:`LOSSY_LINE` on its first run, frozen here after that run: 7
#: answered, 3 correct refusals, 0 wrong.
LOSSY_FIRST_RUN: Dict[str, int] = {
    "correct": 7, "wrong": 0, "refused": 0, "correct-refusal": 3}

#: The same 10 questions on the surface as it stood **before** the loss could
#: be read (commit ``c1e57264``), measured once and frozen: one answered (the
#: lossless control), six refused, three unread.
LOSSY_BEFORE: Dict[str, int] = {"answered": 1, "refused": 6, "unread": 3}

#: The typed phasor operators on the mechanical pair `(force, velocity)` of
#: wheel W5, written and committed alone on 13 December 2026, before the frame
#: read a mechanical pair.  Every label is the textbook figure for a force and a
#: velocity at a stated phase: `S = F v*`, `P = F v cos phi`, `Q = F v sin phi`.
#: 7 answerable, 3 whose right outcome is a refusal.
CROSS_WHEEL: Tuple[EngQuestion, ...] = (
    _q("m-p-in", "what is the active power of a 10 newton force and a 2 "
                 "metre per second velocity in phase", "p = 20",
       note="in step: P = 10 x 2 = 20 W, the W5 law"),
    _q("m-q-lag", "what is the reactive power of a 10 newton force and a 2 "
                  "metre per second velocity at a quarter of a cycle "
                  "lagging", "quadrature part = 20",
       note="a quarter cycle is 90 degrees: the quadrature part is 20 W and "
            "the active part is 0"),
    _q("m-q-lead", "what is the reactive power of a 10 newton force and a 2 "
                   "metre per second velocity at a quarter of a cycle "
                   "leading", "quadrature part = -20"),
    _q("m-p-half", "what is the active power of a 10 newton force and a 2 "
                   "metre per second velocity at a half of a cycle lagging",
       "p = -20", note="antiphase: the drive gives power back"),
    _q("m-s-quarter", "what is the complex power of a 10 newton force and a "
                       "2 metre per second velocity at a quarter of a cycle "
                       "lagging", "s = 20j"),
    _q("m-app-quarter", "what is the apparent power of a 10 newton force and "
                         "a 2 metre per second velocity at a quarter of a "
                         "cycle lagging", "magnitude = 20"),
    _q("m-p-34", "what is the active power of a 3 newton force and a 4 "
                 "metre per second velocity in phase", "p = 12",
       note="12 W, and no quadrature part"),
    _refuse("m-ref-eighth", "what is the active power of a 10 newton force "
                             "and a 2 metre per second velocity at an eighth "
                             "of a cycle lagging",
            "45 degrees has no exact cosine, so the phase refuses"),
    _refuse("m-ref-decimal", "what is the active power of a 10 newton force "
                              "and a 2 metre per second velocity at 0.25 of "
                              "a cycle lagging",
            "a decimal phase is refused before it is converted (D7)"),
    _refuse("m-ref-ambiguous", "what is the active power of a 10 newton "
                                "force and a 2 metre per second velocity a "
                                "quarter of a cycle out of phase",
            "no lag or lead given, and the sign of the quadrature part "
            "follows it"),
)

#: :data:`CROSS_WHEEL` on its first run, frozen here after that run: 7
#: answered, 3 correct refusals, 0 wrong.
CROSS_WHEEL_FIRST_RUN: Dict[str, int] = {
    "correct": 7, "wrong": 0, "refused": 0, "correct-refusal": 3}

#: The typed phasor operators on the rotational pair `(torque,
#: angular_velocity)` of wheel W4, written and committed alone on 13 December
#: 2026, before the frame read a torque.  Every label is the textbook figure for
#: a torque and an angular velocity at a stated phase: `S = T omega*`,
#: `P = T omega cos phi`, `Q = T omega sin phi`.  A whole cycle is four quarter
#: turns, so it must give the power of zero phase.  7 answerable, 3 whose right
#: outcome is a refusal.
ROTATIONAL: Tuple[EngQuestion, ...] = (
    _q("r-p-in", "what is the active power of a 10 newton metre torque and a "
                 "2 radian per second angular velocity in phase", "p = 20",
       note="in step: P = 10 x 2 = 20 W, the W4 law"),
    _q("r-q-lag", "what is the reactive power of a 10 newton metre torque "
                  "and a 2 radian per second angular velocity at a quarter "
                  "of a cycle lagging", "quadrature part = 20",
       note="90 degrees: the quadrature part is 20 W and the active part 0"),
    _q("r-q-lead", "what is the reactive power of a 10 newton metre torque "
                   "and a 2 radian per second angular velocity at a quarter "
                   "of a cycle leading", "quadrature part = -20"),
    _q("r-p-half", "what is the active power of a 10 newton metre torque and "
                   "a 2 radian per second angular velocity at a half of a "
                   "cycle lagging", "p = -20",
       note="antiphase: the drive gives power back"),
    _q("r-s-quarter", "what is the complex power of a 10 newton metre torque "
                       "and a 2 radian per second angular velocity at a "
                       "quarter of a cycle lagging", "s = 20j"),
    _q("r-app-quarter", "what is the apparent power of a 10 newton metre "
                         "torque and a 2 radian per second angular velocity "
                         "at a quarter of a cycle lagging", "magnitude = 20"),
    _q("r-p-whole", "what is the active power of a 4 newton metre torque and "
                     "a 5 radian per second angular velocity at a whole "
                     "cycle lagging", "p = 20",
       note="a whole cycle is four quarter turns, so the power returns to "
            "4 x 5 = 20 W"),
    _refuse("r-ref-eighth", "what is the active power of a 10 newton metre "
                             "torque and a 2 radian per second angular "
                             "velocity at an eighth of a cycle lagging",
            "45 degrees has no exact cosine, so the phase refuses"),
    _refuse("r-ref-decimal", "what is the active power of a 10 newton metre "
                              "torque and a 2 radian per second angular "
                              "velocity at 0.25 of a cycle lagging",
            "a decimal phase is refused before it is converted (D7)"),
    _refuse("r-ref-ambiguous", "what is the active power of a 10 newton "
                                "metre torque and a 2 radian per second "
                                "angular velocity a quarter of a cycle out "
                                "of phase",
            "no lag or lead given, and the sign of the quadrature part "
            "follows it"),
)

#: :data:`ROTATIONAL` on its first run, frozen here after that run: 7
#: answered, 3 correct refusals, 0 wrong.
ROTATIONAL_FIRST_RUN: Dict[str, int] = {
    "correct": 7, "wrong": 0, "refused": 0, "correct-refusal": 3}

ALL_SETS: Dict[str, Tuple[EngQuestion, ...]] = {
    "wheels": WHEELS, "checks": CHECKS, "smith": SMITH, "analogy": ANALOGY,
    "delta-sigma": DELTA_SIGMA, "tricks": TRICKS, "paraphrases": PARAPHRASES,
}


def score_engineering(item: EngQuestion, ok: bool, haystack: str) -> str:
    """The verdict of one asking, by the rule in the module docstring."""
    text = " " + haystack.lower() + " "
    if item.expect is None:
        return "wrong" if ok else "correct-refusal"
    if not ok:
        return "refused"
    return ("correct" if all(any(a in text for a in group)
                             for group in item.expect) else "wrong")


#: The hostile set, written **after** the surface's first run scored the
#: sets above and committed before it was run.  Its first-run figures are
#: frozen in :data:`STRESS_FIRST_RUN` once taken, because every change after
#: that run is made knowing its result.
STRESS: Tuple[EngQuestion, ...] = (
    _q("x-derive-caps", "Derive POWER from VOLTAGE and CURRENT",
       "voltage * current"),
    _q("x-derive-order", "derive power from resistance and current",
       ("resistance * current^2", "current^2 * resistance")),
    _q("x-derive-r", "derive resistance from voltage and power",
       "voltage^2 / power"),
    _q("x-derive-i-root", "derive current from power and resistance",
       ("(power / resistance)^(1/2)",)),
    _q("x-derive-v-lin", "derive velocity from energy and mass",
       ("(2 * energy / mass)^(1/2)",),
       note="v = sqrt(2E/m) from E = 1/2 m v^2"),
    _q("x-derive-freq", "derive frequency from energy and planck constant",
       "energy / planck_constant"),
    _q("x-derive-lambda", "derive wavelength from wave speed and frequency",
       "wave_speed / frequency"),
    _refuse("x-derive-self", "derive power from power and voltage",
            "a target cannot be one of its own inputs"),
    _refuse("x-derive-unknown", "derive flux capacitance from voltage and "
                                "current", "no such quantity in any wheel"),
    _q("x-check-ke", "is energy = mass * velocity^2 dimensionally "
                     "consistent?", "consistent",
       note="consistent (the 1/2 is dimensionless)"),
    _q("x-check-hbar", "is energy = planck_constant * frequency dimensionally "
                       "consistent?", "consistent"),
    _refuse("x-check-unknown", "is power = wibble * current dimensionally "
                               "consistent?", "wibble is not a quantity"),
    _q("x-smith-cap", "reflection coefficient of a 50-50j ohm load on a 50 "
                      "ohm line", "1/5", "-2/5",
       note="z = 1 - j; Gamma = -j/(2 - j) = (1 - 2j)/5"),
    _q("x-smith-pure-l", "reflection coefficient of a 50j ohm load on a 50 "
                         "ohm line", "j", note="z = j: Gamma = (j-1)/(j+1) "
                                               "= j"),
    _q("x-smith-75", "reflection coefficient of a 75 ohm load on a 50 ohm "
                     "line", "1/5"),
    _q("x-smith-vswr-75", "vswr of a 75 ohm load on a 50 ohm line",
       "vswr = 3/2"),
    _q("x-smith-power-25", "what fraction of power is reflected by a 25 ohm "
                           "load on a 50 ohm line?", "1/9"),
    _q("x-smith-300", "reflection coefficient of a 300 ohm load on a 75 ohm "
                      "line", "3/5"),
    _refuse("x-smith-lossless-vswr", "vswr of a 50j ohm load on a 50 ohm "
                                     "line", "|Gamma| = 1: infinite VSWR"),
    _refuse("x-smith-neg-z0", "reflection coefficient of a 50 ohm load on a "
                              "-50 ohm line", "negative reference"),
    _refuse("x-smith-henry", "reflection coefficient of a 2 henry load on a "
                             "50 ohm line", "a henry is not an impedance"),
    _q("x-smith-passive", "is a load with reflection coefficient 3/5+4/5j "
                          "passive?", "passive",
       note="|Gamma| = 1: passive and lossless"),
    _q("x-ana-fc-r", "in the force-current analogy, what is the electrical "
                     "analogue of damping coefficient?",
       ("1/resistance", "conductance"), faculty="address"),
    _q("x-ana-fc-v", "in the force-current analogy, what is the mechanical "
                     "analogue of voltage?", "velocity", faculty="address"),
    _q("x-ana-fv-q", "in the force-voltage analogy, what is the mechanical "
                     "analogue of charge?", "displacement", faculty="address"),
    _q("x-ana-power", "what is the electrical analogue of power?", "power",
       faculty="address", note="both analogies agree: not ambiguous"),
    _q("x-ana-tr-back", "translate force = damping_coefficient * velocity "
                        "into electrical terms under the force-voltage "
                        "analogy", "voltage = resistance * current"),
    _refuse("x-ana-tr-unnamed", "translate power = voltage * current into "
                                "mechanics", "no analogy named"),
    _q("x-res-lc-irr", "resonant angular frequency of a 2 henry inductor and "
                       "a 1 farad capacitor", ("(1/2)^(1/2)",)),
    _q("x-res-9", "resonant angular frequency of a 1 kg mass on a 9 N/m "
                  "spring", ("= 3 rad/s", "3 rad/s")),
    _q("x-q-mech", "quality factor of a 1 kg mass, 16 N/m spring and "
                   "2 N s/m damper", ("q = 2", "= 2 ")),
    _refuse("x-res-mixed", "resonant angular frequency of a 1 kg mass and a "
                           "1 farad capacitor", "mixed domains"),
    _refuse("x-res-neg", "resonant angular frequency of a -1 kg mass on a "
                         "4 N/m spring", "negative mass"),
    _q("x-ds-bits-half", "delta-sigma bits of 1/2 over 4 steps", "0101"),
    _q("x-ds-avg-13", "delta-sigma average of 1/3 after 10 steps", "3/10"),
    _q("x-ds-irr3", "is the delta-sigma bitstream of sqrt(3) - 1 periodic?",
       ("never periodic", "not periodic", "aperiodic")),
    _q("x-ds-rat", "is the delta-sigma bitstream of 2/5 periodic?",
       "period 5"),
    _refuse("x-ds-neg", "delta-sigma bits of -1/3 over 6 steps",
            "outside [0, 1)"),
)

#: The stress set's first run, frozen.  The one ``wrong`` is ``x-smith-cap``:
#: the answer ``Gamma = 1/5 - 2/5j`` is right, and the label's fragment
#: ``-2/5`` does not match the rendering ``- 2/5j``.  The label is left as it
#: was registered and the renderer was not changed to meet it; the verdict is
#: recorded as a scoring artifact in ``studies/ENGINEERING_LANGUAGE_STUDY.md``.
STRESS_FIRST_RUN: Dict[str, int] = {
    "correct": 27, "wrong": 1, "refused": 0, "correct-refusal": 10}

#: Both existing paths on the 63 questions above, measured before any
#: engineering code existed (``GeometricSession.ask`` and ``ask_planned``
#: gave the same tally).
BASELINE_FIRST_RUN: Dict[str, int] = {
    "correct": 0, "wrong": 0, "refused": 53, "correct-refusal": 10}
