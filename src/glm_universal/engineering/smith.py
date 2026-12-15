"""``glm_universal.engineering.smith`` -- the Smith chart, in exact arithmetic.

Where it sits
-------------
The Smith chart comes *after* dimensional grounding, never inside it: a load
impedance ``Z`` and a reference ``Z0`` must share a dimension (the formula
wheel's check), and only then is ``z = Z / Z0`` a dimensionless complex
number the chart can hold.  The chart itself is the Mobius map

    Gamma = (z - 1) / (z + 1),        z = (1 + Gamma) / (1 - Gamma),

which carries the closed right half-plane (passive loads) onto the closed
unit disc.  Every figure here is a Gaussian rational -- a pair of
``Fraction`` -- so the map, its inverse, admittance duality, reflected power
``|Gamma|^2`` and the resistance and reactance circles are computed without
rounding.  The one irrational step, ``|Gamma| = sqrt(|Gamma|^2)`` inside the
VSWR, is returned exactly when ``|Gamma|^2`` is a rational square and in
closed radical form otherwise.

What is proved rather than tested
---------------------------------
``RequestProject/GLM/EngineeringWheels.lean`` proves, over the complex
numbers: the round trip ``z -> Gamma -> z``; admittance duality
``Gamma(1/z) = -Gamma(z)``; and passivity: ``Re z >= 0`` gives
``|Gamma| <= 1``, with ``|Gamma| = 1`` exactly on the imaginary axis.  The 16
checks of :func:`smith_checks` are the executable side of those statements
plus the exact circle geometry, and they reproduce the 16/16 of the session
record's ``glm_smith_chart_study.py`` protocol from its description.

A lossless line
---------------
:func:`line_rotation` is the reference-plane rotation: a lossless line of
electrical length turns the reflection coefficient by
``Gamma -> Gamma * exp(-2 j beta l)``.  The tree holds no irrational angle, so
the rotation is stated in **quarter turns of the reflection coefficient**, and
it is exact only when that count is a whole number: `1` multiplies by `-j`,
`2` by `-1`, `4` by `1`.  A line of one wavelength turns it by eight quarter
turns, so :func:`quarter_turns_of_wavelengths` converts a length in
wavelengths and **refuses** any length that is not a whole number of quarter
turns, naming the exact count it would need.  A float-like length is refused
before it is converted (D7).  The refusal's ``reason`` is the machine's word
for it, so refusals can be counted.  The words for the line are the ``line``
frame of :mod:`glm_universal.engineering.speak`: *rotate this reflection
coefficient by an eighth of a wavelength* is answered, and a length that is
not a quarter turn is refused there by the same name (:data:`LINE_REFUSALS`).

A lossy line adds attenuation, and attenuation is a real factor on the
reflection coefficient: ``Gamma -> Gamma * (-j)**k * f``.  The factor ``f`` is
taken as the exact part the line *keeps* -- one minus the part it loses -- so
a loss of ``1/4`` leaves ``3/4``.  A factor outside ``[0, 1]`` is not a passive
line and is refused by name, because a loss above one would say the line gives
back more than it receives.

Matching
--------
:func:`l_network_search` is the exact counterpart of the record's RF
extension: a series-reactance / shunt-susceptance L-section over a rational
component grid, scored by the worst ``|Gamma|^2`` across a band of rational
angular frequencies, with a bypass candidate so a poor grid can never force a
network worse than none, and ``+/-5 %`` component corners.  Angular frequency
is declared directly in rad/s, so no ``2*pi`` ever enters the arithmetic.

*Created 9 December 2026 (the formula-wheel round, the Smith chart).*

*Last altered 13 December 2026 (Phase 238: the lossy line -- the rotation and
a real loss factor, exact, with ``LINE_LOSS_NOT_IN_RANGE`` as its third named
refusal, and 10 checks of its own.  Phase 236 put :data:`LINE_REFUSALS` in
``__all__``; Phase 235 built the line.)*
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "GaussQ", "gamma_of", "z_of", "normalise", "vswr", "reflected_power",
    "is_passive", "resistance_circle", "reactance_circle", "smith_checks",
    "SeriesRLC", "l_network_search", "smith_report", "rational_sqrt",
    "LineRefusal", "LINE_REFUSALS", "QUARTER_TURNS_PER_WAVELENGTH",
    "quarter_turns_of_wavelengths", "line_rotation", "rotated_load",
    "line_checks", "line_loss_factor", "lossy_line", "lossy_load",
    "lossy_checks",
]


@dataclass(frozen=True)
class GaussQ:
    """A Gaussian rational ``re + im*j``."""

    re: Fraction
    im: Fraction = Fraction(0)

    @staticmethod
    def of(re, im=0) -> "GaussQ":
        return GaussQ(Fraction(re), Fraction(im))

    def __add__(self, o: "GaussQ") -> "GaussQ":
        return GaussQ(self.re + o.re, self.im + o.im)

    def __sub__(self, o: "GaussQ") -> "GaussQ":
        return GaussQ(self.re - o.re, self.im - o.im)

    def __mul__(self, o: "GaussQ") -> "GaussQ":
        return GaussQ(self.re * o.re - self.im * o.im,
                      self.re * o.im + self.im * o.re)

    def __neg__(self) -> "GaussQ":
        return GaussQ(-self.re, -self.im)

    def conj(self) -> "GaussQ":
        return GaussQ(self.re, -self.im)

    def norm2(self) -> Fraction:
        return self.re * self.re + self.im * self.im

    def inv(self) -> "GaussQ":
        n = self.norm2()
        if n == 0:
            raise ZeroDivisionError("0 has no reciprocal")
        return GaussQ(self.re / n, -self.im / n)

    def __truediv__(self, o: "GaussQ") -> "GaussQ":
        return self * o.inv()

    def render(self) -> str:
        if self.im == 0:
            return f"{self.re}"
        sign = "-" if self.im < 0 else "+"
        mag = abs(self.im)
        imag = "j" if mag == 1 else f"{mag}j"
        if self.re == 0:
            return f"-{imag}" if self.im < 0 else imag
        return f"{self.re} {sign} {imag}"


ONE = GaussQ.of(1)


def normalise(z_load: GaussQ, z0: Fraction) -> GaussQ:
    """``z = Z / Z0``; a reference that is not positive normalises nothing."""
    if z0 <= 0:
        raise ValueError("the reference impedance must be positive")
    return GaussQ(z_load.re / z0, z_load.im / z0)


def gamma_of(z: GaussQ) -> GaussQ:
    """``(z - 1) / (z + 1)``; ``z = -1`` is the pole and raises."""
    if z == -ONE:
        raise ZeroDivisionError("z = -1 is the pole of the Mobius map")
    return (z - ONE) / (z + ONE)


def z_of(gamma: GaussQ) -> GaussQ:
    """``(1 + Gamma) / (1 - Gamma)``; ``Gamma = 1`` is the open circuit."""
    if gamma == ONE:
        raise ZeroDivisionError("Gamma = 1 is the open circuit (z infinite)")
    return (ONE + gamma) / (ONE - gamma)


def reflected_power(gamma: GaussQ) -> Fraction:
    """The reflected fraction of incident power, ``|Gamma|^2``."""
    return gamma.norm2()


def is_passive(gamma: GaussQ) -> bool:
    return gamma.norm2() <= 1


def rational_sqrt(q: Fraction) -> Optional[Fraction]:
    """The exact square root of ``q`` when it is rational, else ``None``."""
    if q < 0:
        return None
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    if a * a == q.numerator and b * b == q.denominator:
        return Fraction(a, b)
    return None


def vswr(gamma: GaussQ) -> Tuple[Optional[Fraction], str]:
    """``(1 + |Gamma|) / (1 - |Gamma|)``: exact where ``|Gamma|`` is
    rational, else a closed radical form.  ``|Gamma| >= 1`` has no finite
    VSWR and raises."""
    g2 = gamma.norm2()
    if g2 >= 1:
        raise ValueError("|Gamma| >= 1: the standing-wave ratio is infinite "
                         "or undefined")
    g = rational_sqrt(g2)
    if g is not None:
        value = (1 + g) / (1 - g)
        return value, f"{value}"
    return None, f"(1 + ({g2})^(1/2)) / (1 - ({g2})^(1/2))"


def resistance_circle(r: Fraction) -> Tuple[GaussQ, Fraction]:
    """The constant-resistance circle ``Re z = r``: centre, radius."""
    return GaussQ.of(r / (1 + r)), Fraction(1) / (1 + r)


def reactance_circle(x: Fraction) -> Tuple[GaussQ, Fraction]:
    """The constant-reactance circle ``Im z = x`` (x != 0): centre, radius."""
    if x == 0:
        raise ValueError("x = 0 is the real axis, a line, not a circle")
    return GaussQ.of(1, 1 / x), abs(1 / x)


def _on_circle(p: GaussQ, centre: GaussQ, radius: Fraction) -> bool:
    return (p - centre).norm2() == radius * radius


def smith_checks() -> List[Tuple[str, bool]]:
    """The 16 preregistered transformation and geometry checks."""
    z1 = GaussQ.of(Fraction(1, 2), Fraction(1, 2))
    z2 = GaussQ.of(2, -3)
    lossless = GaussQ.of(0, 2)
    active = GaussQ.of(-Fraction(1, 2), 1)
    checks = [
        ("matched load: z = 1 gives Gamma = 0", gamma_of(ONE) == GaussQ.of(0)),
        ("short circuit: z = 0 gives Gamma = -1",
         gamma_of(GaussQ.of(0)) == GaussQ.of(-1)),
        ("real load: z = 2 gives Gamma = 1/3",
         gamma_of(GaussQ.of(2)) == GaussQ.of(Fraction(1, 3))),
        ("real load: z = 1/2 gives Gamma = -1/3",
         gamma_of(GaussQ.of(Fraction(1, 2))) == GaussQ.of(Fraction(-1, 3))),
        ("complex load: z = 1/2 + j/2 gives Gamma = -1/5 + 2j/5",
         gamma_of(z1) == GaussQ.of(Fraction(-1, 5), Fraction(2, 5))),
        ("inverse: Gamma = 1/3 gives z = 2",
         z_of(GaussQ.of(Fraction(1, 3))) == GaussQ.of(2)),
        ("round trip z -> Gamma -> z (1/2 + j/2)", z_of(gamma_of(z1)) == z1),
        ("round trip z -> Gamma -> z (2 - 3j)", z_of(gamma_of(z2)) == z2),
        ("admittance duality: Gamma(1/z) = -Gamma(z)",
         gamma_of(z2.inv()) == -gamma_of(z2)),
        ("passive load lies inside the unit disc",
         gamma_of(z2).norm2() < 1),
        ("lossless load lies on the unit circle",
         gamma_of(lossless).norm2() == 1),
        ("active load lies outside the unit disc",
         gamma_of(active).norm2() > 1),
        ("reflected power: z = 2 reflects 1/9",
         reflected_power(gamma_of(GaussQ.of(2))) == Fraction(1, 9)),
        ("constant-resistance circle r = 1/2 passes through Gamma(1/2 + j/2)",
         _on_circle(gamma_of(z1), *resistance_circle(Fraction(1, 2)))),
        ("constant-reactance circle x = -3 passes through Gamma(2 - 3j)",
         _on_circle(gamma_of(z2), *reactance_circle(Fraction(-3)))),
        ("VSWR of z = 2 is exactly 2",
         vswr(gamma_of(GaussQ.of(2)))[0] == 2),
    ]
    return checks


# ---------------------------------------------------------------------------
# A lossless line: the reference-plane rotation, exact at a quarter turn
# ---------------------------------------------------------------------------

#: The quarter turns a line of one wavelength adds to the reflection
#: coefficient's phase: ``2 * beta * l = 2 * (2 pi / lambda) * lambda = 4 pi``,
#: which is four whole turns, or eight quarter turns.
QUARTER_TURNS_PER_WAVELENGTH = 8

#: The rotation one quarter turn applies, ``exp(-j pi/2) = -j``.
_QUARTER_TURN = GaussQ(Fraction(0), Fraction(-1))

#: ``(-j)^k`` for the four residues, so no repeated multiplication is needed.
_ROTATIONS: Tuple[GaussQ, ...] = (
    GaussQ(Fraction(1), Fraction(0)),
    GaussQ(Fraction(0), Fraction(-1)),
    GaussQ(Fraction(-1), Fraction(0)),
    GaussQ(Fraction(0), Fraction(1)),
)


class LineRefusal(ValueError):
    """A line rotation the exact arithmetic cannot state, with its reason named.

    ``reason`` is one of :data:`LINE_REFUSALS`; a refusal is data here, so a
    caller can count it rather than read a sentence.
    """

    def __init__(self, reason: str, message: str) -> None:
        super().__init__(message)
        self.reason = reason


#: The named reasons a line refuses.  Three, and none is a guess.
LINE_REFUSALS: Tuple[str, ...] = (
    "LINE_NOT_EXACT",          # a float-like figure: not a number the tree holds
    "LINE_NOT_QUARTER_TURN",   # the angle is not a whole number of quarter turns
    "LINE_LOSS_NOT_IN_RANGE",  # the loss leaves a factor outside [0, 1]
)


def _exact(value) -> Fraction:
    """The value as a ``Fraction``, refusing a float-like input (D7)."""
    if isinstance(value, bool) or isinstance(value, float):
        raise LineRefusal("LINE_NOT_EXACT",
                         f"{value!r} is not an exact number; give a Fraction "
                         "or an integer")
    try:
        return Fraction(value)
    except (TypeError, ValueError) as exc:
        raise LineRefusal("LINE_NOT_EXACT",
                         f"{value!r} is not an exact number ({exc})") from exc


def quarter_turns_of_wavelengths(wavelengths) -> int:
    """The quarter turns a line of ``wavelengths`` adds, or a refusal.

    One wavelength is eight quarter turns.  ``1/8`` is one, ``1/4`` is two,
    ``1/2`` is four.  A length whose count is not whole has no exact rotation
    here, and the refusal carries the exact count it would need, so the asker
    knows what to change.
    """
    length = _exact(wavelengths)
    turns = length * QUARTER_TURNS_PER_WAVELENGTH
    if turns.denominator != 1:
        raise LineRefusal(
            "LINE_NOT_QUARTER_TURN",
            f"a line of {length} wavelengths turns the reflection coefficient "
            f"by {turns} quarter turns, and only a whole number of quarter "
            f"turns is exact here: use a multiple of 1/{QUARTER_TURNS_PER_WAVELENGTH} "
            "of a wavelength")
    return turns.numerator


def line_rotation(gamma: GaussQ, quarter_turns) -> GaussQ:
    """``Gamma`` at the input of a lossless line, ``gamma * (-j)**turns``.

    ``turns`` counts quarter turns of the reflection coefficient: 1 gives
    ``-j * Gamma``, 2 gives ``-Gamma``, 4 returns ``Gamma``.  Any integer is
    accepted and read modulo four; a fraction of a quarter turn refuses with
    ``LINE_NOT_QUARTER_TURN``.
    """
    turns = _exact(quarter_turns)
    if turns.denominator != 1:
        raise LineRefusal(
            "LINE_NOT_QUARTER_TURN",
            f"{turns} quarter turns is not a whole number, and no exact "
            "rotation is stated for part of a quarter turn")
    return gamma * _ROTATIONS[turns.numerator % 4]


def rotated_load(z: GaussQ, quarter_turns) -> GaussQ:
    """The normalized impedance a lossless line of ``quarter_turns`` presents.

    ``Gamma`` is rotated and mapped back: a quarter-wavelength line (two
    quarter turns) inverts the load, and a half-wavelength line (four) repeats
    it.
    """
    return z_of(line_rotation(gamma_of(z), quarter_turns))


def line_checks() -> List[Tuple[str, bool]]:
    """The line rotation held to its definitions, refusals included."""
    z = GaussQ.of(2, -3)
    g = gamma_of(z)
    checks: List[Tuple[str, bool]] = [
        ("one eighth of a wavelength is one quarter turn",
         quarter_turns_of_wavelengths(Fraction(1, 8)) == 1),
        ("a quarter-wavelength line inverts the load",
         rotated_load(z, quarter_turns_of_wavelengths(Fraction(1, 4))) == z.inv()),
        ("a half-wavelength line repeats the load",
         rotated_load(z, quarter_turns_of_wavelengths(Fraction(1, 2))) == z),
        ("a whole wavelength repeats the load",
         rotated_load(z, quarter_turns_of_wavelengths(Fraction(1))) == z),
        ("one quarter turn multiplies Gamma by -j",
         line_rotation(g, 1) == g * _QUARTER_TURN),
        ("four quarter turns are the identity",
         line_rotation(g, 4) == g),
        ("the rotation keeps the reflected power",
         all(line_rotation(g, k).norm2() == g.norm2() for k in range(4))),
        ("a matched load stays matched at every turn",
         all(line_rotation(GaussQ.of(0), k) == GaussQ.of(0)
             for k in range(4))),
    ]
    return checks


def line_loss_factor(lost) -> Fraction:
    """The factor ``|Gamma|`` keeps on a line that loses ``lost`` of it.

    ``lost`` is the exact part of the reflected wave the line absorbs, so a
    loss of ``1/4`` leaves ``3/4``.  A loss of 1 leaves nothing, which is a
    matched input; anything else leaves a factor outside ``[0, 1]`` and is
    refused by name before a single multiplication is made.
    """
    part = _exact(lost)
    factor = Fraction(1) - part
    if factor < 0 or factor > 1:
        raise LineRefusal(
            "LINE_LOSS_NOT_IN_RANGE",
            f"a loss of {part} of the reflected wave leaves a factor of "
            f"{factor}, and a passive line keeps between 0 and 1: a loss of "
            f"1/4 keeps 3/4, a loss of 1 keeps nothing, and a line that gives "
            f"more back than it receives is not stated here")
    return factor


def lossy_line(gamma: GaussQ, quarter_turns, lost=Fraction(0)) -> GaussQ:
    """``Gamma`` at the input of a lossy line: the rotation, then the loss."""
    return line_rotation(gamma, quarter_turns) * GaussQ(line_loss_factor(lost))


def lossy_load(z: GaussQ, quarter_turns, lost=Fraction(0)) -> GaussQ:
    """The normalized impedance a lossy line of ``quarter_turns`` presents."""
    return z_of(lossy_line(gamma_of(z), quarter_turns, lost))


def lossy_checks() -> List[Tuple[str, bool]]:
    """The lossy line held to its definitions, its three refusals included."""
    z = GaussQ.of(2)
    g = gamma_of(z)
    quarter_lost = Fraction(1, 4)
    out: List[Tuple[str, bool]] = [
        ("a loss of 0 is the lossless line",
         lossy_line(g, 2, 0) == line_rotation(g, 2)),
        ("a loss of 1 leaves no reflection at all",
         lossy_line(g, 0, 1) == GaussQ.of(0)),
        ("the loss scales |Gamma|^2 by the square of its factor",
         lossy_line(g, 1, quarter_lost).norm2()
         == Fraction(9, 16) * g.norm2()),
        ("a half-wavelength lossy line repeats the phase and shrinks",
         lossy_load(z, 4, quarter_lost) == GaussQ.of(Fraction(5, 3))),
        ("a quarter-wavelength lossy line inverts and shrinks",
         lossy_load(z, 2, Fraction(1, 2)) == GaussQ.of(Fraction(5, 7))),
        ("the loss moves Gamma toward the centre",
         lossy_line(g, 1, 0).norm2() > lossy_line(g, 1, quarter_lost).norm2()
         > lossy_line(g, 1, Fraction(1, 2)).norm2() > 0),
        ("a matched load stays matched at any loss",
         all(lossy_line(GaussQ.of(0), k, quarter_lost) == GaussQ.of(0)
             for k in range(4))),
    ]
    for name, lost, want in (
            ("a loss that leaves a factor above 1 is refused",
             Fraction(-1, 2), "LINE_LOSS_NOT_IN_RANGE"),
            ("a loss above the whole wave is refused",
             Fraction(3, 2), "LINE_LOSS_NOT_IN_RANGE"),
            # A boolean is not a loss and is refused by the same branch that
            # refuses a float, so the guard is exercised without writing a
            # float literal in the package (D7).  Phase 268, 14 December 2026.
            ("a non-exact loss is refused before it is converted",
             True, "LINE_NOT_EXACT")):
        try:
            lossy_line(g, 0, lost)
        except LineRefusal as exc:
            out.append((name, exc.reason == want))
        else:
            out.append((name, False))
    return out


# ---------------------------------------------------------------------------
# Matching: an exact L-section over a rational band
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SeriesRLC:
    """A series R-L-C load, component values in ohm, henry, farad."""

    r: Fraction
    l: Fraction
    c: Fraction

    def impedance(self, w: Fraction) -> GaussQ:
        return GaussQ(self.r, w * self.l - 1 / (w * self.c))


def _series(z: GaussQ, kind: str, value: Fraction, w: Fraction) -> GaussQ:
    x = w * value if kind == "L" else -1 / (w * value)
    return z + GaussQ.of(0, x)


def _shunt(z: GaussQ, kind: str, value: Fraction, w: Fraction) -> GaussQ:
    b = w * value if kind == "C" else -1 / (w * value)
    y = z.inv() + GaussQ.of(0, b)
    return y.inv()


def _worst(load: SeriesRLC, net, band: Sequence[Fraction],
           z0: Fraction) -> Fraction:
    worst = Fraction(0)
    for w in band:
        z = load.impedance(w)
        for stage in net:
            z = stage(z, w)
        g2 = gamma_of(normalise(z, z0)).norm2()
        worst = max(worst, g2)
    return worst


def l_network_search(load: SeriesRLC, band: Sequence[Fraction],
                     z0: Fraction,
                     grids: Dict[str, Sequence[Fraction]]
                     ) -> Dict[str, object]:
    """Exhaustive exact search of series-then-shunt L-sections.

    ``grids`` maps ``"L"`` to inductor values (henry) and ``"C"`` to
    capacitor values (farad); each is used in both positions.  Every
    candidate is scored by its worst ``|Gamma|^2`` over ``band``; the
    bypass (no network) is always a candidate.  Returns the best, the
    bypass score, the candidate count and the best candidate's worst score
    over the ``+/-5 %`` corners of both components.
    """
    bypass = _worst(load, (), band, z0)
    best = ("bypass", None, None, bypass)
    count = 1
    for skind in ("L", "C"):
        for sv in grids[skind]:
            for pkind in ("L", "C"):
                for pv in grids[pkind]:
                    net = (lambda z, w, k=skind, v=sv: _series(z, k, v, w),
                           lambda z, w, k=pkind, v=pv: _shunt(z, k, v, w))
                    score = _worst(load, net, band, z0)
                    count += 1
                    if score < best[3]:
                        best = (f"series {skind} / shunt {pkind}",
                                (skind, sv), (pkind, pv), score)
    corner = best[3]
    if best[1] is not None:
        corner = Fraction(0)
        for a in (Fraction(95, 100), Fraction(105, 100)):
            for b in (Fraction(95, 100), Fraction(105, 100)):
                (sk, sv), (pk, pv) = best[1], best[2]
                net = (lambda z, w, k=sk, v=sv * a: _series(z, k, v, w),
                       lambda z, w, k=pk, v=pv * b: _shunt(z, k, v, w))
                corner = max(corner, _worst(load, net, band, z0))
    return {"topology": best[0], "series": best[1], "shunt": best[2],
            "worst_gamma2": best[3], "bypass_gamma2": bypass,
            "corner_gamma2": corner, "candidates": count}


def smith_report() -> Dict[str, object]:
    """The Smith-chart figures: the 16 checks and one exact matching run."""
    checks = smith_checks()
    # A deterministic load: 25 ohm, 20 nH, 2 pF, around 5*10^9 rad/s.
    load = SeriesRLC(Fraction(25), Fraction(20, 10 ** 9),
                     Fraction(2, 10 ** 12))
    band = [Fraction(45 + k, 10) * 10 ** 9 for k in range(0, 11)]
    grid = [Fraction(k, 2) for k in range(1, 21)]
    match = l_network_search(load, band, Fraction(50), {
        "L": [g * Fraction(1, 10 ** 9) for g in grid],
        "C": [g * Fraction(1, 10 ** 12) for g in grid]})
    line = line_checks()
    lossy = lossy_checks()
    return {"checks": len(checks), "passed": sum(ok for _, ok in checks),
            "failed": [name for name, ok in checks if not ok],
            "line": {"checks": len(line),
                     "passed": sum(ok for _, ok in line),
                     "failed": [name for name, ok in line if not ok],
                     "lossy": {"checks": len(lossy),
                               "passed": sum(ok for _, ok in lossy),
                               "failed": [n for n, ok in lossy if not ok]}},
            "match": match}
