"""``glm_universal.reasoning.derivation_certificates`` -- the Lean certificate register.

`BUILD_ORDER.md` #4 asks for Lean-checked derivation certificates for the
derives that touch the substrate.  This module is the single register that ties
each such derive to its Lean file and theorem names (D21), so the Python
instrument and the Lean statement cannot drift apart unnoticed:

* **squared distance** -- the typed derivation planner's geometry law, certified
  by ``RequestProject.GLM.Derivation.Geometry`` (3 theorems: non-negativity,
  symmetry and zero exactly at equal points);
* **layer escalation** -- the layer-escalation instrument, certified by
  ``RequestProject.GLM.Derivation.LayerEscalation`` (7 theorems: the six facet parts are
  non-negative, sum to the whole squared distance, vanish exactly at equal
  carriers, separate different carriers at some facet, and equal carriers are
  indistinguishable at every layer).

The report is a static reading of the Lean tree: it checks that each file
exists, that its namespaces declare every named theorem, that the file carries
no ``sorry`` or ``axiom``, and that ``AxiomAuditAll.lean`` imports it.  It does
not claim Lean verification: ``lake build`` is the owner's step, and a file is
verified only while the build evidence names it (``lean_check``'s rule).  What
this register gives the owner is a small, declared target and a static check
that fails if a certificate or its audit import goes missing.

Every value here is text or an integer; no float is built.  It reads files and
runs nothing.

*Created 15 December 2026 (Phase 294; ``BUILD_ORDER.md`` #4 -- Lean-checked
derivation certificates for substrate-touching derives).*
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional, Tuple

from .. import lean_check
from ..constants import LEAN_AUDIT_FILE, LEAN_GLM_DIR

__all__ = [
    "Certificate",
    "CERTIFICATES",
    "certificate_for",
    "certificate_report",
]


@dataclass(frozen=True)
class Certificate:
    """One substrate-touching derive and the Lean file that certifies it."""

    derive: str
    law: str
    module: str
    path: str
    theorems: Tuple[str, ...]
    says: str

    def as_dict(self) -> Dict[str, object]:
        return {
            "derive": self.derive,
            "law": self.law,
            "module": self.module,
            "path": self.path,
            "theorems": list(self.theorems),
            "says": self.says,
        }


#: The declared certificates, in the order they were built (D13, D17).
CERTIFICATES: Tuple[Certificate, ...] = (
    Certificate(
        derive="squared distance",
        law="squared distance",
        module="RequestProject.GLM.Derivation.Geometry",
        path="Derivation/Geometry.lean",
        theorems=("sqDist_nonneg", "sqDist_comm", "sqDist_eq_zero_iff"),
        says="the exact squared distance of two rational points is never "
             "negative, is symmetric, and is zero exactly when the points "
             "are equal",
    ),
    Certificate(
        derive="layer escalation",
        law="layer escalation",
        module="RequestProject.GLM.Derivation.LayerEscalation",
        path="Derivation/LayerEscalation.lean",
        theorems=(
            "facet_part_nonneg",
            "facet_normSq_nonneg",
            "facet_normSq_eq_zero_iff",
            "facet_sum_eq_normSq_sub",
            "facet_sum_zero_iff",
            "facet_separates_of_ne",
            "no_layer_separates_of_eq",
        ),
        says="each facet part is non-negative, the six facets sum to the "
             "whole squared distance, the sum vanishes exactly for equal "
             "carriers, different carriers have a non-zero facet part, and "
             "equal carriers are indistinguishable at every layer",
    ),
)

_BY_DERIVE: Dict[str, Certificate] = {c.derive: c for c in CERTIFICATES}
_BY_LAW: Dict[str, Certificate] = {c.law: c for c in CERTIFICATES}


def certificate_for(name: str) -> Optional[Certificate]:
    """The certificate declared for a derive or a law, or ``None``."""
    return _BY_DERIVE.get(name) or _BY_LAW.get(name)


def _row(cert: Certificate) -> Dict[str, object]:
    """The static reading of one certificate file and its audit import."""
    path: Path = LEAN_GLM_DIR / cert.path
    if not path.exists():
        return {
            "derive": cert.derive, "module": cert.module, "path": cert.path,
            "exists": False, "declared": 0, "expected": len(cert.theorems),
            "missing": list(cert.theorems), "sorry": True, "axiom": True,
            "audited": False, "unproved": False, "ok": False,
        }
    parsed = lean_check.parse_file(path)
    found = set(parsed.declarations)
    full = {f"GLM.Derivation.{name}" for name in cert.theorems}
    missing = [name for name in cert.theorems
               if f"GLM.Derivation.{name}" not in found]
    audit = lean_check.parse_file(LEAN_AUDIT_FILE)
    imports = {name for name, _public in audit.imports}
    audited = cert.module in imports
    has_sorry = bool(parsed.sorry_lines)
    has_axiom = bool(parsed.axiom_lines)
    ok = (not missing and audited and not has_sorry and not has_axiom)
    return {
        "derive": cert.derive, "module": cert.module, "path": cert.path,
        "exists": True, "declared": len(found & full),
        "expected": len(cert.theorems), "missing": missing,
        "sorry": has_sorry, "axiom": has_axiom, "audited": audited,
        "unproved": has_sorry or has_axiom, "ok": ok,
    }


def certificate_report() -> Dict[str, object]:
    """The static check of every declared Lean certificate, recomputed now.

    A row is exact when its file exists, every declared theorem is present in
    ``GLM.Derivation``, the file has no ``sorry`` or ``axiom``, and the audit
    list imports it.  ``built`` is always ``False`` here: the Lean build is the
    owner's step and this report never claims it.
    """
    rows = [_row(cert) for cert in CERTIFICATES]
    exact = sum(1 for row in rows if row["ok"])
    wrong = len(rows) - exact
    return {
        "certificates": len(rows),
        "theorems": sum(row["expected"] for row in rows),
        "exact": exact,
        "wrong": wrong,
        "holds": exact == len(rows) and wrong == 0,
        "built": False,
        "rows": rows,
    }
