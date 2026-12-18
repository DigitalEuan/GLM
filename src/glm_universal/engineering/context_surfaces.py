"""The across-domains frame reached from the typed planner and conversation
(Phase 347).

``CONTEXT_SURFACES_STUDY.md`` declares marks S1-S5: :func:`ask_planned` and
the base conversation now hand an across-domains question to the engineering
frame, so the declared contexts and the tie offer are reached there as they
are through the router.  The old boundaries stay unchanged.  Exact and
float-free (D7).

*Created 18 December 2026 (Phase 347).*

*Last altered 18 December 2026 (Phase 348 review: the report compares each
surface with ``ask_engineering``, uses the offered follow-up questions in the
same conversation, checks every declared tie through the router, and covers
the full path in the float-site check).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_frames as cf
from . import context_offer as co
from . import domains as dmn
from ..reasoning import exactness

__all__ = ["MARKS", "surfaces_report", "marks", "marks_report"]

#: Declared marks S1-S5.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("S1", "the typed planner answers an across-domains tie with the same "
           "offer as the engineering surface and answers each offered "
           "context follow-up to its formula"),
    ("S2", "the base conversation and Discourse answer an across-domains tie "
           "with the same offer and answer each offered context follow-up "
           "to its formula"),
    ("S3", "an answered across-domains question answers through the planner, "
           "conversation and Discourse, and an ordinary non-domains question "
           "keeps its old planner and conversation answers"),
    ("S4", "the router sends every declared tie to the engineering surface "
           "with the same offer, and the old context-offer marks O1-O5 still "
           "hold"),
    ("S5", "the path has no float site and no held check or Lean claim is "
           "made"),
)

_SOURCES = (
    "engineering/context_surfaces.py", "engineering/domains.py",
    "engineering/context_frames.py", "engineering/context_offer.py",
    "engineering/speak.py", "language/descriptions.py",
    "language/build.py", "language/question.py",
    "runtime/conversation.py", "runtime/discourse.py",
    "runtime/router.py", "runtime/semantic_plan.py", "runtime/session.py",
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
    eng_answers: Dict[str, str] = {}
    for key, question, delivered, stored in co.TIES:
        read = dmn.read_question(question)
        offer = None
        if read is not None and read[2] is None:
            offer = cf.tie_offer(read[0], read[1])
        follow = tuple(
            (str(o["question"]), str(o["formula"]))
            for o in ((offer or {}).get("options") or ()))
        follow_ok = tuple(f for _, f in follow) == (delivered, stored)
        eng = session.ask_engineering(question)
        eng_answers[key] = eng.answer
        offer_ok = not eng.ok and "which energy is meant?" in eng.answer
        planner = session.ask_planned(question)
        planner_offer = (follow_ok and offer_ok and not planner.ok
                         and planner.answer == eng.answer)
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
                follow_ok and offer_ok and not got.ok
                and got.answer == eng.answer
                and bool(conv.turns) and not conv.turns[-1].ok)
            for fq, formula in follow:
                ans = conv.ask(fq)
                conv_follow.append(
                    ans.ok and (ans.expected or {}).get("formula") == formula)
        rows[key] = {
            "question": question, "follow_up_ok": follow_ok,
            "planner_offer": planner_offer,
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
    old_base = session.ask(_ORDINARY)
    old_conv = Conversation(session).ask(_ORDINARY)
    old_disc = Discourse(session).ask(_ORDINARY)
    old_plan = session.ask_planned(_ORDINARY)
    ordinary_ok = (
        not old_base.ok and not old_conv.ok and not old_disc.ok
        and old_conv.answer == old_base.answer
        and old_disc.answer == old_base.answer
        and old_plan.ok and old_plan.answer == "7 * 8 = 56")
    s3 = answered_ok and ordinary_ok

    offer = co.offer_report()
    routed_ok = True
    for key, question, _delivered, _stored in co.TIES:
        routed = router.route(session, question)
        routed_ok = routed_ok and (
            routed.surface == "engineering" and not routed.answered
            and routed.text == eng_answers[key])
    old_reason = dmn.derive_domains("energy", ("power", "time")).reason
    s4 = (
        offer["marks"]["met"] == 5 and offer["marks"]["missed"] == []
        and routed_ok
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
            "old_ok": s4, "router_ok": routed_ok,
            "model_float_sites": sites,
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
