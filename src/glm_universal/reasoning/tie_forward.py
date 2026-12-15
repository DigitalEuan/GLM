"""``glm_universal.reasoning.tie_forward`` -- the tie-forward round's
measurement over :mod:`glm_universal.reasoning.tie_forward_tasks`.

The layer itself is :class:`glm_universal.reasoning.dialogue_state.Dialogue`;
this module runs the 24 declared dialogues under the layer with set
operations on and off, matches every case against its declaration, and adds
the old 30-dialogue marks as the control (T6).
"""

from __future__ import annotations

from typing import Dict, List, Sequence

from ..runtime.conversation import FollowUpError
from ..runtime.session import GeometricSession
from . import dialogue_state as DS
from . import tie_forward_tasks as T

__all__ = [
    "outcome_of", "run_all", "tie_forward_report", "render_tie_forward",
]

MARKS = (
    ("T1", "many",
     "6 of 6 describe-many dialogues return every declared row in set order"),
    ("T2", "each",
     "6 of 6 field-of-each dialogues name present exact values and absent rows, or refuse field-absent"),
    ("T3", "present-extremum",
     "6 of 6 extremum-over-present dialogues name the exact winner(s) and omitted rows, or refuse field-absent"),
    ("T4", "guard",
     "6 of 6 guard dialogues: ask stays an ask, single-row set ops refuse, refusal carries, old tie column holds"),
)


def outcome_of(layer, turns: Sequence[str]) -> Dict[str, object]:
    """What the last turn of ``turns`` comes to, in the declared vocabulary."""
    solution, error = None, None
    for text in turns:
        try:
            solution, error = layer.ask(text), None
        except FollowUpError as caught:
            solution, error = None, caught
    if error is not None:
        carried = getattr(error, "carried", None)
        return {"outcome": ("carry", carried) if carried else
                ("refuse", error.reason),
                "detail": str(error), "reason": error.reason}
    if solution.kind == "clarify":
        return {"outcome": ("ask", tuple(solution.payload["candidates"])),
                "detail": solution.answer}
    if solution.kind == "combine":
        return {"outcome": ("sum", solution.payload["total"]),
                "detail": solution.answer}
    if solution.kind == "column":
        return {"outcome": ("column", tuple(solution.payload["members"])),
                "detail": solution.answer}
    if solution.kind == "describe-many":
        return {"outcome": ("many", tuple(solution.payload["members"])),
                "detail": solution.answer}
    if solution.kind == "field-of-each":
        present = tuple((row, exact)
                        for row, exact in solution.payload["present"])
        absent = tuple(solution.payload["absent"])
        return {"outcome": ("each", (present, absent)),
                "detail": solution.answer}
    if solution.kind == "extremum-over-present":
        want = (solution.payload["end"], solution.payload["field"],
                solution.payload["exact"],
                tuple(solution.payload["winners"]),
                tuple(solution.payload["omitted"]))
        return {"outcome": ("present-extremum", want),
                "detail": solution.answer}
    turn = layer.turns[-1]
    if not solution.ok:
        return {"outcome": ("refuse", "unlicensed"),
                "detail": solution.answer}
    name = turn.binding.name if turn.binding is not None else "whole"
    return {"outcome": ("answer", name), "detail": solution.answer}


def _matches(expect, got: Dict[str, object], detail: str) -> bool:
    kind, want, words = expect
    outcome = got["outcome"]
    if kind == "carry":
        return (outcome[0] == "carry" and outcome[1] == want
                and want in str(detail))
    if kind == "refuse":
        if outcome[0] != "refuse" or outcome[1] != want:
            return False
        return all(word in str(detail) for word in words)
    if kind == "ask":
        return outcome[0] == "ask" and tuple(outcome[1]) == tuple(want)
    if kind == "column":
        return outcome[0] == "column" and tuple(outcome[1]) == tuple(want)
    if kind in ("many", "each", "present-extremum"):
        return outcome[0] == kind and outcome[1] == want
    return outcome[0] == kind and outcome[1] == want


def _names(case: Dict[str, object]) -> bool:
    """Does an answer name what it reports, and a refusal/ask name its subject?"""
    kind, want, words = case["expect"]
    detail = str(case["detail"])
    if kind == "refuse":
        return all(word in detail for word in words)
    if kind == "carry":
        return want in detail
    if kind == "ask":
        return all(name in detail for name in want)
    if kind == "many":
        return all(name in detail for name in want)
    if kind == "each":
        present, absent = want
        return (all(row in detail for row, _exact in present)
                and all(row in detail for row in absent))
    if kind == "present-extremum":
        _end, _field, _exact, winners, omitted = want
        return (all(row in detail for row in winners)
                and all(row in detail for row in omitted))
    return True


def _session():
    return GeometricSession()


def run_all(session=None) -> Dict[str, List[Dict[str, object]]]:
    session = session or _session()
    out: Dict[str, List[Dict[str, object]]] = {}
    for group, cases in T.ALL_CASES:
        rows = []
        for key, turns, expect, note in cases:
            got = outcome_of(DS.Dialogue(session), turns)
            before = outcome_of(DS.Dialogue(session, set_ops=False), turns)
            rows.append({
                "key": key, "group": group, "turns": turns, "expect": expect,
                "got": got["outcome"], "detail": str(got["detail"]),
                "ok": _matches(expect, got, str(got["detail"])),
                "before": before["outcome"],
                "before_detail": str(before["detail"]),
                "before_ok": _matches(expect, before, str(before["detail"])),
                "note": note})
        out[group] = rows
    return out


def tie_forward_report(session=None) -> Dict[str, object]:
    """The four group marks, the confident-wrong count, and the control."""
    rows = run_all(session)
    marks = []
    for key, group, claim in MARKS:
        cases = rows[group]
        bad = [c["key"] for c in cases if not c["ok"]]
        marks.append({"mark": key, "group": group, "claim": claim,
                      "held": len(cases) - len(bad), "of": len(cases),
                      "misses": bad})
    every = [c for group in T.GROUPS for c in rows[group]]
    wrong = [c["key"] for c in every
             if not c["ok"]
             and c["expect"][0] in ("answer", "column", "many", "each",
                                    "present-extremum")]
    silent = [c["key"] for c in every if not _names(c)]
    new_cases = [c for group in T.NEW_GROUPS for c in rows[group]]
    guard_cases = [c for group in T.GUARD_GROUP for c in rows[group]]
    before_new = [c for c in new_cases if c["before_ok"]]
    guard_moved = [c["key"] for c in guard_cases if not c["ok"]]
    old = DS.dialogue_report()
    control = {
        "new_as_declared": len(before_new),
        "new_cases": len(new_cases),
        "guard_cases": len(guard_cases),
        "guard_moved": guard_moved,
        "old_cases": old["cases"],
        "old_marks": old["held"],
        "old_of": old["of"],
        "old_wrong": old["wrong"],
        "old_silent": old["silent"],
        "held": (not before_new and not guard_moved
                 and old["cases"] == 30
                 and old["held"] == old["of"] and old["holds"]
                 and not old["wrong"] and not old["silent"]),
    }
    held = [m for m in marks if m["held"] != m["of"]]
    return {
        "marks": marks, "held": len(marks) - len(held), "of": len(marks),
        "cases": len(every),
        "wrong": wrong,
        "silent": silent,
        "control": control,
        "rows": rows,
        "holds": (not held and not wrong and not silent and control["held"]),
    }


def render_tie_forward(key: str) -> str:
    """One declared tie-forward dialogue, turn by turn, as text."""
    session = _session()
    case = next((c for c in T.all_cases() if c[0] == key), None)
    if case is None:
        return f"no tie-forward dialogue named {key!r}"
    _key, turns, expect, note = case
    layer = DS.Dialogue(session)
    lines = [f"tie-forward {key} ({note})"]
    for text in turns:
        try:
            solution = layer.ask(text)
            lines.append(f"  {text!r} -> {solution.kind}: {solution.answer}")
        except FollowUpError as error:
            lines.append(f"  {text!r} -> refused {error.reason}: {error}")
    got = outcome_of(DS.Dialogue(session), turns)
    lines.append(f"declared {expect[0]} {expect[1]!r}; got {got['outcome']!r}")
    return "\n".join(lines)


def main() -> None:                             # pragma: no cover
    report = tie_forward_report()
    for mark in report["marks"]:
        state = "holds" if mark["held"] == mark["of"] else "FAILS"
        print(f"{mark['mark']}  {state}  {mark['claim']}")
        if mark["misses"]:
            print(f"    {mark['misses']}")
    print(f"cases {report['cases']}, wrong {report['wrong']}, "
          f"silent {report['silent']}")
    print(f"control {report['control']}")
    print(f"{report['held']} of {report['of']} marks hold")


if __name__ == "__main__":                       # pragma: no cover
    main()
