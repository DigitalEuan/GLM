"""The item's 24-bit class map, read on the machine's own Leech basis.

The ``docs/`` folder of the supplied ``cent_compiler_v12`` package carries
``LEECH_ISOMORPHISM.md``: the map ``phi: Lambda/2Lambda -> F_2^24`` that sends a
lattice vector to its coordinates in a row-HNF basis, reduced mod 2, with
composition by XOR.  The note's own figures come from this repository: 80,361
moves decoded from the 442-file Lean corpus, 63,257 distinct class words, F2
rank 24.

**The machine already holds this map, and more.**  ``substrate.leech2`` defines
``class_of`` (coordinates in its own ``LEECH_BASIS``, reduced mod 2),
``representative``, ``N_CLASSES = 1 << 24``, the F2 quadratic form ``q_form``,
its polar form ``b_form`` and the Witt decomposition of the space.  So this
module defines nothing new (D21): each function here delegates to ``leech2``,
and the round's work is the audit the item's note states but does not tie to
this tree's own definition.

The item's boundary is where it stops: its note says the map is a group
isomorphism and *not* an isometry of quadratic spaces, and that the ``q``-form
is not transplanted.  The machine's map does carry ``q``, and X4 measures it.

**The item's corpus figures were reproduced in Phase 260**, on the machine's
own basis, from the study's own library data: ``leechlean/data/codebook.json``
(the 39,992 addresses in the ``x sqrt(8)`` integer model) and
``leechlean/data/library_core.npz`` (29,422 parts, 80,375 directed joinings).
The 80,375 edges give 80,361 distinct move vectors (14 repeated), every one in
``Lambda``; the machine's ``class_of`` gives 63,257 distinct class words of
rank 24, and exactly one distinct zero-class move, the zero vector, which
occurs 15 times.  The item's four figures are 80,361, 63,257, 24 and 1.  The
reproduction is recorded in ``studies/CENT_WHEELS_STUDY.md`` §7 with the exact
script; it reads a NumPy archive, so it is not part of this package's test
path, and ``CORPUS_RUN`` stays ``False`` for the *item's own exported corpus*,
which is a 19.9 MB derived artifact that neither repository holds.

Created 13 December 2026 (Phase 259, D23: the folder `docs/` of
`cent_compiler_v12` read by the system its documents name).
"""

from typing import Dict, List, Optional

from ..substrate import leech2
from ..substrate.leech2 import DIM, LEECH_BASIS, N_CLASSES

__all__ = [
    "class_bits", "combine", "representative", "doubled", "in_kernel",
    "word_count", "ITEM_MOVES", "ITEM_CLASSES", "CORPUS_RUN", "check",
]

#: The item's own figures (``docs/LEECH_ISOMORPHISM.md``): the corpus, its
#: distinct class words and the rank.  Recorded, not reproduced here.
ITEM_MOVES = 80_361
ITEM_CLASSES = 63_257
ITEM_RANK = 24

#: Whether the item's *exported* corpus (the 19.9 MB derived artifact) is read
#: here.  It is not: only the study's own library archive is, in Phase 260.
CORPUS_RUN = False

#: The item's zero-class count: one distinct move (the zero vector), which
#: occurs 15 times among the 80,375 edges.
ITEM_ZERO_CLASS = 1
ITEM_ZERO_OCCURRENCES = 15
ITEM_EDGES = 80_375


def class_bits(x) -> int:
    """The 24-bit class word of a lattice point: ``leech2.class_of``."""
    return leech2.class_of(x)


def combine(left: int, right: int) -> int:
    """Compose two class words: coordinate-wise XOR, as the note says."""
    return int(left) ^ int(right)


def representative(word: int) -> tuple:
    """The lattice point with 0/1 coordinates for ``word``: ``leech2``'s own."""
    return leech2.representative(word)


def doubled(x) -> tuple:
    """``2x``, which is in ``2 Lambda`` whenever ``x`` is in ``Lambda``."""
    return tuple(2 * v for v in x)


def in_kernel(x) -> bool:
    """Whether the point falls in ``2 Lambda`` -- that is, has class word 0."""
    return leech2.class_of(x) == 0


def word_count() -> int:
    """The number of class words: ``2^24``, the tree's own ``N_CLASSES``."""
    return N_CLASSES


def _f2_rank(words: List[int]) -> int:
    """The rank of a set of 24-bit words over F2, by elimination."""
    pivots: Dict[int, int] = {}
    for word in words:
        while word:
            high = word.bit_length() - 1
            if high in pivots:
                word ^= pivots[high]
            else:
                pivots[high] = word
                break
    return len(pivots)


def audit_library(codebook_path: str, library_path: str) -> Dict[str, object]:
    """Reproduce the item's corpus figures from the study's own library archive.

    ``codebook_path`` is the study's ``codebook.json`` (part -> address) and
    ``library_path`` its ``library_core.npz`` (parts, and the directed joinings
    ``edge_u``/``edge_v``).  Each joining gives a move vector; its class word is
    ``leech2.class_of``, on this machine's basis.

    The archive is a NumPy ``.npz``, so the read needs NumPy.  It is imported
    here, lazily, and the function returns ``available: False`` with the reason
    instead of raising or guessing -- the package itself does not depend on it.
    """
    try:
        import numpy as np  # noqa: PLC0415 -- optional, for the item's archive
    except ImportError:
        return {"available": False,
                "reason": "NumPy is not installed here, and the study's "
                          "library is a NumPy .npz archive"}
    try:
        import json
        with open(codebook_path, encoding="utf-8") as handle:
            addresses = {part: tuple(value["address"])
                         for part, value in json.load(handle)["parts"].items()}
        lib = np.load(library_path, allow_pickle=True)
    except (OSError, KeyError, ValueError) as exc:
        return {"available": False, "reason": f"cannot read the study's "
                                                f"library: {exc}"}
    parts = [str(part) for part in lib["parts"]]
    moves = set()
    for left, right in zip(lib["edge_u"], lib["edge_v"]):
        a, b = addresses[parts[left]], addresses[parts[right]]
        moves.add(tuple(q - r for q, r in zip(b, a)))
    words = {leech2.class_of(move) for move in moves}
    return {
        "available": True,
        "edges": len(lib["edge_u"]),
        "moves": len(moves),
        "class_words": len(words),
        "rank": _f2_rank(list(words)),
        "zero_class": sum(1 for word in words if word == 0),
        "matches": (len(moves), len(words), _f2_rank(list(words)),
                    sum(1 for word in words if word == 0))
                   == (ITEM_MOVES, ITEM_CLASSES, ITEM_RANK, ITEM_ZERO_CLASS),
    }


def check() -> Dict[str, object]:
    """The four marks, measured on the machine's own basis."""
    unit = [leech2.class_of(row) for row in LEECH_BASIS]
    rank = _f2_rank(unit)

    # X2: composition, and that the map is well defined on the quotient.
    composed = 0
    composition_misses = 0
    for i in range(DIM):
        left = LEECH_BASIS[i]
        for j in range(DIM):
            right = LEECH_BASIS[j]
            total = tuple(a + b for a, b in zip(left, right))
            composed += 1
            if leech2.class_of(total) != (unit[i] ^ unit[j]):
                composition_misses += 1
    shifted = 0
    shift_misses = 0
    for i in range(DIM):
        left = LEECH_BASIS[i]
        for j in range(DIM):
            shifted += 1
            if leech2.class_of(tuple(a + b for a, b in
                                     zip(left, doubled(LEECH_BASIS[j])))) != unit[i]:
                shift_misses += 1

    # X3: the kernel is exactly 2 Lambda, and every word has a representative.
    zero_on_doubles = sum(1 for row in LEECH_BASIS if in_kernel(doubled(row)))
    words = [0] + [1 << i for i in range(DIM)] + \
            [(i * 37 + 11) & (N_CLASSES - 1) for i in range(100)]
    represented = 0
    representative_misses = 0
    for word in words:
        x = representative(word)
        represented += 1
        if not leech2.in_leech(list(x)) or leech2.class_of(x) != word:
            representative_misses += 1
    nonzero_words = [w for w in words if w]
    kernel_misses = sum(1 for w in nonzero_words
                        if in_kernel(representative(w)))

    # X4: the quadratic form the item does not transplant, on class pairs.
    quadratic = 0
    quadratic_misses = 0
    for i in range(DIM):
        for j in range(DIM):
            a, b = unit[i], unit[j]
            quadratic += 1
            want = (leech2.q_form(a) + leech2.q_form(b)
                    + leech2.b_form(a, b)) % 2
            if leech2.q_form(a ^ b) != want:
                quadratic_misses += 1

    marks = {
        "X1": unit == [1 << i for i in range(DIM)] and rank == ITEM_RANK,
        "X2": composition_misses == 0 and shifted == 576 and shift_misses == 0,
        "X3": zero_on_doubles == DIM and representative_misses == 0
              and kernel_misses == 0,
        "X4": quadratic_misses == 0,
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "rank": rank,
        "composed": composed,
        "composition_misses": composition_misses,
        "shifted": shifted,
        "shift_misses": shift_misses,
        "doubles_zero": zero_on_doubles,
        "represented": represented,
        "representative_misses": representative_misses,
        "quadratic": quadratic,
        "quadratic_misses": quadratic_misses,
        "words": N_CLASSES,
        "item_moves": ITEM_MOVES,
        "item_classes": ITEM_CLASSES,
        "item_rank": ITEM_RANK,
        "item_zero_class": ITEM_ZERO_CLASS,
        "corpus_run": CORPUS_RUN,
    }
