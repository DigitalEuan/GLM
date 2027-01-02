"""Column 3 of the frames, reverse and Python surfaces in the evidence model (Phase 551).

``EVIDENCE_COLUMN3_STUDY.md`` wires into ``runtime/evidence.py`` the column-3
script that the frames, reverse and Python surfaces already carry.  An
answered result of these three surfaces is ``checkable`` without replay and
``certified`` with ``replayed=True`` when its script verifies; the answer and
every other field do not move.  A refused verdict stays ``refused`` with
``replayed=None``.  This module reads those marks C1-C4.  Exact and
float-free (D7).

*Created 31 December 2026 (Phase 551).*

*Last altered 31 December 2026 (Phase 552: the engineering surface is wired
in `runtime/evidence_column3_engineering.py`; this module's three surfaces,
pins and checks are unchanged).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import evidence as evm
from . import router
from .session import GeometricSession
from ..reasoning import exactness

__all__ = ["SURFACES", "PYTHON_QUESTION", "REVERSE_QUESTION", "MARKS",
           "marks", "marks_report", "column3_report"]

#: The three surfaces Phase 551 wires; the engineering surface follows in
#: Phase 552 (`runtime/evidence_column3_engineering`).
SURFACES: Tuple[str, ...] = ("frames", "python", "reverse")

PYTHON_QUESTION = "2 + 2"
REVERSE_QUESTION = "say: 2 + 3"

#: Declared marks C1-C4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("C1", "the frames, reverse and Python payloads carry their column-3 "
           "script and column 2"),
    ("C2", "without replay their answered results are checkable with "
           "replayed None; answers do not move and a refusal stays refused"),
    ("C3", "with replay their answered results run the script, verify and "
           "are certified"),
    ("C4", "a mutated Python column-3 script fails replay; the old "
           "result-model check holds and the path has no float site"),
)

_SOURCES = ("evidence.py", "evidence_column3.py")


def _row(result: evm.Result) -> Dict[str, Any]:
    return {
        "status": result.status,
        "surface": result.surface,
        "answer": result.answer,
        "boundary": result.boundary,
        "replayed": result.replayed,
    }


def column3_report() -> Dict[str, Any]:
    """The live payload scripts, plain and replayed results and C1-C4."""
    from ..evaluation import question_set_b_cases as qc
    from ..reasoning import python_speech as ps

    session = GeometricSession()
    questions = {
        "frames": qc.set_b()[0].query,
        "python": PYTHON_QUESTION,
        "reverse": REVERSE_QUESTION,
    }
    routes = {name: router.route(session, text)
              for name, text in questions.items()}
    refused_q = qc.set_b()[1].query
    refused = router.route(session, refused_q)

    carries: Dict[str, Any] = {}
    plain: Dict[str, Any] = {}
    replayed_rows: Dict[str, Any] = {}
    c1 = c2 = c3 = True
    for name in SURFACES:
        routed = routes[name]
        surface = routed.surface
        has_column2, script = evm._payload_column3(surface, routed.payload)
        carries[name] = {"surface": surface, "answered": routed.answered,
                         "column2": has_column2, "script_chars": len(script)}
        c1 = c1 and surface == name and routed.answered and has_column2 \
            and len(script) > 0
        r0 = evm.from_routed(questions[name], routed, replay=False)
        plain[name] = _row(r0)
        c2 = c2 and r0.answered and r0.replayed is None \
            and r0.boundary == "checkable" and r0.answer == routed.text
        r1 = evm.from_routed(questions[name], routed, replay=True)
        replayed_rows[name] = _row(r1)
        c3 = c3 and r1.replayed is True and r1.boundary == "certified" \
            and r1.answer == routed.text

    refused_row = _row(evm.from_routed(refused_q, refused, replay=False))
    plain["refused"] = refused_row
    c2 = c2 and refused_row["status"] == "refused" \
        and refused_row["boundary"] == "refused" \
        and refused_row["replayed"] is None

    mutated = ps.mutated_script(routes["python"].payload)
    mutant_verdict = evm._replay_column3("python", mutated)
    broken_verdict = evm._replay_column3("python", "assert False\n")
    solution = session.ask("trilinear 127 432 463")
    tri = evm.from_solution("trilinear 127 432 463", solution, replay=True)
    old_ok = tri.replayed is True and tri.boundary == "certified" \
        and len(evm.FIELDS) == 11

    root = Path(__file__).resolve().parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    exact_path_ok = sites == {} and certain == ()

    c4 = mutant_verdict is False and broken_verdict is False and old_ok \
        and exact_path_ok

    report: Dict[str, Any] = {
        "surfaces": list(SURFACES),
        "carries": carries,
        "plain": plain,
        "replays": replayed_rows,
        "mutant": {"python_mutated_verdict": mutant_verdict,
                   "broken_script_verdict": broken_verdict},
        "checks": {
            "carries_ok": c1,
            "plain_ok": c2,
            "replays_ok": c3,
            "mutant_old_exact_ok": c4,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
            "exact_path_ok": exact_path_ok,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "C1": bool(c["carries_ok"]),
        "C2": bool(c["plain_ok"]),
        "C3": bool(c["replays_ok"]),
        "C4": bool(c["mutant_old_exact_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
