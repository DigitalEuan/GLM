"""The item's calculator, read exactly: a layout of shapes computes a value.

The intake item ``spatial_arithmetic_study`` does more than encode a number
(SPATIAL_ARITHMETIC_STUDY §9).  Its engine *calculates*: ``build_expression``
lays operand shapes on a line at gaps that name the operation, and
``observe_expression`` reads the sizes back to values and the gaps back to
operations, then evaluates with standard precedence.  Two further rules of the
engine calculate too: ``natural_add`` joins two shapes at one edge, so the
merged node count names their sum, and ``MODIFIER_TABLE`` reads one of five
unary modifiers from a dihedral angle, which with four binary operations gives
twenty operations.

This module takes those three rules exactly (D7).  A scene is a layout of
shapes of one unit radius on a line: a node count for each shape and an exact
position for its centre.  Nothing in the layout is a label; the reader gets
the values from the sizes and the operations from the gaps, and every
comparison is an exact :class:`Fraction`.  The arithmetic is the same exact
arithmetic the GLM already carries (``spatial_arithmetic.evaluate`` holds the
precedence), so the gain is the *route*: the machine can now read a layout of
parts and sizes and say what it computes.

Created 13 December 2026 (Phase 254).
"""

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple, Union

from .spatial_arithmetic import (BASE, OPCODES, decode, evaluate, nodes,
                                 opcode)

__all__ = [
    "MODIFIERS", "modifier_edges", "lay_out", "read", "evaluate_terms",
    "parse_expression", "join", "modify", "check",
]

#: The item's five modifiers, in the order its ``MODIFIER_TABLE`` reads them
#: by angle: the name and the exact function it applies.
MODIFIERS: Tuple[Tuple[str, str], ...] = (
    ("id", "the value"),
    ("square", "the value squared"),
    ("negate", "the value negated"),
    ("reciprocal", "one over the value"),
    ("absolute", "the value without its sign"),
)

#: The item's modifier boundaries in degrees, as whole degrees: its table reads
#: 22.5, 67.5, 112.5 and 157.5, so the bins of a whole-degree angle are
#: 0-22, 23-67, 68-112, 113-157 and 158-180.
_EDGES: Tuple[int, ...] = (23, 68, 113, 158)

Term = Union[int, str]


# ---------------------------------------------------------------------------
# the layout
# ---------------------------------------------------------------------------

def lay_out(terms: Sequence[Term]) -> Dict[str, object]:
    """Lay an expression out as a scene: node counts and exact positions.

    ``terms`` is the item's flat form -- a value, an operation name, a value,
    and so on -- with the names of its table (``add``, ``subtract``,
    ``multiply``, ``divide``).  Every shape has one unit of radius, so the gap
    between two centres is the multiplier of their operation, exactly; §9's
    placement control (I4) says the reading does not depend on the radius.
    """
    values = list(terms[0::2])
    ops = list(terms[1::2])
    if len(values) != len(ops) + 1 or not values:
        raise ValueError("lay_out: a value, an operation, ... , a value")
    by_name = {name: mult for mult, name in OPCODES.items()}
    counts = [nodes(int(v)) for v in values]
    positions = [Fraction(0)]
    for name in ops:
        if name not in by_name:
            raise ValueError(name)
        positions.append(positions[-1] + Fraction(by_name[name]))
    return {"counts": counts, "positions": positions, "terms": list(terms)}


# ---------------------------------------------------------------------------
# the reader
# ---------------------------------------------------------------------------

def read(counts: Sequence[int], positions: Sequence[Fraction]) -> Dict[str, object]:
    """Read a layout: the values from the sizes, the operations from the gaps.

    The shapes are ordered by position, so the reader is given no order and no
    name; a gap that does not carry a multiplier of the item's table refuses.
    """
    if len(counts) != len(positions):
        raise ValueError("read: one position for each shape")
    order = sorted(range(len(counts)), key=lambda i: positions[i])
    sizes = [int(counts[i]) for i in order]
    at = [Fraction(positions[i]) for i in order]
    values = [decode(n) for n in sizes]
    ops: List[str] = []
    for i in range(1, len(at)):
        gap = at[i] - at[i - 1]
        mult = opcode(gap)
        if mult is None:
            return {"ok": False, "reason": f"a gap of {gap} carries nothing",
                    "gap": gap}
        ops.append(OPCODES[mult])
    result = evaluate(values, ops, "precedence")
    terms: List[Term] = [values[0]]
    for name, value in zip(ops, values[1:]):
        terms.extend([name, value])
    return {"ok": True, "values": values, "operations": ops,
            "terms": terms, "result": result}


def parse_expression(text: str) -> List[Term]:
    """The item's ``--eval`` form: ``3+4*5`` into its flat terms.

    The four signs of the table, whole numbers, and a minus sign that starts a
    value is unary.  A bracket or any other character refuses rather than
    being skipped.
    """
    names = {"+": "add", "-": "subtract", "*": "multiply", "/": "divide"}
    terms: List[Term] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            i += 1
        elif ch.isdigit() or (ch == "-" and (not terms or isinstance(terms[-1], str))):
            sign = 1
            if ch == "-":
                sign = -1
                i += 1
            start = i
            while i < len(text) and text[i].isdigit():
                i += 1
            if i == start:
                raise ValueError(f"a sign with no number at {start}")
            terms.append(sign * int(text[start:i]))
        elif ch in names and terms and not isinstance(terms[-1], str):
            terms.append(names[ch])
            i += 1
        else:
            raise ValueError(f"the character {ch!r} at {i} is not one of the "
                             f"four signs")
    if len(terms) < 3 or len(terms) % 2 == 0:
        raise ValueError("a value, a sign, a value, and so on")
    return terms


def evaluate_terms(terms: Sequence[Term]) -> Fraction:
    """The calculator: lay the expression out, then read the scene back.

    Nothing of ``terms`` travels to the answer except through the layout: the
    values are node counts and the operations are distances, and the reader
    recovers both.
    """
    scene = lay_out(terms)
    got = read(scene["counts"], scene["positions"])
    if not got["ok"]:
        raise ValueError(got["reason"])
    return got["result"]


# ---------------------------------------------------------------------------
# the join
# ---------------------------------------------------------------------------

def join(a: int, b: int) -> Dict[str, object]:
    """The item's natural addition: two shapes joined at one edge.

    The merged count is ``n(a) + n(b)``; the item reads
    ``(total - 2*BASE) // 2`` from it.  Its own test uses non-negative
    operands only, and this reads what the rule gives on every sign: the merge
    carries the two *sizes*, so a negative operand -- an odd count -- does not
    come back with its sign.
    """
    total = nodes(a) + nodes(b)
    named = (total - 2 * BASE) // 2
    return {"a": a, "b": b, "merged": total, "named": named,
            "sum": a + b, "agrees": named == a + b,
            "both_non_negative": a >= 0 and b >= 0}


# ---------------------------------------------------------------------------
# the modifier channel
# ---------------------------------------------------------------------------

def modifier_edges() -> Tuple[int, ...]:
    """The whole-degree edges of the five bins, from the item's table."""
    return _EDGES


def modifier_of(degrees: int) -> Optional[str]:
    """The modifier a whole-degree angle selects, or ``None`` outside 0-180."""
    if not 0 <= degrees <= 180:
        return None
    index = 0
    while index < len(_EDGES) and degrees >= _EDGES[index]:
        index += 1
    return MODIFIERS[index][0]


def modify(value: int, degrees: int) -> Dict[str, object]:
    """Apply the modifier an angle selects, exactly.

    The item's table reads a float angle from a PCA normal; the angle is
    declared here in whole degrees, so the bin edges are integers and the read
    is exact.  A reciprocal of zero refuses rather than returning a float.
    """
    name = modifier_of(degrees)
    if name is None:
        return {"ok": False, "reason": f"an angle of {degrees} is not 0-180"}
    if name == "id":
        result: Optional[Fraction] = Fraction(value)
    elif name == "square":
        result = Fraction(value) ** 2
    elif name == "negate":
        result = Fraction(-value)
    elif name == "reciprocal":
        if value == 0:
            return {"ok": False, "reason": "a reciprocal of zero",
                    "modifier": name, "degrees": degrees}
        result = Fraction(1, value)
    else:
        result = Fraction(abs(value))
    return {"ok": True, "modifier": name, "degrees": degrees,
            "value": value, "result": result}


# ---------------------------------------------------------------------------
# the reading
# ---------------------------------------------------------------------------

#: The nine expressions of the item's own test, in its order, as terms.
EXPRESSIONS: Tuple[Tuple[Term, ...], ...] = (
    (3, "add", 4, "add", 5),
    (3, "multiply", 4, "add", 5),
    (10, "subtract", 3, "subtract", 2),
    (2, "multiply", 3, "multiply", 4),
    (20, "divide", 4, "add", 3),
    (10, "subtract", 2, "multiply", 3),
    (1, "add", 2, "multiply", 3, "add", 4),
    (-5, "add", 3, "multiply", -2),
    (100, "divide", 10, "subtract", 3),
)

#: The declared join pairs: every sign, so the rule's limit is read and not
#: assumed.
JOIN_PAIRS: Tuple[Tuple[int, int], ...] = (
    (0, 0), (5, 3), (7, 4), (10, 6), (3, 3), (8, 5), (4, 0),
    (5, -3), (-5, 3), (-5, -3), (0, -4), (-7, -2),
)


def check() -> Dict[str, object]:
    """Every figure of §12 in one pass."""
    rows = []
    for terms in EXPRESSIONS:
        scene = lay_out(terms)
        got = read(scene["counts"], scene["positions"])
        direct = evaluate([int(v) for v in terms[0::2]],
                          [str(o) for o in terms[1::2]], "precedence")
        rows.append({"terms": list(terms), "ok": got["ok"],
                     "result": got.get("result"), "exact": direct,
                     "recovered": got.get("terms") == list(terms),
                     "agrees": got.get("result") == direct})
    joins = [join(a, b) for a, b in JOIN_PAIRS]
    modifiers = []
    for name, _meaning in MODIFIERS:
        degrees = _EDGES[0] - 1 if name == "id" else None
        if degrees is None:
            index = [m[0] for m in MODIFIERS].index(name)
            degrees = (_EDGES[index - 1] if index else 0) + 2
        modifiers.append(modify(7, int(degrees)))
    return {
        "expressions": len(rows),
        "computed": sum(1 for r in rows if r["ok"]),
        "agree": sum(1 for r in rows if r["agrees"]),
        "recovered": sum(1 for r in rows if r["recovered"]),
        "rows": rows,
        "join_pairs": len(joins),
        "join_agrees": sum(1 for j in joins if j["agrees"]),
        "join_non_negative": sum(1 for j in joins if j["both_non_negative"]),
        "join_agrees_non_negative": sum(1 for j in joins
                                        if j["agrees"] and j["both_non_negative"]),
        "joins": joins,
        "modifiers": len(MODIFIERS),
        "modifier_edges": list(_EDGES),
        "modifier_rows": modifiers,
        "modifiers_ok": sum(1 for m in modifiers if m["ok"]),
        "operations": len(MODIFIERS) * len(OPCODES),
        "refusals": [modify(0, 120), modify(7, 181)],
    }
