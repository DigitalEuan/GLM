"""``glm_universal.reasoning.frame_layers`` -- where a number is allowed to
enter, measured on the frame operators this package declares.

*Created 7 December 2026.*

Where the theorem comes from
----------------------------
The intake item ``pi_phi_e_deepdive_results`` (recorded in
``source_material/INTAKE.yaml``, studied in
``studies/PI_PHI_E_DEEPDIVE_RESULTS_STUDY.md``) carries the projection
sub-study's *layer theorem*: a linear map of finite order has only roots of
unity as eigenvalues, so its character value -- the trace -- is a sum of
roots of unity and therefore algebraic; no finite symmetry produces a
transcendental number; a symmetry of a lattice is an integer matrix, so its
character value is an integer and π and e are excluded from it by
irrationality alone; and φ is the trace of the rotation of order ten,
ζ + ζ⁻¹ for a primitive tenth root of unity.

The Lean statements are already in this tree --
``RequestProject/GLM/SeedLayers.lean``, retrieved in Phase 61 from the
archive's ``Projection`` folder.  What this module adds is the theorem read
over the package's *own* frame operators: the eight declared families of
``reasoning/frame_operators.py`` (Phase 177), every member built by that
module's own ``apply`` on the two basis vectors, and its character value and
order read in ``Fraction`` arithmetic (D7: no float is formed on this path).

What is decided, and how
------------------------
* **The character value** of a member is the trace of its 2x2 matrix over ℚ,
  an exact ``Fraction``.
* **The order** is decided, not bounded.  A 2x2 rational matrix of finite
  order has an integral trace with ``|trace| <= 2`` and a determinant of
  ``±1`` -- its eigenvalues are roots of unity, so the determinant is the
  product of two of them -- and a 2x2 integer matrix of finite order has
  order 1, 2, 3, 4 or 6.  So the test rejects every member whose trace or
  determinant fails that necessary condition, and powers the rest exactly up
  to 12.
* **φ** is verified in ℤ[ζ₁₀] = ℤ[x]/(x⁴ - x³ + x² - x + 1): ζ¹⁰ = 1 with no
  smaller power, and ζ + ζ⁻¹ satisfies y² - y - 1 = 0, so the trace of the
  rotation of order ten is a root of φ's own quadratic -- φ under the two
  embeddings that send ζ to a primitive tenth root of modulus one.  No
  rational-parameter member of the declared families has φ as its character
  value, because every one of their traces is rational.
* **π and e** are never compared with a number: both are declared irrational,
  and a rational character value is never an irrational number.  The refusal
  names the coordinate that fails (the trace is the integer 2, say), so the
  answer is a statement about the layer and not a numerical near miss.

The surface
-----------
``layer_text`` reads ``FAMILY [NAME=VALUE ...] ? VALUE`` -- ``identity ? pi``,
``rotation w=3/5,4/5 ? phi``, ``order-ten ? phi``, ``lattice trace=5 ? e`` --
and every answer carries its control: the same operator with the layer
constraint removed, which attaches the value and gives no reading.  That
pair is what M4 of the study measures; ``check`` is what M3 measures.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from . import frame_operators as fo

__all__ = [
    "MATRIX", "PARAM_NAMES", "MEMBERS", "VALUES", "SYMBOLS", "USAGE",
    "matrix", "trace", "det", "order", "member_text", "members",
    "phi_reading", "check", "control", "layer_answer", "layer_text",
]

F0, F1 = Fraction(0), Fraction(1)
MATRIX = Tuple[Tuple[Fraction, Fraction], Tuple[Fraction, Fraction]]

#: The parameter names of each declared family, as ``frame_operators`` reads
#: them (``{"s": ...}``, ``{"k": ...}``, ``{"w": (c, s)}``, ...).
PARAM_NAMES: Dict[str, Tuple[str, ...]] = {
    "identity": (), "swap": (), "parity": (),
    "units": ("s",), "boost": ("k",), "rotation": ("w",),
    "boost_units": ("alpha", "beta"), "rotation_units": ("w",),
}

#: The values the layer question may name.  π and e are declared irrational
#: here, and φ is declared as the positive root of ``x^2 - x - 1``; no digit
#: of any of them is formed on this path (D7).
VALUES: Tuple[str, ...] = ("pi", "e", "phi")

#: The members the check reads, declared before the reading.  They cover
#: every declared family, every parameter shape, the four finite-order
#: rotations of the rational circle and parameters that leave that circle.
MEMBERS: Tuple[Tuple[str, Dict[str, object]], ...] = (
    ("identity", {}),
    ("swap", {}),
    ("parity", {}),
    ("units", {"s": F1}),
    ("units", {"s": Fraction(3)}),
    ("units", {"s": Fraction(1, 2)}),
    ("boost", {"k": F1}),
    ("boost", {"k": Fraction(5, 3)}),
    ("boost", {"k": Fraction(3)}),
    ("boost", {"k": Fraction(1, 3)}),
    ("rotation", {"w": (F1, F0)}),
    ("rotation", {"w": (Fraction(-1), F0)}),
    ("rotation", {"w": (F0, F1)}),
    ("rotation", {"w": (F0, Fraction(-1))}),
    ("rotation", {"w": (Fraction(3, 5), Fraction(4, 5))}),
    ("rotation", {"w": (Fraction(5, 13), Fraction(-12, 13))}),
    ("boost_units", {"alpha": F1, "beta": F1}),
    ("boost_units", {"alpha": Fraction(2), "beta": Fraction(1, 2)}),
    ("boost_units", {"alpha": Fraction(3), "beta": Fraction(4)}),
    ("rotation_units", {"w": (F1, F0)}),
    ("rotation_units", {"w": (Fraction(2), F0)}),
    ("rotation_units", {"w": (Fraction(3, 5), Fraction(4, 5))}),
    ("rotation_units", {"w": (F1, F1)}),
)

USAGE = ("tool layer FAMILY [NAME=VALUE ...] ? VALUE (e.g. tool layer identity "
         "? pi, tool layer rotation w=3/5,4/5 ? phi, tool layer order-ten ? "
         "phi, tool layer lattice trace=5 ? e)")

#: How the three named values are written in an answer.
SYMBOLS: Dict[str, str] = {"pi": "π", "e": "e", "phi": "φ"}

IDENTITY: MATRIX = ((F1, F0), (F0, F1))


# ── the operators, built by the package's own functions ───────────────────

def matrix(family: str, params: Dict[str, object]) -> Optional[MATRIX]:
    """A declared member's 2x2 matrix, read off the package's own ``apply`` on
    the two basis vectors; ``None`` when the member is not determined."""
    c1 = fo.apply(family, params, (F1, F0))  # type: ignore[arg-type]
    c2 = fo.apply(family, params, (F0, F1))  # type: ignore[arg-type]
    if c1 is None or c2 is None:
        return None
    return ((c1[0], c2[0]), (c1[1], c2[1]))


def _mul(a: MATRIX, b: MATRIX) -> MATRIX:
    return tuple(  # type: ignore[return-value]
        tuple(a[r][0] * b[0][c] + a[r][1] * b[1][c] for c in range(2))
        for r in range(2))


def trace(m: MATRIX) -> Fraction:
    return m[0][0] + m[1][1]


def det(m: MATRIX) -> Fraction:
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def order(m: MATRIX) -> Tuple[Optional[int], Fraction, Fraction]:
    """``(order, trace, determinant)``: the exact order, or ``None`` when the
    member has no finite order.

    The rejection is a decision, not a bound: if ``M**k = 1`` then every
    eigenvalue is a ``k``-th root of unity, so the trace is an algebraic
    integer of ℚ -- hence an integer -- with ``|trace| <= 2``, and the
    determinant is a product of two roots of unity, hence ``±1``.  A 2x2
    integer matrix of finite order has order 1, 2, 3, 4 or 6, so the twelve
    exact powers settle every member that survives the two conditions.
    """
    t, d = trace(m), det(m)
    if t.denominator != 1 or d.denominator != 1:
        return None, t, d
    if abs(t) > 2 or abs(d) != 1:
        return None, t, d
    power = m
    for k in range(1, 13):
        if power == IDENTITY:
            return k, t, d
        power = _mul(power, m)
    return None, t, d


def member_text(family: str, params: Dict[str, object]) -> str:
    """A member in words, with its exact parameters."""
    if family == "order-ten":
        return "the rotation of order ten"
    if family == "lattice":
        return f"a lattice symmetry of trace {params['trace']}"
    bits = []
    for name in PARAM_NAMES[family]:
        value = params.get(name)
        if name == "w":
            bits.append("w=" + ("free" if value is None
                                else f"{value[0]},{value[1]}"))
        else:
            bits.append(f"{name}=" + ("free" if value is None else str(value)))
    return family if not bits else family + " " + " ".join(bits)


# ── the members, read ─────────────────────────────────────────────────────

def members() -> List[Dict[str, object]]:
    """Every declared member with its matrix, character value and order."""
    rows: List[Dict[str, object]] = []
    for family, params in MEMBERS:
        m = matrix(family, dict(params))
        row: Dict[str, object] = {"member": member_text(family, dict(params)),
                                  "family": family, "trace": None,
                                  "order": None}
        if m is not None:
            k, t, _d = order(m)
            row.update({"trace": t, "order": k})
        rows.append(row)
    return rows


# ── φ in ℤ[ζ₁₀] ───────────────────────────────────────────────────────────

Z_ZERO = (0, 0, 0, 0)
Z_ONE = (1, 0, 0, 0)
Z_ZETA = (0, 1, 0, 0)


def _reduce(coeffs: Sequence[int]) -> Tuple[int, ...]:
    """Reduce a polynomial, lowest coefficient first, modulo
    ``x**4 - x**3 + x**2 - x + 1`` (so ``x**4 = x**3 - x**2 + x - 1``)."""
    c = list(coeffs)
    for i in range(len(c) - 1, 3, -1):
        v = c[i]
        if v:
            c[i] = 0
            c[i - 1] += v
            c[i - 2] -= v
            c[i - 3] += v
            c[i - 4] -= v
    return tuple(c[:4])


def _zmul(a: Sequence[int], b: Sequence[int]) -> Tuple[int, ...]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return _reduce(out)


def _zpow(a: Sequence[int], k: int) -> Tuple[int, ...]:
    result, base = Z_ONE, a
    while k:
        if k & 1:
            result = _zmul(result, base)
        base = _zmul(base, base)
        k >>= 1
    return result


def _zadd(a: Sequence[int], b: Sequence[int]) -> Tuple[int, ...]:
    return tuple(x + y for x, y in zip(a, b))


def _zsub(a: Sequence[int], b: Sequence[int]) -> Tuple[int, ...]:
    return tuple(x - y for x, y in zip(a, b))


def phi_reading() -> Dict[str, object]:
    """φ as the trace of the rotation of order ten, checked in ℤ[ζ₁₀].

    ``ζ`` is the class of ``x``, a primitive tenth root of unity: ``ζ**10 = 1``
    and no smaller power is 1.  ``y = ζ + ζ⁻¹`` is the trace of the 2x2 real
    rotation by π/5, whose tenth power is the identity, and ``y**2 - y - 1 = 0``
    is φ's own quadratic, so that trace is φ under the two embeddings sending
    ζ to a primitive tenth root of modulus one.
    """
    powers = {k: _zpow(Z_ZETA, k) for k in range(0, 11)}
    smaller = [k for k in range(1, 10) if powers[k] == Z_ONE]
    y = _zadd(Z_ZETA, powers[9])
    quadratic = _zsub(_zsub(_zmul(y, y), y), Z_ONE) == Z_ZERO
    tenth = powers[10] == Z_ONE
    return {
        "zeta_tenth_root": tenth,
        "smaller_power": smaller[0] if smaller else 10,
        "order": 10 if tenth and not smaller else None,
        "zeta_fifth_power_is_minus_one": powers[5] == _zsub(Z_ZERO, Z_ONE),
        "phi_satisfies_x2_minus_x_minus_1": quadratic,
        "phi_is_trace_of_order_ten": bool(tenth and not smaller and quadratic),
    }


# ── M3: the check over the declared families ──────────────────────────────

def check() -> Dict[str, object]:
    """The layer theorem read over the declared frame operators (M3).

    Every member is built by ``frame_operators.apply``; its character value is
    the exact trace and its order is decided by :func:`order`.  The figures are
    what ``studies/PI_PHI_E_DEEPDIVE_RESULTS_STUDY.md`` §9 quotes.
    """
    rows = members()
    finite = [r for r in rows if r["order"] is not None]
    non_integer = [r["member"] for r in finite
                   if Fraction(r["trace"]).denominator != 1]
    # every trace is a Fraction, so every member's character value is rational
    rational = [r["member"] for r in rows if r["trace"] is not None]

    def refused(value: str) -> int:
        return sum(1 for family, params in MEMBERS
                   if layer_answer(family, dict(params), value)["status"]
                   == "refused")

    phi = phi_reading()
    return {
        "families": sorted({r["family"] for r in rows}),
        "members": len(rows),
        "rational_characters": len(rational),
        "finite_order": len(finite),
        "orders": sorted({r["order"] for r in finite}),
        "finite_order_characters": {r["member"]: str(r["trace"])
                                    for r in finite},
        "non_integer_characters": non_integer,
        "pi_refused": refused("pi"),
        "e_refused": refused("e"),
        "phi_refused": refused("phi"),
        "phi": phi,
        "order_ten_admits_phi": layer_answer("order-ten", {}, "phi")["status"]
                                == "admitted",
    }


# ── M4: the surface, with its control ─────────────────────────────────────

def control(member: str, value: str) -> Dict[str, object]:
    """The same operator with the layer constraint removed.  It attaches the
    value and gives no reading: it answers nothing about the layer."""
    return {"status": "unconstrained", "member": member, "value": value,
            "attached": True, "reading": None}


def _refusal(family: str, params: Dict[str, object], kind: str,
             values: Dict[str, object]) -> str:
    symbol = SYMBOLS[kind]
    if family == "order-ten":
        return (f"layer: {symbol} is refused over the rotation of order ten: "
                f"its character value is ζ + ζ⁻¹, which satisfies "
                f"y² - y - 1 = 0 and is therefore algebraic, while {symbol} "
                f"is not (GLM.SeedLayers.transcendental_not_trace_of_finite_"
                f"order)")
    if family == "lattice":
        return (f"layer: {symbol} is refused over a lattice symmetry of trace "
                f"{values['trace']}: an integer matrix's character value is an "
                f"integer, and {symbol} is not one (GLM.SeedLayers.lattice_"
                f"character_ne_pi, unconditionally -- irrationality is enough)")
    name = member_text(family, params)
    t, k = values["trace"], values["order"]
    if k is None:
        head = (f"layer: {symbol} is refused over {name}: its character value "
                f"is the trace {t} and it has no finite order, so the layer "
                f"theorem says nothing about it -- Layer 1 is the finite-order "
                f"layer, and only a finite-order operator is constrained")
    else:
        head = (f"layer: {symbol} is refused over {name}: its character value "
                f"is the trace {t} and its order is {k}, so the character "
                f"value is rational while {symbol} is not")
        if kind == "phi":
            head += ("; φ is algebraic, so what refuses it here is the "
                     "parameter being rational, not the layer -- φ enters at "
                     "the rotation of order ten (ask `tool layer order-ten ? "
                     "phi`)")
        else:
            head += (" (GLM.SeedLayers.transcendental_not_trace_of_finite_"
                     "order)")
    return head


def layer_answer(family: str, params: Dict[str, object],
                 value: str) -> Dict[str, object]:
    """The answer for one member and one named value, with its control."""
    name = member_text(family, params)
    if family == "order-ten":
        phi = phi_reading()
        figures = {"status": "admitted", "family": family, "member": name,
                   "value": value, "order": phi["order"],
                   "character": "ζ + ζ⁻¹", "phi": phi,
                   "control": control(name, value)}
        if value != "phi":
            figures["status"] = "refused"
            figures["why"] = _refusal(family, params, value, figures)
        return figures
    if family == "lattice":
        t = params["trace"]
        figures = {"status": "refused", "family": family, "member": name,
                   "value": value, "trace": t, "order": None,
                   "control": control(name, value)}
        figures["why"] = _refusal(family, params, value, figures)
        return figures
    m = matrix(family, params)
    if m is None:
        return {"status": "undetermined", "family": family, "member": name,
                "value": value,
                "why": f"the member is not determined: give every parameter "
                       f"({' '.join(PARAM_NAMES[family])})",
                "control": control(name, value)}
    k, t, _ = order(m)
    figures = {"status": "refused", "family": family, "member": name,
               "value": value, "trace": str(t), "order": k,
               "control": control(name, value)}
    figures["why"] = _refusal(family, params, value, figures)
    return figures


def _parse_params(family: str, tokens: Sequence[str]) -> Optional[Dict[str, object]]:
    names = PARAM_NAMES[family]
    given: Dict[str, object] = {}
    for token in tokens:
        if "=" not in token:
            return None
        key, text = token.split("=", 1)
        if key not in names:
            return None
        if key == "w":
            parts = [p.strip() for p in text.split(",")]
            if len(parts) != 2:
                return None
            try:
                given["w"] = (Fraction(parts[0]), Fraction(parts[1]))
            except (ValueError, ZeroDivisionError):
                return None
        else:
            try:
                given[key] = Fraction(text)
            except (ValueError, ZeroDivisionError):
                return None
    return {name: given.get(name) for name in names}


def layer_text(arg: str) -> Tuple[bool, str, Dict[str, object]]:
    """``FAMILY [NAME=VALUE ...] ? VALUE``: the layer question over the frame
    operators, refused or admitted with the coordinate that decides it, and
    every answer beside its control."""
    if "?" not in arg:
        return False, f"layer: refused -- {USAGE}", {}
    left, right = arg.rsplit("?", 1)
    value = right.strip().lower()
    if value not in VALUES:
        return False, (f"layer: refused -- {value.strip()!r} is not a value the "
                       f"layer question names ({', '.join(VALUES)}); {USAGE}"), {}
    tokens = left.split()
    if not tokens:
        return False, f"layer: refused -- {USAGE}", {}
    family, rest = tokens[0], tokens[1:]
    if family == "order-ten":
        if rest:
            return False, (f"layer: refused -- the rotation of order ten takes "
                           f"no parameter; {USAGE}"), {}
        params: Dict[str, object] = {}
    elif family == "lattice":
        if len(rest) != 1 or not rest[0].startswith("trace="):
            return False, (f"layer: refused -- a lattice symmetry is named by "
                           f"its trace, as `lattice trace=N`; {USAGE}"), {}
        try:
            params = {"trace": int(rest[0].split("=", 1)[1])}
        except ValueError:
            return False, (f"layer: refused -- the trace of an integer matrix "
                           f"is an integer; {USAGE}"), {}
    elif family in PARAM_NAMES:
        parsed = _parse_params(family, rest)
        if parsed is None:
            return False, (f"layer: refused -- {family} takes "
                           f"{' '.join(PARAM_NAMES[family]) or 'no parameter'}"
                           f" as NAME=VALUE; {USAGE}"), {}
        params = parsed
    else:
        return False, (f"layer: refused -- {family!r} is not a declared family "
                       f"({', '.join(fo.FAMILIES)}) or one of the two layer "
                       f"members (order-ten, lattice); {USAGE}"), {}
    r = layer_answer(family, params, value)
    figures = {k: v for k, v in r.items() if k != "why"}
    symbol = SYMBOLS[value]
    ctrl = ("the control -- the same operator with the layer constraint "
            f"removed -- attaches {symbol} to it and gives no reading")
    if r["status"] == "admitted":
        phi = r["phi"]
        text = (f"layer: {symbol} is admitted over the rotation of order ten: "
                f"ζ is a primitive tenth root of unity (ζ¹⁰ = 1, no smaller "
                f"power is), ζ + ζ⁻¹ satisfies y² - y - 1 = 0, and that sum is "
                f"the trace of the order-{phi['order']} rotation; so φ is a "
                f"character value of a finite-order operator "
                f"(GLM.SeedLayers.phi_is_trace_of_order_ten); {ctrl}")
        return True, text, figures
    if r["status"] == "undetermined":
        return False, (f"layer: {r['why']}; {ctrl}"), figures
    return False, f"{r['why']}; {ctrl}", figures
