"""``glm_universal.reasoning.derive_rule`` -- the rule that makes a `derive` a
`derive`: a fresh interpreter re-derives it, and every claim matches.

*Created 14 December 2026 (Phase 271, step 2 of `studies/GLM_PATCH_REVIEW.md`,
directive D24).

*Last altered 22 December 2026 (Phase 455, DERIVED_COUNT_SIXTEEN_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 5, area 6 and velocity 4 (120 W), the radix-2 FFT of size 4096 (24576
butterflies), the W3 capacitor energy at capacitance 14 and voltage 1/2 (7/4 J),
and the Rule 30 centre column's first 52 cells (28 black cells, share 7/13) --
each re-derived in a fresh interpreter; the rule reads 87 of 87.*

*Last altered 22 December 2026 (Phase 454, DERIVED_COUNT_FIFTEEN_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 8, area 5 and velocity 2 (80 W), the radix-2 FFT of size 2048 (11264
butterflies), the W3 capacitor energy at capacitance 12 and voltage 1/4 (3/8 J),
and the Rule 30 centre column's first 48 cells (26 black cells, share 13/24) --
each re-derived in a fresh interpreter; the rule reads 83 of 83.*

*Last altered 22 December 2026 (Phase 453, DERIVED_COUNT_FOURTEEN_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 9, area 4 and velocity 3 (108 W), the radix-2 FFT of size 1024 (5120
butterflies), the W3 capacitor energy at capacitance 10 and voltage 1/5 (1/5 J),
and the Rule 30 centre column's first 44 cells (25 black cells, share 25/44) --
each re-derived in a fresh interpreter; the rule reads 79 of 79.*

*Last altered 22 December 2026 (Phase 452, DERIVED_COUNT_THIRTEEN_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 7, area 2 and velocity 6 (84 W), the radix-2 FFT of size 512 (2304
butterflies), the W3 capacitor energy at capacitance 9 and voltage 2/3 (2 J),
and the Rule 30 centre column's first 28 cells (15 black cells, share 15/28) --
each re-derived in a fresh interpreter; the rule reads 75 of 75.*

*Last altered 22 December 2026 (Phase 451, DERIVED_COUNT_TWELVE_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 9, area 4 and velocity 3 (108 W), the radix-2 FFT of size 256 (1024
butterflies), the W3 capacitor energy at capacitance 8 and voltage 3/4 (9/4 J),
and the Rule 30 centre column's first 40 cells (23 black cells, share 23/40) --
each re-derived in a fresh interpreter; the rule reads 71 of 71.*

*Last altered 22 December 2026 (Phase 450, DERIVED_COUNT_ELEVEN_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 4, area 3 and velocity 7 (84 W), the radix-2 FFT of size 128 (448
butterflies), the W3 capacitor energy at capacitance 6 and voltage 2/3 (4/3 J),
and the Rule 30 centre column's first 30 cells (17 black cells, share 17/30) --
each re-derived in a fresh interpreter; the rule reads 67 of 67.*

*Last altered 22 December 2026 (Phase 449, DERIVED_COUNT_TEN_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 6, area 2 and velocity 5 (60 W), the radix-2 FFT of size 64 (192
butterflies), the W3 capacitor energy at capacitance 4 and voltage 1/2 (1/2 J),
and the Rule 30 centre column's first 24 cells (13 black cells, share 13/24) --
each re-derived in a fresh interpreter; the rule reads 63 of 63.*

*Last altered 22 December 2026 (Phase 448, DERIVED_COUNT_NINE_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 4, area 3 and velocity 2 (24 W), the radix-2 FFT of size 32 (80
butterflies), the W3 capacitor energy at capacitance 2 and voltage 3 (9 J), and
the Rule 30 centre column's first 32 cells (share 9/16) -- each re-derived in a
fresh interpreter; the rule reads 59 of 59.*

*Last altered 22 December 2026 (Phase 447, DERIVED_COUNT_EIGHT_STUDY: four more
records from the derivation census engines -- the stepwise cross-wheel power at
pressure 5, area 2 and velocity 3 (30 W), the radix-2 FFT of size 16 (32
butterflies), the W3 capacitor energy at capacitance 1/2 and voltage 4 (4 J), and
the Rule 30 centre column's first 64 cells (35 black cells, share 35/64) -- each
re-derived in a fresh interpreter from its declared premises alone).*

*Last altered 22 December 2026 (Phase 446, DERIVED_COUNT_SEVEN_STUDY: two
records for the two derivation census engines the ledger still omits -- wheel
derivability's W1 Ohm wheel derived formula `power = current^2 * resistance` at
current 2 A and resistance 5 ohm (20 W), and the hypothesis engine's refutation of
`n^2 + n + 41` being prime for every n at its least counterexample n = 40
(1681 = 41^2 not prime) -- each re-derived in a fresh interpreter from its
declared premises alone).*

*Last altered 22 December 2026 (Phase 445, DERIVED_COUNT_SIX_STUDY:
seventeen records for the remaining exact computed answers of the Task 3 classes --
three temperature conversions (32, 77, 100), three compound-feet totals
(10000/127 and 9000/127 inches, 30 inches), three measured comparisons (difference
0, 2667/1250 m and 603504/125 m), three medians (7, 5, 3), three rational square
roots (3, 12, 5) and two isotope atomic masses (oxygen-16 and uranium-235) -- each
re-derived in a fresh interpreter from its declared premises alone).*

*Last altered 22 December 2026 (Phase 444, DERIVED_COUNT_FIVE_STUDY:
six records for exact computed answers of the Task 3 classes -- 100 C in Fahrenheit
212, 3 metres in total inches 15000/127, 3 pounds in kilograms
136077711/100000000, median of 2, 4, 6, 8 is 5, rational square root of 9/16 is
3/4, and the carbon-14 atomic mass 652196866358/46574705121 u -- each re-derived
in a fresh interpreter from its declared premises alone).*

*Last altered 21 December 2026 (Phase 443, DERIVED_COUNT_FOUR_STUDY:
two records for the remaining computed probe answers -- the prefix code with lengths
1, 2, 3, 3 has Kraft sum 1, and energy at 1/4 is more abstract than water at 1/1 on
the declared 0 = abstract scale by the exact difference 3/4 -- each re-derived in a
fresh interpreter from its declared premises alone).*

*Last altered 21 December 2026 (Phase 442, DERIVED_COUNT_THREE_STUDY:
three records for the live math answers the question path already returns -- 2 + 2 = 4,
gcd(12, 18) = 6, and 91 is not prime because its least divisor is 7 (91 = 7 x 13) --
each re-derived in a fresh interpreter from its declared premises alone).*

*Last altered 21 December 2026 (Phase 439, DERIVED_COUNT_TWO_STUDY:
four records for the symbolic school answers the question path already returns -- like
terms at x = 1 (3), the sum of a quadratic's roots (5), a derivative at x = 1
(15) and an indefinite integral at x = 1 with C = 0 (2) -- each re-derived in a
fresh interpreter from its declared coefficients alone).*

*Last altered 21 December 2026 (Phase 438, DERIVED_COUNT_STUDY:
six records for derivations the question path already answers with a `derive`
plan -- the molar mass of water, a definite integral, a sine limit, a
projectile's height, a photon's energy and a length in feet -- each re-derived
in a fresh interpreter from its declared premises alone).*

*Last altered 15 December 2026 (Phase 295: two records for
already-measured results of the dynamics templates and the layer-escalation
instrument -- the gradient-descent multiplier at eta = 2/5 and a = 3, -1/5,
and the squared Griess distance of energy from torque, 3/8, each worked out
again in a fresh interpreter from its declared premises alone).*

*Last altered 15 December 2026 (Phase 288: a record for the rate
posterior law the typed planner gained on 15 December 2026 -- its normalising
constant after 3 flips in 20 bits, 23940, worked out again in a fresh
interpreter from the declared k and n alone).*

*Last altered 14 December 2026 (Phase 285: five records for the
laws the typed planner gained this day -- the periodic eigenvalue, the step with
a delta's transmission, the radix-2 butterfly count, the uniform maximum-entropy
density and a code's Kraft sum -- each value worked out again in a fresh
interpreter from its declared premises alone).*

*Last altered 14 December 2026 (Phase 272: a record may also claim a **refusal**
-- that one precondition fails first, and no value is available; :func:`tally`
counts the three verdicts, and :mod:`reasoning.derive_tasks` puts the planner's
own thirty tasks under the rule).*

What it is
----------
A **derivation record** holds five things: an id, the claim in words, the exact
value claimed, the command that produced it, and a short re-derivation script
that works the value out again from declared premises with plain Python
integers and ``Fraction`` only.  The script runs in a **fresh interpreter**, in
a temporary directory, with no ``PYTHONPATH`` and so no import of this package:
it cannot see the answer it is checking, only the premises.

:func:`verify` runs that script and compares the two values.  A record counts
as ``derived`` only when the re-derivation matches to the last digit.  A
record whose re-derivation differs, whose script fails, or that carries no
script at all is ``refused``, with the reason named.  :func:`count` returns the
two numbers, derived and total, and nothing else is counted.

A record with no value may claim a **refusal** instead: that a named
precondition fails first, so the premises give no value.  Its script prints
``{"value": null, "precondition": "<name>"}``, and the record is ``held`` only
when the fresh interpreter names the same precondition.  A held refusal is not
a ``derive`` and never enters the ledger; it is counted so a round can say how
many of its controls the rule could check.

What it is not
--------------
Not a census of engines.  The dashboard prints how many derivation engines are
in the tree; this module counts how many results have been independently
re-derived, and the second number is the one that may enter the ledger.  It is
also not a proof: a re-derivation in plain Python checks the arithmetic and the
premises, not the law the arithmetic rests on.

Exact throughout (D7): integers, ``Fraction`` and decimal strings, never a
float.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import constants as C
from .device_budget import thermal_voltage
from .exact_forms import decimal

__all__ = [
    "DECLARED", "Derivation", "Result", "RuleError", "verify", "ledger",
    "summarise", "tally", "count", "report", "check",
]

#: The seconds a re-derivation may take before it is refused as too slow.
TIMEOUT = 30


class RuleError(ValueError):
    """A record, a script or a value is refused, with the reason."""


@dataclass(frozen=True)
class Derivation:
    """One claimed derivation and the means to check it."""

    id: str
    claim: str
    value: Optional[Fraction]
    premises: Mapping[str, str]
    produced_by: str
    rederive: str = ""
    #: The precondition a refusal claim names; empty for a value claim.
    refuses: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            raise RuleError("a derivation needs an id")
        if self.refuses:
            if self.value is not None:
                raise RuleError(f"derivation {self.id!r} claims a refusal and a "
                                f"value, and it can claim only one")
        elif not isinstance(self.value, Fraction):
            raise RuleError(f"derivation {self.id!r}: the value must be an "
                            f"exact Fraction, not {self.value!r}")
        if not self.produced_by:
            raise RuleError(f"derivation {self.id!r} does not say what produced it")


@dataclass(frozen=True)
class Result:
    """What one check found."""

    id: str
    status: str
    value: Optional[Fraction]
    rederived: Optional[Fraction]
    detail: str
    #: The precondition a held refusal named; empty for a value claim.
    precondition: str = ""

    @property
    def counts(self) -> bool:
        return self.status == "derived"

    def as_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "status": self.status,
                "value": (None if self.value is None else
                          f"{self.value.numerator}/{self.value.denominator}"),
                "value_text": (None if self.value is None else
                               decimal(self.value, 15)),
                "rederived": (None if self.rederived is None else
                              f"{self.rederived.numerator}/"
                              f"{self.rederived.denominator}"),
                "precondition": self.precondition,
                "counts": self.counts, "detail": self.detail}


#: The re-derivation protocol: JSON premises on stdin, one JSON value on stdout,
#: plain integers and ``Fraction`` only, and no import of this package.
_PREAMBLE = (
    "import json, sys\n"
    "from fractions import Fraction\n"
    "p = json.load(sys.stdin)\n"
)


def _script(body: str) -> str:
    """A re-derivation script: the preamble, the body, and the value printed."""
    return (_PREAMBLE + body + "\n"
            + "print(json.dumps({'value': f'{value.numerator}/"
              "{value.denominator}'}))\n")


def _refusal_script(body: str) -> str:
    """A refusal script: the preamble, the body, and the precondition printed.

    The body sets ``precondition``; the script prints no value at all, so a
    refusal record cannot pass for a value record by accident.
    """
    return (_PREAMBLE + body + "\n"
            + "print(json.dumps({'value': None, "
              "'precondition': precondition}))\n")


#: The declared derivations.  Each value is one this tree already produced, and
#: `produced_by` names the command that produced it; each premise is the
#: declared number, passed to the fresh interpreter as text.
DECLARED: Tuple[Derivation, ...] = (
    Derivation(
        id="stepwise-power-36",
        claim=("given voltage 12 V and resistance 4 ohm, the power is 36 W, by "
               "composing the unasked current 3 A through P = V I"),
        value=Fraction(36),
        premises={"V": "12", "R": "4"},
        produced_by='GLM.py -q "given voltage = 12 and resistance = 4, what is '
                    'the power?"',
        rederive=_script(
            "V = Fraction(p['V'])\n"
            "R = Fraction(p['R'])\n"
            "value = V * V / R")),
    Derivation(
        id="thermal-voltage-300",
        claim=("the thermal voltage at 300 K is k_B T / q, from the SI "
               "constants exactly"),
        value=thermal_voltage(Fraction(300)),
        premises={"k_B": "1.380649e-23", "T": "300", "q": "1.602176634e-19"},
        produced_by="tools device-budget (mark AA1 of CENT_WHEELS §10)",
        rederive=_script(
            "value = Fraction(p['k_B']) * Fraction(p['T']) / Fraction(p['q'])")),
    Derivation(
        id="fb-trace-resistance",
        claim=("the fb net's 22.9 mm trace at 0.25 mm by 0.035 mm copper is "
               "687/15625000 ohm, by R = rho L / (w t)"),
        value=Fraction(687, 15_625_000),
        premises={"rho": f"{C.COPPER_RESISTIVITY.numerator}/"
                         f"{C.COPPER_RESISTIVITY.denominator}",
                  "L": "229/10", "w": "1/4",
                  "t": f"{C.COPPER_THICKNESS_MM.numerator}/"
                       f"{C.COPPER_THICKNESS_MM.denominator}"},
        produced_by="tools fabrication-plan (mark PC5 of CENT_WHEELS §14)",
        rederive=_script(
            "rho = Fraction(p['rho'])\n"
            "length = Fraction(p['L'])\n"
            "width = Fraction(p['w'])\n"
            "thickness = Fraction(p['t'])\n"
            "value = rho * length / (width * thickness)")),
    #  The five laws the typed planner gained on 14 December 2026.  Each value
    #  is the law's formula at the declared numbers, worked out again from the
    #  premises alone; the first two and last two are formula evaluations, and
    #  the FFT's butterfly count is the number the program reported.
    Derivation(
        id="ring-eigenvalue-m3",
        claim=("on a ring of circumference 2*pi the periodic law k*L = 2*pi*m "
               "gives k = m on one turn, so the third eigenvalue is 9"),
        value=Fraction(9),
        premises={"m": "3", "turns": "1"},
        produced_by=("plan declared equation=d2(y)/dx2+lambda*y=0 equation; "
                     "condition 1=y(0)=y(2*pi) condition; "
                     "condition 2=d(y)/dx(0)=d(y)/dx(2*pi) condition"),
        rederive=_script(
            "m = Fraction(p['m'])\n"
            "turns = Fraction(p['turns'])\n"
            "k = m / turns\n"
            "value = k * k")),
    Derivation(
        id="step-delta-transmission-8-13",
        claim=("a step with a delta has T = 4*k1*k2/((k1 + k2)^2 + g^2) with "
               "g = 2*m*alpha/hbar^2, which is 8/13 at k1 = 1, k2 = 2, g = 2"),
        value=Fraction(8, 13),
        premises={"k1": "1", "k2": "2", "g": "2"},
        produced_by=("plan declared potential=V0*step(x)+alpha*delta(x) "
                     "potential; relation=E>V0 relation"),
        rederive=_script(
            "k1 = Fraction(p['k1'])\n"
            "k2 = Fraction(p['k2'])\n"
            "g = Fraction(p['g'])\n"
            "value = 4 * k1 * k2 / ((k1 + k2) ** 2 + g ** 2)")),
    Derivation(
        id="fft-8-butterflies",
        claim=("the radix-2 transform of size 8 has (N/2)*log2(N) = 12 "
               "butterflies"),
        value=Fraction(12),
        premises={"N": "8"},
        produced_by=("plan declared size=8 -; direction=dif direction "
                     "at what is the fft?"),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction((n // 2) * bits)")),
    Derivation(
        id="uniform-density-1-5",
        claim=("the law's density of greatest differential entropy on [a, b] "
               "is 1/(b - a), which is 1/4 on [1, 5]; the entropy itself, "
               "ln(b - a), is not rational"),
        value=Fraction(1, 4),
        premises={"a": "1", "b": "5"},
        produced_by=("plan declared support=[a,b] support at what is the "
                     "maximum entropy density?"),
        rederive=_script(
            "a = Fraction(p['a'])\n"
            "b = Fraction(p['b'])\n"
            "value = 1 / (b - a)")),
    Derivation(
        id="ud-kraft-0-01-011",
        claim=("the code 0, 01, 011 has Kraft sum 1/2 + 1/4 + 1/8 = 7/8"),
        value=Fraction(7, 8),
        premises={"words": "0,01,011", "d": "2"},
        produced_by=("plan declared word 1=0 codeword; word 2=01 codeword; "
                     "word 3=011 codeword at is this code uniquely "
                     "decodable?"),
        rederive=_script(
            "words = [w for w in p['words'].split(',') if w]\n"
            "d = int(p['d'])\n"
            "value = sum((Fraction(1, d ** len(w)) for w in words), "
            "Fraction(0))")),
    #  The rate posterior law the typed planner gained on 15 December 2026
    #  (Phase 287).  The value is the law's own normalising constant at the
    #  declared counts, worked out again from the premises alone.
    Derivation(
        id="rate-posterior-3-20",
        claim=("the posterior of the bit-flip rate after 3 flips in 20 bits "
               "under a uniform prior has normalising constant "
               "(n + 1)!/(k!*(n - k)!) = 23940"),
        value=Fraction(23940),
        premises={"k": "3", "n": "20"},
        produced_by=("plan declared k=3 errors; n=20 bits at what is the "
                     "rate posterior?"),
        rederive=_script(
            "from math import factorial\n"
            "k = int(p['k'])\n"
            "n = int(p['n'])\n"
            "value = Fraction(factorial(n + 1), "
            "factorial(k) * factorial(n - k))")),
    #  Two already-measured results of the 15 December 2026 build now carry
    #  registered derivations (Phase 295, BUILD_ORDER.md #4): a dynamics
    #  template's multiplier and the layer-escalation instrument's squared
    #  distance for energy against torque.  Each value is worked out again in
    #  a fresh interpreter from the declared premises alone.
    Derivation(
        id="gd-multiplier-2-5-3",
        claim=("the gradient-descent template at eta = 2/5 and a = 3 has "
               "multiplier 1 - eta*a = -1/5, whose absolute value is less "
               "than 1, so its declared case gd-convergent is convergent"),
        value=Fraction(-1, 5),
        premises={"eta": "2/5", "a": "3"},
        produced_by=('GLM.py -q "is the gradient descent with eta = 0.4 and '
                     'a = 3 convergent, divergent or marginal?"'),
        rederive=_script(
            "eta = Fraction(p['eta'])\n"
            "a = Fraction(p['a'])\n"
            "multiplier = 1 - eta * a\n"
            "assert abs(multiplier) < 1, 'the verdict is not convergent'\n"
            "value = multiplier")),
    Derivation(
        id="layer-energy-torque-3-8",
        claim=("energy and torque differ in three coordinates by 1, -1 and "
               "-1, so their squared Griess distance is (1 + 1 + 1)/8 = 3/8 "
               "and the layer-escalation instrument separates them first at "
               "the substrate layer"),
        value=Fraction(3, 8),
        premises={"diffs": "1,-1,-1", "scale": "8"},
        produced_by="tool layer escalation energy torque",
        rederive=_script(
            "diffs = [Fraction(x) for x in p['diffs'].split(',')]\n"
            "scale = Fraction(p['scale'])\n"
            "value = sum(x * x for x in diffs) / scale")),
    #  Six derivations the question path already answers with a `derive` plan
    #  (Phase 438, DERIVED_COUNT_STUDY).  Each value is the live stack's own
    #  exact output, worked out again in a fresh interpreter from the declared
    #  premises alone.
    Derivation(
        id="molar-mass-water-3603-200",
        claim=("the molar mass of water is recomputed on read from the "
               "formula and the element register as 2*1.008 + 15.999 = "
               "3603/200 = 18.015"),
        value=Fraction(3603, 200),
        premises={"H": "1008/1000", "O": "15999/1000",
                  "h_count": "2", "o_count": "1"},
        produced_by='GLM.py -q "what is the molar mass of water?"',
        rederive=_script(
            "h = int(p['h_count'])\n"
            "o = int(p['o_count'])\n"
            "value = h * Fraction(p['H']) + o * Fraction(p['O'])")),
    Derivation(
        id="integral-3x2-2x-0-2",
        claim=("the definite integral of 3x^2 + 2x from 0 to 2 is "
               "F(2) - F(0) = 8 + 4 = 12"),
        value=Fraction(12),
        premises={"a": "3", "b": "2", "lower": "0", "upper": "2"},
        produced_by=('GLM.py -q "evaluate the definite integral: the integral '
                     'from 0 to 2 of (3x^2 + 2x) dx"'),
        rederive=_script(
            "a = Fraction(p['a'])\n"
            "b = Fraction(p['b'])\n"
            "lower = Fraction(p['lower'])\n"
            "upper = Fraction(p['upper'])\n"
            "def F(x):\n"
            "    return a * x ** 3 / 3 + b * x ** 2 / 2\n"
            "value = F(upper) - F(lower)")),
    Derivation(
        id="sine-limit-5x-x",
        claim=("the limit of sin(5x)/x as x goes to 0 is a/b = 5, by the "
               "declared identity sin(t)/t -> 1 at t = 0"),
        value=Fraction(5),
        premises={"a": "5", "b": "1"},
        produced_by=('GLM.py -q "what is the value of the limit as x goes to '
                     '0 of sin(5x)/x"'),
        rederive=_script(
            "a = Fraction(p['a'])\n"
            "b = Fraction(p['b'])\n"
            "value = a / b")),
    Derivation(
        id="projectile-height-30-20-10",
        claim=("a projectile launched at 30 degrees with speed 20 m/s and "
               "g = 10 m/s^2 reaches (20 * sin 30 degrees)^2 / 20 = 5 m, "
               "with the exact sine 1/2"),
        value=Fraction(5),
        premises={"speed": "20", "sin_angle": "1/2", "gravity": "10"},
        produced_by=('GLM.py -q "a projectile is launched from level ground at '
                     'an angle of 30 degrees with an initial speed of 20 m/s. '
                     'Ignoring air resistance and using g = 10 m/s^2, what is '
                     'the maximum height reached?"'),
        rederive=_script(
            "speed = Fraction(p['speed'])\n"
            "sin_angle = Fraction(p['sin_angle'])\n"
            "gravity = Fraction(p['gravity'])\n"
            "value = (speed * sin_angle) ** 2 / (2 * gravity)")),
    Derivation(
        id="photon-energy-400nm",
        claim=("the exact rational energy of a 400 nm photon with h = "
               "6.63e-34 J s and c = 3e8 m/s is h*c/lambda = "
               "1989/4000000000000000000000 J = 4.9725e-19 J, which the form "
               "rounds to 4.97e-19 by its declared 3-significant-figure rule"),
        value=Fraction(1989, 4000000000000000000000),
        premises={"h": "6.63e-34", "c": "3e8",
                  "wavelength": "1/2500000"},
        produced_by=('GLM.py -q "a photon has a wavelength of 400 nm. Using '
                     'Planck\'s constant h = 6.63e-34 J s and c = 3e8 m/s, '
                     'what is its approximate energy?"'),
        rederive=_script(
            "h = Fraction(p['h'])\n"
            "c = Fraction(p['c'])\n"
            "wavelength = Fraction(p['wavelength'])\n"
            "value = h * c / wavelength")),
    Derivation(
        id="metres-3-in-feet",
        claim=("3 metres in feet is 3 / (381/1250) = 1250/127, shown as "
               "9.8425 rounded to four places, from the exact foot factor"),
        value=Fraction(1250, 127),
        premises={"length": "3", "foot_in_metres": "381/1250"},
        produced_by='GLM.py -q "convert 3 metres to feet"',
        rederive=_script(
            "length = Fraction(p['length'])\n"
            "foot = Fraction(p['foot_in_metres'])\n"
            "value = length / foot")),
    #  Four symbolic school answers the question path already returns with a
    #  `derive` plan (Phase 439, DERIVED_COUNT_TWO_STUDY).  The value is the
    #  exact numeric consequence of the stack's symbolic answer at a declared
    #  point (or the sum of its roots), worked out again in a fresh interpreter
    #  from the declared coefficients alone.
    Derivation(
        id="like-terms-2-3x-4-5x",
        claim=("2(3x - 4) + 5x simplifies to 11x - 8, whose value at x = 1 "
               "is 6 - 8 + 5 = 3"),
        value=Fraction(3),
        premises={"a": "2", "b": "3", "c": "4", "d": "5", "point": "1"},
        produced_by='GLM.py -q "simplify the expression: 2(3x - 4) + 5x"',
        rederive=_script(
            "a = Fraction(p['a'])\n"
            "b = Fraction(p['b'])\n"
            "c = Fraction(p['c'])\n"
            "d = Fraction(p['d'])\n"
            "x = Fraction(p['point'])\n"
            "value = a * b * x - a * c + d * x")),
    Derivation(
        id="quadratic-roots-2-3",
        claim=("x^2 - 5x + 6 = 0 has discriminant 1 and roots x = 2 and "
               "x = 3, whose sum is 5"),
        value=Fraction(5),
        premises={"a": "1", "b": "-5", "c": "6"},
        produced_by='GLM.py -q "find the roots of x^2 - 5x + 6 = 0"',
        rederive=_script(
            "from math import isqrt\n"
            "a = Fraction(p['a'])\n"
            "b = Fraction(p['b'])\n"
            "c = Fraction(p['c'])\n"
            "disc = b * b - 4 * a * c\n"
            "assert disc >= 0 and disc.denominator == 1, 'no rational roots'\n"
            "root = Fraction(isqrt(disc.numerator))\n"
            "assert root * root == disc, 'the discriminant is not a square'\n"
            "low = (-b - root) / (2 * a)\n"
            "high = (-b + root) / (2 * a)\n"
            "value = low + high")),
    Derivation(
        id="derivative-4x3-2x2-7x-9",
        claim=("the derivative of 4x^3 - 2x^2 + 7x - 9 is 12x^2 - 4x + 7, "
               "whose value at x = 1 is 12 - 4 + 7 = 15"),
        value=Fraction(15),
        premises={"a3": "4", "a2": "-2", "a1": "7", "a0": "-9",
                  "point": "1"},
        produced_by=('GLM.py -q "find the derivative of f(x) = 4x^3 - 2x^2 + '
                     '7x - 9"'),
        rederive=_script(
            "a3 = Fraction(p['a3'])\n"
            "a2 = Fraction(p['a2'])\n"
            "a1 = Fraction(p['a1'])\n"
            "x = Fraction(p['point'])\n"
            "d2 = 3 * a3\n"
            "d1 = 2 * a2\n"
            "d0 = a1\n"
            "value = d2 * x * x + d1 * x + d0")),
    Derivation(
        id="indefinite-integral-3x2-2x",
        claim=("the indefinite integral of 3x^2 + 2x is x^3 + x^2 + C, whose "
               "antiderivative with C = 0 has value 1 + 1 = 2 at x = 1"),
        value=Fraction(2),
        premises={"a2": "3", "a1": "2", "point": "1"},
        produced_by=('GLM.py -q "what is the indefinite integral of 3x^2 + '
                     '2x dx?"'),
        rederive=_script(
            "a2 = Fraction(p['a2'])\n"
            "a1 = Fraction(p['a1'])\n"
            "x = Fraction(p['point'])\n"
            "value = a2 * x ** 3 / 3 + a1 * x ** 2 / 2")),
    #  Three computed mathematics answers the question path already returns
    #  with a `derive` plan (Phase 442, DERIVED_COUNT_THREE_STUDY).  Each
    #  value is the live stack's own exact output or its exact proof witness,
    #  worked out again in a fresh interpreter from the premises alone.
    Derivation(
        id="arithmetic-add-2-2",
        claim="2 + 2 = 4 by exact integer addition",
        value=Fraction(4),
        premises={"a": "2", "b": "2"},
        produced_by='GLM.py -q "what is 2 + 2?"',
        rederive=_script(
            "a = Fraction(p['a'])\n"
            "b = Fraction(p['b'])\n"
            "value = a + b")),
    Derivation(
        id="gcd-12-18",
        claim="the greatest common divisor of 12 and 18 is 6 by Euclid's "
              "algorithm",
        value=Fraction(6),
        premises={"a": "12", "b": "18"},
        produced_by=('GLM.py -q "what is the greatest common divisor of 12 '
                     'and 18?"'),
        rederive=_script(
            "a = int(p['a'])\n"
            "b = int(p['b'])\n"
            "while b:\n"
            "    a, b = b, a % b\n"
            "value = Fraction(a)")),
    Derivation(
        id="prime-91-factor-7",
        claim=("91 is not prime: its least divisor greater than 1 is 7, and "
               "91 = 7 * 13"),
        value=Fraction(7),
        premises={"n": "91"},
        produced_by='GLM.py -q "is 91 prime?"',
        rederive=_script(
            "n = int(p['n'])\n"
            "factor = None\n"
            "for d in range(2, n):\n"
            "    if n % d == 0:\n"
            "        factor = d\n"
            "        break\n"
            "assert factor is not None, 'the number is prime'\n"
            "assert n % factor == 0, 'the factor does not divide the number'\n"
            "assert all(n % d != 0 for d in range(2, factor)), 'not least'\n"
            "value = Fraction(factor)")),
    #  The two remaining computed probe answers not yet backed by a declared
    #  record (Phase 443, DERIVED_COUNT_FOUR_STUDY).  Each value is the live
    #  stack's own exact output, worked out again in a fresh interpreter from
    #  the premises alone.
    Derivation(
        id="prefix-kraft-1-2-3-3",
        claim=("the prefix code with lengths 1, 2, 3, 3 over a binary alphabet "
               "has Kraft sum 1/2 + 1/4 + 1/8 + 1/8 = 1"),
        value=Fraction(1),
        premises={"lengths": "1,2,3,3", "d": "2"},
        produced_by=('GLM.py -q "construct prefix code with lengths 1, 2, 3, '
                     '3"'),
        rederive=_script(
            "d = int(p['d'])\n"
            "assert d >= 2, 'the alphabet size is not at least 2'\n"
            "lengths = [int(x) for x in p['lengths'].split(',') if x]\n"
            "assert lengths and all(k >= 1 for k in lengths), 'bad lengths'\n"
            "value = sum((Fraction(1, d ** k) for k in lengths), Fraction(0))\n"
            "assert value <= 1, 'the lengths violate the Kraft inequality'")),
    Derivation(
        id="abstract-concrete-energy-water-3-4",
        claim=("on the declared 0 = abstract scale energy at 1/4 is more "
               "abstract than water at 1/1 by 1 - 1/4 = 3/4"),
        value=Fraction(3, 4),
        premises={"left": "1/4", "right": "1/1"},
        produced_by='GLM.py -q "is energy more abstract than water?"',
        rederive=_script(
            "left = Fraction(p['left'])\n"
            "right = Fraction(p['right'])\n"
            "assert left < right, 'the left is not more abstract'\n"
            "value = right - left")),
    #  Six exact computed answers of the Task 3 classes (Phase 444,
    #  DERIVED_COUNT_FIVE_STUDY).  Each value is the live stack's own exact
    #  output, worked out again in a fresh interpreter from the premises alone.
    Derivation(
        id="temperature-100c-to-fahrenheit-212",
        claim=("100 degrees Celsius in Fahrenheit is 212, from the exact "
               "definition F = 9/5 C + 32"),
        value=Fraction(212),
        premises={"C": "100"},
        produced_by='GLM.py -q "convert 100 degrees Celsius to Fahrenheit"',
        rederive=_script(
            "celsius = Fraction(p['C'])\n"
            "value = celsius * Fraction(9, 5) + 32")),
    Derivation(
        id="compound-feet-3m-total-inches",
        claim=("3 metres is 9 feet 10.11 inches and 9.8425 feet in total; "
               "the exact total is 15000/127 inches, from 3 metres divided "
               "by 0.0254 metre per inch"),
        value=Fraction(15000, 127),
        premises={"length": "3", "metre": "1", "inch": "254/10000"},
        produced_by='GLM.py -q "convert 3 metres to feet and inches"',
        rederive=_script(
            "length = Fraction(p['length'])\n"
            "metre = Fraction(p['metre'])\n"
            "inch = Fraction(p['inch'])\n"
            "total_inches = length * metre / inch\n"
            "assert int(total_inches // 12) == 9, 'the whole feet differ'\n"
            "value = total_inches")),
    Derivation(
        id="measured-compare-3lb-in-kg",
        claim=("3 pounds is exactly 136077711/100000000 kg = "
               "1.36077711 kg, which is less than 2 kg, so 2 kilograms "
               "is heavier"),
        value=Fraction(136077711, 100000000),
        premises={"pounds": "3", "pound_in_kg": "45359237/100000000"},
        produced_by='GLM.py -q "which is heavier, 2 kilograms or 3 pounds?"',
        rederive=_script(
            "pounds = Fraction(p['pounds'])\n"
            "pound = Fraction(p['pound_in_kg'])\n"
            "kilograms = pounds * pound\n"
            "assert kilograms < 2, '3 pounds is not lighter than 2 kg'\n"
            "value = kilograms")),
    Derivation(
        id="median-2-4-6-8",
        claim="the median of 2, 4, 6, 8 is (4 + 6)/2 = 5",
        value=Fraction(5),
        premises={"values": "2,4,6,8"},
        produced_by='GLM.py -q "find the median of 2, 4, 6, 8"',
        rederive=_script(
            "values = [Fraction(x) for x in p['values'].split(',') if x]\n"
            "ordered = sorted(values)\n"
            "n = len(ordered)\n"
            "assert n, 'the list is empty'\n"
            "if n % 2:\n"
            "    value = ordered[n // 2]\n"
            "else:\n"
            "    value = (ordered[n // 2 - 1] + ordered[n // 2]) / 2")),
    Derivation(
        id="sqrt-9-16",
        claim=("the rational square root of 9/16 is 3/4, since "
               "(3/4)^2 = 9/16"),
        value=Fraction(3, 4),
        premises={"numerator": "9", "denominator": "16"},
        produced_by=('GLM.py -q "what is the square root of 9/16 as a '
                     'rational number?"'),
        rederive=_script(
            "from math import isqrt\n"
            "n = int(p['numerator'])\n"
            "d = int(p['denominator'])\n"
            "assert n >= 0 and d > 0, 'the fraction is not in domain'\n"
            "rn, rd = isqrt(n), isqrt(d)\n"
            "assert rn * rn == n and rd * rd == d, 'not a perfect square'\n"
            "value = Fraction(rn, rd)\n"
            "assert value * value == Fraction(n, d), 'the square differs'")),
    Derivation(
        id="isotope-mass-carbon-14",
        claim=("the atomic mass of carbon-14 is 14 + "
               "3019.89328/931494.10242 = 652196866358/46574705121 u = "
               "14.003242 u, from the AME2020 mass excess and "
               "1 u c^2 = 931.49410242 MeV"),
        value=Fraction(652196866358, 46574705121),
        premises={"A": "14", "mass_excess_keV": "301989328/100000",
                  "u_energy_keV": "93149410242/100000"},
        produced_by='GLM.py -q "what is the atomic weight of carbon-14?"',
        rederive=_script(
            "a = Fraction(p['A'])\n"
            "excess = Fraction(p['mass_excess_keV'])\n"
            "u_energy = Fraction(p['u_energy_keV'])\n"
            "value = a + excess / u_energy")),
    #  The remaining exact computed answers of the Task 3 classes (Phase 445,
    #  DERIVED_COUNT_SIX_STUDY).  Each value is the live stack's own exact
    #  output, worked out again in a fresh interpreter from the premises alone.
    Derivation(
        id="temperature-0c-to-fahrenheit-32",
        claim=("0 degrees Celsius in Fahrenheit is 32, from F = 9/5 C + 32"),
        value=Fraction(32),
        premises={"C": "0"},
        produced_by='GLM.py -q "what is 0 degrees Celsius in Fahrenheit?"',
        rederive=_script(
            "celsius = Fraction(p['C'])\n"
            "value = celsius * Fraction(9, 5) + 32")),
    Derivation(
        id="temperature-25c-to-fahrenheit-77",
        claim=("25 degrees Celsius in Fahrenheit is 77, from "
               "F = 9/5 C + 32"),
        value=Fraction(77),
        premises={"C": "25"},
        produced_by=('GLM.py -q "how many degrees Fahrenheit is 25 degrees '
                     'Celsius?"'),
        rederive=_script(
            "celsius = Fraction(p['C'])\n"
            "value = celsius * Fraction(9, 5) + 32")),
    Derivation(
        id="temperature-212f-to-celsius-100",
        claim=("212 degrees Fahrenheit in Celsius is 100, from "
               "C = 5/9 (F - 32)"),
        value=Fraction(100),
        premises={"F": "212"},
        produced_by=('GLM.py -q "express 212 degrees Fahrenheit as '
                     'Celsius"'),
        rederive=_script(
            "fahrenheit = Fraction(p['F'])\n"
            "value = (fahrenheit - 32) * Fraction(5, 9)")),
    Derivation(
        id="compound-feet-2m-total-inches",
        claim=("2 metres is 6 feet 6.74 inches and 6.5617 feet in total; "
               "the exact total is 10000/127 inches"),
        value=Fraction(10000, 127),
        premises={"length": "2", "metre": "1", "inch": "254/10000"},
        produced_by='GLM.py -q "what is 2 metres in feet and inches?"',
        rederive=_script(
            "length = Fraction(p['length'])\n"
            "metre = Fraction(p['metre'])\n"
            "inch = Fraction(p['inch'])\n"
            "total_inches = length * metre / inch\n"
            "assert int(total_inches // 12) == 6, 'the whole feet differ'\n"
            "value = total_inches")),
    Derivation(
        id="compound-feet-1-8m-total-inches",
        claim=("1.8 metres is 5 feet 10.87 inches and 5.9055 feet in total; "
               "the exact total is 9000/127 inches"),
        value=Fraction(9000, 127),
        premises={"length": "9/5", "metre": "1", "inch": "254/10000"},
        produced_by='GLM.py -q "express 1.8 metres as feet and inches"',
        rederive=_script(
            "length = Fraction(p['length'])\n"
            "metre = Fraction(p['metre'])\n"
            "inch = Fraction(p['inch'])\n"
            "total_inches = length * metre / inch\n"
            "assert int(total_inches // 12) == 5, 'the whole feet differ'\n"
            "value = total_inches")),
    Derivation(
        id="compound-feet-30in-total-inches",
        claim=("30 inches is 2 feet 6 inches and 2.5 feet in total; the "
               "exact total is 30 inches"),
        value=Fraction(30),
        premises={"inches": "30"},
        produced_by='GLM.py -q "convert 30 inches to feet and inches"',
        rederive=_script(
            "inches = Fraction(p['inches'])\n"
            "feet = int(inches // 12)\n"
            "remainder = inches - 12 * feet\n"
            "assert feet == 2 and remainder == 6, 'the feet or inches differ'\n"
            "value = inches")),
    Derivation(
        id="measured-compare-feathers-steel-difference-0",
        claim=("a kilogram of feathers and a kilogram of steel both have "
               "mass 1 kg, so their difference is 0 and they have the same "
               "weight"),
        value=Fraction(0),
        premises={"feathers": "1", "steel": "1", "kg_factor": "1"},
        produced_by=('GLM.py -q "which is heavier, a kilogram of feathers or '
                     'a kilogram of steel?"'),
        rederive=_script(
            "feathers = Fraction(p['feathers'])\n"
            "steel = Fraction(p['steel'])\n"
            "factor = Fraction(p['kg_factor'])\n"
            "value = (feathers - steel) * factor")),
    Derivation(
        id="measured-compare-7ft-in-m",
        claim=("7 feet is exactly 7 * 3048/10000 = 2667/1250 m = 2.1336 m, "
               "which is longer than 2 metres"),
        value=Fraction(2667, 1250),
        premises={"feet": "7", "foot_in_metres": "3048/10000",
                  "metre": "1"},
        produced_by='GLM.py -q "which is longer, 2 metres or 7 feet?"',
        rederive=_script(
            "feet = Fraction(p['feet'])\n"
            "foot = Fraction(p['foot_in_metres'])\n"
            "metre = Fraction(p['metre'])\n"
            "value = feet * foot / metre\n"
            "assert value > 2, '7 feet is not longer than 2 metres'")),
    Derivation(
        id="measured-compare-3mi-in-m",
        claim=("3 miles is exactly 3 * 1609344/1000 = 603504/125 m = "
               "4828.032 m, which is shorter than 5 kilometres"),
        value=Fraction(603504, 125),
        premises={"miles": "3", "mile_in_metres": "1609344/1000",
                  "metre": "1"},
        produced_by='GLM.py -q "is 5 kilometres longer than 3 miles?"',
        rederive=_script(
            "miles = Fraction(p['miles'])\n"
            "mile = Fraction(p['mile_in_metres'])\n"
            "metre = Fraction(p['metre'])\n"
            "value = miles * mile / metre\n"
            "assert value < 5000, '3 miles is not shorter than 5 kilometres'")),
    Derivation(
        id="median-3-9-7",
        claim="the median of 3, 9, 7 is 7",
        value=Fraction(7),
        premises={"values": "3,9,7"},
        produced_by='GLM.py -q "what is the median of 3, 9 and 7?"',
        rederive=_script(
            "values = [Fraction(x) for x in p['values'].split(',') if x]\n"
            "ordered = sorted(values)\n"
            "n = len(ordered)\n"
            "assert n, 'the list is empty'\n"
            "if n % 2:\n"
            "    value = ordered[n // 2]\n"
            "else:\n"
            "    value = (ordered[n // 2 - 1] + ordered[n // 2]) / 2")),
    Derivation(
        id="median-10-2-5",
        claim="the median of 10, 2, 5 is 5",
        value=Fraction(5),
        premises={"values": "10,2,5"},
        produced_by='GLM.py -q "what is the median of 10, 2 and 5?"',
        rederive=_script(
            "values = [Fraction(x) for x in p['values'].split(',') if x]\n"
            "ordered = sorted(values)\n"
            "n = len(ordered)\n"
            "assert n, 'the list is empty'\n"
            "if n % 2:\n"
            "    value = ordered[n // 2]\n"
            "else:\n"
            "    value = (ordered[n // 2 - 1] + ordered[n // 2]) / 2")),
    Derivation(
        id="median-1-3-3-9",
        claim="the median of 1, 3, 3, 9 is 3",
        value=Fraction(3),
        premises={"values": "1,3,3,9"},
        produced_by='GLM.py -q "median of 1, 3, 3 and 9"',
        rederive=_script(
            "values = [Fraction(x) for x in p['values'].split(',') if x]\n"
            "ordered = sorted(values)\n"
            "n = len(ordered)\n"
            "assert n, 'the list is empty'\n"
            "if n % 2:\n"
            "    value = ordered[n // 2]\n"
            "else:\n"
            "    value = (ordered[n // 2 - 1] + ordered[n // 2]) / 2")),
    Derivation(
        id="sqrt-9",
        claim="the rational square root of 9 is 3, since 3 squared is 9",
        value=Fraction(3),
        premises={"numerator": "9", "denominator": "1"},
        produced_by='GLM.py -q "what is the square root of 9?"',
        rederive=_script(
            "from math import isqrt\n"
            "n = int(p['numerator'])\n"
            "d = int(p['denominator'])\n"
            "assert n >= 0 and d > 0, 'the fraction is not in domain'\n"
            "rn, rd = isqrt(n), isqrt(d)\n"
            "assert rn * rn == n and rd * rd == d, 'not a perfect square'\n"
            "value = Fraction(rn, rd)\n"
            "assert value * value == Fraction(n, d), 'the square differs'")),
    Derivation(
        id="sqrt-144",
        claim="the rational square root of 144 is 12, since 12 squared is 144",
        value=Fraction(12),
        premises={"numerator": "144", "denominator": "1"},
        produced_by='GLM.py -q "find the square root of 144"',
        rederive=_script(
            "from math import isqrt\n"
            "n = int(p['numerator'])\n"
            "d = int(p['denominator'])\n"
            "assert n >= 0 and d > 0, 'the fraction is not in domain'\n"
            "rn, rd = isqrt(n), isqrt(d)\n"
            "assert rn * rn == n and rd * rd == d, 'not a perfect square'\n"
            "value = Fraction(rn, rd)\n"
            "assert value * value == Fraction(n, d), 'the square differs'")),
    Derivation(
        id="sqrt-25",
        claim="the rational square root of 25 is 5, since 5 squared is 25",
        value=Fraction(5),
        premises={"numerator": "25", "denominator": "1"},
        produced_by='GLM.py -q "what is the square root of 25?"',
        rederive=_script(
            "from math import isqrt\n"
            "n = int(p['numerator'])\n"
            "d = int(p['denominator'])\n"
            "assert n >= 0 and d > 0, 'the fraction is not in domain'\n"
            "rn, rd = isqrt(n), isqrt(d)\n"
            "assert rn * rn == n and rd * rd == d, 'not a perfect square'\n"
            "value = Fraction(rn, rd)\n"
            "assert value * value == Fraction(n, d), 'the square differs'")),
    Derivation(
        id="isotope-mass-oxygen-16",
        claim=("the atomic mass of oxygen-16 is 16 + "
               "(-4737.00217)/931494.10242 = 1489916863655/93149410242 "
               "u = 15.994915 u, from the AME2020 mass excess and "
               "1 u c^2 = 931.49410242 MeV"),
        value=Fraction(1489916863655, 93149410242),
        premises={"A": "16", "mass_excess_keV": "-473700217/100000",
                  "u_energy_keV": "93149410242/100000"},
        produced_by='GLM.py -q "what is the atomic mass of oxygen-16?"',
        rederive=_script(
            "a = Fraction(p['A'])\n"
            "excess = Fraction(p['mass_excess_keV'])\n"
            "u_energy = Fraction(p['u_energy_keV'])\n"
            "value = a + excess / u_energy")),
    Derivation(
        id="isotope-mass-uranium-235",
        claim=("the atomic mass of uranium-235 is 235 + "
               "40918.782/931494.10242 = 3649033880845/15524901707 u = "
               "235.043928 u, from the AME2020 mass excess and "
               "1 u c^2 = 931.49410242 MeV"),
        value=Fraction(3649033880845, 15524901707),
        premises={"A": "235", "mass_excess_keV": "40918782/1000",
                  "u_energy_keV": "93149410242/100000"},
        produced_by='GLM.py -q "what is the atomic weight of uranium-235?"',
        rederive=_script(
            "a = Fraction(p['A'])\n"
            "excess = Fraction(p['mass_excess_keV'])\n"
            "u_energy = Fraction(p['u_energy_keV'])\n"
            "value = a + excess / u_energy")),
    Derivation(
        id="wheel-ohm-power-current-2-resistance-5",
        claim=("the W1 Ohm wheel derives power = current^2 * resistance "
               "from voltage = current * resistance and power = voltage * "
               "current, and at current 2 A and resistance 5 ohm the exact "
               "power is 20 W"),
        value=Fraction(20),
        premises={"current": "2", "resistance": "5"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("power", '
            '("current", "resistance"), W1.axioms, "W1")'),
        rederive=_script(
            "current = Fraction(p['current'])\n"
            "resistance = Fraction(p['resistance'])\n"
            "assert current > 0 and resistance > 0, 'the inputs must be positive'\n"
            "value = current * current * resistance")),
    Derivation(
        id="conjecture-euler-least-counterexample-40",
        claim=("the hypothesis engine refutes 'n^2 + n + 41 is prime for every "
               "n' at the least counterexample n = 40, where 40^2 + 40 + 41 "
               "= 1681 = 41^2 is not prime"),
        value=Fraction(40),
        premises={"a": "1", "b": "1", "c": "41", "start": "0"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.conjecture_text("euler")'),
        rederive=_script(
            "def is_prime(m):\n"
            "    if m < 2:\n"
            "        return False\n"
            "    d = 2\n"
            "    while d * d <= m:\n"
            "        if m % d == 0:\n"
            "            return False\n"
            "        d += 1\n"
            "    return True\n"
            "a = int(p['a'])\n"
            "b = int(p['b'])\n"
            "c = int(p['c'])\n"
            "n = int(p['start'])\n"
            "while is_prime(a * n * n + b * n + c):\n"
            "    n += 1\n"
            "value = Fraction(n)")),
    Derivation(
        id="stepwise-power-pressure-5-area-2-velocity-3",
        claim=("the stepwise chain given pressure = 5, area = 2 and velocity "
               "= 3 derives force = pressure * area = 10 by W6, then power = "
               "force * velocity = 30 by W5"),
        value=Fraction(30),
        premises={"pressure": "5", "area": "2", "velocity": "3"},
        produced_by=(
            'stepwise.answer(session, "given pressure = 5, area = 2 and '
            'velocity = 3, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-16-butterflies",
        claim=("the radix-2 transform of size 16 has (N/2)*log2(N) = 32 "
               "butterflies in 4 stages of 8"),
        value=Fraction(32),
        premises={"N": "16"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 16")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "assert n > 1 and (n & (n - 1)) == 0, 'the size is not a power of two'\n"
            "stages = 0\n"
            "m = n\n"
            "while m > 1:\n"
            "    m //= 2\n"
            "    stages += 1\n"
            "value = Fraction(n // 2) * stages")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-half-voltage-4",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 1/2 and voltage 4 "
               "the exact energy is 4 J"),
        value=Fraction(4),
        premises={"capacitance": "1/2", "voltage": "4"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-64-share-35-64",
        claim=("the first 64 cells of Rule 30's centre column from one black "
               "cell have 35 black cells and share 35/64"),
        value=Fraction(35, 64),
        premises={"cells": "64", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 64")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
    Derivation(
        id="stepwise-power-pressure-4-area-3-velocity-2",
        claim=("the stepwise chain given pressure = 4, area = 3 and velocity "
               "= 2 derives force = pressure * area = 12 by W6, then power = "
               "force * velocity = 24 by W5"),
        value=Fraction(24),
        premises={"pressure": "4", "area": "3", "velocity": "2"},
        produced_by=(
            'stepwise.answer(session, "given pressure = 4, area = 3 and '
            'velocity = 2, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-32-butterflies",
        claim=("the radix-2 transform of size 32 has (N/2)*log2(N) = 80 "
               "butterflies in 5 stages of 16"),
        value=Fraction(80),
        premises={"N": "32"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 32")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "assert n > 1 and (n & (n - 1)) == 0, 'the size is not a power of two'\n"
            "stages = 0\n"
            "m = n\n"
            "while m > 1:\n"
            "    m //= 2\n"
            "    stages += 1\n"
            "value = Fraction(n // 2) * stages")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-2-voltage-3",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 2 and voltage 3 "
               "the exact energy is 9 J"),
        value=Fraction(9),
        premises={"capacitance": "2", "voltage": "3"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-32-share-9-16",
        claim=("the first 32 cells of Rule 30's centre column from one black "
               "cell have 18 black cells and share 9/16"),
        value=Fraction(9, 16),
        premises={"cells": "32", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 32")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 449,
    #  DERIVED_COUNT_TEN_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-6-area-2-velocity-5",
        claim=("given pressure 6, area 2 and velocity 5, the chain derives "
               "force = pressure * area = 12 by W6 and then power = force * "
               "velocity = 60 W by W5"),
        value=Fraction(60),
        premises={"pressure": "6", "area": "2", "velocity": "5"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 6, '
                     'area = 2 and velocity = 5, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-64-butterflies",
        claim=("the radix-2 transform of size 64 has (N/2)*log2(N) = 32*6 = "
               "192 butterflies in 6 stages"),
        value=Fraction(192),
        premises={"N": "64"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 64")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-4-voltage-half",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 4 and voltage 1/2 "
               "the exact energy is 1/2 J"),
        value=Fraction(1, 2),
        premises={"capacitance": "4", "voltage": "1/2"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-24-share-13-24",
        claim=("the first 24 cells of Rule 30's centre column from one black "
               "cell have 13 black cells and share 13/24"),
        value=Fraction(13, 24),
        premises={"cells": "24", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 24")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 450,
    #  DERIVED_COUNT_ELEVEN_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-4-area-3-velocity-7",
        claim=("given pressure 4, area 3 and velocity 7, the chain derives "
               "force = pressure * area = 12 by W6 and then power = force * "
               "velocity = 84 W by W5"),
        value=Fraction(84),
        premises={"pressure": "4", "area": "3", "velocity": "7"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 4, '
                     'area = 3 and velocity = 7, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-128-butterflies",
        claim=("the radix-2 transform of size 128 has (N/2)*log2(N) = 64*7 = "
               "448 butterflies in 7 stages"),
        value=Fraction(448),
        premises={"N": "128"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 128")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-6-voltage-two-thirds",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 6 and voltage 2/3 "
               "the exact energy is 4/3 J"),
        value=Fraction(4, 3),
        premises={"capacitance": "6", "voltage": "2/3"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-30-share-17-30",
        claim=("the first 30 cells of Rule 30's centre column from one black "
               "cell have 17 black cells and share 17/30"),
        value=Fraction(17, 30),
        premises={"cells": "30", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 30")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 451,
    #  DERIVED_COUNT_TWELVE_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-9-area-4-velocity-3",
        claim=("given pressure 9, area 4 and velocity 3, the chain derives "
               "force = pressure * area = 36 by W6 and then power = force * "
               "velocity = 108 W by W5"),
        value=Fraction(108),
        premises={"pressure": "9", "area": "4", "velocity": "3"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 9, '
                     'area = 4 and velocity = 3, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-256-butterflies",
        claim=("the radix-2 transform of size 256 has (N/2)*log2(N) = 128*8 = "
               "1024 butterflies in 8 stages"),
        value=Fraction(1024),
        premises={"N": "256"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 256")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-8-voltage-three-quarters",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 8 and voltage 3/4 "
               "the exact energy is 9/4 J"),
        value=Fraction(9, 4),
        premises={"capacitance": "8", "voltage": "3/4"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-40-share-23-40",
        claim=("the first 40 cells of Rule 30's centre column from one black "
               "cell have 23 black cells and share 23/40"),
        value=Fraction(23, 40),
        premises={"cells": "40", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 40")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 452,
    #  DERIVED_COUNT_THIRTEEN_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-7-area-2-velocity-6",
        claim=("given pressure 7, area 2 and velocity 6, the chain derives "
               "force = pressure * area = 14 by W6 and then power = force * "
               "velocity = 84 W by W5"),
        value=Fraction(84),
        premises={"pressure": "7", "area": "2", "velocity": "6"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 7, '
                     'area = 2 and velocity = 6, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-512-butterflies",
        claim=("the radix-2 transform of size 512 has (N/2)*log2(N) = 256*9 = "
               "2304 butterflies in 9 stages"),
        value=Fraction(2304),
        premises={"N": "512"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 512")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-9-voltage-two-thirds",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 9 and voltage 2/3 "
               "the exact energy is 2 J"),
        value=Fraction(2),
        premises={"capacitance": "9", "voltage": "2/3"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-28-share-15-28",
        claim=("the first 28 cells of Rule 30's centre column from one black "
               "cell have 15 black cells and share 15/28"),
        value=Fraction(15, 28),
        premises={"cells": "28", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 28")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 453,
    #  DERIVED_COUNT_FOURTEEN_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-9-area-4-velocity-3",
        claim=("given pressure 9, area 4 and velocity 3, the chain derives "
               "force = pressure * area = 36 by W6 and then power = force * "
               "velocity = 108 W by W5"),
        value=Fraction(108),
        premises={"pressure": "9", "area": "4", "velocity": "3"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 9, '
                     'area = 4 and velocity = 3, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-1024-butterflies",
        claim=("the radix-2 transform of size 1024 has (N/2)*log2(N) = 512*10 = "
               "5120 butterflies in 10 stages"),
        value=Fraction(5120),
        premises={"N": "1024"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 1024")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-10-voltage-one-fifth",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 10 and voltage 1/5 "
               "the exact energy is 1/5 J"),
        value=Fraction(1, 5),
        premises={"capacitance": "10", "voltage": "1/5"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-44-share-25-44",
        claim=("the first 44 cells of Rule 30's centre column from one black "
               "cell have 25 black cells and share 25/44"),
        value=Fraction(25, 44),
        premises={"cells": "44", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 44")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
                        "    value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 454,
    #  DERIVED_COUNT_FIFTEEN_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-8-area-5-velocity-2",
        claim=("given pressure 8, area 5 and velocity 2, the chain derives "
               "force = pressure * area = 40 by W6 and then power = force * "
               "velocity = 80 W by W5"),
        value=Fraction(80),
        premises={"pressure": "8", "area": "5", "velocity": "2"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 8, '
                     'area = 5 and velocity = 2, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-2048-butterflies",
        claim=("the radix-2 transform of size 2048 has (N/2)*log2(N) = 1024*11 = "
               "11264 butterflies in 11 stages"),
        value=Fraction(11264),
        premises={"N": "2048"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 2048")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-12-voltage-one-quarter",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 12 and voltage 1/4 "
               "the exact energy is 3/8 J"),
        value=Fraction(3, 8),
        premises={"capacitance": "12", "voltage": "1/4"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-48-share-13-24",
        claim=("the first 48 cells of Rule 30's centre column from one black "
               "cell have 26 black cells and share 13/24"),
        value=Fraction(13, 24),
        premises={"cells": "48", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 48")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
                        "    value = Fraction(ones, n)")),
    #  Four more outputs from the derivation census engines (Phase 455,
    #  DERIVED_COUNT_SIXTEEN_STUDY).  Each row is added only after `verify`
    #  re-derived its value from the declared premises alone.
    Derivation(
        id="stepwise-power-pressure-5-area-6-velocity-4",
        claim=("given pressure 5, area 6 and velocity 4, the chain derives "
               "force = pressure * area = 30 by W6 and then power = force * "
               "velocity = 120 W by W5"),
        value=Fraction(120),
        premises={"pressure": "5", "area": "6", "velocity": "4"},
        produced_by=('stepwise.answer(GeometricSession(), "given pressure = 5, '
                     'area = 6 and velocity = 4, what is the power")'),
        rederive=_script(
            "pressure = Fraction(p['pressure'])\n"
            "area = Fraction(p['area'])\n"
            "velocity = Fraction(p['velocity'])\n"
            "assert pressure > 0 and area > 0 and velocity > 0, 'not positive'\n"
            "force = pressure * area\n"
            "value = force * velocity")),
    Derivation(
        id="fft-4096-butterflies",
        claim=("the radix-2 transform of size 4096 has (N/2)*log2(N) = 2048*12 = "
               "24576 butterflies in 12 stages"),
        value=Fraction(24576),
        premises={"N": "4096"},
        produced_by=(
            'derivation_planner.ask_fft("derive decimation-in-frequency fft '
            'for N = 4096")'),
        rederive=_script(
            "n = int(p['N'])\n"
            "bits = n.bit_length() - 1\n"
            "assert n == 1 << bits, 'a power of two is needed'\n"
            "value = Fraction(n // 2) * bits")),
    Derivation(
        id="wheel-capacitor-energy-capacitance-14-voltage-one-half",
        claim=("the W3 electrostatics wheel derives energy = 1/2 * "
               "capacitance * voltage^2; at capacitance 14 and voltage 1/2 "
               "the exact energy is 7/4 J"),
        value=Fraction(7, 4),
        premises={"capacitance": "14", "voltage": "1/2"},
        produced_by=(
            'glm_universal.engineering.wheels.derive_from("energy", '
            '("capacitance", "voltage"), W3.axioms, "W3")'),
        rederive=_script(
            "c = Fraction(p['capacitance'])\n"
            "v = Fraction(p['voltage'])\n"
            "assert c > 0 and v > 0, 'the inputs must be positive'\n"
            "value = Fraction(1, 2) * c * v * v")),
    Derivation(
        id="rule30-centre-52-share-7-13",
        claim=("the first 52 cells of Rule 30's centre column from one black "
               "cell have 28 black cells and share 7/13"),
        value=Fraction(7, 13),
        premises={"cells": "52", "rule": "30", "seed": "1"},
        produced_by=(
            'glm_universal.reasoning.hypothesis_tools.rule30_text('
            '"centre 52")'),
        rederive=_script(
            "n = int(p['cells'])\n"
            "rule = int(p['rule'])\n"
            "seed = int(p['seed'])\n"
            "assert rule == 30 and seed == 1 and n > 0, 'not the declared Rule 30 centre'\n"
            "width = 2 * n + 3\n"
            "centre = width // 2\n"
            "row = [0] * width\n"
            "row[centre] = seed\n"
            "ones = 0\n"
            "for _ in range(n):\n"
            "    ones += row[centre]\n"
            "    row = [(row[i - 1] if i > 0 else 0) ^ (row[i] | "
            "(row[i + 1] if i + 1 < width else 0)) for i in range(width)]\n"
            "value = Fraction(ones, n)")),
)


def verify(row: Derivation) -> Result:
    """Run one re-derivation in a fresh interpreter and compare the claim."""
    if not row.rederive.strip():
        return Result(row.id, "refused", row.value, None,
                      "no re-derivation script: a value with no independent "
                      "re-derivation is not a derive", row.refuses)
    with tempfile.TemporaryDirectory() as workdir:
        try:
            done = subprocess.run(
                [sys.executable, "-I", "-c", row.rederive],
                input=json.dumps(dict(row.premises)),
                capture_output=True, text=True, timeout=TIMEOUT, cwd=workdir,
                env={"PYTHONHASHSEED": "0", "PYTHONIOENCODING": "utf-8"})
        except (OSError, subprocess.TimeoutExpired) as exc:
            return Result(row.id, "refused", row.value, None,
                          f"the fresh interpreter did not finish: "
                          f"{exc.__class__.__name__}", row.refuses)
    if done.returncode != 0:
        first = (done.stderr.strip().splitlines() or ["no message"])[-1]
        return Result(row.id, "refused", row.value, None,
                      f"the re-derivation failed: {first}", row.refuses)
    try:
        payload = json.loads(done.stdout)
    except json.JSONDecodeError as exc:
        return Result(row.id, "refused", row.value, None,
                      f"the re-derivation printed no exact value: "
                      f"{exc.__class__.__name__}", row.refuses)
    if row.refuses:
        if not isinstance(payload, dict) or payload.get("value") is not None:
            return Result(row.id, "refused", None, None,
                          "the re-derivation claimed a value, and the record "
                          "claims a refusal", row.refuses)
        said = str(payload.get("precondition") or "")
        if said != row.refuses:
            return Result(row.id, "refused", None, None,
                          f"the re-derivation names {said or 'no precondition'} "
                          f"first, and the record names {row.refuses}",
                          row.refuses)
        return Result(row.id, "held", None, None,
                      f"a fresh interpreter re-derived the refusal: the "
                      f"{row.refuses} precondition fails first, from the "
                      f"declared premises alone", row.refuses)
    try:
        rederived = Fraction(payload["value"])
    except (ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        return Result(row.id, "refused", row.value, None,
                      f"the re-derivation printed no exact value: "
                      f"{exc.__class__.__name__}")
    if rederived != row.value:
        return Result(row.id, "refused", row.value, rederived,
                      f"the re-derivation disagrees: claimed "
                      f"{decimal(row.value, 15)}, re-derived "
                      f"{decimal(rederived, 15)}")
    return Result(row.id, "derived", row.value, rederived,
                  f"a fresh interpreter re-derived it exactly "
                  f"({decimal(row.value, 15)}), from the declared premises "
                  f"alone")


def ledger(rows: Optional[Sequence[Derivation]] = None) -> Tuple[Result, ...]:
    """Every declared derivation, checked."""
    return tuple(verify(row) for row in (DECLARED if rows is None else rows))


def summarise(checked: Sequence[Result]) -> Dict[str, int]:
    """The three verdicts, counted from records already checked.

    This takes the checked results themselves, so a caller that has run the
    rule once does not run it again to count it.
    """
    return {"derived": sum(1 for item in checked if item.status == "derived"),
            "held": sum(1 for item in checked if item.status == "held"),
            "refused": sum(1 for item in checked if item.status == "refused"),
            "of": len(checked)}


def tally(rows: Optional[Sequence[Derivation]] = None) -> Dict[str, int]:
    """The three verdicts, and how many records were declared.

    ``derived`` is the only count that may enter the ledger.  ``held`` is a
    refusal the rule could check, and ``refused`` is a record the rule would
    not accept; both are reported, and neither is added to ``derived``.
    """
    return summarise(ledger(rows))


def count(rows: Optional[Sequence[Derivation]] = None) -> Dict[str, int]:
    """How many results are re-derived, and how many were declared."""
    got = tally(rows)
    return {"derived": got["derived"], "of": got["of"]}


def report(rows: Optional[Sequence[Derivation]] = None) -> str:
    """The ledger as text, one line per result."""
    checked = ledger(rows)
    got = summarise(checked)
    out: List[str] = [f"DERIVE RULE (D24)  {got['derived']} of {got['of']} "
                      f"re-derived in a fresh interpreter"]
    for item in checked:
        out.append(f"  [{item.status:<7}] {item.id}: {item.detail}")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# The rule's own checks: it must be able to refuse
# ---------------------------------------------------------------------------

def check() -> Dict[str, Any]:
    """Four checks of the rule, with two planted failures."""
    checked = ledger()
    summary = summarise(checked)
    tampered = Derivation(
        id="planted-wrong-value", claim="a claim one away from its own proof",
        value=DECLARED[0].value + 1, premises=DECLARED[0].premises,
        produced_by="planted", rederive=DECLARED[0].rederive)
    silent = Derivation(
        id="planted-no-script", claim="a claim with no re-derivation",
        value=Fraction(1), premises={}, produced_by="planted", rederive="")
    broken = Derivation(
        id="planted-broken-script", claim="a script that cannot run",
        value=Fraction(1), premises={}, produced_by="planted",
        rederive=_script("value = 1 / 0"))

    wrong = verify(tampered)
    unproved = verify(silent)
    failed = verify(broken)
    marks = {
        #  R1 is every declared record, whatever the count is: the rule is
        #  that they all re-derive, not that there are three of them.
        "R1": (len(checked) == len(DECLARED)
               and all(item.counts for item in checked)
               and summary == {"derived": len(DECLARED), "held": 0,
                               "refused": 0, "of": len(DECLARED)}),
        "R2": (wrong.status == "refused" and wrong.rederived is not None
               and wrong.rederived != wrong.value
               and "disagrees" in wrong.detail),
        "R3": (unproved.status == "refused" and unproved.rederived is None
               and "no re-derivation script" in unproved.detail),
        "R4": (failed.status == "refused" and failed.rederived is None
               and "failed" in failed.detail),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "count": {"derived": summary["derived"], "of": summary["of"]},
        "rows": [item.as_dict() for item in checked],
        "planted": {"wrong": wrong.as_dict(), "no_script": unproved.as_dict(),
                    "broken": failed.as_dict()},
    }


if __name__ == "__main__":
    print(report())
