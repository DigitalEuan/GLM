"""The engineering surface's column 3 in the evidence model (Phase 552).

``EVIDENCE_ENGINEERING_COLUMN3_STUDY.md`` wires the engineering surface into
the column-3 path of Phase 551: an answered engineering solution carries its
column-2 working and a column-3 replay script in its payload, and
``runtime/evidence.py`` reads that script, so the result is ``checkable``
without replay and ``certified`` with ``replayed=True`` when the script
verifies.  A refused engineering answer stays ``refused`` with ``replayed``
None.  This module reads those marks G1-G4.  Exact and float-free (D7).

*Created 31 December 2026 (Phase 552).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import evidence as evm
from . import router
from .session import GeometricSession
from ..reasoning import exactness

__all__ = ["QUESTIONS", "REFUSED_QUESTION", "MARKS", "marks", "marks_report",
           "engineering_column3_report"]

#: The answered engineering questions the report reads: one per frame
#: (domains, derive, phasor).
QUESTIONS: Tuple[Tuple[str, str], ...] = (
    ("domains", "derive energy from mass and velocity across domains where "
                "the energy is the kinetic energy of a moving body"),
    ("derive", "derive power from voltage and resistance"),
    ("phasor", "what is the active power of 10 volts rms across an "
               "impedance of 2 + 2j ohm"),
)

#: An engineering question its frame reads and refuses.
REFUSED_QUESTION = ("derive energy from power and time across domains where "
                    "the energy is warm")

#: Declared marks G1-G4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("G1", "the engineering payloads of the three frames carry column 2 and "
           "a column-3 replay script"),
    ("G2", "without replay their answered results are checkable with "
           "replayed None; answers do not move and a refusal stays refused"),
    ("G3", "with replay their answered results run the script, verify and "
           "are certified"),
    ("G4", "a mutated engineering column-3 script fails replay; the old "
           "result-model check holds and the path has no float site"),
)

_SOURCES = ("runtime/evidence.py", "engineering/speak.py",
            "runtime/evidence_column3_engineering.py")


def _row(result: evm.Result) -> Dict[str, Any]:
    return {
        "status": result.status,
        "surface": result.surface,
        "answer": result.answer,
        "boundary": result.boundary,
        "replayed": result.replayed,
    }


def engineering_column3_report() -> Dict[str, Any]:
    """The live engineering payload scripts, plain and replayed results
    and G1-G4."""
    session = GeometricSession()
    routes = {name: router.route(session, text) for name, text in QUESTIONS}
    refused = router.route(session, REFUSED_QUESTION)
    solutions = {name: router.route(session, text).solution
                 for name, text in QUESTIONS}

    carries: Dict[str, Any] = {}
    plain: Dict[str, Any] = {}
    replayed_rows: Dict[str, Any] = {}
    c1 = c2 = c3 = True
    for name, text in QUESTIONS:
        routed = routes[name]
        sol = solutions[name]
        payload = (getattr(sol, "payload", None) or {})
        has_column2, script = evm._payload_column3("engineering", payload)
        carries[name] = {"surface": routed.surface,
                         "kind": getattr(sol, "kind", ""),
                         "answered": routed.answered,
                         "column2": has_column2,
                         "script_chars": len(script)}
        c1 = c1 and routed.surface == "engineering" and routed.answered \
            and has_column2 and len(script) > 0
        r0 = evm.from_routed(text, routed, replay=False)
        plain[name] = _row(r0)
        c2 = c2 and r0.answered and r0.replayed is None \
            and r0.boundary == "checkable" and r0.answer == routed.text
        r1 = evm.from_routed(text, routed, replay=True)
        replayed_rows[name] = _row(r1)
        c3 = c3 and r1.replayed is True and r1.boundary == "certified" \
            and r1.answer == routed.text

    refused_row = _row(evm.from_routed(REFUSED_QUESTION, refused, replay=False))
    plain["refused"] = refused_row
    c2 = c2 and refused_row["status"] == "refused" \
        and refused_row["boundary"] == "refused" \
        and refused_row["replayed"] is None

    sol = solutions["derive"]
    script = str((getattr(sol, "payload", None) or {}).get("column3", ""))
    mutated = script.replace(repr(str(sol.expected.get("formula", ""))),
                             repr("a mutant formula"))
    mutant_verdict = evm._replay_column3("engineering", mutated)
    broken_verdict = evm._replay_column3("engineering", "assert False\n")
    solution = session.ask("trilinear 127 432 463")
    tri = evm.from_solution("trilinear 127 432 463", solution, replay=True)
    old_ok = tri.replayed is True and tri.boundary == "certified" \
        and len(evm.FIELDS) == 11

    root = Path(__file__).resolve().parent.parent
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
        "questions": [name for name, _ in QUESTIONS],
        "carries": carries,
        "plain": plain,
        "replays": replayed_rows,
        "mutant": {"engineering_mutated_verdict": mutant_verdict,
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
        "G1": bool(c["carries_ok"]),
        "G2": bool(c["plain_ok"]),
        "G3": bool(c["replays_ok"]),
        "G4": bool(c["mutant_old_exact_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
