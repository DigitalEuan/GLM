"""The three context join readings in words (Phase 607).

``CONTEXT_JOIN_READING_STUDY.md`` gives the frame's three join contexts their
readings in words: ``rotating-drive`` and ``wave-drive`` (angle joined across
W9/W13) and ``generator-lc`` (angular frequency joined across W13/W14).  With
the seven pin readings of Phases 340, 548, 549 and 550, all ten declared
contexts now carry a reading.  This module reads those declarations, the
answers they give and the four marks J1-J4.  Exact and float-free (D7).

*Created 2 January 2027 (Phase 607).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_frames as cf
from . import context_oscillator_reading as co
from . import domains as dmn
from ..reasoning import exactness

__all__ = ["ROTATING", "WAVE", "GENERATOR", "ROTATING_READING",
           "WAVE_READING", "GENERATOR_READING", "JOIN_CONTEXTS", "MARKS",
           "marks", "marks_report", "join_reading_report"]

ROTATING = "a rotating body drives the wave"
WAVE = "a wave drives the oscillator"
GENERATOR = "a generator drives the lc circuit"

#: One definition lives in `context_frames` (D21).
ROTATING_READING = cf.ROTATING_DRIVE_READING
WAVE_READING = cf.WAVE_DRIVE_READING
GENERATOR_READING = cf.GENERATOR_LC_READING

#: The three join contexts; all declare a reading after Phase 607.
JOIN_CONTEXTS: Tuple[str, ...] = ("rotating-drive", "wave-drive",
                                  "generator-lc")

#: Declared marks J1-J4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("J1", "the three joins declare their readings in words; all ten declared "
           "contexts read with ten distinct readings; the union table is "
           "untouched"),
    ("J2", "the join questions answer with their join, wheel and reading, and "
           "the same questions are refused without the context"),
    ("J3", "the old probes, coupling marks, reading marks, energy marks, "
           "source readings and oscillator readings still hold"),
    ("J4", "the path has no float site and no held check or Lean claim is "
           "made"),
)

_SOURCES = ("context_join_reading.py", "context_frames.py")


def _summary(ans: dmn.DomainAnswer) -> Dict[str, Any]:
    return {
        "answered": ans.answered,
        "equation": ans.equation,
        "wheels": list(ans.wheels),
        "junctions": list(ans.junctions),
        "reason": ans.reason,
        "text": ans.text(),
    }


def join_reading_report() -> Dict[str, Any]:
    """The live join readings, answers, old marks and J1-J4 marks."""
    contexts = cf.CONTEXTS
    rotating_ctx = contexts.get("rotating-drive")
    wave_ctx = contexts.get("wave-drive")
    generator_ctx = contexts.get("generator-lc")
    union_before = dmn.union_junctions()

    joins = [contexts.get(key) for key in JOIN_CONTEXTS]
    readings = {c.reading for c in contexts.values() if c.reading}
    j1 = (
        len(contexts) == 10
        and rotating_ctx is not None and wave_ctx is not None
        and generator_ctx is not None
        and rotating_ctx.phrases == (ROTATING,)
        and wave_ctx.phrases == (WAVE,)
        and generator_ctx.phrases == (GENERATOR,)
        and rotating_ctx.join == (("W9", "W13"), ("angle",))
        and wave_ctx.join == (("W9", "W13"), ("angle",))
        and generator_ctx.join == (("W13", "W14"), ("angular_frequency",))
        and rotating_ctx.reading == ROTATING_READING
        and wave_ctx.reading == WAVE_READING
        and generator_ctx.reading == GENERATOR_READING
        and rotating_ctx.says()
        == f"angle joined across W9/W13 for this question; "
           f"reading: {ROTATING_READING}"
        and wave_ctx.says()
        == f"angle joined across W9/W13 for this question; "
           f"reading: {WAVE_READING}"
        and generator_ctx.says()
        == f"angular_frequency joined across W13/W14 for this question; "
           f"reading: {GENERATOR_READING}"
        and len({ROTATING_READING, WAVE_READING, GENERATOR_READING}) == 3
        and all(c is not None and c.reading for c in joins)
        and len(readings) == 10
    )

    rotating = cf.derive_in_context(
        "angular_frequency", ("angular_velocity",), ROTATING)
    wave_forward = cf.derive_in_context(
        "angular_frequency", ("angular_velocity",), WAVE)
    wave_reverse = cf.derive_in_context(
        "angular_velocity", ("angular_frequency",), WAVE)
    generator = cf.derive_in_context(
        "spring_constant", ("mass", "inductance", "capacitance"), GENERATOR)
    without = {
        "rotating-drive angular_frequency from angular_velocity": _summary(
            dmn.derive_domains("angular_frequency", ("angular_velocity",))),
        "wave-drive angular_velocity from angular_frequency": _summary(
            dmn.derive_domains("angular_velocity", ("angular_frequency",))),
        "generator-lc spring_constant from mass, inductance and capacitance":
            _summary(dmn.derive_domains(
                "spring_constant",
                ("mass", "inductance", "capacitance"))),
    }
    j2 = (
        rotating.answered
        and rotating.equation == "angular_frequency = angular_velocity"
        and bool(rotating.wheels)
        and any(j.startswith("angle (W9=W13)") for j in rotating.junctions)
        and ROTATING_READING in rotating.text()
        and wave_forward.answered
        and wave_forward.equation == "angular_frequency = angular_velocity"
        and bool(wave_forward.wheels)
        and any(j.startswith("angle (W9=W13)")
                for j in wave_forward.junctions)
        and WAVE_READING in wave_forward.text()
        and wave_reverse.answered
        and wave_reverse.equation == "angular_velocity = angular_frequency"
        and WAVE_READING in wave_reverse.text()
        and generator.answered
        and generator.equation == "spring_constant = mass / inductance / capacitance"
        and bool(generator.wheels)
        and any(j.startswith("angular_frequency (W13=W14)")
                for j in generator.junctions)
        and GENERATOR_READING in generator.text()
        and all(not row["answered"]
                and "no union of the declared wheels derives" in row["reason"]
                for row in without.values())
    )

    oscillator = co.oscillator_reading_report()
    old_ok = (
        oscillator["checks"]["old_ok"] is True
        and oscillator["marks"]["met"] == 4
        and oscillator["marks"]["missed"] == []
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
        "joins": {
            "rotating-drive": _summary(rotating),
            "wave-drive": {
                "forward": _summary(wave_forward),
                "reverse": _summary(wave_reverse),
            },
            "generator-lc": _summary(generator),
        },
        "without": without,
        "checks": {
            "declared_ok": j1,
            "answers_ok": j2,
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
        "J1": bool(c["declared_ok"] and c["union_unchanged"]),
        "J2": bool(c["answers_ok"]),
        "J3": bool(c["old_ok"]),
        "J4": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
