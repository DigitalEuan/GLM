"""``glm_universal.reasoning.dimension_ladder`` -- the record packings, 1 to 24.

*Created 5 December 2026 (the intake round: ``dimension_ladder`` absorbed as a
measurement, directive D22).*

Why it exists
-------------
The package could say what the lattices in 24, 32 and 48 dimensions are
(:mod:`glm_universal.reasoning.higher_lattices`) and what the constructed
lattices in 24 dimensions hold, but nothing in it could answer the question a
reader actually asks of the sphere-packing literature: *in dimension n, which
packing is the record, is it proved, and how much denser is it than the
integer grid?*  Those are the three facts that differ between the dimensions,
and the reason the ladder has holes is that they come apart: the densest
*lattice* has been known in 1-8 and 24, the densest *packing of any kind* in
1, 2, 3, 8 and 24 and nowhere else.

So this module holds one row per dimension, and every quantity on it is exact:

    delta^2 = centres^2 * (mu/4)^n / det          (a rational number)
    gain^2  = delta^2 * 4^n                       (a rational number)

``delta`` is the centre density (spheres per unit volume at unit radius) and
``gain`` is the record's density divided by the cubic grid's, ``delta * 2^n``.
Both are stored *squared*, which is exact for every row -- including the rows
whose density is a surd -- and is the invariant that carries across
dimensions: the density falls from dimension to dimension because a ball fills
less of its cell, while the gain rises.  No square root and no float is formed
anywhere: a display value is an exact ``Fraction`` and the reader takes the
root.

What it will not do
-------------------
* **It does not re-take the literature.**  The rows are the published record
  as the supplied note tabulates it (Cohn's table); where a determinant is
  stored it is the lattice's own published invariant, so the identity check is
  real, and from dimension 18 the row carries no determinant, so its density is
  the table's and nothing here can check it further.
* **It does not prove optimality.**  A row is marked *proved* only where the
  literature has a proof, and the module's own checks are identities, not
  proofs: that ``delta^2`` reproduces itself from ``(centres, mu, det)`` is a
  consistency check on the stored triple.
* **It says nothing about the packing problem above 24** and nothing about
  non-lattice packings as objects -- it records that the record is not a
  lattice in ten dimensions, and not which 40 centres Best used.

The bridge
----------
The one construction this module verifies rather than quotes is the step from
the plane to the next lattice up: ``D3 = {v in Z^3 : sum(v) even}`` is
``L x Z`` with ``L = {v in Z^3 : sum(v) = 0}`` the hexagonal layer, by
``phi(v) = (v - m(1,1,0), m)`` with ``m = sum(v)/2``, and the same step repeats
along a coordinate axis.  That is checked here by enumerating a box and both
round trips, in integer arithmetic (:func:`check_bridge`).  The section ratio
it exposes is exact: the ``(111)`` layer has ``delta^2 = 1/12`` and the
``(001)`` layer ``1/16``, so the layer the 3D lattice carries *as its optimum*
is ``4/3`` denser in the square, and ``det(L) * 4/3 = det(D3)`` is the cell
accounting that says the 3D gain is stacking, not multiplication.

Run:  ``python3 -m glm_universal.tools dimension-ladder`` (the table and the
verdicts), ``--selftest`` (the checks, asserting), ``--json``.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import itertools
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

__all__ = [
    "Rung",
    "LADDER",
    "PROVED_PACKING",
    "PROVED_LATTICE",
    "delta_squared",
    "gain_squared",
    "open_dimensions",
    "lattice_open_dimensions",
    "not_the_laminated_rung",
    "check_determinants",
    "check_gains",
    "check_ties",
    "check_dimensions",
    "check_cross_module",
    "check_bridge",
    "perturbations",
    "ladder_report",
    "describe",
]

F = Fraction


@dataclass(frozen=True)
class Rung:
    """One dimension of the record: the packing, and its exact invariants."""

    n: int
    name: str
    centres: int                 # spheres per cell of the underlying lattice
    mu: int                      # minimal squared norm
    det: Optional[Fraction]      # Gram determinant, where it is integral
    delta_squared: Fraction      # centre density, squared (exact)
    packing_proved: bool         # proved optimal among ALL packings
    lattice_proved: bool         # proved optimal among lattices
    laminated_record: bool       # the record IS the laminated rung Lambda_n
    kissing: Optional[int]       # kissing number, where classical
    note: str = ""


#: The record in each dimension, 1 to 24.  ``det`` is absent from 18 on (the
#: record there is not a single lattice with a published Gram determinant), so
#: those six rows carry the table's density and no determinant identity.
ROWS: Tuple[Rung, ...] = (
    Rung(1, "Z", 1, 1, F(1), F(1, 4), True, True, True, 2,
         "the integer grid; Lambda_1"),
    Rung(2, "A2 (hexagonal)", 1, 2, F(3), F(1, 12), True, True, True, 6,
         "circles in the hexagonal lattice; the (111) layer of D3"),
    Rung(3, "A3 = D3 (FCC)", 1, 2, F(4), F(1, 32), True, True, True, 12,
         "face-centred cubic; the 2D rung laminated"),
    Rung(4, "D4", 1, 2, F(4), F(1, 64), False, True, True, 24,
         "even-sum lattice; the regular 24-cell is its Voronoi cell"),
    Rung(5, "D5", 1, 2, F(4), F(1, 128), False, True, True, 40, "even-sum lattice"),
    Rung(6, "E6", 1, 2, F(3), F(1, 192), False, True, True, 72, "Lambda_6"),
    Rung(7, "E7", 1, 2, F(2), F(1, 256), False, True, True, 126, "Lambda_7"),
    Rung(8, "E8", 1, 2, F(1), F(1, 256), True, True, True, 240,
         "Lambda_8; the Gosset polytope 4_21 is its Voronoi cell"),
    Rung(9, "Lambda_9", 1, 4, F(512), F(1, 512), False, False, True, None,
         "the first laminated rung past E8; lattice optimality open"),
    Rung(10, "Best's 40-centre packing", 40, 4, F(2) ** 20, F(25, 16384),
         False, False, False, None,
         "40 spheres per cell, from a nonlinear binary code (Best 1980)"),
    Rung(11, "Leech-Sloane 72-centre packing", 72, 4, F(2) ** 22, F(81, 65536),
         False, False, False, None,
         "beats Lambda_11 and the Kappa lattice K11"),
    Rung(12, "K12 (Coxeter-Todd)", 1, 4, F(729), F(1, 729), False, False, False,
         None, "the Kappa lattice; denser than Lambda_12"),
    Rung(13, "Leech-Sloane 72-centre packing", 72, 4, F(2) ** 22, F(81, 65536),
         False, False, False, None, "beats Lambda_13 and K13"),
    Rung(14, "Lambda_14", 1, 4, F(768), F(1, 768), False, False, True, None,
         "laminated rung"),
    Rung(15, "Lambda_15", 1, 4, F(512), F(1, 512), False, False, True, None,
         "laminated rung"),
    Rung(16, "Lambda_16 = BW16 (Barnes-Wall)", 1, 4, F(256), F(1, 256), False,
         False, True, 4320,
         "Construction B on the [16,5,8] Reed-Muller code; the LP bound cannot "
         "settle it"),
    Rung(17, "Lambda_17", 1, 4, F(256), F(1, 256), False, False, True, None,
         "same centre density as E8 and BW16"),
    Rung(18, "512-centre packing", 512, 4, None, F(3 ** 18, 2 ** 36), False,
         False, False, None, "512 spheres per cell (Bierbrauer-Edel 2000)"),
    Rung(19, "record packing (6 centres)", 6, 4, None,
         F(13 ** 19, 3 ** 18 * 5 ** 21), False, False, False, None,
         "record from the antipode construction"),
    Rung(20, "record packing (5 centres)", 5, 4, None,
         F(3 ** 40, 2 ** 20 * 5 ** 21), False, False, False, None,
         "record from the antipode construction"),
    Rung(21, "record packing (4 centres)", 4, 4, None,
         F(43 ** 21, 2 ** 82 * 3 ** 23), False, False, False, None,
         "record from the antipode construction"),
    Rung(22, "record packing (3 centres)", 3, 4, None,
         F(11 ** 22, 2 ** 46 * 3 ** 21), False, False, False, None,
         "record from the antipode construction"),
    Rung(23, "record packing (2 centres)", 2, 4, None,
         F(23 ** 23, 2 ** 68 * 3 ** 24), False, False, False, None,
         "record from the antipode construction"),
    Rung(24, "Lambda_24 (Leech)", 1, 4, F(1), F(1), True, True, True, 196560,
         "Construction B/C on the Golay code; the last laminated lattice"),
)

LADDER: Mapping[int, Rung] = {r.n: r for r in ROWS}

#: The dimensions where the densest packing of any kind is known.
PROVED_PACKING: Tuple[int, ...] = tuple(r.n for r in ROWS if r.packing_proved)

#: The dimensions where the densest lattice is known.
PROVED_LATTICE: Tuple[int, ...] = tuple(r.n for r in ROWS if r.lattice_proved)


# ---------------------------------------------------------------------------
# The quantities

def _rung(n: int, ladder: Optional[Mapping[int, Rung]] = None) -> Rung:
    table = LADDER if ladder is None else ladder
    try:
        return table[n]
    except KeyError:
        raise KeyError(f"no rung for dimension {n}; the ladder is 1..24") from None


def delta_squared(n: int, ladder: Optional[Mapping[int, Rung]] = None) -> Fraction:
    """The centre density of the record in dimension ``n``, squared, exact."""
    return _rung(n, ladder).delta_squared


def gain_squared(n: int, ladder: Optional[Mapping[int, Rung]] = None) -> Fraction:
    """The record's density over the cubic grid's, squared: ``delta^2 * 4^n``."""
    return delta_squared(n, ladder) * F(4) ** n


def open_dimensions() -> List[int]:
    """The dimensions where no packing is proved optimal (19 of the 24)."""
    return [r.n for r in ROWS if not r.packing_proved]


def lattice_open_dimensions() -> List[int]:
    """The dimensions where no lattice is proved optimal (9 to 23)."""
    return [r.n for r in ROWS if not r.lattice_proved]


def not_the_laminated_rung() -> List[int]:
    """The dimensions whose record is not ``Lambda_n`` (10 of the 24)."""
    return [r.n for r in ROWS if not r.laminated_record]


# ---------------------------------------------------------------------------
# The checks.  Each takes an optional table so a control can perturb one value
# and require the check to refuse (:func:`perturbations`).

def check_determinants(ladder: Optional[Mapping[int, Rung]] = None) -> int:
    """``delta^2 == centres^2 (mu/4)^n / det`` on every row that stores a det.

    Returns the number of identities checked.  A failure raises
    :class:`AssertionError` naming the dimension and both values.
    """
    table = LADDER if ladder is None else ladder
    checked = 0
    for n in sorted(table):
        r = table[n]
        if r.det is None:
            continue
        want = F(r.centres) ** 2 * F(r.mu, 4) ** n / r.det
        if want != r.delta_squared:
            raise AssertionError(
                f"n={n}: centres^2 (mu/4)^n / det = {want}, "
                f"stored delta^2 = {r.delta_squared}")
        checked += 1
    return checked


def check_gains(ladder: Optional[Mapping[int, Rung]] = None) -> Dict[str, Any]:
    """The gain identity, and the exact power-of-two rungs of the climb.

    ``gain^2 = delta^2 4^n`` on all 24 rows; the gain squared is a power of two
    exactly at 8, 16 and 24 (``2^8``, ``2^24``, ``2^48``); and over the two
    eight-rung spans it multiplies by ``2^16`` and ``2^24``, i.e. the gain
    itself by ``2^8`` and ``2^12`` -- ``x2`` and ``x2*sqrt(2)`` per dimension,
    which is what "the record pulls away fastest where nobody has solved it"
    means exactly.
    """
    table = LADDER if ladder is None else ladder
    for n in sorted(table):
        r = table[n]
        if gain_squared(n, table) != r.delta_squared * F(4) ** n:
            raise AssertionError(f"n={n}: the gain identity failed")
        if r.delta_squared <= 0:
            raise AssertionError(f"n={n}: a density must be positive")
    powers = {8: F(2) ** 8, 16: F(2) ** 24, 24: F(2) ** 48}
    for n, want in powers.items():
        if gain_squared(n, table) != want:
            raise AssertionError(
                f"n={n}: gain^2 {gain_squared(n, table)} != {want}")
    spans = {"8->16": gain_squared(16, table) / gain_squared(8, table),
             "16->24": gain_squared(24, table) / gain_squared(16, table)}
    if spans["8->16"] != F(2) ** 16 or spans["16->24"] != F(2) ** 24:
        raise AssertionError(f"the span factors are {spans}")
    return {"rows": len(table),
            "powers": {str(n): str(q) for n, q in powers.items()},
            "spans": {k: str(v) for k, v in spans.items()}}


def check_ties(ladder: Optional[Mapping[int, Rung]] = None) -> Dict[str, Any]:
    """The equalities and the non-monotonicity the ladder is worth reading for.

    ``delta_8 = delta_16 = delta_17 = 1/16`` (three dimensions, one centre
    density), the Leech lattice is exactly 16 times E8, and the record's centre
    density is *not* monotone: ``delta_12 > delta_11 = delta_13``.
    """
    table = LADDER if ladder is None else ladder
    d = {n: delta_squared(n, table) for n in (8, 11, 12, 13, 16, 17, 24)}
    if not (d[8] == d[16] == d[17]):
        raise AssertionError(
            f"E8, BW16 and Lambda_17 must tie: {d[8]}, {d[16]}, {d[17]}")
    if d[24] != 256 * d[8]:
        raise AssertionError(
            f"Leech must be 16x E8 in centre density: {d[24]} vs {256 * d[8]}")
    if not (d[11] == d[13]):
        raise AssertionError(f"rungs 11 and 13 must tie: {d[11]} vs {d[13]}")
    if not (d[12] > d[13]):
        raise AssertionError(
            f"the record must be denser at 12 than at 13: {d[12]} vs {d[13]}")
    return {"tie_8_16_17": str(d[8]), "leech_over_e8": str(d[24] / d[8]),
            "tie_11_13": str(d[11]), "twelve_over_thirteen": str(d[12] / d[13])}


def check_dimensions(ladder: Optional[Mapping[int, Rung]] = None) -> Dict[str, Any]:
    """The proved sets are exactly what the literature has, and nothing more.

    Two questions must not be run together: proved among all packings is
    ``(1, 2, 3, 8, 24)``, proved among lattices is ``(1..8, 24)``.  The gap --
    dimensions 4 to 7 and 9 to 23 -- is where a lattice optimum and an open
    packing problem coexist or where nothing is known at all.
    """
    table = LADDER if ladder is None else ladder
    if sorted(table) != list(range(1, 25)):
        raise AssertionError("the ladder must hold every dimension 1..24")
    packing = tuple(n for n in sorted(table) if table[n].packing_proved)
    lattice = tuple(n for n in sorted(table) if table[n].lattice_proved)
    if packing != PROVED_PACKING:
        raise AssertionError(f"proved packings are {packing}, not {PROVED_PACKING}")
    if lattice != PROVED_LATTICE:
        raise AssertionError(f"proved lattices are {lattice}, not {PROVED_LATTICE}")
    if tuple(sorted(table)) != tuple(r.n for r in ROWS):
        raise AssertionError("the table changed shape under the check")
    same = [n for n in lattice if n in packing]
    if same != list(packing):
        raise AssertionError(f"a proved packing must be a proved lattice: {same}")
    return {
        "proved_packing": list(PROVED_PACKING),
        "proved_lattice": list(PROVED_LATTICE),
        "open_packing": len(open_dimensions()),
        "open_lattice": len(lattice_open_dimensions()),
        "proved_lattice_count": len(PROVED_LATTICE),
        "not_the_laminated_rung": not_the_laminated_rung(),
    }


def check_cross_module() -> Dict[str, Any]:
    """The two densities this package can compute twice must agree.

    :func:`glm_universal.reasoning.higher_lattices.centre_density` derives the
    centre density of a unimodular lattice from ``(dimension, minimum)``; E8
    and the Leech lattice are unimodular, so their squared values must equal
    the rows stored here.  This is the one independent recomputation on the
    table, and it covers 2 of the 24 rows.
    """
    from .higher_lattices import centre_density

    out: Dict[str, Any] = {}
    for n in (8, 24):
        r = LADDER[n]
        want = centre_density(n, r.mu)
        got = delta_squared(n)
        if got != want * want:
            raise AssertionError(
                f"n={n}: stored delta^2 {got} vs higher_lattices {want ** 2}")
        out[str(n)] = str(got)
    return out


# ------------------------------------------------------------------ the bridge

def _vecs(n: int, r: int) -> Any:
    return itertools.product(range(-r, r + 1), repeat=n)


def _in_layer(v: Sequence[int]) -> bool:
    """The (111) layer: integer points whose coordinates sum to zero."""
    return sum(v) == 0


def _in_D(v: Sequence[int]) -> bool:
    """``D_n``: integer points whose coordinates sum to an even number."""
    return sum(v) % 2 == 0


def _min_shell(pred: Any, n: int, r: int) -> Tuple[int, int]:
    """(least squared norm, number of vectors attaining it) in a box."""
    best, count = 0, 0
    for v in _vecs(n, r):
        if not any(v) or not pred(v):
            continue
        q = sum(c * c for c in v)
        if best == 0 or q < best:
            best, count = q, 1
        elif q == best:
            count += 1
    return best, count


def _gram_det(basis: Sequence[Sequence[int]]) -> int:
    """Determinant of the Gram matrix, exactly (fraction-free, no float)."""
    k = len(basis)
    mat = [[F(sum(a * b for a, b in zip(basis[i], basis[j]))) for j in range(k)]
           for i in range(k)]
    det = F(1)
    for i in range(k):
        piv = next((r for r in range(i, k) if mat[r][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            mat[i], mat[piv] = mat[piv], mat[i]
            det = -det
        det *= mat[i][i]
        for r in range(i + 1, k):
            f = mat[r][i] / mat[i][i]
            for c in range(i, k):
                mat[r][c] -= f * mat[i][c]
    if det.denominator != 1:
        raise AssertionError(f"a Gram determinant must be an integer, got {det}")
    return int(det)


def phi3(v: Sequence[int]) -> Tuple[Tuple[int, int, int], int]:
    """``D3 -> L x Z``: ``v = p + m(1,1,0)`` with ``p`` in the (111) layer."""
    s = sum(v)
    if s % 2:
        raise ValueError("not in D3: the coordinate sum must be even")
    m = s // 2
    return (v[0] - m, v[1] - m, v[2]), m


def phi3_inv(p: Sequence[int], m: int) -> Tuple[int, int, int]:
    """The inverse of :func:`phi3`; refuses a point that is not in the layer."""
    if sum(p) != 0:
        raise ValueError("not in the layer: the coordinate sum must be zero")
    return (p[0] + m, p[1] + m, p[2])


def psi(v: Sequence[int]) -> Tuple[Tuple[int, ...], int]:
    """``D_{n+1} -> D_n x Z`` along the last coordinate."""
    k = v[-1]
    head = list(v[:-1])
    head[0] -= k % 2
    return tuple(head), k


def psi_inv(p: Sequence[int], k: int) -> Tuple[int, ...]:
    """The inverse of :func:`psi`; refuses a point that is not in ``D_n``."""
    if not _in_D(p):
        raise ValueError("not in D_n: the coordinate sum must be even")
    head = list(p)
    head[0] += k % 2
    return tuple(head) + (k,)


_BASES: Mapping[str, Tuple[Tuple[int, ...], ...]] = {
    "L": ((1, -1, 0), (0, 1, -1)),
    "D2": ((1, 1), (1, -1)),
    "D3": ((1, 1, 0), (1, 0, 1), (1, -1, 0)),
    "D4": ((1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (1, -1, 0, 0)),
    "D5": ((1, 1, 0, 0, 0), (1, 0, 1, 0, 0), (1, 0, 0, 1, 0), (1, 0, 0, 0, 1),
           (1, -1, 0, 0, 0)),
}

#: What the bridge is checked to say: the layer's shell, ``D2``'s and the chain.
_SHELLS: Mapping[str, Tuple[int, int]] = {
    "L  (A2 layer)": (2, 6), "D2 (square)": (2, 4), "D3 (FCC)": (2, 12),
    "D4": (2, 24), "D5": (2, 40),
}


def check_bridge(r: int = 3) -> Dict[str, Any]:
    """The plane-to-lattice step, verified exactly: shells, densities, bijections.

    Enumerates the box ``[-r, r]^n``.  Returns the shell and determinant
    tables, the section ratio, the cell accounting, and the number of points
    each bijection was checked on.  A wrong determinant, shell or round trip
    raises :class:`AssertionError`.
    """
    shells = {name: _min_shell(_in_layer if name.startswith("L") else _in_D,
                               (3 if name.startswith("L") else int(name[1])),
                               r)
              for name in _SHELLS}
    for name, want in _SHELLS.items():
        if shells[name] != want:
            raise AssertionError(f"{name}: shell {shells[name]} != {want}")

    dets = {name: _gram_det(basis) for name, basis in _BASES.items()}
    want_dets = {"L": 3, "D2": 4, "D3": 4, "D4": 4, "D5": 4}
    if dets != want_dets:
        raise AssertionError(f"Gram determinants {dets} != {want_dets}")

    density = {"L": F(2, 4) ** 2 / dets["L"], "D2": F(2, 4) ** 2 / dets["D2"],
               "D3": F(2, 4) ** 3 / dets["D3"], "D4": F(2, 4) ** 4 / dets["D4"],
               "D5": F(2, 4) ** 5 / dets["D5"]}
    want_density = {"L": F(1, 12), "D2": F(1, 16), "D3": F(1, 32),
                    "D4": F(1, 64), "D5": F(1, 128)}
    if density != want_density:
        raise AssertionError(f"centre densities {density} != {want_density}")
    ratio = density["L"] / density["D2"]
    if ratio != F(4, 3):
        raise AssertionError(f"the (111)/(001) section ratio is {ratio}, not 4/3")
    if dets["L"] * ratio != dets["D3"]:
        raise AssertionError("the cell accounting det(L) * 4/3 = det(D3) failed")

    # phi: D3 <-> layer x Z, both ways, on the box.
    seen: Dict[Tuple[int, Tuple[int, ...]], Tuple[int, ...]] = {}
    for v in _vecs(3, r):
        if not _in_D(v):
            continue
        p, m = phi3(v)
        if (m, p) in seen:
            raise AssertionError(f"phi is not injective at {v}")
        seen[(m, p)] = tuple(v)
        if phi3_inv(p, m) != tuple(v) or not _in_layer(p):
            raise AssertionError(f"phi does not round-trip at {v}")
    for p in _vecs(3, r):
        if not _in_layer(p):
            continue
        for m in range(-r, r + 1):
            v = phi3_inv(p, m)
            if not _in_D(v) or phi3(v) != (tuple(p), m):
                raise AssertionError(f"phi^-1 does not round-trip at {(p, m)}")

    # psi: D_{n+1} <-> D_n x Z for n = 3, 4.
    psi_points: Dict[str, int] = {}
    for n in (3, 4):
        placed: Dict[Tuple[int, Tuple[int, ...]], Tuple[int, ...]] = {}
        for v in _vecs(n + 1, r):
            if not _in_D(v):
                continue
            p, k = psi(v)
            if (k, p) in placed:
                raise AssertionError(f"psi is not injective at {v}")
            placed[(k, p)] = tuple(v)
            if psi_inv(p, k) != tuple(v) or not _in_D(p):
                raise AssertionError(f"psi does not round-trip at {v}")
        for p in _vecs(n, r):
            if not _in_D(p):
                continue
            for k in range(-r, r + 1):
                v = psi_inv(p, k)
                if not _in_D(v) or psi(v) != (tuple(p), k):
                    raise AssertionError(f"psi^-1 does not round-trip at {(p, k)}")
        psi_points[f"D{n + 1}"] = len(placed)

    return {
        "box": f"[-{r}, {r}]",
        "shells": {name: list(sh) for name, sh in shells.items()},
        "determinants": dict(dets),
        "densities": {name: str(q) for name, q in density.items()},
        "section_ratio": str(ratio),
        "cell_accounting": f"{dets['L']} * {ratio} = {dets['D3']}",
        "bijection_points": {"D3": len(seen), **psi_points},
    }


# ---------------------------------------------------------------------------
# The controls: a check that cannot fail is not a measurement

def perturbations() -> List[Dict[str, Any]]:
    """Three controlled mutations, each of which a check must refuse.

    The point is not that the checks pass on the real table but that they would
    notice -- so each control breaks one claim and records the refusal.
    """
    out: List[Dict[str, Any]] = []

    swapped = dict(LADDER)
    a, b = LADDER[12], LADDER[13]
    swapped[12] = Rung(**{**a.__dict__, "delta_squared": b.delta_squared})
    swapped[13] = Rung(**{**b.__dict__, "delta_squared": a.delta_squared})
    out.append(_refusal("swap the 12 and 13 densities (the ties and the "
                        "non-monotonicity)", check_ties, swapped))

    invented = dict(LADDER)
    nine = LADDER[9]
    invented[9] = Rung(**{**nine.__dict__, "packing_proved": True})
    out.append(_refusal("mark dimension 9's packing proved (the proved set)",
                        check_dimensions, invented))

    wrong_det = dict(LADDER)
    twelve = LADDER[12]
    wrong_det[12] = Rung(**{**twelve.__dict__, "det": F(727)})
    out.append(_refusal("give K12 the determinant 727 (the determinant identity)",
                        check_determinants, wrong_det))
    return out


def _refusal(name: str, check: Any, ladder: Mapping[int, Rung]) -> Dict[str, Any]:
    """Run ``check`` on a perturbed table and record whether it refused."""
    try:
        check(ladder)
    except AssertionError as exc:
        return {"control": name, "refused": True, "why": str(exc)}
    return {"control": name, "refused": False, "why": "the check accepted it"}


# ---------------------------------------------------------------------------

def ladder_report() -> Dict[str, Any]:
    """Every check in one read: the rows, the counts, the verdicts, the controls.

    This is the function the study names as *Recomputed by*: a pass means the
    stored table reproduces itself exactly, the proved sets are the literature's,
    the two densities this package can compute twice agree, and the bridge is a
    bijection both ways on the enumerated box.
    """
    controls = perturbations()
    return {
        "rows": [
            {"n": r.n, "name": r.name, "centres": r.centres, "mu": r.mu,
             "det": None if r.det is None else str(r.det),
             "delta_squared": str(r.delta_squared),
             "gain_squared": str(gain_squared(r.n)),
             "packing_proved": r.packing_proved,
             "lattice_proved": r.lattice_proved,
             "laminated_record": r.laminated_record,
             "kissing": r.kissing, "note": r.note}
            for r in ROWS],
        "determinants": check_determinants(),
        "gains": check_gains(),
        "ties": check_ties(),
        "dimensions": check_dimensions(),
        "cross_module": check_cross_module(),
        "bridge": check_bridge(),
        "perturbations": controls,
        "ok": all(c["refused"] for c in controls),
    }


def describe() -> str:
    """The table and the verdicts, as text."""
    out = [f"{'n':>3}  {'packing':<34}{'centres':>8}{'delta^2':>22}"
           f"{'gain^2':>26}  proved"]
    for r in ROWS:
        proved = ("packing + lattice" if r.packing_proved and r.lattice_proved
                  else "lattice only" if r.lattice_proved
                  else "nothing")
        det = "no det" if r.det is None else f"det {r.det}"
        out.append(f"{r.n:>3}  {r.name:<34}{r.centres:>8}"
                   f"{str(r.delta_squared):>22}{str(gain_squared(r.n)):>26}"
                   f"  {proved} ({det})")
    report = ladder_report()
    out.append("")
    out.append(f"determinant identities  {report['determinants']} rows")
    out.append(f"gain identities          {report['gains']['rows']} rows; "
               f"gain^2 = {report['gains']['powers']['8']} / "
               f"{report['gains']['powers']['16']} / "
               f"{report['gains']['powers']['24']} at 8 / 16 / 24;"
               f" spans {report['gains']['spans']['8->16']} and "
               f"{report['gains']['spans']['16->24']}")
    ties = report["ties"]
    out.append(f"ties                     E8 = BW16 = Lambda_17 = {ties['tie_8_16_17']}"
               f" in delta^2; Leech/E8 = {ties['leech_over_e8']} in delta^2"
               f" (16 in delta); delta^2 12 over 13 = "
               f"{ties['twelve_over_thirteen']}")
    dims = report["dimensions"]
    out.append(f"proved                   packing {dims['proved_packing']};"
               f" lattice {dims['proved_lattice']}")
    out.append(f"open                     {dims['open_packing']} dimensions for"
               f" packings, {dims['open_lattice']} for lattices; the record is"
               f" not Lambda_n in {dims['not_the_laminated_rung']}")
    bridge = report["bridge"]
    out.append(f"the bridge               shells {bridge['shells']}")
    out.append(f"                         densities {bridge['densities']};"
               f" (111)/(001) = {bridge['section_ratio']};"
               f" {bridge['cell_accounting']}")
    out.append(f"                         bijections on {bridge['box']}:"
               f" {bridge['bijection_points']}")
    for control in report["perturbations"]:
        out.append(f"control                  {control['control']}: "
                   f"{'refused' if control['refused'] else 'ACCEPTED'}"
                   f" ({control['why']})")
    return "\n".join(out)
