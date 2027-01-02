"""The domains question shape read through the language descriptions (Phase 341).

``CONTEXT_LANGUAGE_STUDY.md`` puts the across-domains shape in
``language.descriptions.DOMAINS_QUESTION``, with the declared context clause
carried in its ``context`` slot, so ``engineering.domains.read_question``
uses the generic slot-shape matcher.  This module reads the marks L1-L5.

*Created 18 December 2026 (Phase 341).*

*Last altered 31 December 2026 (Phase 548: L2 checks every declared context,
including the two energy contexts added in Phase 548).*

*Last altered 18 December 2026 (Phase 342 review: report field ``platform`` is
renamed to ``slots``, every declared phrase is checked, and the exact-path
sources include ``context_frames.py``).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_couplings as cc
from . import context_frames as cf
from . import context_frames_study as cfs
from . import context_reading as cr
from . import domains as dmn
from ..language import build as lb
from ..language import descriptions as ld
from ..reasoning import exactness

__all__ = ["MARKS", "marks", "marks_report", "context_language_report"]

#: Declared marks L1-L5.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("L1", "the domains frame has a described slot shape with a context slot"),
    ("L2", "all declared contexts are read through the described shape"),
    ("L3", "the old answers, probes and coupling and reading marks still hold"),
    ("L4", "the old parse boundaries, inputs and no-context questions are unchanged"),
    ("L5", "the path has no float site and no held check or Lean claim is made"),
)

_SOURCES = (
    "engineering/domains.py",
    "engineering/context_frames.py",
    "engineering/context_language.py",
    "language/descriptions.py",
    "language/build.py",
    "language/question.py",
)

_BOUNDARIES: Tuple[Tuple[str, Any], ...] = (
    ("Derive the energy from power, time and charge across domains?",
     ("energy", ("power", "time", "charge"), None)),
    ("derive energy from the power and the time across domains",
     ("energy", ("power", "time"), None)),
    ("express power in terms of energy and time across domains",
     ("power", ("energy", "time"), None)),
    ("derive energy from power across domains",
     ("energy", ("power",), None)),
    ("derive energy from power and time across domains extra", None),
    ("derive energy from power and time across domains where", None),
    ("derive energy from power and time and torque and mass across domains",
     None),
    ("derive density from mass", None),
    ("what is the energy", None),
)


def context_language_report() -> Dict[str, Any]:
    """The live description, context parses, old answers and marks L1-L5."""
    spec = ld.DOMAINS_QUESTION
    slot_names = tuple(s.name for s in spec.slots)
    opt = tuple(s.name for s in spec.slots if s.optional)
    l1 = (
        spec.kind == "domains"
        and slot_names == ("target", "inputs", "context")
        and opt == ("context",)
        and any(p.optional and p.render().endswith("?")
                for p in spec.phrasings if "where" in p.render())
        and ld.ENGINEERING_KINDS == ("domains",)
        and spec not in ld.QUESTIONS)

    rows: Dict[str, Any] = {}
    for key, ctx in cf.CONTEXTS.items():
        phrases = []
        for phrase in ctx.phrases:
            question = ("derive energy from power and time across domains "
                        "where " + phrase)
            out = lb.match(spec, question)
            phrases.append({
                "phrase": phrase,
                "read": dmn.read_question(question),
                "matched": isinstance(out, lb.Match),
                "slot": out.fills.get("context", "")
                if isinstance(out, lb.Match) else "",
            })
        rows[key] = phrases
    l2 = (
        len(rows) == len(cf.CONTEXTS) and len(rows) >= 8
        and all(row["matched"] and row["slot"] == row["phrase"]
                and row["read"] == ("energy", ("power", "time"),
                                    row["phrase"])
                for phrases in rows.values() for row in phrases)
        and all(phrases for phrases in rows.values()))

    stored = dmn.frame_domains(
        "derive energy from power and time across domains where the energy "
        "is stored in a capacitor")
    delivered = dmn.frame_domains(
        "derive energy from power and time across domains where the energy "
        "is delivered over a time")
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    couples = cc.couplings_report()["marks"]
    reading = cr.reading_report()["marks"]
    l3 = (
        stored is not None
        and stored.values.get("formula") == "1/2 * power * time"
        and delivered is not None
        and delivered.values.get("formula") == "power * time"
        and written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values())
        and couples["met"] == 5 and couples["missed"] == []
        and reading["met"] == 4 and reading["missed"] == [])

    l4 = all(dmn.read_question(question) == want
             for question, want in _BOUNDARIES)
    warm = cfs.ask("derive energy from power and time across domains where "
                   "the energy is warm")
    l4 = l4 and warm is not None and not warm.answered \
        and "is not declared" in warm.reason

    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    l5 = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "shape": spec.render(),
        "slots": slot_names,
        "contexts": rows,
        "boundaries": len(_BOUNDARIES),
        "checks": {
            "described_ok": l1,
            "contexts_ok": l2,
            "old_ok": l3,
            "boundaries_ok": l4,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
            "exact_path_ok": l5,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "L1": bool(c["described_ok"]),
        "L2": bool(c["contexts_ok"]),
        "L3": bool(c["old_ok"]),
        "L4": bool(c["boundaries_ok"]),
        "L5": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
