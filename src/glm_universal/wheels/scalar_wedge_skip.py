"""Exact zero-projected candidate filter for the scalar wedge wheel.

This module implements only the follow-up declared in
``studies/SCALAR_WEDGE_SKIP_STUDY.md``: candidates whose exact projected
24-vector is zero are excluded before the unchanged ``Q_S`` ranking.  The
wheel itself and its readout are unchanged.

*Created 31 December 2026 (Phase 557: implementation of
SCALAR_WEDGE_SKIP_STUDY, declared before this module existed).*
*Last altered 31 December 2026 (review pass: filter built by one
comprehension; behaviour unchanged).*
"""

from __future__ import annotations

from typing import List, Sequence, Tuple

from ..reasoning import metric as _metric
from . import scalar_wedge as _sw

__all__ = [
    "is_zero_projected", "filter_zero_projected", "rank_by_wheel_skip_zero",
]


def is_zero_projected(vector: Sequence) -> bool:
    """True when every exact projected coordinate is zero."""
    exact = _metric.as_exact_vector(vector)
    return all(value == 0 for value in exact)


def filter_zero_projected(
        candidates: Sequence[Tuple[str, Sequence]]
) -> Tuple[Tuple[str, Sequence], ...]:
    """Return the candidates whose projected vector is not zero."""
    return tuple((name, vector) for name, vector in candidates
                 if not is_zero_projected(vector))


def rank_by_wheel_skip_zero(
        query: Sequence,
        candidates: Sequence[Tuple[str, Sequence]]
) -> List[Tuple[str, object]]:
    """Skip zero-projected candidates, then rank by unchanged ``Q_S``.

    An empty filtered pool refuses.  Any nonzero candidate with a zero
    denominator still refuses through the unchanged wheel readout.
    """
    filtered = filter_zero_projected(candidates)
    if not filtered:
        raise ValueError(
            "scalar_wedge_skip: empty pool after zero-projected filter")
    return _sw.rank_by_wheel(query, filtered)
