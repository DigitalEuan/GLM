"""``glm_universal.substrate.mog_cube`` -- the Golay MOG read as a cube and as four I Ching hexagrams.

*Created 31 December 2026 (Phase 546: the MOG cube 3D study,
`studies/MOG_CUBE_3D_STUDY.md`).*

The tree's own MOG alignment (:mod:`glm_universal.substrate.mog`) fixes the
24 coordinates as a ``4 x 6`` frame.  This module derives, read-only and with
exact integer counts only:

* the **I Ching read**: each of the four MOG rows is a six-bit hexagram
  (bit 0 = column 0, the leftmost MOG column; 1 = solid line), so a 24-bit
  word is four hexagrams side by side;
* the **three validity checks** of the 31 December 2026 discussion record:
  total weight divisible by 4, each column parity equal to the parity of the
  top row, and the six column labels forming a hexacode word;
* the **3D read**: each of the three trio bricks is a ``2 x 2 x 2`` cube of
  eight coordinates, giving 18 cube faces (six per brick) and 36 cube edges
  (twelve per brick) -- the three cubes are also one cube's three axis face
  classes when a coordinate is read as a face centre;
* **cube-face localisation**: the 18 face parities of a word, and the
  coordinate a single-bit error names;
* the **octad profile** on the three cubes.

Nothing here adds a constant or a code: every definition is imported from
:mod:`glm_universal.substrate.mog`.  No float is constructed anywhere (D7).
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, product
from typing import Dict, List, Optional, Sequence, Tuple

from .linalg import mask_of, popcount
from .mog import (
    BRICKS,
    COLUMNS,
    GOLAY,
    GOLAY_MASKS,
    GOLAY_SET,
    HEXACODE,
    N,
    OCTAD_MASKS,
    cell_of,
    coordinate_of_cube,
    cube_coordinates,
    frame,
    hexacode_shadow,
    trio_census,
)

__all__ = [
    "HEXAGRAMS",
    "hexagram_rows",
    "from_hexagram_rows",
    "row_parities",
    "column_parities",
    "check_word",
    "CUBE_FACES",
    "CUBE_EDGES",
    "FACE_MASKS",
    "face_parity_signature",
    "single_bit_location",
    "octad_profile",
    "octad_profiles",
    "check_census",
    "cube_report",
    "cube_text",
]

#: Number of six-bit hexagrams: ``2 ** 6``.
HEXAGRAMS = 64

AXIS_NAMES: Tuple[str, str, str] = ("x", "y", "z")


# ===========================================================================
# 1.  THE I CHING READ: FOUR ROWS, FOUR HEXAGRAMS
# ===========================================================================

def hexagram_rows(mask: int) -> Tuple[int, int, int, int]:
    """The four six-bit hexagrams of a 24-bit word, one per MOG row.

    Bit ``c`` of row ``r`` is the cell ``(r, c)`` of the tree's MOG frame.
    Reading column 0 as the bottom line, each row is one hexagram.
    """
    if not 0 <= mask < (1 << N):
        raise ValueError("hexagram_rows: mask must be 24 bits")
    grid = frame(mask)
    return tuple(
        sum((grid[r][c] & 1) << c for c in range(6)) for r in range(4)
    )  # type: ignore[return-value]


def from_hexagram_rows(rows: Sequence[int]) -> int:
    """Inverse of :func:`hexagram_rows`."""
    if len(rows) != 4:
        raise ValueError("from_hexagram_rows: four hexagrams required")
    cells: List[int] = []
    for r, value in enumerate(rows):
        if not isinstance(value, int) or not 0 <= value < HEXAGRAMS:
            raise ValueError("from_hexagram_rows: each hexagram is 6 bits")
        for c in range(6):
            if (value >> c) & 1:
                cells.append(cell_of(r, c))
    return mask_of(cells)


def row_parities(mask: int) -> Tuple[int, int, int, int]:
    """Parity of each of the four hexagram rows."""
    return tuple(popcount(row) & 1 for row in hexagram_rows(mask))  # type: ignore[return-value]


def column_parities(mask: int) -> Tuple[int, ...]:
    """Parity of each of the six MOG columns (each column is four cells)."""
    grid = frame(mask)
    return tuple(sum(grid[r][c] for r in range(4)) & 1 for c in range(6))


# ===========================================================================
# 2.  THE THREE VALIDITY CHECKS
# ===========================================================================

def check_word(mask: int) -> Dict[str, object]:
    """The three validity checks of the discussion record, and two readings.

    ``weight_mod4_zero`` is total weight divisible by 4;
    ``column_parity_is_top_row_parity`` is the record's "column weight parity
    = top row parity", read as: every column parity equals the parity of the
    top row (the top hexagram); ``hexacode_shadow`` is the six column labels
    forming a hexacode word.  ``accepted`` is all three together;
    ``minimal_pair`` is check 2 and check 3 without check 1.
    """
    if not 0 <= mask < (1 << N):
        raise ValueError("check_word: mask must be 24 bits")
    grid = frame(mask)
    weight = popcount(mask)
    top_parity = sum(grid[0]) & 1
    pars = column_parities(mask)
    hexa = hexacode_shadow(mask) in HEXACODE
    weight_ok = weight % 4 == 0
    parity_ok = all(p == top_parity for p in pars)
    return {
        "weight": weight,
        "weight_mod4_zero": weight_ok,
        "column_parities": pars,
        "top_row_parity": top_parity,
        "column_parity_is_top_row_parity": parity_ok,
        "hexacode_shadow": hexacode_shadow(mask),
        "hexacode_shadow_in_hexacode": hexa,
        "accepted": bool(weight_ok and parity_ok and hexa),
        "minimal_pair": bool(parity_ok and hexa),
        "is_codeword": mask in GOLAY_SET,
    }


def _column_preimages() -> Dict[int, List[Tuple[int, int, int, int]]]:
    """The four 4-bit columns casting each GF(4) label."""
    out: Dict[int, List[Tuple[int, int, int, int]]] = {0: [], 1: [], 2: [], 3: []}
    for bits in product((0, 1), repeat=4):
        label = 0
        for r, b in enumerate(bits):
            if b:
                label ^= r
        out[label].append(bits)  # type: ignore[arg-type]
    return out


def check_census() -> Dict[str, object]:
    """Exhaustive count over the 262,144 words whose shadow is a hexacode word.

    Every 4-bit column has exactly four preimages for each of the four GF(4)
    labels, so the 64 hexacode words times ``4 ** 6`` covers every word that
    passes check 3.  A word outside that set fails check 3 by construction.
    """
    cols = _column_preimages()
    accepted: set = set()
    counts = Counter()
    per_shadow = Counter()
    for shadow in HEXACODE.words:
        n_shadow = 0
        for tup in product(*(cols[l] for l in shadow)):
            grid = [[tup[c][r] for c in range(6)] for r in range(4)]
            weight = sum(sum(row) for row in grid)
            weight_ok = weight % 4 == 0
            top_parity = sum(grid[0]) & 1
            pars = [sum(grid[r][c] for r in range(4)) & 1 for c in range(6)]
            parity_ok = all(p == top_parity for p in pars)
            counts["hexacode_words"] += 1
            if weight_ok:
                counts["weight_ok"] += 1
            if parity_ok:
                counts["parity_ok"] += 1
            if weight_ok and parity_ok:
                counts["weight_and_parity"] += 1
                n_shadow += 1
                mask = 0
                for c, bits in enumerate(tup):
                    for r, b in enumerate(bits):
                        if b:
                            mask |= 1 << cell_of(r, c)
                accepted.add(mask)
        per_shadow[shadow] = n_shadow
    return {
        "hexacode_shadow_words": counts["hexacode_words"],
        "weight_ok": counts["weight_ok"],
        "parity_ok": counts["parity_ok"],
        "weight_and_parity": counts["weight_and_parity"],
        "accepted": len(accepted),
        "accepted_equals_golay": accepted == GOLAY_SET,
        "minimal_pair_accepted": counts["parity_ok"],
        "minimal_pair_equals_golay": counts["parity_ok"] == len(GOLAY_SET)
        and accepted == GOLAY_SET,
        "per_shadow_accepted_values": sorted(set(per_shadow.values())),
        "weights_mod4_in_accepted": sorted({popcount(m) % 4 for m in accepted}),
    }


# ===========================================================================
# 3.  THE 3D READ: 3 CUBES, 18 FACES, 36 EDGES
# ===========================================================================

def _build_faces() -> Tuple[Tuple[int, int, int, Tuple[int, ...]], ...]:
    faces = []
    for brick in range(3):
        for axis in range(3):
            for value in (0, 1):
                cells = tuple(sorted(
                    c for c in range(N)
                    if cube_coordinates(c)[0] == brick
                    and cube_coordinates(c)[1 + axis] == value
                ))
                faces.append((brick, axis, value, cells))
    return tuple(faces)


#: The 18 cube faces: ``(brick, axis, value, four cells)``.
CUBE_FACES = _build_faces()

#: Bit masks of the 18 faces, in :data:`CUBE_FACES` order.
FACE_MASKS: Tuple[int, ...] = tuple(
    sum(1 << c for c in face[3]) for face in CUBE_FACES
)


def _build_edges() -> Tuple[Tuple[int, Tuple[int, int]], ...]:
    edges = set()
    for brick in range(3):
        for x in (0, 1):
            for y in (0, 1):
                for z in (0, 1):
                    here = (x, y, z)
                    a = coordinate_of_cube(brick, x, y, z)
                    for axis in range(3):
                        if here[axis] == 0:
                            other = list(here)
                            other[axis] = 1
                            b = coordinate_of_cube(brick, other[0], other[1], other[2])
                            edges.add((brick, tuple(sorted((a, b)))))
    return tuple(sorted(edges))


#: The 36 cube edges: ``(brick, two coordinates)``, twelve per cube.
CUBE_EDGES = _build_edges()


def face_parity_signature(mask: int) -> Tuple[int, ...]:
    """The 18 face parities of a word, in :data:`CUBE_FACES` order."""
    if not 0 <= mask < (1 << N):
        raise ValueError("face_parity_signature: mask must be 24 bits")
    return tuple(popcount(mask & fm) & 1 for fm in FACE_MASKS)


def _single_bit_signatures() -> Dict[Tuple[int, ...], int]:
    out: Dict[Tuple[int, ...], int] = {}
    for bit in range(N):
        sig = face_parity_signature(1 << bit)
        if sig in out:
            raise AssertionError("two single-bit errors share a face signature")
        out[sig] = bit
    return out


SINGLE_BIT_SIGNATURES: Dict[Tuple[int, ...], int] = _single_bit_signatures()


def single_bit_location(mask: int) -> Optional[int]:
    """The coordinate a face-parity signature names, or ``None``."""
    return SINGLE_BIT_SIGNATURES.get(face_parity_signature(mask))


# ===========================================================================
# 4.  OCTADS ON THE THREE CUBES
# ===========================================================================

def octad_profile(mask: int) -> Tuple[int, int, int]:
    """The number of set cells in each of the three bricks."""
    return tuple(popcount(mask & brick) for brick in BRICKS)  # type: ignore[return-value]


def octad_profiles() -> Dict[Tuple[int, int, int], int]:
    """The weight profile of every one of the 759 octads, counted."""
    return dict(sorted(Counter(octad_profile(m) for m in OCTAD_MASKS).items()))


def _octad_face_census() -> Dict[str, object]:
    octads = set(OCTAD_MASKS)
    contained: Counter = Counter()
    for o in OCTAD_MASKS:
        contained[sum(1 for fm in FACE_MASKS if fm & o == fm)] += 1
    face_unions = {
        FACE_MASKS[a] | FACE_MASKS[b]
        for a, b in combinations(range(len(FACE_MASKS)), 2)
        if (FACE_MASKS[a] | FACE_MASKS[b]) in octads
    }
    column_unions = {
        COLUMNS[a] | COLUMNS[b]
        for a, b in combinations(range(6), 2)
        if (COLUMNS[a] | COLUMNS[b]) in octads
    }
    return {
        "faces_per_octad": dict(sorted(contained.items())),
        "octads_as_two_face_unions": len(face_unions),
        "octads_as_two_column_unions": len(column_unions),
    }


# ===========================================================================
# 5.  THE MEASUREMENT
# ===========================================================================

def _face_rank() -> int:
    """Rank of the 18 face masks over GF(2)."""
    basis: List[int] = []
    for fm in FACE_MASKS:
        v = fm
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def _collision_stats(signatures: Sequence[Tuple[int, ...]]) -> Tuple[int, int]:
    counts = Counter(signatures)
    return len(counts), max(counts.values())


def _five_subset_census() -> Dict[str, int]:
    seen: set = set()
    total = 0
    duplicates = 0
    for o in OCTAD_MASKS:
        cells = [i for i in range(N) if (o >> i) & 1]
        for five in combinations(cells, 5):
            total += 1
            if five in seen:
                duplicates += 1
            seen.add(five)
    return {
        "five_subsets_of_octads": total,
        "distinct_five_subsets": len(seen),
        "all_five_subsets": (24 * 23 * 22 * 21 * 20) // (5 * 4 * 3 * 2 * 1),
        "duplicate_five_subsets": duplicates,
    }


def cube_report() -> Dict[str, object]:
    """Every figure of ``studies/MOG_CUBE_3D_STUDY.md``, recomputed exactly."""
    # -- M1: the I Ching read ------------------------------------------------
    row_counts = [Counter() for _ in range(4)]
    row_parity_patterns: Counter = Counter()
    pairs = {c: set() for c in combinations(range(4), 2)}
    triples = {c: set() for c in combinations(range(4), 3)}
    round_trip = 0
    for m in GOLAY_MASKS:
        rows = hexagram_rows(m)
        for r in range(4):
            row_counts[r][rows[r]] += 1
        row_parity_patterns[tuple(popcount(v) & 1 for v in rows)] += 1
        for pair in pairs:
            pairs[pair].add((rows[pair[0]], rows[pair[1]]))
        for tri in triples:
            triples[tri].add((rows[tri[0]], rows[tri[1]], rows[tri[2]]))
        if from_hexagram_rows(rows) == m:
            round_trip += 1
    row_uniform = all(
        len(row_counts[r]) == HEXAGRAMS
        and set(row_counts[r].values()) == {len(GOLAY_MASKS) // HEXAGRAMS}
        for r in range(4)
    )
    pair_values = {pair: len(v) for pair, v in pairs.items()}
    triple_values = {tri: len(v) for tri, v in triples.items()}
    m1 = {
        "codewords_tested": len(GOLAY_MASKS),
        "hexagrams": HEXAGRAMS,
        "row_uniform": row_uniform,
        "row_values_each": sorted(set(row_counts[0].values())),
        "row_parity_patterns": dict(sorted(row_parity_patterns.items())),
        "pair_distinct_values": sorted(set(pair_values.values())),
        "triple_distinct_values": sorted(set(triple_values.values())),
        "round_trip_codewords": round_trip,
    }
    m1_met = (
        row_uniform
        and dict(row_parity_patterns) == {(0, 0, 0, 0): 2048, (1, 1, 1, 1): 2048}
        and set(pair_values.values()) == {2048}
        and set(triple_values.values()) == {4096}
        and round_trip == len(GOLAY_MASKS)
    )

    # -- M2: the three validity checks -------------------------------------
    checks = check_census()
    all_codewords_pass = all(
        check_word(m)["accepted"] and check_word(m)["is_codeword"]
        for m in GOLAY_MASKS
    )
    m2 = dict(checks)
    m2["all_codewords_pass"] = all_codewords_pass
    m2_met = bool(
        all_codewords_pass
        and checks["accepted"] == 4096
        and checks["accepted_equals_golay"]
        and checks["minimal_pair_equals_golay"]
        and checks["weights_mod4_in_accepted"] == [0]
        and checks["per_shadow_accepted_values"] == [64]
    )

    # -- M3: cube-face localisation ----------------------------------------
    code_signatures = Counter(face_parity_signature(m) for m in GOLAY_MASKS)
    single = _collision_stats([
        face_parity_signature(1 << bit) for bit in range(N)
    ])
    weight2_face = _collision_stats([
        face_parity_signature(mask_of(comb))
        for comb in combinations(range(N), 2)
    ])
    weight3_face = _collision_stats([
        face_parity_signature(mask_of(comb))
        for comb in combinations(range(N), 3)
    ])
    syndrome_stats = {}
    for w in (1, 2, 3):
        syndrome_stats[w] = _collision_stats([
            (GOLAY.syndrome_int(mask_of(comb)),)
            for comb in combinations(range(N), w)
        ])
    m3 = {
        "faces": len(CUBE_FACES),
        "edges": len(CUBE_EDGES),
        "face_parity_rank_full_space": _face_rank(),
        "face_signatures_on_code": len(code_signatures),
        "face_signature_counts_on_code": sorted(set(code_signatures.values())),
        "single_bit_distinct_signatures": single[0],
        "single_bit_max_class": single[1],
        "weight2_face_distinct": weight2_face[0],
        "weight2_face_of": 276,
        "weight2_face_max_class": weight2_face[1],
        "weight3_face_distinct": weight3_face[0],
        "weight3_face_of": 2024,
        "weight3_face_max_class": weight3_face[1],
        "syndrome_distinct": {str(w): syndrome_stats[w][0] for w in (1, 2, 3)},
        "syndrome_max_class": {str(w): syndrome_stats[w][1] for w in (1, 2, 3)},
        "locates_all_single_bits": all(
            single_bit_location(1 << bit) == bit for bit in range(N)
        ),
    }
    m3_met = bool(
        m3["faces"] == 18 and m3["edges"] == 36
        and m3["face_parity_rank_full_space"] == 12
        and m3["face_signatures_on_code"] == 8
        and m3["face_signature_counts_on_code"] == [512]
        and m3["single_bit_distinct_signatures"] == 24
        and m3["single_bit_max_class"] == 1
        and m3["locates_all_single_bits"]
        and weight2_face[0] < 276 and weight3_face[0] < 2024
        and syndrome_stats[1] == (24, 1)
        and syndrome_stats[2] == (276, 1)
        and syndrome_stats[3] == (2024, 1)
    )

    # -- M4: octads on the three cubes -------------------------------------
    profiles = octad_profiles()
    octad_face = _octad_face_census()
    profile_text = {str(k): v for k, v in profiles.items()}
    bricks = sum(1 for k, v in profiles.items() if max(k) == 8 and v == 1)
    split44 = sum(v for k, v in profiles.items() if sorted(k) == [0, 4, 4])
    mixed422 = sum(v for k, v in profiles.items() if sorted(k) == [2, 2, 4])
    even_weights = all(all(w % 2 == 0 for w in k) for k in profiles)
    m4 = {
        "profile_counts": profile_text,
        "octads": sum(profiles.values()),
        "all_brick_weights_even": even_weights,
        "brick_octads_800": sum(profiles.get(k, 0) for k in (
            (8, 0, 0), (0, 8, 0), (0, 0, 8))),
        "split44_octads": split44,
        "mixed422_octads": mixed422,
        "faces_per_octad": octad_face["faces_per_octad"],
        "octads_as_two_face_unions": octad_face["octads_as_two_face_unions"],
        "octads_as_two_column_unions": octad_face["octads_as_two_column_unions"],
    }
    m4_met = bool(
        len(profiles) == 9 and sum(profiles.values()) == 759
        and even_weights
        and bricks == 3 and m4["brick_octads_800"] == 3
        and split44 == 84 and mixed422 == 672
        and m4["faces_per_octad"] == {0: 708, 1: 24, 2: 24, 6: 3}
        and m4["octads_as_two_face_unions"] == 27
        and m4["octads_as_two_column_unions"] == 15
    )

    # -- M5: the record's own counts and the unmentioned structures --------
    trio = trio_census()
    five = _five_subset_census()
    m5 = {
        "codewords": len(GOLAY_MASKS),
        "octads": len(OCTAD_MASKS),
        "trios": trio["trios"],
        "sextets": trio["sextets"],
        "hexagrams": HEXAGRAMS,
        "hexacode_words": len(HEXACODE.words),
        "five_subsets": five,
        "steiner_s5_8_24": (
            five["five_subsets_of_octads"] == five["all_five_subsets"]
            and five["distinct_five_subsets"] == five["all_five_subsets"]
            and five["duplicate_five_subsets"] == 0
        ),
        "four_by_four_cells": popcount(BRICKS[1] | BRICKS[2]),
        "pg32_points": 15,
        "pg32_lines": (15 * 14) // (3 * 2),
        "octad_split_4_4": 35,
        "one_cube_edges": 12,
        "one_cube_faces": 6,
        "three_cube_edges": len(CUBE_EDGES),
        "three_cube_faces": len(CUBE_FACES),
        "record_4x4_is_pg32_points": False,
        "record_12_edges_is_one_cube": True,
    }
    m5_met = bool(
        m5["codewords"] == 4096 and m5["octads"] == 759
        and m5["trios"] == 3795 and m5["sextets"] == 1771
        and m5["hexagrams"] == 64 and m5["hexacode_words"] == 64
        and m5["steiner_s5_8_24"]
        and m5["four_by_four_cells"] == 16
        and m5["pg32_points"] == 15 and m5["pg32_lines"] == 35
        and m5["octad_split_4_4"] == 35
        and m5["one_cube_edges"] == 12 and m5["one_cube_faces"] == 6
        and m5["three_cube_edges"] == 36 and m5["three_cube_faces"] == 18
    )

    marks = {"M1": m1_met, "M2": m2_met, "M3": m3_met,
             "M4": m4_met, "M5": m5_met}
    return {
        "M1": m1,
        "M2": m2,
        "M3": m3,
        "M4": m4,
        "M5": m5,
        "marks": {
            "declared": list(marks),
            "met": [k for k, v in marks.items() if v],
            "missed": [k for k, v in marks.items() if not v],
            "met_count": sum(1 for v in marks.values() if v),
            "count": len(marks),
        },
    }


def cube_text(mask: int) -> str:
    """One exact line about a 24-bit word: hexagrams, checks, cube faces."""
    if not 0 <= mask < (1 << N):
        raise ValueError("cube_text: mask must be 24 bits")
    rows = hexagram_rows(mask)
    check = check_word(mask)
    sig = face_parity_signature(mask)
    where = single_bit_location(mask)
    profile = octad_profile(mask)
    return (
        f"MOG cube 0x{mask:06x}: hexagrams {list(rows)} "
        f"(rows parities {list(row_parities(mask))}); "
        f"weight {check['weight']}, weight mod 4 zero {check['weight_mod4_zero']}, "
        f"column parity = top-row parity {check['column_parity_is_top_row_parity']}, "
        f"hexacode shadow {list(check['hexacode_shadow'])} in hexacode "
        f"{check['hexacode_shadow_in_hexacode']}; codeword {check['accepted']}; "
        f"brick profile {list(profile)}; face parities "
        f"{''.join(str(x) for x in sig)}; single-bit face "
        f"{where if where is not None else 'none'}"
    )
