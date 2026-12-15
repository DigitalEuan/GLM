"""The encoding, the operator channel and the precedence claim, read exactly.

The intake item ``spatial_arithmetic_study`` (SPATIAL_ARITHMETIC_STUDY §9,
7 December 2026) offers four claims: a number is a non-planar unit-distance
cycle whose node count is ``2|v| + 4`` (``+1`` when ``v`` is negative), the
operation between two shapes is a distance ratio rounded into a four-entry
table, expressions are evaluated with standard precedence, and division is
exact.

This module reads the first, second and third of those without trusting the
item's own reports and without a float on any path that feeds a result (D7):
the node counts are integers, the ratio is a :class:`Fraction`, and every
comparison is exact.  It is a measurement, not a surface: it installs nothing
(§9 records why).  The geometry itself is not touched -- the item's shapes are
floats, so the claims are read from the labels and the table, which is where
they live.

Created 7 December 2026.

*Last altered 13 December 2026 (Phase 253: the structures the machine holds,
read through the encoding, and the channel read at a structure's own scale --
the two questions a user asked of the item: is it useful, and where.*)
"""

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "BASE", "OPCODES", "EXPRESSIONS", "nodes", "decode", "bijection", "opcode",
    "threshold", "evaluate", "precedence", "reading_across_radii", "check",
    "structures", "channel_at_scale",
]

#: The item's smallest node count: ``BASE_NODES`` in
#: ``experiments/spatial_arithmetic_final.py``.
BASE = 4

#: The operator channel's four multipliers, as the item's ``OPCODE_TABLE``
#: reads them: a rounded ratio to the name of the operation.
OPCODES: Dict[int, str] = {3: "multiply", 4: "add", 5: "subtract", 6: "divide"}

#: The nine expressions the item's own test prints, with its answers, in its
#: order: (values, operations, text, the item's answer).
EXPRESSIONS: Tuple[Tuple[Tuple[int, ...], Tuple[str, ...], str, int], ...] = (
    ((3, 4, 5), ("add", "add"), "3+4+5", 12),
    ((3, 4, 5), ("multiply", "add"), "3x4+5", 17),
    ((10, 3, 2), ("subtract", "subtract"), "10-3-2", 5),
    ((2, 3, 4), ("multiply", "multiply"), "2x3x4", 24),
    ((20, 4, 3), ("divide", "add"), "20/4+3", 8),
    ((10, 2, 3), ("subtract", "multiply"), "10-2x3", 4),
    ((1, 2, 3, 4), ("add", "multiply", "add"), "1+2x3+4", 11),
    ((-5, 3, -2), ("add", "multiply"), "-5+3x(-2)", -11),
    ((100, 10, 3), ("divide", "subtract"), "100/10-3", 7),
)


# ---------------------------------------------------------------------------
# the encoding
# ---------------------------------------------------------------------------

def nodes(value: int) -> int:
    """The item's node count for a value: ``2|v| + 4``, ``+1`` when negative."""
    n = 2 * abs(value) + BASE
    return n + 1 if value < 0 else n


def decode(n: int) -> int:
    """The item's decode: ``±((n - 4) // 2)``, the sign from the parity."""
    if n < BASE:
        return 0
    mag = (n - BASE) // 2
    sign = 1 if (n - BASE) % 2 == 0 else -1
    return sign * mag


def bijection(lo: int = -20, hi: int = 20) -> Dict[str, object]:
    """I2: the encoding is injective on ``lo..hi`` and decode is its inverse.

    Nothing here reads a coordinate: the node count is an integer derived from
    the value, and the round trip is integer arithmetic.
    """
    values = list(range(lo, hi + 1))
    counts = [nodes(v) for v in values]
    return {
        "range": (lo, hi),
        "values": len(values),
        "node_counts": len(set(counts)),
        "injective": len(set(counts)) == len(counts),
        "left_inverse": [decode(n) for n in counts] == values,
        "node_span": (min(counts), max(counts)),
        "below_base": decode(BASE - 1),
    }


# ---------------------------------------------------------------------------
# the operator channel
# ---------------------------------------------------------------------------

def opcode(ratio: Fraction) -> Optional[int]:
    """The item's read: the nearest multiplier to ``ratio``, ties to even.

    The item applies ``round`` to a float; the read is defined here on an exact
    ratio with the same tie rule, so the threshold can be measured exactly.
    """
    floor = ratio.numerator // ratio.denominator
    rest = ratio - floor
    if rest < Fraction(1, 2):
        nearest = floor
    elif rest > Fraction(1, 2):
        nearest = floor + 1
    else:
        nearest = floor if floor % 2 == 0 else floor + 1
    return nearest if nearest in OPCODES else None


def threshold() -> Dict[str, object]:
    """I3: the channel carries one integer, read at a threshold.

    Inside ``(m - 1/2, m + 1/2)`` every ratio reads ``m``; at exactly the
    boundary the tie rule decides, and the round reports where each tie lands
    rather than claiming a half-open interval it has not measured.
    """
    offsets = (Fraction(1, 2) - Fraction(1, 8), Fraction(1, 2) - Fraction(1, 100))
    interior: Dict[str, List[Optional[int]]] = {}
    for m in OPCODES:
        interior[str(m)] = [opcode(m - off) for off in offsets] + \
                           [opcode(m + off) for off in offsets]
    ties = {str(m) + "+1/2": opcode(Fraction(2 * m + 1, 2)) for m in OPCODES}
    return {
        "interior_reads": sum(len(v) for v in interior.values()),
        "interior_equal": all(all(x == int(name) for x in reads)
                              for name, reads in interior.items()),
        "interior": interior,
        "ties": ties,
        "ties_in_table": sum(1 for v in ties.values() if v is not None),
        "outside": opcode(Fraction(17, 2)),
    }


# ---------------------------------------------------------------------------
# the expressions
# ---------------------------------------------------------------------------

def _apply(name: str, a: Fraction, b: Fraction) -> Fraction:
    if name == "add":
        return a + b
    if name == "subtract":
        return a - b
    if name == "multiply":
        return a * b
    if name == "divide":
        if b == 0:
            raise ZeroDivisionError(name)
        return Fraction(a, 1) / Fraction(b, 1)
    raise ValueError(name)


def evaluate(values: Sequence[int], ops: Sequence[str],
             mode: str = "precedence") -> Fraction:
    """Evaluate an expression, ``mode`` deciding how the operations gather.

    ``precedence`` is the item's two passes -- multiply and divide first, then
    add and subtract, left to right within each pass.  ``left`` is the plain
    left-to-right reading, which is the control: it differs from ``precedence``
    exactly on the expressions where precedence matters.
    """
    vals = [Fraction(v, 1) for v in values]
    rest = list(ops)
    if mode == "left":
        out = vals[0]
        for name, value in zip(rest, vals[1:]):
            out = _apply(name, out, value)
        return out
    if mode != "precedence":
        raise ValueError(mode)
    i = 0
    while i < len(rest):
        if rest[i] in ("multiply", "divide"):
            vals = vals[:i] + [_apply(rest[i], vals[i], vals[i + 1])] + vals[i + 2:]
            rest = rest[:i] + rest[i + 1:]
        else:
            i += 1
    out = vals[0]
    for name, value in zip(rest, vals[1:]):
        out = _apply(name, out, value)
    return out


def precedence() -> Dict[str, object]:
    """I4: the nine expressions, read three ways.

    The item's answers, the exact standard-precedence reading and the control's
    left-to-right reading; the expressions the control separates are named.
    """
    rows = []
    for values, ops, text, answer in EXPRESSIONS:
        std = evaluate(values, ops, "precedence")
        left = evaluate(values, ops, "left")
        rows.append({"expression": text, "item": answer, "exact": std,
                     "left_to_right": left, "agrees": std == answer,
                     "separated": std != left})
    return {
        "expressions": len(rows),
        "agree_with_item": sum(1 for r in rows if r["agrees"]),
        "separated": [r["expression"] for r in rows if r["separated"]],
        "separated_count": sum(1 for r in rows if r["separated"]),
        "rows": rows,
    }


def reading_across_radii(multiplier: int, radii: Sequence[Fraction] = (
        Fraction(1), Fraction(3), Fraction(5))) -> Dict[str, object]:
    """The placement control: the same multiplier at three radii.

    A gap of ``m * r`` between shapes of radius ``r`` gives the ratio ``m``
    exactly, whatever ``r`` is, so the reading does not depend on the
    arrangement's size.  Exact fractions only; the item's own shapes are floats
    and are not touched.
    """
    reads = {str(r): opcode(Fraction(multiplier) * r / r) for r in radii}
    return {"multiplier": multiplier, "reads": reads,
            "same": len(set(reads.values())) == 1}


# ---------------------------------------------------------------------------
# the machine's own structures
# ---------------------------------------------------------------------------

def structures() -> Dict[str, object]:
    """S4: the encoding applied to the structures the machine holds.

    The counts are the machine's own -- the carrier's coordinates and the Golay
    code's codeword and octad counts, read from ``substrate.mog`` -- so the
    reading is of this tree and not of a table typed here (D21).  The claim is
    the one §9 makes, measured on the machine: the value is the count in
    another form, so the encoding reads a structure's size and nothing else.
    A structure below the base of four parts has no reading; the item's guard
    returns 0 for it, which is not a reading of that structure.
    """
    from ..substrate import mog
    counts = (
        ("the carrier's coordinates", mog.N),
        ("the Golay code's codewords", len(mog.GOLAY.codeword_masks)),
        ("the Golay code's octads", len(mog.GOLAY.octad_masks)),
    )
    rows = []
    for name, count in counts:
        in_image = count >= BASE
        value = decode(count) if in_image else None
        rows.append({
            "structure": name,
            "count": count,
            "in_image": in_image,
            "value": value,
            "round_trip": value is not None and nodes(value) == count,
            "magnitude": (count - BASE) // 2,
            "sign_from_parity": value is not None and
                                ((value >= 0) == ((count - BASE) % 2 == 0)),
        })
    return {
        "rows": rows,
        "count": len(rows),
        "read": sum(1 for r in rows if r["in_image"]),
        "round_trip": sum(1 for r in rows if r["round_trip"]),
        "extent": mog.N,
        "below_base": {"count": BASE - 1, "in_image": False,
                       "guard": decode(BASE - 1)},
    }


def channel_at_scale(extent: Optional[int] = None) -> Dict[str, object]:
    """S5: the channel read at a structure's own scale.

    A structure of ``extent`` parts has distances ``0`` to ``extent``.  Taken
    as the ratio to the structure's whole extent -- the natural radius -- every
    ratio lies in ``[0, 1]``, far below the table's lowest boundary ``2.5``, so
    the channel reads nothing.  The control puts the radius at ``d / m``, the
    radius that makes the ratio ``m``, and reads the multiplier.
    """
    if extent is None:
        from ..substrate import mog
        extent = mog.N
    distances = range(extent + 1)
    reads = {str(d): opcode(Fraction(d, extent)) for d in distances}
    control = {str(m): opcode(Fraction(m)) for m in OPCODES}
    return {
        "extent": extent,
        "distances": len(reads),
        "read_nothing": sum(1 for v in reads.values() if v is None),
        "highest_ratio": str(Fraction(extent, extent)),
        "control": control,
        "control_reads": sum(1 for v in control.values() if v is not None),
    }


# ---------------------------------------------------------------------------
# the reading
# ---------------------------------------------------------------------------

def check() -> Dict[str, object]:
    """Every figure of §9, §10 and §11 in one pass."""
    bij = bijection()
    thr = threshold()
    pre = precedence()
    controls = [reading_across_radii(m) for m in OPCODES]
    st = structures()
    return {
        "bijection": bij,
        "threshold": thr,
        "precedence": pre,
        "placement_controls": len(controls),
        "placement_agrees": sum(1 for c in controls if c["same"]),
        "table_keys": sorted(OPCODES),
        "table_distinct": len(set(OPCODES.values())) == len(OPCODES),
        "structures": st,
        "scale": channel_at_scale(st["extent"]),
    }
