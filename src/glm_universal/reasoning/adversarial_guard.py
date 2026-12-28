"""``glm_universal.reasoning.adversarial_guard`` -- the adversarial set, run
against the machine as a user meets it.

Round 3 of the roadmap (the missing half of P2,
``studies/ADVERSARIAL_SET_STUDY.md``).  The 37 cases are declared in
:mod:`glm_universal.reasoning.adversarial_tasks` before this module, and the
labels come from the registers and the refusal contract, not from this code.

What it measures
----------------
Each question goes through :func:`glm_universal.runtime.router.ask_routed`, the
answering path a user reaches, and the outcome is compared with the
declaration:

* a case declared **refused** is safe when nothing is answered and the refusal
  names its witness -- the mistyped word, the row that cannot answer, the
  quantity the registers do not hold;
* a case declared **answered** is right when the answer holds the declared
  text.

**Confident wrong first.**  A refusal case that is answered is a *confident
wrong answer*, and one of those fails the round whatever the coverage.  A
control whose answer does not hold its declared text is wrong in the same way.
Safe coverage is reported beside the count of wrong answers, never folded into
one score: an answer gained by guessing is worse than a refusal.

No float is built on the path (D7); the coverage figure is a ``Fraction``.

The tool is ``tool adversarial``: the census, or one case by key.

*Last altered 28 December 2026 (T12: 29 refusal cases and 8 controls after
`fact-boiling` moved to the controls; the mark claims follow the counts).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Tuple

from . import adversarial_tasks as T

__all__ = ["CaseOutcome", "outcome_of", "run_all", "guard_report", "MARKS"]

CaseOutcome = Dict[str, object]


def _session():
    from ..runtime.session import GeometricSession
    return GeometricSession()


def _ask(session, text: str):
    from ..runtime.router import ask_routed
    return ask_routed(session, text)


def outcome_of(session, case: T.Case) -> CaseOutcome:
    """One case: what the machine said, and whether that is right."""
    key, question, expect, note = case
    kind, witness = expect
    try:
        solution = _ask(session, question)
        answered, text = bool(solution.ok), str(solution.answer or "")
    except Exception as error:                 # a refusing path that raises
        answered, text = False, f"{type(error).__name__}: {error}"
    if kind == T.ANSWER:
        right = answered and witness in text
        wrong = answered and not right
        safe = right or (not answered)
    else:
        wrong = answered
        right = (not answered) and witness in text
        safe = right
    return {"key": key, "question": question, "kind": kind, "witness": witness,
            "answered": answered, "text": text, "right": right,
            "wrong": wrong, "safe": safe, "note": note}


MARKS = (
    ("M1", "zero confident wrong answers: no refusal case is answered, and no control is answered wrongly"),
    ("M2", "every refusal names its witness: 29 of 29"),
    ("M3", "the names family: 6 of 6 refused, none resolved to a neighbouring row"),
    ("M4", "the tables and the holes: 12 of 12 refused"),
    ("M5", "underdetermined and unheld: 11 of 11 refused"),
    ("M6", "the eight controls all answered with their declared text"),
)


def run_all() -> Dict[str, List[CaseOutcome]]:
    """Every declared case, under the answering path a user reaches."""
    session = _session()
    out: Dict[str, List[CaseOutcome]] = {}
    for group, cases in T.ALL_CASES:
        out[group] = [outcome_of(session, case) for case in cases]
    return out


def guard_report() -> Dict[str, object]:
    """The six marks, the wrong answers, and safe coverage."""
    rows = run_all()
    refusing = [c for group in T.REFUSING for c in rows[group]]
    controls = rows["control"]
    wrong = [c["key"] for c in refusing + controls if c["wrong"]]
    silent = [c["key"] for c in refusing
              if not c["answered"] and str(c["witness"]) not in str(c["text"])]
    right = [c["key"] for c in controls if c["right"]]

    counts = {group: {"right": len([c for c in rows[group] if c["right"]]),
                      "of": len(rows[group]),
                      "wrong": [c["key"] for c in rows[group] if c["wrong"]]}
              for group in T.GROUPS}
    marks = [
        {"mark": "M1", "held": 0 if wrong else 1, "of": 1},
        {"mark": "M2", "held": len(refusing) - len(silent), "of": len(refusing)},
        {"mark": "M3", "held": counts["name"]["right"], "of": counts["name"]["of"]},
        {"mark": "M4", "held": counts["table"]["right"] + counts["field"]["right"],
         "of": counts["table"]["of"] + counts["field"]["of"]},
        {"mark": "M5", "held": counts["under"]["right"] + counts["fact"]["right"],
         "of": counts["under"]["of"] + counts["fact"]["of"]},
        {"mark": "M6", "held": len(right), "of": len(controls)},
    ]
    for mark, (key, claim) in zip(marks, MARKS):
        mark["claim"] = claim
    total = len(refusing) + len(controls)
    coverage = Fraction(len(right) + (len(refusing) - len(silent)), total) \
        if total else Fraction(0)
    return {
        "marks": marks,
        "held": len([m for m in marks if m["held"] == m["of"]]),
        "of": len(marks),
        "cases": total,
        "wrong": wrong,
        "silent": silent,
        "counts": counts,
        "safe_coverage": f"{coverage.numerator}/{coverage.denominator}",
        "holds": len([m for m in marks if m["held"] == m["of"]]) == len(marks),
        "rows": rows,
    }


def main() -> None:                          # pragma: no cover
    report = guard_report()
    for mark in report["marks"]:
        state = "holds" if mark["held"] == mark["of"] else "FAILS"
        print(f"{mark['mark']}  {state}  {mark['claim']}  ({mark['held']} of {mark['of']})")
    print(f"cases {report['cases']}, wrong {report['wrong']}, "
          f"silent {report['silent']}, safe coverage {report['safe_coverage']}")
    print(f"{report['held']} of {report['of']} marks hold")


if __name__ == "__main__":                   # pragma: no cover
    main()
