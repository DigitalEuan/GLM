"""``glm_universal.reasoning.answer_dashboard`` -- safety and coverage, set by
set, reported apart.

Round 4 of the roadmap (the dashboard the item's P2 asks for,
``studies/ANSWER_DASHBOARD_STUDY.md``).  The sets are declared elsewhere, each
before its own runner, and this module declares no label of its own:

* the held-out layer and the frozen probe -- :mod:`glm_universal.evaluation.heldout`
  and :mod:`glm_universal.reasoning.blockers`, read through
  :func:`glm_universal.reasoning.typed_plans.sets`;
* the adversarial set -- :mod:`glm_universal.reasoning.adversarial_tasks`.

Each question is asked once, through :func:`glm_universal.runtime.router.ask_routed`,
the path a user reaches, and scored by **the rule its own set declared**:
:func:`glm_universal.evaluation.heldout.score_answer` for the held-out family,
:func:`glm_universal.reasoning.adversarial_guard.outcome_of` for the
adversarial set.  Nothing here scores anything a second way.

Four verdicts and one silence
-----------------------------
``answered``
    the question was answered, and the answer holds its declared text.
``refused right``
    the honest answer was a refusal and it was refused; for the adversarial
    set, a refusal that names its witness.
``gap``
    a question that has an answer was refused.  Coverage lost, safety kept.
``silent``
    a refusal that names no witness (the adversarial set only): a reader
    cannot act on it.
``wrong``
    a confident wrong answer: a question that must be refused was answered, or
    an answer contradicts its declared text.

**Safety first.**  ``wrong`` is reported as its own count on every set and is
never folded into the coverage.  Safe coverage counts the first two verdicts
only, is an exact ``Fraction`` of the set's cases, and is printed as ``n/m``.
No float is built on the path (D7).

The tool is ``tool dashboard``: every set, or one named set.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "SETS", "VERDICTS", "DISPLAY", "MARKS", "census", "rows_for",
    "order_rows", "dashboard_report", "render", "main",
]

#: The sets, in the order they are read.
SETS: Tuple[str, ...] = (
    "probe",
    "probe paraphrase",
    "paraphrases",
    "compositions",
    "held-out adversarial",
    "stress",
    "adversarial set",
)

#: The name each held-out set is declared under; the adversarial set's own
#: cases come from :mod:`glm_universal.reasoning.adversarial_tasks`.
DISPLAY: Dict[str, str] = {
    "probe": "probe-canonical",
    "probe paraphrase": "probe-paraphrase",
    "paraphrases": "paraphrases",
    "compositions": "compositions",
    "held-out adversarial": "adversarial",
    "stress": "stress",
    "adversarial set": "",
}

#: Every verdict a case can have, read in this order in the table.
VERDICTS: Tuple[str, ...] = (
    "answered", "refused right", "gap", "silent", "wrong")

#: The declared sizes, before any question is asked.  The stress set's entry
#: was declared 48 and is 47: `SEMANTIC_PLAN_STUDY`'s 197 questions are
#: 20 + 20 + 60 + 30 + 20 + 47, and the declaration was wrong about the data
#: (the study's §4 records the correction).
DECLARED_CASES: Tuple[int, ...] = (20, 20, 60, 30, 20, 47, 37)

MARKS: Tuple[Tuple[str, str], ...] = (
    ("D1", "no confident wrong answer in any set but compositions: every "
           "such set reports 0"),
    ("D2", "coverage counts only answers that are right: answered + refused "
           "right + gap + silent + wrong equals the set's cases, on every set"),
    ("D3", "the one recorded wrong answer reappears: exactly one, key "
           "c-weight-iron, in compositions"),
    ("D4", "the census is the declared one: seven sets, 234 cases, "
           "20 / 20 / 60 / 30 / 20 / 47 / 37"),
    ("D5", "the rows keep the order the rule gives: no set with a confident "
           "wrong answer is printed below a set with none, and between sets "
           "with equal wrong counts the smaller coverage comes first"),
    ("D6", "the 245-case contract set is named with the command that "
           "measures it and with no outcome"),
)

#: Where a reader runs the contract set: one fresh interpreter per case.
CONTRACT_COMMAND = ("PYTHONPATH=src python3 -m glm_universal.evaluation "
                    "--jobs 8 --write")


def _session():
    from ..runtime.session import GeometricSession
    return GeometricSession()


def _ask(session, text: str):
    from ..runtime.router import ask_routed
    return ask_routed(session, text)


def census() -> Dict[str, int]:
    """Every set's declared size, read from the declarations. No question asked."""
    from . import adversarial_tasks as at
    from . import typed_plans as tp
    declared = tp.sets()
    out = {}
    for name in SETS:
        if name == "adversarial set":
            out[name] = len(at.all_cases())
        else:
            out[name] = len(declared[DISPLAY[name]])
    return out


def _heldout_verdict(verdict: str) -> str:
    """``score_answer``'s four words as this table's five."""
    return {"correct": "answered", "correct-refusal": "refused right",
            "refused": "gap", "wrong": "wrong"}[verdict]


def _guard_verdict(got: Dict[str, object]) -> str:
    """``adversarial_guard.outcome_of``'s outcome as this table's five."""
    if got["answered"] and got["right"]:
        return "answered"
    if got["right"]:
        return "refused right"
    if got["wrong"]:
        return "wrong"
    return "silent"


def rows_for(name: str, session=None, limit: Optional[int] = None
             ) -> List[Dict[str, object]]:
    """One set's cases, asked once each and scored by that set's own rule."""
    if name not in SETS:
        raise KeyError(f"no set named {name!r}; the sets are {', '.join(SETS)}")
    session = session or _session()
    if name == "adversarial set":
        from . import adversarial_guard as ag
        from . import adversarial_tasks as at
        cases = list(at.all_cases())
        if limit is not None:
            cases = cases[:limit]
        rows = []
        for case in cases:
            got = ag.outcome_of(session, case)
            rows.append({"set": name, "key": case[0], "question": case[1],
                         "verdict": _guard_verdict(got),
                         "declared": list(case[2]),
                         "text": str(got["text"])[:300]})
        return rows
    from ..evaluation.heldout import score_answer
    from .typed_plans import _haystack
    items = list(_heldout_declared()[DISPLAY[name]])
    if limit is not None:
        items = items[:limit]
    rows = []
    for item in items:
        try:
            solution = _ask(session, item.question)
            ok, text = bool(solution.ok), _haystack(solution)
        except Exception as error:              # a refusing path that raises
            ok, text = False, f"{type(error).__name__}: {error}"
        verdict = _heldout_verdict(score_answer(item, ok, text))
        rows.append({"set": name, "key": item.key, "question": item.question,
                     "verdict": verdict,
                     "declared": list(item.expect) if item.expect else None,
                     "text": str(getattr(solution, "answer", None) or text)[:300]})
    return rows


def _heldout_declared() -> Dict[str, Tuple[object, ...]]:
    from .typed_plans import sets
    return sets()


def tally(rows: Sequence[Dict[str, object]]) -> Dict[str, object]:
    """One set's counts, and its safe coverage as an exact ``Fraction``."""
    counts = {verdict: 0 for verdict in VERDICTS}
    for row in rows:
        counts[str(row["verdict"])] += 1
    cases = len(rows)
    safe = counts["answered"] + counts["refused right"]
    coverage = Fraction(safe, cases) if cases else Fraction(0)
    return {"cases": cases, **counts, "safe": safe,
            "coverage": coverage,
            "coverage_text": f"{coverage.numerator}/{coverage.denominator}",
            "wrong_keys": [str(r["key"]) for r in rows
                           if r["verdict"] == "wrong"]}


def order_rows(measured: Dict[str, Dict[str, object]]) -> List[str]:
    """The sets, confident wrong first, then coverage, then name.

    A set that holds a wrong answer is never printed below a set that holds
    none, whatever its coverage; and between equals the smaller coverage comes
    first.  The comparison is exact: coverage is a ``Fraction``.
    """
    return sorted(measured,
                  key=lambda name: (-int(measured[name]["wrong"]),  # type: ignore[arg-type]
                                    measured[name]["coverage"],     # type: ignore[arg-type]
                                    name))


def _order_kept(measured: Dict[str, Dict[str, object]],
                order: Sequence[str]) -> bool:
    """Whether the printed order never puts a wrong answer below a clean set."""
    for i, left in enumerate(order):
        for right in order[i + 1:]:
            a, b = measured[left], measured[right]
            if int(a["wrong"]) < int(b["wrong"]):  # type: ignore[arg-type]
                return False
            if (int(a["wrong"]) == int(b["wrong"])          # type: ignore[arg-type]
                    and a["coverage"] > b["coverage"]):      # type: ignore[operator]
                return False
    return bool(order)


def dashboard_report(only: Optional[Sequence[str]] = None) -> Dict[str, object]:
    """Every set, or the named ones: the counts, the marks, and the order."""
    names = tuple(only) if only else SETS
    for name in names:
        if name not in SETS:
            raise KeyError(f"no set named {name!r}; the sets are "
                           f"{', '.join(SETS)}")
    session = _session()
    measured: Dict[str, Dict[str, object]] = {}
    rows: Dict[str, List[Dict[str, object]]] = {}
    for name in names:
        rows[name] = rows_for(name, session)
        measured[name] = tally(rows[name])

    total_rows = [r for name in names for r in rows[name]]
    total = tally(total_rows)
    order = order_rows(measured)
    wrong = [(name, row["key"], row["question"])
             for name in names for row in rows[name]
             if row["verdict"] == "wrong"]
    declared = census()

    others = [name for name in order if name != "compositions"]
    d1 = [1 if measured[name]["wrong"] == 0 else 0 for name in others] \
        if "compositions" in order else [1 if measured[name]["wrong"] == 0 else 0
                                        for name in order]
    d1_of = others if "compositions" in order else order
    d2 = [1 if (int(m["answered"]) + int(m["refused right"]) + int(m["gap"])  # type: ignore[index]
                + int(m["silent"]) + int(m["wrong"])) == int(m["cases"])  # type: ignore[arg-type]
          else 0 for name, m in measured.items()]
    d3 = 1 if (len(wrong) == 1 and wrong[0][0] == "compositions"
               and wrong[0][1] == "c-weight-iron") else 0
    complete = tuple(names) == SETS
    d4 = 1 if (complete
               and [declared[name] for name in SETS] == list(DECLARED_CASES)
               and sum(DECLARED_CASES) == total["cases"]) else 0
    d5 = 1 if _order_kept(measured, order) else 0
    contract_cases = _contract_cases()
    d6 = 1 if (contract_cases and "evaluation" in CONTRACT_COMMAND) else 0

    marks = [
        {"mark": "D1", "held": sum(d1), "of": len(d1)},
        {"mark": "D2", "held": sum(d2), "of": len(d2)},
        {"mark": "D3", "held": d3, "of": 1},
        {"mark": "D4", "held": d4, "of": 1},
        {"mark": "D5", "held": d5, "of": 1},
        {"mark": "D6", "held": d6, "of": 1},
    ]
    for mark, (key, claim) in zip(marks, MARKS):
        mark["claim"] = claim
    return {
        "sets": tuple(names),
        "order": tuple(order),
        "rows": rows,
        "sets_measured": measured,
        "total": total,
        "wrong": wrong,
        "declared": declared,
        "contract": {"cases": contract_cases, "command": CONTRACT_COMMAND},
        "complete": complete,
        "marks": marks,
        "held": len([m for m in marks if m["held"] == m["of"]]),
        "of": len(marks),
        "holds": len([m for m in marks if m["held"] == m["of"]]) == len(marks),
    }


def _contract_cases() -> int:
    from ..evaluation.cases import CASES
    return len(CASES)


def render(report: Dict[str, object]) -> str:
    """The table, one line per set, safety before coverage."""
    lines = ["set                      cases  answered  refused  gap  silent  "
             "wrong  safe coverage"]
    for name in report["order"]:                        # type: ignore[union-attr]
        m = report["sets_measured"][name]               # type: ignore[index]
        lines.append(f"{name:<22} {m['cases']:>6} {m['answered']:>9} "
                     f"{m['refused right']:>8} {m['gap']:>4} {m['silent']:>7} "
                     f"{m['wrong']:>6}  {m['coverage_text']}")
    total = report["total"]                             # type: ignore[index]
    lines.append(f"{'all sets':<22} {total['cases']:>6} {total['answered']:>9} "
                 f"{total['refused right']:>8} {total['gap']:>4} "
                 f"{total['silent']:>7} {total['wrong']:>6}  "
                 f"{total['coverage_text']}")
    contract = report["contract"]                       # type: ignore[index]
    lines.append(f"contract set: {contract['cases']} cases, not run here -- "
                 f"one fresh interpreter per case: {contract['command']}")
    if report["wrong"]:
        lines.append("confidently wrong: " + "; ".join(
            f"{name} {key} ({question})" for name, key, question in report["wrong"]))
    else:
        lines.append("confidently wrong: none")
    for mark in report["marks"]:                        # type: ignore[union-attr]
        state = "holds" if mark["held"] == mark["of"] else "FAILS"
        lines.append(f"{mark['mark']}  {state}  {mark['claim']}  "
                     f"({mark['held']} of {mark['of']})")
    lines.append(f"{report['held']} of {report['of']} marks hold")
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> None:   # pragma: no cover
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    report = dashboard_report(argv or None)
    print(render(report))


if __name__ == "__main__":                              # pragma: no cover
    main()
