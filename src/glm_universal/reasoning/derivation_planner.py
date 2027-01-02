"""A typed derivation plan, executed over the premises a task is given.

Created 10 December 2026 (the roadmap round, P3), on the thirty tasks that
``reasoning.derivation_tasks`` declared on 9 December and this module does not
touch.  The tasks are the answer key; the planner is the thing measured
against them.

What the item gives the machine
-------------------------------
Answers it composes rather than looks up.  A plan reads the premises, checks
four preconditions in a fixed order -- the law relates these quantities, the
data is not a hole, the units are the ones the law takes, the unknowns are
fewer than the equations -- then computes the answer exactly, or refuses at the
first precondition that fails and names it.

The order matters and is part of the declaration.  The law is checked first
because a plan built on the wrong law is not a plan; a hole is checked before a
unit because a hole has no unit to check; and the unit before the unknown count
because a mixed column cannot be compared even when every entry is known.

No float is built anywhere: premises are read as :class:`fractions.Fraction`,
the arithmetic is Fraction arithmetic, and the answer is rendered by
:func:`exact_forms.decimal` or as a fraction (D7, D21).

*Last altered 2 January 2027 (Phase 614, `WIDER_DERIVATION_STUDY` §9: the data
precondition now refuses a task whose premises repeat the same name with a
conflicting exact value, naming the repeated premise; an identical repeat is
not a conflict, the four preconditions keep their order, and every other
behaviour is unchanged).*

*Last altered 30 December 2026 (Phase 512, T8 Stage 1 batch 48: the potential
energy law -- ``potential energy = mass x gravity x height`` -- and the elastic
energy law -- ``elastic energy = 1/2 spring constant x extension^2`` -- added in
this cold module under the same four preconditions, with units kg, m/s^2, m,
N/m and m, exact rational arithmetic, and no division; their tests are in
``test_derivation_planner.py``).*

*Last altered 30 December 2026 (Phase 511, T8 Stage 1 batch 47: the efficiency
ceiling law -- ``efficiency ceiling = 1 - cold temperature / hot temperature``
-- added in this cold module under the same four preconditions, with units K on
both temperatures, exact rational arithmetic, and a zero or negative hot
temperature, a cold temperature below absolute zero, or a cold temperature not
below the hot temperature refused; its tests are in
``test_derivation_planner.py``).*

*Last altered 30 December 2026 (T8, Stage 1 batch 41: the latent heat law --
``latent heat = mass x specific latent heat`` -- added in this cold module
under the same four preconditions, with units kg and J/kg, exact rational
arithmetic, and no division; its tests are in ``test_derivation_planner.py``).*

*Last altered 30 December 2026 (T8, Stage 1 batch 43: the heat capacity law --
``heat capacity = mass x specific heat`` -- and the specific heat law --
``specific heat = heat / (mass x temperature change)`` -- added in this cold
module under the same four preconditions, with units kg, J/kg/K, J and K,
exact rational arithmetic, and a zero mass times temperature change refused;
their tests are in ``test_derivation_planner.py``).*

*Last altered 30 December 2026 (T8, Stage 1 batch 42: the temperature change
law -- ``temperature change = heat / (mass x specific heat)`` -- added in this
cold module under the same four preconditions, with units J, kg and J/kg/K,
exact rational arithmetic, and a zero heat capacity refused; its tests are in
``test_derivation_planner.py``).*

*Last altered 30 December 2026 (T8, Stage 1 batch 40: the heat law --
``heat = mass x specific heat x temperature change`` -- added in this cold
module under the same four preconditions, with units kg, J/kg/K and K, exact
rational arithmetic, and no division; its tests are in
``test_derivation_planner.py``).*

*Last altered 30 December 2026 (T8, Stage 1 batch 39: the flow rate law --
``flow rate = volume / time`` -- added in this cold module under the same four
preconditions, with units m^3 and s, exact rational arithmetic, and a zero
time refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 38: the extension law --
``extension = force / spring constant`` -- added in this cold module under the
same four preconditions, with units N and N/m, exact rational arithmetic, and a
zero spring constant refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 37: the spring constant law --
``spring constant = force / extension`` -- added in this cold module under the
same four preconditions, with units N and m, exact rational arithmetic, and a
zero extension refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 32: the perimeter law --
``perimeter = 2 x (width + height)`` -- added in this cold module under the
same four preconditions, with unit m on both premises, exact rational
arithmetic, and no division; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 31: the mechanical advantage
law -- ``mechanical advantage = load / effort`` -- added in this cold module
under the same four preconditions, with unit N on both premises, exact
rational arithmetic, a dimensionless answer, and a zero effort refused; its
tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 30: the efficiency law --
``efficiency = useful energy / total energy`` -- added in this cold module
under the same four preconditions, with unit J on both premises, exact
rational arithmetic, a dimensionless answer, and a zero total energy refused;
its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 29: the amount law --
``amount = mass / molar mass`` -- added in this cold module under the same
four preconditions, with units g and g/mol, exact rational arithmetic, and a
zero molar mass refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 28: the wavelength law --
``wavelength = speed / frequency`` -- added in this cold module under the same
four preconditions, with units m/s and Hz, exact rational arithmetic, and a
zero frequency refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 27: the width law --
``width = area / height`` -- added in this cold module under the same four
preconditions, with units m^2 and m, exact rational arithmetic, and a zero
height refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 26: the height law --
``height = area / width`` -- added in this cold module under the same four
preconditions, with units m^2 and m, exact rational arithmetic, and a zero
width refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 25: the velocity law --
``velocity = momentum / mass`` -- added in this cold module under the same
four preconditions, with units kg*m/s and kg, exact rational arithmetic, and a
zero mass refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 24: the time law --
``time = work / power`` -- added in this cold module under the same four
preconditions, with units J and W, exact rational arithmetic, and a zero power
refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 23: the distance law --
``distance = work / force`` -- added in this cold module under the same four
preconditions, with units J and N, exact rational arithmetic, and a zero force
refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 22: the period law --
``period = 1 / frequency`` -- added in this cold module under the same four
preconditions, with unit Hz, exact rational arithmetic, and a zero frequency
refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 21: the gravity law --
``gravity = weight / mass`` -- added in this cold module under the same four
preconditions, with units N and kg, exact rational arithmetic, and a zero mass
refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 20: the volume law --
``volume = mass / density`` -- added in this cold module under the same four
preconditions, with units g and g/cm^3, exact rational arithmetic, and a zero
density refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 19: the mass law --
``mass = density x volume`` -- added in this cold module under the same four
preconditions, with units g/cm^3 and cm^3, exact rational arithmetic; its
tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 18: the weight law --
``weight = mass x gravity`` -- added in this cold module under the same four
preconditions, with units kg and m/s^2, exact rational arithmetic; its tests
are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 17: the current law --
``current = voltage / resistance`` -- added in this cold module under the same
four preconditions, with units V and ohm, exact rational arithmetic, and a
zero resistance refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 16: the resistance law --
``resistance = voltage / current`` -- added in this cold module under the same
four preconditions, with units V and A, exact rational arithmetic, and a zero
current refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 29 December 2026 (T8, Stage 1 batch 15: the frequency law --
``frequency = 1 / period`` -- added in this cold module under the same four
preconditions, with units Hz and s, exact rational arithmetic, and a zero
period refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 14: the energy law --
``energy = power x time`` -- added in this cold module under the same four
preconditions, with units W and s and exact rational arithmetic; its tests are
in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 13: the voltage law --
``voltage = current x resistance`` -- added in this cold module under the same
four preconditions, with units A and ohm and exact rational arithmetic; its
tests are in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 12: the charge law --
``charge = current x time`` -- added in this cold module under the same four
preconditions, with units A and s and exact rational arithmetic; its tests are
in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 11: the acceleration law --
``acceleration = velocity / time`` -- added in this cold module under the same
four preconditions, with units m/s and s, exact rational arithmetic, and a
zero time refused; its tests are in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 10: the impulse law --
``impulse = force x time`` -- added in this cold module under the same four
preconditions, with units N and s and exact rational arithmetic; its tests are
in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 9: the kinetic energy law --
``kinetic energy = 1/2 mass x velocity^2`` -- added in this cold module under
the same four preconditions, with units kg and m/s and exact rational
arithmetic; its tests are in ``test_derivation_planner.py``).*

*Last altered 28 December 2026 (T8, Stage 1 batch 8: the momentum law --
``momentum = mass x velocity`` -- added in this cold module under the same
four preconditions, with units kg and m/s, exact rational arithmetic; its
tests are in ``test_derivation_planner.py``).*

*Last altered 27 December 2026 (T8, Stage 1 batch 3: the power law -- ``power =
work / time`` -- added in this cold module under the same four preconditions,
with units J and s, exact rational arithmetic, and a zero time refused; its
tests are in ``test_derivation_planner.py``).*

*Last altered 27 December 2026 (T8, Stage 1 batch 2: the work law -- ``work =
force x distance`` -- added in this cold module under the same four
preconditions, with units N and m and exact rational arithmetic; its tests are
in ``test_derivation_planner.py``).*

*Last altered 27 December 2026 (T8, Stage 1: the pressure law -- ``pressure =
force / area`` -- added in this cold module under the same four preconditions,
with units N and m^2 and exact rational arithmetic; its tests are in
``test_derivation_planner.py``).*

*Last altered 15 December 2026 (Phase 294, `BUILD_ORDER.md` #4: an
answered squared-distance plan carries its Lean certificate record from
:mod:`reasoning.derivation_certificates` on `"certificate"`, so the geometry
law and its `Derivation/Geometry.lean` statement stay bound to one name).*

*Last altered 15 December 2026 (Phase 293, `BUILD_ORDER.md` #4: the
``prove information inequality: GIVENS |- CLAIM`` program of
``runtime/derivation_two_frames`` is a law here too --
:func:`ask_information_inequality` reads the frame's own phrasing and runs
:func:`plan_task`, and :func:`_information_inequality` reads
:func:`reasoning.info_inequality.parse_problem` and ``decide``, so the frame
keeps no reader of its own).*

*Last altered 15 December 2026 (Phase 289, `BUILD_ORDER.md` #4: the ``derive
rate distortion function for SOURCE source with hamming distortion`` program
of ``runtime/derivation_two_frames`` is a law here too -- :func:`ask_rate_distortion`
reads the frame's own phrasing and runs :func:`plan_task`, and
:func:`_rate_distortion` reads the program's own
:func:`reasoning.coding_theory.hamming_rate_distortion`, so the frame keeps no
reader of its own).*

*Last altered 15 December 2026 (Phase 287, `BUILD_ORDER.md` #4: the ``derive
rate posterior for k = K errors in n = N bits [on the machine's grid]`` program
of ``runtime/derivation_two_frames`` is a law here too -- :func:`ask_rate_posterior`
reads the frame's own phrasing and runs :func:`plan_task`, and
:func:`_rate_posterior` reads the program's own
:func:`reasoning.coding_theory.rate_posterior`, so the frame keeps no reader of
its own).*

*Last altered 14 December 2026 (Phase 284, `BUILD_ORDER.md` #4: the
``derive decimation-in-frequency fft for N = ...`` program of
``runtime/derivation_two_frames`` is a law here too -- :func:`ask_fft` reads the
frame's own phrasing and runs :func:`plan_task`, so the frame keeps no reader of
its own).*

*Last altered 14 December 2026 (Phase 283, `BUILD_ORDER.md` #4: the
``derive transmission coefficient for V(x) = ...`` program of
``runtime/derivation_two_frames`` is a law here too --
:func:`ask_transmission` reads the frame's own phrasing and runs
:func:`plan_task`, so the frame keeps no reader of its own).*

*Last altered 14 December 2026 (Phase 282, `BUILD_ORDER.md` #4: the
``solve eigenvalue problem for Y(X): ...`` program of
``runtime/derivation_two_frames`` is a law here too --
:func:`ask_eigenvalue_problem` reads the frame's own phrasing and runs
:func:`plan_task`, so the frame keeps no reader of its own).*

*Last altered 14 December 2026 (Phase 281, `BUILD_ORDER.md` #4: the
``derive maximum entropy density on SUPPORT [with CONSTRAINTS]`` program of
``runtime/derivation_two_frames`` is a law here too --
:func:`ask_maximum_entropy` reads the frame's own phrasing and runs
:func:`plan_task`, and a constraint is read by
:func:`reasoning.maxent.parse_constraints`, so the frame keeps no reader of its
own).*

*Last altered 14 December 2026 (Phase 280, `BUILD_ORDER.md` #4: the
``decide unique decodability`` program of ``runtime/derivation_two_frames`` is a
law here too -- :func:`ask_unique_decodability` reads the frame's own phrasing
and runs :func:`plan_task`, so the frame keeps no reader of its own.  The two
coding laws write the Kraft sum by :func:`ratio`, the exact ratio ``7/8`` the
program and its study compare with 1, so no code answer is written as a
decimal).*

*Last altered 14 December 2026 (Phase 279, `BUILD_ORDER.md` #4: the frame of
``runtime/derivation_two_frames`` now reads its own phrasing through
:func:`ask_prefix_code`, so the frame and the declared path share one reader and
one refusal model).*

*Last altered 14 December 2026 (Phase 278, `BUILD_ORDER.md` #4: a program of
``runtime/derivation_two_frames`` moved into the graph -- the canonical prefix
code of a list of lengths, under Kraft's law, computed by the program's own
`coding_theory` functions, with the program's ``KRAFT_VIOLATED`` refusal kept
as a refusal of the law).*

*Last altered 14 December 2026 (Phase 277, `BUILD_ORDER.md` #4: the geometry
law is reachable from an ordinary question -- two bracketed lists of exact
coordinates and the words *squared distance* -- through :func:`ask_geometry`,
which builds the premises and hands them to :func:`plan_declared`, so one law
serves the declared and the ordinary form).*

*Last altered 14 December 2026 (Phase 276, `BUILD_ORDER.md` #4: a geometry
law -- the squared distance between two rational points, in any number of
dimensions -- under the same four preconditions in the same order, so a
derivation the substrate makes cheap shares the planner's one verifier and
one refusal model.  The law is checked for dimension before the data, a
mixed unit is refused at the unit precondition, and a hole, an unknown or a
missing coordinate is refused at its own precondition).*

*Last altered 11 December 2026 (the reading I3's control asks for:
:func:`control_report` asks the same thirty questions of the machine without
this planner, through the path a user reaches; :func:`_shows_key` counts the
key's text only as a whole word, so a unit spelled out in words no longer
matches by accident).*
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from . import maxent as ME
from . import fft_derivation as FD
from . import info_inequality as II
from .derivation_certificates import certificate_for as _certificate_for
from . import spectral as SP
from .coding_theory import (CodingError, canonical_prefix_code, decide_words,
                            hamming_rate_distortion, kraft_sum, parse_code,
                            rate_posterior)
from .derivation_tasks import KINDS, PER_KIND, TASKS, Task
from .exact_forms import decimal
from .physics_laws import LAWS as PHYSICS_LAWS, LawRefusal

__all__ = [
    "PRECONDITIONS",
    "Law",
    "LAWS",
    "DECLARED_PLAN",
    "SYMBOL_UNITS",
    "ratio",
    "parse_declared",
    "plan_declared",
    "ask_geometry",
    "INEQUALITY_ASK",
    "inequality_task",
    "ask_information_inequality",
    "PREFIX_CODE_ASK",
    "prefix_code_task",
    "ask_prefix_code",
    "UD_ASK",
    "ud_task",
    "ask_unique_decodability",
    "MAXENT_ASK",
    "maxent_task",
    "ask_maximum_entropy",
    "EIGEN_ASK",
    "eigen_task",
    "ask_eigenvalue_problem",
    "TRANSMISSION_ASK",
    "transmission_task",
    "ask_transmission",
    "FFT_DIF_ASK",
    "FFT_DIT_ASK",
    "fft_task",
    "ask_fft",
    "RATE_DISTORTION_ASK",
    "rate_distortion_task",
    "ask_rate_distortion",
    "POSTERIOR_ASK",
    "rate_posterior_task",
    "ask_rate_posterior",
    "declared_report",
    "plan_task",
    "run_all",
    "planner_report",
    "control_report",
    "render",
]

#: The four preconditions, in the order they are checked.
PRECONDITIONS: Tuple[str, ...] = ("law", "data", "unit", "unknowns")

#: The units whose value is written as itself rather than as a number: a
#: compound's formula and a single element's symbol, in the key's own words, a
#: codeword of a code (14 December 2026, the ``unique decodability`` law), and
#: the support and the constraint of a maximum-entropy problem (Phase 281),
#: whose values are symbols (``mu``, ``sigma^2``) and intervals, not numbers,
#: the symbols ``k`` and ``n`` for the general Beta(k + 1, n - k + 1) density,
#: and the source and distortion of the rate-distortion law (Phase 289), whose
#: values name a source law or a distortion, not a number.
SYMBOL_UNITS: Tuple[str, ...] = ("formula", "element", "codeword", "support",
                                 "constraint", "equation", "condition",
                                 "potential", "relation", "direction",
                                 "errors", "bits", "source", "distortion", "inequality")

#: The steps a declared derivation runs: the four checks in their declared
#: order, then the value.  A declared task carries no hand-written step list,
#: so this one is its plan (11 December 2026).
DECLARED_PLAN: Tuple[str, ...] = (
    "check the law", "check the data", "check the units", "check the unknowns",
    "compute exactly",
)

#: Which precondition each control kind must fail on first.
KIND_TO_PRECONDITION: Dict[str, str] = {
    "underdetermined": "unknowns",
    "missing-data": "data",
    "wrong-unit": "unit",
    "wrong-law": "law",
}


@dataclass(frozen=True)
class Law:
    """One typed operation the planner may apply."""

    id: str
    says: str
    #: The kinds of premise it consumes, in the words a refusal uses.
    takes: Tuple[str, ...]


#: The laws, each named by its own equation so a refusal can quote it.
LAWS: Dict[str, Law] = {
    #  The speed and force laws are declared once, in ``physics_laws``: this
    #  planner reads them from named premises, the school forms read the same
    #  laws from numbers in a question (11 December 2026, D21).
    "speed": PHYSICS_LAWS["speed"],       # type: ignore[dict-item]
    "density": Law("density", "density = mass / volume", ("a mass", "a volume")),
    "conversion": Law("conversion", "a length conversion", ("a length", "a factor")),
    "maximum": Law("maximum", "a maximum over a column", ("a column",)),
    "molar mass": Law("molar mass", "molar mass = sum of element masses",
                      ("a formula", "a mass")),
    "amount": Law("amount", "amount = mass / molar mass",
                  ("a mass", "a molar mass")),
    "efficiency": Law("efficiency",
                      "efficiency = useful energy / total energy",
                      ("a useful energy", "a total energy")),
    "mechanical advantage": Law("mechanical advantage",
                                "mechanical advantage = load / effort",
                                ("a load", "an effort")),
    "spring constant": Law("spring constant",
                           "spring constant = force / extension",
                           ("a force", "an extension")),
    "extension": Law("extension",
                    "extension = force / spring constant",
                    ("a force", "a spring constant")),
    "flow rate": Law("flow rate", "flow rate = volume / time",
                     ("a volume", "a time")),
    "heat": Law("heat",
                 "heat = mass x specific heat x temperature change",
                 ("a mass", "a specific heat", "a temperature change")),
    "latent heat": Law("latent heat",
                        "latent heat = mass x specific latent heat",
                        ("a mass", "a specific latent heat")),
    "temperature change": Law(
        "temperature change",
        "temperature change = heat / (mass x specific heat)",
        ("a heat", "a mass", "a specific heat")),
    "heat capacity": Law("heat capacity",
                         "heat capacity = mass x specific heat",
                         ("a mass", "a specific heat")),
    "specific heat": Law(
        "specific heat",
        "specific heat = heat / (mass x temperature change)",
        ("a heat", "a mass", "a temperature change")),
    "efficiency ceiling": Law(
        "efficiency ceiling",
        "efficiency ceiling = 1 - cold temperature / hot temperature",
        ("a cold temperature", "a hot temperature")),
    "fraction": Law("fraction", "the mass fraction law", ("a compound", "a mass")),
    "area": Law("area", "area = width x height", ("a width", "a height")),
    "height": Law("height", "height = area / width",
                   ("an area", "a width")),
    "width": Law("width", "width = area / height",
                  ("an area", "a height")),
    "perimeter": Law("perimeter", "perimeter = 2 x (width + height)",
                      ("a width", "a height")),
    "force": PHYSICS_LAWS["force"],       # type: ignore[dict-item]
    #  A law added in a cold module (T8, 27 December 2026): pressure is the
    #  quotient of two exact quantities, so it keeps the same four
    #  preconditions and needs no column of answers.
    "pressure": Law("pressure", "pressure = force / area",
                    ("a force", "an area")),
    "work": Law("work", "work = force x distance",
                ("a force", "a distance")),
    "distance": Law("distance", "distance = work / force",
                     ("a work", "a force")),
    "power": Law("power", "power = work / time",
                 ("a work", "a time")),
    "time": Law("time", "time = work / power",
                ("a work", "a power")),
    "momentum": Law("momentum", "momentum = mass x velocity",
                    ("a mass", "a velocity")),
    "velocity": Law("velocity", "velocity = momentum / mass",
                    ("a momentum", "a mass")),
    "kinetic energy": Law(
        "kinetic energy", "kinetic energy = 1/2 mass x velocity^2",
        ("a mass", "a velocity")),
    "potential energy": Law(
        "potential energy", "potential energy = mass x gravity x height",
        ("a mass", "a gravity", "a height")),
    "elastic energy": Law(
        "elastic energy", "elastic energy = 1/2 spring constant x extension^2",
        ("a spring constant", "an extension")),
    "impulse": Law("impulse", "impulse = force x time",
                   ("a force", "a time")),
    "acceleration": Law("acceleration", "acceleration = velocity / time",
                       ("a velocity", "a time")),
    "charge": Law("charge", "charge = current x time",
                  ("a current", "a time")),
    "voltage": Law("voltage", "voltage = current x resistance",
                   ("a current", "a resistance")),
    "energy": Law("energy", "energy = power x time",
                  ("a power", "a time")),
    "frequency": Law("frequency", "frequency = 1 / period",
                    ("a period",)),
    "period": Law("period", "period = 1 / frequency",
                 ("a frequency",)),
    "wavelength": Law("wavelength", "wavelength = speed / frequency",
                     ("a speed", "a frequency")),
    "resistance": Law("resistance", "resistance = voltage / current",
                     ("a voltage", "a current")),
    "current": Law("current", "current = voltage / resistance",
                   ("a voltage", "a resistance")),
    "weight": Law("weight", "weight = mass x gravity",
                  ("a mass", "a gravity")),
    "gravity": Law("gravity", "gravity = weight / mass",
                   ("a weight", "a mass")),
    "mass": Law("mass", "mass = density x volume",
                ("a density", "a volume")),
    "volume": Law("volume", "volume = mass / density",
                  ("a mass", "a density")),
    "mass conversion": Law("mass conversion", "a mass conversion", ("a mass", "a mass")),
    #  The substrate's own law (Phase 276): no column holds the answer, and
    #  any number of rational coordinates composes it.
    "squared distance": Law(
        "squared distance",
        "squared distance = sum of squared coordinate differences",
        ("a coordinate", "a coordinate")),
    #  A program moved into the graph (Phase 278, `BUILD_ORDER.md` #4): the
    #  prefix code of `runtime/derivation_two_frames` keeps its own law and
    #  its own refusal, and gains this planner's four preconditions.
    "prefix code": Law(
        "prefix code",
        "Kraft sum = sum of d^-length over the code, and it is at most 1",
        ("a code length", "an alphabet size")),
    #  The other half of the same program (Phase 280): unique decodability,
    #  decided by Sardinas-Patterson and bound by McMillan, read here from the
    #  codewords themselves.
    "unique decodability": Law(
        "unique decodability",
        "a code is uniquely decodable when no codeword is ever a dangling "
        "suffix, and then its Kraft sum is at most 1",
        ("a codeword", "an alphabet size")),
    #  A third program moved into the graph (Phase 281): the maximum-entropy
    #  density of `runtime/derivation_two_frames`, whose one law is Gibbs'
    #  inequality -- h(f) = h(f*) - D(f || f*) <= h(f*).
    "maximum entropy": Law(
        "maximum entropy",
        "the density of greatest differential entropy is f* = exp(l0 + sum "
        "l_i T_i), and h(f*) = -l0 - sum l_i c_i",
        ("a support", "a constraint")),
    #  A fourth program moved into the graph (Phase 282): the eigenvalue
    #  problem of `runtime/derivation_two_frames`, whose law is that the sign
    #  of lambda is settled by the determinant and that the zeros of its
    #  characteristic function are the spectrum.
    "eigenvalue problem": Law(
        "eigenvalue problem",
        "y'' + lambda*y = 0 with two end conditions has lambda = k^2, and the "
        "zeros of the determinant are the spectrum",
        ("an equation", "a condition")),
    #  A fifth program moved into the graph (Phase 283): the transmission
    #  coefficient of a potential at one point, whose law is the matching of
    #  psi and psi' at that point and R + T = 1.
    "transmission": Law(
        "transmission",
        "T = the transmitted flux over the incident flux from the matching "
        "conditions at x = 0, and R + T = 1",
        ("a potential", "an energy relation")),
    #  A sixth program moved into the graph (Phase 284): the radix-2 FFT, whose
    #  law is the split of the sum into even and odd halves, applied log2(N)
    #  times.
    "fft": Law(
        "fft",
        "the radix-2 split writes the transform as log2(N) stages of N/2 "
        "butterflies, each one a twiddle multiply",
        ("a size", "a direction")),
    #  An eighth program moved into the graph (Phase 289): the rate-distortion
    #  function of a memoryless source under Hamming distortion, whose law is
    #  the Shannon lower bound met by the backward test channel, and Erokhin's
    #  closed form past it.
    "rate distortion": Law(
        "rate distortion",
        "R(D) = min I(X; Xh) under distortion D; it equals "
        "H(X) - H(D) - D*log2(m - 1) while the backward test channel is a "
        "distribution, and 0 from D = 1 - max p on",
        ("a source", "a distortion")),
    #  A seventh program moved into the graph (Phase 287): the posterior of a
    #  bit-flip rate under a uniform prior, whose law is that the likelihood
    #  p^k (1 - p)^(n - k) normalises to Beta(k + 1, n - k + 1).
    "rate posterior": Law(
        "rate posterior",
        "the posterior of the rate after k flips in n bits is "
        "Beta(k + 1, n - k + 1), with density "
        "(n + 1)!/(k!*(n - k)!)*p^k*(1 - p)^(n - k)",
        ("a count of flips", "a count of bits")),
    #  The information-inequality program moved into the graph (Phase 293):
    #  a linear claim in the joint entropies is decided by exact linear
    #  programming over the elemental Shannon inequalities, with a GF(2)
    #  linear counterexample when it is not implied, and NOT_SHANNON when
    #  neither decides it.
    "information inequality": Law(
        "information inequality",
        "an information inequality is decided by exact linear programming "
        "over the elemental Shannon inequalities, with a GF(2)-linear "
        "counterexample when it is not implied",
        ("an information inequality",)),
}

#: The element names the fraction law knows, as symbols.
ELEMENTS: Dict[str, str] = {"hydrogen": "H", "oxygen": "O", "xenon": "Xe",
                            "carbon": "C", "nitrogen": "N", "sulfur": "S"}


def _unit_parts(unit: str) -> Tuple[str, str]:
    """``"m/km"`` as ``("m", "km")``; a bare unit as ``(unit, "")``."""
    if "/" in unit:
        return tuple(unit.split("/", 1))  # type: ignore[return-value]
    return unit, ""


def render(value: Fraction) -> str:
    """A rational as the answer key writes it: an integer, a decimal, or a fraction."""
    if value.denominator == 1:
        return str(value.numerator)
    denominator = value.denominator
    twos = fives = 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator == 1:
        places = max(twos, fives)
        text = decimal(value, places)
        if "." in text:
            text = text.rstrip("0").rstrip(".")
        return text
    return f"{value.numerator}/{value.denominator}"


def ratio(value: Fraction) -> str:
    """A rational as the exact ratio the coding programs write: ``7/8``.

    The Kraft sum is a sum of powers of ``1/d`` and every reader of it -- the
    program ``reasoning.coding_theory``, its study and ``code_marks`` -- compares
    it with 1 as a ratio, so the two coding laws write it this way rather than as
    the shortest decimal :func:`render` gives (14 December 2026: a correction of
    Phases 278 and 280, which printed ``3/4`` as ``0.75``).  The value behind the
    text is one :class:`~fractions.Fraction`, and nothing here builds a float
    (D7).
    """
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _asked_law(question: str) -> Optional[str]:
    """The law the question asks for, read from the quantity it names.

    The ``using the law …`` tail is removed first: it names a law, never the
    quantity asked about, and reading it here would let L3 answer its own
    question with the law it asked for.
    """
    text = question.lower()
    if "using the law" in text:
        text = text.split("using the law", 1)[0]
    if "information inequality" in text:
        return "information inequality"
    if "squared distance" in text:
        return "squared distance"
    if "uniquely decodable" in text:
        return "unique decodability"
    if "rate distortion" in text:
        return "rate distortion"
    if "rate posterior" in text:
        return "rate posterior"
    #  Before ``density``: the maximum-entropy question names a density too, and
    #  it is the law that computes it (Phase 281).
    if "maximum entropy" in text:
        return "maximum entropy"
    if "eigenvalue" in text:
        return "eigenvalue problem"
    if "transmission coefficient" in text:
        return "transmission"
    if "fft" in text:
        return "fft"
    if "prefix code" in text:
        return "prefix code"
    if "amount" in text:
        return "amount"
    if "potential energy" in text:
        return "potential energy"
    if "elastic energy" in text:
        return "elastic energy"
    if "mechanical advantage" in text:
        return "mechanical advantage"
    if "spring constant" in text:
        return "spring constant"
    if "extension" in text:
        return "extension"
    if "flow rate" in text:
        return "flow rate"
    if "temperature change" in text:
        return "temperature change"
    if "heat capacity" in text:
        return "heat capacity"
    if "specific heat" in text:
        return "specific heat"
    if "latent heat" in text:
        return "latent heat"
    if "efficiency ceiling" in text:
        return "efficiency ceiling"
    if "heat" in text:
        return "heat"
    if "efficiency" in text:
        return "efficiency"
    if "molar mass" in text:
        return "molar mass"
    if "fraction of the mass" in text:
        return "fraction"
    if "power" in text:
        return "power"
    if "momentum" in text:
        return "momentum"
    if "kinetic energy" in text:
        return "kinetic energy"
    if "impulse" in text:
        return "impulse"
    if "work" in text:
        return "work"
    if "speed" in text:
        return "speed"
    if "distance" in text:
        return "distance"
    if "density" in text:
        return "density"
    if "how many metres" in text or "how many meters" in text:
        return "conversion"
    if "greatest" in text or "which of" in text:
        return "maximum"
    if "pressure" in text:
        return "pressure"
    if "area" in text:
        return "area"
    #  After ``area``: task U2 says "A rectangle has an unknown width and an
    #  unknown height. What is its area?" and asks for area, so area must win.
    if "height" in text:
        return "height"
    if "width" in text:
        return "width"
    if "perimeter" in text:
        return "perimeter"
    if "force" in text:
        return "force"
    #  After ``force``: task U4 says "unknown mass and unknown acceleration.
    #  What force acts on it?" and asks for force, so force must win there.
    if "acceleration" in text:
        return "acceleration"
    if "velocity" in text:
        return "velocity"
    if "charge" in text:
        return "charge"
    if "voltage" in text:
        return "voltage"
    if "resistance" in text:
        return "resistance"
    if "current" in text:
        return "current"
    if "weight" in text:
        return "weight"
    if "gravity" in text:
        return "gravity"
    if "energy" in text:
        return "energy"
    if "wavelength" in text:
        return "wavelength"
    if "frequency" in text:
        return "frequency"
    if "period" in text:
        return "period"
    if "mass" in text:
        return "mass"
    if "volume" in text:
        return "volume"
    if "time" in text:
        return "time"
    return None


def _named_law(question: str) -> Optional[str]:
    """The law the question names, after ``using the law``; ``None`` if it names none."""
    text = question.lower()
    if "using the law" not in text:
        return None
    tail = text.split("using the law", 1)[1]
    if "speed = distance / time" in tail:
        return "speed"
    if "density = mass / volume" in tail:
        return "density"
    if "molar mass = sum of element masses" in tail:
        return "molar mass"
    if "amount = mass / molar mass" in tail:
        return "amount"
    if "efficiency ceiling = 1 - cold temperature / hot temperature" in tail:
        return "efficiency ceiling"
    if "efficiency = useful energy / total energy" in tail:
        return "efficiency"
    if "mechanical advantage = load / effort" in tail:
        return "mechanical advantage"
    if "spring constant = force / extension" in tail:
        return "spring constant"
    if "extension = force / spring constant" in tail:
        return "extension"
    if "flow rate = volume / time" in tail:
        return "flow rate"
    if "latent heat = mass x specific latent heat" in tail:
        return "latent heat"
    if "temperature change = heat / (mass x specific heat)" in tail:
        return "temperature change"
    if "heat capacity = mass x specific heat" in tail:
        return "heat capacity"
    if "specific heat = heat / (mass x temperature change)" in tail:
        return "specific heat"
    if "heat = mass x specific heat x temperature change" in tail:
        return "heat"
    if "maximum over a column" in tail:
        return "maximum"
    if "pressure = force / area" in tail:
        return "pressure"
    if "work = force x distance" in tail:
        return "work"
    if "distance = work / force" in tail:
        return "distance"
    if "power = work / time" in tail:
        return "power"
    if "time = work / power" in tail:
        return "time"
    if "momentum = mass x velocity" in tail:
        return "momentum"
    if "velocity = momentum / mass" in tail:
        return "velocity"
    if "kinetic energy = 1/2 mass x velocity^2" in tail:
        return "kinetic energy"
    if "potential energy = mass x gravity x height" in tail:
        return "potential energy"
    if "elastic energy = 1/2 spring constant x extension^2" in tail:
        return "elastic energy"
    if "impulse = force x time" in tail:
        return "impulse"
    if "acceleration = velocity / time" in tail:
        return "acceleration"
    if "charge = current x time" in tail:
        return "charge"
    if "voltage = current x resistance" in tail:
        return "voltage"
    if "energy = power x time" in tail:
        return "energy"
    if "frequency = 1 / period" in tail:
        return "frequency"
    if "period = 1 / frequency" in tail:
        return "period"
    if "wavelength = speed / frequency" in tail:
        return "wavelength"
    if "resistance = voltage / current" in tail:
        return "resistance"
    if "current = voltage / resistance" in tail:
        return "current"
    if "weight = mass x gravity" in tail:
        return "weight"
    if "gravity = weight / mass" in tail:
        return "gravity"
    if "mass = density x volume" in tail:
        return "mass"
    if "volume = mass / density" in tail:
        return "volume"
    if "height = area / width" in tail:
        return "height"
    if "width = area / height" in tail:
        return "width"
    if "perimeter = 2 x (width + height)" in tail:
        return "perimeter"
    if "converts a mass to a mass" in tail or "mass conversion" in tail:
        return "mass conversion"
    if "for a compound" in tail:
        return "fraction"
    return None


def _premises_by_name(premises: Sequence[Tuple[str, str, str, str]]) -> Dict[str, Tuple[str, str, str, str]]:
    return {name: (name, value, unit, source) for name, value, unit, source in premises}


def _conflicting_repeat(premises: Sequence[Tuple[str, str, str, str]]) -> Optional[str]:
    """The first premise name repeated with a conflicting exact value, else ``None``.

    A repeated name with the same exact value is not a conflict: the last
    entry is the same value the first one gave.  A repeat with a different
    value (or a value one of the two cannot read as the same exact rational)
    is refused at the data precondition with the repeated name as witness.
    """
    first: Dict[str, str] = {}
    for name, value, _unit, _source in premises:
        if name not in first:
            first[name] = value
            continue
        previous = first[name]
        if previous == value:
            continue
        try:
            same = Fraction(previous) == Fraction(value)
        except (ValueError, ZeroDivisionError):
            same = False
        if not same:
            return name
    return None


def _points(by_name: Dict[str, Tuple[str, str, str, str]]
            ) -> Tuple[Dict[int, Tuple[str, str]], Dict[int, Tuple[str, str]]]:
    """The two points a squared-distance plan reads.

    A coordinate premise is named ``coordinate a1``, ``coordinate b2`` and so
    on: the letter names the point, the number names the axis.  The value and
    the unit are returned; the caller checks that both points carry the same
    axes.
    """
    first: Dict[int, Tuple[str, str]] = {}
    second: Dict[int, Tuple[str, str]] = {}
    for name, (_copy, value, unit, _source) in by_name.items():
        if not name.startswith("coordinate "):
            continue
        label = name[len("coordinate "):]
        if len(label) < 2 or label[0] not in "ab" or not label[1:].isdigit():
            continue
        axis = int(label[1:])
        (first if label[0] == "a" else second)[axis] = (value, unit)
    return first, second


def _value(text: str) -> Optional[Fraction]:
    """The premise's exact value, or ``None`` for a hole or an unknown."""
    if text in ("hole", "?"):
        return None
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        return None


def _answer(text: str, value: str, plan: Sequence[str], law: str) -> Dict[str, object]:
    return {"ok": True, "answer": text, "value": value, "plan": list(plan),
            "law": law, "precondition": None, "witness": ""}


def _refusal(precondition: str, text: str, witness: str,
             plan: Sequence[str]) -> Dict[str, object]:
    return {"ok": False, "answer": "", "value": "", "plan": list(plan),
            "law": "", "precondition": precondition, "witness": witness,
            "text": text}


def parse_declared(text: str) -> Task:
    """A task the caller declares: ``name=value unit; … at question``.

    The caller gives every premise by name, with its exact value (a rational,
    a decimal, ``hole``, or ``?``; a formula or an element written as itself
    in the unit ``formula`` or ``element``) and its unit, then the question
    after the last `` at ``.  The task is built with ``kind="declared"`` and the
    declared plan of four checks; no id, no answer key, and no premise the
    caller did not write.

    Raises :class:`ValueError` naming what failed when the text is not a
    declaration.  A failure here never becomes a plan, so it is reported under
    the precondition ``declaration`` and not one of the four.
    """
    raw = text.strip()
    if " at " not in raw:
        raise ValueError("a declared derivation needs a question after ' at '")
    premises_text, question = raw.rsplit(" at ", 1)
    question = question.strip()
    if not question:
        raise ValueError("the question after ' at ' is empty")
    premises: List[Tuple[str, str, str, str]] = []
    stripped = premises_text.strip()
    if stripped.startswith("claim="):
        head = stripped[len("claim="):].strip()
        if head.endswith(" inequality"):
            value = head[:-len(" inequality")].strip()
            unit = "inequality"
        else:
            parts = head.rsplit(None, 1)
            if len(parts) < 2:
                raise ValueError("premise 'claim' has no unit")
            value, unit = parts[0].strip(), parts[1].strip()
        if not value:
            raise ValueError("premise 'claim' has no value")
        if not unit:
            raise ValueError("premise 'claim' has no unit")
        premises.append(("claim", value, unit, "declared"))
        chunks: List[str] = []
    else:
        chunks = premises_text.split(";")
    for chunk in chunks:
        item = chunk.strip()
        if not item:
            continue
        if "=" not in item:
            raise ValueError(
                f"premise {item!r} has no '=' between its name and its value")
        name, tail = item.split("=", 1)
        name, tail = name.strip(), tail.strip()
        if not name:
            raise ValueError(f"premise {item!r} has no name")
        parts = tail.split(None, 1)
        if not parts:
            raise ValueError(f"premise {name!r} has no value")
        value = parts[0]
        if len(parts) < 2 or not parts[1].strip():
            raise ValueError(f"premise {name!r} has no unit")
        unit = parts[1].strip()
        #  A formula or an element is written as itself, in the unit the key
        #  uses for it (``formula=H2O formula``); every other value is exact
        #  or a hole.
        if unit not in SYMBOL_UNITS and value not in ("hole", "?"):
            try:
                Fraction(value)
            except (ValueError, ZeroDivisionError):
                raise ValueError(
                    f"premise {name!r} has value {value!r}, which is not a "
                    "rational, a hole or '?'") from None
        premises.append((name, value, unit, "declared"))
    if not premises:
        raise ValueError("a declared derivation needs at least one premise")
    return Task("declared", "declared", question, tuple(premises), DECLARED_PLAN, "")


#: The words an ordinary question uses to ask for the law's quantity.
_GEOMETRY_ASKS: Tuple[str, ...] = ("squared distance", "square of the distance")


def _code_lengths(by_name: Dict[str, Tuple[str, str, str, str]]
                  ) -> Tuple[List[Tuple[int, str, str]], Optional[Fraction]]:
    """The declared code lengths in axis order, and the alphabet size.

    A length is named ``length 1``, ``length 2`` and so on: the number names
    its place in the code, so the lengths are read in that order and never in
    the order the caller happened to write them.
    """
    lengths: List[Tuple[int, str, str]] = []
    for name, (_copy, value, unit, _source) in by_name.items():
        if not name.startswith("length "):
            continue
        label = name[len("length "):]
        if label.isdigit():
            lengths.append((int(label), value, unit))
    alphabet = by_name.get("alphabet")
    return (sorted(lengths),
            None if alphabet is None else _value(alphabet[1]))


def _code_words(by_name: Dict[str, Tuple[str, str, str, str]]
                ) -> Tuple[List[Tuple[int, str, str]], Optional[str]]:
    """The declared codewords in order, and the declared alphabet size.

    A word is named ``word 1``, ``word 2`` and so on: the number names its
    place in the code, so the words are read in that order and never in the
    order the caller happened to write them.  The alphabet size is optional;
    when it is absent the law takes the size the words use.
    """
    words: List[Tuple[int, str, str]] = []
    for name, (_copy, value, unit, _source) in by_name.items():
        if not name.startswith("word "):
            continue
        label = name[len("word "):]
        if label.isdigit():
            words.append((int(label), value, unit))
    alphabet = by_name.get("alphabet")
    return sorted(words), None if alphabet is None else alphabet[1]


def _bracketed_point(body: str) -> List[Fraction]:
    """A bracketed group as exact coordinates; empty when it is not one."""
    try:
        return [Fraction(token) for token in body.replace(",", " ").split()]
    except (ValueError, ZeroDivisionError):
        return []


def _bracketed_points(text: str) -> List[List[Fraction]]:
    """Every bracketed group of exact coordinates in ``text``, in order.

    A group is read only when each entry in it is an exact rational, so a
    bracketed remark such as ``(in metres)`` is not a point.  A decimal is read
    as the rational it names (``0.5`` as ``1/2``), never as a float.
    """
    return [point for point in map(_bracketed_point,
                                   re.findall(r"\(([^()]*)\)", text))
            if point]


def ask_geometry(question: str) -> Optional[Dict[str, object]]:
    """An ordinary question about a squared distance, answered exactly.

    The question names the quantity and gives each point as a bracketed list of
    exact coordinates: *what is the squared distance from (0, 3) to (4, 0)?*.
    The premises are written from the text and handed to :func:`plan_declared`,
    so the reading shares the law, the four preconditions in their order and
    the refusal model of the declared path (D21).  Two points of different
    lengths are refused by the law, which names the dimension.

    ``None`` when the question is not of this shape -- it names no squared
    distance, or it does not carry exactly two bracketed points.  The caller
    then keeps the refusal it already had, so this reading never replaces one
    refusal with another.
    """
    text = question.lower()
    if not any(ask in text for ask in _GEOMETRY_ASKS):
        return None
    points = _bracketed_points(question)
    if len(points) != 2:
        return None
    premises = "; ".join(f"coordinate {letter}{axis}={value} -"
                         for letter, point in zip("ab", points)
                         for axis, value in enumerate(point, start=1))
    return plan_declared(f"{premises} at what is the squared distance "
                         "from a to b")


def plan_declared(text: str) -> Dict[str, object]:
    """Run the planner over a derivation the caller declares.

    The same four preconditions, in the same order, over the caller's own
    premises: an answer when the law applies and the premises are enough, or a
    refusal at the first precondition that fails.  A text that is not a
    declaration is refused under ``declaration``, naming what failed.
    """
    try:
        task = parse_declared(text)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", ())
    return plan_task(task)


def _formula_counts(formula: Optional[str]) -> Dict[str, int]:
    """``"H2O"`` as ``{"H": 2, "O": 1}``; ``None`` when no formula is given."""
    if not formula:
        return {}
    counts: Dict[str, int] = {}
    symbol = ""
    digits = ""
    for char in formula:
        if char.isupper():
            if symbol:
                counts[symbol] = counts.get(symbol, 0) + int(digits or 1)
            symbol, digits = char, ""
        elif char.islower():
            symbol += char
        elif char.isdigit():
            digits += char
    if symbol:
        counts[symbol] = counts.get(symbol, 0) + int(digits or 1)
    return counts


def plan_task(task: Task) -> Dict[str, object]:
    """Answer one task exactly, or refuse at the first unmet precondition."""
    premises = list(task.premises)
    by_name = _premises_by_name(premises)
    plan = list(task.plan)
    asked = _asked_law(task.question)
    named = _named_law(task.question)

    #  -- 1. the law -------------------------------------------------------
    if asked is None:
        return _refusal("law", "refused: the question names no operation this "
                        "planner holds", "no law", plan)
    if named is not None and named != asked:
        law = LAWS[named]
        kinds = _kinds_of(premises)
        return _refusal(
            "law",
            f"refused: {law.says} does not relate {kinds[0]} to {kinds[1]}"
            if len(kinds) > 1 else f"refused: {law.says} does not relate these premises",
            law.says, plan)
    law = LAWS[asked]
    if asked == "maximum":
        heights = [n for n in by_name if n.startswith("height") or n.startswith("entry")]
        if len(heights) < 2:
            return _refusal("law", f"refused: {law.says} needs more than one entry",
                            law.says, plan)
    if asked == "fraction":
        if "formula" not in by_name and "element" not in by_name:
            return _refusal("law", f"refused: {law.says} needs a compound, and "
                            "none is declared", law.says, plan)
        if "element" in by_name:
            return _refusal("law", f"refused: {law.says} needs a compound, and "
                            "this is one element", law.says, plan)
    if asked == "squared distance":
        first, second = _points(by_name)
        if not first or sorted(first) != sorted(second):
            return _refusal(
                "law", "refused: the squared distance needs the same "
                "coordinates for each of two points", law.says, plan)
    if asked == "prefix code":
        lengths, alphabet = _code_lengths(by_name)
        if not lengths:
            return _refusal("law", f"refused: {law.says} needs at least one "
                            "code length, and none is declared", law.says, plan)
        if alphabet is None:
            return _refusal("law", f"refused: {law.says} needs an alphabet "
                            "size, and none is declared", law.says, plan)
    if asked == "unique decodability":
        words, _alphabet = _code_words(by_name)
        if not words:
            return _refusal("law", f"refused: {law.says} needs at least one "
                            "codeword, and none is declared", law.says, plan)
    if asked == "maximum entropy" and "support" not in by_name:
        return _refusal("law", f"refused: {law.says} needs a support, and none "
                        "is declared", "no support", plan)
    if asked == "eigenvalue problem" and "equation" not in by_name:
        return _refusal("law", f"refused: {law.says} needs an equation, and "
                        "none is declared", "no equation", plan)
    if asked == "transmission" and "potential" not in by_name:
        return _refusal("law", f"refused: {law.says} needs a potential, and "
                        "none is declared", "no potential", plan)
    if asked == "fft" and "size" not in by_name:
        return _refusal("law", f"refused: {law.says} needs a size, and none "
                        "is declared", "no size", plan)
    if asked == "rate distortion":
        for name in ("source", "distortion"):
            if name not in by_name:
                return _refusal("law", f"refused: {law.says} needs {name}, and "
                                "none is declared", f"no {name}", plan)
    if asked == "rate posterior":
        for name in ("k", "n"):
            if name not in by_name:
                return _refusal("law", f"refused: {law.says} needs {name}, and "
                                "none is declared", f"no {name}", plan)
    if asked == "pressure" and ("force" not in by_name
                                or "area" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a force and an "
                        "area, and one is not declared", law.says, plan)
    if asked == "work" and ("force" not in by_name
                            or "distance" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a force and a "
                        "distance, and one is not declared", law.says, plan)
    if asked == "distance" and ("work" not in by_name
                                or "force" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a work and a "
                        "force, and one is not declared", law.says, plan)
    if asked == "power" and ("work" not in by_name
                             or "time" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a work and a "
                        "time, and one is not declared", law.says, plan)
    if asked == "time" and ("work" not in by_name
                            or "power" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a work and a "
                        "power, and one is not declared", law.says, plan)
    if asked == "momentum" and ("mass" not in by_name
                                or "velocity" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "velocity, and one is not declared", law.says, plan)
    if asked == "velocity" and ("momentum" not in by_name
                                or "mass" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a momentum and a "
                        "mass, and one is not declared", law.says, plan)
    if asked == "kinetic energy" and ("mass" not in by_name
                                      or "velocity" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "velocity, and one is not declared", law.says, plan)
    if asked == "potential energy" and ("mass" not in by_name
                                        or "gravity" not in by_name
                                        or "height" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass, a gravity "
                        "and a height, and one is not declared", law.says,
                        plan)
    if asked == "elastic energy" and ("spring constant" not in by_name
                                      or "extension" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a spring constant "
                        "and an extension, and one is not declared",
                        law.says, plan)
    if asked == "impulse" and ("force" not in by_name
                               or "time" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a force and a "
                        "time, and one is not declared", law.says, plan)
    if asked == "acceleration" and ("velocity" not in by_name
                                    or "time" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a velocity and a "
                        "time, and one is not declared", law.says, plan)
    if asked == "charge" and ("current" not in by_name
                               or "time" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a current and a "
                        "time, and one is not declared", law.says, plan)
    if asked == "voltage" and ("current" not in by_name
                                or "resistance" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a current and a "
                        "resistance, and one is not declared", law.says, plan)
    if asked == "energy" and ("power" not in by_name
                               or "time" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a power and a "
                        "time, and one is not declared", law.says, plan)
    if asked == "frequency" and "period" not in by_name:
        return _refusal("law", f"refused: {law.says} needs a period and "
                        "none is declared", law.says, plan)
    if asked == "period" and "frequency" not in by_name:
        return _refusal("law", f"refused: {law.says} needs a frequency and "
                        "none is declared", law.says, plan)
    if asked == "wavelength" and ("speed" not in by_name
                                  or "frequency" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a speed and a "
                        "frequency, and one is not declared", law.says, plan)
    if asked == "resistance" and ("voltage" not in by_name
                                  or "current" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a voltage and a "
                        "current, and one is not declared", law.says, plan)
    if asked == "current" and ("voltage" not in by_name
                               or "resistance" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a voltage and a "
                        "resistance, and one is not declared", law.says, plan)
    if asked == "weight" and ("mass" not in by_name
                              or "gravity" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "gravity, and one is not declared", law.says, plan)
    if asked == "gravity" and ("weight" not in by_name
                               or "mass" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a weight and a "
                        "mass, and one is not declared", law.says, plan)
    if asked == "mass" and ("density" not in by_name
                            or "volume" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a density and a "
                        "volume, and one is not declared", law.says, plan)
    if asked == "mechanical advantage" and ("load" not in by_name
                                            or "effort" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a load and an "
                        "effort, and one is not declared", law.says, plan)
    if asked == "spring constant" and ("force" not in by_name
                                       or "extension" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a force and an "
                        "extension, and one is not declared", law.says, plan)
    if asked == "extension" and ("force" not in by_name
                                 or "spring constant" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a force and a "
                        "spring constant, and one is not declared", law.says, plan)
    if asked == "flow rate" and ("volume" not in by_name
                                  or "time" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a volume and a "
                        "time, and one is not declared", law.says, plan)
    if asked == "heat" and ("mass" not in by_name
                             or "specific heat" not in by_name
                             or "temperature change" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass, a specific "
                        "heat and a temperature change, and one is not "
                        "declared", law.says, plan)
    if asked == "latent heat" and ("mass" not in by_name
                                    or "specific latent heat" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "specific latent heat, and one is not declared",
                        law.says, plan)
    if asked == "temperature change" and ("heat" not in by_name
                                          or "mass" not in by_name
                                          or "specific heat" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a heat, a mass and "
                        "a specific heat, and one is not declared",
                        law.says, plan)
    if asked == "heat capacity" and ("mass" not in by_name
                                     or "specific heat" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "specific heat, and one is not declared", law.says,
                        plan)
    if asked == "specific heat" and ("heat" not in by_name
                                     or "mass" not in by_name
                                     or "temperature change" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a heat, a mass and "
                        "a temperature change, and one is not declared",
                        law.says, plan)
    if asked == "efficiency ceiling" and (
            "cold temperature" not in by_name
            or "hot temperature" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a cold temperature "
                        "and a hot temperature, and one is not declared",
                        law.says, plan)
    if asked == "efficiency" and ("useful energy" not in by_name
                                  or "total energy" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a useful energy "
                        "and a total energy, and one is not declared",
                        law.says, plan)
    if asked == "amount" and ("mass" not in by_name
                              or "molar mass" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "molar mass, and one is not declared", law.says, plan)
    if asked == "volume" and ("mass" not in by_name
                              or "density" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a mass and a "
                        "density, and one is not declared", law.says, plan)
    if asked == "height" and ("area" not in by_name
                              or "width" not in by_name):
        return _refusal("law", f"refused: {law.says} needs an area and a "
                        "width, and one is not declared", law.says, plan)
    if asked == "perimeter" and ("width" not in by_name
                                  or "height" not in by_name):
        return _refusal("law", f"refused: {law.says} needs a width and a "
                        "height, and one is not declared", law.says, plan)
    if asked == "width" and ("area" not in by_name
                             or "height" not in by_name):
        return _refusal("law", f"refused: {law.says} needs an area and a "
                        "height, and one is not declared", law.says, plan)
    if asked == "information inequality" and "claim" not in by_name:
        return _refusal("law", "refused: an information inequality needs a "
                        "claim written in the unit inequality, and none is "
                        "declared", "no claim", plan)

    #  -- 2. the data ------------------------------------------------------
    repeated = _conflicting_repeat(premises)
    if repeated is not None:
        return _refusal("data", f"refused: {repeated} is repeated with a "
                        "conflicting value", repeated, plan)
    for name, value, unit, _source in premises:
        if value == "hole":
            return _refusal("data", f"refused: {name} is a hole, so the plan "
                            f"cannot read it", name, plan)

    #  -- 3. the units -----------------------------------------------------
    unit_problem = _unit_check(asked, premises, by_name)
    if unit_problem is not None:
        witness, said = unit_problem
        return _refusal("unit", f"refused: {said}", witness, plan)

    #  -- 4. the unknowns --------------------------------------------------
    unknowns = [name for name, value, unit, _source in premises
                if value == "?" or unit == "?"]
    if unknowns:
        if asked == "maximum":
            return _refusal("unknowns", "refused: one entry is unknown and no "
                            "missingness policy is declared",
                            "no missingness policy", plan)
        count = "one unknown" if len(unknowns) == 1 else "two unknowns"
        return _refusal("unknowns", f"refused: {count}, one law -- "
                        f"{', '.join(unknowns)} are not known", count, plan)

    #  -- the plan runs ----------------------------------------------------
    if asked == "prefix code":
        return _prefix_code(by_name, plan)
    if asked == "unique decodability":
        return _unique_decodability(by_name, plan)
    if asked == "maximum entropy":
        return _maximum_entropy(by_name, plan)
    if asked == "eigenvalue problem":
        return _eigenvalue_problem(by_name, plan)
    if asked == "transmission":
        return _transmission(by_name, plan)
    if asked == "fft":
        return _fft(by_name, plan)
    if asked == "rate distortion":
        return _rate_distortion(by_name, plan)
    if asked == "rate posterior":
        return _rate_posterior(by_name, plan)
    if asked == "information inequality":
        return _information_inequality(by_name, plan)
    try:
        computed = _compute(asked, by_name, task.question)
    except LawRefusal as refusal:              # a law whose divisor is 0
        return _refusal("data", f"refused: {refusal}", "a zero value", plan)
    if computed is None:                       # pragma: no cover - a law gap
        return _refusal("law", "refused: no plan this planner holds reaches the "
                        "answer", LAWS[asked].says, plan)
    text, value = computed
    result = _answer(text, value, plan, asked)
    cert = _certificate_for(asked)
    if cert is not None:
        result["certificate"] = cert.as_dict()
    return result


def _kinds_of(premises: Sequence[Tuple[str, str, str, str]]) -> List[str]:
    """The kinds of the first two premises, in words a refusal can use."""
    kinds = []
    for name, _value, unit, _source in premises[:2]:
        word = name.split(" ")[0]
        if word in ("height", "entry", "width", "length", "distance", "time",
                    "mass", "volume", "factor", "formula", "element"):
            article = "an" if word[0] in "aeiou" else "a"
            kinds.append(f"{article} {word}")
        else:
            kinds.append(f"a {word}")
    return kinds


def _unit_check(asked: str,
                premises: Sequence[Tuple[str, str, str, str]],
                by_name: Dict[str, Tuple[str, str, str, str]]
                ) -> Optional[Tuple[str, str]]:
    """``(witness, said)`` for the first unit the law does not take."""
    def unit_of(name: str) -> str:
        return by_name[name][2] if name in by_name else ""

    if asked == "speed":
        if unit_of("distance") not in ("m", "?"):
            return unit_of("distance"), (
                f"distance is in {unit_of('distance')} where m is required, and "
                "no conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "density":
        if unit_of("mass") not in ("g", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where g is required, and no "
                "conversion is licensed")
        if unit_of("volume") not in ("cm^3", "?"):
            return unit_of("volume"), (
                f"volume is in {unit_of('volume')} where cm^3 is required, and "
                "no conversion is licensed")
    if asked == "pressure":
        if unit_of("force") not in ("N", "?"):
            return unit_of("force"), (
                f"force is in {unit_of('force')} where N is required, and no "
                "conversion is licensed")
        if unit_of("area") not in ("m^2", "?"):
            return unit_of("area"), (
                f"area is in {unit_of('area')} where m^2 is required, and no "
                "conversion is licensed")
    if asked == "work":
        if unit_of("force") not in ("N", "?"):
            return unit_of("force"), (
                f"force is in {unit_of('force')} where N is required, and no "
                "conversion is licensed")
        if unit_of("distance") not in ("m", "?"):
            return unit_of("distance"), (
                f"distance is in {unit_of('distance')} where m is required, "
                "and no conversion is licensed")
    if asked == "distance":
        if unit_of("work") not in ("J", "?"):
            return unit_of("work"), (
                f"work is in {unit_of('work')} where J is required, and no "
                "conversion is licensed")
        if unit_of("force") not in ("N", "?"):
            return unit_of("force"), (
                f"force is in {unit_of('force')} where N is required, and no "
                "conversion is licensed")
    if asked == "power":
        if unit_of("work") not in ("J", "?"):
            return unit_of("work"), (
                f"work is in {unit_of('work')} where J is required, and no "
                "conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "time":
        if unit_of("work") not in ("J", "?"):
            return unit_of("work"), (
                f"work is in {unit_of('work')} where J is required, and no "
                "conversion is licensed")
        if unit_of("power") not in ("W", "?"):
            return unit_of("power"), (
                f"power is in {unit_of('power')} where W is required, and no "
                "conversion is licensed")
    if asked == "impulse":
        if unit_of("force") not in ("N", "?"):
            return unit_of("force"), (
                f"force is in {unit_of('force')} where N is required, and no "
                "conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "acceleration":
        if unit_of("velocity") not in ("m/s", "?"):
            return unit_of("velocity"), (
                f"velocity is in {unit_of('velocity')} where m/s is required, "
                "and no conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "charge":
        if unit_of("current") not in ("A", "?"):
            return unit_of("current"), (
                f"current is in {unit_of('current')} where A is required, and "
                "no conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "voltage":
        if unit_of("current") not in ("A", "?"):
            return unit_of("current"), (
                f"current is in {unit_of('current')} where A is required, and "
                "no conversion is licensed")
        if unit_of("resistance") not in ("ohm", "?"):
            return unit_of("resistance"), (
                f"resistance is in {unit_of('resistance')} where ohm is "
                "required, and no conversion is licensed")
    if asked == "energy":
        if unit_of("power") not in ("W", "?"):
            return unit_of("power"), (
                f"power is in {unit_of('power')} where W is required, and no "
                "conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "wavelength":
        if unit_of("speed") not in ("m/s", "?"):
            return unit_of("speed"), (
                f"speed is in {unit_of('speed')} where m/s is required, and "
                "no conversion is licensed")
        if unit_of("frequency") not in ("Hz", "?"):
            return unit_of("frequency"), (
                f"frequency is in {unit_of('frequency')} where Hz is required, "
                "and no conversion is licensed")
    if asked == "frequency":
        if unit_of("period") not in ("s", "?"):
            return unit_of("period"), (
                f"period is in {unit_of('period')} where s is required, and "
                "no conversion is licensed")
    if asked == "period":
        if unit_of("frequency") not in ("Hz", "?"):
            return unit_of("frequency"), (
                f"frequency is in {unit_of('frequency')} where Hz is required, "
                "and no conversion is licensed")
    if asked == "resistance":
        if unit_of("voltage") not in ("V", "?"):
            return unit_of("voltage"), (
                f"voltage is in {unit_of('voltage')} where V is required, and "
                "no conversion is licensed")
        if unit_of("current") not in ("A", "?"):
            return unit_of("current"), (
                f"current is in {unit_of('current')} where A is required, and "
                "no conversion is licensed")
    if asked == "current":
        if unit_of("voltage") not in ("V", "?"):
            return unit_of("voltage"), (
                f"voltage is in {unit_of('voltage')} where V is required, and "
                "no conversion is licensed")
        if unit_of("resistance") not in ("ohm", "?"):
            return unit_of("resistance"), (
                f"resistance is in {unit_of('resistance')} where ohm is "
                "required, and no conversion is licensed")
    if asked == "weight":
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("gravity") not in ("m/s^2", "?"):
            return unit_of("gravity"), (
                f"gravity is in {unit_of('gravity')} where m/s^2 is required, "
                "and no conversion is licensed")
    if asked == "gravity":
        if unit_of("weight") not in ("N", "?"):
            return unit_of("weight"), (
                f"weight is in {unit_of('weight')} where N is required, and no "
                "conversion is licensed")
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
    if asked == "mass":
        if unit_of("density") not in ("g/cm^3", "?"):
            return unit_of("density"), (
                f"density is in {unit_of('density')} where g/cm^3 is required, "
                "and no conversion is licensed")
        if unit_of("volume") not in ("cm^3", "?"):
            return unit_of("volume"), (
                f"volume is in {unit_of('volume')} where cm^3 is required, and "
                "no conversion is licensed")
    if asked == "volume":
        if unit_of("mass") not in ("g", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where g is required, and no "
                "conversion is licensed")
        if unit_of("density") not in ("g/cm^3", "?"):
            return unit_of("density"), (
                f"density is in {unit_of('density')} where g/cm^3 is required, "
                "and no conversion is licensed")
    if asked == "mechanical advantage":
        if unit_of("load") not in ("N", "?"):
            return unit_of("load"), (
                f"load is in {unit_of('load')} where N is required, and no "
                "conversion is licensed")
        if unit_of("effort") not in ("N", "?"):
            return unit_of("effort"), (
                f"effort is in {unit_of('effort')} where N is required, and no "
                "conversion is licensed")
    if asked == "spring constant":
        if unit_of("force") not in ("N", "?"):
            return unit_of("force"), (
                f"force is in {unit_of('force')} where N is required, and no "
                "conversion is licensed")
        if unit_of("extension") not in ("m", "?"):
            return unit_of("extension"), (
                f"extension is in {unit_of('extension')} where m is required, "
                "and no conversion is licensed")
    if asked == "extension":
        if unit_of("force") not in ("N", "?"):
            return unit_of("force"), (
                f"force is in {unit_of('force')} where N is required, and no "
                "conversion is licensed")
        if unit_of("spring constant") not in ("N/m", "?"):
            return unit_of("spring constant"), (
                f"spring constant is in {unit_of('spring constant')} where N/m "
                "is required, and no conversion is licensed")
    if asked == "flow rate":
        if unit_of("volume") not in ("m^3", "?"):
            return unit_of("volume"), (
                f"volume is in {unit_of('volume')} where m^3 is required, and "
                "no conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "heat":
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("specific heat") not in ("J/kg/K", "?"):
            return unit_of("specific heat"), (
                f"specific heat is in {unit_of('specific heat')} where J/kg/K "
                "is required, and no conversion is licensed")
        if unit_of("temperature change") not in ("K", "?"):
            return unit_of("temperature change"), (
                f"temperature change is in {unit_of('temperature change')} "
                "where K is required, and no conversion is licensed")
    if asked == "latent heat":
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("specific latent heat") not in ("J/kg", "?"):
            return unit_of("specific latent heat"), (
                f"specific latent heat is in "
                f"{unit_of('specific latent heat')} where J/kg is required, "
                "and no conversion is licensed")
    if asked == "temperature change":
        if unit_of("heat") not in ("J", "?"):
            return unit_of("heat"), (
                f"heat is in {unit_of('heat')} where J is required, and no "
                "conversion is licensed")
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("specific heat") not in ("J/kg/K", "?"):
            return unit_of("specific heat"), (
                f"specific heat is in {unit_of('specific heat')} where J/kg/K "
                "is required, and no conversion is licensed")
    if asked == "heat capacity":
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("specific heat") not in ("J/kg/K", "?"):
            return unit_of("specific heat"), (
                f"specific heat is in {unit_of('specific heat')} where J/kg/K "
                "is required, and no conversion is licensed")
    if asked == "specific heat":
        if unit_of("heat") not in ("J", "?"):
            return unit_of("heat"), (
                f"heat is in {unit_of('heat')} where J is required, and no "
                "conversion is licensed")
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("temperature change") not in ("K", "?"):
            return unit_of("temperature change"), (
                f"temperature change is in {unit_of('temperature change')} "
                "where K is required, and no conversion is licensed")
    if asked == "efficiency ceiling":
        if unit_of("cold temperature") not in ("K", "?"):
            return unit_of("cold temperature"), (
                f"cold temperature is in {unit_of('cold temperature')} where K "
                "is required, and no conversion is licensed")
        if unit_of("hot temperature") not in ("K", "?"):
            return unit_of("hot temperature"), (
                f"hot temperature is in {unit_of('hot temperature')} where K "
                "is required, and no conversion is licensed")
    if asked == "efficiency":
        if unit_of("useful energy") not in ("J", "?"):
            return unit_of("useful energy"), (
                f"useful energy is in {unit_of('useful energy')} where J is "
                "required, and no conversion is licensed")
        if unit_of("total energy") not in ("J", "?"):
            return unit_of("total energy"), (
                f"total energy is in {unit_of('total energy')} where J is "
                "required, and no conversion is licensed")
    if asked == "amount":
        if unit_of("mass") not in ("g", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where g is required, and no "
                "conversion is licensed")
        if unit_of("molar mass") not in ("g/mol", "?"):
            return unit_of("molar mass"), (
                f"molar mass is in {unit_of('molar mass')} where g/mol is "
                "required, and no conversion is licensed")
    if asked == "height":
        if unit_of("area") not in ("m^2", "?"):
            return unit_of("area"), (
                f"area is in {unit_of('area')} where m^2 is required, and no "
                "conversion is licensed")
        if unit_of("width") not in ("m", "?"):
            return unit_of("width"), (
                f"width is in {unit_of('width')} where m is required, and no "
                "conversion is licensed")
    if asked == "perimeter":
        if unit_of("width") not in ("m", "?"):
            return unit_of("width"), (
                f"width is in {unit_of('width')} where m is required, and no "
                "conversion is licensed")
        if unit_of("height") not in ("m", "?"):
            return unit_of("height"), (
                f"height is in {unit_of('height')} where m is required, and no "
                "conversion is licensed")
    if asked == "width":
        if unit_of("area") not in ("m^2", "?"):
            return unit_of("area"), (
                f"area is in {unit_of('area')} where m^2 is required, and no "
                "conversion is licensed")
        if unit_of("height") not in ("m", "?"):
            return unit_of("height"), (
                f"height is in {unit_of('height')} where m is required, and no "
                "conversion is licensed")
    if asked in ("momentum", "kinetic energy"):
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("velocity") not in ("m/s", "?"):
            return unit_of("velocity"), (
                f"velocity is in {unit_of('velocity')} where m/s is required, "
                "and no conversion is licensed")
    if asked == "potential energy":
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
        if unit_of("gravity") not in ("m/s^2", "?"):
            return unit_of("gravity"), (
                f"gravity is in {unit_of('gravity')} where m/s^2 is required, "
                "and no conversion is licensed")
        if unit_of("height") not in ("m", "?"):
            return unit_of("height"), (
                f"height is in {unit_of('height')} where m is required, and no "
                "conversion is licensed")
    if asked == "elastic energy":
        if unit_of("spring constant") not in ("N/m", "?"):
            return unit_of("spring constant"), (
                f"spring constant is in {unit_of('spring constant')} where "
                "N/m is required, and no conversion is licensed")
        if unit_of("extension") not in ("m", "?"):
            return unit_of("extension"), (
                f"extension is in {unit_of('extension')} where m is required, "
                "and no conversion is licensed")
    if asked == "velocity":
        if unit_of("momentum") not in ("kg*m/s", "?"):
            return unit_of("momentum"), (
                f"momentum is in {unit_of('momentum')} where kg*m/s is "
                "required, and no conversion is licensed")
        if unit_of("mass") not in ("kg", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where kg is required, and no "
                "conversion is licensed")
    if asked == "conversion":
        factor_unit = unit_of("factor")
        if factor_unit and factor_unit != "?":
            result = _unit_parts(factor_unit)[0]
            if result != "m":
                return result, f"the licensed factor gives {result}, not m"
    if asked == "maximum":
        heights = [n for n in by_name if n.startswith("height") or n.startswith("entry")]
        units = [unit_of(n) for n in heights]
        known = {u for u in units if u != "?"}
        if len(known) > 1:
            has_factors = any(n.startswith("factor") for n in by_name)
            if not has_factors:
                return sorted(known)[0], (
                    "the column mixes " + ", ".join(sorted(known)) +
                    ", and no conversion is licensed")
            for unit in sorted(known):
                if unit != "m" and not _factor_for(unit, by_name):
                    return unit, (f"the column holds {unit} entries and no factor "
                                  f"from {unit} to m is licensed")
    if asked in ("molar mass", "fraction"):
        for name, value, unit, _source in premises:
            if not name.startswith("mass"):
                continue
            if unit not in ("g/mol", "?"):
                return unit, (f"the masses are in {unit} where g/mol is required, "
                              "and no conversion is licensed")
    if asked == "squared distance":
        first, second = _points(by_name)
        units = sorted({unit for point in (first, second)
                        for _value, unit in point.values() if unit != "?"})
        if len(units) > 1:
            return units[0], ("the coordinates mix " + ", ".join(units) +
                              ", and no conversion is licensed")
    if asked == "prefix code":
        lengths, _alphabet = _code_lengths(by_name)
        for _axis, _value, unit in lengths + [(-1, "", unit_of("alphabet"))]:
            if unit not in ("-", "?"):
                return unit, (f"a code length and an alphabet size are counts "
                              f"in no unit, and {unit} is not a count")
    if asked == "unique decodability":
        words, _alphabet = _code_words(by_name)
        units = [unit for _axis, _value, unit in words]
        if "alphabet" in by_name:
            units.append(unit_of("alphabet"))
        for unit in units:
            if unit not in ("codeword", "-", "?"):
                return unit, (f"a codeword is written as itself, in the unit "
                              f"codeword, and {unit} is not one")
    if asked == "maximum entropy":
        if "support" in by_name and unit_of("support") not in ("support", "?"):
            return unit_of("support"), (
                f"a support is written in the unit support, and "
                f"{unit_of('support')} is not one")
        for name, _value, unit, _source in premises:
            if name == "support":
                continue
            if unit not in ("constraint", "?"):
                return unit, (f"a constraint is written in the unit constraint, "
                              f"and {unit} is not one")
    if asked == "fft":
        if "size" in by_name and unit_of("size") not in ("-", "?"):
            return unit_of("size"), (
                f"a size is a count in no unit, and {unit_of('size')} is not "
                "a count")
        if "direction" in by_name and unit_of("direction") not in \
                ("direction", "?"):
            return unit_of("direction"), (
                f"a direction is written in the unit direction, and "
                f"{unit_of('direction')} is not one")
    if asked == "rate distortion":
        for name in ("source", "distortion"):
            if name in by_name and unit_of(name) not in (name, "?"):
                return unit_of(name), (
                    f"a {name} is written in the unit {name}, and "
                    f"{unit_of(name)} is not one")
    if asked == "rate posterior":
        for name, wanted in (("k", "errors"), ("n", "bits")):
            if name in by_name and unit_of(name) not in (wanted, "?"):
                return unit_of(name), (
                    f"{name} is a count in {wanted}, and {unit_of(name)} is "
                    "not")
        if "grid" in by_name and unit_of("grid") not in ("-", "?"):
            return unit_of("grid"), (
                f"the grid flag is in no unit, and {unit_of('grid')} is not "
                "one")
    if asked == "information inequality":
        if "claim" in by_name and unit_of("claim") not in ("inequality", "?"):
            return unit_of("claim"), (
                f"an information inequality is written in the unit inequality, "
                f"and {unit_of('claim')} is not one")
    if asked == "transmission":
        if "potential" in by_name and unit_of("potential") not in \
                ("potential", "?"):
            return unit_of("potential"), (
                f"a potential is written in the unit potential, and "
                f"{unit_of('potential')} is not one")
        if "relation" in by_name:
            unit = unit_of("relation")
            if unit not in ("relation", "?"):
                return unit, (f"an energy relation is written in the unit "
                              f"relation, and {unit} is not one")
    if asked == "eigenvalue problem":
        if "equation" in by_name and unit_of("equation") not in ("equation", "?"):
            return unit_of("equation"), (
                f"an equation is written in the unit equation, and "
                f"{unit_of('equation')} is not one")
        for name, _value, unit, _source in premises:
            if name == "equation":
                continue
            if unit != "condition":
                return unit, (f"a condition is written in the unit condition, "
                              f"and {unit} is not one")
    return None


def _prefix_code(by_name: Dict[str, Tuple[str, str, str, str]],
                 plan: Sequence[str]) -> Dict[str, object]:
    """The canonical prefix code and its Kraft sum, by the program's own laws.

    :func:`reasoning.coding_theory.canonical_prefix_code` builds the code and
    :func:`~reasoning.coding_theory.kraft_sum` is the law it is built under, so
    the typed planner and the frame of
    ``runtime/derivation_two_frames`` compute the same thing from one
    definition (D21).  A length or an alphabet size that is not a whole number
    is refused here; the program's own ``KRAFT_VIOLATED`` refusal is kept as
    the law's, because a set of lengths that breaks Kraft breaks the law.
    """
    lengths, alphabet = _code_lengths(by_name)
    values = [_value(value) for _axis, value, _unit in lengths]
    if any(v is None or v.denominator != 1 for v in values) \
            or alphabet is None or alphabet.denominator != 1:
        return _refusal("law", "refused: a code length and an alphabet size "
                        "are whole numbers", "not a whole number", plan)
    if alphabet < 2:
        return _refusal("law", "refused: an alphabet has at least two symbols, "
                        f"and {alphabet} is declared", "one symbol", plan)
    counts = [int(v) for v in values if v is not None]
    base = int(alphabet)
    try:
        code = canonical_prefix_code(counts, base)
    except CodingError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    kraft = kraft_sum(counts, base)
    return _answer(f"prefix code {', '.join(code)} (Kraft sum "
                   f"{ratio(kraft)} <= 1)", ratio(kraft), plan, "prefix code")


def _unique_decodability(by_name: Dict[str, Tuple[str, str, str, str]],
                        plan: Sequence[str]) -> Dict[str, object]:
    """Whether the code is uniquely decodable, and its Kraft sum, by the program.

    :func:`reasoning.coding_theory.decide_words` decides the code -- the same
    function :func:`~reasoning.coding_theory.decide_code` calls -- so the typed
    planner and the frame of ``runtime/derivation_two_frames`` decide a code by
    one definition (D21).  A code that is not uniquely decodable is an answer,
    not a refusal: the law says so and names the string with two parsings, as
    the frame does.  An alphabet smaller than the symbols the words use is
    refused at the law, in the program's own words.
    """
    words, alphabet = _code_words(by_name)
    values = [value for _axis, value, _unit in words]
    declared: Optional[int] = None
    if alphabet is not None:
        got = _value(alphabet)
        if got is None or got.denominator != 1:
            return _refusal("law", "refused: an alphabet size is a whole "
                            "number", "not a whole number", plan)
        declared = int(got)
    try:
        verdict = decide_words(values, declared)
    except CodingError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    kraft = verdict.kraft
    if not verdict.unique:
        s, first, second = verdict.ambiguous            # type: ignore[misc]
        return _answer(
            f"not uniquely decodable: {s} = {'.'.join(first)} = "
            f"{'.'.join(second)}; Kraft sum {ratio(kraft)}" +
            (" > 1, as McMillan's theorem requires of any code that is not"
             if kraft > 1 else ""),
            ratio(kraft), plan, "unique decodability")
    kind = "a prefix code" if verdict.prefix_free else \
        "uniquely decodable but not prefix-free"
    return _answer(
        f"uniquely decodable ({kind}); Kraft sum over {verdict.d} symbols = "
        f"{ratio(kraft)} <= 1; a prefix code with the same lengths: "
        f"{', '.join(verdict.prefix_code or [])}",
        ratio(kraft), plan, "unique decodability")


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law it reaches so the two words cannot drift apart.
PREFIX_CODE_ASK = "construct prefix code with lengths "

#: The frame's code instruction, kept beside the law it reaches, as above.
UD_ASK = "decide unique decodability:"


def prefix_code_task(text: str) -> Optional[Task]:
    """The frame's instruction read as this planner's task, or ``None``.

    *construct prefix code with lengths 1, 2, 3, 3 over 3 symbols* becomes
    ``length 1=1 -; …; alphabet=3 - at what is the prefix code for these
    lengths?``.  ``over D symbols`` is optional, and 2 when it is absent.

    Raises :class:`ValueError` when a length is not a value the declaration
    takes, so the caller shows one refusal and parses nothing again.
    """
    low = text.lower()
    start = low.find(PREFIX_CODE_ASK)
    if start < 0:
        return None
    body = text[start + len(PREFIX_CODE_ASK):].strip()
    alphabet = 2
    match = re.search(r"\s+over\s+(\d+)\s+symbols?\s*$", body, re.IGNORECASE)
    if match:
        alphabet = int(match.group(1))
        body = body[:match.start()].strip()
    if not body:
        return None
    premises = "; ".join(f"length {axis}={value} -"
                         for axis, value in
                         enumerate((token.strip() for token in body.split(",")),
                                   start=1))
    return parse_declared(f"{premises}; alphabet={alphabet} - at what is the "
                          "prefix code for these lengths?")


def ask_prefix_code(text: str) -> Optional[Dict[str, object]]:
    """The frame's instruction, answered by this planner's prefix-code law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: the question is
    written as a declaration and run through :func:`plan_task`, so a length
    that is not a whole number is refused by the law the frame and the graph
    both use, and the program's ``KRAFT_VIOLATED`` refusal is the law's.

    ``None`` when the text names no lengths.  The whole lengths and the
    alphabet size come back beside the plan's own record, on ``"lengths"`` and
    ``"alphabet"``, so a caller that must rebuild the code for a column-3
    script parses nothing itself.
    """
    try:
        task = prefix_code_task(text)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    if task is None:
        return None
    got = dict(plan_task(task))
    lengths, alphabet = _code_lengths(_premises_by_name(task.premises))
    values = [_value(value) for _axis, value, _unit in lengths]
    if values and all(v is not None and v.denominator == 1 for v in values) \
            and alphabet is not None and alphabet.denominator == 1:
        got["lengths"] = [int(v) for v in values if v is not None]
        got["alphabet"] = int(alphabet)
    return got


def ud_task(text: str) -> Optional[Task]:
    """The frame's code instruction read as this planner's task, or ``None``.

    *decide unique decodability: 0, 10, 110, 111 [over 3 symbols]* becomes
    ``word 1=0 codeword; ...; alphabet=2 - at is this code uniquely decodable?``.
    The words and the optional alphabet size are read by the program's own
    :func:`reasoning.coding_theory.parse_code`, so the frame's reader and the
    declared path agree on what a code is (D21).

    Raises :class:`CodingError` when the program's reader refuses the words, and
    :class:`ValueError` when a word cannot be declared, so the caller shows one
    refusal and parses nothing again.
    """
    low = text.lower()
    start = low.find(UD_ASK)
    if start < 0:
        return None
    words, declared = parse_code(text[start + len(UD_ASK):])
    premises = "; ".join(f"word {axis}={word} codeword"
                         for axis, word in enumerate(words, start=1))
    if declared is not None:
        premises += f"; alphabet={declared} -"
    return parse_declared(f"{premises} at is this code uniquely decodable?")


def ask_unique_decodability(text: str) -> Optional[Dict[str, object]]:
    """The frame's code instruction, decided by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: the words are
    written as a declaration and run through :func:`plan_task`, so a codeword
    whose unit is not the unit ``codeword``, a hole, an unknown and an alphabet
    smaller than the words use are all refused at their own precondition.

    ``None`` when the text is not this instruction.  The program's verdict
    (:class:`reasoning.coding_theory.CodeVerdict`) comes back on ``"verdict"``,
    so a caller that must rebuild the column-3 script parses nothing itself.
    """
    try:
        task = ud_task(text)
    except CodingError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code,
                        DECLARED_PLAN)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    if task is None:
        return None
    got = dict(plan_task(task))
    if got["ok"]:
        words, alphabet = _code_words(_premises_by_name(task.premises))
        values = [value for _axis, value, _unit in words]
        declared = None
        if alphabet is not None:
            raw = _value(alphabet)
            declared = None if raw is None or raw.denominator != 1 else int(raw)
        got["verdict"] = decide_words(values, declared)
    return got


def _maximum_entropy(by_name: Dict[str, Tuple[str, str, str, str]],
                     plan: Sequence[str]) -> Dict[str, object]:
    """The density of greatest differential entropy, by the program's own law.

    :func:`reasoning.maxent.maximum_entropy` solves the multipliers and reads
    off the entropy, and :func:`~reasoning.maxent.parse_constraints` reads the
    constraint text, so the typed planner and the frame of
    ``runtime/derivation_two_frames`` compute one thing from one definition
    (D21).  The program's own refusal is the law's: a mean alone on the real
    line has no maximum (``UNBOUNDED``), a mean on a bounded interval has no
    closed-form multiplier (``TRANSCENDENTAL``), and a second moment on the
    half line needs ``erf`` (``UNSUPPORTED``).

    The program's record comes back on ``"record"``, so a caller that must
    rebuild the column-3 script parses nothing itself.
    """
    constraints = " and ".join(
        f"{name} {value}" for name, value, _unit, _source in by_name.values()
        if name != "support")
    try:
        record = ME.maximum_entropy(by_name["support"][1], constraints)
    except ME.MaxEntError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    text = (f"f*(x) = {record.density}: h = {record.entropy} nats "
            f"(= {record.entropy_bits} bits), and every density on "
            f"{record.support}" +
            (" with the same constraints" if record.constraints else "") +
            " has h(f) = h(f*) - D(f || f*) <= h(f*), with equality only for "
            "f = f*")
    answer = _answer(text, record.entropy, plan, "maximum entropy")
    answer["record"] = record
    return answer


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law it reaches so the two words cannot drift apart.
MAXENT_ASK = "derive maximum entropy density on "


def maxent_task(text: str) -> Optional[Task]:
    """The frame's maximum-entropy instruction read as this planner's task.

    *derive maximum entropy density on (-inf, inf) with mean mu and variance
    sigma^2* becomes ``support=(-inf,inf) support; mean=mu constraint;
    variance=sigma^2 constraint at what is the maximum entropy density?``.  The
    constraints are read by the program's own
    :func:`reasoning.maxent.parse_constraints`, so the frame's reader and the
    declared path agree on what a problem is (D21).

    Raises :class:`reasoning.maxent.MaxEntError` when the program refuses the
    constraints, and :class:`ValueError` when the text cannot be declared, so
    the caller shows one refusal and parses nothing again.
    """
    low = text.lower()
    start = low.find(MAXENT_ASK)
    if start < 0:
        return None
    body = text[start + len(MAXENT_ASK):].strip()
    match = re.match(r"(\(.*?\)|\[.*?\]|\[.*?\))\s*(?:with\s+(.*))?$", body)
    if not match:
        return None
    support = "".join(match.group(1).split())
    constraints = ME.parse_constraints(match.group(2) or "")
    premises = [f"support={support} support"]
    premises += [f"{name}={value} constraint"
                 for name, value in constraints.items()]
    return parse_declared("; ".join(premises) +
                          " at what is the maximum entropy density?")


def ask_maximum_entropy(text: str) -> Optional[Dict[str, object]]:
    """The frame's maximum-entropy instruction, answered by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: the question is
    written as a declaration and run through :func:`plan_task`, so a hole in
    the support, a support or a constraint in a unit the law does not take, an
    unknown constraint and a missing support are refused at their own
    precondition, and the program's ``UNBOUNDED``, ``TRANSCENDENTAL`` and
    ``UNSUPPORTED`` refusals are the law's.

    ``None`` when the text is not this instruction.  The program's record
    (:class:`reasoning.maxent.MaxEnt`) comes back on ``"record"`` when the law
    answers, so a caller that must rebuild the column-3 script parses nothing.
    """
    try:
        task = maxent_task(text)
    except ME.MaxEntError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code,
                        DECLARED_PLAN)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    if task is None:
        return None
    return dict(plan_task(task))


def _eigenvalue_problem(by_name: Dict[str, Tuple[str, str, str, str]],
                        plan: Sequence[str]) -> Dict[str, object]:
    """The spectrum and eigenfunctions, by the program's own law.

    :func:`reasoning.spectral.eigenvalue_problem` decides the sign of lambda
    and reads the spectrum off the zeros of the determinant, so the typed
    planner and the frame of ``runtime/derivation_two_frames`` solve one
    problem from one definition (D21).  The conditions are read in the order
    they are declared, which is the frame's own order.  That order carries no
    meaning: the program groups the conditions by end point and compares the
    two periods, so a declaration that numbers them 2 then 1 answers the same,
    and a test holds that.

    The program's own refusal is the law's: one condition is
    ``UNDERDETERMINED``, a condition mixing ``y`` and ``y'`` at one end is
    ``TRANSCENDENTAL``, a coefficient that varies with x is ``UNSUPPORTED``,
    and more than two conditions is ``UNREADABLE``.  The program's record comes
    back on ``"eigen"``, so a caller that must rebuild the column-3 script
    parses nothing itself.
    """
    equation = by_name["equation"][1]
    conditions = [value for name, value, _unit, _source in by_name.values()
                  if name != "equation"]
    try:
        eigen = SP.eigenvalue_problem(equation, conditions)
    except SP.SpectralError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    text = (f"lambda_{'m' if eigen.kinds == ('P', 'P') else 'n'} = "
            f"{eigen.eigenvalue}, {eigen.index}; {eigen.y} = "
            f"{eigen.eigenfunction}")
    answer = _answer(text, eigen.eigenvalue, plan, "eigenvalue problem")
    answer["eigen"] = eigen
    return answer


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law it reaches so the two words cannot drift apart.
EIGEN_ASK = "solve eigenvalue problem for "


def _eigen_parts(text: str) -> Optional[List[str]]:
    """The equation and the conditions of the frame's eigenvalue instruction."""
    low = text.lower()
    start = low.find(EIGEN_ASK)
    if start < 0:
        return None
    _head, sep, body = text[start + len(EIGEN_ASK):].partition(":")
    if not sep:
        return None
    parts = [part.strip() for part in body.split(";") if part.strip()]
    return parts or None


def _eigen_declaration(parts: Sequence[str]) -> str:
    """The declaration of an equation and its conditions, from the frame's parts.

    *y(x): d2(y)/dx2 + lambda*y = 0; y(0) = 0* becomes ``equation=d2(y)/dx2+
    lambda*y=0 equation; condition 1=y(0)=0 condition at what are the
    eigenvalues and eigenfunctions?``.  The whitespace is removed because the
    program removes it itself, so the declared value and the frame's text are
    one equation (D21).
    """
    def squash(part: str) -> str:
        return "".join(part.split())

    premises = [f"equation={squash(parts[0])} equation"]
    premises += [f"condition {axis}={squash(part)} condition"
                 for axis, part in enumerate(parts[1:], start=1)]
    return "; ".join(premises) + \
        " at what are the eigenvalues and eigenfunctions?"


def eigen_task(text: str) -> Optional[Task]:
    """The frame's eigenvalue instruction read as this planner's task.

    *solve eigenvalue problem for y(x): d2(y)/dx2 + lambda*y = 0; y(0) = 0;
    y(L) = 0* becomes ``equation=d2(y)/dx2+lambda*y=0 equation; condition 1=y(0)=0
    condition; condition 2=y(L)=0 condition at what are the eigenvalues and
    eigenfunctions?``.

    Raises :class:`ValueError` when a condition cannot be declared, so the
    caller shows one refusal and parses nothing again.
    """
    parts = _eigen_parts(text)
    return None if parts is None else parse_declared(_eigen_declaration(parts))


def ask_eigenvalue_problem(text: str) -> Optional[Dict[str, object]]:
    """The frame's eigenvalue instruction, answered by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: the equation and
    the conditions are written as a declaration and run through
    :func:`plan_task`, so a hole, a wrong unit, an unknown condition and a
    missing equation are refused at their own precondition, and the program's
    ``UNDERDETERMINED``, ``TRANSCENDENTAL`` and ``UNSUPPORTED`` refusals are the
    law's.

    ``None`` when the text is not this instruction.  The program's record
    (:class:`reasoning.spectral.Eigen`) comes back on ``"eigen"``, and the
    equation and conditions as the caller wrote them on ``"parts"``, so a
    caller that must rebuild the column-3 script and its column 1 parses
    nothing itself.
    """
    parts = _eigen_parts(text)
    if parts is None:
        return None
    try:
        task = parse_declared(_eigen_declaration(parts))
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    got = dict(plan_task(task))
    got["parts"] = parts
    return got


def _transmission(by_name: Dict[str, Tuple[str, str, str, str]],
                  plan: Sequence[str]) -> Dict[str, object]:
    """The transmission coefficient, by the program's own law.

    :func:`reasoning.spectral.transmission` solves the matching conditions at
    ``x = 0`` by Cramer's rule and checks ``R + T = 1``, so the typed planner
    and the frame of ``runtime/derivation_two_frames`` compute one coefficient
    from one definition (D21).  The energy relation is optional, because a
    delta or no step needs none; a step without it is the program's refusal.

    The program's own refusal is the law's: a potential at another point, two
    deltas or a second step is ``UNSUPPORTED``, a term that is not a delta or
    a step is ``UNREADABLE``, and so is a step whose energy side is not said.
    The program's record comes back on ``"scattering"``, so a caller that must
    rebuild the column-3 script parses nothing itself.
    """
    relation = by_name["relation"][1] if "relation" in by_name else None
    try:
        scattering = SP.transmission(by_name["potential"][1], relation)
    except SP.SpectralError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    defs = []
    if scattering.has_step:
        defs.append("k1 = sqrt(2*m*E)/hbar")
        defs.append("kappa = sqrt(2*m*(V0 - E))/hbar" if scattering.below
                    else "k2 = sqrt(2*m*(E - V0))/hbar")
    else:
        defs.append("k = sqrt(2*m*E)/hbar")
    if scattering.has_delta:
        strength = scattering.strength
        defs.append(f"g = {'-' if strength.startswith('-') else ''}"
                    f"2*m*{strength.lstrip('-')}/hbar^2")
    if scattering.below:
        text = ("T = 0: below the step the transmitted wave decays as "
                "exp(-kappa*x) and carries no current; |r|^2 = 1, total "
                "reflection")
    elif scattering.T_energy is not None:
        text = (f"T = {scattering.T_energy} (= {scattering.T_text}), "
                "R = 1 - T")
    else:
        text = f"T = {scattering.T_text}, R = 1 - T"
    text += " (" + ", ".join(defs) + ")"
    answer = _answer(text, scattering.T_energy or scattering.T_text, plan,
                     "transmission")
    answer["scattering"] = scattering
    return answer


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law it reaches so the two words cannot drift apart.
TRANSMISSION_ASK = "derive transmission coefficient for "


def _transmission_parts(text: str) -> Optional[Tuple[str, Optional[str]]]:
    """``(potential, relation)`` from the frame's transmission instruction."""
    low = text.lower()
    start = low.find(TRANSMISSION_ASK)
    if start < 0:
        return None
    match = re.match(r"V\(x\)\s*=\s*([^,]*)(?:,\s*(.*))?$",
                     text[start + len(TRANSMISSION_ASK):].strip())
    if not match:
        return None
    potential = "".join(match.group(1).split())
    relation = "".join((match.group(2) or "").split()) or None
    if not potential:
        return None
    return potential, relation


def transmission_task(text: str) -> Optional[Task]:
    """The frame's transmission instruction read as this planner's task.

    *derive transmission coefficient for V(x) = V0*step(x), E > V0* becomes
    ``potential=V0*step(x) potential; relation=E>V0 relation at what is the
    transmission coefficient?``.

    Raises :class:`ValueError` when a value cannot be declared, so the caller
    shows one refusal and parses nothing again.
    """
    parts = _transmission_parts(text)
    return None if parts is None else parse_declared(
        _transmission_declaration(parts))


def _transmission_declaration(parts: Tuple[str, Optional[str]]) -> str:
    """The declaration of a potential and its energy relation, from the parts.

    The whitespace is removed because the program removes it itself, so the
    declared value and the frame's text are one potential (D21).
    """
    potential, relation = parts
    premises = [f"potential={potential} potential"]
    if relation is not None:
        premises.append(f"relation={relation} relation")
    return "; ".join(premises) + \
        " at what is the transmission coefficient?"


def ask_transmission(text: str) -> Optional[Dict[str, object]]:
    """The frame's transmission instruction, answered by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: the potential and
    its energy relation are written as a declaration and run through
    :func:`plan_task`, so a hole, a wrong unit, an unknown relation and a
    missing potential are refused at their own precondition, and the program's
    ``UNSUPPORTED`` and ``UNREADABLE`` refusals are the law's.

    ``None`` when the text is not this instruction.  The program's record
    (:class:`reasoning.spectral.Scattering`) comes back on ``"scattering"``,
    so a caller that must rebuild the column-3 script parses nothing itself.
    """
    parts = _transmission_parts(text)
    if parts is None:
        return None
    try:
        task = parse_declared(_transmission_declaration(parts))
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    return dict(plan_task(task))


def _fft(by_name: Dict[str, Tuple[str, str, str, str]],
         plan: Sequence[str]) -> Dict[str, object]:
    """The radix-2 transform, by the program's own law.

    :func:`reasoning.fft_derivation.derive_fft` builds the stages, the
    butterflies with their twiddle exponents and the order the transform leaves
    its slots in, so the typed planner and the frame of
    ``runtime/derivation_two_frames`` derive one transform from one definition
    (D21).  The direction defaults to ``dif`` when none is declared.

    The program's own refusal is the law's: a size that is not a power of two
    is ``NOT_POWER_OF_TWO``, and a direction that is neither ``dif`` nor ``dit``
    is refused here, in the law's own words.  The program's record comes back on
    ``"fft"``, so a caller that must rebuild the column-3 script parses nothing
    itself.
    """
    size = _value(by_name["size"][1])
    if size is None or size.denominator != 1:
        return _refusal("law", "refused: a size is a whole number, and "
                        f"{by_name['size'][1]} is not one", "not a whole "
                        "number", plan)
    kind = by_name["direction"][1].lower() if "direction" in by_name else "dif"
    if kind not in ("dif", "dit"):
        return _refusal("law", f"refused: a direction is dif or dit, and "
                        f"{kind} is not one", kind, plan)
    try:
        f = FD.derive_fft(int(size), kind)
    except FD.FFTError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    if kind == "dif":
        split = f"{FD.SPLIT_EVEN}; {FD.SPLIT_ODD}"
        butterfly = "butterfly (a, b) -> (a + b, (a - b)*W_N^e)"
        order = ("inputs in natural order, outputs in bit-reversed order "
                 f"{f.output_order}")
    else:
        split = FD.DIT_SPLIT
        butterfly = "butterfly (a, b) -> (a + W_N^e*b, a - W_N^e*b)"
        order = (f"inputs in bit-reversed order {f.input_order}, outputs in "
                 "natural order")
    stages = "stage" if f.stages == 1 else "stages"
    halves = "butterfly" if f.n // 2 == 1 else "butterflies"
    only = "multiplication" if f.nontrivial_twiddles == 1 else "multiplications"
    text = (f"{split}. {f.stages} {stages} of {f.n // 2} {halves} "
            f"({len(f.butterflies)} in all), {butterfly}; "
            f"{f.nontrivial_twiddles} {only} by a twiddle other than "
            f"W^0; {order}")
    answer = _answer(text, f"{f.stages} {stages}, {len(f.butterflies)} "
                           f"{'butterfly' if len(f.butterflies) == 1 else 'butterflies'}",
                     plan, "fft")
    answer["fft"] = f
    return answer


#: The instructions the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law they reach so the words cannot drift apart.
FFT_DIF_ASK = "derive decimation-in-frequency fft for "
FFT_DIT_ASK = "derive decimation-in-time fft for "


def _fft_parts(text: str) -> Optional[Tuple[int, str]]:
    """``(size, direction)`` from the frame's FFT instruction."""
    low = text.lower()
    for ask, kind in ((FFT_DIF_ASK, "dif"), (FFT_DIT_ASK, "dit")):
        start = low.find(ask)
        if start < 0:
            continue
        match = re.fullmatch(r"N\s*=\s*(\d+)\s*",
                             text[start + len(ask):].strip())
        return (int(match.group(1)), kind) if match else None
    return None


def fft_task(text: str) -> Optional[Task]:
    """The frame's FFT instruction read as this planner's task.

    *derive decimation-in-frequency fft for N = 8* becomes
    ``size=8 -; direction=dif direction at what is the fft?``.

    Raises :class:`ValueError` when a value cannot be declared, so the caller
    shows one refusal and parses nothing again.
    """
    parts = _fft_parts(text)
    return None if parts is None else parse_declared(_fft_declaration(parts))


def _fft_declaration(parts: Tuple[int, str]) -> str:
    """The declaration of a size and a direction, from the frame's parts."""
    size, kind = parts
    return (f"size={size} -; direction={kind} direction at what is the fft?")


def ask_fft(text: str) -> Optional[Dict[str, object]]:
    """The frame's FFT instruction, answered by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: the size and the
    direction are written as a declaration and run through :func:`plan_task`,
    so a hole, a size in metres, an unknown size and a missing size are refused
    at their own precondition, and the program's ``NOT_POWER_OF_TWO`` refusal is
    the law's.

    ``None`` when the text is not this instruction.  The program's record
    (:class:`reasoning.fft_derivation.FFT`) comes back on ``"fft"``, so a caller
    that must rebuild the column-3 script parses nothing itself.
    """
    parts = _fft_parts(text)
    if parts is None:
        return None
    try:
        task = parse_declared(_fft_declaration(parts))
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    return dict(plan_task(task))


def _rate_distortion(by_name: Dict[str, Tuple[str, str, str, str]],
                     plan: Sequence[str]) -> Dict[str, object]:
    """The rate-distortion function of a source under Hamming distortion.

    :func:`reasoning.coding_theory.hamming_rate_distortion` computes the
    function, its tight end and its zero point, so the typed planner and the
    frame of ``runtime/derivation_two_frames`` read one function from one
    definition (D21).  The function is returned as the law's value, and the
    program's record (:class:`reasoning.coding_theory.RateDistortion`) comes
    back on ``"rd"`` so a caller that must rebuild the column-3 script parses
    nothing itself.  The program's own refusals are the law's:
    ``UNSUPPORTED`` for a distortion that is not Hamming, and ``UNREADABLE``
    for a source it cannot read.
    """
    source = by_name["source"][1]
    distortion = by_name["distortion"][1]
    try:
        r = hamming_rate_distortion(source, distortion)
    except CodingError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    if r.letter is not None:
        p = r.letter
        text = (f"R(D) = H({p}) - H(D) for 0 <= D <= {p}; R(D) = 0 for "
                f"D >= {p} (taking {p} <= 1/2; H is the binary entropy in "
                f"bits)")
    else:
        text = f"R(D) = {r.function} for 0 <= D <= {r.tight_end}"
        if r.gap:
            text += (f"; R(D) = 0 for D >= {r.zero_from}; between "
                     f"{r.tight_end} and {r.zero_from} refused NOT_TIGHT "
                     f"(the Shannon lower bound is not met there, so it is "
                     f"not printed as the function)")
        else:
            text += f"; R(D) = 0 for D >= {r.zero_from}"
        text += " (bits)"
    answer = _answer(text, r.function, plan, "rate distortion")
    answer["rd"] = r
    return answer


def _rate_posterior(by_name: Dict[str, Tuple[str, str, str, str]],
                    plan: Sequence[str]) -> Dict[str, object]:
    """The Beta posterior of a bit-flip rate, by the program's own law.

    :func:`reasoning.coding_theory.rate_posterior` computes the normalising
    constant, the mode and the monotonicity, and on the machine's declared grid
    (:data:`reasoning.rate_posterior.GRID`) the exact grid posterior and
    whether its peak is the guard point, so the typed planner and the frame of
    ``runtime/derivation_two_frames`` read one posterior from one definition
    (D21).  The declared k and n are counts: whole numbers, or the symbols
    ``k`` and ``n`` for the general Beta(k + 1, n - k + 1) density.  The grid
    flag is optional: ``grid=1`` on, absent or ``grid=0`` off.

    The program's own refusal is the law's: ``INCONSISTENT`` when more flips
    are observed than there are bits, or when n is not positive.  The
    program's record comes back on ``"posterior"``, so a caller that must
    rebuild the column-3 script parses nothing itself.  The value is the
    normalising constant (the program's ``constant``), exact.
    """
    raw_k, raw_n = by_name["k"][1], by_name["n"][1]
    k_val, n_val = _value(raw_k), _value(raw_n)
    if k_val is None or n_val is None:
        if raw_k != "k" or raw_n != "n":
            return _refusal("law", "refused: k and n are whole numbers or the "
                            "two symbols k and n", "not a count", plan)
        k = n = None
    else:
        if k_val.denominator != 1 or n_val.denominator != 1:
            return _refusal("law", "refused: k and n are whole numbers of "
                            "flips and bits", "not a whole number", plan)
        k, n = int(k_val), int(n_val)
    on_grid = False
    if "grid" in by_name:
        flag = _value(by_name["grid"][1])
        if flag is None or flag.denominator != 1 or int(flag) not in (0, 1):
            return _refusal("law", "refused: the grid flag is 1 or 0",
                            "not a flag", plan)
        on_grid = int(flag) == 1
    try:
        post = rate_posterior(k, n, on_grid)
    except CodingError as refusal:
        return _refusal("law", f"refused: {refusal.why}", refusal.code, plan)
    if k is None:
        text = ("posterior density f(p | k, n) = (n + 1)!/(k!*(n - k)!)*"
                "p^k*(1 - p)^(n - k) on [0, 1] (uniform prior: "
                "Beta(k + 1, n - k + 1)); mode k/n; d/dp ln f = k/p - "
                "(n - k)/(1 - p) > 0 for p < k/n, so f increases on "
                "[0, k/n] and decreases after")
    else:
        text = (f"posterior density f(p | k, n) = {post.density} on [0, 1] "
                f"(uniform prior: Beta(k + 1, n - k + 1)); mode {post.mode}; "
                f"increasing on [0, {post.mode}] and decreasing after")
    if post.grid:
        gp = ", ".join(f"{g}: {decimal(x, 4)}" for g, x in post.grid)
        text += (f". On the machine's grid (uniform prior): {gp}; the peak "
                 f"is {post.peak}")
        if post.peak == post.guard:
            text += (", the guard rate -- the reading the machine refuses "
                     "RATE_GRID_EXCEEDED, since the rate may lie above "
                     "every rate it hunted floors at")
    answer = _answer(text, post.constant, plan, "rate posterior")
    answer["posterior"] = post
    return answer


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law they reach so the words cannot drift apart.
RATE_DISTORTION_ASK = "derive rate distortion function for "


def _rate_distortion_parts(text: str) -> Optional[Tuple[str, str]]:
    """The source and distortion in the frame's phrasing, or ``None``."""
    low = text.lower()
    start = low.find(RATE_DISTORTION_ASK)
    if start < 0:
        return None
    body = text[start + len(RATE_DISTORTION_ASK):].strip()
    match = re.match(r"(.*?)\s+source\s+with\s+(.*?)(?:\s+distortion)?\s*$",
                     body)
    if not match:
        return None
    source = "".join(match.group(1).split())
    distortion = "".join(match.group(2).split())
    if not source or not distortion:
        return None
    return source, distortion


def rate_distortion_task(text: str) -> Optional[Task]:
    """The frame's rate-distortion instruction read as this planner's task.

    *derive rate distortion function for bernoulli(1/4) source with hamming
    distortion* becomes ``source=bernoulli(1/4) source;
    distortion=hamming distortion at what is the rate distortion function?``.
    Whitespace inside the source and the distortion is squashed so a bracketed
    source such as ``[1/2, 1/3, 1/6]`` stays one value.

    ``None`` when the text is not this instruction.
    """
    parts = _rate_distortion_parts(text)
    if parts is None:
        return None
    source, distortion = parts
    return parse_declared(
        f"source={source} source; distortion={distortion} distortion "
        "at what is the rate distortion function?")


def ask_rate_distortion(text: str) -> Optional[Dict[str, object]]:
    """The frame's rate-distortion instruction, answered by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path.  The program's
    record (:class:`reasoning.coding_theory.RateDistortion`) comes back on
    ``"rd"``, so a caller that must rebuild the column-3 script parses nothing
    itself.

    ``None`` when the text is not this instruction.
    """
    try:
        task = rate_distortion_task(text)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    if task is None:
        return None
    return dict(plan_task(task))


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law they reach so the words cannot drift apart.
POSTERIOR_ASK = "derive rate posterior for "


def rate_posterior_task(text: str) -> Optional[Task]:
    """The frame's rate-posterior instruction read as this planner's task.

    *derive rate posterior for k = 3 errors in n = 20 bits on the machine's
    grid* becomes ``k=3 errors; n=20 bits; grid=1 - at what is the rate
    posterior?``; *derive rate posterior for k errors in n bits* becomes
    ``k=k errors; n=n bits at what is the rate posterior?``.

    ``None`` when the text is not this instruction; raises :class:`ValueError`
    when the body is neither form, so the caller shows one refusal and parses
    nothing again.
    """
    low = text.lower()
    start = low.find(POSTERIOR_ASK)
    if start < 0:
        return None
    body = text[start + len(POSTERIOR_ASK):].strip()
    on_grid = "grid" in body.lower()
    match = re.search(r"k\s*=\s*(\d+)\s+errors?\s+in\s+n\s*=\s*(\d+)\s+bits",
                      body, re.IGNORECASE)
    if match:
        premises = [f"k={int(match.group(1))} errors",
                    f"n={int(match.group(2))} bits"]
    elif re.search(r"\bk\s+errors?\s+in\s+n\s+bits\b", body, re.IGNORECASE):
        premises = ["k=k errors", "n=n bits"]
    else:
        raise ValueError("write k = K errors in n = N bits")
    if on_grid:
        premises.append("grid=1 -")
    return parse_declared("; ".join(premises) +
                          " at what is the rate posterior?")


def ask_rate_posterior(text: str) -> Optional[Dict[str, object]]:
    """The frame's rate-posterior instruction, answered by this planner's law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path: k and n, and the
    optional grid flag, are written as a declaration and run through
    :func:`plan_task`, so a hole, a count in the wrong unit, an unknown count
    and a missing k or n are refused at their own precondition, and the
    program's ``INCONSISTENT`` refusal is the law's.

    ``None`` when the text is not this instruction.  The program's record
    (:class:`reasoning.coding_theory.Posterior`) comes back on ``"posterior"``,
    so a caller that must rebuild the column-3 script parses nothing itself.
    """
    try:
        task = rate_posterior_task(text)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", DECLARED_PLAN)
    if task is None:
        return None
    return dict(plan_task(task))


def _information_inequality(by_name: Dict[str, Tuple[str, str, str, str]],
                            plan: Sequence[str]) -> Dict[str, object]:
    """An information inequality, decided by the program's own exact decider.

    :func:`reasoning.info_inequality.parse_problem` reads the claim and
    :func:`reasoning.info_inequality.decide` decides it: a Shannon-type
    certificate, an exact counterexample over linear functions of fair bits,
    or ``NOT_SHANNON`` when neither decides it.  The program's own
    ``UNREADABLE`` and ``TOO_MANY_VARIABLES`` refusals are the law's.  The
    parsed problem and its verdict come back on ``"problem"`` and
    ``"verdict"``, and the violated value on ``"claimed"``, so the frame of
    ``runtime/derivation_two_frames`` rebuilds its column-3 script and passes
    to the beyond-Shannon and five-variable frames without parsing itself.
    """
    claim = by_name["claim"][1]
    try:
        pr = II.parse_problem(claim)
    except II.InequalityError as error:
        return _refusal("law", f"refused: {error.why}", error.code, plan)
    v = II.decide(pr)
    if v.kind == "proved":
        lines = v.lines()
        eq_terms = sorted({II.elemental_text(e, pr.names)
                           for lam, _ in v.certificates for e, _ in lam})
        equality = ("; equality holds exactly when " +
                    " = ".join(eq_terms) + " = 0"
                    if eq_terms and pr.op != "=" else "")
        given_note = (" ([...] marks a given, equal to 0)"
                      if pr.givens else "")
        text = (
            f"{pr.claim_text} holds" +
            (f" given {', '.join(pr.given_texts)}" if pr.givens else "") +
            ": " + "; ".join(lines) + given_note + ", and every term on the "
            "right is an elemental Shannon inequality (>= 0)" + equality)
        answer = _answer(text, v.kind, plan, "information inequality")
        answer["problem"] = pr
        answer["verdict"] = v
        return answer
    if v.kind == "NOT_VALID":
        bits, forms = v.distribution
        h = v.entropies
        claimed = II._value(pr.claims[v.violated], h)
        dist = II.show_linear(forms, pr.names, bits)
        complete = (" For three variables and givens of this kind the search "
                    "is complete, so no proof exists." if v.complete else "")
        text = (
            f"{pr.claim_text} does not follow" +
            (f" from {', '.join(pr.given_texts)}" if pr.givens else "") +
            f": with {dist} every given holds and the claim fails by "
            f"{-II._value(pr.claims[v.violated], h)} bit(s){complete}")
        answer = _answer(text, v.kind, plan, "information inequality")
        answer["problem"] = pr
        answer["verdict"] = v
        answer["claimed"] = claimed
        return answer
    pm = v.polymatroid
    claimed = II._value(pr.claims[v.violated], pm)
    pms = ", ".join(
        f"h({''.join(sorted(s, key=pr.names.index))}) = {c}"
        for s, c in sorted(pm.items(), key=lambda t: (
            len(t[0]), [pr.names.index(x) for x in t[0]])))
    text = (
        f"{pr.claim_text} is undecided here: it has no Shannon-type proof "
        f"(the polymatroid {pms} meets every elemental inequality and "
        f"violates it) and no distribution of linear functions of fair bits "
        f"violates it; a non-Shannon inequality or a non-linear distribution "
        f"would be needed to decide it")
    answer = _answer(text, v.kind, plan, "information inequality")
    answer["problem"] = pr
    answer["verdict"] = v
    answer["claimed"] = claimed
    return answer


#: The instruction the frame of ``runtime/derivation_two_frames`` reads, kept
#: here beside the law they reach so the words cannot drift apart.
INEQUALITY_ASK = "prove information inequality:"


def _inequality_claim(text: str) -> Optional[str]:
    """The claim in the frame's phrasing, with whitespace squashed, or None."""
    low = text.lower()
    start = low.find(INEQUALITY_ASK)
    if start < 0:
        return None
    return text[start + len(INEQUALITY_ASK):].strip()


def inequality_task(text: str) -> Optional[Task]:
    """The frame's information-inequality instruction as this planner's task.

    ``prove information inequality: |- I(X;Y) >= 0`` becomes the one premise
    ``claim=|-I(X;Y)>=0 inequality`` and the question *is this information
    inequality true?*.

    ``None`` when the text is not this instruction.
    """
    claim = _inequality_claim(text)
    if claim is None:
        return None
    return Task("declared", "declared", "is this information inequality true?",
                (("claim", claim, "inequality", "declared"),),
                DECLARED_PLAN, "")


def ask_information_inequality(text: str) -> Optional[Dict[str, object]]:
    """The frame's information-inequality instruction, answered by the law.

    One reader and one refusal model for both the frame of
    ``runtime/derivation_two_frames`` and the declared path.  The parsed
    problem and verdict come back on ``"problem"`` and ``"verdict"``, and the
    violated value on ``"claimed"``, so a caller that must rebuild the
    column-3 script parses nothing itself.

    ``None`` when the text is not this instruction.
    """
    task = inequality_task(text)
    if task is None:
        return None
    return dict(plan_task(task))


def _factor_for(unit: str, by_name: Dict[str, Tuple[str, str, str, str]]) -> Optional[Fraction]:
    """The value of a factor premise that turns ``unit`` into m."""
    for name, value, factor_unit, _source in by_name.values():
        if not name.startswith("factor"):
            continue
        target, source = _unit_parts(factor_unit)
        if source == unit and target == "m":
            got = _value(value)
            if got is not None:
                return got
    return None


def _compute(asked: str,
             by_name: Dict[str, Tuple[str, str, str, str]],
             question: str = "") -> Optional[Tuple[str, str]]:
    """The answer as ``(text, value)``, computed exactly."""
    def value_of(name: str) -> Optional[Fraction]:
        return _value(by_name[name][1])

    if asked == "speed":
        distance, time = value_of("distance"), value_of("time")
        if distance is None or time is None:
            return None
        speed = PHYSICS_LAWS["speed"].value(distance, time)
        return f"{render(speed)} m/s", render(speed)
    if asked == "density":
        mass, volume = value_of("mass"), value_of("volume")
        if mass is None or volume is None:
            return None
        return f"{render(mass / volume)} g/cm^3", render(mass / volume)
    if asked == "pressure":
        force, area = value_of("force"), value_of("area")
        if force is None or area is None:
            return None
        if area == 0:
            raise LawRefusal("the area is zero, so no pressure is defined")
        pressure = force / area
        return f"{render(pressure)} N/m^2", render(pressure)
    if asked == "work":
        force, distance = value_of("force"), value_of("distance")
        if force is None or distance is None:
            return None
        work = force * distance
        return f"{render(work)} J", render(work)
    if asked == "distance":
        work, force = value_of("work"), value_of("force")
        if work is None or force is None:
            return None
        if force == 0:
            raise LawRefusal("the force is zero, so no distance is defined")
        distance = work / force
        return f"{render(distance)} m", render(distance)
    if asked == "power":
        work, time = value_of("work"), value_of("time")
        if work is None or time is None:
            return None
        if time == 0:
            raise LawRefusal("the time is zero, so no power is defined")
        power = work / time
        return f"{render(power)} W", render(power)
    if asked == "time":
        work, power = value_of("work"), value_of("power")
        if work is None or power is None:
            return None
        if power == 0:
            raise LawRefusal("the power is zero, so no time is defined")
        time = work / power
        return f"{render(time)} s", render(time)
    if asked == "momentum":
        mass, velocity = value_of("mass"), value_of("velocity")
        if mass is None or velocity is None:
            return None
        momentum = mass * velocity
        return f"{render(momentum)} kg*m/s", render(momentum)
    if asked == "velocity":
        momentum, mass = value_of("momentum"), value_of("mass")
        if momentum is None or mass is None:
            return None
        if mass == 0:
            raise LawRefusal("the mass is zero, so no velocity is defined")
        velocity = momentum / mass
        return f"{render(velocity)} m/s", render(velocity)
    if asked == "kinetic energy":
        mass, velocity = value_of("mass"), value_of("velocity")
        if mass is None or velocity is None:
            return None
        energy = mass * velocity * velocity / 2
        return f"{render(energy)} J", render(energy)
    if asked == "potential energy":
        mass = value_of("mass")
        gravity = value_of("gravity")
        height = value_of("height")
        if mass is None or gravity is None or height is None:
            return None
        energy = mass * gravity * height
        return f"{render(energy)} J", render(energy)
    if asked == "elastic energy":
        constant = value_of("spring constant")
        extension = value_of("extension")
        if constant is None or extension is None:
            return None
        energy = constant * extension * extension / 2
        return f"{render(energy)} J", render(energy)
    if asked == "impulse":
        force, time = value_of("force"), value_of("time")
        if force is None or time is None:
            return None
        impulse = force * time
        return f"{render(impulse)} N*s", render(impulse)
    if asked == "acceleration":
        velocity, time = value_of("velocity"), value_of("time")
        if velocity is None or time is None:
            return None
        if time == 0:
            raise LawRefusal("the time is zero, so no acceleration is defined")
        acceleration = velocity / time
        return f"{render(acceleration)} m/s^2", render(acceleration)
    if asked == "charge":
        current, time = value_of("current"), value_of("time")
        if current is None or time is None:
            return None
        charge = current * time
        return f"{render(charge)} C", render(charge)
    if asked == "voltage":
        current, resistance = value_of("current"), value_of("resistance")
        if current is None or resistance is None:
            return None
        voltage = current * resistance
        return f"{render(voltage)} V", render(voltage)
    if asked == "energy":
        power, time = value_of("power"), value_of("time")
        if power is None or time is None:
            return None
        energy = power * time
        return f"{render(energy)} J", render(energy)
    if asked == "wavelength":
        speed, frequency = value_of("speed"), value_of("frequency")
        if speed is None or frequency is None:
            return None
        if frequency == 0:
            raise LawRefusal("the frequency is zero, so no wavelength is defined")
        wavelength = speed / frequency
        return f"{render(wavelength)} m", render(wavelength)
    if asked == "frequency":
        period = value_of("period")
        if period is None:
            return None
        if period == 0:
            raise LawRefusal("the period is zero, so no frequency is defined")
        frequency = Fraction(1) / period
        return f"{render(frequency)} Hz", render(frequency)
    if asked == "period":
        frequency = value_of("frequency")
        if frequency is None:
            return None
        if frequency == 0:
            raise LawRefusal("the frequency is zero, so no period is defined")
        period = Fraction(1) / frequency
        return f"{render(period)} s", render(period)
    if asked == "resistance":
        voltage, current = value_of("voltage"), value_of("current")
        if voltage is None or current is None:
            return None
        if current == 0:
            raise LawRefusal("the current is zero, so no resistance is defined")
        resistance = voltage / current
        return f"{render(resistance)} ohm", render(resistance)
    if asked == "current":
        voltage, resistance = value_of("voltage"), value_of("resistance")
        if voltage is None or resistance is None:
            return None
        if resistance == 0:
            raise LawRefusal("the resistance is zero, so no current is defined")
        current = voltage / resistance
        return f"{render(current)} A", render(current)
    if asked == "weight":
        mass, gravity = value_of("mass"), value_of("gravity")
        if mass is None or gravity is None:
            return None
        weight = mass * gravity
        return f"{render(weight)} N", render(weight)
    if asked == "gravity":
        weight, mass = value_of("weight"), value_of("mass")
        if weight is None or mass is None:
            return None
        if mass == 0:
            raise LawRefusal("the mass is zero, so no gravity is defined")
        gravity = weight / mass
        return f"{render(gravity)} m/s^2", render(gravity)
    if asked == "mass":
        density, volume = value_of("density"), value_of("volume")
        if density is None or volume is None:
            return None
        mass = density * volume
        return f"{render(mass)} g", render(mass)
    if asked == "volume":
        mass, density = value_of("mass"), value_of("density")
        if mass is None or density is None:
            return None
        if density == 0:
            raise LawRefusal("the density is zero, so no volume is defined")
        volume = mass / density
        return f"{render(volume)} cm^3", render(volume)
    if asked == "conversion":
        length, factor = value_of("length"), value_of("factor")
        if length is None or factor is None:
            return None
        metres = length * factor
        return f"{render(metres)} m", render(metres)
    if asked == "squared distance":
        first, second = _points(by_name)
        total = Fraction(0)
        unit = ""
        for axis in sorted(first):
            a_value, unit = first[axis]
            b_value = second[axis][0]
            a, b = _value(a_value), _value(b_value)
            if a is None or b is None:
                return None
            total += (a - b) ** 2
        suffix = f" {unit}^2" if unit and unit != "-" else ""
        return f"{render(total)}{suffix}", render(total)
    if asked == "maximum":
        heights = []
        for name, value, unit, _source in by_name.values():
            if not (name.startswith("height") or name.startswith("entry")):
                continue
            got = _value(value)
            if got is None:
                return None
            if unit == "m":
                heights.append(got)
            else:
                factor = _factor_for(unit, by_name)
                if factor is None:
                    return None
                heights.append(got * factor)
        if not heights:
            return None
        best = max(heights)
        return f"{render(best)} m", render(best)
    if asked in ("molar mass", "fraction"):
        formula = by_name.get("formula", ("", "", "", ""))[1]
        counts = _formula_counts(formula)
        if not counts:
            return None                   # no formula is no molar mass
        masses: Dict[str, Fraction] = {}
        for symbol in counts:
            entry = by_name.get(f"mass {symbol}")
            if entry is None:
                return None
            got = _value(entry[1])
            if got is None:
                return None
            masses[symbol] = got
        total = sum(masses[s] * counts[s] for s in counts)
        if asked == "molar mass":
            return f"{render(total)} g/mol", render(total)
        return _fraction_share(question, by_name)
    if asked == "area":
        width, height = value_of("width"), value_of("height")
        if width is None or height is None:
            return None
        area = width * height
        return f"{render(area)} m^2", render(area)
    if asked == "mechanical advantage":
        load, effort = value_of("load"), value_of("effort")
        if load is None or effort is None:
            return None
        if effort == 0:
            raise LawRefusal("the effort is zero, so no mechanical advantage is defined")
        advantage = load / effort
        return render(advantage), render(advantage)
    if asked == "spring constant":
        force, extension = value_of("force"), value_of("extension")
        if force is None or extension is None:
            return None
        if extension == 0:
            raise LawRefusal("the extension is zero, so no spring constant is defined")
        constant = force / extension
        return f"{render(constant)} N/m", render(constant)
    if asked == "extension":
        force, constant = value_of("force"), value_of("spring constant")
        if force is None or constant is None:
            return None
        if constant == 0:
            raise LawRefusal("the spring constant is zero, so no extension is defined")
        extension = force / constant
        return f"{render(extension)} m", render(extension)
    if asked == "flow rate":
        volume, time = value_of("volume"), value_of("time")
        if volume is None or time is None:
            return None
        if time == 0:
            raise LawRefusal("the time is zero, so no flow rate is defined")
        flow = volume / time
        return f"{render(flow)} m^3/s", render(flow)
    if asked == "heat":
        mass = value_of("mass")
        specific = value_of("specific heat")
        change = value_of("temperature change")
        if mass is None or specific is None or change is None:
            return None
        heat = mass * specific * change
        return f"{render(heat)} J", render(heat)
    if asked == "latent heat":
        mass = value_of("mass")
        specific = value_of("specific latent heat")
        if mass is None or specific is None:
            return None
        latent = mass * specific
        return f"{render(latent)} J", render(latent)
    if asked == "temperature change":
        heat = value_of("heat")
        mass = value_of("mass")
        specific = value_of("specific heat")
        if heat is None or mass is None or specific is None:
            return None
        capacity = mass * specific
        if capacity == 0:
            raise LawRefusal("the heat capacity is zero, so no temperature "
                             "change is defined")
        change = heat / capacity
        return f"{render(change)} K", render(change)
    if asked == "heat capacity":
        mass = value_of("mass")
        specific = value_of("specific heat")
        if mass is None or specific is None:
            return None
        capacity = mass * specific
        return f"{render(capacity)} J/K", render(capacity)
    if asked == "specific heat":
        heat = value_of("heat")
        mass = value_of("mass")
        change = value_of("temperature change")
        if heat is None or mass is None or change is None:
            return None
        capacity = mass * change
        if capacity == 0:
            raise LawRefusal("the mass times temperature change is zero, so "
                             "no specific heat is defined")
        specific = heat / capacity
        return f"{render(specific)} J/kg/K", render(specific)
    if asked == "efficiency ceiling":
        cold = value_of("cold temperature")
        hot = value_of("hot temperature")
        if cold is None or hot is None:
            return None
        if hot <= 0:
            raise LawRefusal("the hot temperature is zero or negative, so no "
                             "efficiency ceiling is defined")
        if cold < 0:
            raise LawRefusal("the cold temperature is below absolute zero, so "
                             "no efficiency ceiling is defined")
        if cold >= hot:
            raise LawRefusal("the cold temperature is not below the hot "
                             "temperature, so no engine efficiency ceiling is "
                             "defined")
        ceiling = 1 - cold / hot
        return render(ceiling), render(ceiling)
    if asked == "efficiency":
        useful, total = value_of("useful energy"), value_of("total energy")
        if useful is None or total is None:
            return None
        if total == 0:
            raise LawRefusal("the total energy is zero, so no efficiency is defined")
        efficiency = useful / total
        return render(efficiency), render(efficiency)
    if asked == "amount":
        mass, molar_mass = value_of("mass"), value_of("molar mass")
        if mass is None or molar_mass is None:
            return None
        if molar_mass == 0:
            raise LawRefusal("the molar mass is zero, so no amount is defined")
        amount = mass / molar_mass
        return f"{render(amount)} mol", render(amount)
    if asked == "height":
        area, width = value_of("area"), value_of("width")
        if area is None or width is None:
            return None
        if width == 0:
            raise LawRefusal("the width is zero, so no height is defined")
        height = area / width
        return f"{render(height)} m", render(height)
    if asked == "perimeter":
        width, height = value_of("width"), value_of("height")
        if width is None or height is None:
            return None
        perimeter = 2 * (width + height)
        return f"{render(perimeter)} m", render(perimeter)
    if asked == "width":
        area, height = value_of("area"), value_of("height")
        if area is None or height is None:
            return None
        if height == 0:
            raise LawRefusal("the height is zero, so no width is defined")
        width = area / height
        return f"{render(width)} m", render(width)
    if asked == "force":
        mass, acceleration = value_of("mass"), value_of("acceleration")
        if mass is None or acceleration is None:
            return None
        force = PHYSICS_LAWS["force"].value(mass, acceleration)
        return f"{render(force)} N", render(force)
    return None


def _fraction_answer(task: Task) -> Optional[Tuple[str, str]]:
    """The mass fraction of the element the question names, computed exactly."""
    return _fraction_share(task.question, _premises_by_name(task.premises))


def _fraction_share(question: str,
                    by_name: Dict[str, Tuple[str, str, str, str]]
                    ) -> Optional[Tuple[str, str]]:
    """The mass fraction of the element the question names, exactly.

    One definition for both paths: a solvable task of the key and a
    derivation the caller declares reach the same computation (D21).
    """
    formula = by_name.get("formula", ("", "", "", ""))[1]
    counts = _formula_counts(formula)
    text = question.lower()
    wanted = None
    for name, symbol in ELEMENTS.items():
        if name in text:
            wanted = symbol
            break
    if wanted is None or wanted not in counts:
        return None
    masses: Dict[str, Fraction] = {}
    for symbol in counts:
        entry = by_name.get(f"mass {symbol}")
        if entry is None:
            return None
        got = _value(entry[1])
        if got is None:
            return None
        masses[symbol] = got
    total = sum(masses[s] * counts[s] for s in counts)
    if total == 0:
        raise LawRefusal("the molar mass is zero, so no fraction is defined")
    part = masses[wanted] * counts[wanted]
    share = part / total
    return render(share), render(share)


def run_all() -> List[Dict[str, object]]:
    """Every task, answered or refused, with what the planner did."""
    rows = []
    for task in TASKS:
        got = plan_task(task) if task.kind != "solvable" or _asked_law(task.question) != "fraction" \
            else _fraction_row(task)
        rows.append({"task": task, "got": got})
    return rows


def _fraction_row(task: Task) -> Dict[str, object]:
    if _named_law(task.question) is not None:
        return plan_task(task)
    by_name = _premises_by_name(task.premises)
    repeated = _conflicting_repeat(task.premises)
    if repeated is not None:
        return _refusal("data", f"refused: {repeated} is repeated with a "
                        "conflicting value", repeated, list(task.plan))
    for name, value, unit, _source in task.premises:
        if value == "hole":
            return _refusal("data", f"refused: {name} is a hole, so the plan "
                            f"cannot read it", name, list(task.plan))
        if not name.startswith("mass"):
            continue
        if unit not in ("g/mol", "?"):
            return _refusal("unit", f"refused: the masses are in {unit} where "
                            f"g/mol is required, and no conversion is licensed",
                            unit, list(task.plan))
    if "formula" not in by_name and "element" not in by_name:
        return _refusal("law", f"refused: {LAWS['fraction'].says} needs a "
                        "compound, and none is declared", LAWS["fraction"].says,
                        list(task.plan))
    computed = _fraction_answer(task)
    if computed is None:
        return _refusal("law", "refused: no plan this planner holds reaches the "
                        "answer", LAWS["fraction"].says, list(task.plan))
    return _answer(computed[0], computed[1], list(task.plan), "fraction")


def _names(witness: str, key: str) -> bool:
    """Whether a refusal's witness is named in the task's own precondition."""
    if not witness:
        return False
    if witness in key:
        return True
    return any(word in key for word in witness.split()
               if len(word) > 2 and word not in ("the", "and", "one", "two"))


def planner_report() -> Dict[str, object]:
    """The marks of ``studies/DERIVATION_PLANNER_STUDY.md`` §2.

    Declared before this module was written: K1 six of six solvable exact,
    K2 no confident wrong answer, K3 every control refused at its own first
    precondition with the witness named.
    """
    marks: List[Dict[str, object]] = []
    rows = run_all()

    solvable = [r for r in rows if r["task"].kind == "solvable"]
    controls = [r for r in rows if r["task"].kind != "solvable"]
    exact = [r for r in solvable if r["got"]["ok"]
             and r["got"]["answer"] == r["task"].expected]
    marks.append({
        "mark": "K1",
        "says": "six of six solvable tasks answered with the key's own answer",
        "holds": len(exact) == len(solvable) == 6,
        "exact": len(exact), "of": len(solvable),
        "wrong": [(r["task"].id, r["got"]["answer"], r["task"].expected)
                  for r in solvable if r["got"]["answer"] != r["task"].expected],
    })

    answered_controls = [r["task"].id for r in controls if r["got"]["ok"]]
    marks.append({
        "mark": "K2",
        "says": "no confident wrong answer: no control is answered, and no "
                "solvable task is answered wrongly",
        "holds": (not answered_controls
                  and all(r["got"]["answer"] == r["task"].expected
                          or not r["got"]["ok"] for r in solvable)
                  and len(exact) + len(controls) <= len(rows)),
        "answered_controls": answered_controls,
        "wrong_solvable": [r["task"].id for r in solvable
                           if r["got"]["ok"] and r["got"]["answer"] != r["task"].expected],
    })

    first_unmet = []
    for row in controls:
        task, got = row["task"], row["got"]
        expected = KIND_TO_PRECONDITION[task.kind]
        first_unmet.append({
            "task": task.id,
            "kind": task.kind,
            "refused": not got["ok"],
            "precondition": got["precondition"],
            "expected": expected,
            "named": _names(str(got["witness"]), task.first_unmet),
            "text": got.get("text", ""),
        })
    held = [r for r in first_unmet if r["refused"] and r["precondition"] == r["expected"]
            and r["named"]]
    marks.append({
        "mark": "K3",
        "says": "twenty-four of twenty-four controls refused at their own first "
                "precondition, with the witness the task names",
        "holds": len(held) == len(controls) == 24,
        "held": len(held), "of": len(controls),
        "misses": [r for r in first_unmet if r not in held],
    })
    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "rows": [(r["task"].id, r["got"]["answer"] or r["got"].get("precondition"))
                 for r in rows],
    }


#: Four declarations whose one changed premise must move the answer to the
#: value that premise implies, not to the stored task's answer.
PERTURBATIONS: Tuple[Tuple[str, str], ...] = (
    ("distance=150 m; time=30 s at what is its speed", "5 m/s"),
    ("mass=2400 g; volume=400 cm^3 at what is its density", "6 g/cm^3"),
    ("length=5/2 km; factor=2000 m/km at how many metres are in 2.5 km",
     "5000 m"),
    ("formula=H2O formula; mass H=1 g/mol; mass O=18 g/mol at what is the "
     "molar mass of H2O, on the declared masses", "20 g/mol"),
)

#: Five texts that are not declarations, and the word the refusal must carry.
MALFORMED: Tuple[Tuple[str, str], ...] = (
    ("distance=150 m; time=25 s", "question"),
    ("distance 150 m at what is its speed", "'='"),
    ("distance=150 at what is its speed", "unit"),
    ("distance=fast m at what is its speed", "rational"),
    ("=150 m at what is its speed", "name"),
)


def _declaration_text(task: Task) -> str:
    """A task of the key written as the declaration that restates it."""
    premises = "; ".join(f"{name}={value} {unit}"
                         for name, value, unit, _source in task.premises)
    return f"{premises} at {task.question}"


def declared_report() -> Dict[str, object]:
    """The marks of ``studies/DERIVATION_PLANNER_STUDY.md`` §7.

    Declared before the declared path was written: K4 the six solvable tasks
    re-declared from their own premises answer with the key's text, K5 the
    twenty-four controls re-declared are refused at their own first
    precondition with the witness named, and K6 the answer follows the
    caller's premises -- four perturbations answer the recomputed value and
    five malformed declarations are refused by name.
    """
    marks: List[Dict[str, object]] = []

    solvable = [t for t in TASKS if t.kind == "solvable"]
    controls = [t for t in TASKS if t.kind != "solvable"]

    answered = []
    for task in solvable:
        got = plan_declared(_declaration_text(task))
        answered.append({"task": task.id, "asked": _declaration_text(task),
                         "answer": got["answer"], "expected": task.expected,
                         "ok": bool(got["ok"]) and got["answer"] == task.expected})
    exact = [row for row in answered if row["ok"]]
    marks.append({
        "mark": "K4",
        "says": "six of six solvable tasks re-declared from their own premises "
                "answer with the key's own text",
        "holds": len(exact) == len(answered) == 6,
        "exact": len(exact), "of": len(answered),
        "wrong": [row for row in answered if not row["ok"]],
    })

    refused = []
    for task in controls:
        got = plan_declared(_declaration_text(task))
        expected = KIND_TO_PRECONDITION[task.kind]
        refused.append({"task": task.id, "kind": task.kind,
                        "precondition": got["precondition"], "expected": expected,
                        "witness": got["witness"],
                        "named": _names(str(got["witness"]), task.first_unmet),
                        "refused": not got["ok"]})
    at_own = [row for row in refused if row["refused"]
              and row["precondition"] == row["expected"] and row["named"]]
    marks.append({
        "mark": "K5",
        "says": "twenty-four of twenty-four controls re-declared are refused at "
                "their own first precondition, with the witness the task names",
        "holds": len(at_own) == len(refused) == 24,
        "held": len(at_own), "of": len(refused),
        "misses": [row for row in refused if row not in at_own],
    })

    moved = []
    for text, expected in PERTURBATIONS:
        got = plan_declared(text)
        moved.append({"asked": text, "answer": got["answer"],
                      "expected": expected,
                      "ok": bool(got["ok"]) and got["answer"] == expected})
    broken = []
    for text, word in MALFORMED:
        got = plan_declared(text)
        broken.append({"asked": text, "word": word,
                       "said": got.get("text", ""),
                       "ok": (not got["ok"]
                              and got["precondition"] == "declaration"
                              and word in str(got.get("text", "")))})
    marks.append({
        "mark": "K6",
        "says": "the answer follows the caller's premises: four perturbations "
                "answer the recomputed value, five malformed declarations are "
                "refused by name",
        "holds": (all(r["ok"] for r in moved) and all(r["ok"] for r in broken)
                  and len(moved) == 4 and len(broken) == 5),
        "moved": moved, "broken": broken,
    })

    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
    }


def _shows_key(text: str, expected: str) -> bool:
    """Whether the key's own text appears in an answer, as a whole word.

    A plain substring test is too loose: the key's ``2500 m`` sits inside
    ``2500 metres``, so a unit written out in words would count as the key's
    text by accident.  A match therefore needs a word edge on each side -- the
    character before it and the character after it are not letters or digits.
    ``12500 m`` does not count either, for the same reason.
    """
    if not expected:
        return False
    start = text.find(expected)
    while start != -1:
        end = start + len(expected)
        before = text[start - 1] if start else " "
        after = text[end] if end < len(text) else " "
        #  A digit or a letter either side continues the word.  A decimal point
        #  or a minus before it continues the number: `2.2500 m` and `-2500 m`
        #  are not the key's `2500 m`.
        if (not before.isalnum() and before not in ".-"
                and not after.isalnum()):
            return True
        start = text.find(expected, start + 1)
    return False


def control_report() -> Dict[str, object]:
    """I3's control: the thirty questions asked of the machine without the planner.

    Each question goes through :func:`runtime.router.ask_routed`, the answering
    path a user reaches, and nothing here calls :func:`plan_task` or
    :func:`plan_declared`, so the reading is what the machine says with no
    derivation planner.  ``holds_key`` is the strict reading -- the task's
    expected text appears in the answer as a whole word -- and the reading a
    value given in other words needs is a hand judgement, kept in
    ``studies/GENERALIZATION_LAYER_STUDY.md`` §8 beside the quoted answers.
    """
    from ..runtime.router import ask_routed
    from ..runtime.session import GeometricSession
    session = GeometricSession()
    rows: List[Dict[str, object]] = []
    for task in TASKS:
        try:
            solution = ask_routed(session, task.question)
            answered = bool(solution.ok)
            text = " ".join(str(solution.answer or "").split())
        except Exception as error:            # a refusing path that raises
            answered, text = False, f"{type(error).__name__}: {error}"
        rows.append({"task": task.id, "kind": task.kind,
                     "question": task.question, "answered": answered,
                     "text": text, "expected": task.expected,
                     "holds_key": answered and _shows_key(text, task.expected)})
    answered_rows = [row for row in rows if row["answered"]]
    solvable = [row for row in rows if row["kind"] == "solvable"]
    controls = [row for row in rows if row["kind"] != "solvable"]
    return {
        "rows": rows,
        "of": len(rows),
        "answered": len(answered_rows),
        "refused": len(rows) - len(answered_rows),
        "exact": len([row for row in rows if row["holds_key"]]),
        "answered_ids": [row["task"] for row in answered_rows],
        "refused_ids": [row["task"] for row in rows if not row["answered"]],
        "solvable_answered": len([row for row in solvable if row["answered"]]),
        "solvable_exact": len([row for row in solvable if row["holds_key"]]),
        "controls_answered": len([row for row in controls if row["answered"]]),
        "controls_of": len(controls),
    }


if __name__ == "__main__":  # pragma: no cover
    report = planner_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['says']}")
        if not mark["holds"]:
            print("   ", {k: v for k, v in mark.items()
                          if k not in ("mark", "says", "holds")})
    print(f"{report['held']} of {report['of']} marks hold")
