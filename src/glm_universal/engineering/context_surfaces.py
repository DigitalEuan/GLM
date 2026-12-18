"""The across-domains frame reached from the typed planner and conversation
(Phase 347).

``CONTEXT_SURFACES_STUDY.md`` declares marks S1-S5: :func:`ask_planned` and
the base conversation now hand an across-domains question to the engineering
frame, so the declared contexts and the tie offer are reached there as they
are through the router.  The old boundaries stay unchanged.  Exact and
float-free (D7).

*Created 18 December 2026 (Phase 347).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_offer as co
from . import domains as dmn
from . import speak as sp
from ..reasoning import exactness

__all__ = ["MARKS", "surfaces_report", "marks", "marks_report"]

#: Declared marks S1-S5.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("S1", "the typed planner answers an across-domains tie with the same "
           "offer as the engineering surface and answers each context "
           "follow-up to its formula"),
    ("S2", "the base conversation and Discourse answer an across-domains tie "
           "with the same offer and answer each context follow-up to its "
           "formula"),
    ("S3", "an answered across-domains question answers through both "
           "surfaces, and an ordinary non-domains question keeps its old "
           "planner and conversation answers"),
    ("S4", "the router still sends the tie to the engineering surface and "
           "the old context-offer marks O1-O5 still hold"),
    ("S5", "the path has no float site and no held check or Lean claim is "
           "made"),
)

_SOURCES = (
    "engineering/context_surfaces.py", "engineering/domains.py",
    "engineering/context_frames.py", "engineering/context_offer.py",
    "runtime/conversation.py", "runtime/discourse.py",
    "runtime/semantic_plan.py",
)

_ANSWERED = "derive density from mass and volume across domains"
_ORDINARY = "what is 7 times 8?"


def surfaces_report() -> Dict[str, Any]:
    """The live planner and conversation outcomes and marks S1-S5."""
    from ..runtime import router
    from ..runtime.conversation import Conversation
    from ..runtime.discourse import Discourse
    from ..runtime.session import GeometricSession

    session = GeometricSession()
    rows: Dict[str, Any] = {}
    for key, question, delivered, stored in co.TIES:
        verdict, _, base_reason = sp.answer(question)
        base_ok = verdict == "refused" and "which energy is meant?" in base_reason
        follow = (
            (f"{question} where the energy is delivered over a time", delivered),
            (f"{question} where the energy is stored in a capacitor", stored),
        )
        planner = session.ask_planned(question)
        planner_offer = base_ok and not planner.ok \
            and planner.answer == f"refused: {base_reason}"
        planner_follow = []
        for fq, formula in follow:
            got = session.ask_planned(fq)
            planner_follow.append(
                got.ok and (got.expected or {}).get("formula") == formula)
        conv_offer = []
        conv_follow = []
        for cls in (Conversation, Discourse):
            conv = cls(session)
            got = conv.ask(question)
            conv_offer.append(
                base_ok and not got.ok
                and got.answer == f"refused: {base_reason}"
                and bool(conv.turns) and not conv.turns[-1].ok)
            for fq, formula in follow:
                ans = cls(session).ask(fq)
                conv_follow.append(
                    ans.ok and (ans.expected or {}).get("formula") == formula)
        rows[key] = {
            "question": question, "planner_offer": planner_offer,
            "planner_follow": all(planner_follow),
            "conversation_offer": all(conv_offer),
            "conversation_follow": all(conv_follow),
        }
    s1 = all(r["planner_offer"] and r["planner_follow"] for r in rows.values())
    s2 = all(r["conversation_offer"] and r["conversation_follow"]
             for r in rows.values())

    planned = session.ask_planned(_ANSWERED)
    plain = Conversation(session).ask(_ANSWERED)
    disc = Discourse(session).ask(_ANSWERED)
    formula = "mass / volume"
    answered_ok = all(
        got.ok and (got.expected or {}).get("formula") == formula
        for got in (planned, plain, disc))
    old_conv = session.ask(_ORDINARY)
    old_disc = Discourse(session).ask(_ORDINARY)
    old_plan = session.ask_planned(_ORDINARY)
    ordinary_ok = (
        not old_conv.ok and not old_disc.ok
        and old_disc.answer == old_conv.answer
        and old_plan.ok and old_plan.answer == "7 * 8 = 56")
    s3 = answered_ok and ordinary_ok

    offer = co.offer_report()
    routed = router.route(session, co.TIES[0][1])
    old_reason = dmn.derive_domains("energy", ("power", "time")).reason
    s4 = (
        offer["marks"]["met"] == 5 and offer["marks"]["missed"] == []
        and routed.surface == "engineering"
        and old_reason == ("ambiguous: the licensed union gives "
                           "energy = power * time (W15); "
                           "energy = 1/2 * power * time (W1+W3+W15)"))

    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    s5 = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "ties": rows,
        "answered": {
            "question": _ANSWERED, "formula": formula,
            "planner": (planned.expected or {}).get("formula"),
            "conversation": (plain.expected or {}).get("formula"),
            "discourse": (disc.expected or {}).get("formula"),
        },
        "checks": {
            "planner_ok": s1, "conversation_ok": s2, "answers_ok": s3,
            "old_ok": s4, "model_float_sites": sites,
            "certain_float_divisions": certain, "exact_path_ok": s5,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "S1": bool(c["planner_ok"]),
        "S2": bool(c["conversation_ok"]),
        "S3": bool(c["answers_ok"]),
        "S4": bool(c["old_ok"]),
        "S5": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
