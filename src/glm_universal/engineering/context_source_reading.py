"""The delivered-energy and inductor-energy readings in words (Phase 549).

``CONTEXT_SOURCE_READING_STUDY.md`` gives the frame's two remaining energy pin
contexts their readings in words: ``energy-delivered`` (energy pinned to W15)
says the energy delivered over a time, and ``energy-stored-inductor`` (energy
pinned to W14) says the energy stored in an inductor.  With the capacitor,
kinetic and thermal readings of Phases 340 and 548, all five energy pins are
read.  This module reads those declarations, the answers they give and the
four marks S1-S4.  Exact and float-free (D7).

*Created 31 December 2026 (Phase 549).*

*Last altered 2 January 2027 (Phase 607: the three joins now declare their
readings too; S1 keeps the five energy pin readings and no longer expects the
joins to carry none).*

*Last altered 31 December 2026 (Phase 550: the two oscillator pins now
declare their own readings, so only the three joins carry none).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_couplings as cc
from . import context_energy as ce
from . import context_frames as cf
from . import context_frames_study as cfs
from . import context_reading as cr
from . import domains as dmn
from ..reasoning import exactness

__all__ = ["DELIVERED", "INDUCTOR", "DELIVERED_READING", "INDUCTOR_READING",
           "ENERGY_PINS", "NO_READING", "MARKS", "marks", "marks_report",
           "source_reading_report"]

DELIVERED = "the energy is delivered over a time"
INDUCTOR = "the energy is stored in an inductor"

#: One definition lives in `context_frames` (D21).
DELIVERED_READING = cf.DELIVERED_ENERGY_READING
INDUCTOR_READING = cf.INDUCTOR_ENERGY_READING

#: The five energy pin contexts; all five declare a reading after Phase 549.
ENERGY_PINS: Tuple[str, ...] = (
    "energy-delivered", "energy-stored-capacitor", "energy-stored-inductor",
    "energy-kinetic", "energy-thermal",
)

#: No declared context lacks a reading after Phase 607 (the two oscillator
#: pins were read in Phase 550 and the three joins in Phase 607).
NO_READING: Tuple[str, ...] = ()

#: Declared marks S1-S4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("S1", "energy-delivered and energy-stored-inductor declare their "
           "readings in words; the five energy pins read; the union table "
           "is untouched"),
    ("S2", "the delivered and inductor questions answer with their wheel and "
           "reading, and the cross-pin questions are refused"),
    ("S3", "the old probes, coupling marks, reading marks and energy marks "
           "still hold"),
    ("S4", "the path has no float site and no held check or Lean claim is "
           "made"),
)

_SOURCES = ("context_source_reading.py", "context_frames.py")


def _summary(ans: dmn.DomainAnswer) -> Dict[str, Any]:
    return {
        "answered": ans.answered,
        "equation": ans.equation,
        "wheels": list(ans.wheels),
        "reason": ans.reason,
        "text": ans.text(),
    }


def source_reading_report() -> Dict[str, Any]:
    """The live readings, answers, old marks and S1-S4 marks."""
    contexts = cf.CONTEXTS
    delivered_ctx = contexts.get("energy-delivered")
    inductor_ctx = contexts.get("energy-stored-inductor")
    union_before = dmn.union_junctions()

    energy_pins = [contexts.get(key) for key in ENERGY_PINS]
    readings = {c.reading for c in energy_pins if c is not None and c.reading}
    s1 = (
        len(contexts) == 10
        and delivered_ctx is not None and inductor_ctx is not None
        and delivered_ctx.phrases == (DELIVERED,)
        and inductor_ctx.phrases == (INDUCTOR,)
        and delivered_ctx.pin == ("energy", "W15")
        and inductor_ctx.pin == ("energy", "W14")
        and delivered_ctx.reading == DELIVERED_READING
        and inductor_ctx.reading == INDUCTOR_READING
        and delivered_ctx.says()
        == f"energy pinned to W15; reading: {DELIVERED_READING}"
        and inductor_ctx.says()
        == f"energy pinned to W14; reading: {INDUCTOR_READING}"
        and DELIVERED_READING != INDUCTOR_READING
        and all(c is not None and c.reading for c in energy_pins)
        and len(readings) == 5
        and all(contexts[key].reading is None for key in NO_READING)
    )

    delivered_power = cf.derive_in_context(
        "energy", ("power", "time"), DELIVERED)
    delivered_charge = cf.derive_in_context(
        "energy", ("charge", "voltage"), DELIVERED)
    inductor = cf.derive_in_context(
        "energy", ("inductance", "current"), INDUCTOR)
    cross = {
        "delivered context on inductor inputs": _summary(
            cf.derive_in_context("energy", ("inductance", "current"),
                                 DELIVERED)),
        "inductor context on delivered inputs": _summary(
            cf.derive_in_context("energy", ("power", "time"), INDUCTOR)),
        "inductor context on stored-charge inputs": _summary(
            cf.derive_in_context("energy", ("charge", "voltage"), INDUCTOR)),
        "delivered context on kinetic inputs": _summary(
            cf.derive_in_context("energy", ("mass", "velocity"), DELIVERED)),
    }
    s2 = (
        delivered_power.answered
        and delivered_power.equation == "energy = power * time"
        and delivered_power.wheels == ("W15",)
        and DELIVERED_READING in delivered_power.text()
        and delivered_charge.answered
        and delivered_charge.equation == "energy = charge * voltage"
        and "W15" in delivered_charge.wheels
        and DELIVERED_READING in delivered_charge.text()
        and inductor.answered
        and inductor.equation == "energy = 1/2 * inductance * current^2"
        and inductor.wheels == ("W14",)
        and INDUCTOR_READING in inductor.text()
        and all(not row["answered"] and "no derivation remains" in row["reason"]
                for row in cross.values())
    )

    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    couples = cc.couplings_report()["marks"]
    reading = cr.reading_report()["marks"]
    energy = ce.energy_report()["marks"]
    old_ok = (
        written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values())
        and couples["met"] == 5 and couples["missed"] == []
        and reading["met"] == 4 and reading["missed"] == []
        and energy["met"] == 4 and energy["missed"] == []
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
        "delivered": {
            "power and time": _summary(delivered_power),
            "charge and voltage": _summary(delivered_charge),
        },
        "inductor": {
            "inductance and current": _summary(inductor),
        },
        "cross": cross,
        "checks": {
            "declared_ok": s1,
            "answers_ok": s2,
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
        "S1": bool(c["declared_ok"] and c["union_unchanged"]),
        "S2": bool(c["answers_ok"]),
        "S3": bool(c["old_ok"]),
        "S4": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
