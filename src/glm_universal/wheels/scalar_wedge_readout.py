"""Exact zero-score readout rule for the scalar wedge wheel.

This module implements only the follow-up declared in
``studies/SCALAR_WEDGE_READOUT_STUDY.md``: after the unchanged zero-projected
filter, a nonzero candidate whose readout denominator ``s^2 + N_S`` is zero
gets the declared exact score 0 instead of refusing the row.  The scalar, the
sparse wedge, the skip filter and the ``Q_S`` formula are unchanged.

*Created 31 December 2026 (Phase 560: implementation of
SCALAR_WEDGE_READOUT_STUDY, declared before this module existed).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import List, Sequence, Tuple

from . import scalar_wedge as _sw
from . import scalar_wedge_skip as _skip

__all__ = [
    "readout_qr", "rank_by_readout",
]


def readout_qr(query: Sequence, candidate: Sequence) -> Fraction:
    """The declared readout ``Q_R(q, x)``.

    ``Q_R`` equals ``Q_S`` when the denominator is nonzero and equals exact 0
    when the denominator is zero.  This is a declared zero-score rule, not a
    computed limit.
    """
    s, _, norm2 = _sw.scalar_wedge(query, candidate)
    denominator = s * s + norm2
    if denominator == 0:
        return Fraction(0)
    return _sw.sign(s) * s * s / denominator


def rank_by_readout(
        query: Sequence,
        candidates: Sequence[Tuple[str, Sequence]]
) -> List[Tuple[str, Fraction]]:
    """Skip zero-projected candidates, then rank by ``Q_R``, ties by label."""
    filtered = _skip.filter_zero_projected(candidates)
    if not filtered:
        raise ValueError(
            "scalar_wedge_readout: empty pool after zero-projected filter")
    scored = [(name, readout_qr(query, vector)) for name, vector in filtered]
    return sorted(scored, key=lambda kv: (-kv[1], kv[0]))
