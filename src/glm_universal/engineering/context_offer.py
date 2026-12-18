"""Declared contexts offered at a domains derivation tie (Phase 343).

``CONTEXT_OFFER_STUDY.md`` puts the offer of the declared context phrases at
an ambiguity tie: ``engineering.context_frames.tie_offer`` names the question
(``which energy is meant?``) and the context phrases that resolve the tie, and
``engineering.domains.frame_domains`` appends that offer to its refusal.  This
module reads the marks O1-O5.

*Created 18 December 2026 (Phase 343).*

*Last altered 18 December 2026 (Phase 344 review: every choice is a full
across-domains follow-up question, checked to answer to the formula it
names; join contexts are offered when they resolve a tie).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_couplings as cc
from . import context_frames as cf
from . import context_frames_study as cfs
from . import context_reading as cr
from . import domains as dmn
from . import speak as sp
from ..reasoning import exactness

__all__ = ["TIES", "MARKS", "marks", "marks_report", "offer_report"]

#: The declared ambiguity ties: ``(key, question, delivered_formula,
#: capacitor_formula)``.
TIES: Tuple[Tuple[str, str, str, str], ...] = (
    ("d16", "derive energy from power and time across domains",
     "power * time", "1/2 * power * time"),
    ("d17", "derive power from energy and time across domains",
     "energy / time", "2 * energy / time"),
    ("t-energy-charge", "derive energy from charge and voltage across domains",
     "charge * voltage", "1/2 * charge * voltage"),
    ("t-energy-capacitance",
     "derive energy from capacitance and voltage across domains",
     "capacitance * voltage^2", "1/2 * capacitance * voltage^2"),
    ("t-time", "derive time from energy and power across domains",
     "energy / power", "2 * energy / power"),
)

#: Declared marks O1-O5.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("O1", "an ambiguous derivation tie asks which quantity is meant and offers "
           "full across-domains follow-up questions for the declared contexts "
           "that resolve it, keeping the old reason as a prefix"),
    ("O2", "each offered context phrase and its follow-up question resolve the "
           "tie to the formula it names, and no non-resolving context is "
           "offered"),
    ("O3", "the old answers, probes and coupling and reading marks still hold"),
    ("O4", "no offer appears for an answered question, a no-found refusal or "
           "a question already carrying a context; the core refusal is "
           "unchanged"),
    ("O5", "the path has no float site and no held check or Lean claim is "
           "made"),
)

_SOURCES = (
    "engineering/domains.py",
    "engineering/context_frames.py",
    "engineering/context_offer.py",
    "engineering/speak.py",
    "language/descriptions.py",
    "language/build.py",
    "language/question.py",
)


def offer_report() -> Dict[str, Any]:
    """The live offers, old answers and marks O1-O5."""
    rows: Dict[str, Any] = {}
    for key, question, delivered, stored in TIES:
        read = dmn.read_question(question)
        if read is None:
            rows[key] = {"question": question, "read": False}
            continue
        target, inputs, where = read
        base = dmn.derive_domains(target, inputs)
        verdict, got, reason = sp.answer(question)
        offer = cf.tie_offer(target, inputs, base)
        options = offer["options"] if offer is not None else ()
        asked = (
            offer is not None
            and offer["question"] == "which energy is meant?"
            and offer["quantity"] == "energy"
            and verdict == "refused" and got is None
            and reason == offer["text"]
            and reason.startswith(base.reason + "; ")
        )
        wanted = (
            ("energy-delivered", "the energy is delivered over a time",
             delivered),
            ("energy-stored-capacitor", "the energy is stored in a capacitor",
             stored),
        )
        options_ok = tuple(
            (o["context"], o["phrase"], o["formula"]) for o in options
        ) == wanted
        questions_ok = options_ok and all(
            (lambda got: got[0] == "answered" and got[1] is not None
             and got[1].values.get("formula") == o["formula"])(
                sp.answer(o.get("question", "")))
            for o in options
        )
        resolves = questions_ok and all(
            (lambda ans: ans.answered and ans.formula == o["formula"])(
                cf.derive_in_context(target, inputs, o["phrase"]))
            for o in options
        )
        rows[key] = {
            "question": question, "read": True, "asked": asked,
            "question_text": offer["question"] if offer is not None else "",
            "reason": reason, "options_ok": options_ok,
            "questions_ok": questions_ok, "resolves": resolves,
        }
    o1 = all(row.get("asked") for row in rows.values())
    o2 = all(row.get("options_ok") and row.get("questions_ok")
             and row.get("resolves") for row in rows.values())

    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    couples = cc.couplings_report()["marks"]
    reading = cr.reading_report()["marks"]
    old_ok = (
        written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values())
        and couples["met"] == 5 and couples["missed"] == []
        and reading["met"] == 4 and reading["missed"] == []
    )

    plain = dmn.derive_domains("energy", ("power", "time"))
    no_found = dmn.derive_domains("angular_frequency", ("power", "torque"))
    answered = dmn.frame_domains("derive density from mass and volume "
                                 "across domains")
    warm = sp.answer("derive energy from power and time across domains where "
                     "the energy is warm")
    context_answer = sp.answer("derive energy from power and time across "
                               "domains where the energy is delivered over a "
                               "time")
    no_found_reason = no_found.text()[len("refused: "):]
    o4 = (
        cf.tie_offer("density", ("mass", "volume")) is None
        and cf.tie_offer("angular_frequency", ("power", "torque")) is None
        and answered is not None
        and answered.values.get("formula") == "mass / volume"
        and plain.reason == (
            "ambiguous: the licensed union gives energy = power * time (W15); "
            "energy = 1/2 * power * time (W1+W3+W15)")
        and no_found_reason.startswith(
            "no union of the declared wheels derives angular_frequency")
        and "which " not in no_found_reason
        and warm[0] == "refused" and "which " not in warm[2]
        and context_answer[0] == "answered"
        and context_answer[1] is not None
        and context_answer[1].values.get("formula") == "power * time"
    )

    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    o5 = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "ties": rows,
        "checks": {
            "tie_offers_ok": o1,
            "resolution_ok": o2,
            "old_ok": old_ok,
            "boundaries_ok": o4,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
            "exact_path_ok": o5,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "O1": bool(c["tie_offers_ok"]),
        "O2": bool(c["resolution_ok"]),
        "O3": bool(c["old_ok"]),
        "O4": bool(c["boundaries_ok"]),
        "O5": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
