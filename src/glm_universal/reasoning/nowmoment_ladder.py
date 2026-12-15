"""``glm_universal.reasoning.construction_ladder`` -- the ladder's rule, and the item's own table against it.

Ported from ``HISTORY_RECORDED_NOW_V4_STUDY`` (``source_material/ToDo``), whose
Phase 1 claims:

* every query is evaluated at five rungs, **Z, D, A, C, B**;
* *"the first rung with ambiguity ≤ 1 (a unique resolution) resolves the query"*;
* **6 of 6** queries resolved, and the table says which rung resolved each one.

This module holds the **rule** and the item's **table**, and asks whether the
two agree.  It does not implement the rungs themselves -- those are the earlier
Construction Ladder study's, and the item gives only a typical ambiguity for
each:

===========  ==============================  ====================
rung         what it reads                   ambiguity, as given
===========  ==============================  ====================
``Z``        the 24 parity bits              4,096 cosets
``D``        the low two bits of each coord  "medium", **no number**
``A``        Construction A                  "low", **no number**
``C``        Construction C                  0 to 1
``B``        Construction B                  0
===========  ==============================  ====================

So two rungs cannot be tested at all, and three can.  The rule is applied to
the item's own six rows, and the finding is the count of rows that the rule
could have produced.

*Created 9 December 2026.*
*Last altered 13 December 2026 (Phase 246): the marks, declared before the
figures are read and printed by `tool nowmoment-ladder` -- the line that
reaches the module.*
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Mapping, Optional, Sequence, Tuple

__all__ = ["RUNGS", "AMBIGUITY", "QUERIES", "QUERY", "first_resolving", "audit", "report",
           "MARKS", "marks", "marks_report"]

#: The five rungs, in the order the item evaluates them.
RUNGS: Tuple[str, ...] = ("Z", "D", "A", "C", "B")

#: The ambiguity the item states for each rung.  ``None`` means the item gives
#: a word and no number, so the rule cannot be applied at that rung.
AMBIGUITY: Mapping[str, Optional[int]] = {"Z": 4096, "D": None, "A": None, "C": 1, "B": 0}


@dataclass(frozen=True)
class Query:
    """One row of the item's table."""

    question: str
    resolving_rung: str

    @property
    def ambiguity(self) -> Optional[int]:
        return AMBIGUITY.get(self.resolving_rung)


#: The item's six rows, in its own order (§3.3).
QUERIES: Tuple[Query, ...] = (
    Query("What is the velocity of cell (1,1,0)?", "D"),
    Query("Retrieve the silicon atom", "Z"),
    Query("What is the coset weight of sqrt(2)?", "Z"),
    Query("Find the nearest codeword to 0xBB67AE", "Z"),
    Query("Compute TAX of the Taylor-Green field", "C"),
    Query("Resolve the deep hole superposition", "D"),
)


def first_resolving(ambiguities: Mapping[str, Optional[int]]) -> str:
    """The first rung whose ambiguity is 1 or less, or the empty string.

    This is the item's rule, applied as written: a rung resolves when its
    ambiguity is at most one.  A rung with no stated ambiguity cannot resolve,
    because "medium" and "low" are not numbers a rule can act on.
    """
    for rung in RUNGS:
        ambiguity = ambiguities.get(rung)
        if ambiguity is not None and ambiguity <= 1:
            return rung
    return ""


def audit(queries: Sequence[Query] = QUERIES) -> Dict[str, object]:
    """The item's table, read against its own rule."""
    consistent: list = []
    impossible: list = []
    unquantified: list = []
    for query in queries:
        if query.ambiguity is None:
            unquantified.append(query.question)
        elif query.ambiguity <= 1:
            consistent.append(query.question)
        else:
            impossible.append(query.question)
    by_rung: Dict[str, int] = {}
    for query in queries:
        by_rung[query.resolving_rung] = by_rung.get(query.resolving_rung, 0) + 1
    return {
        "queries": len(queries),
        "the item's rate": f"{len(queries)}/{len(queries)}",
        "resolved at Z": by_rung.get("Z", 0),
        "resolved at D": by_rung.get("D", 0),
        "resolved at A": by_rung.get("A", 0),
        "resolved at C": by_rung.get("C", 0),
        "resolved at B": by_rung.get("B", 0),
        "consistent with the rule": len(consistent),
        "impossible under the rule": len(impossible),
        "unquantified rung": len(unquantified),
        "the rule's own rate": f"{len(consistent)}/{len(queries)}",
    }


def report() -> str:
    """The audit as a short table."""
    figures = audit()
    lines = ["the ladder's rule, against the item's own table"]
    for key, value in figures.items():
        lines.append(f"  {key:26} {value}")
    lines.append("  the rule resolves a query only where a rung's ambiguity is a number <= 1;")
    lines.append("  Z states 4,096 cosets, and D and A state no number at all.")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# the marks
# ---------------------------------------------------------------------------

#: The marks this line declares before it reads anything (D13): each is a
#: statement the item or its study makes, and :func:`marks` reads it against the
#: table above.  A missed mark is the finding, not a fault of the line.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("N1", "the item evaluates every query at five rungs, Z, D, A, C and B"),
    ("N2", "the first rung whose ambiguity is at most 1 resolves the query"),
    ("N3", "every row the item resolves carries a number at its rung"),
    ("N4", "the rule reproduces the item's own rate of 6 of 6"),
    ("N5", "the rule's own rate is 1 of 6, as the study recorded on 9 December 2026"),
)


def marks() -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, the declared statement, held)`` for each mark, read here."""
    figures = audit()
    resolves = first_resolving({"Z": 4096, "D": None, "A": None, "C": 1, "B": 0})
    none_resolves = first_resolving({"Z": 4096, "D": None, "A": None, "C": 5, "B": 5})
    held = {
        "N1": RUNGS == ("Z", "D", "A", "C", "B"),
        "N2": resolves == "C" and none_resolves == "",
        "N3": all(query.ambiguity is not None for query in QUERIES),
        "N4": figures["consistent with the rule"] == figures["queries"],
        "N5": figures["the rule's own rate"] == "1/6",
    }
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report() -> Dict[str, object]:
    """The marks, counted: how many hold, and which ones miss."""
    got = marks()
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}
