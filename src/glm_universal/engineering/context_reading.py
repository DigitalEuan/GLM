"""The stored-energy reading in words and its exact marks (Phase 340).

``CONTEXT_READING_STUDY.md`` says the capacitor's stored-energy reading in
words -- the energy after a steady current has charged the capacitor, with
power taken at the final voltage -- and marks R1-R4 hold it and the unchanged
other contexts, probes and couplings.  Exact and float-free (D7).

*Created 18 December 2026 (Phase 340).*

*Last altered 31 December 2026 (Phase 548: R1 keeps the stored-energy reading
to the capacitor; the two new energy contexts carry their own readings).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_couplings as cc
from . import context_frames as cf
from . import context_frames_study as cfs
from ..reasoning import exactness

__all__ = ["READING", "MARKS", "marks", "marks_report", "reading_report"]

#: The stored-energy reading of the capacitor context, in words.
#: One definition lives in `context_frames.STORED_ENERGY_READING` (D21).
READING = cf.STORED_ENERGY_READING

_CAPACITOR = "the energy is stored in a capacitor"
_DELIVERED = "the energy is delivered over a time"

#: Declared marks R1-R4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("R1", "only the capacitor context declares the stored-energy reading in words"),
    ("R2", "the stored-energy answers say the reading; the delivered-energy answer does not"),
    ("R3", "the old probes and the five coupling marks still hold"),
    ("R4", "the path has no float site and no held check or Lean claim is made"),
)

_SOURCES = ("context_reading.py", "context_frames.py", "context_couplings.py")


def reading_report() -> Dict[str, Any]:
    """The live reading, stored-energy answers and R1-R4 marks."""
    contexts = cf.CONTEXTS
    cap = contexts.get("energy-stored-capacitor")
    r1 = (
        cap is not None and cap.reading == READING
        and cap.says() == f"energy pinned to W3; reading: {READING}"
        and sum(1 for c in contexts.values() if c.reading == READING) == 1
        and all(c.reading != READING
                for key, c in contexts.items()
                if key != "energy-stored-capacitor"))

    stored = cf.derive_in_context("energy", ("power", "time"), _CAPACITOR)
    source = cf.derive_in_context("energy", ("charge", "voltage"), _CAPACITOR)
    delivered = cf.derive_in_context("energy", ("power", "time"), _DELIVERED)
    r2 = (
        stored.answered and stored.equation == "energy = 1/2 * power * time"
        and READING in stored.text()
        and source.answered and source.equation == "energy = 1/2 * charge * voltage"
        and READING in source.text()
        and delivered.answered and delivered.equation == "energy = power * time"
        and READING not in delivered.text())

    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    couples = cc.couplings_report()
    r3 = (
        written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values())
        and couples["marks"]["met"] == 5
        and couples["marks"]["missed"] == [])

    root = Path(__file__).resolve().parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    r4 = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "reading": READING,
        "stored": stored.text(),
        "source": source.text(),
        "delivered": delivered.text(),
        "checks": {
            "reading_ok": r1,
            "answers_ok": r2,
            "old_ok": r3,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
            "exact_path_ok": r4,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "R1": bool(c["reading_ok"]),
        "R2": bool(c["answers_ok"]),
        "R3": bool(c["old_ok"]),
        "R4": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
