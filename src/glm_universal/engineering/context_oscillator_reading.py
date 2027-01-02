"""The spring and LC oscillator readings in words (Phase 550).

``CONTEXT_OSCILLATOR_READING_STUDY.md`` gives the frame's two oscillator pin
contexts their readings in words: ``oscillator-spring`` (angular frequency
pinned to W13) says the angular frequency of a mass on a spring, and
``oscillator-lc`` (angular frequency pinned to W14) says the angular
frequency of an lc circuit.  With the five energy readings of Phases 340, 548
and 549, all seven pin contexts are read; Phase 607 reads the three joins too.
This module reads those declarations, the answers they give and the four
marks O1-O4.  Exact and float-free (D7).

*Created 31 December 2026 (Phase 550).*

*Last altered 2 January 2027 (Phase 607: all ten contexts now read, so O1
checks ten distinct readings and O1's three joins no longer carry none).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_couplings as cc
from . import context_energy as ce
from . import context_frames as cf
from . import context_frames_study as cfs
from . import context_reading as cr
from . import context_source_reading as cs
from . import domains as dmn
from ..reasoning import exactness

__all__ = ["SPRING", "LC", "SPRING_READING", "LC_READING", "OSCILLATOR_PINS",
           "JOIN_CONTEXTS", "MARKS", "marks", "marks_report",
           "oscillator_reading_report"]

SPRING = "the oscillator is a mass on a spring"
LC = "the oscillator is an lc circuit"

#: One definition lives in `context_frames` (D21).
SPRING_READING = cf.OSCILLATOR_SPRING_READING
LC_READING = cf.OSCILLATOR_LC_READING

#: The two oscillator pin contexts; both declare a reading after Phase 550.
OSCILLATOR_PINS: Tuple[str, ...] = ("oscillator-spring", "oscillator-lc")

#: The three joins; they carry readings after Phase 607.
JOIN_CONTEXTS: Tuple[str, ...] = ("rotating-drive", "wave-drive",
                                  "generator-lc")

#: Declared marks O1-O4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("O1", "oscillator-spring and oscillator-lc declare their readings in "
           "words; all ten declared contexts read; the union table is "
           "untouched"),
    ("O2", "the spring and lc angular-frequency questions answer with their "
           "wheel and reading, and the cross-pin questions are refused"),
    ("O3", "the old probes, coupling marks, reading marks, energy marks and "
           "source readings still hold"),
    ("O4", "the path has no float site and no held check or Lean claim is "
           "made"),
)

_SOURCES = ("context_oscillator_reading.py", "context_frames.py")


def _summary(ans: dmn.DomainAnswer) -> Dict[str, Any]:
    return {
        "answered": ans.answered,
        "equation": ans.equation,
        "wheels": list(ans.wheels),
        "reason": ans.reason,
        "text": ans.text(),
    }


def oscillator_reading_report() -> Dict[str, Any]:
    """The live readings, answers, old marks and O1-O4 marks."""
    contexts = cf.CONTEXTS
    spring_ctx = contexts.get("oscillator-spring")
    lc_ctx = contexts.get("oscillator-lc")
    union_before = dmn.union_junctions()

    oscillator = [contexts.get(key) for key in OSCILLATOR_PINS]
    readings = {c.reading for c in contexts.values() if c.reading}
    o1 = (
        len(contexts) == 10
        and spring_ctx is not None and lc_ctx is not None
        and spring_ctx.phrases == (SPRING,)
        and lc_ctx.phrases == (LC,)
        and spring_ctx.pin == ("angular_frequency", "W13")
        and lc_ctx.pin == ("angular_frequency", "W14")
        and spring_ctx.reading == SPRING_READING
        and lc_ctx.reading == LC_READING
        and spring_ctx.says()
        == f"angular_frequency pinned to W13; reading: {SPRING_READING}"
        and lc_ctx.says()
        == f"angular_frequency pinned to W14; reading: {LC_READING}"
        and SPRING_READING != LC_READING
        and all(c is not None and c.reading for c in oscillator)
        and len(readings) == 10
        and all(contexts[key].reading is not None for key in JOIN_CONTEXTS)
        and all("reading:" in contexts[key].says()
                for key in JOIN_CONTEXTS)
    )

    spring = cf.derive_in_context(
        "angular_frequency", ("spring_constant", "mass"), SPRING)
    lc = cf.derive_in_context(
        "angular_frequency", ("inductance", "capacitance"), LC)
    lc_reactance = cf.derive_in_context(
        "angular_frequency", ("reactance", "inductance"), LC)
    cross = {
        "spring context on lc inputs": _summary(cf.derive_in_context(
            "angular_frequency", ("inductance", "capacitance"), SPRING)),
        "lc context on spring inputs": _summary(cf.derive_in_context(
            "angular_frequency", ("spring_constant", "mass"), LC)),
    }
    o2 = (
        spring.answered
        and spring.equation
        == "angular_frequency = (spring_constant / mass)^(1/2)"
        and spring.wheels == ("W13",)
        and SPRING_READING in spring.text()
        and lc.answered
        and lc.equation
        == "angular_frequency = (1 / inductance / capacitance)^(1/2)"
        and lc.wheels == ("W14",)
        and LC_READING in lc.text()
        and lc_reactance.answered
        and lc_reactance.equation == "angular_frequency = reactance / inductance"
        and lc_reactance.wheels == ("W14",)
        and LC_READING in lc_reactance.text()
        and all(not row["answered"] and "no derivation remains" in row["reason"]
                for row in cross.values())
    )

    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    couples = cc.couplings_report()["marks"]
    reading = cr.reading_report()["marks"]
    energy = ce.energy_report()["marks"]
    source = cs.source_reading_report()["marks"]
    old_ok = (
        written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values())
        and couples["met"] == 5 and couples["missed"] == []
        and reading["met"] == 4 and reading["missed"] == []
        and energy["met"] == 4 and energy["missed"] == []
        and source["met"] == 4 and source["missed"] == []
    )
    union_unchanged = dmn.union_junctions() == union_before

    root = Path(__file__).resolve().parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    exact_path_ok = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "contexts": tuple(sorted(contexts)),
        "spring": {
            "spring constant and mass": _summary(spring),
        },
        "lc": {
            "inductance and capacitance": _summary(lc),
            "reactance and inductance": _summary(lc_reactance),
        },
        "cross": cross,
        "checks": {
            "declared_ok": o1,
            "answers_ok": o2,
            "old_ok": old_ok,
            "union_unchanged": union_unchanged,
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
        "O1": bool(c["declared_ok"] and c["union_unchanged"]),
        "O2": bool(c["answers_ok"]),
        "O3": bool(c["old_ok"]),
        "O4": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
