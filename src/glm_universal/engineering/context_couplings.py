"""The two Phase 338 context couplings and their exact marks.

``CONTEXT_COUPLINGS_STUDY.md`` adds ``wave-drive`` (a wave drives the
oscillator) and ``generator-lc`` (a generator drives the lc circuit) to the
six contexts of Phase 170.  This module reads those declarations and the
answers they give, with exact arithmetic and no float site.

*Created 18 December 2026 (Phase 338).*

*Last altered 31 December 2026 (Phase 548: K1 accepts later declared
contexts beside the old eight; the old six and the two coupling joins are
unchanged and K1-K5 stay met).*

*Last altered 18 December 2026 (Phase 339 review: one summary helper replaces
the two identical answer helpers; the marks are unchanged).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

from . import context_frames as cf
from . import domains as dmn
from . import context_frames_study as cfs
from ..reasoning import exactness

__all__ = ["MARKS", "marks", "marks_report", "couplings_report"]

_WAVE = "a wave drives the oscillator"
_GENERATOR = "a generator drives the lc circuit"

#: The old six declarations, unchanged (§1 of CONTEXT_FRAMES_STUDY).
_OLD: Dict[str, Tuple[Tuple[str, ...], Any, Any]] = {
    "energy-delivered": (
        ("the energy is delivered over a time",), ("energy", "W15"), None),
    "energy-stored-capacitor": (
        ("the energy is stored in a capacitor",), ("energy", "W3"), None),
    "energy-stored-inductor": (
        ("the energy is stored in an inductor",), ("energy", "W14"), None),
    "oscillator-spring": (
        ("the oscillator is a mass on a spring",),
        ("angular_frequency", "W13"), None),
    "oscillator-lc": (
        ("the oscillator is an lc circuit",), ("angular_frequency", "W14"),
        None),
    "rotating-drive": (
        ("a rotating body drives the wave",), None,
        (("W9", "W13"), ("angle",))),
}

#: Declared marks K1-K5.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("K1", "the old six contexts unchanged and the two coupling joins present"),
    ("K2", "the wave-drive questions answer, and are refused without the context"),
    ("K3", "the generator-lc cross-wheel answer holds and the LC answer is unchanged"),
    ("K4", "the union table is untouched and the old Phase 170 probes keep their grades"),
    ("K5", "exact path with no float site; no held check or Lean claim"),
)


def _summary(ans: dmn.DomainAnswer) -> Dict[str, Any]:
    return {
        "answered": ans.answered,
        "equation": ans.equation,
        "reason": ans.reason,
    }


def couplings_report() -> Dict[str, Any]:
    """The live declarations, answers, old probes and K1-K5 marks."""
    contexts = cf.CONTEXTS
    old_ok = (
        len(_OLD) == 6 and
        all(key in contexts
            and contexts[key].phrases == phrases
            and contexts[key].pin == pin
            and contexts[key].join == join
            for key, (phrases, pin, join) in _OLD.items()))
    wave_ctx = contexts.get("wave-drive")
    gen_ctx = contexts.get("generator-lc")
    new_ok = (
        wave_ctx is not None and gen_ctx is not None
        and wave_ctx.join == (("W9", "W13"), ("angle",))
        and gen_ctx.join == (("W13", "W14"), ("angular_frequency",))
        and wave_ctx.phrases == (_WAVE,)
        and gen_ctx.phrases == (_GENERATOR,))
    k1 = set(_OLD) | {"wave-drive", "generator-lc"} <= set(contexts) \
        and old_ok and new_ok

    before = dmn.union_junctions()
    if wave_ctx is not None:
        cf.frame_of([wave_ctx], "angular_frequency", ("angular_velocity",))
    if gen_ctx is not None:
        cf.frame_of([gen_ctx], "spring_constant",
                    ("mass", "inductance", "capacitance"))
    union_unchanged = dmn.union_junctions() == before

    wave = {
        "angular_frequency from angular_velocity": _summary(
            cf.derive_in_context("angular_frequency", ("angular_velocity",),
                                 _WAVE)),
        "angular_velocity from angular_frequency": _summary(
            cf.derive_in_context("angular_velocity", ("angular_frequency",),
                                 _WAVE)),
        "angular_frequency from power and torque": _summary(
            cf.derive_in_context("angular_frequency", ("power", "torque"),
                                 _WAVE)),
    }
    wave_without = {
        "angular_frequency from angular_velocity": _summary(
            dmn.derive_domains("angular_frequency", ("angular_velocity",))),
        "angular_velocity from angular_frequency": _summary(
            dmn.derive_domains("angular_velocity", ("angular_frequency",))),
        "angular_frequency from power and torque": _summary(
            dmn.derive_domains("angular_frequency", ("power", "torque"))),
    }
    k2 = (
        wave["angular_frequency from angular_velocity"]["equation"]
        == "angular_frequency = angular_velocity"
        and wave["angular_velocity from angular_frequency"]["equation"]
        == "angular_velocity = angular_frequency"
        and wave["angular_frequency from power and torque"]["equation"]
        == "angular_frequency = power / torque"
        and all(not row["answered"] for row in wave_without.values()))

    generator = {
        "spring_constant from mass, inductance and capacitance": _summary(
            cf.derive_in_context("spring_constant",
                                 ("mass", "inductance", "capacitance"),
                                 _GENERATOR)),
        "angular_frequency from inductance and capacitance": _summary(
            cf.derive_in_context("angular_frequency",
                                 ("inductance", "capacitance"), _GENERATOR)),
    }
    gen_without = _summary(dmn.derive_domains(
        "spring_constant", ("mass", "inductance", "capacitance")))
    lc_without = _summary(dmn.derive_domains(
        "angular_frequency", ("inductance", "capacitance")))
    k3 = (
        generator[
            "spring_constant from mass, inductance and capacitance"
        ]["equation"] == "spring_constant = mass / inductance / capacitance"
        and generator[
            "spring_constant from mass, inductance and capacitance"
        ]["answered"]
        and generator[
            "angular_frequency from inductance and capacitance"
        ]["equation"] == lc_without["equation"]
        and lc_without["equation"]
        == "angular_frequency = (1 / inductance / capacitance)^(1/2)"
        and not gen_without["answered"])

    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    old_probes_ok = (
        written.get("x5b") == "wrong"
        and all(g in ("correct", "correct refusal")
                for g in amended.values()))

    root = Path(__file__).resolve().parent
    sites: Dict[str, int] = {}
    sites.update(exactness.module_float_sites(Path(__file__)))
    sites.update(exactness.module_float_sites(root / "context_frames.py"))
    certain = (
        tuple(exactness.module_certain_float_divisions(Path(__file__)))
        + tuple(exactness.module_certain_float_divisions(
            root / "context_frames.py")))
    exact_path_ok = sites == {} and certain == ()

    checks = {
        "declared_ok": k1,
        "wave_ok": k2,
        "generator_ok": k3,
        "old_ok": old_ok,
        "new_ok": new_ok,
        "union_unchanged": union_unchanged,
        "old_probes_ok": old_probes_ok,
        "model_float_sites": sites,
        "certain_float_divisions": certain,
        "exact_path_ok": exact_path_ok,
    }
    report: Dict[str, Any] = {
        "contexts": tuple(sorted(contexts)),
        "new": {"wave-drive": _WAVE, "generator-lc": _GENERATOR},
        "wave": wave,
        "wave_without": wave_without,
        "generator": generator,
        "generator_without": gen_without,
        "checks": checks,
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "K1": bool(c["declared_ok"]),
        "K2": bool(c["wave_ok"]),
        "K3": bool(c["generator_ok"]),
        "K4": bool(c["union_unchanged"] and c["old_probes_ok"]),
        "K5": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
