"""The kinetic and thermal energy contexts and their exact marks (Phase 548).

``CONTEXT_ENERGY_STUDY.md`` adds two declared contexts to
``engineering.context_frames``: ``energy-kinetic`` pins ``energy`` to W5 (the
kinetic energy of a moving body), and ``energy-thermal`` pins ``energy`` to
W8 (the thermal energy of a heated body).  Each declares its reading in
words.  This module reads those declarations, the answers they give and the
four marks E1-E4.  Exact and float-free (D7).

*Created 31 December 2026 (Phase 548).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_couplings as cc
from . import context_frames as cf
from . import context_frames_study as cfs
from . import context_reading as cr
from . import domains as dmn
from ..reasoning import exactness

__all__ = ["KINETIC", "THERMAL", "MARKS", "marks", "marks_report",
           "energy_report"]

KINETIC = "the energy is the kinetic energy of a moving body"
THERMAL = "the energy is the thermal energy of a heated body"

#: The old eight contexts, unchanged by this round.
_OLD: Tuple[str, ...] = (
    "energy-delivered", "energy-stored-capacitor", "energy-stored-inductor",
    "oscillator-spring", "oscillator-lc", "rotating-drive", "wave-drive",
    "generator-lc",
)

#: Declared marks E1-E4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("E1", "two energy contexts are declared with pins W5 and W8 and their "
           "readings; the old eight are unchanged and the union table is "
           "untouched"),
    ("E2", "the kinetic and thermal questions answer with their wheel and "
           "reading, and the cross-pin questions are refused"),
    ("E3", "the declared four-input energy tie is ambiguous without a context "
           "and resolves to W5 under kinetic and W8 under thermal; both "
           "contexts together are refused as disagreeing"),
    ("E4", "the old probes, coupling marks and reading marks hold; the path "
           "has no float site and no held check or Lean claim is made"),
)

_SOURCES = ("context_energy.py", "context_frames.py")


def _summary(ans: dmn.DomainAnswer) -> Dict[str, Any]:
    return {
        "answered": ans.answered,
        "equation": ans.equation,
        "wheels": list(ans.wheels),
        "reason": ans.reason,
        "text": ans.text(),
    }


def energy_report() -> Dict[str, Any]:
    """The live energy contexts, answers, old marks and E1-E4 marks."""
    contexts = cf.CONTEXTS
    kin = contexts.get("energy-kinetic")
    thm = contexts.get("energy-thermal")
    union_before = dmn.union_junctions()

    e1 = (
        len(contexts) == 10
        and all(key in contexts for key in _OLD)
        and kin is not None and thm is not None
        and kin.phrases == (KINETIC,)
        and thm.phrases == (THERMAL,)
        and kin.pin == ("energy", "W5")
        and thm.pin == ("energy", "W8")
        and kin.join is None and thm.join is None
        and kin.reading == cf.KINETIC_ENERGY_READING
        and thm.reading == cf.THERMAL_ENERGY_READING
        and cf.KINETIC_ENERGY_READING != cf.THERMAL_ENERGY_READING
    )

    kinetic = {
        "mass and velocity": _summary(cf.derive_in_context(
            "energy", ("mass", "velocity"), KINETIC)),
        "momentum and mass": _summary(cf.derive_in_context(
            "energy", ("momentum", "mass"), KINETIC)),
    }
    thermal = {
        "mass, specific heat and temperature": _summary(
            cf.derive_in_context(
                "energy",
                ("mass", "specific_heat_capacity", "temperature"), THERMAL)),
        "temperature and entropy": _summary(cf.derive_in_context(
            "energy", ("temperature", "entropy"), THERMAL)),
    }
    cross = {
        "kinetic context on thermal inputs": _summary(cf.derive_in_context(
            "energy",
            ("mass", "specific_heat_capacity", "temperature"), KINETIC)),
        "thermal context on kinetic inputs": _summary(cf.derive_in_context(
            "energy", ("mass", "velocity"), THERMAL)),
    }
    e2 = (
        kinetic["mass and velocity"]["equation"]
        == "energy = 1/2 * mass * velocity^2"
        and kinetic["mass and velocity"]["wheels"] == ["W5"]
        and cf.KINETIC_ENERGY_READING in kinetic["mass and velocity"]["text"]
        and kinetic["momentum and mass"]["equation"]
        == "energy = 1/2 * momentum^2 / mass"
        and kinetic["momentum and mass"]["wheels"] == ["W5"]
        and thermal["mass, specific heat and temperature"]["equation"]
        == "energy = mass * specific_heat_capacity * temperature"
        and thermal["mass, specific heat and temperature"]["wheels"] == ["W8"]
        and cf.THERMAL_ENERGY_READING
        in thermal["mass, specific heat and temperature"]["text"]
        and thermal["temperature and entropy"]["equation"]
        == "energy = temperature * entropy"
        and thermal["temperature and entropy"]["wheels"] == ["W8"]
        and all(not row["answered"] and "no derivation remains" in row["reason"]
                for row in cross.values())
    )

    tie_inputs = ("mass", "velocity", "specific_heat_capacity", "temperature")
    plain = dmn.derive_domains("energy", tie_inputs)
    tie_kinetic = cf.derive_in_context("energy", tie_inputs, KINETIC)
    tie_thermal = cf.derive_in_context("energy", tie_inputs, THERMAL)
    both = cf.derive_in_context("energy", tie_inputs,
                                 KINETIC + " and " + THERMAL)
    e3 = (
        not plain.answered and "ambiguous" in plain.reason
        and len(plain.found) == 2
        and tie_kinetic.answered
        and tie_kinetic.equation == "energy = 1/2 * mass * velocity^2"
        and tie_kinetic.wheels == ("W5",)
        and tie_thermal.answered
        and tie_thermal.equation
        == "energy = mass * specific_heat_capacity * temperature"
        and tie_thermal.wheels == ("W8",)
        and not both.answered and "say different things" in both.reason
    )

    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    couples = cc.couplings_report()["marks"]
    reading = cr.reading_report()["marks"]
    old_ok = (
        written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values())
        and couples["met"] == 5 and couples["missed"] == []
        and reading["met"] == 4 and reading["missed"] == []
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

    checks = {
        "declared_ok": e1,
        "answers_ok": e2,
        "tie_ok": e3,
        "old_ok": old_ok,
        "union_unchanged": union_unchanged,
        "model_float_sites": sites,
        "certain_float_divisions": certain,
        "exact_path_ok": exact_path_ok,
    }
    report: Dict[str, Any] = {
        "contexts": tuple(sorted(contexts)),
        "kinetic": kinetic,
        "thermal": thermal,
        "cross": cross,
        "tie": {
            "without_context": _summary(plain),
            "kinetic": _summary(tie_kinetic),
            "thermal": _summary(tie_thermal),
            "both_contexts": _summary(both),
        },
        "checks": checks,
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "E1": bool(c["declared_ok"] and c["union_unchanged"]),
        "E2": bool(c["answers_ok"]),
        "E3": bool(c["tie_ok"]),
        "E4": bool(c["old_ok"] and c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
