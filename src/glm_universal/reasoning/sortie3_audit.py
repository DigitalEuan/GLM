"""``glm_universal.reasoning.sortie3_audit`` -- an exact audit of the
``sortie3-package/`` folder of the supplied ``dimensions_aristotle`` item
(Phase 411, ``studies/DIMENSIONS_SORTIE3_STUDY.md``).

The folder holds the third sortie ("the conic rung", W2): the exact-rational
vertex refinement over a float64 HiGHS scout, 24 stored rational Cohn-Elkies
certificates, the 76-row flight ledger, the 17-row frontier table and the
carried study shell.  It also supplies the ``certs/sortie3/`` folder that the
fourth-sortie folder carried without.

This module reads the folder read-only, with integers, :class:`Fraction` and
exact strings only (D7, no float):

* the 74-file census, the 72-path ``MANIFEST.txt`` (71 present, PDF absent,
  three extra), the 71-entry full SHA-256 ``CHECKSUMS.sha256`` (70 present and
  matching, PDF absent, four extra), the 14 Python files split into five
  sortie-3 modules and nine carried files, and the four byte-identical copies
  of fourth-sortie files;
* the AST source scan (float, clock, math, library and random sites) and the
  W2 claims: float64 HiGHS scout, exact active-vertex solve, dyadic rounding of
  the target, and the docstring/report statement about mpmath on the gmpy2
  backend (no source imports gmpy2 or flint; certificate denominators are not
  dyadic);
* all 24 stored sortie-3 certificates verified exactly from their Laguerre
  and monomial data: alternating transform, ``U(0)=1``, ``V(0)=V0>0``,
  ``certify_u``, an independent dual double-root check by gcd and Sturm
  counts, leading-coefficient parity, odd degree, bound square, rounded and
  floored six-decimal bound, and ``T_p = floor5(8*pi*beta)``; the two extra
  okay ledger bodies are verified too;
* the 76-row ledger: 26 ok, 50 failed, 70 distinct tags, 24 distinct ok tags;
  the repeated ``R_d3_m11_b1.0`` tag whose best body lives only in the ledger
  while the certificate file holds the last attempt; stages, engines, exact
  time total, failure reasons, tripwire scope, the parity-law rows and the
  report's headline, gain and wall claims;
* the 17-row frontier table, the stale carried comparison table, the README
  and report anchors, the gateE smoke bound and tripwire, the orchestrator
  gate verdicts, the header-only frontier log and the carried 60-check
  certification report;
* five perturbations refused.

The LP flights, absent-library modules, full gate computations, the carried
60-check run and any Lean verification are left open.

The marks M1-M6 are declared here, before the supplied files are read.
*Created 20 December 2026 (Phase 411).*
"""

from __future__ import annotations

import ast
import csv
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
import time
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import constants as C
from . import cohn_elkies as CE

__all__ = [
    "MARKS",
    "SORTIE3_FILES",
    "CARRIED_FILES",
    "sortie3_dir",
    "folder_files",
    "manifest_check",
    "checksums_check",
    "cross_folder_check",
    "source_scan",
    "verify_certificate",
    "certificates_audit",
    "ledger_audit",
    "tables_logs_audit",
    "perturbations",
    "audit",
]

#: The marks, declared before the supplied files are read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The five sortie-3 Python modules (nine more files are carried shells).
SORTIE3_FILES: Tuple[str, ...] = (
    "phantom-hunt/src/ph_cecon.py",
    "phantom-hunt/src/ph_conic.py",
    "phantom-hunt/src/sortie3_frontier.py",
    "phantom-hunt/src/sortie3_hunt_d23.py",
    "phantom-hunt/src/sortie3_queue.py",
)

#: The nine carried shell or earlier-sortie Python files.
CARRIED_FILES: Tuple[str, ...] = (
    "phantom-hunt/src/bench_m39.py",
    "phantom-hunt/src/diag_plain_lp.py",
    "phantom-hunt/src/hunt_d23.py",
    "phantom-hunt/src/ph_core.py",
    "phantom-hunt/src/ph_duality.py",
    "phantom-hunt/src/ph_lattices.py",
    "phantom-hunt/src/ph_lp.py",
    "phantom-hunt/src/run_gates.py",
    "phantom-hunt/src/smoke_core.py",
)

_EXACT_MATH = frozenset({"isqrt", "gcd", "lcm", "comb", "perm", "factorial",
                         "prod"})
_CLOCKS = frozenset({"time", "monotonic", "perf_counter", "process_time",
                     "clock"})
_THIRD_PARTY = frozenset({"numpy", "scipy", "mpmath", "sympy"})
_ABSENT_LIBS = frozenset({"scipy", "mpmath", "sympy"})
_FOURTH_IDENTICAL: Tuple[str, ...] = (
    "SORTIE3_REPORT.md", "sortie3_ledger.jsonl",
    "sortie3_frontier_table.csv", "gate_report.md",
)


def sortie3_dir() -> Path:
    """The supplied third-sortie folder, read-only."""
    return C.source_material_item(C.SORTIE3_ITEM)


def folder_files() -> Dict[str, Dict[str, Any]]:
    root = sortie3_dir()
    out: Dict[str, Dict[str, Any]] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        data = path.read_bytes()
        out[rel] = {"bytes": len(data),
                    "sha256": integrity_stream.sha256(data).hexdigest()}
    return out


def _kind(rel: str) -> str:
    name = rel.rsplit("/", 1)[-1]
    if name == ".DS_Store":
        return "DS_Store"
    if name.endswith(".py"):
        return "Python"
    if name.endswith(".tex"):
        return "TeX"
    if name.endswith(".json"):
        return "JSON"
    if name.endswith(".jsonl"):
        return "jsonl"
    if name.endswith(".md"):
        return "markdown"
    if name.endswith(".txt"):
        return "text"
    if name.endswith(".log"):
        return "log"
    if name.endswith(".bib"):
        return "BibTeX"
    if name.endswith(".csv"):
        return "csv"
    if name.endswith(".sha256"):
        return "sha256"
    return "other"


def manifest_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie3_dir()
    raw = (root / "MANIFEST.txt").read_text(encoding="utf-8").splitlines()
    listed = [ln.strip() for ln in raw if ln.strip()]
    present = [p for p in listed if p in files]
    absent = sorted(set(listed) - set(files))
    extra = sorted(set(files) - set(listed))
    return {
        "entries": len(listed),
        "duplicates": len(listed) != len(set(listed)),
        "present": len(present),
        "absent": absent,
        "extra": extra,
        "manifest_itself_listed": "MANIFEST.txt" in listed,
        "hashes_absent": True,
    }


def checksums_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie3_dir()
    entries: List[Tuple[str, str]] = []
    for line in (root / "CHECKSUMS.sha256").read_text(
            encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([0-9a-f]{64})\s+(.+?)\s*$", line)
        if m:
            entries.append((m.group(2), m.group(1)))
    listed = {p: h for p, h in entries}
    present = [p for p in listed if p in files]
    matched = [p for p in present if files[p]["sha256"] == listed[p]]
    stale = sorted(set(present) - set(matched))
    absent = sorted(set(listed) - set(files))
    extra = sorted(set(files) - set(listed))
    return {
        "entries": len(entries),
        "present": len(present),
        "matched": len(matched),
        "stale": stale,
        "absent": absent,
        "extra": extra,
        "all_full_sha256": all(len(h) == 64 for h in listed.values()),
    }


def cross_folder_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie3_dir()
    fourth = C.source_material_item(C.SORTIE4_ITEM) / "phantom-hunt"
    identical: Dict[str, bool] = {}
    for name in _FOURTH_IDENTICAL:
        other = fourth / name
        identical[name] = bool(
            other.exists()
            and integrity_stream.sha256(other.read_bytes()).hexdigest()
            == files["phantom-hunt/" + name]["sha256"])
    fourth_certs = (fourth / "certs" / "sortie3").exists()
    return {
        "identical": identical,
        "all_identical": all(identical.values()),
        "fourth_certs_sortie3_present": fourth_certs,
        "supplies_missing_certs": (not fourth_certs
                                    and (root / "phantom-hunt" / "certs"
                                         / "sortie3").is_dir()),
    }


def _scan_source_text(text: str) -> Dict[str, Any]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {"parsed": False}
    out: Dict[str, Any] = {
        "parsed": True,
        "float_literals": 0, "float_calls": 0, "clock_calls": 0,
        "math_calls": 0, "math_pi": 0, "hash_sites": 0, "random_sites": 0,
        "imports": set(),
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
                node.value, (float, complex)):
            out["float_literals"] += 1
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id == "float":
                out["float_calls"] += 1
            if isinstance(func, ast.Attribute) and isinstance(
                    func.value, ast.Name):
                root = func.value.id
                if root == "time" and func.attr in _CLOCKS:
                    out["clock_calls"] += 1
                if root == "math":
                    if func.attr == "pi":
                        out["math_pi"] += 1
                    elif func.attr not in _EXACT_MATH:
                        out["math_calls"] += 1
                if root == "random":
                    out["random_sites"] += 1
                if root == "hashlib" or func.attr == "sha256":
                    out["hash_sites"] += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    out["imports"].add(alias.name.split(".")[0])
            elif node.module:
                out["imports"].add(node.module.split(".")[0])
    out["imports"] = sorted(out["imports"])
    return out


def _is_dyadic_den(den: int) -> bool:
    return den > 0 and (den & (den - 1)) == 0


def source_scan(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie3_dir()
    py = sorted(rel for rel in files
                if rel.startswith("phantom-hunt/src/") and rel.endswith(".py"))
    scans: Dict[str, Dict[str, Any]] = {}
    for rel in py:
        scans[rel] = _scan_source_text(
            (root / rel).read_text(encoding="utf-8"))
    totals = {k: sum(int(scans[r].get(k, 0)) for r in py)
              for k in ("float_literals", "float_calls", "clock_calls",
                        "math_calls", "math_pi", "hash_sites",
                        "random_sites")}
    float_files = sorted(r for r in py if any(
        scans[r].get(k, 0) for k in ("float_literals", "float_calls",
                                     "clock_calls", "math_calls",
                                     "math_pi")))
    blocked = sorted(r for r in py if _ABSENT_LIBS & set(scans[r]["imports"]))
    third_party = sorted(r for r in py
                         if _THIRD_PARTY & set(scans[r]["imports"]))
    numpy_files = sorted(r for r in py if "numpy" in scans[r]["imports"])
    scipy_files = sorted(r for r in py if "scipy" in scans[r]["imports"])
    mpmath_files = sorted(r for r in py if "mpmath" in scans[r]["imports"])
    sympy_files = sorted(r for r in py if "sympy" in scans[r]["imports"])
    gmpy2_files = sorted(r for r in py if "gmpy2" in scans[r]["imports"])
    flint_files = sorted(r for r in py if "flint" in scans[r]["imports"])

    ph_conic = (root / "phantom-hunt/src/ph_conic.py").read_text(
        encoding="utf-8")
    report = (root / "phantom-hunt/SORTIE3_REPORT.md").read_text(
        encoding="utf-8")
    doc_flat = re.sub(r"\s+", " ", ph_conic)
    report_flat = re.sub(r"\s+", " ", report)
    doc_claim = "mpmath confirmed on the gmpy2 backend" in doc_flat
    report_claim = "mpmath confirmed on the gmpy2 backend" in report_flat
    ph_conic_imports = scans["phantom-hunt/src/ph_conic.py"]["imports"]
    claim_unsupported = bool(
        (doc_claim or report_claim) and not gmpy2_files
        and not flint_files and "mpmath" not in ph_conic_imports)
    ph_conic_logic = {
        "scout_linprog": ("from scipy.optimize import linprog"
                          in ph_conic),
        "exact_active_vertex_defined": "def exact_active_vertex" in ph_conic,
        "exact_vertex_called": "c_ex, used = exact_active_vertex(" in ph_conic,
        "dyadic_margins": "def mgn_exact" in ph_conic
                          and "2 ** 24" in ph_conic,
        "dyadic_rounding": ("target = c_ex if refined" in ph_conic
                            and "F(int(round(v * sc)), sc)" in ph_conic),
        "sturm_certify": "certify_structured(cert, g)" in ph_conic,
    }

    cert_dir = root / "phantom-hunt/certs/sortie3"
    certs_with_dyadic_denoms = 0
    tp_dyadic = 0
    v0_dyadic = 0
    coeff_dyadic = 0
    cert_count = 0
    for path in sorted(cert_dir.glob("*.json")):
        cert = json.loads(path.read_text(encoding="utf-8"),
                          parse_float=Fraction)
        cert_count += 1
        tp = Fraction(cert["T_p"])
        v0 = Fraction(cert["V0"])
        a = [Fraction(x) for x in cert["U_laguerre"]]
        v = [Fraction(x) for x in cert["V_monomial"]]
        tp_ok = _is_dyadic_den(tp.denominator)
        v0_ok = _is_dyadic_den(v0.denominator)
        coeff_ok = all(_is_dyadic_den(x.denominator) for x in a + v)
        tp_dyadic += int(tp_ok)
        v0_dyadic += int(v0_ok)
        coeff_dyadic += int(coeff_ok)
        certs_with_dyadic_denoms += int(tp_ok and v0_ok and coeff_ok)

    return {
        "python_files": len(py),
        "sortie3_files": sorted(r for r in py if r in SORTIE3_FILES),
        "carried_files": sorted(r for r in py if r in CARRIED_FILES),
        "roles_complete": sorted(SORTIE3_FILES + CARRIED_FILES) == py,
        "sortie3_count": len([r for r in py if r in SORTIE3_FILES]),
        "carried_count": len([r for r in py if r in CARRIED_FILES]),
        "scan": scans,
        "totals": totals,
        "total_sites": sum(totals.values()),
        "float_files": float_files,
        "float_free_files": len(float_files),
        "blocked": blocked,
        "blocked_count": len(blocked),
        "third_party": third_party,
        "third_party_count": len(third_party),
        "numpy_files": numpy_files,
        "scipy_files": scipy_files,
        "mpmath_files": mpmath_files,
        "sympy_files": sympy_files,
        "gmpy2_files": gmpy2_files,
        "flint_files": flint_files,
        "ph_conic_imports": ph_conic_imports,
        "mpmath_in_ph_conic": "mpmath" in ph_conic_imports,
        "doc_claim_gmpy2": doc_claim,
        "report_claim_gmpy2": report_claim,
        "claim_unsupported": claim_unsupported,
        "ph_conic_logic": ph_conic_logic,
        "ph_conic_logic_ok": all(ph_conic_logic.values()),
        "cert_count": cert_count,
        "certs_with_dyadic_denominators": certs_with_dyadic_denoms,
        "tp_dyadic": tp_dyadic,
        "v0_dyadic": v0_dyadic,
        "coeff_dyadic": coeff_dyadic,
        "dyadic_claim_qualified": bool(
            ph_conic_logic["dyadic_rounding"]
            and certs_with_dyadic_denoms == 0),
    }


# ---------------------------------------------------------------------------
#  Exact rational helpers

def _atan_inv(m: int, terms: int) -> Tuple[Fraction, Fraction]:
    x = Fraction(1, m)
    s = Fraction(0)
    for n in range(terms):
        s += Fraction((-1) ** n) * x ** (2 * n + 1) / (2 * n + 1)
    err = x ** (2 * terms + 1) / (2 * terms + 1)
    return s - err, s + err


def _pi_interval(digits: int = 40) -> Tuple[Fraction, Fraction]:
    t = max(8, digits + 4)
    a1 = _atan_inv(5, t)
    a2 = _atan_inv(239, t)
    return 16 * a1[0] - 4 * a2[1], 16 * a1[1] - 4 * a2[0]


def _round6(B: Fraction) -> str:
    q = isqrt((B.numerator * 10 ** 12) // B.denominator)
    if (2 * q + 1) ** 2 * B.denominator <= 4 * 10 ** 12 * B.numerator:
        q += 1
    return f"{q // 10 ** 6}.{q % 10 ** 6:06d}"


def _floor6(B: Fraction) -> str:
    q = isqrt((B.numerator * 10 ** 12) // B.denominator)
    return f"{q // 10 ** 6}.{q % 10 ** 6:06d}"


def _nroots_pos(p: Sequence[Fraction]) -> Optional[int]:
    p = CE._trim(list(p))
    if len(p) <= 1:
        return 0
    try:
        if CE.peval(p, Fraction(0)) == 0:
            return None
        return CE.count_roots_open(p, Fraction(0))
    except Exception:
        return None


# ---------------------------------------------------------------------------
#  Certificates

def verify_certificate(cert: Dict[str, Any],
                       pi_lo: Optional[Fraction] = None,
                       pi_hi: Optional[Fraction] = None) -> Dict[str, Any]:
    """Verify one stored sortie-3 certificate in exact arithmetic."""
    if pi_lo is None or pi_hi is None:
        pi_lo, pi_hi = _pi_interval(40)
    d = int(cert["d"])
    m = int(cert["m"])
    nomega = int(cert["nomega"])
    beta = Fraction(cert["beta"])
    T_p = Fraction(cert["T_p"])
    V0 = Fraction(cert["V0"])
    B = Fraction(cert["bound_square"])
    a = [Fraction(x) for x in cert["U_laguerre"]]
    V = CE._trim([Fraction(x) for x in cert["V_monomial"]])
    alpha = Fraction(d, 2) - 1
    checks: Dict[str, bool] = {}
    try:
        U = CE._trim(CE.from_laguerre(a, alpha))
        V_dual = CE._trim(CE.from_laguerre(
            [Fraction((-1) ** j) * aj for j, aj in enumerate(a)], alpha))
        checks["laguerre_relation"] = (V_dual == V)
    except Exception:
        U = []
        checks["laguerre_relation"] = False
    checks["degrees_match_m_odd"] = bool(
        len(U) == m + 1 and len(V) == m + 1 and m % 2 == 1)
    checks["U0_is_one"] = bool(U and CE.peval(U, Fraction(0)) == 1)
    checks["V0_is_V0"] = bool(V and CE.peval(V, Fraction(0)) == V0
                              and V0 > 0)
    checks["u_certified"] = bool(U and CE.certify_u(U, T_p))
    try:
        g = CE._trim(CE.pgcd(V, CE.pderiv(V)))
        rad = (CE._trim(CE.pdivmod(V, g)[0]) if len(g) > 1 else V)
        n_rad = _nroots_pos(rad)
        n_g = _nroots_pos(g)
        g2 = (CE._trim(CE.pgcd(g, CE.pderiv(g))) if len(g) > 1 else [])
        n_g2 = _nroots_pos(g2)
        checks["dual_roots_double_and_count"] = bool(
            n_rad == nomega and n_g == nomega and n_g2 == 0)
    except Exception:
        checks["dual_roots_double_and_count"] = False
    checks["lc_parity"] = bool(
        U and V and V[-1] == Fraction((-1) ** m) * U[-1]
        and U[-1] < 0 and V[-1] > 0)
    checks["bound_square_relation"] = bool(
        B > 0 and (beta ** d) / (V0 ** 2) == B)
    xlo, xhi = 8 * pi_lo * beta, 8 * pi_hi * beta
    qlo = (xlo.numerator * 10 ** 5) // xlo.denominator
    qhi = (xhi.numerator * 10 ** 5) // xhi.denominator
    checks["T_p_floor5_8pi_beta"] = bool(
        qlo == qhi and T_p == Fraction(qlo, 10 ** 5) and T_p < xlo)
    return {
        "tag": str(cert.get("tag", "")),
        "d": d, "m": m, "beta": str(beta), "T_p": str(T_p),
        "nomega": nomega, "V0": str(V0),
        "bound_square": str(B),
        "round6": _round6(B), "floor6": _floor6(B),
        "engine": str(cert.get("engine", "")),
        "refined": cert.get("refined"),
        "checks": checks,
        "ok": all(checks.values()),
    }


def _cert_row_matches(cert: Dict[str, Any], row: Dict[str, Any]) -> bool:
    try:
        for key in ("d", "m", "nomega"):
            if int(cert[key]) != int(row[key]):
                return False
        for key in ("beta", "T_p", "V0", "bound_square"):
            if Fraction(cert[key]) != Fraction(row[key]):
                return False
        for key in ("U_laguerre", "V_monomial"):
            left = [Fraction(x) for x in cert[key]]
            right = [Fraction(x) for x in row[key]]
            if left != right:
                return False
        return True
    except Exception:
        return False


def certificates_audit(rows: Sequence[Dict[str, Any]],
                       pi_lo: Fraction,
                       pi_hi: Fraction) -> Dict[str, Any]:
    root = sortie3_dir() / "phantom-hunt/certs/sortie3"
    raw: Dict[str, Dict[str, Any]] = {}
    certs: Dict[str, Dict[str, Any]] = {}
    for path in sorted(root.glob("*.json")):
        cert = json.loads(path.read_text(encoding="utf-8"),
                          parse_float=Fraction)
        tag = str(cert["tag"])
        raw[tag] = cert
        certs[tag] = verify_certificate(cert, pi_lo, pi_hi)
    ok_rows = [(i, r) for i, r in enumerate(rows) if r.get("ok") is True]
    ok_exact_by_tag: Dict[str, List[Tuple[int, Dict[str, Any]]]] = defaultdict(
        list)
    for i, r in ok_rows:
        ok_exact_by_tag[str(r["tag"])].append((i, r))
    cert_tags = sorted(certs)
    ok_tags = sorted(ok_exact_by_tag)
    tag_match = cert_tags == ok_tags

    match_indices: Dict[str, Optional[int]] = {}
    for tag in cert_tags:
        found = [i for i, r in ok_exact_by_tag.get(tag, [])
                 if _cert_row_matches(raw[tag], r)]
        match_indices[tag] = found[-1] if found else None
    extra_body_rows: List[int] = []
    for i, r in ok_rows:
        tag = str(r["tag"])
        if tag in raw and not _cert_row_matches(raw[tag], r):
            extra_body_rows.append(i)
    extra_bodies: Dict[int, Dict[str, Any]] = {}
    for i in extra_body_rows:
        body = verify_certificate(rows[i], pi_lo, pi_hi)
        extra_bodies[i] = {"tag": body["tag"], "round6": body["round6"],
                           "ok": body["ok"], "checks": body["checks"]}
    all_files_ok = bool(certs) and all(c["ok"] for c in certs.values())
    all_extra_ok = (len(extra_body_rows) == 2
                    and all(v["ok"] for v in extra_bodies.values()))

    # The repeated R_d3_m11 tag: cert file body vs best ledger body.
    dup_tag = "R_d3_m11_b1.0"
    dup_rows = ok_exact_by_tag.get(dup_tag, [])
    dup_info: Dict[str, Any] = {}
    best_by_tag: Dict[str, str] = {}
    best_row_by_tag: Dict[str, int] = {}
    for tag, lst in ok_exact_by_tag.items():
        best = min(lst, key=lambda t: Fraction(t[1]["bound_square"]))
        best_by_tag[tag] = _round6(Fraction(best[1]["bound_square"]))
        best_row_by_tag[tag] = best[0]
    if dup_rows:
        certified_indices = [i for i, _ in dup_rows]
        best_idx = best_row_by_tag[dup_tag]
        best_round = best_by_tag[dup_tag]
        cert_row = match_indices.get(dup_tag)
        cert_round = certs[dup_tag]["round6"]
        dup_info = {
            "tag": dup_tag,
            "rows": certified_indices,
            "rounds": [_round6(Fraction(r["bound_square"]))
                       for _, r in dup_rows],
            "best_row": best_idx,
            "best_round": best_round,
            "cert_row": cert_row,
            "cert_round": cert_round,
            "cert_file_is_best": cert_round == best_round,
            "best_body_verified": bool(
                extra_bodies.get(best_idx, {}).get("ok") is True),
            "all_rows_verified": bool(
                all(certs[dup_tag]["ok"]
                    or extra_bodies.get(i, {}).get("ok") is True
                    for i in certified_indices)),
            "ledger_only_best": bool(cert_round != best_round),
        }
    not_best = sorted(
        tag for tag in cert_tags
        if best_by_tag.get(tag) != certs[tag]["round6"])
    return {
        "certs": certs,
        "count": len(certs),
        "all_ok": all_files_ok,
        "all_odd_degree": all(c["m"] % 2 == 1 for c in certs.values()),
        "all_lc_parity": all(c["checks"]["lc_parity"]
                             for c in certs.values()),
        "all_tags": cert_tags,
        "tag_match": tag_match,
        "ledger_match_indices": {t: match_indices[t] for t in cert_tags},
        "all_cert_rows_match": all(v is not None for v in match_indices.values()),
        "extra_body_rows": extra_body_rows,
        "extra_bodies": extra_bodies,
        "extra_bodies_ok": all_extra_ok,
        "ledger_bodies_verified": len(ok_rows),
        "all_ledger_bodies_verified": bool(
            all_files_ok and all_extra_ok
            and len(cert_tags) + len(extra_body_rows) == len(ok_rows)),
        "best_round_by_tag": best_by_tag,
        "best_row_by_tag": best_row_by_tag,
        "cert_file_collision": dup_info,
        "cert_files_not_best": not_best,
    }


# ---------------------------------------------------------------------------
#  Ledger, report claims and parity rows

def _load_ledger() -> List[Dict[str, Any]]:
    path = sortie3_dir() / "phantom-hunt/sortie3_ledger.jsonl"
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line, parse_float=Fraction))
    return rows


def _reason_category(why: str) -> str:
    if why.startswith("G-side: 1 distinct roots"):
        return "G-side 1 root"
    if why.startswith("G-side: 2 distinct roots"):
        return "G-side 2 roots"
    if why.startswith("G-side: 3 distinct roots"):
        return "G-side 3 roots"
    if why.startswith("W has 2 distinct roots"):
        return "W 2 roots"
    if why.startswith("pass-2 LP:") and "infeasible" in why:
        return "pass-2 LP infeasible"
    if why.startswith("pass-2 LP:") and "Model error" in why:
        return "pass-2 LP model error"
    if why.startswith("pass-1 LP:") and "infeasible" in why:
        return "pass-1 LP infeasible"
    if why.startswith("structure:"):
        return "structure inconsistent"
    return why or "unknown"


def _gain_tenths(sortie2: str, refined: str) -> str:
    s2, rf = Fraction(sortie2), Fraction(refined)
    pct = (s2 - rf) * 100 / s2
    tenths = int((pct * 10 + Fraction(1, 2)) // 1)
    return f"{tenths // 10}.{tenths % 10}%"


def _gate_smoke(root: Path) -> Dict[str, Any]:
    text = (root / "phantom-hunt/logs/gateE_d23gate.log").read_text(
        encoding="utf-8")
    m = re.search(r"bound square \(exact rational\):\s*(\d+/\d+)", text)
    B = Fraction(m.group(1)) if m else Fraction(0)
    trip = ("tripwire vs Lambda_23 achieved centre density (0.5): OK"
            in text)
    verdict = "GATE E VERDICT: UNLOCKED+SMOKED" in text
    round6 = _round6(B) if B else ""
    ok = bool(B > Fraction(1, 4) and trip and verdict
              and round6 == "28.515043")
    return {"bound_square": str(B), "round6": round6,
            "floor6": _floor6(B) if B else "",
            "tripwire_ok": trip, "above_achieved": bool(B > Fraction(1, 4)),
            "verdict_ok": verdict, "ok": ok}


def ledger_audit(rows: Sequence[Dict[str, Any]],
                 certs: Dict[str, Any]) -> Dict[str, Any]:
    root = sortie3_dir()
    report = (root / "phantom-hunt/SORTIE3_REPORT.md").read_text(
        encoding="utf-8")
    ok_rows = [r for r in rows if r.get("ok") is True]
    fail_rows = [r for r in rows if r.get("ok") is not True]
    all_tags = Counter(str(r["tag"]) for r in rows)
    ok_tags = Counter(str(r["tag"]) for r in ok_rows)
    duplicate_all = sorted(t for t, c in all_tags.items() if c > 1)
    duplicate_ok = {t: c for t, c in sorted(ok_tags.items()) if c > 1}
    duplicate_total = sum(all_tags[t] - 1 for t in duplicate_all)
    time_total = sum((r.get("time", Fraction(0)) for r in rows), Fraction(0))
    tripwire_fields = [r for r in rows if "tripwire" in r]
    tripwire_ok = sum(1 for r in tripwire_fields if r.get("tripwire") == "OK")
    failed_with_tripwire = sum(
        1 for r in fail_rows if "tripwire" in r)
    reasons = Counter(str(r.get("why", "")) for r in fail_rows)
    reason_categories = Counter(_reason_category(str(r.get("why", "")))
                                for r in fail_rows)
    stages = dict(sorted(Counter(str(r.get("stage")) for r in rows).items()))
    ok_stages = dict(sorted(Counter(str(r.get("stage"))
                                    for r in ok_rows).items()))
    engines_ok = dict(sorted(Counter(str(r.get("engine"))
                                     for r in ok_rows).items()))
    refined_ok = dict(sorted(Counter(str(r.get("refined"))
                                     for r in ok_rows).items()))
    ok_max_m_by_d = {int(d): max(int(r["m"]) for r in ok_rows
                                if int(r["d"]) == int(d))
                     for d in sorted({int(r["d"]) for r in ok_rows})}
    fail_max_m_by_d = {int(d): max(int(r["m"]) for r in fail_rows
                                  if int(r["d"]) == int(d))
                       for d in sorted({int(r["d"]) for r in fail_rows})}
    no_ok_m_21_plus = all(int(r["m"]) < 21 for r in ok_rows)
    report_wall_claim = ("At m >= ~21" in report and "~13-19" in report)
    wall_consistent = bool(
        report_wall_claim and no_ok_m_21_plus
        and ok_max_m_by_d.get(1) == 19
        and max(fail_max_m_by_d.values()) == 28)

    par_rows = [r for r in rows if str(r.get("stage")) == "PAR"]
    par_rows_summary = [
        {"tag": str(r["tag"]), "d": int(r["d"]), "m": int(r["m"]),
         "ok": r.get("ok"), "why": str(r.get("why", ""))}
        for r in par_rows]
    parity_named = sum(1 for r in par_rows
                       if "parity" in str(r.get("why", "")).lower())
    parity_claim = "Parity-law exhibits" in report
    report_parity_claim_refused = bool(
        parity_claim
        and "m = 22, 26, 28 all rejected by the certifier" in report
        and len(par_rows) == 3 and all(r.get("ok") is not True for r in par_rows)
        and parity_named == 0)
    parity_law_holds = bool(
        certs["all_ok"] and certs["all_odd_degree"]
        and certs["all_lc_parity"]
        and all(int(r["m"]) % 2 == 1 for r in ok_rows))

    # Headline bounds: every printed number against its certificate/ledger/log.
    gate = _gate_smoke(root)
    headline_specs = (
        ("d1_m9", "0.593362", "R_d1_m9_b1.0", "certificate"),
        ("d1_m11", "0.539906", "R_d1_m11_b1.0", "certificate"),
        ("d2_m11", "0.363743", "R_d2_m11_b1.0", "certificate"),
        ("d3_m11", "0.271386", "R_d3_m11_b1.0", "ledger_best_only"),
        ("d4_m11", "0.297433", "R_d4_m11_b1.0", "certificate"),
        ("d8_m11", "0.271338", "W3_d8_m11_b1.2", "certificate"),
        ("d23_m9", "28.515043", "gate-smoke-d23-m9", "gate_log"),
    )
    headlines: Dict[str, Any] = {}
    for label, value, tag, evidence in headline_specs:
        in_report = value in report
        if evidence == "certificate":
            source_value = certs["certs"][tag]["round6"]
        elif evidence == "ledger_best_only":
            source_value = certs["best_round_by_tag"][tag]
        else:
            source_value = gate["round6"]
        headlines[label] = {
            "value": value, "in_report": in_report, "tag": tag,
            "evidence": evidence, "source_value": source_value,
            "ok": bool(in_report and source_value == value),
        }
    d3_collision_headline = bool(
        headlines["d3_m11"]["ok"]
        and certs["certs"]["R_d3_m11_b1.0"]["round6"] == "0.301443"
        and certs["cert_file_collision"].get("best_round") == "0.271386"
        and "0.301443" not in report)

    gain_specs = (
        ("1", "9", "0.602600", "0.593362", "1.5%"),
        ("1", "11", "0.570800", "0.539906", "5.4%"),
        ("3", "11", "0.391983", "0.271386", "30.8%"),
        ("4", "11", "0.337033", "0.297433", "11.7%"),
    )
    gain_rows: Dict[str, Any] = {}
    for d, m, s2, rf, gain in gain_specs:
        computed = _gain_tenths(s2, rf)
        line_ok = bool(
            f"| {s2} | {rf} | {gain} |" in report and computed == gain)
        gain_rows[f"d{d}_m{m}"] = {
            "sortie2": s2, "refined": rf, "reported_gain": gain,
            "computed_gain": computed, "ok": line_ok}
    d2_gain = bool(
        "| 2 | 11 |" in report and "0.363743" in report
        and "beats sortie-2's m=13: 0.382152" in report
        and Fraction(certs["certs"]["R_d2_m11_b1.0"]["round6"])
        < Fraction(certs["certs"]["R_d2_m13_b1.0"]["round6"]))
    gain_table_ok = bool(all(v["ok"] for v in gain_rows.values())
                         and d2_gain)

    plan_claim = "51 + 21" in report and "m = 9..28" in report
    tripwire_claim = "0 violations in 70+ attempts" in report
    tripwire_claim_limited = bool(
        tripwire_claim and len(tripwire_fields) == len(ok_rows)
        and failed_with_tripwire == 0
        and tripwire_ok == len(tripwire_fields))
    report_25_40 = "25-40" in report
    return {
        "summary": {
            "rows": len(rows),
            "ok_count": len(ok_rows),
            "failed_count": len(fail_rows),
            "distinct_count": len(all_tags),
            "distinct_ok_tags": len(ok_tags),
            "duplicate_tags": duplicate_all,
            "duplicate_ok_tags": duplicate_ok,
            "duplicates": duplicate_total,
            "stages": stages,
            "ok_stages": ok_stages,
            "ok_engines": engines_ok,
            "ok_refined": refined_ok,
            "time_total": str(time_total),
            "tripwire_fields": len(tripwire_fields),
            "tripwire_ok": tripwire_ok,
            "tripwire_violations": len(tripwire_fields) - tripwire_ok,
            "failed_with_tripwire": failed_with_tripwire,
        },
        "failure_reasons": dict(sorted(reasons.items())),
        "reason_categories": dict(sorted(reason_categories.items())),
        "tripwire_claim": tripwire_claim,
        "tripwire_claim_limited": tripwire_claim_limited,
        "parity_rows": par_rows_summary,
        "parity_named_in_reasons": parity_named,
        "parity_claim": parity_claim,
        "report_parity_claim_refused": report_parity_claim_refused,
        "parity_law_holds_on_certificates": parity_law_holds,
        "headlines": headlines,
        "report_headlines_ok": all(h["ok"] for h in headlines.values()),
        "d3_headline_from_ledger_only": d3_collision_headline,
        "gain_rows": gain_rows,
        "d2_gain_ok": d2_gain,
        "gain_table_ok": gain_table_ok,
        "plan_claim": plan_claim,
        "planned_runs": 72,
        "plan_ledger_gap": len(rows) - 72,
        "ok_max_m_by_d": ok_max_m_by_d,
        "fail_max_m_by_d": fail_max_m_by_d,
        "no_ok_m_21_plus": no_ok_m_21_plus,
        "wall_claim": report_wall_claim,
        "wall_consistent": wall_consistent,
        "report_mentions_25_40": report_25_40,
    }


# ---------------------------------------------------------------------------
#  Tables, logs and the carried report

def _load_csv(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _frontier_evidence_ok(rows_: Sequence[Dict[str, str]],
                          cert_round: Dict[str, str],
                          best_round: Dict[str, str],
                          gate_round: str) -> bool:
    for r in rows_:
        tag = r.get("tag", "")
        value = r.get("certified_center_bound", "")
        if tag == "gate-smoke-d23-m9":
            if value != gate_round:
                return False
        elif tag in best_round:
            if value != best_round[tag]:
                return False
        else:
            return False
    return len(rows_) == 17


def tables_logs_audit(rows: Sequence[Dict[str, Any]],
                      certs: Dict[str, Any],
                      led: Dict[str, Any]) -> Dict[str, Any]:
    root = sortie3_dir()
    report = (root / "phantom-hunt/SORTIE3_REPORT.md").read_text(
        encoding="utf-8")
    readme = (root / "README.txt").read_text(encoding="utf-8")
    front = _load_csv(root / "phantom-hunt/sortie3_frontier_table.csv")
    comp = _load_csv(root / "phantom-hunt/comparison_table.csv")
    gate = _gate_smoke(root)
    cert_round = {tag: c["round6"] for tag, c in certs["certs"].items()}
    best_round = certs["best_round_by_tag"]
    frontier_evidence_ok = _frontier_evidence_ok(
        front, cert_round, best_round, gate["round6"])
    frontier_not_cert_file = sorted(
        tag for tag in cert_round
        if tag in {r["tag"] for r in front}
        and any(r["tag"] == tag
                and r["certified_center_bound"] != cert_round[tag]
                for r in front))
    frontier_compact = [
        {k: r.get(k, "") for k in (
            "d", "m", "certified_center_bound", "published_ce_2003",
            "ratio_over_published", "sortie2_reference_same_config",
            "engine", "exact_vertex", "beta", "n_omega", "tag")}
        for r in front]
    published_expected = {
        "1": "0.5", "2": "0.28868", "3": "0.18616", "4": "0.13126",
        "8": "0.06251", "23": "0.71601"}
    frontier_anchors_ok = all(
        r.get("published_ce_2003") == published_expected.get(r["d"])
        for r in front)
    frontier_engine_ok = True
    frontier_exact_vertex_ok = True
    for r in front:
        tag = r["tag"]
        if tag == "gate-smoke-d23-m9":
            frontier_engine_ok = (frontier_engine_ok
                                  and r.get("engine") == "sortie2 (gate smoke)")
            frontier_exact_vertex_ok = (frontier_exact_vertex_ok
                                        and r.get("exact_vertex") == "False")
            continue
        if tag not in certs["certs"]:
            frontier_engine_ok = False
            continue
        c = certs["certs"][tag]
        frontier_engine_ok = frontier_engine_ok and (
            r.get("engine") == c["engine"])
        expected_vertex = ("True" if c["engine"] == "refined"
                           else ("False" if c["refined"] is False else ""))
        frontier_exact_vertex_ok = (
            frontier_exact_vertex_ok
            and r.get("exact_vertex") == expected_vertex)

    comp_by_d = {r["d"]: r for r in comp}
    comp_compact = [
        {k: r.get(k, "") for k in (
            "d", "certified_degree_m", "beta", "our_bound_center",
            "published_center", "achieved_center", "status")}
        for r in comp]
    certified_n = sum(1 for r in comp if r.get("status") == "CERTIFIED")
    no_cert_n = sum(1 for r in comp if r.get("status") == "no-cert")
    comp_stale_checks = {
        "d1_bound_sortie2": comp_by_d.get("1", {}).get(
            "our_bound_center", "").startswith("0.550112952"),
        "d2_bound_sortie2": comp_by_d.get("2", {}).get(
            "our_bound_center", "").startswith("0.382151743"),
        "d3_bound_sortie2": comp_by_d.get("3", {}).get(
            "our_bound_center", "").startswith("0.391983365"),
        "d4_bound_sortie2": comp_by_d.get("4", {}).get(
            "our_bound_center", "").startswith("0.337033476"),
        "d4_published_achieved": comp_by_d.get("4", {}).get(
            "published_center") == "0.125",
        "d8_published_achieved": comp_by_d.get("8", {}).get(
            "published_center") == "0.0625",
    }
    comparison_stale = all(comp_stale_checks.values())
    comparison_status_ok = bool(
        len(comp) == 6 and certified_n == 5 and no_cert_n == 1
        and comp_by_d.get("24", {}).get("status") == "no-cert")
    anchors = {"3": "0.18616", "4": "0.13126", "8": "0.06251",
               "23": "0.71601", "24": "1.01998"}
    readme_anchors_ok = all(
        f"d={d}: {value}" in readme for d, value in anchors.items())
    readme_tripwire_claim = "Tripwire: no certified bound below an achieved" \
                            " density (0 violations)." in readme
    report_anchors_ok = all(value in report for value in anchors.values())
    report_corrected_claim = (
        "corrected" in report
        and "ACHIEVED densities (0.125, 0.0625)" in report)
    report_stale_diagnosis_ok = bool(
        report_corrected_claim and comp_stale_checks["d4_published_achieved"]
        and comp_stale_checks["d8_published_achieved"])

    orch_text = (root / "phantom-hunt/logs/orchestrator_console.log").read_text(
        encoding="utf-8")
    orch = dict(re.findall(r"^\s*(gate\w+):\s*(True|False)\s*$",
                           orch_text, flags=re.MULTILINE))
    gates_all_true = bool(len(orch) == 6 and all(v == "True"
                                                 for v in orch.values()))
    frontier_log = (root / "phantom-hunt/logs/sortie3_frontier.log").read_text(
        encoding="utf-8")
    frontier_log_lines = len(frontier_log.splitlines())
    frontier_log_25_40 = "degrees 25-40" in frontier_log
    frontier_log_stage = "STAGE R" in frontier_log
    frontier_log_header_only = bool(
        frontier_log_lines == 7 and frontier_log_stage
        and "bound" not in frontier_log.lower())
    report_9_28 = "m = 9..28" in report
    report_25_40 = "25-40" in report
    gate_report = (root / "phantom-hunt/gate_report.md").read_text(
        encoding="utf-8")
    gate_report_second = "Second sortie," in gate_report
    gate_report_sortie3 = "sortie 3" in gate_report.lower() or \
        "third sortie" in gate_report.lower()

    cert_rep = (root / "phantom-hunt/certification_report.txt").read_text(
        encoding="utf-8")
    cert_rep_pass = len(re.findall(r"\[PASS\]", cert_rep))
    cert_rep_fail = len(re.findall(r"\[FAIL\]", cert_rep))
    cert_rep_summary = "checks passed: 60, failed: 0" in cert_rep
    cert_rep_golay = "Golay" in cert_rep
    cert_rep_sortie = "sortie" in cert_rep.lower()
    cert_rep_ok = bool(
        cert_rep_pass == 60 and cert_rep_fail == 0 and cert_rep_summary)

    return {
        "frontier": {
            "rows": frontier_compact,
            "row_count": len(front),
            "matches_evidence": frontier_evidence_ok,
            "not_matching_cert_file": frontier_not_cert_file,
            "anchors_ok": frontier_anchors_ok,
            "anchor_values": published_expected,
            "engine_ok": frontier_engine_ok,
            "exact_vertex_ok": frontier_exact_vertex_ok,
        },
        "comparison": {
            "rows": comp_compact,
            "row_count": len(comp),
            "certified": certified_n,
            "no_cert": no_cert_n,
            "status_ok": comparison_status_ok,
            "stale_checks": comp_stale_checks,
            "is_stale": comparison_stale,
        },
        "anchors": {
            "expected": anchors,
            "readme_anchors_ok": readme_anchors_ok,
            "readme_tripwire_claim": readme_tripwire_claim,
            "report_anchors_ok": report_anchors_ok,
            "report_corrected_claim": report_corrected_claim,
            "report_stale_diagnosis_ok": report_stale_diagnosis_ok,
        },
        "gate_smoke": gate,
        "orchestrator": {"gates": orch, "count": len(orch),
                         "all_true": gates_all_true},
        "frontier_log": {
            "lines": frontier_log_lines,
            "says_25_40": frontier_log_25_40,
            "says_stage_r": frontier_log_stage,
            "header_only": frontier_log_header_only,
            "report_9_28": report_9_28,
            "report_25_40": report_25_40,
            "stale_header": bool(frontier_log_25_40 and report_9_28),
        },
        "gate_report": {
            "second_sortie": gate_report_second,
            "mentions_sortie3": gate_report_sortie3,
        },
        "certification_report": {
            "pass": cert_rep_pass,
            "fail": cert_rep_fail,
            "summary_ok": cert_rep_summary,
            "golay": cert_rep_golay,
            "mentions_sortie": cert_rep_sortie,
            "carried_not_rerun": True,
            "ok": cert_rep_ok,
        },
    }


# ---------------------------------------------------------------------------
#  Perturbations

def perturbations(certs: Dict[str, Any], rows: Sequence[Dict[str, Any]],
                  tables: Dict[str, Any]) -> Dict[str, Any]:
    root = sortie3_dir() / "phantom-hunt/certs/sortie3"
    pi_lo, pi_hi = _pi_interval(40)
    base = json.loads((root / "R_d1_m9_b1.0.json").read_text(
        encoding="utf-8"), parse_float=Fraction)

    c1 = dict(base)
    c1["U_laguerre"] = list(base["U_laguerre"])
    c1["U_laguerre"][2] = Fraction(c1["U_laguerre"][2]) + 1
    refused_u = not verify_certificate(c1, pi_lo, pi_hi)["ok"]

    c2 = dict(base)
    c2["V_monomial"] = list(base["V_monomial"])
    c2["V_monomial"][1] = Fraction(c2["V_monomial"][1]) + 1
    refused_v = not verify_certificate(c2, pi_lo, pi_hi)["ok"]

    c3 = dict(base)
    c3["bound_square"] = str(Fraction(base["bound_square"]) + 1)
    refused_bound = not verify_certificate(c3, pi_lo, pi_hi)["ok"]

    c4 = dict(base)
    c4["nomega"] = int(base["nomega"]) + 1
    refused_nomega = not verify_certificate(c4, pi_lo, pi_hi)["ok"]

    front = _load_csv(root.parents[1] / "sortie3_frontier_table.csv")
    changed = [dict(r) for r in front]
    changed[0]["certified_center_bound"] = "9.999999"
    gate = _gate_smoke(sortie3_dir())
    cert_round = {tag: c["round6"] for tag, c in certs["certs"].items()}
    refused_frontier = not _frontier_evidence_ok(
        changed, cert_round, certs["best_round_by_tag"], gate["round6"])
    out = {
        "U_changed_refused": bool(refused_u),
        "V_changed_refused": bool(refused_v),
        "bound_square_changed_refused": bool(refused_bound),
        "nomega_changed_refused": bool(refused_nomega),
        "frontier_value_changed_refused": bool(refused_frontier),
    }
    out["all_refused"] = bool(all(out.values()))
    return out


# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    t0 = time.monotonic_ns()
    files = folder_files()
    kinds = Counter(_kind(rel) for rel in files)
    total_bytes = sum(v["bytes"] for v in files.values())
    man = manifest_check(files)
    chk = checksums_check(files)
    cross = cross_folder_check(files)
    src = source_scan(files)
    rows = _load_ledger()
    pi_lo, pi_hi = _pi_interval(40)
    certs = certificates_audit(rows, pi_lo, pi_hi)
    led = ledger_audit(rows, certs)
    tables = tables_logs_audit(rows, certs, led)
    pert = perturbations(certs, rows, tables)

    marks: Dict[str, bool] = {}
    marks["M1"] = bool(
        len(files) == 74 and total_bytes == 946346
        and dict(sorted(kinds.items())) == {
            "DS_Store": 1, "BibTeX": 1, "JSON": 29, "Python": 14,
            "TeX": 12, "csv": 2, "jsonl": 1, "log": 8, "markdown": 2,
            "sha256": 1, "text": 3}
        and man["entries"] == 72 and man["present"] == 71
        and man["absent"] == ["Designed-Dimensions_Study.pdf"]
        and man["extra"] == [".DS_Store", "CHECKSUMS.sha256", "README.txt"]
        and man["manifest_itself_listed"] and not man["duplicates"]
        and chk["entries"] == 71 and chk["present"] == 70
        and chk["matched"] == 70 and chk["stale"] == []
        and chk["absent"] == ["Designed-Dimensions_Study.pdf"]
        and len(chk["extra"]) == 4 and chk["all_full_sha256"]
        and src["python_files"] == 14 and src["roles_complete"]
        and src["sortie3_count"] == 5 and src["carried_count"] == 9
        and cross["all_identical"] and len(cross["identical"]) == 4
        and not cross["fourth_certs_sortie3_present"]
        and cross["supplies_missing_certs"]
        and not any("__pycache__" in r or r.endswith(".pyc")
                    for r in files))
    marks["M2"] = bool(
        src["totals"] == {
            "float_literals": 268, "float_calls": 98, "clock_calls": 41,
            "math_calls": 26, "math_pi": 0, "hash_sites": 0,
            "random_sites": 2}
        and src["float_free_files"] == 14 and src["blocked_count"] == 6
        and src["third_party_count"] == 6 and len(src["numpy_files"]) == 4
        and len(src["scipy_files"]) == 4 and len(src["mpmath_files"]) == 4
        and len(src["sympy_files"]) == 1 and src["gmpy2_files"] == []
        and src["flint_files"] == [] and src["ph_conic_logic_ok"]
        and src["doc_claim_gmpy2"] and src["report_claim_gmpy2"]
        and src["claim_unsupported"] and src["cert_count"] == 24
        and src["certs_with_dyadic_denominators"] == 0
        and src["tp_dyadic"] == 0 and src["v0_dyadic"] == 0
        and src["coeff_dyadic"] == 0 and src["dyadic_claim_qualified"])
    marks["M3"] = bool(
        certs["count"] == 24 and certs["all_ok"]
        and certs["all_odd_degree"] and certs["all_lc_parity"]
        and certs["tag_match"] and certs["all_cert_rows_match"]
        and certs["ledger_bodies_verified"] == 26
        and certs["extra_body_rows"] == [14, 17]
        and certs["extra_bodies_ok"]
        and certs["all_ledger_bodies_verified"]
        and certs["cert_files_not_best"] == ["R_d3_m11_b1.0"]
        and certs["cert_file_collision"]["rows"] == [14, 17, 20]
        and certs["cert_file_collision"]["best_row"] == 17
        and certs["cert_file_collision"]["cert_row"] == 20
        and certs["cert_file_collision"]["best_round"] == "0.271386"
        and certs["cert_file_collision"]["cert_round"] == "0.301443"
        and certs["cert_file_collision"]["best_body_verified"]
        and certs["cert_file_collision"]["all_rows_verified"]
        and led["report_headlines_ok"]
        and led["d3_headline_from_ledger_only"]
        and led["gain_table_ok"])
    s = led["summary"]
    marks["M4"] = bool(
        s["rows"] == 76 and s["ok_count"] == 26 and s["failed_count"] == 50
        and s["distinct_count"] == 70 and s["distinct_ok_tags"] == 24
        and s["duplicate_tags"] == [
            "R_d3_m11_b1.0", "R_d3_m15_b1.0", "R_d3_m19_b1.0"]
        and s["duplicate_ok_tags"] == {"R_d3_m11_b1.0": 3}
        and s["duplicates"] == 6
        and s["stages"] == {"F": 17, "H": 14, "PAR": 3, "R": 42}
        and s["ok_stages"] == {"F": 6, "H": 1, "R": 19}
        and s["ok_engines"] == {"refined": 13, "sortie2": 13}
        and s["ok_refined"] == {"False": 4, "None": 9, "True": 13}
        and s["time_total"] == "4411/5"
        and s["tripwire_fields"] == 26 and s["tripwire_ok"] == 26
        and s["tripwire_violations"] == 0 and s["failed_with_tripwire"] == 0
        and led["tripwire_claim_limited"]
        and led["reason_categories"] == {
            "G-side 1 root": 18, "G-side 2 roots": 6,
            "G-side 3 roots": 3, "W 2 roots": 4,
            "pass-1 LP infeasible": 1, "pass-2 LP infeasible": 15,
            "pass-2 LP model error": 2, "structure inconsistent": 1}
        and len(led["parity_rows"]) == 3
        and led["parity_named_in_reasons"] == 0
        and led["parity_claim"] and led["report_parity_claim_refused"]
        and led["parity_law_holds_on_certificates"]
        and led["plan_claim"] and led["plan_ledger_gap"] == 4
        and led["wall_consistent"] and led["no_ok_m_21_plus"])
    fr = tables["frontier"]
    cmp_ = tables["comparison"]
    anc = tables["anchors"]
    marks["M5"] = bool(
        fr["row_count"] == 17 and fr["matches_evidence"]
        and fr["not_matching_cert_file"] == ["R_d3_m11_b1.0"]
        and fr["anchors_ok"] and fr["engine_ok"] and fr["exact_vertex_ok"]
        and cmp_["row_count"] == 6 and cmp_["status_ok"]
        and cmp_["certified"] == 5 and cmp_["no_cert"] == 1
        and cmp_["is_stale"] and anc["readme_anchors_ok"]
        and anc["readme_tripwire_claim"] and anc["report_anchors_ok"]
        and anc["report_corrected_claim"] and anc["report_stale_diagnosis_ok"]
        and tables["gate_smoke"]["ok"]
        and tables["gate_smoke"]["round6"] == "28.515043"
        and tables["orchestrator"]["all_true"]
        and tables["orchestrator"]["count"] == 6
        and tables["frontier_log"]["lines"] == 7
        and tables["frontier_log"]["header_only"]
        and tables["frontier_log"]["stale_header"]
        and tables["frontier_log"]["says_25_40"]
        and tables["frontier_log"]["report_9_28"]
        and tables["gate_report"]["second_sortie"]
        and not tables["gate_report"]["mentions_sortie3"]
        and tables["certification_report"]["ok"]
        and tables["certification_report"]["pass"] == 60
        and tables["certification_report"]["fail"] == 0
        and tables["certification_report"]["golay"]
        and not tables["certification_report"]["mentions_sortie"])
    marks["M6"] = bool(pert["all_refused"] and all(marks.values()))
    met = [m for m in MARKS if marks[m]]
    missed = [m for m in MARKS if not marks[m]]
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    return {
        "marks": {"declared": list(MARKS), "met": met, "missed": missed,
                  "count": len(MARKS), "met_count": len(met)},
        "folder": {"files": len(files), "bytes": total_bytes,
                   "kinds": dict(sorted(kinds.items()))},
        "manifest": man,
        "checksums": chk,
        "cross_folder": cross,
        "source": src,
        "certificates": certs,
        "ledger": led,
        "tables": tables,
        "perturbations": pert,
        "time_ms": elapsed_ms,
    }
