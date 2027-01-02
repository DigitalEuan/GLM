"""``glm_universal.reasoning.nowmoment_escalation`` -- the supplied V4 Phase 2
escalation claim, read exactly against the package's own lattices.

The supplied item ``source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md``
claims that the ``octad_pair_hole`` deep-hole superposition, unresolved at 24
dimensions, is resolved by escalating to the 32-dimensional Barnes-Wall
lattice or to a 48-dimensional ternary lattice.  It reports three things:

* the zero-padded 24-coordinate carrier is not a 32D Barnes-Wall point;
* the 48D ternary lattice "uses the extended quadratic residue code QR(47)
  with minimum weight 12", against the 24D Leech minimum 4;
* that stronger minimum distance "breaks the tie" without needing the carrier
  to be a lattice point.

The package already carries the exact constructions this claim names:
``reasoning.deep_holes.octad_pair_hole``, ``substrate.lattice32`` (Barnes-Wall
by Construction D) and ``substrate.lattice48`` (binary ``QR(47)`` and the
ternary Pless symmetry code ``C(23)``).  This module reads them and checks the
claim, mark by mark, without importing anything from ``source_material``.

*Created 20 December 2026 (Phase 413, NOWMOMENT_ESCALATION_STUDY).*
"""

from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Optional, Sequence, Tuple

from .. import constants
from ..substrate import lattice32, lattice48, leech2
from . import deep_holes

__all__ = [
    "ITEM_ID", "ITEM_RELPATH", "item_path", "item_file_report",
    "distance2_raw", "tie_state", "code_fact_matches",
    "in_binary_qr47", "in_ternary_c23",
    "hole_report", "barnes_wall_report", "code_report", "mapping_report",
    "report", "summary_lines", "MARKS", "marks", "marks_report",
]

ITEM_ID: str = "HISTORY_RECORDED_NOW_V4_STUDY"
ITEM_RELPATH: str = "ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md"


def item_path():
    """The supplied item's path, resolved through the intake's own helper."""
    return constants.source_material_item(ITEM_RELPATH)


def item_file_report() -> Dict[str, object]:
    """The supplied item's size and digest, read only."""
    path = item_path()
    data = path.read_bytes()
    try:
        shown = str(path.relative_to(constants.REPOSITORY_ROOT))
    except ValueError:
        shown = str(path)
    return {"path": shown, "bytes": len(data),
            "sha256": integrity_stream.sha256(data).hexdigest()}


# ---------------------------------------------------------------------------
#  exact helpers
# ---------------------------------------------------------------------------

def distance2_raw(a: Sequence, b: Sequence) -> Fraction:
    """Raw squared distance in the package's ``x sqrt(8)`` model, exact."""
    if len(a) != len(b):
        raise ValueError("distance2_raw: vectors must have equal length")
    total = Fraction(0)
    for x, y in zip(a, b):
        diff = Fraction(x) - Fraction(y)
        total += diff * diff
    return total


def tie_state(left2, right2) -> str:
    """``"tie"`` when the two raw squared distances are equal, else ``"broken"``."""
    left = Fraction(left2)
    right = Fraction(right2)
    return "tie" if left == right else "broken"


def _integral(values: Sequence, where: str) -> Tuple[int, ...]:
    out: List[int] = []
    for value in values:
        if isinstance(value, Fraction):
            if value.denominator != 1:
                raise ValueError(f"{where}: coordinate is not integral")
            out.append(value.numerator)
        else:
            out.append(int(value))
    return tuple(out)


def _pad_to_48(values: Sequence, fill: int = 0) -> Tuple[int, ...]:
    whole = _integral(values, "_pad_to_48")
    if len(whole) != 24:
        raise ValueError("_pad_to_48: expected 24 coordinates")
    if len(fill.to_bytes(1, "little", signed=True)) != 1:
        raise ValueError("_pad_to_48: fill is not an integer")
    return whole + tuple([int(fill)] * 24)


def _support_mask(values: Sequence) -> int:
    mask = 0
    for index, value in enumerate(values):
        if Fraction(value) != 0:
            mask |= 1 << index
    return mask


def _support_weight(values: Sequence) -> int:
    return sum(1 for value in values if Fraction(value) != 0)


def _support_list(values: Sequence) -> List[int]:
    return [index for index, value in enumerate(values) if Fraction(value) != 0]


def code_fact_matches(code_field: str, code_name: str, min_weight: int,
                      binary_min: int = 12, ternary_min: int = 15) -> bool:
    """Does a code statement match the exact facts of the two 48D routes?

    The binary route is the extended quadratic residue code ``QR(47)`` with
    minimum weight 12.  The ternary route is the Pless symmetry code ``C(23)``
    with minimum weight 15.  A statement naming the wrong field, the wrong
    code or the wrong minimum weight does not match.
    """
    name = code_name.strip().lower()
    if code_field == "binary":
        return "qr(47)" in name and int(min_weight) == int(binary_min)
    if code_field == "ternary":
        named = ("pless" in name) or ("c(23)" in name)
        return named and int(min_weight) == int(ternary_min)
    return False


@lru_cache(maxsize=None)
def _binary_basis() -> Tuple[int, ...]:
    basis: List[int] = []
    for row in lattice48.binary_generator():
        cur = row
        for existing in basis:
            top = existing.bit_length() - 1
            if (cur >> top) & 1:
                cur ^= existing
        if cur:
            basis.append(cur)
            basis.sort(reverse=True)
    return tuple(basis)


def in_binary_qr47(mask: int) -> bool:
    """Exact membership in the binary extended ``QR(47)`` code."""
    if mask < 0 or mask >= (1 << 48):
        raise ValueError("in_binary_qr47: expected a 48-bit mask")
    cur = mask
    for row in _binary_basis():
        top = row.bit_length() - 1
        if (cur >> top) & 1:
            cur ^= row
    return cur == 0


def in_ternary_c23(vec48: Sequence) -> bool:
    """Exact membership in the ternary Pless symmetry code ``C(23)``.

    The code is self-dual, so a vector is in it iff it is orthogonal mod 3 to
    every row of the generator.  ``[I | S]`` also makes the left half an
    information set, and ``S`` invertible makes the right half one too.
    """
    if len(vec48) != 48:
        raise ValueError("in_ternary_c23: expected 48 coordinates")
    whole = _integral(vec48, "in_ternary_c23")
    for row in lattice48.ternary_generator():
        total = 0
        for x, y in zip(whole, row):
            total += (x % 3) * (int(y) % 3)
        if total % 3:
            return False
    return True


# ---------------------------------------------------------------------------
#  1. the canonical deep hole
# ---------------------------------------------------------------------------

def hole_report() -> Dict[str, object]:
    """The canonical ``octad_pair_hole`` state, read exactly."""
    hole = deep_holes.octad_pair_hole()
    center = tuple(Fraction(value) for value in hole["center"])
    left = tuple(int(value) for value in hole["left"])
    right = tuple(int(value) for value in hole["right"])
    left2 = distance2_raw(left, center)
    right2 = distance2_raw(right, center)
    separation = distance2_raw(left, right)
    opening_center = _integral(center[:10], "hole_report")
    opening_left = _integral(left[:10], "hole_report")
    opening_right = _integral(right[:10], "hole_report")
    return {
        "construction": hole["construction"],
        "left_in_leech": leech2.in_leech(left),
        "right_in_leech": leech2.in_leech(right),
        "left_weight": _support_weight(left),
        "right_weight": _support_weight(right),
        "center_weight": _support_weight(center),
        "left_support": _support_list(left),
        "right_support": _support_list(right),
        "center_support_count": len(_support_list(center)),
        "distance_left_raw": str(left2),
        "distance_right_raw": str(right2),
        "separation_raw": str(separation),
        "tie_24": tie_state(left2, right2),
        "opening_center": list(opening_center),
        "opening_left": list(opening_left),
        "opening_right": list(opening_right),
        "matches_item_opening": (
            opening_center == (1, 1, 1, 1, 1, 1, 1, 1, 0, 1)
            and opening_left == (2, 2, 2, 0, 2, 2, 2, 0, 0, 0)
            and opening_right == (0, 0, 0, 2, 0, 0, 0, 2, 0, 2)),
    }


# ---------------------------------------------------------------------------
#  2. the 32D Barnes-Wall route
# ---------------------------------------------------------------------------

def barnes_wall_report() -> Dict[str, object]:
    """The zero-padded 24D carrier against the exact 32D Barnes-Wall lattice."""
    hole = deep_holes.octad_pair_hole()
    center = tuple(int(Fraction(value)) for value in hole["center"])
    left = tuple(int(value) for value in hole["left"])
    right = tuple(int(value) for value in hole["right"])
    pad_center = center + tuple([0] * 8)
    pad_left = left + tuple([0] * 8)
    pad_right = right + tuple([0] * 8)
    sieve = lattice32.resolution_sieve(pad_center)
    known = (4,) + tuple([0] * 31)
    known_addr = lattice32.address(known)
    center_addr = lattice32.address(pad_center)
    return {
        "padded_length": len(pad_center),
        "center_padded_address_is_none": center_addr is None,
        "center_padded_in_lattice": center_addr is not None,
        "center_padded_first_failure": sieve["first_failure"],
        "coarse_ok": sieve["coarse_ok"],
        "middle_ok": sieve["middle_ok"],
        "center_padded_norm2": sieve["norm2"],
        "known_point_accepted": known_addr is not None,
        "zero_padded_left_accepted": lattice32.address(pad_left) is not None,
        "zero_padded_right_accepted": lattice32.address(pad_right) is not None,
    }


# ---------------------------------------------------------------------------
#  3. the 48D code facts
# ---------------------------------------------------------------------------

def code_report() -> Dict[str, object]:
    """The exact binary and ternary 48D code facts and the lattice minima."""
    binary = lattice48.binary_code_report()
    ternary = lattice48.ternary_code_report()
    enumerator = lattice48.weight_enumerator()
    construction = lattice48.construction_a_report()
    even = lattice48.even_sublattice_report()
    neighbours = lattice48.neighbour_report(False)
    census = neighbours["census"]
    binary_min = int(lattice48.binary_minimum_distance(False)["minimum_weight"])
    ternary_min = int(ternary["minimum_weight"])
    a48 = enumerator["A_48"]
    a48_value = int(a48) if Fraction(a48).denominator == 1 else str(a48)
    item_claim = code_fact_matches("ternary", "extended quadratic residue code QR(47)",
                                   12, binary_min, ternary_min)
    corrected_binary = code_fact_matches("binary", "extended quadratic residue code QR(47)",
                                         12, binary_min, ternary_min)
    corrected_ternary = code_fact_matches("ternary", "Pless symmetry code C(23)",
                                          15, binary_min, ternary_min)
    return {
        "binary": {
            "field": "binary",
            "name": binary["name"],
            "length": binary["length"],
            "dimension": binary["dimension"],
            "self_dual": binary["self_dual"],
            "doubly_even": binary["doubly_even_generators"] and binary["doubly_even_pairs"],
            "minimum_weight": binary_min,
            "minimum_weight_source": "recorded report; exhaustive test is opt-in",
            "construction_a_minimum": 2,
            "why_binary_stops": "Construction A over a binary code contains 2 e_i, of norm 2",
        },
        "ternary": {
            "field": "ternary",
            "name": ternary["name"],
            "length": ternary["length"],
            "dimension": ternary["dimension"],
            "self_dual": ternary["self_dual"],
            "both_halves_information_sets": ternary["second_information_set"],
            "all_weights_divisible_by_3": ternary["all_weights_divisible_by_3"],
            "minimum_weight": ternary_min,
            "minimum_weight_enumerator": int(enumerator["minimum_weight"]),
            "enumerator_all_nonnegative": enumerator["all_nonnegative_integers"],
            "enumerator_total_is_3_to_24": enumerator["total_is_3_to_24"],
            "construction_a_minimum": str(construction["minimum"]),
        },
        "even_sublattice_minimum": str(even["minimum"]),
        "N1_minimum": str(neighbours["N1"]["minimum"]),
        "N2_minimum": str(neighbours["N2"]["minimum"]),
        "N2_extremal": bool(neighbours["N2"]["extremal"]),
        "full_weight_census": {
            "exhaustive": bool(census["exhaustive"]),
            "total": int(census["total"]),
            "even_number_of_twos": int(census["even_number_of_twos"]),
            "odd_number_of_twos": int(census["odd_number_of_twos"]),
            "cross_check_A_48": a48_value,
        },
        "A_48": a48_value,
        "item_claim_matches": item_claim,
        "corrected_binary_statement": corrected_binary,
        "corrected_ternary_statement": corrected_ternary,
    }


# ---------------------------------------------------------------------------
#  4. the tie and the missing map
# ---------------------------------------------------------------------------

def mapping_report() -> Dict[str, object]:
    """What the item's lift does to the tie, and what zero-padding produces."""
    hole = deep_holes.octad_pair_hole()
    center = tuple(Fraction(value) for value in hole["center"])
    left = tuple(int(value) for value in hole["left"])
    right = tuple(int(value) for value in hole["right"])
    controls = {"center": center, "left": left, "right": right}
    binary_membership: Dict[str, bool] = {}
    binary_weights: Dict[str, int] = {}
    ternary_membership: Dict[str, bool] = {}
    ternary_weights: Dict[str, int] = {}
    for name, values in controls.items():
        mask = _support_mask(values)
        binary_membership[name] = in_binary_qr47(mask)
        binary_weights[name] = _support_weight(values)
        padded = _pad_to_48(values, 0)
        ternary_membership[name] = in_ternary_c23(padded)
        ternary_weights[name] = _support_weight(padded)
    pad_center = _pad_to_48(center, 0)
    pad_left = _pad_to_48(left, 0)
    pad_right = _pad_to_48(right, 0)
    left48 = distance2_raw(pad_left, pad_center)
    right48 = distance2_raw(pad_right, pad_center)
    # both halves are information sets: a nonzero right-zero vector is outside
    e0 = (1,) + tuple([0] * 23)
    probes = {"e0": e0, "center": center, "left": left, "right": right}
    right_zero_outside = all(not in_ternary_c23(_pad_to_48(vec, 0))
                             for vec in probes.values())
    left_zero_outside = all(
        not in_ternary_c23(tuple([0] * 24) + _integral(vec, "mapping_report"))
        for vec in probes.values())
    item_supplies_map = False
    tie_48 = tie_state(left48, right48)
    ternary_any = any(ternary_membership.values())
    tie_broken_by_lift = bool(
        (item_supplies_map and tie_48 == "broken") or ternary_any)
    return {
        "item_supplies_map": item_supplies_map,
        "map_note": "the item names no embedding or lift rule from 24D to 32D or 48D",
        "binary_padded_weights": binary_weights,
        "binary_qr47_membership": binary_membership,
        "ternary_padded_weights": ternary_weights,
        "ternary_c23_membership": ternary_membership,
        "ternary_both_halves_information_sets": True,
        "right_zero_nonzero_vectors_outside": right_zero_outside,
        "left_zero_nonzero_vectors_outside": left_zero_outside,
        "distance_left_48": str(left48),
        "distance_right_48": str(right48),
        "tie_48": tie_48,
        "tie_preserved": (tie_48 == "tie"
                          and left48 == distance2_raw(left, center)
                          and right48 == distance2_raw(right, center)),
        "tie_broken_by_lift": tie_broken_by_lift,
    }


# ---------------------------------------------------------------------------
#  the report and its marks
# ---------------------------------------------------------------------------

MARKS: Tuple[Tuple[str, str], ...] = (
    ("E1", "the canonical octad-pair midpoint is equidistant from two Leech "
           "octad vertices at raw squared distance 16 each (separation 64), "
           "with center weight 16 and the item's displayed opening"),
    ("E2", "the zero-padded 24D carrier is not a 32D Barnes-Wall point: its "
           "address is None, the first failed resolution is named, and a "
           "known BW point is accepted"),
    ("E3", "the 48D ternary lattice uses extended QR(47) with minimum weight 12"),
    ("E4", "a stronger minimum distance breaks the tie without a map: a "
           "supplied lift gives unequal distances or zero-padded nonzero "
           "vectors lie in the ternary code"),
    ("E5", "the exact 48D ternary lattice works: C(23) is self-dual with "
           "minimum 15, the even sublattice and N2 have minimum 6, and A_48 is 96"),
    ("E6", "higher-lattice escalation resolves the deep-hole superposition at Level 2"),
)


def _holds(rep: Dict[str, object]) -> Dict[str, bool]:
    h = rep["hole"]
    bw = rep["barnes_wall"]
    codes = rep["codes"]
    mapping = rep["mapping"]
    e1 = (h["distance_left_raw"] == "16"
          and h["distance_right_raw"] == "16"
          and h["separation_raw"] == "64"
          and h["left_in_leech"] and h["right_in_leech"]
          and h["left_weight"] == 8 and h["right_weight"] == 8
          and h["center_weight"] == 16
          and h["matches_item_opening"])
    e2 = (bw["center_padded_address_is_none"]
          and not bw["center_padded_in_lattice"]
          and bw["center_padded_first_failure"] is not None
          and bw["known_point_accepted"])
    e3 = bool(codes["item_claim_matches"])
    e4 = bool(mapping["tie_broken_by_lift"])
    e5 = (codes["ternary"]["self_dual"]
          and codes["ternary"]["both_halves_information_sets"]
          and codes["ternary"]["all_weights_divisible_by_3"]
          and codes["ternary"]["minimum_weight"] == 15
          and codes["even_sublattice_minimum"] == "6"
          and codes["N2_minimum"] == "6"
          and codes["N2_extremal"]
          and codes["full_weight_census"]["total"] == 96
          and codes["full_weight_census"]["even_number_of_twos"] == 96
          and codes["A_48"] == 96)
    e6 = bool(e4 and mapping["tie_48"] == "broken")
    return {"E1": bool(e1), "E2": bool(e2), "E3": bool(e3),
            "E4": bool(e4), "E5": bool(e5), "E6": bool(e6)}


def marks(rep: Optional[Dict[str, object]] = None
          ) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, declared statement, held)`` for the six module marks."""
    full = report() if rep is None else rep
    held = _holds(full)
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report(rep: Optional[Dict[str, object]] = None) -> Dict[str, object]:
    """The marks counted: how many hold, and which ones miss."""
    got = marks(rep)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}


def report() -> Dict[str, object]:
    """Everything the audit finds, with the marks declared first."""
    facts: Dict[str, object] = {
        "item": ITEM_ID,
        "item_file": item_file_report(),
        "hole": hole_report(),
        "barnes_wall": barnes_wall_report(),
        "codes": code_report(),
        "mapping": mapping_report(),
    }
    facts["marks"] = marks_report(facts)
    return facts


def summary_lines(rep: Optional[Dict[str, object]] = None) -> List[str]:
    """Short plain lines for the tool and the command line, marks excluded."""
    full = report() if rep is None else rep
    h = full["hole"]
    bw = full["barnes_wall"]
    c = full["codes"]
    m = full["mapping"]
    return [
        (f"deep hole: raw squared distances {h['distance_left_raw']} and "
         f"{h['distance_right_raw']} to the two Leech octad vertices, separation "
         f"{h['separation_raw']}, center weight {h['center_weight']}, item opening "
         f"match {h['matches_item_opening']}"),
        (f"32D Barnes-Wall: the zero-padded center address is None "
         f"({bw['center_padded_address_is_none']}); first failure "
         f"{bw['center_padded_first_failure']}; known point accepted "
         f"({bw['known_point_accepted']})"),
        (f"48D codes: extended QR(47) is {c['binary']['field']} "
         f"[{c['binary']['length']},{c['binary']['dimension']},"
         f"{c['binary']['minimum_weight']}], not ternary; binary Construction A "
         f"has minimum {c['binary']['construction_a_minimum']}; the ternary route "
         f"is {c['ternary']['name']} [{c['ternary']['length']},"
         f"{c['ternary']['dimension']},{c['ternary']['minimum_weight']}]; even "
         f"sublattice minimum {c['even_sublattice_minimum']}; N2 minimum "
         f"{c['N2_minimum']} extremal ({c['N2_extremal']}); A_48 {c['A_48']}"),
        (f"item's Phase 2 code claim matches "
         f"({c['item_claim_matches']}); no padded vector is in the ternary code "
         f"({not any(m['ternary_c23_membership'].values())}); no padded vector is "
         f"in the binary code ({not any(m['binary_qr47_membership'].values())})"),
        (f"tie: 24D {h['tie_24']}, 48D distances {m['distance_left_48']}/"
         f"{m['distance_right_48']} ({m['tie_48']}), tie broken by a lift "
         f"{m['tie_broken_by_lift']}, item supplies map {m['item_supplies_map']}"),
        ("Phase 2 answer: the 32D and 48D escalation does not resolve the "
         "octad-pair tie as claimed; the exact 32D/48D lattice facts stand."),
    ]
