"""The item's constrained design solver, read exactly: a front, a choice, a refusal.

The folder ``cent_compiler/`` of the supplied ``cent_compiler_v12`` package holds
75 Python modules and 47,658 lines.  The most developed system that runs here is
``design.py`` (1,953 lines): ``cent solve`` searches a small declared space of
design points, evaluates each through an exact device binding, ranks the
survivors on a Pareto front over ``cost`` and ``max_relative_error``, selects the
lowest-cost member, and returns a verification plan.  Its own test is 60 of 60
in place, standard library only.

This module takes the **decision core** and nothing physical: the front, the
choice and the refusals are the item's rule, and the errors of the log-domain
space are **computed here** on the machine's certified enclosures
(:func:`reasoning.device_budget.log_domain_total`), not replayed from the item's
JSON.  The item's printed table is kept only as a check that the computation
lands on its ten-place figures, so the table is not a second source.  The carry
and feedback spaces keep the item's declared readings, because their device
bindings are not ported yet; a candidate the item's binding refused is carried
with ``gap`` and its reason.

Created 13 December 2026 (Phase 261, D23: the folder `cent_compiler/` read).
Last altered 13 December 2026 (Phase 264: the log-domain space now takes its
errors from the computed device budget, and the item's table is a check).
"""

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from .device_budget import decimal as _decimal

__all__ = ["Candidate", "front", "select", "check", "ITEM_LINES", "ITEM_MODULES"]

#: The engine, measured: 75 modules, 47,658 lines (``wc -l`` over the folder).
ITEM_MODULES = 75
ITEM_LINES = 47_658


@dataclass(frozen=True)
class Candidate:
    """One declared design point: its exact cost, its exact error, its refusal."""

    name: str
    cost: Fraction
    error: Fraction
    gap: str = ""


def front(candidates: Sequence[Candidate]) -> List[Candidate]:
    """The exact Pareto front over ``(cost, max_relative_error)``, both minimised."""
    out: List[Candidate] = []
    for a in candidates:
        dominated = any(
            b.cost <= a.cost and b.error <= a.error
            and (b.cost < a.cost or b.error < a.error)
            for b in candidates if b is not a)
        if not dominated:
            out.append(a)
    return out


def select(candidates: Sequence[Candidate], *,
           accuracy: Optional[Fraction] = None,
           max_cost: Optional[Fraction] = None) -> Dict[str, object]:
    """Apply the hard constraints, then the front, then the item's tie-break."""
    rejected: List[Tuple[str, str]] = []
    passing: List[Candidate] = []
    for c in candidates:
        if c.gap:
            rejected.append((c.name, c.gap))
            continue
        if accuracy is not None and c.error > accuracy:
            rejected.append((c.name, f"error {c.error} exceeds accuracy {accuracy}"))
            continue
        if max_cost is not None and c.cost > max_cost:
            rejected.append((c.name, f"cost {c.cost} exceeds the ceiling {max_cost}"))
            continue
        passing.append(c)
    live = front(passing)
    if not live:
        return {"status": "gap", "selected": None, "front": [],
                "rejected": rejected,
                "rule": "no passing candidate; the target is not weakened"}
    chosen = min(live, key=lambda c: (c.cost, c.error, c.name))
    return {"status": "solved", "selected": chosen.name,
            "front": [c.name for c in live], "rejected": rejected,
            "rule": "lowest cost in the front, then lowest error, then name"}


# ---------------------------------------------------------------------------
# The item's own declared readings, captured from `cent solve --json`.
# Each row is (name, cost, error, the item's own refusal or "").
# ---------------------------------------------------------------------------

_LOG_DEFAULT: Tuple[Tuple[str, int, Fraction, str], ...] = (
    ("precision-8", 1, Fraction(817208581348629439032416100769, 100000000000000000000000000000000), ""),
    ("precision-20", 2, Fraction(15647694798158953441408975008796973406426302565552499948740561761, 1920000000000000000000000000000000000000000000000000000000000000000), ""),
    ("precision-32", 3, Fraction(121676473516794351657580968050766570652398927618557506735308694759719332401860757, 14929920000000000000000000000000000000000000000000000000000000000000000000000000000), ""),
    ("precision-64", 4, Fraction(70646333934680983214426991526550956422473583854894609092843415955421284322753655896783600945418088801658200769649150120345248731361, 8668430991360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000), ""),
)

_LOG_RANGE: Tuple[Tuple[str, int, Fraction, str], ...] = (
    ("precision-8", 1, Fraction(822208581348629439032416100769, 100000000000000000000000000000000), "enclosure width fails at 1/2"),
    ("precision-20", 2, Fraction(15743694798158953441408975008796973406426302565552499948740561761, 1920000000000000000000000000000000000000000000000000000000000000000), ""),
    ("precision-32", 3, Fraction(122422969516794351657580968050766570652398927618557506735308694759719332401860757, 14929920000000000000000000000000000000000000000000000000000000000000000000000000000), ""),
    ("precision-64", 4, Fraction(71079755484248983214426991526550956422473583854894609092843415955421284322753655896783600945418088801658200769649150120345248731361, 8668430991360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000), ""),
)

_CARRY_DEFAULT: Tuple[Tuple[str, int, Fraction, str], ...] = (
    ("offset-1/200", 1, Fraction(521, 100000), ""),
    ("offset-1/500", 2, Fraction(221, 100000), ""),
    ("offset-1/1000", 3, Fraction(121, 100000), ""),
    ("offset-1/2000", 4, Fraction(71, 100000), ""),
)

_CARRY_TIGHT: Tuple[Tuple[str, int, Fraction, str], ...] = (
    ("offset-1/200", 1, Fraction(521, 100000), ""),
    ("offset-1/500", 2, Fraction(221, 100000), ""),
    ("offset-1/1000", 3, Fraction(121, 100000), ""),
    ("offset-1/2000", 4, Fraction(71, 100000), ""),
)

_FEEDBACK: Tuple[Tuple[str, int, Fraction, str], ...] = (
    ("gain-100000", 1, Fraction(20247939773924752862617, 6521909350804488192000000),
     "finite-gain bias at accuracy 1/100"),
    ("gain-1000000", 2, Fraction(20227185151941468001417, 6521909350804488192000000), ""),
    ("gain-10000000", 3, Fraction(6741703228703629508839, 2173969783601496064000000), ""),
)


def _candidates(table: Sequence[Tuple[str, int, Fraction, str]]) -> List[Candidate]:
    return [Candidate(name, Fraction(cost), error, gap)
            for name, cost, error, gap in table]


#: The log-domain space: four grades, the item's costs, errors computed here.
LOG_GRADES: Tuple[Tuple[int, int], ...] = ((1, 8), (2, 20), (3, 32), (4, 64))


def log_domain_space(x: Fraction, *,
                     gaps: Optional[Dict[str, str]] = None) -> List[Candidate]:
    """The four log-domain grades with their errors computed from the budget.

    ``gaps`` carries the refusals the item's route check makes (an enclosure
    width that fails at a given input); the budget itself never refuses, so a
    refusal must be declared, not discovered here.
    """
    from .device_budget import log_domain_total
    gaps = gaps or {}
    out: List[Candidate] = []
    for cost, precision in LOG_GRADES:
        name = f"precision-{precision}"
        out.append(Candidate(name, Fraction(cost),
                             log_domain_total(x, precision),
                             gaps.get(name, "")))
    return out


def table_agrees(table: Sequence[Tuple[str, int, Fraction, str]],
                 candidates: Sequence[Candidate], places: int = 10) -> bool:
    """True when the item's printed errors equal the computed ones at ``places``.

    The item prints a truncated ten-place decimal; the check compares the same
    truncation of each computed error, so the two cannot drift apart unnoticed.
    """
    from .device_budget import decimal
    got = {c.name: decimal(c.error, places) for c in candidates}
    return all(got.get(name) == decimal(error, places)
               for name, _, error, _ in table)


def check() -> Dict[str, object]:
    """The five readings the item's solver reports, computed again."""
    log_default_space = log_domain_space(Fraction(1))
    log_range_space = log_domain_space(Fraction(1, 2),
                                       gaps={"precision-8": "enclosure width fails at 1/2"})
    log_default = select(log_default_space, accuracy=Fraction(1, 100))
    log_range = select(log_range_space, accuracy=Fraction(1, 100))
    carry_default = select(_candidates(_CARRY_DEFAULT), accuracy=Fraction(1, 100))
    carry_tight = select(_candidates(_CARRY_TIGHT), accuracy=Fraction(1, 500))
    feedback = select(_candidates(_FEEDBACK), accuracy=Fraction(1, 100),
                      max_cost=Fraction(1))

    # Y5's control: a planted space where a candidate is dominated on both
    # objectives, and one where the cheap option is kept because it is a
    # trade-off and not a dominance.
    control = [
        Candidate("best", Fraction(1), Fraction(1, 100)),
        Candidate("same-cost-worse", Fraction(1), Fraction(2, 100)),
        Candidate("dearer-worse", Fraction(2), Fraction(5, 100)),
    ]
    trade_off = [
        Candidate("cheap-coarse", Fraction(1), Fraction(5, 100)),
        Candidate("dear-fine", Fraction(2), Fraction(1, 100)),
    ]

    marks = {
        "Y1": log_default["selected"] == "precision-8"
              and log_default["front"] == ["precision-8", "precision-20",
                                          "precision-32", "precision-64"],
        "Y2": log_range["selected"] == "precision-20"
              and log_range["front"] == ["precision-20", "precision-32",
                                         "precision-64"]
              and [name for name, _ in log_range["rejected"]] == ["precision-8"],
        "Y3": carry_default["selected"] == "offset-1/200"
              and carry_tight["selected"] == "offset-1/1000"
              and len(carry_tight["rejected"]) == 2,
        "Y4": feedback["status"] == "gap" and feedback["selected"] is None
              and len(feedback["rejected"]) == 3,
        "Y5": [c.name for c in front(control)] == ["best"]
              and [c.name for c in front(trade_off)] == ["cheap-coarse", "dear-fine"]
              and select(trade_off)["selected"] == "cheap-coarse",
        "Y6": table_agrees(_LOG_DEFAULT, log_default_space)
              and table_agrees(_LOG_RANGE, log_range_space),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "log_default": log_default,
        "log_range": log_range,
        "carry_default": carry_default,
        "carry_tight": carry_tight,
        "feedback": feedback,
        "modules": ITEM_MODULES,
        "lines": ITEM_LINES,
        "log_default_errors": [_decimal(c.error) for c in log_default_space],
    }
