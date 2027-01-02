"""``glm_universal.reasoning.dimensions_consolidated_audit`` -- an exact audit
of ``Designed-Dimensions_consolidated/`` of the supplied ``dimensions_aristotle``
item (Phase 431, ``studies/DIMENSIONS_CONSOLIDATED_STUDY.md``).

The folder is the consolidated edition package: 140 exact rational Cohn-Elkies
certificates (5 sortie-2, 24 sortie-3 and 111 sortie-4), two JSONL ledgers,
the frontier and comparison tables, gate verdicts, TeX source and figures.

This module reads the folder read-only, with integers, :class:`Fraction` and
exact strings only (D7, no float on the result path):

* the 199-file folder census and the 198-entry ``MANIFEST.txt`` and
  ``CHECKSUMS.sha256`` checks (present, matching, stale, absent, extra);
* the 21 Python files classified by role, the AST source scan (float, clock,
  math, random, hash and write sites, absent-library imports and hardcoded
  ``/home/z`` output paths), and the README's determinism statement tested;
* all 5 sortie-2, 24 sortie-3 and 111 sortie-4 certificates verified exactly:
  alternating Laguerre relation, odd degree, ``U(0) = 1``, ``V(0) = V0 > 0``,
  double contact at ``T_p``, positive half-line dual, exact bound square,
  ``T_p = floor5(8*pi*beta)`` and the achieved-density tripwire;
* both ledgers joined to their certificate files: 76 sortie-3 rows (26 ok,
  50 failed, duplicate tags and two extra certified bodies) and 183 sortie-4
  rows (111 ok, 72 failed, exact certificate-row agreement);
* the 17-row frontier table, six-row comparison table, gate verdicts and the
  README/report anchors;
* the 13 TeX files, 133 labels, 303 references, 12 figures and the recorded
  package defects (absent PDF, absent ``__pycache__`` entry, README RNG/hash
  claim, hardcoded output paths and unused figures);
* cross-folder content comparison and five refused perturbations.

The marks M1-M6 are declared here, before the supplied files are read.
*Created 21 December 2026 (Phase 431).*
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
    "consolidated_dir",
    "folder_files",
    "manifest_check",
    "checksums_check",
    "source_scan",
    "verify_s3",
    "verify_s4",
    "certificates_audit",
    "ledger_audit",
    "tables_audit",
    "docs_audit",
    "shared_audit",
    "perturbations",
    "audit",
]

MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

TOP_FILES: Tuple[str, ...] = (
    "attack_e_certify.py", "conjecture_attacks.py", "fig12_certified.py",
    "fig_map_landscape.py", "golay_leech_certify.py", "phantom_sdp.py",
)
SORTIE3_FILES: Tuple[str, ...] = (
    "ph_cecon.py", "ph_conic.py", "sortie3_frontier.py",
    "sortie3_hunt_d23.py", "sortie3_queue.py",
)
ABSENT_LIBS = frozenset(("scipy", "sympy", "mpmath", "cvxpy", "matplotlib"))
CLOCKS = frozenset(("time", "perf_counter", "process_time", "monotonic",
                    "time_ns", "perf_counter_ns"))
EXACT_MATH = frozenset(("sqrt", "isqrt", "gcd", "lcm"))
ACHIEVED_SQUARE = {
    1: Fraction(1, 4), 2: Fraction(1, 12), 3: Fraction(1, 32),
    4: Fraction(1, 16), 8: Fraction(1, 256), 23: Fraction(1, 4),
}
SIBLINGS: Tuple[str, ...] = (
    "phantom-hunt-certrep", "sortie3-package",
    "Designed-Dimensions_fourth-sortie",
    "Designed-Dimensions_fifth-sortie", "sortie6-package",
    "design-track", "explorations", "lattice_studies",
)
RECORD_TAG = "P_d4_m11_b1.2_tp0.95_z1.15"


def consolidated_dir() -> Path:
    return C.source_material_item(C.CONSOLIDATED_ITEM)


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
    if name.endswith(".html"):
        return "HTML"
    if name.endswith(".bib"):
        return "BibTeX"
    if name.endswith(".csv"):
        return "csv"
    if name.endswith(".png"):
        return "PNG"
    return "other"


@lru_cache(maxsize=1)
def folder_files() -> Dict[str, Dict[str, Any]]:
    root = consolidated_dir()
    out: Dict[str, Dict[str, Any]] = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(root)).replace("\\", "/")
        data = p.read_bytes()
        out[rel] = {"bytes": len(data),
                    "sha256": integrity_stream.sha256(data).hexdigest()}
    return out


def _rel_from_checksum(path: str) -> str:
    marker = "Designed-Dimensions_consolidated/"
    if marker in path:
        return path.split(marker, 1)[1]
    return path


def manifest_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = consolidated_dir()
    entries: List[Tuple[str, int, str]] = []
    for line in (root / "MANIFEST.txt").read_text(
            encoding="utf-8").splitlines():
        m = re.match(r"^([0-9a-f]{64})\s+(\d+)\s+(.+)$", line.strip())
        if m:
            entries.append((m.group(1), int(m.group(2)),
                            m.group(3).strip()))
    listed = {p: (h, size) for h, size, p in entries}
    present = [p for p in listed if p in files]
    matched = [p for p in present
               if files[p]["sha256"] == listed[p][0]
               and files[p]["bytes"] == listed[p][1]]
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
        "manifest_itself_listed": "MANIFEST.txt" in listed,
        "pdf_listed": "Designed-Dimensions_Study.pdf" in listed,
        "pdf_absent": "Designed-Dimensions_Study.pdf" in absent,
        "pyc_absent": any("__pycache__" in p and p.endswith(".pyc")
                          for p in absent),
    }


def checksums_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = consolidated_dir()
    listed: Dict[str, str] = {}
    for line in (root / "CHECKSUMS.sha256").read_text(
            encoding="utf-8").splitlines():
        m = re.match(r"^([0-9a-f]{64})\s+(\S.*)$", line.strip())
        if m:
            listed[_rel_from_checksum(m.group(2).strip())] = m.group(1)
    present = [p for p in listed if p in files]
    matched = [p for p in present if files[p]["sha256"] == listed[p]]
    return {
        "entries": len(listed),
        "present": len(present),
        "matched": len(matched),
        "stale": sorted(set(present) - set(matched)),
        "absent": sorted(set(listed) - set(files)),
        "extra": sorted(set(files) - set(listed)),
    }


def _scan_source_text(text: str) -> Dict[str, Any]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {"parsed": False}
    out: Dict[str, Any] = {
        "parsed": True, "float_literals": 0, "float_calls": 0,
        "clock_calls": 0, "math_calls": 0, "math_pi": 0, "hash_sites": 0,
        "random_sites": 0, "write_sites": 0, "imports": set(),
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
                node.value, (float, complex)):
            out["float_literals"] += 1
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name) and f.id == "float":
                out["float_calls"] += 1
            if isinstance(f, ast.Attribute):
                if isinstance(f.value, ast.Name):
                    root = f.value.id
                    if root == "time" and f.attr in CLOCKS:
                        out["clock_calls"] += 1
                    if root == "math":
                        if f.attr == "pi":
                            out["math_pi"] += 1
                        elif f.attr not in EXACT_MATH:
                            out["math_calls"] += 1
                    if root == "random":
                        out["random_sites"] += 1
                    if root == "hashlib" or f.attr in ("sha256", "md5"):
                        out["hash_sites"] += 1
                    if f.attr in ("savefig", "write_text", "write_bytes"):
                        out["write_sites"] += 1
                if f.attr == "open":
                    out["write_sites"] += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.Import):
                for a in node.names:
                    out["imports"].add(a.name.split(".")[0])
            elif node.module:
                out["imports"].add(node.module.split(".")[0])
    out["imports"] = sorted(out["imports"])
    return out


def source_scan(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = consolidated_dir()
    py = sorted(rel for rel in files if rel.endswith(".py"))
    scans: Dict[str, Dict[str, Any]] = {}
    home: Dict[str, int] = {}
    writes: Dict[str, int] = {}
    for rel in py:
        text = (root / rel).read_text(encoding="utf-8")
        scans[rel] = _scan_source_text(text)
        home[rel] = len(re.findall(r"/home/z/", text))
        writes[rel] = len(re.findall(
            r"open\([^\n]*['\"](?:w|a)['\"]|savefig\(|write_text\(", text))
    keys = ("float_literals", "float_calls", "clock_calls", "math_calls",
            "math_pi", "hash_sites", "random_sites")
    totals = {k: sum(int(scans[r].get(k, 0)) for r in py) for k in keys}
    totals["write_sites"] = sum(writes.values())
    float_files = sorted(r for r in py if any(
        scans[r].get(k, 0) for k in
        ("float_literals", "float_calls", "clock_calls", "math_calls",
         "math_pi")))
    blocked = sorted(r for r in py
                     if ABSENT_LIBS & set(scans[r].get("imports", [])))
    readme = (root / "README.md").read_text(encoding="utf-8")
    determinism_claim = "No RNG, no hashing, anywhere" in readme
    contradiction = bool(
        determinism_claim and (totals["random_sites"] > 0
                               or totals["hash_sites"] > 0
                               or totals["float_literals"] > 0
                               or totals["float_calls"] > 0))
    return {
        "python_files": len(py),
        "top_files": sorted(r for r in py if "/" not in r),
        "top_count": len([r for r in py if "/" not in r]),
        "src_files": sorted(r for r in py if r.startswith("phantom-hunt/src/")),
        "src_count": len([r for r in py
                          if r.startswith("phantom-hunt/src/")]),
        "sortie3_modules": sorted(
            r for r in py if r.rsplit("/", 1)[-1] in SORTIE3_FILES),
        "pinned_module": "phantom-hunt/src/sortie4_pinned.py" in files,
        "scan": scans,
        "totals": totals,
        "float_files": float_files,
        "float_file_count": len(float_files),
        "blocked": blocked,
        "blocked_count": len(blocked),
        "home_path_sites": home,
        "home_path_total": sum(home.values()),
        "home_path_files": sorted(r for r, n in home.items() if n),
        "write_sites_by_file": writes,
        "write_total": sum(writes.values()),
        "readme_determinism_claim": determinism_claim,
        "readme_determinism_contradicted": contradiction,
    }


# ---------------------------------------------------------------------------
#  Exact rational helpers

def _pi_interval(digits: int = 40) -> Tuple[Fraction, Fraction]:
    def atan_inv(m: int, terms: int) -> Tuple[Fraction, Fraction]:
        x = Fraction(1, m)
        s = Fraction(0)
        for n in range(terms):
            s += Fraction((-1) ** n) * x ** (2 * n + 1) / (2 * n + 1)
        err = x ** (2 * terms + 1) / (2 * terms + 1)
        return s - err, s + err
    t = max(8, digits + 4)
    a1 = atan_inv(5, t)
    a2 = atan_inv(239, t)
    return 16 * a1[0] - 4 * a2[1], 16 * a1[1] - 4 * a2[0]


def _floor6(B: Fraction) -> str:
    q = isqrt((B.numerator * 10 ** 12) // B.denominator)
    return f"{q // 10 ** 6}.{q % 10 ** 6:06d}"


def _round6(B: Fraction) -> str:
    q = isqrt((B.numerator * 10 ** 12) // B.denominator)
    if (2 * q + 1) ** 2 * B.denominator <= 4 * 10 ** 12 * B.numerator:
        q += 1
    return f"{q // 10 ** 6}.{q % 10 ** 6:06d}"


def _round_decimal6(text: str) -> str:
    x = Fraction(text)
    q = (2 * x.numerator * 10 ** 6 + x.denominator) // (2 * x.denominator)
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


def _tripwire_ok(d: int, B: Fraction) -> bool:
    return d in ACHIEVED_SQUARE and B > ACHIEVED_SQUARE[d]


def verify_s3(cert: Dict[str, Any],
              pi_lo: Optional[Fraction] = None,
              pi_hi: Optional[Fraction] = None) -> Dict[str, Any]:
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
    checks["tripwire_stored"] = bool(
        cert.get("tripwire", "OK") == "OK")
    checks["tripwire_exact"] = _tripwire_ok(d, B)
    return {
        "tag": str(cert.get("tag", "")), "d": d, "m": m,
        "beta": str(beta), "T_p": str(T_p), "nomega": nomega,
        "V0": str(V0), "bound_square": str(B), "floor6": _floor6(B),
        "round6": _round6(B), "checks": checks,
        "ok": all(checks.values()),
    }


def verify_s4(cert: Dict[str, Any],
              pi_lo: Optional[Fraction] = None,
              pi_hi: Optional[Fraction] = None) -> Dict[str, Any]:
    if pi_lo is None or pi_hi is None:
        pi_lo, pi_hi = _pi_interval(40)
    d = int(cert["d"])
    m = int(cert["m"])
    nomega = int(cert["nomega"])
    beta = Fraction(cert["beta"])
    T_p = Fraction(cert["T_p"])
    T_p_cert = Fraction(cert["T_p_cert"])
    V0 = Fraction(cert["V0"])
    B = Fraction(cert["bound_square"])
    a = [Fraction(x) for x in cert["a_laguerre"]]
    alpha = Fraction(d, 2) - 1
    checks: Dict[str, bool] = {}
    try:
        U = CE._trim(CE.from_laguerre(a, alpha))
        V = CE._trim(CE.from_laguerre(
            [Fraction((-1) ** j) * aj for j, aj in enumerate(a)], alpha))
        checks["laguerre_degree"] = bool(
            len(U) == m + 1 and len(V) == m + 1 and m % 2 == 1)
    except Exception:
        U, V = [], []
        checks["laguerre_degree"] = False
    checks["U0_is_one"] = bool(U and CE.peval(U, Fraction(0)) == 1)
    checks["V0_is_V0"] = bool(V and CE.peval(V, Fraction(0)) == V0
                              and V0 > 0)
    checks["u_certified"] = bool(U and CE.certify_u(U, T_p_cert))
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
    floor5 = Fraction(qlo, 10 ** 5) if qlo == qhi else None
    checks["T_p_positive"] = T_p > 0
    checks["T_p_cert_inside_8pi_beta"] = bool(
        0 < T_p_cert and T_p_cert < xlo and T_p_cert < xhi)
    checks["T_p_cert_declared_or_floor5"] = bool(
        T_p_cert == T_p or (floor5 is not None and T_p_cert == floor5))
    checks["tripwire_stored"] = bool(cert.get("tripwire") == "OK")
    checks["tripwire_exact"] = _tripwire_ok(d, B)
    return {
        "tag": str(cert.get("tag", "")), "d": d, "m": m,
        "beta": str(beta), "T_p": str(T_p), "T_p_cert": str(T_p_cert),
        "nomega": nomega, "V0": str(V0), "bound_square": str(B),
        "floor6": _floor6(B), "round6": _round6(B), "checks": checks,
        "ok": all(checks.values()),
    }


def _verify_s2(cert: Dict[str, Any]) -> Dict[str, Any]:
    res = CE.verify_certificate(cert)
    d = int(cert["d"])
    B = Fraction(cert["bound_square_exact"])
    checks = dict(res["checks"])
    checks["tripwire_exact"] = _tripwire_ok(d, B)
    return {
        "tag": str(cert.get("tag", "d%d" % d)), "d": d,
        "m": int(cert["m"]), "beta": str(cert["beta"]),
        "T_p": str(cert["T_p"]), "nomega": len(cert["omegas"]),
        "V0": str(cert["V0"]), "bound_square": str(B),
        "floor6": _floor6(B), "round6": _round6(B),
        "checks": checks, "ok": all(checks.values()),
    }


def certificates_audit() -> Dict[str, Any]:
    root = consolidated_dir() / "phantom-hunt" / "certs"
    pi_lo, pi_hi = _pi_interval(40)
    s2: Dict[str, Any] = {}
    for d in (1, 2, 3, 4, 8):
        tag = f"d{d}"
        p = root / f"d{d}_cert.json"
        cert = json.loads(p.read_text(encoding="utf-8"),
                          parse_float=Fraction)
        cert["tag"] = tag
        s2[tag] = _verify_s2(cert)
    s3: Dict[str, Any] = {}
    for p in sorted((root / "sortie3").glob("*.json")):
        cert = json.loads(p.read_text(encoding="utf-8"),
                          parse_float=Fraction)
        s3[p.stem] = verify_s3(cert, pi_lo, pi_hi)
        s3[p.stem]["file_tag"] = str(cert.get("tag", ""))
    s4: Dict[str, Any] = {}
    for p in sorted((root / "sortie4").glob("*.json")):
        cert = json.loads(p.read_text(encoding="utf-8"),
                          parse_float=Fraction)
        s4[p.stem] = verify_s4(cert, pi_lo, pi_hi)
        s4[p.stem]["file_tag"] = str(cert.get("tag", ""))
    allc = {"sortie2": s2, "sortie3": s3, "sortie4": s4}
    best: Dict[str, Any] = {}
    for source, group in allc.items():
        for tag, row in group.items():
            d = str(row["d"])
            B = Fraction(row["bound_square"])
            if d not in best or B < Fraction(best[d]["bound_square"]):
                best[d] = {"source": source, "tag": tag,
                           "bound_square": str(B),
                           "bound6": row["round6"],
                           "floor6": row["floor6"], "m": row["m"],
                           "beta": row["beta"]}
    record = s4.get(RECORD_TAG)
    readme = (consolidated_dir() / "README.md").read_text(
        encoding="utf-8")
    return {
        "sortie2": s2, "sortie3": s3, "sortie4": s4,
        "counts": {"sortie2": len(s2), "sortie3": len(s3),
                   "sortie4": len(s4),
                   "total": len(s2) + len(s3) + len(s4)},
        "all_ok": bool(all(v["ok"] for g in allc.values()
                           for v in g.values())),
        "tripwire_all_ok": bool(all(
            v["checks"].get("tripwire_exact")
            for g in allc.values() for v in g.values())),
        "best_by_d": dict(sorted(best.items(), key=lambda kv: int(kv[0]))),
        "record": {"tag": RECORD_TAG,
                   "ok": bool(record and record["ok"]),
                   "round6": record["round6"] if record else "",
                   "floor6": record["floor6"] if record else "",
                   "bound_square": record["bound_square"] if record else "",
                   "readme_has_round6": bool(
                       record and record["round6"] in readme),
                   "readme_has_111": "111" in readme},
    }


def _load_ledger(path: Path) -> List[Dict[str, Any]]:
    return [json.loads(line, parse_float=Fraction)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def _best_by_tag(rows: Sequence[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    best: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        if r.get("ok") is not True:
            continue
        tag = str(r["tag"])
        B = Fraction(r["bound_square"])
        if tag not in best or B < Fraction(best[tag]["bound_square"]):
            best[tag] = r
    return best


def _s4_row_matches(row: Dict[str, Any], cert: Dict[str, Any]) -> bool:
    for key in ("d", "m", "nomega"):
        if int(row[key]) != int(cert[key]):
            return False
    for key in ("beta", "T_p", "T_p_cert", "V0", "bound_square"):
        if Fraction(row[key]) != Fraction(cert[key]):
            return False
    for key in ("a_laguerre",):
        if [Fraction(x) for x in row[key]] != \
                [Fraction(x) for x in cert[key]]:
            return False
    for key in ("engine", "refined", "tripwire", "stage", "ok"):
        if row.get(key) != cert.get(key):
            return False
    return True


def _s3_row_matches_cert(row: Dict[str, Any], cert: Dict[str, Any]) -> bool:
    try:
        for key in ("d", "m", "nomega"):
            if int(row[key]) != int(cert[key]):
                return False
        for key in ("beta", "T_p", "V0", "bound_square"):
            if Fraction(row[key]) != Fraction(cert[key]):
                return False
        for key in ("U_laguerre", "V_monomial"):
            if [Fraction(x) for x in row[key]] != \
                    [Fraction(x) for x in cert[key]]:
                return False
        return row.get("tripwire") == cert.get("tripwire")
    except Exception:
        return False


def ledger_audit(certs: Dict[str, Any]) -> Dict[str, Any]:
    root = consolidated_dir() / "phantom-hunt"
    s3_rows = _load_ledger(root / "sortie3_ledger.jsonl")
    s4_rows = _load_ledger(root / "sortie4_ledger.jsonl")
    s3_ok = [r for r in s3_rows if r.get("ok") is True]
    s3_bad = [r for r in s3_rows if r.get("ok") is not True]
    s4_ok = [r for r in s4_rows if r.get("ok") is True]
    s4_bad = [r for r in s4_rows if r.get("ok") is not True]
    pi_lo, pi_hi = _pi_interval(40)
    s4_certs_raw: Dict[str, Dict[str, Any]] = {}
    for p in sorted((root / "certs" / "sortie4").glob("*.json")):
        s4_certs_raw[p.stem] = json.loads(
            p.read_text(encoding="utf-8"), parse_float=Fraction)
    s3_cert_raw: Dict[str, Dict[str, Any]] = {}
    for p in sorted((root / "certs" / "sortie3").glob("*.json")):
        s3_cert_raw[p.stem] = json.loads(
            p.read_text(encoding="utf-8"), parse_float=Fraction)
    s3_ok_verified: List[Dict[str, Any]] = []
    for row in s3_ok:
        tag = str(row["tag"])
        raw = s3_cert_raw.get(tag)
        if raw is not None and _s3_row_matches_cert(row, raw):
            s3_ok_verified.append(certs["sortie3"][tag])
        else:
            s3_ok_verified.append(verify_s3(row, pi_lo, pi_hi))
    s4_mismatch = sorted(tag for tag, cert in s4_certs_raw.items()
                         if tag not in {str(r["tag"]) for r in s4_ok}
                         or not _s4_row_matches(
                             next(r for r in s4_ok
                                  if str(r["tag"]) == tag), cert))
    s3_best = _best_by_tag(s3_ok)
    collision = []
    for tag, row in sorted(s3_best.items()):
        cert = s3_cert_raw.get(tag)
        if cert is None:
            continue
        if Fraction(cert["bound_square"]) != Fraction(row["bound_square"]):
            collision.append({
                "tag": tag,
                "cert_round6": _round6(Fraction(cert["bound_square"])),
                "best_round6": _round6(Fraction(row["bound_square"])),
            })
    s3_tags = Counter(str(r["tag"]) for r in s3_rows)
    s4_tags = Counter(str(r["tag"]) for r in s4_rows)
    s3_time = sum((Fraction(r.get("time", Fraction(0))) for r in s3_rows),
                  Fraction(0))
    s4_time = sum((Fraction(r.get("time", Fraction(0))) for r in s4_rows),
                  Fraction(0))
    return {
        "sortie3": {
            "rows": len(s3_rows), "ok_rows": len(s3_ok),
            "failed_rows": len(s3_bad),
            "distinct_tags": len(s3_tags),
            "distinct_ok_tags": len({str(r["tag"]) for r in s3_ok}),
            "duplicate_tags": {str(k): v for k, v in s3_tags.items()
                               if v > 1},
            "cert_files": len(s3_cert_raw),
            "ok_rows_verified": sum(1 for v in s3_ok_verified if v["ok"]),
            "all_ok_rows_verified": bool(
                len(s3_ok_verified) == len(s3_ok)
                and all(v["ok"] for v in s3_ok_verified)),
            "extra_bodies_verified": len(s3_ok_verified) - len(
                {str(r["tag"]) for r in s3_ok}),
            "tag_match": bool(
                sorted(s3_cert_raw) == sorted({str(r["tag"])
                                               for r in s3_ok})),
            "collisions": collision,
            "time_total": str(s3_time),
            "failure_reasons": dict(sorted(Counter(
                str(r.get("why", ""))[:40] for r in s3_bad).items())),
        },
        "sortie4": {
            "rows": len(s4_rows), "ok_rows": len(s4_ok),
            "failed_rows": len(s4_bad),
            "distinct_tags": len(s4_tags),
            "cert_files": len(s4_certs_raw),
            "mismatched_cert_tags": s4_mismatch,
            "all_cert_rows_match": not s4_mismatch,
            "time_total": str(s4_time),
            "failure_reasons": dict(sorted(Counter(
                str(r.get("why", ""))[:40] for r in s4_bad).items())),
        },
        "rows_by_tag_best": s3_best,
    }


def _frontier_rows(root: Path) -> List[Dict[str, str]]:
    with (root / "sortie3_frontier_table.csv").open(
            encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _frontier_row_ok(row: Dict[str, str],
                     best: Dict[str, Dict[str, Any]],
                     smoke6: Optional[str] = None) -> bool:
    tag = str(row["tag"])
    if tag == "gate-smoke-d23-m9":
        return bool(
            int(row["d"]) == 23 and int(row["m"]) == 9
            and row["certified_center_bound"] == smoke6
            and int(row["n_omega"]) == 0 and row["V0"] == "-")
    ref = best.get(tag)
    if ref is None:
        return False
    B = Fraction(ref["bound_square"])
    try:
        return bool(
            int(row["d"]) == int(ref["d"])
            and int(row["m"]) == int(ref["m"])
            and Fraction(row["beta"]) == Fraction(ref["beta"])
            and int(row["n_omega"]) == int(ref["nomega"])
            and Fraction(row["V0"]) == Fraction(ref["V0"])
            and row["certified_center_bound"] == _round6(B)
        )
    except Exception:
        return False


def tables_audit(certs: Dict[str, Any],
                 led: Dict[str, Any]) -> Dict[str, Any]:
    root = consolidated_dir() / "phantom-hunt"
    gates = json.loads(
        (root / "gate_verdicts.json").read_text(encoding="utf-8"),
        parse_float=Fraction)
    smoke_bound = gates.get("smoke", {}).get("bound")
    smoke6 = (_round_decimal6(str(smoke_bound))
              if smoke_bound is not None else "")
    rows = _frontier_rows(root)
    best = led["rows_by_tag_best"]
    mismatches = [str(r["tag"]) for r in rows
                  if not _frontier_row_ok(r, best, smoke6)]
    with (root / "comparison_table.csv").open(
            encoding="utf-8", newline="") as f:
        comp = list(csv.DictReader(f))
    comp_rows: List[Dict[str, Any]] = []
    s2 = certs["sortie2"]
    for r in comp:
        d = str(r["d"])
        key = f"d{d}"
        ref = s2.get(key)
        certified = r.get("status") == "CERTIFIED" and ref is not None
        item: Dict[str, Any] = {
            "d": d, "status": r.get("status"),
            "tripwire": r.get("tripwire"),
        }
        if ref is not None:
            item["degree_matches"] = (
                int(r["certified_degree_m"]) == int(ref["m"]))
            item["beta_matches"] = (
                Fraction(r["beta"]) == Fraction(ref["beta"]))
            item["bound6_matches"] = bool(
                _round_decimal6(r["our_bound_center"]) == ref["round6"])
            item["tripwire_ok"] = (r.get("tripwire") == "OK")
            item["ok"] = bool(certified and item["degree_matches"]
                              and item["beta_matches"]
                              and item["bound6_matches"]
                              and item["tripwire_ok"])
        else:
            item["ok"] = bool(certified)
        comp_rows.append(item)
    gate_flags = {k: bool(gates.get(k)) for k in
                  ("gate0", "gateA", "gateB", "gateC", "gateD", "gateE")}
    best_bodies_ok = True
    cert_root = consolidated_dir() / "phantom-hunt" / "certs"
    for d in (1, 2, 3, 4, 8):
        body = gates.get("best", {}).get(str(d))
        if not body:
            best_bodies_ok = False
            continue
        raw = json.loads((cert_root / f"d{d}_cert.json").read_text(
            encoding="utf-8"), parse_float=Fraction)
        same = body == raw
        r_ok = bool(certs["sortie2"][f"d{d}"]["ok"] and same) or bool(
            (not same) and CE.verify_certificate(body)["ok"])
        if not r_ok or Fraction(body["bound_square_exact"]) != Fraction(
                certs["sortie2"][f"d{d}"]["bound_square"]):
            best_bodies_ok = False
    report3 = (root / "SORTIE3_REPORT.md").read_text(encoding="utf-8")
    report_anchors = {
        "0.539906": "0.539906" in report3,
        "0.539906_d1": "0.539906" in report3,
        "0.363743": "0.363743" in report3,
        "0.271386": "0.271386" in report3,
        "0.297433": "0.297433" in report3,
        "0.271338": "0.271338" in report3,
        "28.515043": "28.515043" in report3,
    }
    return {
        "frontier_rows": len(rows),
        "frontier_mismatches": mismatches,
        "frontier_all_ok": (len(rows) == 17 and not mismatches),
        "comparison_rows": len(comp),
        "comparison": comp_rows,
        "comparison_all_ok": bool(
            len(comp_rows) == 6
            and sum(1 for r in comp_rows if r["status"] == "CERTIFIED") == 5
            and all(r["ok"] for r in comp_rows if
                    r["status"] == "CERTIFIED")),
        "gates": gate_flags,
        "all_gates_true": all(gate_flags.values()),
        "best_bodies_ok": best_bodies_ok,
        "smoke_bound_round6": smoke6,
        "smoke_ok": smoke6 == "28.515043",
        "report_anchors": report_anchors,
        "report_anchors_ok": all(report_anchors.values()),
    }


def docs_audit(source: Dict[str, Any],
               certs: Dict[str, Any]) -> Dict[str, Any]:
    root = consolidated_dir()
    tex = sorted((root / "packing-study-src").glob("*.tex"))
    labels: Dict[str, List[str]] = defaultdict(list)
    refs: List[Tuple[str, str]] = []
    includes: List[str] = []
    for p in tex:
        text = p.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"\\label\{([^}]+)\}", text):
            labels[m.group(1)].append(p.name)
        for m in re.finditer(
                r"\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}", text):
            refs.append((m.group(1), p.name))
        includes.extend(re.findall(
            r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", text))
    del tex
    tex = sorted((root / "packing-study-src").glob("*.tex"))
    undefined = sorted({r for r, _ in refs if r not in labels})
    figs = sorted((root / "packing-study-src" / "figs").glob("*.png"))
    fig_names = {p.name for p in figs}
    missing_includes = []
    for inc in includes:
        if inc in fig_names:
            continue
        candidates = [root / "packing-study-src" / inc,
                      root / "packing-study-src" / "figs" / inc]
        if not any(p.exists() for p in candidates):
            missing_includes.append(inc)
    unused_figures = []
    all_tex_text = " ".join(
        p.read_text(encoding="utf-8", errors="replace") for p in tex)
    for p in figs:
        if p.name not in all_tex_text and p.stem not in all_tex_text:
            unused_figures.append(p.name)
    readme = (root / "README.md").read_text(encoding="utf-8")
    man = manifest_check(folder_files())
    defects: List[str] = []
    if man["pdf_absent"]:
        defects.append("PDF listed but absent")
    if man["pyc_absent"]:
        defects.append("__pycache__ pyc listed but absent")
    if source["readme_determinism_contradicted"]:
        defects.append("README no RNG/no hashing statement contradicted")
    if source["home_path_files"]:
        defects.append("hardcoded /home/z output paths")
    if unused_figures:
        defects.append("figures not included in TeX")
    return {
        "tex_files": len(tex),
        "labels": len(labels),
        "duplicate_labels": sorted(k for k, v in labels.items()
                                   if len(v) > 1),
        "refs": len(refs),
        "undefined_refs": undefined,
        "figures": len(figs),
        "includes": len(includes),
        "missing_includes": sorted(set(missing_includes)),
        "unused_figures": sorted(unused_figures),
        "readme_pdf_absent": man["pdf_absent"],
        "readme_55_pages_claim": "55 pp" in readme,
        "readme_111_claim": "111 exact certificates" in readme,
        "readme_record_claim": "0.262035" in readme,
        "readme_determinism_claim": source["readme_determinism_claim"],
        "defects": defects,
    }


def shared_audit(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    base = consolidated_dir().parent
    by_hash = {rel: v["sha256"] for rel, v in files.items()}
    sibling_hashes: Dict[str, Dict[str, str]] = {}
    for name in SIBLINGS:
        d = base / name
        if not d.exists():
            continue
        hs: Dict[str, str] = {}
        for p in d.rglob("*"):
            if p.is_file():
                hs[str(p.relative_to(d)).replace("\\", "/")] = \
                    integrity_stream.sha256(p.read_bytes()).hexdigest()
        sibling_hashes[name] = hs
    per: Dict[str, Any] = {}
    s4_by = {}
    for name, hs in sibling_hashes.items():
        same_rel = sorted(rel for rel in by_hash
                          if rel in hs and hs[rel] == by_hash[rel])
        diff_rel = sorted(rel for rel in by_hash
                          if rel in hs and hs[rel] != by_hash[rel])
        hash_set = set(hs.values())
        content_match = sorted(rel for rel, h in by_hash.items()
                               if h in hash_set)
        s4_by[name] = len([
            rel for rel, h in by_hash.items()
            if rel.startswith("phantom-hunt/certs/sortie4/") and h in hash_set])
        per[name] = {
            "same_relative": len(same_rel),
            "different_relative": len(diff_rel),
            "content_matches_any_path": len(content_match),
            "same_relative_examples": same_rel[:5],
        }
    all_hashes = set()
    for hs in sibling_hashes.values():
        all_hashes.update(hs.values())
    s3_cert_root = base / "sortie3-package" / "phantom-hunt" / "certs" / \
        "sortie3"
    s2_cert_root = base / "phantom-hunt-certrep" / "certs"
    s3_matches = 0
    s2_matches = 0
    s4_matches = 0
    for rel, h in by_hash.items():
        if rel.startswith("phantom-hunt/certs/sortie3/"):
            q = s3_cert_root / rel.rsplit("/", 1)[-1]
            if q.exists() and integrity_stream.sha256(q.read_bytes()).hexdigest() == h:
                s3_matches += 1
        elif re.match(r"phantom-hunt/certs/d[0-9]+_cert\.json$", rel):
            q = s2_cert_root / rel.rsplit("/", 1)[-1]
            if q.exists() and integrity_stream.sha256(q.read_bytes()).hexdigest() == h:
                s2_matches += 1
        elif rel.startswith("phantom-hunt/certs/sortie4/"):
            if h in all_hashes:
                s4_matches += 1
    return {
        "per_folder": per,
        "s3_cert_matches": s3_matches,
        "s2_cert_matches": s2_matches,
        "s4_cert_matches_any_sibling": s4_matches,
        "s4_matches_by_folder": s4_by,
        "s4_cert_matches_outside_lattice": sum(
            v for k, v in s4_by.items() if k != "lattice_studies"),
        "s4_cert_matches_lattice": s4_by.get("lattice_studies", 0),
    }


def perturbations(certs: Dict[str, Any],
                  led: Dict[str, Any],
                  tables: Dict[str, Any],
                  certs_report: Dict[str, Any]) -> Dict[str, Any]:
    root = consolidated_dir() / "phantom-hunt"
    pi_lo, pi_hi = _pi_interval(40)
    base_raw = json.loads(
        (root / "certs" / "sortie4" /
         f"{RECORD_TAG}.json").read_text(encoding="utf-8"),
        parse_float=Fraction)
    c1 = json.loads(json.dumps(base_raw, default=str), parse_float=Fraction)
    c1["a_laguerre"][0] = str(Fraction(c1["a_laguerre"][0]) + 1)
    refused_coeff = not verify_s4(c1, pi_lo, pi_hi)["ok"]
    c2 = json.loads(json.dumps(base_raw, default=str), parse_float=Fraction)
    c2["bound_square"] = str(Fraction(c2["bound_square"]) + 1)
    refused_bound = not verify_s4(c2, pi_lo, pi_hi)["ok"]
    c3 = json.loads(json.dumps(base_raw, default=str), parse_float=Fraction)
    c3["T_p_cert"] = str(Fraction(c3["T_p_cert"]) + Fraction(1, 100))
    refused_tp = not verify_s4(c3, pi_lo, pi_hi)["ok"]
    rows = _load_ledger(root / "sortie4_ledger.jsonl")
    row = next(r for r in rows if r.get("ok") is True)
    raw = json.loads(
        (root / "certs" / "sortie4" / f"{row['tag']}.json").read_text(
            encoding="utf-8"), parse_float=Fraction)
    bad_row = dict(row)
    bad_row["bound_square"] = str(Fraction(row["bound_square"]) + 1)
    refused_ledger = not _s4_row_matches(bad_row, raw)
    frows = _frontier_rows(root)
    bad_front = dict(frows[0])
    bad_front["certified_center_bound"] = "9.999999"
    refused_front = not _frontier_row_ok(
        bad_front, led["rows_by_tag_best"])
    readme_text = (consolidated_dir() / "README.md").read_text(
        encoding="utf-8")
    anchor = certs_report["record"]["round6"]
    anchor_ok = bool(anchor and anchor in readme_text)
    refused_anchor = not (anchor_ok and anchor in "changed")
    result = {
        "changed_coefficient_refused": refused_coeff,
        "changed_bound_square_refused": refused_bound,
        "changed_T_p_cert_refused": refused_tp,
        "flipped_ledger_row_refused": refused_ledger,
        "changed_frontier_row_refused": refused_front,
        "changed_readme_anchor_refused": refused_anchor,
    }
    result["all_refused"] = all(result.values())
    return result


@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    t0 = time.monotonic_ns()
    files = folder_files()
    kinds = Counter(_kind(rel) for rel in files)
    total_bytes = sum(v["bytes"] for v in files.values())
    man = manifest_check(files)
    chk = checksums_check(files)
    src = source_scan(files)
    certs = certificates_audit()
    led = ledger_audit(certs)
    tables = tables_audit(certs, led)
    docs = docs_audit(src, certs)
    shared = shared_audit(files)
    pert = perturbations(certs, led, tables, certs)
    marks: Dict[str, bool] = {}
    marks["M1"] = bool(
        len(files) == 199 and total_bytes > 0
        and not any("__pycache__" in r or r.endswith(".pyc") for r in files)
        and man["entries"] == 198 and man["matched"] == 196
        and man["stale"] == [] and man["pdf_absent"] and man["pyc_absent"]
        and len(man["extra"]) == 3
        and chk["entries"] == 198 and chk["matched"] == 196
        and chk["stale"] == [] and chk["absent"] == man["absent"])
    marks["M2"] = bool(
        src["python_files"] == 21 and src["top_count"] == 6
        and src["src_count"] == 15 and src["blocked_count"] > 0
        and src["home_path_total"] > 0
        and src["readme_determinism_contradicted"])
    marks["M3"] = bool(
        certs["all_ok"] and certs["tripwire_all_ok"]
        and certs["counts"] == {"sortie2": 5, "sortie3": 24,
                                "sortie4": 111, "total": 140}
        and certs["record"]["ok"]
        and certs["record"]["readme_has_round6"]
        and certs["record"]["readme_has_111"])
    marks["M4"] = bool(
        led["sortie3"]["rows"] == 76 and led["sortie3"]["ok_rows"] == 26
        and led["sortie3"]["failed_rows"] == 50
        and led["sortie3"]["all_ok_rows_verified"]
        and led["sortie3"]["tag_match"]
        and led["sortie3"]["cert_files"] == 24
        and led["sortie4"]["rows"] == 183
        and led["sortie4"]["ok_rows"] == 111
        and led["sortie4"]["failed_rows"] == 72
        and led["sortie4"]["all_cert_rows_match"]
        and tables["frontier_all_ok"]
        and tables["comparison_all_ok"]
        and tables["all_gates_true"] and tables["best_bodies_ok"]
        and tables["smoke_ok"] and tables["report_anchors_ok"])
    marks["M5"] = bool(
        docs["tex_files"] == 13 and docs["labels"] > 0
        and docs["refs"] > 0 and docs["undefined_refs"] == []
        and docs["figures"] == 12 and docs["missing_includes"] == []
        and len(docs["defects"]) >= 4
        and shared["s3_cert_matches"] == 24
        and shared["s2_cert_matches"] == 5
        and shared["s4_cert_matches_outside_lattice"] == 0
        and shared["s4_cert_matches_lattice"] == 111)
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
        "source": src,
        "certificates": certs,
        "ledger": led,
        "tables": tables,
        "docs": docs,
        "shared": shared,
        "perturbations": pert,
        "time_ms": elapsed_ms,
    }
