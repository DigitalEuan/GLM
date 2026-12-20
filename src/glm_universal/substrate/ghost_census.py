"""``glm_universal.substrate.ghost_census`` -- the NOISE=0 census on the MOG.

*Created 9 December 2026 (the ``catenary_hodge_package`` round, marks I3 and
I4 of ``studies/CATENARY_HODGE_PACKAGE_STUDY.md``).*

*Last altered 9 December 2026 (the `hidden_memory` round): the control's stream
is exact 64-bit integer arithmetic instead of `random`, and the octad tail is a
rigorous rational upper bound instead of a `Decimal` evaluation.  Both
libraries are on D7's inexact list, and the inventory that enforces D7 refused
this module while they were imported.*

The supplied item counts its ghost states under the *identity* MOG labelling,
where 128 of the 4,096 codewords satisfy NOISE=0, and reads 262,144 / 128 /
262,016.  Its expectation for the "full alignment" -- 4,096 codewords and
258,048 ghosts -- does not reproduce: this module counts them under the tree's
own alignment (:data:`glm_universal.substrate.mog.ALIGNED_BITS`) and reads
262,144 / 2,048 / 260,096, and 2,048 is the **largest** any frame of six
4-bit columns can give (see :func:`column_parity_census`).

**NOISE=0 is a condition on the six MOG columns.**  A vector satisfies it when
each column has weight 0, 2 or 4 -- that is, when each column has even parity,
which allows 8 of its 16 values.  So the set has 8^6 = 262,144 elements
whatever the code is, and the count is arithmetic.  What is *not* arithmetic
is which vectors are codewords: that is decided by the alignment (128 under
the identity, 2,048 under the tree's own), and so is the octad occupancy.

**Why 4,096 is impossible.**  A codeword has an even weight in column ``C``
exactly when ``parity(c & C) = 0``, a linear functional that vanishes on the
whole code only if the indicator of ``C`` is itself a codeword (the code is
self-dual).  Each ``C`` has 4 cells, and the code has no word of weight 4, so
no column functional vanishes on the whole code, and the codewords aligned in
all six columns are an intersection of index-2 subgroups of a 4,096-word
code: at most 2,048.  The tree's alignment reaches 2,048, the maximum.

The structure is read against the controls the study declares (its §4): the
same count on the identity labelling, and a deterministic random vector set
with the ghosts' own weight profile.

No float touches a figure that is reported: the mean distances are
:class:`~fractions.Fraction` and the chi-square is exact.

*Last altered 13 December 2026 (Phase 246): the marks, declared before the
census is read and printed by `tool ghost-census` -- the line that reaches the
module.*

*Last altered 20 December 2026 (Phase 405: `hodge_audit`, the exact audit of
the Hodge folder's finite claims on the tree's own Golay code -- the
intersection ring, octad pairs, balanced column pattern, covering radius,
alignment convention, ladder and truncation controls, and codeword energy.*
"""
from __future__ import annotations

import itertools
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Optional, Sequence, Tuple

from .mog import (ALIGNED_BITS, COLUMNS as MOG_COLUMNS, GOLAY, GOLAY_MASKS,
                  GOLAY_SET, OCTAD_MASKS, popcount)

__all__ = [
    "TREE", "IDENTITY", "DIMENSION", "NOISE_ZERO", "CODEWORDS", "OCTADS",
    "noise_zero_masks", "column_patterns", "column_parity_census", "census",
    "report", "chi_square_p_value", "MAX_ALIGNED_CODEWORDS",
    "MARKS", "marks", "marks_report", "hodge_audit",
]

N = 24
COLUMNS = 6
ROWS = 4
DIMENSION = 2 ** N
#: ``8 ** 6``: the size of the NOISE=0 set (each column even).
NOISE_ZERO = 8 ** COLUMNS
CODEWORDS = 4096
OCTADS = 759
#: The most codewords any frame of six 4-bit columns can align
#: (:func:`column_parity_census`): half the code at best, since no column
#: functional vanishes on it.
MAX_ALIGNED_CODEWORDS = CODEWORDS // 2

#: The tree's own MOG alignment: cell ``6 * row + col`` holds this coordinate.
TREE: Tuple[int, ...] = tuple(ALIGNED_BITS)
#: The item's identity labelling: column ``col`` holds coordinates
#: ``col, 6 + col, ..., 18 + col``.
IDENTITY: Tuple[int, ...] = tuple(range(N))

#: The date the controls' random stream is seeded with.
SEED = 20261209

#: A 4-bit column value of even weight: weights 0, 2 and 4 are the only ones
#: NOISE=0 admits, and there are 8 such values.
EVEN_VALUES: Tuple[int, ...] = tuple(v for v in range(16) if bin(v).count("1") % 2 == 0)


def _cell(perm: Sequence[int], row: int, col: int) -> int:
    return perm[COLUMNS * row + col]


def column_patterns(perm: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    """The 8 admissible 24-bit patterns of each MOG column, in ``perm``'s frame."""
    out: List[Tuple[int, ...]] = []
    for col in range(COLUMNS):
        cells = [_cell(perm, row, col) for row in range(ROWS)]
        out.append(tuple(sum(1 << cells[row] for row in range(ROWS) if (v >> row) & 1)
                         for v in EVEN_VALUES))
    return tuple(out)


def noise_zero_masks(perm: Optional[Sequence[int]] = None) -> Tuple[int, ...]:
    """All 262,144 masks whose six MOG columns each have even weight."""
    patterns = column_patterns(tuple(perm) if perm is not None else TREE)
    masks: List[int] = [0]
    for column in patterns:
        masks = [m | p for m in masks for p in column]
    return tuple(masks)


def _syndrome_tables() -> Tuple[Tuple[int, ...], ...]:
    """The 12-bit syndrome of each 8-bit block at three offsets."""
    return tuple(tuple(GOLAY.syndrome_int(v << (8 * i)) for v in range(256))
                 for i in range(3))


def _leader_weights() -> Tuple[int, ...]:
    """The weight of the coset leader of each syndrome.

    The extended Golay code has minimum distance 8 and covering radius 4, so
    every one of the 4,096 syndromes has a unique leader of weight 0, 1, 2, 3
    or 4: the leaders are enumerated in increasing weight and the first one to
    reach a syndrome is its leader.
    """
    table = [-1] * (1 << 12)
    table[0] = 0
    for weight in (1, 2, 3, 4):
        for combo in itertools.combinations(range(N), weight):
            mask = sum(1 << i for i in combo)
            syndrome = GOLAY.syndrome_int(mask)
            if table[syndrome] < 0:
                table[syndrome] = weight
    if any(w < 0 for w in table):     # the perfect code covers every syndrome
        raise AssertionError("the coset-leader table has an empty syndrome")
    return tuple(table)


def _distance(mask: int, tables: Tuple[Tuple[int, ...], ...],
              leaders: Tuple[int, ...]) -> int:
    """The distance of a vector to the code: the weight of its coset leader."""
    syndrome = (tables[0][mask & 0xFF]
                ^ tables[1][(mask >> 8) & 0xFF]
                ^ tables[2][(mask >> 16) & 0xFF])
    return leaders[syndrome]


def column_parity_census(perm: Sequence[int]) -> Dict[str, object]:
    """What the six column parities say about the aligned codewords.

    ``parity(c & C)`` is a linear functional of the codeword ``c`` for each
    column mask ``C``; it vanishes on the whole code only when ``C`` is a
    codeword.  A column has 4 cells and the code has no word of weight 4, so
    no such functional vanishes on the code, and the two columns give the same
    functional exactly when their indicators differ by a codeword.  The
    aligned codewords are therefore an intersection of index-2 subgroups: at
    most ``2048``, and exactly that when all six parities agree on the code.
    """
    cols = [sum(1 << _cell(perm, row, col) for row in range(ROWS))
            for col in range(COLUMNS)]
    in_code = [c in GOLAY_SET for c in cols]
    pairs = all((a ^ b) in GOLAY_SET for i, a in enumerate(cols) for b in cols[i + 1:])
    return {
        "column_indicators_in_the_code": in_code,
        "one_functional_on_the_code": pairs,
        "codewords_that_can_be_aligned": MAX_ALIGNED_CODEWORDS,
        "weight_4_codewords": sum(1 for c in GOLAY_MASKS if bin(c).count("1") == 4),
    }


def _frame_octad(mask: int, perm: Sequence[int]) -> int:
    """An octad mask re-read in ``perm``'s frame: bit ``6r + c`` set when the
    coordinate in that cell belongs to the octad."""
    out = 0
    for pos, coord in enumerate(perm):
        if (mask >> coord) & 1:
            out |= 1 << pos
    return out


def _even_patterns_with_zeros(rows: int) -> int:
    """Even 4-bit column values whose bits in ``rows`` are zero.

    With ``k`` rows required zero the count is ``2 ** (3 - k)`` for ``k <= 3``
    and 1 for ``k == 4`` (all four zero); ``k`` is 0, 2 or 4 for a codeword.
    """
    return sum(1 for v in EVEN_VALUES if v & rows == 0)


def _ghost_octad_hits(perm: Sequence[int], ghost_count: int,
                      codewords_disjoint: List[int], octads: List[int]) -> Dict[str, object]:
    """How many ghosts meet each octad, and the chi-square of those counts.

    The ghosts that miss an octad are counted exactly, not sampled: a
    NOISE=0 vector misses ``O`` when every column's pattern is zero on the
    rows ``O`` uses there, and the columns are independent -- so the count is
    a product of at most 8.  The codewords missing ``O`` are enumerated.
    """
    counts: List[int] = []
    cache: Dict[int, int] = {}
    for octad in octads:
        frame = _frame_octad(octad, perm)
        nz_missing = 1
        for col in range(COLUMNS):
            rows = 0
            for row in range(ROWS):
                if (frame >> (COLUMNS * row + col)) & 1:
                    rows |= 1 << row
            nz_missing *= cache.setdefault(rows, _even_patterns_with_zeros(rows))
        counts.append(ghost_count - (nz_missing - codewords_disjoint[len(counts)]))
    total = sum(counts)
    mean = Fraction(total, len(counts))
    chi2 = sum((Fraction(h) - mean) ** 2 / mean for h in counts)
    return {"hits": counts, "total": total, "mean": str(mean),
            "min": min(counts), "max": max(counts), "chi2": str(chi2),
            "chi2_value": chi2, "dof": len(counts) - 1}


def chi_square_p_upper(chi2: Fraction, dof: int) -> Fraction:
    """A rigorous upper bound on ``P(X > chi2)``, in exact rationals.

    For an even ``dof = 2k`` the upper tail of the chi-square is exactly
    ``P(Z ≤ k-1)`` for ``Z`` Poisson with mean ``y = chi2/2``.  Chernoff's bound
    on a lower Poisson tail gives ``P(Z ≤ m) ≤ exp(-t) ≤ 1/(1+t)`` with
    ``t = (y-m)²/(2y)``, ``m = k-1``, whenever ``m < y``; otherwise the bound is
    ``1`` and nothing is claimed.  Only a bound is returned: this module never
    states a probability it cannot prove.

    This replaces a ``Decimal`` evaluation (9 December 2026).  ``decimal`` is on
    the library list D7 scans for, and the bound is both exact and a stronger
    statement than sixty digits of an estimate.
    """
    if dof % 2:
        raise ValueError("chi_square_p_upper: the closed form needs an even dof")
    k = dof // 2
    y = chi2 / 2
    m = k - 1
    if m >= y:
        return Fraction(1)
    t = (y - m) ** 2 / (2 * y)
    return Fraction(1) / (1 + t)


#: The mask of a 64-bit word, for the exact stream below.
_MASK64 = (1 << 64) - 1


def _mix(state: int) -> Tuple[int, int]:
    """One splitmix64 step on ``state``: ``(next state, output word)``.

    Exact 64-bit integer arithmetic and nothing else.  The control below needs
    a stream it can replay from a seed; ``random.Random`` would supply one, and
    importing it is a float library on the path of a recorded figure, which D7
    does not allow.  This is the same generator reduced to its arithmetic.
    """
    state = (state + 0x9E3779B97F4A7C15) & _MASK64
    z = state
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & _MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & _MASK64
    return state, z ^ (z >> 31)


class _Stream:
    """A seeded integer stream: ``below(n)`` is uniform on ``0 .. n - 1``."""

    def __init__(self, seed: int) -> None:
        self.state = seed & _MASK64

    def below(self, n: int) -> int:
        if n <= 0:
            raise ValueError("_Stream.below: n must be positive")
        limit = (1 << 64) - ((1 << 64) % n)
        while True:
            self.state, z = _mix(self.state)
            if z < limit:
                return z % n


def _random_control(weights: Sequence[int], seed: int) -> List[int]:
    """A deterministic random set with the same size and weight profile."""
    stream = _Stream(seed)
    profile = list(weights)
    for i in range(len(profile) - 1, 0, -1):
        j = stream.below(i + 1)
        profile[i], profile[j] = profile[j], profile[i]
    out: List[int] = []
    for weight in profile:
        positions = set()
        while len(positions) < weight:
            positions.add(stream.below(N))
        out.append(sum(1 << i for i in positions))
    return out


def census(perm: Optional[Sequence[int]] = None, *, seed: int = SEED,
           octads: bool = True) -> Dict[str, object]:
    """The census of one labelling: counts, distances and octad occupancy."""
    frame = tuple(perm) if perm is not None else TREE
    masks = noise_zero_masks(frame)
    codewords = [m for m in masks if m in GOLAY_SET]
    ghosts = [m for m in masks if m not in GOLAY_SET]
    leaders = _leader_weights()
    tables = _syndrome_tables()
    ghost_distances = [_distance(m, tables, leaders) for m in ghosts]
    ghost_weights = [bin(m).count("1") for m in ghosts]
    control = _random_control(ghost_weights, seed)
    control_distances = [_distance(m, tables, leaders) for m in control]
    ghost_mean = Fraction(sum(ghost_distances), len(ghost_distances))
    control_mean = Fraction(sum(control_distances), len(control_distances))
    out: Dict[str, object] = {
        "labelling": "tree MOG (ALIGNED_BITS)" if frame == TREE else "identity",
        "noise_zero": len(masks),
        "eight_to_the_sixth": 8 ** COLUMNS,
        "count_is_eight_to_the_sixth": len(masks) == 8 ** COLUMNS,
        "codewords": len(codewords),
        "ghosts": len(ghosts),
        "ghosts_are_the_complement": len(codewords) + len(ghosts) == len(masks),
        "ghost_weights": {int(w): int(c) for w, c in sorted(Counter(ghost_weights).items())},
        "ghost_distance": {
            "mean": str(ghost_mean),
            "distribution": {int(d): int(c) for d, c in
                             sorted(Counter(ghost_distances).items())},
            "minimum": min(ghost_distances) if ghost_distances else None,
            "every_distance_even": all(d % 2 == 0 for d in ghost_distances),
            "no_ghost_is_a_codeword": 0 not in ghost_distances,
        },
        "random_control": {
            "mean": str(control_mean),
            "size": len(control),
            "seed": seed,
            "distance_lower_than_random": ghost_mean < control_mean,
        },
    }
    if octads:
        octad_masks = list(OCTAD_MASKS)
        disjoint = [sum(1 for c in GOLAY_MASKS if c & o == 0) for o in octad_masks]
        hits = _ghost_octad_hits(frame, len(ghosts), disjoint, octad_masks)
        chi2 = hits.pop("chi2_value")
        upper = chi_square_p_upper(chi2, int(hits["dof"]))
        hits.update({"octads": len(octad_masks), "p_upper": str(upper),
                     "non_uniform_at_1pc": upper < Fraction(1, 100)})
        out["octads"] = hits
    return out


def report() -> Dict[str, object]:
    """The census under both labellings, and the two marks' readings."""
    tree = census(TREE)
    identity = census(IDENTITY)
    return {"tree": tree, "identity": identity,
            "column_parities": {"tree": column_parity_census(TREE),
                                "identity": column_parity_census(IDENTITY)},
            "i3": {"noise_zero": tree["noise_zero"], "codewords": tree["codewords"],
                   "ghosts": tree["ghosts"],
                   "is_8_to_the_6": bool(tree["count_is_eight_to_the_sixth"]),
                   "aligned_codewords": tree["codewords"],
                   "most_possible": MAX_ALIGNED_CODEWORDS},
            "i4": {"distance_lower_than_random":
                   bool(tree["random_control"]["distance_lower_than_random"]),
                   "octads_non_uniform_at_1pc":
                   bool(tree["octads"]["non_uniform_at_1pc"])}}


# ---------------------------------------------------------------------------
# the marks
# ---------------------------------------------------------------------------

#: The marks this line declares before it reads the census (D13).  Three are the
#: study's (``CATENARY_HODGE_PACKAGE_STUDY`` §3 and §9), split where the study
#: split them: a missed mark is the result, not a fault of the line.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("I3a", "the NOISE=0 set holds 262,144 = 8^6 vectors under both labellings"),
    ("I3b", "4,096 of those vectors are codewords, so 258,048 are ghosts"),
    ("I4a", "the ghosts' mean distance to the code is lower than the random control's"),
    ("I4b", "the ghosts' octad occupancy is not uniform at the 1 % level"),
)


def marks(state: Optional[Dict[str, object]] = None) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, the declared statement, held)`` for each mark, read on a census."""
    read: Dict[str, object] = state if state is not None else report()
    tree = read["tree"]
    identity = read["identity"]
    octads = tree.get("octads") or {}
    held = {
        "I3a": (bool(tree["count_is_eight_to_the_sixth"])
                and int(tree["noise_zero"]) == NOISE_ZERO
                and int(identity["noise_zero"]) == NOISE_ZERO),
        "I3b": (int(tree["codewords"]) == CODEWORDS
                and int(tree["ghosts"]) == NOISE_ZERO - CODEWORDS),
        "I4a": bool(tree["random_control"]["distance_lower_than_random"]),
        "I4b": bool(octads.get("non_uniform_at_1pc")),
    }
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report(state: Optional[Dict[str, object]] = None) -> Dict[str, object]:
    """The marks, counted: how many hold, and which ones miss."""
    got = marks(state)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}


# ---------------------------------------------------------------------------
# the Hodge folder's finite claims, audited exactly (Phase 405)
# ---------------------------------------------------------------------------

def _ordered_and_closure(words: Sequence[int]) -> Tuple[int, int]:
    """Ordered pairs whose bitwise AND stays in ``words``, and the pair count."""
    wordset = set(words)
    hit = sum(1 for a in words for b in words if (a & b) in wordset)
    return hit, len(words) ** 2


def _projected(masks: Sequence[int], coords: Sequence[int]) -> set:
    """The image of ``masks`` under the coordinate projection ``coords``."""
    image = set()
    for mask in masks:
        value = 0
        for i, coord in enumerate(coords):
            if (mask >> coord) & 1:
                value |= 1 << i
        image.add(value)
    return image


def _projection_closure(masks: Sequence[int], coords: Sequence[int]) -> Dict[str, object]:
    """The image size and AND closure of one coordinate projection."""
    image = _projected(masks, coords)
    if len(image) == (1 << len(coords)):
        total = len(image) ** 2
        hit = total
    else:
        hit, total = _ordered_and_closure(tuple(image))
    return {"coords": list(coords), "images": len(image),
            "and_in_code": hit, "and_total": total,
            "rate": str(Fraction(hit, total))}


def _extended_hamming_8() -> Tuple[int, ...]:
    """The standard [8,4,4] extended Hamming code as 8-bit masks.

    Generator ``[I4 | A]`` with ``A = J - I``; the code has 16 words of
    weights 0, 4 (14 words) and 8.  Its AND closure rate depends on the
    coordinate frame, so the frame is declared here.
    """
    rows = (
        (1 << 0) | (1 << 5) | (1 << 6) | (1 << 7),
        (1 << 1) | (1 << 4) | (1 << 6) | (1 << 7),
        (1 << 2) | (1 << 4) | (1 << 5) | (1 << 7),
        (1 << 3) | (1 << 4) | (1 << 5) | (1 << 6),
    )
    words = {0}
    for row in rows:
        words |= {word ^ row for word in tuple(words)}
    return tuple(sorted(words))


@lru_cache(maxsize=1)
def _hodge_facts() -> Dict[str, object]:
    """The exact finite audit of the tree's own Golay code (Phase 405)."""
    codewords = tuple(GOLAY_MASKS)
    weights = {mask: popcount(mask) for mask in codewords}

    # Ring: XOR closure, AND closure and the minimum mass defect in one pass.
    and_in_code = 0
    xor_closed = True
    min_defect_distinct_nonzero = 25
    for a in codewords:
        wa = weights[a]
        for b in codewords:
            intersection = a & b
            if intersection in GOLAY_SET:
                and_in_code += 1
            if (a ^ b) not in GOLAY_SET:
                xor_closed = False
            if a and b and a != b:
                defect = wa + weights[b] - popcount(intersection)
                if defect < min_defect_distinct_nonzero:
                    min_defect_distinct_nonzero = defect
    and_total = len(codewords) ** 2

    # Distinct octad pairs: intersections, AND in code, mass defect.
    octads = tuple(OCTAD_MASKS)
    octad_intersections: Counter = Counter()
    octad_defects: Counter = Counter()
    octad_and_in_code = 0
    for i, a in enumerate(octads):
        for b in octads[i + 1:]:
            intersection = a & b
            size = popcount(intersection)
            octad_intersections[size] += 1
            octad_defects[8 + 8 - size] += 1
            if intersection in GOLAY_SET:
                octad_and_in_code += 1
    octad_pairs = len(octads) * (len(octads) - 1) // 2

    # Balanced column pattern (2,2,2,2,2,2) on the tree's MOG columns.
    balanced_total = 6 ** 6
    balanced_codewords = sum(
        1 for mask in codewords
        if all(popcount(mask & col) == 2 for col in MOG_COLUMNS))

    # DHC alignment: the six column parities of every codeword.
    parity_counts = Counter(
        "".join(str(popcount(mask & col) % 2) for col in MOG_COLUMNS)
        for mask in codewords)
    plain_aligned = int(parity_counts.get("000000", 0))
    all_odd = int(parity_counts.get("111111", 0))
    normalized = plain_aligned + all_odd

    # Covering radius through the 4,096 coset leaders.
    leaders = _leader_weights()
    leader_counts = Counter(leaders)
    vector_distances = {weight: count * 4096
                        for weight, count in sorted(leader_counts.items())}
    radius = max(leader_counts)
    mean_distance = Fraction(sum(w * c for w, c in leader_counts.items()),
                             sum(leader_counts.values()))

    # Ladder: [4,2,2], standard [8,4,4], the Golay code and truncations.
    code4 = (0, 3, 12, 15)
    code8 = _extended_hamming_8()
    and4 = _ordered_and_closure(code4)
    and8 = _ordered_and_closure(code8)
    prefix12 = _projection_closure(codewords, tuple(range(12)))
    dependent12 = _projection_closure(codewords, tuple(range(11)) + (13,))
    prefix14 = _projection_closure(codewords, tuple(range(14)))

    # E = MC^2: under the paper's own definition, codeword energy is 0.
    zero_energy_codewords = sum(
        1 for mask in codewords if GOLAY.syndrome_int(mask) == 0)

    return {
        "codewords": len(codewords),
        "ring": {
            "xor_closed": xor_closed,
            "and_in_code": and_in_code,
            "and_total": and_total,
            "and_rate": str(Fraction(and_in_code, and_total)),
            "min_defect_distinct_nonzero": min_defect_distinct_nonzero,
            "min_defect_with_zero_or_equal": min(
                weights[mask] for mask in codewords if mask),
            "octad_pairs": octad_pairs,
            "octad_intersections": dict(sorted(octad_intersections.items())),
            "octad_and_in_code": octad_and_in_code,
            "octad_and_rate": str(Fraction(octad_and_in_code, octad_pairs)),
            "octad_mass_defect": dict(sorted(octad_defects.items())),
        },
        "balanced": {
            "total": balanced_total,
            "codewords": balanced_codewords,
            "non_codewords": balanced_total - balanced_codewords,
            "only_codewords": balanced_codewords == balanced_total,
        },
        "covering": {
            "leader_weights": dict(sorted(leader_counts.items())),
            "vector_distances": vector_distances,
            "radius": radius,
            "mean": str(mean_distance),
        },
        "dhc": {
            "parity_patterns": dict(sorted(parity_counts.items())),
            "plain_aligned": plain_aligned,
            "all_odd": all_odd,
            "top_row_flip_normalized": normalized,
            "most_any_frame": MAX_ALIGNED_CODEWORDS,
        },
        "ladder": {
            "4_2_2": {"words": len(code4), "and_in_code": and4[0],
                     "and_total": and4[1],
                     "rate": str(Fraction(and4[0], and4[1]))},
            "8_4_4": {"words": len(code8), "and_in_code": and8[0],
                     "and_total": and8[1],
                     "rate": str(Fraction(and8[0], and8[1]))},
            "24_12_8": {"words": len(codewords), "and_in_code": and_in_code,
                       "and_total": and_total,
                       "rate": str(Fraction(and_in_code, and_total))},
            "truncation_12_info": prefix12,
            "truncation_12_dependent": dependent12,
            "truncation_14": prefix14,
        },
        "emc2": {
            "zero_energy_codewords": zero_energy_codewords,
            "nonzero_codewords_zero_energy": sum(
                1 for mask in codewords
                if mask and GOLAY.syndrome_int(mask) == 0),
        },
    }


def hodge_audit() -> Dict[str, object]:
    """The Hodge folder's exact finite audit, marks M1-M6 first.

    The marks are declared in ``studies/CATENARY_HODGE_STUDY.md`` (H2-H7).
    No float enters a reported figure.
    """
    facts = _hodge_facts()
    ring = facts["ring"]
    balanced = facts["balanced"]
    covering = facts["covering"]
    dhc = facts["dhc"]
    ladder = facts["ladder"]
    emc2 = facts["emc2"]
    met = {
        "M1": (bool(ring["xor_closed"])
               and ring["and_in_code"] == 115648
               and ring["and_total"] == 16777216
               and ring["octad_pairs"] == 287661
               and ring["octad_intersections"] == {0: 11385, 2: 170016, 4: 106260}
               and ring["octad_and_in_code"] == 11385
               and ring["octad_mass_defect"] == {12: 106260, 14: 170016, 16: 11385}
               and ring["min_defect_distinct_nonzero"] == 12
               and ring["min_defect_with_zero_or_equal"] == 8),
        "M2": (balanced["total"] == 46656 and balanced["codewords"] == 576
               and balanced["non_codewords"] == 46080
               and not balanced["only_codewords"]),
        "M3": (covering["radius"] == 4
               and covering["mean"] == "3433/1024"
               and covering["leader_weights"] == {0: 1, 1: 24, 2: 276,
                                                  3: 2024, 4: 1771}
               and covering["vector_distances"] == {
                   0: 4096, 1: 98304, 2: 1130496,
                   3: 8290304, 4: 7254016}),
        "M4": (dhc["parity_patterns"] == {"000000": 2048, "111111": 2048}
               and dhc["plain_aligned"] == 2048
               and dhc["top_row_flip_normalized"] == 4096),
        "M5": (ladder["4_2_2"]["and_in_code"] == 16
               and ladder["4_2_2"]["and_total"] == 16
               and ladder["8_4_4"]["and_in_code"] == 88
               and ladder["8_4_4"]["and_total"] == 256
               and ladder["24_12_8"]["and_in_code"] == 115648
               and ladder["24_12_8"]["and_total"] == 16777216
               and ladder["truncation_12_info"]["rate"] == "1"
               and ladder["truncation_12_dependent"]["rate"] == "65/128"
               and ladder["truncation_14"]["rate"] == "1057/4096"),
        "M6": (emc2["zero_energy_codewords"] == 4096
               and emc2["nonzero_codewords_zero_energy"] == 4095),
    }
    missed = [name for name, held in met.items() if not held]
    return dict(facts, marks={
        "declared": list(met), "met": [k for k in met if met[k]],
        "missed": missed, "met_count": len(met) - len(missed),
        "count": len(met),
    })


if __name__ == "__main__":
    import json
    print(json.dumps(report(), indent=2))
