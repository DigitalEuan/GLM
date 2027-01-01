"""Exact label-free top-score tie rules for the scalar wedge readout.

This module implements only the follow-up declared in
``studies/SCALAR_WEDGE_TIE_STUDY.md``: after the unchanged zero-projected
filter and the unchanged readout ``Q_R``, a shared top score is either
refused (arm R) or narrowed by three exact label-free keys (arm K: largest
candidate norm ``N(x)``, largest ``|s(q, x)|``, smallest ``N_S(q, x)``).
No arm uses the label to break a top tie.  The scalar, the sparse wedge, the
skip filter and ``Q_R`` are unchanged.

*Created 1 January 2027 (Phase 563: implementation of SCALAR_WEDGE_TIE_STUDY,
declared before this module existed).*
*Last altered 1 January 2027 (review pass: one scoring pass in `rank_arm`
shares the decision helper; behaviour unchanged).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Sequence, Tuple

from ..reasoning import metric as _metric
from . import scalar_wedge as _sw
from . import scalar_wedge_readout as _ro
from . import scalar_wedge_skip as _skip

__all__ = [
    "TIE_REASON", "UNRESOLVED_REASON", "EMPTY_REASON", "ARMS",
    "filtered_scores", "top_tie_keys", "decide_arm", "rank_arm",
]

#: Named refusal reasons declared before code.
TIE_REASON = "top_tie"
UNRESOLVED_REASON = "top_tie_unresolved"
EMPTY_REASON = "empty_filtered_pool"

#: The two declared arms.
ARMS: Tuple[str, ...] = ("R", "K")


def filtered_scores(
        query: Sequence,
        candidates: Sequence[Tuple[str, Sequence]]
) -> Tuple[List[Tuple[str, object, Fraction]], Fraction,
           List[Tuple[str, object, Fraction]]]:
    """Skip zero-projected candidates, then score by unchanged ``Q_R``.

    Returns ``(scored, top_score, tied)`` where ``scored`` holds
    ``(name, vector, Q_R)`` and ``tied`` holds the candidates at the exact
    top score.  An empty filtered pool refuses with ``empty_filtered_pool``.
    """
    filtered = _skip.filter_zero_projected(candidates)
    if not filtered:
        raise ValueError(
            f"scalar_wedge_tie: {EMPTY_REASON}: "
            "empty pool after zero-projected filter")
    scored = [(name, vector, _ro.readout_qr(query, vector))
              for name, vector in filtered]
    top = max(score for _, _, score in scored)
    tied = [entry for entry in scored if entry[2] == top]
    return scored, top, tied


def top_tie_keys(
        query: Sequence,
        tied: Sequence[Tuple[str, Sequence]]
) -> List[Tuple[str, Fraction, Fraction, Fraction]]:
    """Arm K keys for tied candidates: ``(name, N(x), |s|, N_S)``."""
    keys: List[Tuple[str, Fraction, Fraction, Fraction]] = []
    for name, vector in tied:
        s, _, wedge_norm = _sw.scalar_wedge(query, vector)
        norm_x = _metric.griess_norm2(vector)
        keys.append((name, norm_x, abs(s), wedge_norm))
    return keys


def _narrow(
        keys: Sequence[Tuple[str, Fraction, Fraction, Fraction]]
) -> List[Tuple[str, Fraction, Fraction, Fraction]]:
    """Keep largest ``N(x)``, then largest ``|s|``, then smallest ``N_S``."""
    pool = list(keys)
    largest_norm = max(entry[1] for entry in pool)
    pool = [entry for entry in pool if entry[1] == largest_norm]
    largest_abs = max(entry[2] for entry in pool)
    pool = [entry for entry in pool if entry[2] == largest_abs]
    smallest_wedge = min(entry[3] for entry in pool)
    pool = [entry for entry in pool if entry[3] == smallest_wedge]
    return pool


def _decide(
        arm: str,
        query: Sequence,
        top: Fraction,
        tied: Sequence[Tuple[str, object, Fraction]]
) -> Dict[str, object]:
    decision: Dict[str, object] = {
        "arm": arm,
        "top_score": top,
        "tie_size": len(tied),
        "top_tie_names": sorted(name for name, _, _ in tied),
        "winner": None,
        "refusal": None,
        "refusal_count": 0,
    }
    if len(tied) == 1:
        decision["winner"] = tied[0][0]
        return decision
    if arm == "R":
        decision["refusal"] = TIE_REASON
        decision["refusal_count"] = len(tied)
        return decision
    narrowed = _narrow(top_tie_keys(
        query, [(name, vector) for name, vector, _ in tied]))
    if len(narrowed) == 1:
        decision["winner"] = narrowed[0][0]
    else:
        decision["refusal"] = UNRESOLVED_REASON
        decision["refusal_count"] = len(narrowed)
    return decision


def decide_arm(
        arm: str,
        query: Sequence,
        candidates: Sequence[Tuple[str, Sequence]]
) -> Dict[str, object]:
    """Winner or named refusal for one declared arm on one pool.

    The returned record carries the exact top score, the top-tie size, the
    tied names, the winner and any named refusal with its count.
    """
    if arm not in ARMS:
        raise ValueError(f"scalar_wedge_tie: unknown arm {arm!r}")
    _, top, tied = filtered_scores(query, candidates)
    return _decide(arm, query, top, tied)


def rank_arm(
        arm: str,
        query: Sequence,
        candidates: Sequence[Tuple[str, Sequence]]
) -> List[Tuple[str, Fraction]]:
    """Rank by unchanged ``Q_R`` after the declared top-tie handling.

    A refusal raises ``ValueError`` whose message names the reason and the
    count.  A resolved or unique winner is placed first; the remaining
    candidates keep the unchanged ``Q_R`` order with ties by label.
    """
    if arm not in ARMS:
        raise ValueError(f"scalar_wedge_tie: unknown arm {arm!r}")
    scored, top, tied = filtered_scores(query, candidates)
    decision = _decide(arm, query, top, tied)
    winner = decision["winner"]
    if winner is None:
        raise ValueError(
            f"scalar_wedge_tie: {decision['refusal']} "
            f"({decision['refusal_count']} candidates at top score)")
    scores = {name: score for name, _, score in scored}
    rest = sorted(
        ((name, score) for name, score in scores.items() if name != winner),
        key=lambda kv: (-kv[1], kv[0]))
    return [(str(winner), scores[str(winner)])] + rest
