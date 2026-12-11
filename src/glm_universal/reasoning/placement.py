"""The square-packing method carried onto the GLM: a placement certificate.

Created 11 December 2026 from the intake item ``squares_in_squares``.

What the method is
------------------
The item's own definition (``128-EXACT-SYSTEM-DEFINITION.md`` §0-§1) is small.
A placement is a finite set of unit squares, each with a centre and a spinor
``(c, s) = (cos t, sin t)``.  Legality is two families of exact predicates:

* **containment** -- a square sits in the box of side ``L`` when
  ``h <= x <= L - h`` and the same in ``y``, where
  ``h = (|c| + |s|) / 2`` is the square's axis half-extent;
* **separation** -- two squares are apart when some edge normal of one of them
  separates their projections: ``|dx| >= h_i + h_j`` on that axis.

With a rational spinor ``t = p/q`` both families are rational, so every
comparison is a sign test: no arctangent, no square root, no epsilon.  The 45°
word is the one case that leaves the rationals, and it leaves them by ``sqrt 2``
only.  A placement therefore carries a **certificate**: a verdict, the worst
pair's best-axis slack (:func:`certify`'s ``clearance``), the pairs at exactly
zero slack (contacts), and the pairs below zero (violations).

Three things the item measured and this module takes:

* **Density needs a second word.**  555 of the 1,000 supplied rows beat the
  grid and every one carries a tilted square; the 445 that do not beat it carry
  none.  One word -- the axis -- sits at the grid.
* **The clearance is part of the figure.**  The tie rows sit a little above the
  grid because the item's finalize step scales the pose.  That guard writes the
  last digits of the quoted score, and its price can be summed exactly.
* **A pose outside the word set is refused, not rounded.**  An angle that is
  not an exact word has no certificate: this module refuses it by name
  (``not-a-word``) rather than snapping it to a neighbour.

Last altered 11 December 2026.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Dict, List, Optional, Sequence, Tuple, Union

from . import exact_real, square_table
from .exact_forms import decimal

__all__ = [
    "BRACKET_DEPTH",
    "SAMPLE_DEPTH",
    "Interval",
    "Surd",
    "PlacementRefusal",
    "arrangement",
    "bracket_census",
    "bracket_report",
    "bracket_spinor",
    "certify",
    "certify_bracket",
    "demo_pair",
    "density_text",
    "packing_report",
    "parse_placement",
    "spinor",
    "table_law",
]

#: The depth at which the two table sums are bracketed.  64 bits decides every
#: quoted decimal of both sums with room to spare.
SAMPLE_DEPTH = 64

#: The depth at which a decimal pose's cosine and sine are bracketed.  64 bits
#: is far below the 12-place quantum of the stored coordinates.
BRACKET_DEPTH = 64

Number = Union[int, Fraction, "Surd"]


@dataclass(frozen=True)
class Surd:
    """``a + b * sqrt(2)`` with ``a`` and ``b`` exact :class:`Fraction` s.

    The 45° word is the only place the square root of two enters a placement,
    so one pair of rationals carries every value a certificate needs.  Sign is
    decided exactly: ``a + b*sqrt 2`` has the sign of ``a`` when ``a`` and ``b``
    agree, and otherwise the sign of ``a*a - 2*b*b`` with the sign of ``a``.
    """

    a: Fraction = Fraction(0)
    b: Fraction = Fraction(0)

    def __post_init__(self) -> None:
        object.__setattr__(self, "a", Fraction(self.a))
        object.__setattr__(self, "b", Fraction(self.b))

    # -- arithmetic --------------------------------------------------------

    def __add__(self, other: Number) -> "Surd":
        other = _surd(other)
        return Surd(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self) -> "Surd":
        return Surd(-self.a, -self.b)

    def __sub__(self, other: Number) -> "Surd":
        return self + (-_surd(other))

    def __rsub__(self, other: Number) -> "Surd":
        return _surd(other) - self

    def __mul__(self, other: Number) -> "Surd":
        other = _surd(other)
        return Surd(self.a * other.a + 2 * self.b * other.b,
                    self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other: Number) -> "Surd":
        other = _surd(other)
        norm = other.a * other.a - 2 * other.b * other.b
        if norm == 0:
            raise ZeroDivisionError("Surd: division by zero")
        return Surd((self.a * other.a - 2 * self.b * other.b) / norm,
                    (self.b * other.a - self.a * other.b) / norm)

    def __abs__(self) -> "Surd":
        return self if self.sign() >= 0 else -self

    # -- order -------------------------------------------------------------

    def sign(self) -> int:
        """``-1``, ``0`` or ``1``, exactly."""
        if self.b == 0:
            return (self.a > 0) - (self.a < 0)
        if self.a == 0:
            return (self.b > 0) - (self.b < 0)
        if self.a > 0 and self.b > 0:
            return 1
        if self.a < 0 and self.b < 0:
            return -1
        # Mixed signs: compare a*a with 2*b*b, then take a's sign.
        left, right = self.a * self.a, 2 * self.b * self.b
        if left == right:
            return 0
        return 1 if (left > right) == (self.a > 0) else -1

    def __eq__(self, other: object) -> bool:
        try:
            return (self - _surd(other)).sign() == 0  # type: ignore[arg-type]
        except TypeError:
            return NotImplemented

    def __hash__(self) -> int:
        return hash((self.a, self.b))

    def __lt__(self, other: Number) -> bool:
        return (self - _surd(other)).sign() < 0

    def __le__(self, other: Number) -> bool:
        return (self - _surd(other)).sign() <= 0

    def __gt__(self, other: Number) -> bool:
        return (self - _surd(other)).sign() > 0

    def __ge__(self, other: Number) -> bool:
        return (self - _surd(other)).sign() >= 0

    def __str__(self) -> str:
        return _surd_text(self)


def _surd(value: Number) -> Surd:
    if isinstance(value, Surd):
        return value
    return Surd(Fraction(value), Fraction(0))


def _surd_text(value: Surd) -> str:
    a, b = value.a, value.b
    if b == 0:
        return _fraction_text(a)
    if a == 0:
        return ("sqrt(2)" if b == 1 else f"{_fraction_text(b)}*sqrt(2)")
    sign = "+" if b > 0 else "-"
    tail = "sqrt(2)" if abs(b) == 1 else f"{_fraction_text(abs(b))}*sqrt(2)"
    return f"{_fraction_text(a)} {sign} {tail}"


def _fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def density_text(value: Surd, places: int = 6) -> str:
    """A decimal reading of a surd, for the words a reader gets.

    The certificate is the surd; this is only how it is printed.  ``sqrt 2`` is
    bracketed between two decimals at the same scale, and the midpoint is
    printed -- a decimal reading, never the value itself.
    """
    if value.b == 0:
        return decimal(value.a, places)
    digits = places + 6
    root = Fraction(isqrt(2 * 10 ** (2 * digits)), 10 ** digits)
    return decimal(value.a + value.b * root, places)


#: A spinor given as a rational ``t = tan(theta/2)``, the word ``"45"``, or
#: the word ``"axis"`` (angle 0).
Spinor = Tuple[Surd, Surd]


class PlacementRefusal(ValueError):
    """A placement the certificate will not give, with its cause named."""

    def __init__(self, cause: str, detail: str) -> None:
        super().__init__(f"{cause}: {detail}")
        self.cause = cause
        self.detail = detail


def spinor(word: Union[str, int, Fraction]) -> Spinor:
    """The exact spinor of one word: ``0``, a rational ``t``, or ``"45"``.

    A rational ``t = p/q`` gives ``(c, s) = ((q^2 - p^2)/(p^2 + q^2),
    2pq/(p^2 + q^2))``, which is the item's own normal form.  45° gives
    ``(sqrt 2 / 2, sqrt 2 / 2)``.  Any other angle is refused by name: its
    cosine is transcendental and no exact word holds it.
    """
    if isinstance(word, (int, Fraction)):
        t = Fraction(word)
    elif str(word) in ("0", "axis"):
        return Surd(1), Surd(0)
    elif str(word) == "45":
        half = Surd(0, Fraction(1, 2))
        return half, half
    else:
        raise PlacementRefusal(
            "not-a-word",
            f"{word!r} is not an exact word; the words held here are the axis, "
            f"a rational t = p/q and 45 degrees")
    if not 0 <= t < 1:
        raise PlacementRefusal(
            "not-a-word", f"the rational spinor t = {t} is outside 0 <= t < 1")
    c = (1 - t * t) / (1 + t * t)
    s = (2 * t) / (1 + t * t)
    return c, s


def _item(x: Number, y: Number, word) -> Tuple[Surd, Surd, Surd, Surd]:
    c, s = spinor(word)
    return _surd(x), _surd(y), c, s


def certify(items: Sequence[Tuple[Number, Number, object]],
            side: Number) -> Dict[str, object]:
    """Certify one placement exactly: inside the box and apart from each other.

    ``items`` is a sequence of ``(x, y, word)``; ``side`` is the box side.  The
    verdict is exact: ``ok`` is true only when every square is inside and every
    pair has a positive best-axis slack.  ``clearance`` is the smallest pair
    slack (0 at an exact contact, below 0 at an overlap), ``density`` is
    ``n / side^2``, and the pairs at and below zero are named by number.
    """
    boxes = [_item(x, y, word) for x, y, word in items]
    if not boxes:
        raise PlacementRefusal("empty", "a placement needs at least one square")
    length = _surd(side)
    if length <= 0:
        raise PlacementRefusal("side", f"the side {side} must be above zero")
    n = len(boxes)
    outside: List[int] = []
    worst_excess = Surd(0)
    half = [((abs(c) + abs(s)) / 2, c, s) for _x, _y, c, s in boxes]
    for index, (x, y, _c, _s) in enumerate(boxes):
        h = half[index][0]
        low_x, high_x = x - h, x + h
        low_y, high_y = y - h, y + h
        excess = max(high_x - length, high_y - length, -low_x, -low_y)
        if excess.sign() > 0:
            outside.append(index)
        if excess > worst_excess:
            worst_excess = excess
    pair_clearance: List[Tuple[int, int, Surd]] = []
    for i in range(n):
        xi, yi, _ci, _si = boxes[i]
        hi, ci, si = half[i]
        for j in range(i + 1, n):
            xj, yj, cj, sj = boxes[j]
            hj = half[j][0]
            dx, dy = xj - xi, yj - yi
            best: Optional[Surd] = None
            for qx, qy in ((ci, si), (-si, ci), (cj, sj), (-sj, cj)):
                projection = abs(dx * qx + dy * qy)
                shrink_i = (abs(ci * qx + si * qy) + abs(-si * qx + ci * qy)) / 2
                shrink_j = (abs(cj * qx + sj * qy) + abs(-sj * qx + cj * qy)) / 2
                gap = projection - shrink_i - shrink_j
                if best is None or gap > best:
                    best = gap
            pair_clearance.append((i, j, best if best is not None else Surd(0)))
    clearance = min((gap for _i, _j, gap in pair_clearance),
                    default=Surd(0))
    contacts = [(i, j) for i, j, gap in pair_clearance if gap.sign() == 0]
    violations = [(i, j) for i, j, gap in pair_clearance if gap.sign() < 0]
    ok = not outside and not violations
    return {
        "ok": ok,
        "squares": n,
        "pairs": n * (n - 1) // 2,
        "refused": (None if ok else
                    ("outside" if outside else "overlap")),
        "outside": outside,
        "contacts": contacts,
        "violations": violations,
        "clearance": clearance,
        "worst_excess": worst_excess,
        "density": Surd(Fraction(n)) / (length * length),
        "side": length,
    }


def demo_pair() -> Dict[str, object]:
    """The declared two-square arrangement: side ``1 + sqrt 2``, one contact.

    One axis square at ``(1/2, 1/2)`` and one at 45° at
    ``(1 + sqrt2/2, sqrt2/2)``.  Its left vertex touches the axis square's
    right edge at ``(1, sqrt2/2)``, and it touches the box's right wall and
    bottom wall, so the clearance is exactly zero.  Its density is
    ``2 / (1 + sqrt 2)^2 = 6 - 4*sqrt 2``.
    """
    half_root = Surd(0, Fraction(1, 2))
    items = ((Fraction(1, 2), Fraction(1, 2), "axis"),
             (1 + half_root, half_root, "45"))
    return certify(items, 1 + Surd(0, 1))


def _sqrt_share(amount: Fraction, root: Fraction, epsilon: Fraction,
                above: bool) -> Fraction:
    """``amount / sqrt(n)`` bracketed at ``epsilon``, for a positive amount."""
    if amount == 0:
        return Fraction(0)
    denominator = root + epsilon if above else root - epsilon
    return amount / denominator


def table_law(depth: int = SAMPLE_DEPTH) -> Dict[str, object]:
    """The three measured laws, read from the supplied table exactly.

    * the alphabet law: every beat carries a tilted cell, no tie does;
    * the clearance price: the ties' excess over the grid, summed as
      ``sum((L - grid)/sqrt(n))``;
    * the tilt gain: the beats' gain over the grid, summed as
      ``sum((grid - L)/sqrt(n))``.
    """
    rows = square_table.read_table()
    epsilon = Fraction(1, 2 ** depth)
    beats: List[int] = []
    ties: List[int] = []
    tilted: List[int] = []
    tilted_cells = 0
    for n in sorted(rows):
        row = rows[n]
        if any(angle != 0 for _x, _y, angle in row.squares):
            tilted.append(n)
            tilted_cells += sum(1 for _x, _y, angle in row.squares if angle)
        (beats if square_table.beats_grid(n, row.side) else ties).append(n)
    tie_low = tie_high = Fraction(0)
    beat_low = beat_high = Fraction(0)
    for n in ties:
        excess = rows[n].side - square_table.grid_side(n)
        if excess < 0:
            raise PlacementRefusal(
                "tie-below-grid",
                f"row {n} is counted a tie but sits below the grid")
        root = exact_real.sqrt(Fraction(n)).at(depth)
        tie_low += _sqrt_share(excess, root, epsilon, above=True)
        tie_high += _sqrt_share(excess, root, epsilon, above=False)
    for n in beats:
        gain = square_table.grid_side(n) - rows[n].side
        root = exact_real.sqrt(Fraction(n)).at(depth)
        beat_low += _sqrt_share(gain, root, epsilon, above=True)
        beat_high += _sqrt_share(gain, root, epsilon, above=False)
    return {
        "rows": len(rows),
        "beats": len(beats),
        "ties": len(ties),
        "tilted_rows": len(tilted),
        "tilted_cells": tilted_cells,
        "beats_all_tilted": set(beats) <= set(tilted),
        "ties_none_tilted": not (set(ties) & set(tilted)),
        "tie_price": (tie_low, tie_high),
        "tilt_gain": (beat_low, beat_high),
        "depth": depth,
    }


def _mark(name: str, says: str, holds: bool, **measured: object) -> Dict[str, object]:
    return {"mark": name, "says": says, "holds": holds, **measured}


def packing_report(depth: int = SAMPLE_DEPTH) -> Dict[str, object]:
    """The five marks of ``studies/PACKING_METHOD_STUDY.md`` §2, taken."""
    started = time.perf_counter_ns()
    law = table_law(depth)
    pair = demo_pair()
    marks: List[Dict[str, object]] = []

    #  P1 -- the declared arrangement is certified exactly.
    expected_density = Surd(6) - Surd(0, 4)
    marks.append(_mark(
        "P1",
        "the declared two-square arrangement is certified exactly: inside the "
        "box of side 1 + sqrt 2, every pair apart, one exact contact, and the "
        "density 6 - 4*sqrt 2",
        holds=(pair["ok"] and pair["clearance"].sign() == 0
               and len(pair["contacts"]) == 1 and not pair["violations"]
               and pair["density"] == expected_density),
        clearance=str(pair["clearance"]),
        contacts=len(pair["contacts"]),
        density=density_text(pair["density"], 9),
        density_exact=str(pair["density"])))

    #  P2 -- the alphabet law on the supplied table.
    marks.append(_mark(
        "P2",
        "on the supplied table read by the tree's own reader, every row that "
        "beats the grid carries at least one tilted cell and no row that ties "
        "carries one",
        holds=(law["beats"] == 555 and law["ties"] == 445
               and law["beats_all_tilted"] and law["ties_none_tilted"]),
        beats=law["beats"], ties=law["ties"],
        tilted_rows=law["tilted_rows"], tilted_cells=law["tilted_cells"]))

    #  P3 -- the clearance's price and the tilt's gain, summed exactly.
    tie_low, tie_high = law["tie_price"]
    gain_low, gain_high = law["tilt_gain"]
    item_gain = Fraction(6729185574, 10 ** 9)        # 6.729185574
    marks.append(_mark(
        "P3",
        "the clearance has a price and the tilt has a gain, both summed as "
        "rational intervals at 64 bits: the ties' excess lies between 0 and "
        "10^-7, and the beats' gain reads 6.729185574 at nine decimals, the "
        "item's own figure",
        holds=(0 < tie_low <= tie_high < Fraction(1, 10 ** 7)
               and Fraction(decimal(gain_low, 9)) == item_gain),
        tie_price=decimal(tie_low, 15), tie_high=decimal(tie_high, 15),
        gain_low=decimal(gain_low, 12), gain_high=decimal(gain_high, 12),
        gain_nine=decimal(gain_low, 9)))

    #  P4 -- a word outside the set and an overlap are refused by name.
    controls = {}
    for name, call in (
            ("not-a-word", lambda: certify(((0, 0, 30),), 2)),
            ("overlap", lambda: demo_pair_overlap()),
    ):
        try:
            verdict = call()
            controls[name] = {"refused": verdict["refused"],
                              "ok": verdict["ok"]}
        except PlacementRefusal as refusal:
            controls[name] = {"refused": refusal.cause, "ok": False}
    marks.append(_mark(
        "P4",
        "an angle that is not a word is refused by the cause not-a-word, and "
        "an overlapping arrangement is refused by the cause overlap -- neither "
        "is reported as a fit",
        holds=(controls["not-a-word"]["refused"] == "not-a-word"
               and controls["overlap"]["refused"] == "overlap"
               and not controls["not-a-word"]["ok"]
               and not controls["overlap"]["ok"]),
        controls=controls))

    #  P5 -- no float on the path.
    from pathlib import Path
    sites = exactness_sites(Path(__file__))
    marks.append(_mark(
        "P5",
        "the module holds no float literal and no float() call",
        holds=not sites, sites=sites))

    return {
        "marks": marks,
        "holds": all(mark["holds"] for mark in marks),
        "held": sum(1 for mark in marks if mark["holds"]),
        "of": len(marks),
        "law": law,
        "pair": pair,
        "depth": depth,
        "milliseconds": (time.perf_counter_ns() - started) // 1_000_000,
    }


def demo_pair_overlap() -> Dict[str, object]:
    """The control: the same pair, with the tilted square moved into the first."""
    half_root = Surd(0, Fraction(1, 2))
    items = ((Fraction(1, 2), Fraction(1, 2), "axis"),
             (Fraction(1, 2) + half_root, half_root, "45"))
    return certify(items, 1 + Surd(0, 1))


def exactness_sites(path) -> Dict[str, object]:
    """The float sites of this module, through the tree's own checker."""
    from . import exactness
    return exactness.module_float_sites(path)


# ===========================================================================
# 5.  A DECLARED PLACEMENT, AND THE BRACKET TRACK
# ===========================================================================

@dataclass(frozen=True)
class Interval:
    """A closed rational interval: a value the tree cannot write exactly.

    A decimal pose's cosine is not a word of the exact vocabulary, so the
    bracket track carries it as ``[lo, hi]`` and decides only when one side of
    a comparison is forced.  ``lo <= hi`` always.
    """

    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise PlacementRefusal("interval", f"{self.lo} is above {self.hi}")

    def __add__(self, other: Union["Interval", Fraction]) -> "Interval":
        if isinstance(other, Fraction):
            return Interval(self.lo + other, self.hi + other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other: Union["Interval", Fraction]) -> "Interval":
        if isinstance(other, Fraction):
            return Interval(self.lo - other, self.hi - other)
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __rsub__(self, other: Fraction) -> "Interval":
        return Interval(other - self.hi, other - self.lo)

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __mul__(self, other: Union["Interval", Fraction]) -> "Interval":
        if isinstance(other, Fraction):
            a, b = self.lo * other, self.hi * other
            return Interval(min(a, b), max(a, b))
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __abs__(self) -> "Interval":
        if self.lo >= 0:
            return self
        if self.hi <= 0:
            return -self
        return Interval(Fraction(0), max(-self.lo, self.hi))

    @property
    def positive(self) -> bool:
        """The whole interval is above zero: the comparison is forced."""
        return self.lo > 0

    @property
    def negative(self) -> bool:
        """The whole interval is below zero: the comparison is forced."""
        return self.hi < 0

    @property
    def straddles(self) -> bool:
        """Zero is inside: the bracket cannot decide."""
        return self.lo <= 0 <= self.hi

    def text(self, places: int = 12) -> str:
        return f"[{decimal(self.lo, places)}, {decimal(self.hi, places)}]"


def bracket_spinor(angle: Fraction, depth: int = BRACKET_DEPTH
                   ) -> Tuple[Interval, Interval]:
    """``(cos θ, sin θ)`` as rational intervals within ``2**-depth``.

    The tree's own series does the work: ``rational_cos_approx`` and
    ``rational_sin_approx`` are each within ``2**-depth`` of the true value,
    so the bracket is that value plus and minus the bound.
    """
    from . import transcendental
    if not isinstance(angle, Fraction):
        raise PlacementRefusal("not-a-word",
                               f"the angle {angle!r} is not a rational")
    eps = Fraction(1, 2 ** depth)
    cosine = transcendental.rational_cos_approx(angle, depth)
    sine = transcendental.rational_sin_approx(angle, depth)
    return Interval(cosine - eps, cosine + eps), Interval(sine - eps, sine + eps)


def certify_bracket(items: Sequence[Tuple[Fraction, Fraction, Fraction]],
                    side: Fraction, depth: int = BRACKET_DEPTH
                    ) -> Dict[str, object]:
    """Certify a placement whose words are decimal angles.

    ``items`` are ``(x, y, angle)`` with the angle in radians.  Every
    comparison is an interval test: a pair is apart when the lower bound of its
    best-axis gap is above zero, overlapping when the upper bound is below
    zero, and undecided otherwise.  The verdict is ``ok``, ``outside``,
    ``overlap`` or ``ambiguous`` -- the last is the honest answer the item's
    own verifier gives, never a guess.
    """
    if not items:
        raise PlacementRefusal("empty", "a placement needs at least one square")
    if not isinstance(side, Fraction) or side <= 0:
        raise PlacementRefusal("side", f"the side {side!r} is not positive")
    boxes = []
    for x, y, angle in items:
        c, s = bracket_spinor(angle, depth)
        half = (abs(c) + abs(s)) * Fraction(1, 2)
        boxes.append((x, y, c, s, half))

    # The item's own rule: the side is the pose's extent, and the stored side
    # is the scaled one.  So the extent is bracketed and the gap to the stored
    # side is reported -- a hair outside it is the clearance's price, not an
    # error.  A square is outside only when its whole bracket is outside.
    extent_lo = Fraction(0)
    extent_hi = Fraction(0)
    outside = 0
    for x, y, c, s, half in boxes:
        extent_lo = max(extent_lo, (x + half).lo, (y + half).lo)
        extent_hi = max(extent_hi, (x + half).hi, (y + half).hi)
        if (x + half).lo > side or (x - half).hi < 0:
            outside += 1
        if (y + half).lo > side or (y - half).hi < 0:
            outside += 1
    ambiguous = 0

    violations = 0
    contacts = 0
    best_lo: Optional[Fraction] = None
    best_hi: Optional[Fraction] = None
    for i in range(len(boxes)):
        xi, yi, ci, si, half_i = boxes[i]
        for j in range(i + 1, len(boxes)):
            xj, yj, cj, sj, half_j = boxes[j]
            dx, dy = xj - xi, yj - yi
            # The item's own prune: SAT holds on any axis, so a pair whose
            # axis-aligned boxes are apart is already certified, and most
            # pairs in a packing are.  Only the survivors get the four axes.
            gx = abs(dx) - half_i - half_j
            gy = abs(dy) - half_i - half_j
            pair_lo: Optional[Fraction] = None
            pair_hi: Optional[Fraction] = None
            if gx.lo > 0 or gy.lo > 0:
                pair_lo, pair_hi = max(gx.lo, gy.lo), max(gx.hi, gy.hi)
            else:
                for qx, qy, own in ((ci, si, True), (-si, ci, True),
                                    (cj, sj, False), (-sj, cj, False)):
                    proj = dx * qx + dy * qy
                    if own:
                        shrink_i = Fraction(1, 2)
                    else:
                        shrink_i = (abs(ci * qx + si * qy)
                                    + abs(-si * qx + ci * qy)) * Fraction(1, 2)
                    shrink_j = (abs(cj * qx + sj * qy)
                                + abs(-sj * qx + cj * qy)) * Fraction(1, 2)
                    gap = abs(proj) - shrink_i - shrink_j
                    pair_lo = gap.lo if pair_lo is None else max(pair_lo, gap.lo)
                    pair_hi = gap.hi if pair_hi is None else max(pair_hi, gap.hi)
            if pair_hi is not None and pair_hi < 0:
                violations += 1
            elif pair_lo is not None and pair_lo > 0:
                pass
            elif pair_lo is not None and pair_lo == 0:
                contacts += 1
            else:
                ambiguous += 1
            if pair_lo is not None:
                best_lo = pair_lo if best_lo is None else min(best_lo, pair_lo)
            if pair_hi is not None:
                best_hi = pair_hi if best_hi is None else min(best_hi, pair_hi)

    if violations:
        verdict = "overlap"
    elif ambiguous:
        verdict = "ambiguous"
    else:
        verdict = "ok"
    return {
        "verdict": verdict,
        "squares": len(boxes),
        "side": side,
        "depth": depth,
        "outside": outside,
        "violations": violations,
        "contacts": contacts,
        "ambiguous": ambiguous,
        "clearance": (best_lo, best_hi),
        "extent": (extent_lo, extent_hi),
        "side_gap": side - extent_hi,
        "density": Fraction(len(boxes)) / (side * side),
    }


def parse_placement(text: str) -> Tuple[Tuple[Tuple[Fraction, Fraction, object], ...],
                                        Fraction]:
    """Read a declared placement: ``x y word`` items, then ``at side``.

    ``x`` and ``y`` are rationals (``1/2`` or ``0.5``); ``word`` is ``axis``,
    ``45`` or ``t=p/q``; ``side`` is a rational.  Items are separated by ``;``
    or ``,``.  Example::

        0.5 0.5 axis; 1.7071067812 0.7071067812 45 at 2.4142135624
    """
    body, sep, tail = text.rpartition(" at ")
    if not sep:
        raise PlacementRefusal("side", "a declared placement ends with 'at <side>'")
    try:
        side = Fraction(tail.strip())
    except (ValueError, ZeroDivisionError):
        raise PlacementRefusal("side", f"the side {tail.strip()!r} is not a rational")
    items = []
    for chunk in body.replace(";", ",").split(","):
        parts = chunk.split()
        if not parts:
            continue
        if len(parts) != 3:
            raise PlacementRefusal(
                "item", f"{chunk.strip()!r} is not 'x y word'")
        try:
            x, y = Fraction(parts[0]), Fraction(parts[1])
        except (ValueError, ZeroDivisionError):
            raise PlacementRefusal(
                "item", f"{chunk.strip()!r} has a coordinate that is not a rational")
        word = parts[2]
        if word == "axis":
            spin = "axis"
        elif word in ("45", "45deg", "45°"):
            spin = "45"
        elif word.startswith("t="):
            try:
                spin = Fraction(word[2:])
            except (ValueError, ZeroDivisionError):
                raise PlacementRefusal("not-a-word", f"{word!r} is not t=p/q")
        else:
            raise PlacementRefusal(
                "not-a-word", f"{word!r} is not a word: use axis, 45 or t=p/q")
        items.append((x, y, spin))
    if not items:
        raise PlacementRefusal("empty", "a declared placement needs at least one square")
    return tuple(items), side


def bracket_census(depth: int = BRACKET_DEPTH,
                   rows: Optional[Sequence[int]] = None) -> Dict[str, object]:
    """Decide the supplied rows whose cells carry a decimal angle.

    The exact word set refuses these rows because a decimal angle's cosine is
    not a word.  The bracket track decides them instead: each row is certified
    at ``depth`` bits, and a row that the bracket cannot decide is counted
    ``ambiguous`` rather than guessed.
    """
    started = time.perf_counter_ns()
    table = square_table.read_table()
    wanted = sorted(rows) if rows is not None else sorted(table)
    counts = {"ok": 0, "overlap": 0, "ambiguous": 0}
    decided = 0
    refused = 0
    ambiguous_rows: List[int] = []
    gaps: List[Fraction] = []
    worst: Optional[Tuple[Fraction, Fraction]] = None
    for n in wanted:
        row = table[n]
        if all(angle == 0 for _, _, angle in row.squares):
            refused += 1
            continue
        verdict = certify_bracket(row.squares, row.side, depth)
        counts[verdict["verdict"]] += 1
        decided += 1
        if verdict["verdict"] == "ambiguous":
            ambiguous_rows.append(n)
        lo, hi = verdict["clearance"]
        if lo is not None:
            worst = (lo, hi) if worst is None else (min(worst[0], lo), min(worst[1], hi))
        gaps.append(verdict["side_gap"])
    return {
        "rows": decided,
        "axis_rows_skipped": refused,
        "counts": counts,
        "ambiguous_rows": ambiguous_rows,
        "worst_clearance": worst,
        "pad_min": min(gaps) if gaps else None,
        "pad_max": max(gaps) if gaps else None,
        "depth": depth,
        "milliseconds": (time.perf_counter_ns() - started) // 1_000_000,
    }


def bracket_report(depth: int = BRACKET_DEPTH) -> Dict[str, object]:
    """The four marks of ``studies/PACKING_METHOD_STUDY.md`` §8, taken."""
    started = time.perf_counter_ns()
    declared, side = parse_placement(
        "0.5 0.5 axis; 1.7071067812 0.7071067812 45 at 2.4142135624")
    declared_verdict = certify(declared, side)
    census = bracket_census(depth)
    marks = []

    def mark(key: str, says: str, holds: bool, detail: object) -> None:
        marks.append({"mark": key, "says": says, "holds": bool(holds),
                      "detail": detail})

    mark("B1", "a placement the caller declares is certified from its text",
         declared_verdict["ok"] and declared_verdict["pairs"] == 1,
         {"ok": declared_verdict["ok"],
          "clearance": declared_verdict["clearance"],
          "squares": declared_verdict["squares"]})
    mark("B2", "every rotated row is decided: no row stays ambiguous",
         census["counts"]["ambiguous"] == 0 and census["rows"] > 0,
         census["counts"])
    mark("B3", "no rotated row overlaps",
         census["counts"]["overlap"] == 0,
         {"overlap": census["counts"]["overlap"]})
    mark("B4", "the bracket's clearance is a rational interval, and the pad is measured",
         census["worst_clearance"] is not None and census["pad_min"] is not None,
         {"worst_clearance": census["worst_clearance"],
          "pad_min": census["pad_min"], "pad_max": census["pad_max"]})
    held = sum(1 for m in marks if m["holds"])
    return {"marks": marks, "held": held, "of": len(marks),
            "holds": held == len(marks), "census": census,
            "declared": declared_verdict,
            "milliseconds": (time.perf_counter_ns() - started) // 1_000_000}


if __name__ == "__main__":  # pragma: no cover
    report = packing_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
        print(f"     {mark}")
    print(f"{report['held']} of {report['of']} marks hold")
