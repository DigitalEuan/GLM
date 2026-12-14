"""``glm_universal.engineering.phasors`` -- alternating current, in exact arithmetic.

Why a second algebra
--------------------
A formula wheel holds monomial laws: a product of quantities with rational
exponents.  It cannot add, and it cannot keep a phase, so the study's §9 states
that *sums, signs, phase, conjugation* are outside it and the load's *P, Q, S*
cannot be told apart (the record's ``W2-03``).  This module adds the one thing
that closes that gap without leaving the arithmetic: a phasor that is exact
because its angle is a whole number of quarter turns.

    V = |V| e^(j theta),   theta = k * pi / 2,   k whole.

Such a phasor is a Gaussian rational (:class:`glm_universal.engineering.smith
.GaussQ`), so a sum, a conjugate and a product are exact, and the complex power
``S = V I*`` is exact with it.  ``P = Re S`` is the active power in watt and
``Q = Im S`` is the reactive power in volt-ampere reactive; ``|S|`` is exact
where ``|S|^2`` is a rational square and is given as a closed radical
otherwise, through the same :func:`smith.rational_sqrt` the VSWR uses.

The convention, said out loud
-----------------------------
``S = V I*`` holds under ``e^(+j omega t)`` with rms magnitudes, and that is the
convention every answer states.  The other convention, ``e^(-j omega t)``,
gives ``V* I``, which is the conjugate: :func:`other_convention` is that exact
conjugate, so the difference between the conventions is one operation and not
a change of meaning.

What is refused
---------------
A phase that is not a whole number of quarter turns has no exact cosine here,
so it is refused by name -- ``PHASE_NOT_QUARTER_TURN`` -- with the exact count
it would need; a decimal phase is refused ``PHASE_NOT_EXACT`` before it is
converted (D7).  One eighth of a cycle is 45 degrees and is the first refusal:
1/8 cycle is half a quarter turn.

*Created 13 December 2026 (Phase 237: typed phasor operators, exact AC power,
the next round declared in ``studies/ENGINEERING_LANGUAGE_STUDY.md`` §12).*

*Last altered 13 December 2026 (Phase 240: :func:`rotating_checks`, the same
operators on wheel W4's ``(torque, angular_velocity)`` pair, licensed by the
wheel's own law and the cancelling plane angle, with no dictionary reaching
it.  Phase 239: the same pair on wheel W5.)*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from .smith import GaussQ, rational_sqrt

__all__ = [
    "PhaseRefusal", "PHASE_REFUSALS", "QUARTER_TURNS_PER_CYCLE",
    "quarter_turns_of_cycles", "phasor", "conjugate", "magnitude_squared",
    "sum_phasors", "complex_power", "components", "apparent",
    "power_of_impedance", "other_convention", "checks", "phasor_report",
    "cross_wheel_checks", "cross_wheel_report",
    "rotating_checks", "rotating_report",
]

#: The quarter turns one whole cycle of phase holds.
QUARTER_TURNS_PER_CYCLE = 4

#: ``(cos, sin)`` at each whole quarter turn, in order from 0.
_QUADRATURE: Tuple[Tuple[int, int], ...] = (
    (1, 0), (0, 1), (-1, 0), (0, -1))


class PhaseRefusal(ValueError):
    """A phase this arithmetic cannot state, with its reason named.

    ``reason`` is one of :data:`PHASE_REFUSALS`; a refusal is data, so a
    caller can count it rather than read a sentence.
    """

    def __init__(self, reason: str, message: str) -> None:
        super().__init__(message)
        self.reason = reason


#: The named reasons a phase refuses.  Two, and neither is a guess.
PHASE_REFUSALS: Tuple[str, ...] = (
    "PHASE_NOT_EXACT",         # a float-like phase: not a number the tree holds
    "PHASE_NOT_QUARTER_TURN",  # the angle is not a whole number of quarter turns
)


def _exact(value) -> Fraction:
    """The value as a ``Fraction``, refusing a float-like input (D7)."""
    if isinstance(value, bool) or isinstance(value, float):
        raise PhaseRefusal("PHASE_NOT_EXACT",
                           f"{value!r} is not an exact number; give a "
                           f"Fraction or an integer")
    try:
        return Fraction(value)
    except (TypeError, ValueError) as exc:
        raise PhaseRefusal("PHASE_NOT_EXACT",
                           f"{value!r} is not an exact number ({exc})") from exc


def quarter_turns_of_cycles(cycles) -> int:
    """The quarter turns a phase of ``cycles`` holds, or a refusal.

    One cycle is four quarter turns, so ``1/4`` is one, ``1/2`` is two and
    ``1`` is four.  A phase whose count is not whole has no exact cosine here,
    and the refusal carries the count it would need -- one eighth of a cycle
    asks for ``1/2`` of a quarter turn.
    """
    phase = _exact(cycles)
    turns = phase * QUARTER_TURNS_PER_CYCLE
    if turns.denominator != 1:
        raise PhaseRefusal(
            "PHASE_NOT_QUARTER_TURN",
            f"a phase of {phase} of a cycle is {turns} quarter turns, and "
            f"only a whole number of quarter turns is exact here: use a "
            f"multiple of 1/{QUARTER_TURNS_PER_CYCLE} of a cycle")
    return turns.numerator


def phasor(magnitude, quarter_turns) -> GaussQ:
    """The phasor ``|X| e^(j k pi/2)``, exact at a whole quarter turn."""
    mag = _exact(magnitude)
    turns = _exact(quarter_turns)
    if turns.denominator != 1:
        raise PhaseRefusal(
            "PHASE_NOT_QUARTER_TURN",
            f"{turns} quarter turns is not a whole number, and no exact "
            f"phasor is stated for part of a quarter turn")
    re, im = _QUADRATURE[turns.numerator % QUARTER_TURNS_PER_CYCLE]
    return GaussQ(mag * re, mag * im)


def conjugate(p: GaussQ) -> GaussQ:
    """``V*``: the typed conjugate, which flips the sign of the phase."""
    return p.conj()


def magnitude_squared(p: GaussQ) -> Fraction:
    """``|V|^2``, exact."""
    return p.norm2()


def sum_phasors(parts: Sequence[GaussQ]) -> GaussQ:
    """The sum of phasors **at one frequency**; two frequencies never add."""
    total = GaussQ.of(0)
    for p in parts:
        total = total + p
    return total


def complex_power(v: GaussQ, i: GaussQ) -> GaussQ:
    """``S = V I*`` under ``e^(+j omega t)``, in volt-ampere."""
    return v * i.conj()


def components(s: GaussQ) -> Tuple[Fraction, Fraction]:
    """``(P, Q)``: the active power in watt and the reactive power in var."""
    return s.re, s.im


def apparent(s: GaussQ) -> Tuple[Optional[Fraction], str]:
    """``|S|``: exact where it is rational, else a closed radical."""
    n2 = s.norm2()
    root = rational_sqrt(n2)
    if root is not None:
        return root, f"{root}"
    return None, f"({n2})^(1/2)"


def power_of_impedance(v_rms, z: GaussQ) -> GaussQ:
    """``S = |V|^2 / Z*``: the same power by the second route, from an impedance."""
    v = _exact(v_rms)
    if z.norm2() == 0:
        raise ZeroDivisionError("a zero impedance carries no finite current")
    return GaussQ(v * v, 0) / z.conj()


def other_convention(s: GaussQ) -> GaussQ:
    """``V* I`` under ``e^(-j omega t)``: the conjugate of ``S``."""
    return s.conj()


def checks() -> List[Tuple[str, bool]]:
    """The typed operators held to their definitions, refusals included."""
    def s_of(v: Fraction, i: Fraction, turns: int) -> GaussQ:
        return complex_power(phasor(v, 0), phasor(i, -turns))

    quarter = s_of(Fraction(10), Fraction(2), 1)
    tri = GaussQ.of(12, 16)
    rad = GaussQ.of(50, 50)
    out: List[Tuple[str, bool]] = [
        ("in phase: 10 V and 2 A give 20 W and no reactive power",
         components(s_of(Fraction(10), Fraction(2), 0)) == (20, 0)),
        ("a quarter cycle lagging is 20 var",
         components(quarter) == (0, 20)),
        ("a half cycle returns the power: P = -20 W",
         components(s_of(Fraction(10), Fraction(2), 2)) == (-20, 0)),
        ("three quarters lagging is -20 var",
         components(s_of(Fraction(10), Fraction(2), 3)) == (0, -20)),
        ("the power triangle: |S|^2 = P^2 + Q^2 at every quarter turn",
         all(s_of(Fraction(10), Fraction(2), k).norm2()
             == components(s_of(Fraction(10), Fraction(2), k))[0] ** 2
             + components(s_of(Fraction(10), Fraction(2), k))[1] ** 2
             for k in range(4))),
        ("a 3-4-5 triangle: |S| = 20 VA exactly for S = 12 + 16j",
         apparent(tri) == (20, "20")),
        ("an irrational magnitude is a closed radical, not a decimal",
         apparent(rad) == (None, "(5000)^(1/2)")),
        ("the impedance route: 10 V across 2 + 2j ohm gives 25 + 25j VA",
         power_of_impedance(Fraction(10), GaussQ.of(2, 2))
         == GaussQ.of(25, 25)),
        ("at zero phase the impedance route is the wheel's P = V I",
         power_of_impedance(Fraction(10), GaussQ.of(2)) == GaussQ.of(50)),
        ("a quarter of a cycle is one quarter turn",
         quarter_turns_of_cycles(Fraction(1, 4)) == 1),
        ("a quarter turn multiplies the phasor by j",
         phasor(Fraction(2), 1) == GaussQ.of(0, 2)),
        ("the conjugate flips the reactive sign",
         conjugate(phasor(Fraction(2), 1)) == GaussQ.of(0, -2)),
        ("two phasors at one frequency add exactly",
         sum_phasors([phasor(Fraction(10), 0), phasor(Fraction(10), 1)])
         == GaussQ.of(10, 10)
         and magnitude_squared(sum_phasors(
             [phasor(Fraction(10), 0), phasor(Fraction(10), 1)])) == 200),
        ("the other convention conjugates the complex power",
         complex_power(phasor(Fraction(2), 1), phasor(Fraction(10), 0))
         == other_convention(complex_power(phasor(Fraction(10), 0),
                                           phasor(Fraction(2), 1)))),
    ]
    return out


def _refusals_hold() -> List[Tuple[str, bool]]:
    """The two names, held to the inputs that must raise them."""
    out: List[Tuple[str, bool]] = []
    for name, call, want in (
            ("an eighth of a cycle refuses", lambda: quarter_turns_of_cycles(
                Fraction(1, 8)), "PHASE_NOT_QUARTER_TURN"),
            # A boolean is not a phase and is refused by the same branch that
            # refuses a float, so the guard is exercised without writing a
            # float literal in the package (D7).  Phase 268, 14 December 2026.
            ("a non-exact phase refuses", lambda: quarter_turns_of_cycles(True),
             "PHASE_NOT_EXACT"),
            ("part of a quarter turn refuses", lambda: phasor(1, Fraction(1, 2)),
             "PHASE_NOT_QUARTER_TURN")):
        try:
            call()
        except PhaseRefusal as exc:
            out.append((name, exc.reason == want))
        else:
            out.append((name, False))
    return out


def cross_wheel_checks() -> List[Tuple[str, bool]]:
    """The same operators taken across wheel W5's ``(force, velocity)`` pair.

    The operators are not new: the pair is the electrical one under the
    force-voltage dictionary, so what licenses it is the *wheel* that states
    ``power = force * velocity`` and the *dictionary* that carries that law to
    ``power = voltage * current``.  The last check is the control: the other
    dictionary puts force elsewhere, so the pair belongs to the named analogy.
    """
    from . import analogy, wheels
    force_voltage = analogy.FORCE_VOLTAGE
    return [
        ("W5 derives power = force * velocity from its own axioms",
         wheels.is_derivable("power = force * velocity",
                             wheels.wheel_named("W5").axioms)),
        ("force-voltage maps force to voltage and velocity to current",
         analogy.counterpart("force", force_voltage, "to_electrical")
         == "voltage"
         and analogy.counterpart("velocity", force_voltage, "to_electrical")
         == "current"),
        ("force-voltage translates the power law exactly",
         analogy.translate_equation("power = force * velocity",
                                    force_voltage, "to_electrical")
         == "power = voltage * current"),
        ("the other dictionary puts the pair elsewhere, so the pair is the "
         "named one",
         analogy.counterpart("force", analogy.FORCE_CURRENT, "to_electrical")
         == "current"),
    ]


def cross_wheel_report() -> Dict[str, object]:
    """The four statements that carry the operators to another wheel."""
    checks = cross_wheel_checks()
    return {"checks": len(checks),
            "passed": sum(1 for _, ok in checks if ok),
            "failed": [name for name, ok in checks if not ok]}


def rotating_checks() -> List[Tuple[str, bool]]:
    """The same operators taken across wheel W4's ``(torque, angular_velocity)``
    pair.

    No dictionary reaches this pair: the force-voltage table names force,
    velocity, mass, damping, spring constant and the two energies, and never a
    torque.  So what licenses the pair is the *wheel* -- W4 states
    ``power = torque * angular_velocity`` as its own axiom -- and the
    *dimension*: torque is ``L^2 M T^-2 A^-1`` and angular velocity ``T^-1 A``,
    so the plane-angle exponents cancel and the product is ``L^2 M T^-3``, the
    dimension of power.  The two controls are the other product of the same
    two names (angular momentum, which is not power) and the pair at zero
    phase, where the operator must give the wheel's own product.
    """
    from . import wheels
    w4 = wheels.wheel_named("W4").axioms
    ext = "ext10"
    torque, spin = wheels.dimension("torque", ext), wheels.dimension(
        "angular_velocity", ext)
    power = wheels.dimension("power", ext)
    spin_moment = wheels.dimension("moment_of_inertia", ext)
    law = wheels.consistency("power = torque * angular_velocity", ext)
    zero = complex_power(phasor(Fraction(10), 0), phasor(Fraction(2), 0))
    return [
        ("W4 derives power = torque * angular_velocity from its own axioms",
         wheels.is_derivable("power = torque * angular_velocity", w4)),
        ("torque is not power and torque times angular velocity is: the "
         "plane angle cancels",
         torque != power and spin is not None and spin_moment is not None
         and law is not None and law["consistent"]
         and tuple(a + b for a, b in zip(torque, spin)) == power),
        ("the wheel's other product of the same two names is not power",
         tuple(a + b for a, b in zip(spin_moment, spin))
         == wheels.dimension("angular_momentum", ext)
         and wheels.dimension("angular_momentum", ext) != power
         and not wheels.is_derivable(
             "torque = moment_of_inertia * angular_velocity", w4)),
        ("at zero phase the operator is the wheel's own product, 10 x 2 = "
         "20 W", components(zero) == (20, 0)
         and zero == GaussQ.of(20)),
    ]


def rotating_report() -> Dict[str, object]:
    """The four statements that carry the operators to wheel W4's pair."""
    checks = rotating_checks()
    return {"checks": len(checks),
            "passed": sum(1 for _, ok in checks if ok),
            "failed": [name for name, ok in checks if not ok]}


def phasor_report() -> Dict[str, object]:
    """The phasor figures: the identities and the three refusals."""
    all_checks = checks() + _refusals_hold()
    return {"checks": len(all_checks),
            "passed": sum(1 for _, ok in all_checks if ok),
            "failed": [name for name, ok in all_checks if not ok]}
