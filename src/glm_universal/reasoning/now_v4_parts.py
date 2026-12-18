"""``glm_universal.reasoning.now_v4_parts`` -- the self-contained parts of
``HISTORY_RECORDED_NOW_V4_STUDY``.

Owner direction D-009 (17 December 2026): test, fix and re-implement only the
self-contained parts of the supplied v4 study -- Phase 3's four-node network
and Phase 5's 256-tick zero-storage rollback -- and wire them into the live
GLM.  The other phases stay in the intake record as they were.

Phase 3: the four-node network
-------------------------------
The supplied study gives the graph -- A -> B, B -> C, C -> D at weight 1/10
and A -> D at weight 1/20 -- and the update rule: each node's next composition
is its current composition plus the weighted compositions of its incoming
neighbours.  It does not give the initial compositions or the dyadic surrogate
of the read quantum ``Y``, and its TAX table truncates the rationals with
``...``.  So this module declares a deterministic 24-coordinate seed per node
and reuses :func:`glm_universal.reasoning.now_receipt.tax_of`, and it measures
the qualitative claim: the total network TAX is non-decreasing (strictly
increasing on the active seeds) over three steps, with an all-zero seed as the
control where the total stays flat at 0.  It does not claim the supplied
truncated fractions.

Phase 5: the 256-tick zero-storage rollback
-------------------------------------------
The supplied figures identify the exact target: the dyadic surrogate of
``sqrt(2)/2`` at level 64.  With that target, replayed from the initial state,
the final accumulator and emitted count are the supplied ones
(``348326116956449/18014398509481984`` and 181), and the replay to tick 100
reproduces the supplied tick-100 accumulator and count (70).  :func:`replay_loop`
keeps only the accumulator and the emitted count -- O(1) storage -- and takes
k steps for tick k (O(k) time), so this is deterministic replay, not instant
rollback.  The recovery and audit are exact, and the negative controls (tick 99
and the level-53 surrogate) give different states.  The module does not claim
that the state identifies the history; that boundary is ``NOW_RECEIPT_STUDY``.

Exact throughout: ``int`` and :class:`fractions.Fraction` only (D7).
*Created 18 December 2026 (Phase 334, owner direction D-009). Last altered
18 December 2026 (Phase 335 review): ``recover_count`` refuses a target,
state or tick count outside its declared bounds.*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from ..substrate.linalg import popcount
from . import exact_real as xr
from . import now_receipt as nr

__all__ = [
    "TARGET_LEVEL", "ROLLBACK_TICKS", "ROLLBACK_TO_TICK",
    "SUPPLIED_FINAL_STATE", "SUPPLIED_FINAL_EMITTED",
    "SUPPLIED_TICK100_STATE", "SUPPLIED_TICK100_EMITTED",
    "NODE_NAMES", "EDGES", "NETWORK_SEEDS", "NETWORK_STEPS",
    "rollback_target", "replay_loop", "recover_count", "rollback_report",
    "network_step", "network_report", "v4_parts_report",
    "MARKS", "marks", "marks_report",
]

#: The dyadic level of the supplied Phase 5 target.  The two states in the
#: supplied study match ``surrogate(sqrt(1/2), 64)`` and no lower level.
TARGET_LEVEL: int = 64

#: The supplied Phase 5 run length and rollback tick.
ROLLBACK_TICKS: int = 256
ROLLBACK_TO_TICK: int = 100

#: The supplied Phase 5 figures (§7.3), exact.
SUPPLIED_FINAL_STATE = Fraction(348326116956449, 18014398509481984)
SUPPLIED_FINAL_EMITTED: int = 181
SUPPLIED_TICK100_STATE = Fraction(819356085850600505, 1152921504606846976)
SUPPLIED_TICK100_EMITTED: int = 70

#: The supplied Phase 3 graph (§5.3).
NODE_NAMES: Tuple[str, ...] = ("A", "B", "C", "D")
EDGES: Tuple[Tuple[str, str, Fraction], ...] = (
    ("A", "B", Fraction(1, 10)),
    ("B", "C", Fraction(1, 10)),
    ("C", "D", Fraction(1, 10)),
    ("A", "D", Fraction(1, 20)),
)

#: Declared 24-coordinate seeds for the four nodes.  The supplied document
#: names no seeds, so these make the Phase 3 measurement reproducible.
NETWORK_SEEDS: Dict[str, Tuple[Fraction, ...]] = {
    "A": tuple(Fraction(1, 2) for _ in range(24)),
    "B": tuple(Fraction(1, 4) for _ in range(24)),
    "C": tuple(Fraction(1, 8) for _ in range(24)),
    "D": tuple(Fraction(3, 4) for _ in range(24)),
}
NETWORK_STEPS: int = 3


# ---------------------------------------------------------------------------
#  Phase 5: the zero-storage rollback
# ---------------------------------------------------------------------------

def rollback_target() -> Fraction:
    """The exact level-64 dyadic surrogate of ``sqrt(2)/2``."""
    return xr.surrogate(xr.sqrt(Fraction(1, 2)), TARGET_LEVEL)


def replay_loop(target_value: Fraction, ticks: int) -> Tuple[Fraction, int]:
    """Run the first-order loop keeping only the state and emitted count.

    This is the zero-storage replay: no trajectory is kept, and tick k costs
    k steps (O(k) time, O(1) storage).
    """
    target_value = Fraction(target_value)
    if not 0 <= target_value < 1:
        raise ValueError("replay_loop: target must lie in [0, 1)")
    if ticks < 0:
        raise ValueError("replay_loop: ticks must be non-negative")
    state = Fraction(0)
    emitted = 0
    for _ in range(ticks):
        driven = state + target_value
        if driven >= 1:
            emitted += 1
            state = driven - 1
        else:
            state = driven
    return state, emitted


def recover_count(target_value: Fraction, ticks: int,
                  state: Fraction) -> int:
    """The emitted count from ``target``, ``ticks`` and the state, exactly.

    The supplied recipe uses ``round(target*n - state)``.  Here the value
    must be an exact non-negative integer; otherwise the state does not fit
    and the call refuses instead of rounding.
    """
    target_value = Fraction(target_value)
    if not 0 <= target_value < 1:
        raise ValueError("recover_count: target must lie in [0, 1)")
    if ticks < 0:
        raise ValueError("recover_count: ticks must be non-negative")
    state = Fraction(state)
    if not 0 <= state < 1:
        raise ValueError("recover_count: state must lie in [0, 1)")
    value = Fraction(ticks) * target_value - state
    if value.denominator != 1 or value < 0:
        raise ValueError(
            "recover_count: the state is not an accumulator for this target "
            "and tick count")
    return value.numerator


def rollback_report() -> Dict[str, object]:
    """The Phase 5 recovery, audit, rollback and their negative controls."""
    target_value = rollback_target()
    final_state, final_emitted = replay_loop(target_value, ROLLBACK_TICKS)
    recovered = recover_count(target_value, ROLLBACK_TICKS, final_state)
    closed_state = nr.closed_state(target_value, ROLLBACK_TICKS)
    closed_emitted = nr.closed_count(target_value, ROLLBACK_TICKS)

    tick_state, tick_emitted = replay_loop(target_value, ROLLBACK_TO_TICK)
    tick_closed_state = nr.closed_state(target_value, ROLLBACK_TO_TICK)
    tick_closed_emitted = nr.closed_count(target_value, ROLLBACK_TO_TICK)

    wrong_tick_state, wrong_tick_emitted = replay_loop(
        target_value, ROLLBACK_TO_TICK - 1)
    wrong_level = xr.surrogate(xr.sqrt(Fraction(1, 2)), 53)
    wrong_level_state, wrong_level_emitted = replay_loop(
        wrong_level, ROLLBACK_TICKS)

    return {
        "target_level": TARGET_LEVEL,
        "target": str(target_value),
        "ticks": ROLLBACK_TICKS,
        "final_state": str(final_state),
        "final_emitted": final_emitted,
        "supplied_final_state_matches": final_state == SUPPLIED_FINAL_STATE,
        "supplied_final_emitted_matches": final_emitted == SUPPLIED_FINAL_EMITTED,
        "recovered_emitted": recovered,
        "recovery_matches": recovered == final_emitted,
        "audit_state_expected": str(closed_state),
        "audit_state_matches": final_state == closed_state,
        "audit_emitted_matches": final_emitted == closed_emitted,
        "audit_matches": (final_state == closed_state
                          and final_emitted == closed_emitted
                          and recovered == final_emitted),
        "rollback_tick": ROLLBACK_TO_TICK,
        "rollback_state": str(tick_state),
        "rollback_emitted": tick_emitted,
        "rollback_steps": ROLLBACK_TO_TICK,
        "stored_ticks": 0,
        "supplied_tick100_state_matches": tick_state == SUPPLIED_TICK100_STATE,
        "supplied_tick100_emitted_matches":
            tick_emitted == SUPPLIED_TICK100_EMITTED,
        "tick_state_equals_closed_form": tick_state == tick_closed_state,
        "tick_emitted_equals_closed_count": tick_emitted == tick_closed_emitted,
        "rollback_matches": (tick_state == SUPPLIED_TICK100_STATE
                             and tick_emitted == SUPPLIED_TICK100_EMITTED
                             and tick_state == tick_closed_state
                             and tick_emitted == tick_closed_emitted),
        "wrong_tick": ROLLBACK_TO_TICK - 1,
        "wrong_tick_emitted": wrong_tick_emitted,
        "wrong_tick_state_differs": wrong_tick_state != tick_state,
        "wrong_target_level": 53,
        "wrong_target_final_emitted": wrong_level_emitted,
        "wrong_target_final_state_differs": wrong_level_state != final_state,
    }


# ---------------------------------------------------------------------------
#  Phase 3: the four-node network
# ---------------------------------------------------------------------------

def network_step(
        nodes: Dict[str, Tuple[Fraction, ...]]
        ) -> Dict[str, Tuple[Fraction, ...]]:
    """One simultaneous step of the supplied update rule."""
    updated = {name: tuple(values) for name, values in nodes.items()}
    for source, destination, weight in EDGES:
        updated[destination] = tuple(
            value + weight * source_value
            for value, source_value in zip(updated[destination], nodes[source]))
    return updated


def _distances(nodes: Dict[str, Tuple[Fraction, ...]]) -> Dict[str, int]:
    masks = {name: nr.carrier_mask(values) for name, values in nodes.items()}
    out: Dict[str, int] = {}
    for index, left in enumerate(NODE_NAMES):
        for right in NODE_NAMES[index + 1:]:
            out[f"{left}-{right}"] = popcount(masks[left] ^ masks[right])
    return out


def network_report(steps: int = NETWORK_STEPS,
                   zero: bool = False) -> Dict[str, object]:
    """Total network TAX step by step, for active seeds or the zero control."""
    if zero:
        nodes = {name: tuple(Fraction(0) for _ in range(24))
                 for name in NODE_NAMES}
    else:
        nodes = {name: tuple(values)
                 for name, values in NETWORK_SEEDS.items()}
    rows: List[Dict[str, object]] = []
    totals: List[Fraction] = []
    for step in range(steps + 1):
        taxes = {name: nr.tax_of(values) for name, values in nodes.items()}
        total = sum(taxes.values(), Fraction(0))
        totals.append(total)
        rows.append({
            "step": step,
            "total": str(total),
            "per_node": {name: str(value) for name, value in taxes.items()},
            "distances": _distances(nodes),
        })
        if step < steps:
            nodes = network_step(nodes)
    return {
        "nodes": NODE_NAMES,
        "edges": tuple((source, destination, str(weight))
                       for source, destination, weight in EDGES),
        "steps": steps,
        "rows": rows,
        "total_by_step": tuple(str(total) for total in totals),
        "non_decreasing": all(a <= b for a, b in zip(totals, totals[1:])),
        "strictly_increasing": all(a < b for a, b in zip(totals, totals[1:])),
        "topology_unchanged": all(row["distances"] == rows[0]["distances"]
                                  for row in rows),
        "all_zero": all(total == 0 for total in totals),
    }


def v4_parts_report() -> Dict[str, object]:
    """The two self-contained v4 parts and the zero-seed control."""
    return {
        "rollback": rollback_report(),
        "network": network_report(),
        "network_zero_control": network_report(zero=True),
    }


# ---------------------------------------------------------------------------
#  The marks, declared before the figures are read
# ---------------------------------------------------------------------------

MARKS: Tuple[Tuple[str, str], ...] = (
    ("V1", "the level-64 surrogate of sqrt(2)/2 reproduces the supplied "
           "256-tick state and emitted count 181 and the tick-100 state "
           "and count 70"),
    ("V2", "the recovered count is 181 and the audit state equals "
           "fract(target*256) exactly"),
    ("V3", "zero-storage replay to tick 100 matches in 100 steps with 0 "
           "stored ticks"),
    ("V4", "the four-node network total TAX is non-decreasing and strictly "
           "increasing over 3 active steps"),
    ("V5", "the zero-seed control keeps total TAX flat at 0"),
    ("V6", "the controls separate: tick 99 differs and the level-53 "
           "surrogate gives a different final state"),
)


def marks(report: Optional[Dict[str, object]] = None
          ) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, declared statement, held)`` for each of the six marks."""
    rep = v4_parts_report() if report is None else report
    rb = rep["rollback"]
    net = rep["network"]
    zero = rep["network_zero_control"]
    held = {
        "V1": (rb["supplied_final_state_matches"]
               and rb["supplied_final_emitted_matches"]
               and rb["supplied_tick100_state_matches"]
               and rb["supplied_tick100_emitted_matches"]),
        "V2": rb["recovery_matches"] and rb["audit_matches"],
        "V3": (rb["rollback_matches"] and rb["rollback_steps"] == 100
               and rb["stored_ticks"] == 0),
        "V4": net["non_decreasing"] and net["strictly_increasing"],
        "V5": (zero["non_decreasing"] and not zero["strictly_increasing"]
               and zero["all_zero"]),
        "V6": (rb["wrong_tick_state_differs"]
               and rb["wrong_target_final_state_differs"]),
    }
    return tuple((name, statement, bool(held[name]))
                 for name, statement in MARKS)


def marks_report(report: Optional[Dict[str, object]] = None
                 ) -> Dict[str, object]:
    """The marks, counted: how many hold, and which ones miss."""
    got = marks(report)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}
