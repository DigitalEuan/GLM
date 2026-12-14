"""The item's Leech-lattice shortcut, read on the machine's own Golay code.

The Aristotle submission ``07_leech_lattice/`` of ``spatial_arithmetic_study``
is the most developed system in the item's ``aristotle/`` folder: a three-stage
map from an integer to a point of the Leech lattice, an O(1) distance formula
on that map, and Lean proofs of its guarantees (LATTICE_SHORTCUT_METHOD.md).

* **Encode.**  An integer goes to three bytes, each Gray-coded and written
  MSB-first into a 24-bit word.
* **Snap.**  The word goes to the nearest Golay codeword, completely: the
  covering radius is 4, so one coset-leader lookup always lands on a codeword.
* **Step.**  ``2 * (c2 - c1)`` is an exact Leech-lattice vector of norm
  ``4 * d2``, and ``d2`` is the Hamming distance of the two codewords, which
  is one of ``0, 8, 12, 16, 24``.
* **The O(1) formula.**  Before snapping, ``d2(a, b) = popcount(gray(a XOR b))``
  for the shift encoder -- an XOR, a shift and a popcount, whatever the gap
  between the integers.

The code is the machine's own (``substrate/mog.py``), so there is one Golay
code in the tree (D21); the item's generator gives exactly the same 4,096
codewords, checked in §15.  What the item adds is the *integer map*, the
metric and the measured guarantees.

**The tie.**  At weight 4 a coset has six nearest codewords, so a snap has to
choose.  The item's docstring says "minimum weight, then smallest coordinate
mask", but its code keeps the first error pattern found in *combination
order*, and those are different rules: this module reads both.  The machine's
decoder lists all six candidates and refuses to choose; that refusal is kept
too, so the reading can say how much the choice is worth.

Created 13 December 2026 (Phase 256).
"""

import itertools
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from ..substrate.golay_decode import COVERING_RADIUS, coset_leaders, decode_complete
from ..substrate.linalg import popcount
from ..substrate.mog import GOLAY

__all__ = [
    "MASK24", "CLASSES", "encode_shift", "raw_d2", "leaders", "snap",
    "smallest_mask_snap", "step", "walk", "summary", "check",
]

MASK24 = (1 << 24) - 1

#: The lattice class of a step, by its squared length, as the item names them.
CLASSES: Dict[int, str] = {0: "collision", 8: "octad", 12: "dodecad",
                           16: "hexadecad", 24: "antipodal"}

_ITEM_LEADERS: Optional[Tuple[int, ...]] = None


def _gray8(byte: int) -> int:
    b = byte & 0xFF
    return b ^ (b >> 1)


def _channel(byte: int, slot: int) -> int:
    """One Gray-coded byte, written MSB-first into coordinates 8*slot .. +7."""
    g = _gray8(byte)
    out = 0
    for i in range(8):
        if (g >> (7 - i)) & 1:
            out |= 1 << (8 * slot + i)
    return out


def encode_shift(n: int) -> int:
    """The item's continuous 24-bit encoder: three bytes, Gray-coded."""
    n = abs(int(n)) & MASK24
    return (_channel(n & 0xFF, 0) | _channel((n >> 8) & 0xFF, 1)
            | _channel((n >> 16) & 0xFF, 2))


def raw_d2(a: int, b: int) -> int:
    """The O(1) formula: ``popcount(gray(a XOR b))``, before any snapping."""
    x = a ^ b
    return (popcount(_gray8(x & 0xFF)) + popcount(_gray8((x >> 8) & 0xFF))
            + popcount(_gray8((x >> 16) & 0xFF)))


def leaders() -> Tuple[int, ...]:
    """The item's leader table: first support in combination order, by weight.

    Built once from the machine's syndrome, so the item's rule runs on the
    machine's code.  The code that names it -- smallest coordinate mask -- is
    a different rule, and :func:`smallest_mask_snap` reads that one.
    """
    global _ITEM_LEADERS
    if _ITEM_LEADERS is not None:
        return _ITEM_LEADERS
    table: List[Optional[int]] = [None] * 4096
    table[0] = 0
    for weight in range(1, COVERING_RADIUS + 1):
        for support in itertools.combinations(range(24), weight):
            error = sum(1 << i for i in support)
            syndrome = GOLAY.syndrome_int(error)
            if table[syndrome] is None:
                table[syndrome] = error
    if any(entry is None for entry in table):
        raise AssertionError("leaders: the table did not reach 4,096 cosets")
    _ITEM_LEADERS = tuple(int(entry) for entry in table)
    return _ITEM_LEADERS


def snap(state: int) -> Dict[str, object]:
    """The item's snap, beside the machine's refusal.

    ``codeword`` is the item's rule; ``candidates`` are every nearest codeword
    the machine reports, and ``status`` is the machine's word for it.
    """
    got = decode_complete(state)
    leader = leaders()[got.syndrome]
    return {
        "word": state,
        "syndrome": got.syndrome,
        "codeword": state ^ leader,
        "weight": got.weight,
        "candidates": got.candidates,
        "status": got.status,
        "tie": got.status == "ambiguous",
        "smallest_mask": state ^ min(got.leaders),
    }


def smallest_mask_snap(state: int) -> int:
    """The rule the item's docstring names: the smallest coordinate mask."""
    return state ^ min(coset_leaders(state))


def step(a: int, b: int) -> Dict[str, object]:
    """One transition: the two states, the distance and the lattice class."""
    wa, wb = encode_shift(a), encode_shift(b)
    sa, sb = snap(wa), snap(wb)
    d = popcount(int(sa["codeword"]) ^ int(sb["codeword"]))
    return {
        "from": a, "to": b, "word_from": wa, "word_to": wb,
        "raw_d2": popcount(wa ^ wb),
        "d2": d, "class": CLASSES.get(d, "?"),
        "leech_norm_sq": 4 * d,
        "quantised_by_4": d % 4 == 0,
        "ties": int(bool(sa["tie"])) + int(bool(sb["tie"])),
    }


def walk(ints: Sequence[int]) -> List[Dict[str, object]]:
    """Every step along a sequence of integers."""
    return [step(ints[i], ints[i + 1]) for i in range(len(ints) - 1)]


#  Last altered 14 December 2026 (Phase 268): the two rates below are exact
#  two-place rationals, so the module writes no float (D7).


def _percent(part: int, whole: int) -> Fraction:
    """A rate in percent, rounded to two places by integer arithmetic (D7)."""
    scaled = 100 * part * 100
    return Fraction((2 * scaled + whole) // (2 * whole), 100)


def summary(steps: Sequence[Dict[str, object]]) -> Dict[str, object]:
    """The item's own aggregate figures, computed on the machine."""
    n = len(steps) or 1
    hist: Dict[int, int] = {}
    for s in steps:
        hist[int(s["d2"])] = hist.get(int(s["d2"]), 0) + 1
    return {
        "steps": len(steps),
        "histogram": dict(sorted(hist.items())),
        "collisions": hist.get(0, 0),
        "collision_rate_pct": _percent(hist.get(0, 0), n),
        "octads": hist.get(8, 0),
        "octad_rate_pct": _percent(hist.get(8, 0), n),
        "all_quantised_by_4": all(int(s["d2"]) % 4 == 0 for s in steps),
    }


def check() -> Dict[str, object]:
    """Every figure of §15 in one pass, marks first.

    V1 the item's guarantees hold on the machine's code with the item's snap;
    V2 the item's own aggregates are reproduced exactly; V3 the O(1) formula
    equals the direct raw distance; V4 the two tie rules are different rules,
    the difference is counted, and the machine's decoder refuses the tie.
    """
    sample = list(range(1_000_000, 1_000_400))
    snapped = [snap(encode_shift(n)) for n in sample]
    steps = walk(sample)
    all_codewords = all(decode_complete(int(s["codeword"])).status == "codeword"
                        for s in snapped)
    within = all(int(s["weight"]) <= COVERING_RADIUS for s in snapped)
    quantised = all(int(s["d2"]) in CLASSES for s in steps)
    norms = all(int(s["leech_norm_sq"]) == 4 * int(s["d2"]) for s in steps)
    pairs = [(a, b) for a in sample[:40] for b in sample[:40]]
    shortcut = all(raw_d2(a, b) == popcount(encode_shift(a) ^ encode_shift(b))
                   for a, b in pairs)
    window = range(1_000_000, 1_010_000)
    item_steps = walk(list(window))
    got = summary(item_steps)
    states = {int(snap(encode_shift(n))["codeword"]) for n in window}
    mask_states = {smallest_mask_snap(encode_shift(n)) for n in window}
    differ = sum(1 for s in snapped
                 if int(s["codeword"]) != int(s["smallest_mask"]))
    refused = sum(1 for s in snapped if s["tie"])
    marks = {
        "V1": bool(all_codewords and within and quantised and norms),
        "V2": (len(states) == 526
               and got["collision_rate_pct"] == Fraction(2517, 100)
               and got["octad_rate_pct"] == Fraction(7483, 100)),
        "V3": bool(shortcut),
        "V4": bool(differ > 0 and refused > 0 and len(mask_states) != len(states)),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "sample": len(sample),
        "all_codewords": all_codewords,
        "within_covering_radius": within,
        "quantised": quantised,
        "norms": norms,
        "pairs": len(pairs),
        "shortcut": shortcut,
        "window": got,
        "distinct_states": len(states),
        "distinct_states_smallest_mask": len(mask_states),
        "ties": refused,
        "tie_rules_differ": differ,
        "item_figures": {"distinct_states": 526,
                         "collision_rate_pct": "2517/100",
                         "octad_rate_pct": "7483/100"},
    }
