"""``glm_universal.reasoning.certificate`` -- a completeness certificate for a
bounded nearest list, on any space of integer or rational points (Phase 213,
``studies/RGB_STUDY.md`` §12).

A nearest list is often drawn by a scan that measures every point.  The scan is
exact, but it says nothing: a reader cannot tell a list that is complete from a
list that stopped early.  This module draws the list with a bound, so the list
can carry a statement about itself.

**The bound.**  The points are bucketed by their coordinates on the ``AXES``
widest dimensions, in cells ``CELL`` wide.  A cell's lower bound is the squared
distance from the query to the cell's box, summed over those dimensions; every
point in the cell is at least that far.  The cells are visited in order of
their bound, and the walk stops when the least unmoved bound reaches the k-th
distance found so far: nothing still outside the list can then be nearer.

**The states.**  One definition, read by every caller (D21):

``certified_tie_complete``
    the bound is strictly past the cutoff -- no unvisited point is nearer or
    equal;
``certified_complete``
    the bound equals the cutoff -- none is nearer, but one may tie;
``exact_exhaustive``
    every populated cell was visited.

The item's fourth state, ``inconclusive``, is not here: the walk always ends by
proving one of these three, so it could never be returned.

Exactness: integers and :class:`fractions.Fraction` only (D7).

*Created 12 December 2026 (the certificate-on-every-reading round, from
studies/RGB_STUDY.md §12; the rule is the supplied RGB study's, the bound
widened from one coordinate to several).*
"""
from __future__ import annotations

import heapq
from fractions import Fraction
from typing import Any, Dict, List, Optional, Sequence, Tuple

__all__ = [
    "STATES", "CERTIFIED_COMPLETE", "CERTIFIED_TIE_COMPLETE",
    "EXACT_EXHAUSTIVE", "AXES", "CELL", "certified_nearest",
]

CERTIFIED_COMPLETE = "certified_complete"
CERTIFIED_TIE_COMPLETE = "certified_tie_complete"
EXACT_EXHAUSTIVE = "exact_exhaustive"
STATES: Tuple[str, ...] = (
    CERTIFIED_COMPLETE, CERTIFIED_TIE_COMPLETE, EXACT_EXHAUSTIVE,
)

#: How many of the widest coordinates the bound reads, and how wide a cell is.
AXES: int = 8
CELL: int = 4


def _widest(points: Sequence[Sequence], count: int) -> Tuple[int, ...]:
    """The ``count`` dimensions of widest spread, widest first, ties by index."""
    spread: List[Tuple[Any, int]] = []
    for axis in range(len(points[0])):
        values = [point[axis] for point in points]
        spread.append((max(values) - min(values), axis))
    spread.sort(key=lambda pair: (pair[0], -pair[1]), reverse=True)
    return tuple(axis for _, axis in spread[:count])


def _cell(point: Sequence, axes: Sequence[int], cell: int) -> Tuple[int, ...]:
    return tuple(int(point[axis] // cell) for axis in axes)


def _box_bound(query: Sequence, axes: Sequence[int], key: Sequence[int],
               cell: int) -> Any:
    """The least squared distance from ``query`` to any point of the cell."""
    total: Any = 0
    for axis, index in zip(axes, key):
        low = index * cell
        high = low + cell
        value = query[axis]
        if value < low:
            gap = low - value
        elif value >= high:
            gap = value - high
        else:
            gap = 0
        total += gap * gap
    return total


def certified_nearest(points: Sequence[Sequence], query: Sequence,
                      k: int, axes: int = AXES, cell: int = CELL
                      ) -> Dict[str, Any]:
    """The ``k`` nearest points by index, with a certificate on the list.

    The list is ``(index, squared distance)`` pairs, nearest first, ties by
    index.  Every bound is a lower bound on the squared distance of its cell,
    so a state the walk reports cannot hide a nearer point.
    """
    count = len(points)
    if count == 0 or k < 1:
        return {"nearest": [], "state": EXACT_EXHAUSTIVE, "compared": 0,
                "cutoff": None, "bound": None, "axes": ()}
    axes_chosen = _widest(points, min(axes, len(query)))
    cells: Dict[Tuple[int, ...], List[int]] = {}
    for index, point in enumerate(points):
        cells.setdefault(_cell(point, axes_chosen, cell), []).append(index)
    heap = [(_box_bound(query, axes_chosen, key, cell), key) for key in cells]
    heapq.heapify(heap)
    gathered: List[Tuple[Any, int]] = []
    cutoff: Optional[Any] = None
    bound: Optional[Any] = None
    compared = 0
    while heap:
        here = heap[0][0]
        if cutoff is not None and here >= cutoff:
            bound = here
            state = (CERTIFIED_TIE_COMPLETE if here > cutoff
                     else CERTIFIED_COMPLETE)
            break
        _, key = heapq.heappop(heap)
        for index in cells[key]:
            point = points[index]
            distance = sum((query[axis] - point[axis]) ** 2
                           for axis in range(len(query)))
            gathered.append((distance, index))
            compared += 1
        if len(gathered) >= k:
            cutoff = sorted(distance for distance, _ in gathered)[k - 1]
    else:
        state = EXACT_EXHAUSTIVE
    return {"nearest": sorted(gathered)[:k], "state": state,
            "compared": compared, "cutoff": cutoff, "bound": bound,
            "axes": axes_chosen}
