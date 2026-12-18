"""``glm_universal.engineering.study`` -- the engineering measurement, whole.

One report, four evidence producers, scores never pooled
--------------------------------------------------------
The session record's architecture is kept: each capability produces its own
evidence and nothing here averages them into one "validity" figure.

* **formula wheels** -- the 41 preregistered cases of the corrected study,
  read at the reference registry and at the GLM register's EXT10 and SI7
  layers; derivability per wheel and across the union of the ten wheels;
  every spoke the axioms generate.
* **Smith chart** -- the 16 transformation and geometry checks, and one exact
  L-section match over a rational band.
* **analogies** -- the structure check of both electro-mechanical
  dictionaries, a scrambled control, and the degeneracy guard.
* **delta-sigma** -- the six checks declared in
  :data:`glm_universal.engineering.delta_sigma.CHECKS`.
* **language** -- the held-out engineering questions of
  :mod:`glm_universal.evaluation.engineering_heldout`, asked through the
  surface; the baseline (both existing paths, measured before this package
  existed) and the stress set's first run are frozen constants there.

:func:`evidence_envelopes` wraps each producer in the envelope the record
recommends (claim, capability, protocol hash, outcome, limitations) so a later
consumer can compare evidence without re-deriving what it means.

Everything is recomputed on each call -- about two seconds -- so there is no
cache to go stale.  Exact and float-free.

*Last altered 17 December 2026 (Phase 332: the eleven-field evidence-envelope
schema check against the existing protocol hashes, as the formula-wheel
record's section 9 and owner direction D-008 4.2 ask.  Phase 239: the
cross-wheel producer and the declared mechanical set.  Phase 238: the lossy
line.)*
"""

from __future__ import annotations

import json
import re
from typing import Dict, List, Mapping, Optional

from . import analogy, delta_sigma, phasors, smith, speak, wheels
from .. import integrity
from ..evaluation import engineering_heldout as held

__all__ = ["interference", "language_report", "engineering_report",
           "evidence_envelopes", "validate_evidence_envelope",
           "validate_evidence_envelopes", "EVIDENCE_FIELDS",
           "PROTOCOL_HASHES", "KNOWN_PROTOCOL_HASHES", "FORMULA_REFERENCE_HASH",
           "phasor_language_report", "lossy_language_report",
           "cross_wheel_language_report", "rotating_language_report",
           "FACULTY_OF_FRAME"]

#: D15: what a right answer from each frame is worth.
FACULTY_OF_FRAME: Dict[str, str] = {
    "derive": "derive", "wheel": "derive", "check": "derive",
    "smith": "derive", "line": "derive", "phasor": "derive",
    "resonance": "derive", "delta-sigma": "derive",
    "analogy": "derive or address (translation derives; a counterpart "
               "is read off a declared dictionary)",
}


def _tally(questions) -> Dict[str, object]:
    counts = {"correct": 0, "wrong": 0, "refused": 0, "correct-refusal": 0}
    faculties: Dict[str, int] = {}
    wrong: List[str] = []
    for q in questions:
        verdict, got, reason = speak.answer(q.question)
        ok = verdict == "answered"
        score = held.score_engineering(q, ok, got.text if ok else reason)
        counts[score] += 1
        if score == "correct":
            faculties[got.faculty] = faculties.get(got.faculty, 0) + 1
        if score == "wrong":
            wrong.append(q.key)
    return {"counts": counts, "faculties": faculties, "wrong": wrong}


def interference() -> Dict[str, object]:
    """How many questions the machine already answers does an engineering
    frame read?  The surface claims only to *add*; every question of the
    177-case contract set, the frozen probe (both phrasings) and the earlier
    held-out sets is offered to it, and each one it reads is listed."""
    from ..evaluation import cases, heldout
    from ..reasoning import blockers
    texts = [c.question for c in cases.CASES]
    texts += [q.question for qs in heldout.ALL_SETS.values() for q in qs]
    for p in blockers.PROBE:
        texts += [p.question, p.paraphrase]
    read = [t for t in texts if speak.answer(t)[0] != "unread"]
    return {"offered": len(texts), "read": read}


def language_report() -> Dict[str, object]:
    per_set = {name: _tally(qs) for name, qs in held.ALL_SETS.items()}
    total = {k: sum(s["counts"][k] for s in per_set.values())
             for k in ("correct", "wrong", "refused", "correct-refusal")}
    return {"sets": per_set, "total": total,
            "questions": sum(len(qs) for qs in held.ALL_SETS.values()),
            "baseline": dict(held.BASELINE_FIRST_RUN),
            "stress_now": _tally(held.STRESS),
            "stress_first_run": dict(held.STRESS_FIRST_RUN),
            "interference": interference()}


def phasor_language_report() -> Dict[str, object]:
    """The declared AC-power set, asked through the surface.

    ``before`` is the same 12 questions on the surface *without* the ``phasor``
    frame -- the measure of what this round added, not a memory of it.
    """
    without = tuple((n, f) for n, f in speak.FRAMES if n != "phasor")
    tally = _tally(held.PHASORS)
    before = {"answered": 0, "refused": 0}
    for q in held.PHASORS:
        was, _, _ = speak.answer(q.question, without)
        before["answered" if was == "answered" else "refused"] += 1
    return {"questions": len(held.PHASORS), "counts": tally["counts"],
            "wrong": tally["wrong"], "before": before,
            "first_run": held.PHASORS_FIRST_RUN}


def cross_wheel_language_report() -> Dict[str, object]:
    """The declared mechanical set, asked through the same ``phasor`` frame."""
    tally = _tally(held.CROSS_WHEEL)
    return {"questions": len(held.CROSS_WHEEL), "counts": tally["counts"],
            "wrong": tally["wrong"],
            "first_run": held.CROSS_WHEEL_FIRST_RUN}


def rotating_language_report() -> Dict[str, object]:
    """The declared rotational set, asked through the same ``phasor`` frame."""
    tally = _tally(held.ROTATIONAL)
    return {"questions": len(held.ROTATIONAL), "counts": tally["counts"],
            "wrong": tally["wrong"],
            "first_run": held.ROTATIONAL_FIRST_RUN}


def lossy_language_report() -> Dict[str, object]:
    """The declared lossy-line set, asked through the surface.

    ``before`` is frozen in :data:`held.LOSSY_BEFORE`: the same questions were
    measured on the surface as it stood before a loss could be read, and that
    figure is a record of one run, not something this call can recompute.
    """
    tally = _tally(held.LOSSY_LINE)
    return {"questions": len(held.LOSSY_LINE), "counts": tally["counts"],
            "wrong": tally["wrong"], "before": dict(held.LOSSY_BEFORE),
            "first_run": held.LOSSY_FIRST_RUN}


def engineering_report() -> Dict[str, object]:
    ds = delta_sigma.delta_sigma_report()
    sr = smith.smith_report()
    match = sr["match"]
    return {
        "wheels": wheels.wheels_report(),
        "smith": {"checks": sr["checks"], "passed": sr["passed"],
                  "failed": sr["failed"],
                  "line": sr["line"],
                  "match": {k: str(v) for k, v in match.items()}},
        "analogy": analogy.analogy_report(),
        "delta_sigma": {"passed": ds["passed"],
                        "checks": [[c, bool(ok)] for c, ok in ds["checks"]],
                        "periods": ds["periods"],
                        "gains_db_floor": ds["gains_db_floor"],
                        "second_order_peak_state":
                            ds["second_order_peak_state"]},
        "language": language_report(),
        "line_language": speak.line_surface(),
        "phasors": phasors.phasor_report(),
        "phasor_language": phasor_language_report(),
        "lossy_language": lossy_language_report(),
        "cross_wheel": phasors.cross_wheel_report(),
        "cross_wheel_language": cross_wheel_language_report(),
        "rotating": phasors.rotating_report(),
        "rotating_language": rotating_language_report(),
    }


def _hash(obj) -> str:
    """The protocol hash of an envelope: an integrity digest of the
    protocol's declaration (D3), so two envelopes can be told to come from
    the same protocol.  It addresses nothing."""
    return integrity.sha256_hex(json.dumps(obj, sort_keys=True,
                                           default=str).encode())


#: The eleven evidence-envelope fields named by the formula-wheel session
#: record section 9.
EVIDENCE_FIELDS = (
    "claim_id", "capability", "input_hash", "protocol_hash",
    "outcome_type", "observations", "expected_outcome", "assumptions",
    "provenance", "uncertainty_or_limitations", "execution_status",
)

#: The supplied reference protocol hash from the session record section 11.1.
FORMULA_REFERENCE_HASH = (
    "eb51121248cb63d1b8c8b083370e0f2b3385e34f9796204bc829e1a0d860afc1")

#: The existing protocol hashes of the four engineering evidence producers.
PROTOCOL_HASHES: Dict[str, str] = {
    "ENG-WHEELS": _hash([(x.id, x.axioms, [c.equation for c in x.cases])
                         for x in wheels.WHEELS]),
    "ENG-SMITH": _hash([c for c, _ in smith.smith_checks()]),
    "ENG-ANALOGY": _hash([analogy.ELECTRICAL_AXIOMS,
                          analogy.MECHANICAL_AXIOMS]),
    "ENG-DELTA-SIGMA": _hash(list(delta_sigma.CHECKS)),
}

#: All hashes an envelope may name, the engineering producers and the
#: supplied formula reference.
KNOWN_PROTOCOL_HASHES = frozenset(PROTOCOL_HASHES.values()) | {
    FORMULA_REFERENCE_HASH}

_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def _input_hash(obj) -> str:
    """A deterministic digest of a producer's declared input."""
    return _hash(obj)


def evidence_envelopes() -> List[Dict[str, object]]:
    """One envelope per producer, in the record's recommended shape."""
    rep = engineering_report()
    w, s, a, d = (rep["wheels"], rep["smith"], rep["analogy"],
                  rep["delta_sigma"])
    return [
        {"claim_id": "ENG-WHEELS", "capability": "formula wheels",
         "input_hash": _input_hash([
             (x.id, [c.id for c in x.cases], [c.equation for c in x.cases])
             for x in wheels.WHEELS]),
         "protocol_hash": PROTOCOL_HASHES["ENG-WHEELS"],
         "observations": w, "expected_outcome": "41/41 at every layer",
         "outcome_type": "algebraically_derived / dimensionally_consistent",
         "assumptions": ["monomial laws only",
                         "exact rational exponents",
                         "declared register synonyms"],
         "provenance": "glm_universal.engineering.wheels, transcribed from "
                       "02_glm_formula_wheel_study_v2.py",
         "uncertainty_or_limitations": "monomial laws only; no sums, signs, "
                                       "phase or tensor contraction",
         "execution_status": "completed"},
        {"claim_id": "ENG-SMITH", "capability": "Smith chart",
         "input_hash": _input_hash([
             "declared 16 Smith checks", [c for c, _ in smith.smith_checks()]]),
         "protocol_hash": PROTOCOL_HASHES["ENG-SMITH"],
         "observations": s, "expected_outcome": "16/16",
         "outcome_type": "exact transformation checks",
         "assumptions": ["ideal lumped components",
                         "exact Gaussian rationals"],
         "provenance": "glm_universal.engineering.smith",
         "uncertainty_or_limitations": "ideal lumped components, lossless, "
                                       "one synthetic load",
         "execution_status": "completed"},
        {"claim_id": "ENG-ANALOGY", "capability": "electro-mechanical "
                                                  "analogy",
         "input_hash": _input_hash([
             [(a.name, list(a.to_electrical)) for a in analogy.ANALOGIES]]),
         "protocol_hash": PROTOCOL_HASHES["ENG-ANALOGY"],
         "observations": a,
         "expected_outcome": "force-voltage 9/9 both ways",
         "outcome_type": "structure preservation",
         "assumptions": ["declared force-voltage and force-current maps",
                         "lumped series topology"],
         "provenance": "glm_universal.engineering.analogy",
         "uncertainty_or_limitations": "series lumped topology only",
         "execution_status": "completed"},
        {"claim_id": "ENG-DELTA-SIGMA", "capability": "delta-sigma",
         "input_hash": _input_hash([delta_sigma.OSR, delta_sigma.WINDOW,
                                     list(delta_sigma.CHECKS)]),
         "protocol_hash": PROTOCOL_HASHES["ENG-DELTA-SIGMA"],
         "observations": d, "expected_outcome": "6/6",
         "outcome_type": "preregistered checks",
         "assumptions": ["idealised one-bit loops",
                         "one declared window"],
         "provenance": "glm_universal.engineering.delta_sigma",
         "uncertainty_or_limitations": "idealised one-bit loops, one window, "
                                       "no analogue effects",
         "execution_status": "completed"},
    ]


def validate_evidence_envelope(
        envelope: Mapping[str, object],
        expected_protocol_hash: Optional[str] = None) -> Dict[str, object]:
    """Lightweight schema check for one eleven-field evidence envelope.

    ``expected_protocol_hash`` is the existing declared hash the envelope
    must carry when one is known.  The check returns ``{"ok": bool,
    "errors": [...]}`` and never raises on a malformed envelope.
    """
    errors: List[str] = []
    if not isinstance(envelope, Mapping):
        return {"ok": False, "errors": ["envelope is not a mapping"]}
    missing = [name for name in EVIDENCE_FIELDS if name not in envelope]
    extra = sorted(set(envelope) - set(EVIDENCE_FIELDS))
    if missing:
        errors.append(f"missing fields: {', '.join(missing)}")
    if extra:
        errors.append(f"unexpected fields: {', '.join(extra)}")
    for name in ("claim_id", "capability", "outcome_type",
                 "execution_status"):
        value = envelope.get(name)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{name} must be a non-empty string")
    for name in ("input_hash", "protocol_hash"):
        value = envelope.get(name)
        if not isinstance(value, str) or not _HEX64.fullmatch(value):
            errors.append(f"{name} must be a 64-hex digest")
    for name in ("observations", "expected_outcome", "assumptions",
                 "provenance", "uncertainty_or_limitations"):
        value = envelope.get(name)
        if value is None or value == "" or value == [] or value == {}:
            errors.append(f"{name} must be present and non-empty")
    if expected_protocol_hash is not None:
        if envelope.get("protocol_hash") != expected_protocol_hash:
            errors.append(
                "protocol_hash does not match the existing hash for this "
                f"producer: expected {expected_protocol_hash}, got "
                f"{envelope.get('protocol_hash')!r}")
    elif isinstance(envelope.get("protocol_hash"), str):
        if envelope.get("protocol_hash") not in KNOWN_PROTOCOL_HASHES:
            errors.append("protocol_hash is not one of the known existing "
                          "protocol hashes")
    return {"ok": not errors, "errors": errors}


def validate_evidence_envelopes(
        envelopes: Optional[List[Dict[str, object]]] = None,
        expected_protocol_hashes: Optional[Mapping[str, str]] = None
        ) -> Dict[str, object]:
    """Validate all envelopes against the existing protocol hashes."""
    envs = evidence_envelopes() if envelopes is None else envelopes
    expected = (PROTOCOL_HASHES if expected_protocol_hashes is None
                else expected_protocol_hashes)
    results: List[Dict[str, object]] = []
    errors: List[str] = []
    for index, envelope in enumerate(envs):
        claim = envelope.get("claim_id") if isinstance(envelope, Mapping) else None
        expected_hash = expected.get(claim) if isinstance(claim, str) else None
        checked = validate_evidence_envelope(envelope, expected_hash)
        if expected_hash is None:
            checked["ok"] = False
            checked["errors"] = list(checked["errors"]) + [
                f"no existing protocol hash for claim {claim!r}"]
        results.append({"index": index, "claim_id": claim,
                        "ok": checked["ok"], "errors": checked["errors"]})
        errors.extend(f"{claim}: {message}" for message in checked["errors"])
    return {"fields": len(EVIDENCE_FIELDS), "checked": len(envs),
            "ok": not errors, "errors": errors, "envelopes": results}
