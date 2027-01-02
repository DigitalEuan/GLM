"""Exact scalar plus sparse cyclic wedge wheel on ``Q^24``.

The wheel follows ``uv = u . v + u ^ v`` from arXiv:2601.06793 with one
declared sparse shift set.  The scalar part is the Griess inner product of
:mod:`glm_universal.reasoning.metric`; the wedge part keeps only the 96
cyclic components for shifts ``1, 2, 4, 8``.  Every output is exact.

*Created 31 December 2026 (Phase 555: exact scalar plus sparse cyclic wedge
wheel, declared in studies/SCALAR_WEDGE_STUDY.md before this module existed).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import List, Sequence, Tuple

from ..reasoning import metric as _metric

__all__ = [
    "DIM", "SHIFTS", "COMPONENT_COUNT", "sign",
    "wedge_components", "wedge_norm2", "scalar_wedge", "wheel_readout",
    "rank_by_scalar", "rank_by_wheel",
]

#: Carrier dimension, the single definition shared with the metric.
DIM = _metric.DIM

#: The declared sparse cyclic shifts, ascending.
SHIFTS: Tuple[int, ...] = (1, 2, 4, 8)

#: Number of sparse wedge components: one per shift and coordinate.
COMPONENT_COUNT: int = DIM * len(SHIFTS)


def sign(value: Fraction) -> int:
    """The exact sign of a rational: ``-1``, ``0`` or ``+1``."""
    return (value > 0) - (value < 0)


def _components_from_exact(a: Sequence[Fraction],
                           b: Sequence[Fraction]) -> Tuple[Fraction, ...]:
    out: List[Fraction] = []
    for k in SHIFTS:
        for i in range(DIM):
            j = (i + k) % DIM
            out.append(a[i] * b[j] - a[j] * b[i])
    return tuple(out)


def wedge_components(u: Sequence, v: Sequence) -> Tuple[Fraction, ...]:
    """The 96 sparse cyclic wedge components, shifts ascending then index."""
    a = _metric.as_exact_vector(u)
    b = _metric.as_exact_vector(v)
    return _components_from_exact(a, b)


def wedge_norm2(u: Sequence, v: Sequence) -> Fraction:
    """The exact sparse wedge norm ``N_S(u, v)``."""
    return sum((w * w for w in wedge_components(u, v)), Fraction(0))


def scalar_wedge(u: Sequence, v: Sequence
                 ) -> Tuple[Fraction, Tuple[Fraction, ...], Fraction]:
    """Return ``(s, w, N_S)`` for exact 24-dimensional vectors ``u`` and ``v``."""
    a = _metric.as_exact_vector(u)
    b = _metric.as_exact_vector(v)
    s = _metric.griess_inner(a, b)
    components = _components_from_exact(a, b)
    norm2 = sum((w * w for w in components), Fraction(0))
    return s, components, norm2


def wheel_readout(query: Sequence, candidate: Sequence) -> Fraction:
    """The declared readout ``Q_S(q, x)``, refusing a zero denominator."""
    s, _, norm2 = scalar_wedge(query, candidate)
    denominator = s * s + norm2
    if denominator == 0:
        raise ValueError(
            "scalar_wedge readout: zero denominator (s=0 and N_S=0); "
            "the readout refuses instead of scoring a zero direction")
    return sign(s) * s * s / denominator


def rank_by_scalar(query: Sequence,
                   candidates: Sequence[Tuple[str, Sequence]]
                   ) -> List[Tuple[str, Fraction]]:
    """Candidates by decreasing scalar ``s(query, x)``, ties by label."""
    scored = [(name, _metric.griess_inner(query, vec))
              for name, vec in candidates]
    return sorted(scored, key=lambda kv: (-kv[1], kv[0]))


def rank_by_wheel(query: Sequence,
                  candidates: Sequence[Tuple[str, Sequence]]
                  ) -> List[Tuple[str, Fraction]]:
    """Candidates by decreasing ``Q_S(query, x)``, ties by label."""
    scored = [(name, wheel_readout(query, vec)) for name, vec in candidates]
    return sorted(scored, key=lambda kv: (-kv[1], kv[0]))
