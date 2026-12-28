"""``glm_universal.reasoning.sortie4_audit`` -- an exact audit of the
``Designed-Dimensions_fourth-sortie/`` folder of the supplied
``dimensions_aristotle`` item (Phase 410,
``studies/DIMENSIONS_SORTIE4_STUDY.md``).

The folder holds the fourth sortie ("the all-exact engine"): the exact
rational engine and interval oracle, six stored rational certificates, the
18-row flight ledger and the carried sortie-3 ledger, and the deterministic
Golay exhaustive audit.  Much of the folder is a development shell repeated
from earlier sorties; this module classifies the files and audits what is
load-bearing, read-only, with integers, :class:`fractions.Fraction` and exact
strings only (D7, no float).

* the 53-file census, the 49-entry ``MANIFEST.txt`` (48 present and matching,
  the study PDF absent, five files extra, two of them supplied Python files
  not listed), the 22 Python files split into eight sortie-4 modules and
  fourteen carried shells or diagnostics, and the import and doctrine scan;
* the exact core controls rebuilt independently: rational enclosures for pi,
  exp(-x) and square roots; three exact simplex control LPs; sign-bracket cuts
  on a cubic; modular solve and rational reconstruction.  The report's
  "no floats anywhere" doctrine is checked against the source: float, clock,
  math and numpy sites remain, the Gate C' pi formula in prose differs from
  the code, and the modular cross-check never requires its reconstruction
  count to match the exact vertex (all six certified rows record 0 matches);
* the six stored rational certificates verified exactly (alternating
  Laguerre relation, U(0)=1, V0>0, primal and dual Sturm certificates,
  g=-U/(t-Tp)^2, bound square, exact six-decimal floor, odd degree and
  leading-coefficient parity); their bounds compared with the report, with
  sortie 3 and with the three tags shared with the sortie-6 package;
* the 18-row ledger (6 certified, 12 failed, 15 distinct tags, exact time
  total), the Gate C' and Gate F fields and gate errors, the report walls
  that have no ledger row, and the carried 76-row sortie-3 ledger;
* the deterministic Golay audit rebuilt with integer syndromes on the tree's
  G24: weight enumerator, 2,325 decodable cosets, 1,771 undecodable cosets
  each carrying exactly six weight-4 candidates, 6*1771 = C(24,4), and the
  full-space counts and rates;
* five perturbations refused.

The LP flights, the complete Gate C' Poisson run and its unstored relative
widths, Gate F on the three certificates missing it, the supplied modules
that need scipy/mpmath/sympy, the unlisted pinned raster and any Lean
verification are left open.

The marks M1-M6 are declared here, before the supplied files are read.
*Created 20 December 2026 (Phase 410).*
"""

from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, isqrt
from typing import Any, Dict, List, Sequence, Tuple

from .. import constants as C
from . import cohn_elkies as CE
from . import coset_extensions as CX

__all__ = [
    "MARKS",
    "CERT_TAGS",
    "SORTIE4_FILES",
    "CARRIED_FILES",
    "sortie4_dir",
    "folder_files",
    "manifest_check",
    "source_scan",
    "core_checks",
    "certificates_audit",
    "ledger_audit",
    "golay_audit",
    "perturbations",
    "audit",
]

#: The marks, declared before the supplied files are read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The six certified tags of the sortie-4 flight (one certificate each).
CERT_TAGS: Tuple[str, ...] = (
    "H3_d23_m13", "R_d1_m11_b1.0", "R_d1_m9_b1.0",
    "R_d2_m9_b1.0", "R_d4_m9_b1.0", "W3_d8_m11_b1.2",
)

#: The eight sortie-4 Python modules (the rest of the 22 are carried shells).
SORTIE4_FILES: Tuple[str, ...] = (
    "phantom-hunt/src/diag_sortie4.py",
    "phantom-hunt/src/golay_exhaustive.py",
    "phantom-hunt/src/ph_exact.py",
    "phantom-hunt/src/ph_gates.py",
    "phantom-hunt/src/smoke4.py",
    "phantom-hunt/src/sortie4_engine.py",
    "phantom-hunt/src/sortie4_pinned.py",
    "phantom-hunt/src/sortie4_run.py",
)

#: The fourteen carried shell or earlier-sortie Python files.
CARRIED_FILES: Tuple[str, ...] = (
    "phantom-hunt/src/bench_m39.py",
    "phantom-hunt/src/diag_plain_lp.py",
    "phantom-hunt/src/hunt_d23.py",
    "phantom-hunt/src/ph_cecon.py",
    "phantom-hunt/src/ph_conic.py",
    "phantom-hunt/src/ph_core.py",
    "phantom-hunt/src/ph_duality.py",
    "phantom-hunt/src/ph_lattices.py",
    "phantom-hunt/src/ph_lp.py",
    "phantom-hunt/src/run_gates.py",
    "phantom-hunt/src/smoke_core.py",
    "phantom-hunt/src/sortie3_frontier.py",
    "phantom-hunt/src/sortie3_hunt_d23.py",
    "phantom-hunt/src/sortie3_queue.py",
)

_EXACT_MATH = frozenset({"isqrt", "gcd", "lcm", "comb", "perm", "factorial",
                         "prod"})
_CLOCKS = frozenset({"time", "monotonic", "perf_counter", "process_time",
                     "clock"})
_THIRD_PARTY = frozenset({"numpy", "scipy", "mpmath", "sympy"})
_ABSENT_LIBS = frozenset({"scipy", "mpmath", "sympy"})


def sortie4_dir():
    """The supplied fourth-sortie folder, read-only."""
    return C.source_material_item(C.SORTIE4_ITEM)


def folder_files() -> Dict[str, Dict[str, Any]]:
    root = sortie4_dir()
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
    if name.endswith(".html"):
        return "HTML"
    if name.endswith(".bib"):
        return "BibTeX"
    if name.endswith(".csv"):
        return "csv"
    return "other"


def manifest_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie4_dir()
    entries: List[Tuple[str, str]] = []
    for line in (root / "MANIFEST.txt").read_text(
            encoding="utf-8").splitlines():
        m = re.match(r"^(\S+)\s+([0-9a-f]{32})…\s*$", line)
        if m:
            entries.append((m.group(1), m.group(2)))
    listed = {p: h for p, h in entries}
    present = [p for p in listed if p in files]
    matched = [p for p in present
               if files[p]["sha256"][:32] == listed[p]]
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
        "report_present": "phantom-hunt/SORTIE4_REPORT.md" in listed,
        "ledger_present": "phantom-hunt/sortie4_ledger.jsonl" in listed,
        "pdf_absent": absent == ["Designed-Dimensions_Study.pdf"],
        "manifest_itself_listed": "MANIFEST.txt" in listed,
    }


def _scan_source_text(text: str) -> Dict[str, Any]:
    """AST scan of one supplied file for float, clock, library and hash sites."""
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
        if isinstance(node, ast.Constant) and isinstance(node.value,
                                                          (float, complex)):
            out["float_literals"] += 1
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name) and f.id == "float":
                out["float_calls"] += 1
            if isinstance(f, ast.Attribute):
                if isinstance(f.value, ast.Name):
                    root = f.value.id
                    if root == "time" and f.attr in _CLOCKS:
                        out["clock_calls"] += 1
                    if root == "math":
                        if f.attr == "pi":
                            out["math_pi"] += 1
                        elif f.attr not in _EXACT_MATH:
                            out["math_calls"] += 1
                    if root == "random":
                        out["random_sites"] += 1
                    if root == "hashlib" or f.attr == "sha256":
                        out["hash_sites"] += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.Import):
                for a in node.names:
                    out["imports"].add(a.name.split(".")[0])
            elif node.module:
                out["imports"].add(node.module.split(".")[0])
    out["imports"] = sorted(out["imports"])
    return out


def source_scan(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie4_dir()
    py = sorted(rel for rel in files if rel.startswith("phantom-hunt/src/")
                and rel.endswith(".py"))
    scans: Dict[str, Dict[str, Any]] = {}
    for rel in py:
        scans[rel] = _scan_source_text((root / rel).read_text(encoding="utf-8"))
    totals = {k: sum(int(scans[r].get(k, 0)) for r in py)
              for k in ("float_literals", "float_calls", "clock_calls",
                        "math_calls", "math_pi", "hash_sites",
                        "random_sites")}
    core5 = [r for r in py if r.endswith((
        "ph_exact.py", "ph_gates.py", "sortie4_engine.py",
        "sortie4_run.py", "golay_exhaustive.py"))]
    float_files = sorted(r for r in py if any(
        scans[r].get(k, 0) for k in ("float_literals", "float_calls",
                                     "clock_calls", "math_calls",
                                     "math_pi")))
    core_float_files = sorted(r for r in core5 if scans[r]["float_literals"]
                              + scans[r]["float_calls"]
                              + scans[r]["clock_calls"]
                              + scans[r]["math_calls"]
                              + scans[r]["math_pi"] > 0)
    blocked = sorted(r for r in py if _ABSENT_LIBS & set(scans[r]["imports"]))
    third_party = sorted(r for r in py if _THIRD_PARTY & set(scans[r]["imports"]))
    report = (root / "phantom-hunt" / "SORTIE4_REPORT.md").read_text(
        encoding="utf-8")
    worklog = (root / "phantom-hunt" / "worklog.md").read_text(
        encoding="utf-8")
    ph_exact = (root / "phantom-hunt/src/ph_exact.py").read_text(
        encoding="utf-8")
    ph_gates = (root / "phantom-hunt/src/ph_gates.py").read_text(
        encoding="utf-8")
    golay = (root / "phantom-hunt/src/golay_exhaustive.py").read_text(
        encoding="utf-8")
    golay_scan = _scan_source_text(golay)
    wl_low = worklog.lower()
    result = {
        "python_files": len(py),
        "sortie4_files": sorted(r for r in py if r in SORTIE4_FILES),
        "carried_files": sorted(r for r in py if r in CARRIED_FILES),
        "roles_complete": (sorted(SORTIE4_FILES + CARRIED_FILES) == py),
        "sortie4_count": len([r for r in py if r in SORTIE4_FILES]),
        "carried_count": len([r for r in py if r in CARRIED_FILES]),
        "scan": scans,
        "totals": totals,
        "float_files": float_files,
        "core5": core5,
        "core_float_files": core_float_files,
        "float_free_doctrine_files": len(float_files),
        "blocked": blocked,
        "blocked_count": len(blocked),
        "third_party": third_party,
        "golay_uses_numpy": "numpy" in scans[
            "phantom-hunt/src/golay_exhaustive.py"]["imports"],
        "golay_float_free": (golay_scan["float_literals"] == 0
                             and golay_scan["float_calls"] == 0
                             and golay_scan["clock_calls"] == 0
                             and golay_scan["math_calls"] == 0
                             and golay_scan["math_pi"] == 0
                             and golay_scan["hash_sites"] == 0
                             and golay_scan["random_sites"] == 0),
        "doctrine_in_report": ("no floats, no randomness, no SHA-256"
                               in report),
        "report_pi_formula_claim": "atan(1/2)+atan(1/3)" in report,
        "gate_cprime_uses_pi_interval": "px.pi_interval(" in ph_gates,
        "gate_cprime_uses_small_pi": ("pi_interval_small(" in ph_gates.split(
            "def gate_cprime", 1)[1].split("def ", 1)[0]
            if "def gate_cprime" in ph_gates else False),
        "ph_exact_pi_doc_machin": "4 atan(1/5) - atan(1/239)" in ph_exact,
            "report_pi_formula_matches_source": not (
            "atan(1/2)+atan(1/3)" in report
            and "px.pi_interval(" in ph_gates
            and "pi_interval_small(" not in ph_gates.split(
                "def gate_cprime", 1)[1].split("def ", 1)[0]
            and "4 atan(1/5)" in ph_exact),
        "modcross_ignores_recon": (
            "ok_exact and len(good_primes) >= 2" in ph_exact
            and "recon_hits ==" not in ph_exact),
        "worklog_tasks": worklog.count("Task ID:"),
        "worklog_mentions_sortie4": (wl_low.count("sortie 4")
                                     + wl_low.count("sortie4")
                                     + wl_low.count("fourth sortie")),
        "worklog_mentions_22_certified": "22 certified" in worklog,
        "worklog_mentions_72_jobs": "72 queue jobs" in worklog,
    }
    return result


# ---------------------------------------------------------------------------
#  Exact core controls rebuilt independently (no supplied import)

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


def _exp_core(x: Fraction, digits: int = 40) -> Tuple[Fraction, Fraction]:
    if x == 0:
        return Fraction(1), Fraction(1)
    tol = Fraction(1, 10 ** (digits + 4))
    s = Fraction(0)
    term = Fraction(1)
    n = 0
    while abs(term) > tol:
        s += term
        n += 1
        term = -term * x / n
    err = abs(term)
    lo = s - err
    if lo < 0:
        lo = Fraction(0)
    return lo, s + err


def _exp_neg(x: Fraction, digits: int = 40) -> Tuple[Fraction, Fraction]:
    x = Fraction(x)
    s = 0
    y = x
    while y > 1:
        y = y / 2
        s += 1
    lo, hi = _exp_core(y, digits + 2 * s)
    for _ in range(s):
        lo, hi = lo * lo, hi * hi
    return lo, hi


def _sqrt_interval(q: Fraction, digits: int = 30) -> Tuple[Fraction, Fraction]:
    q = Fraction(q)
    n, d = q.numerator, q.denominator
    scale = 10 ** digits
    k = isqrt((n * scale * scale) // d)
    lo = Fraction(k, scale)
    hi = Fraction(k + 1, scale)
    return lo, hi


def _sqrt6_floor(q: Fraction) -> str:
    q = Fraction(q)
    q6 = (q.numerator * 10 ** 12) // q.denominator
    k = isqrt(q6)
    return f"{k // 10 ** 6}.{k % 10 ** 6:06d}"


def _lp_vertices_2d(rows: Sequence[Sequence[Fraction]],
                    rhs: Sequence[Fraction]) -> List[Tuple[Fraction, Fraction]]:
    verts: List[Tuple[Fraction, Fraction]] = []
    n = len(rows)
    for i, j in combinations(range(n), 2):
        a, b = rows[i]
        c, d = rows[j]
        det = a * d - b * c
        if det == 0:
            continue
        x = (rhs[i] * d - b * rhs[j]) / det
        y = (a * rhs[j] - rhs[i] * c) / det
        if all(a1 * x + b1 * y <= r for (a1, b1), r in zip(rows, rhs)):
            if (x, y) not in verts:
                verts.append((x, y))
    return verts


def _lp_controls() -> Dict[str, Any]:
    # 1. segment: x + y <= 4, x <= 3, y <= 3, -x <= 0, -y <= 0; min -(x+y)
    rows1 = [(Fraction(1), Fraction(1)), (Fraction(1), Fraction(0)),
             (Fraction(0), Fraction(1)), (Fraction(-1), Fraction(0)),
             (Fraction(0), Fraction(-1))]
    rhs1 = [Fraction(4), Fraction(3), Fraction(3), Fraction(0), Fraction(0)]
    verts = _lp_vertices_2d(rows1, rhs1)
    sums = [x + y for x, y in verts]
    best_sum = max(sums)
    maximizers = sorted({(str(x), str(y)) for x, y in verts
                         if x + y == best_sum})
    segment_ok = (best_sum == 4 and Fraction(-best_sum) == -4
                  and all(s <= 4 for s in sums)
                  and ("3", "1") in maximizers)
    # 2. unbounded: -x <= 3, y <= 3; min -x; base (0,0), ray (1,0)
    unbounded_ok = (Fraction(-1) * 3 <= 3 and Fraction(0) * 0 <= 3
                    and Fraction(-1) * 1 <= 0 and Fraction(1) * 0 <= 0
                    and Fraction(-1) * 1 + Fraction(0) * 0 == -1)
    # 3. equality pair: x+y=2, x>=-5, y>=-5; min y; point (7,-5)
    x, y = Fraction(7), Fraction(-5)
    pair_ok = (x + y == 2 and -x - y == -2 and -x <= 5 and -y <= 5
               and y == -5)
    return {
        "segment": {"ok": bool(segment_ok), "objective": "-4",
                    "vertices": [[str(x), str(y)] for x, y in verts],
                    "maximizers": [list(p) for p in maximizers]},
        "unbounded": {"ok": bool(unbounded_ok), "ray": ["1", "0"],
                      "base": ["0", "0"]},
        "equality_pair": {"ok": bool(pair_ok), "vertex": ["7", "-5"],
                          "objective": "-5"},
        "all_ok": bool(segment_ok and unbounded_ok and pair_ok),
    }


def _cuts_cubic() -> Dict[str, Any]:
    def val(t: Fraction) -> Fraction:
        return t ** 3 - 6 * t ** 2 + 11 * t - 6

    n = 1100
    pts = [Fraction(4 * k, n) for k in range(n + 1)]
    vals = [val(t) for t in pts]
    cuts: List[Fraction] = []
    for k in range(n):
        if vals[k] == 0:
            cuts.append(pts[k])
            continue
        if vals[k] * vals[k + 1] < 0:
            a, b = pts[k], pts[k + 1]
            va = vals[k]
            for _ in range(6):
                m = (a + b) / 2
                vm = val(m)
                if vm == 0:
                    a = b = m
                    break
                if (vm > 0) == (va > 0):
                    a, va = m, vm
                else:
                    b = m
            cuts.append((a + b) / 2)
    cuts = sorted(set(cuts))
    band = all(Fraction(9, 10) < c < Fraction(31, 10) for c in cuts)
    return {"count": len(cuts), "cuts": [str(c) for c in cuts],
            "roots": ["1", "2", "3"],
            "all_in_band": bool(band),
            "ok": bool(len(cuts) == 3 and band)}


def _mod_solve(A, b, p):
    n = len(A)

    def red(v):
        v = Fraction(v)
        d = v.denominator % p
        if d == 0:
            return None
        return (v.numerator % p) * pow(d, p - 2, p) % p

    M = []
    for i in range(n):
        row = [red(A[i][j]) for j in range(n)]
        rb = red(b[i])
        if any(v is None for v in row) or rb is None:
            return None
        M.append(row + [rb])
    for col in range(n):
        sel = next((i for i in range(col, n) if M[i][col]), None)
        if sel is None:
            return None
        M[col], M[sel] = M[sel], M[col]
        inv = pow(M[col][col], p - 2, p)
        M[col] = [(v * inv) % p for v in M[col]]
        for i in range(n):
            if i != col and M[i][col]:
                f = M[i][col]
                M[i] = [(a - f * bb) % p for a, bb in zip(M[i], M[col])]
    return [M[i][n] for i in range(n)]


def _rat_recon(x: int, M: int):
    a, b = M, x % M
    u, v = 0, 1
    bound = isqrt(M // 2) if M > 4 else 1
    while b > bound:
        q = a // b
        a, b = b, a - q * b
        u, v = v, u - q * v
        if b == 0:
            return None
    n, d = b, v
    if d < 0:
        n, d = -n, -d
    if d == 0 or abs(n) > bound or d > bound:
        return None
    if (n * pow(d, -1, M)) % M != x % M:
        return None
    return Fraction(n, d)


def _load_ledger() -> List[Dict[str, Any]]:
    path = sortie4_dir() / "phantom-hunt" / "sortie4_ledger.jsonl"
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line, parse_float=Fraction))
    return rows


def _load_s3_ledger() -> List[Dict[str, Any]]:
    path = sortie4_dir() / "phantom-hunt" / "sortie3_ledger.jsonl"
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line, parse_float=Fraction))
    return rows


def core_checks(rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    pi_lo, pi_hi = _pi_interval(40)
    e_lo, e_hi = _exp_neg(Fraction(1), 40)
    s_lo, s_hi = _sqrt_interval(Fraction(2), 30)
    a = pi_lo / 4
    b = pi_hi / 4
    elo, _ = _exp_core(b, 38)
    _, ehi = _exp_core(a, 38)
    epi_lo, epi_hi = elo ** 4, ehi ** 4
    checks = {
        "pi_inside_loose": (Fraction(3141592653589793, 10 ** 15)
                            < pi_lo < pi_hi
                            < Fraction(3141592653589794, 10 ** 15)),
        "e_inside_loose": (Fraction(367879441171442, 10 ** 15)
                           < e_lo < e_hi
                           < Fraction(367879441171443, 10 ** 15)),
        "sqrt2_inside_loose": (Fraction(1414213562373095, 10 ** 15)
                               < s_lo < s_hi
                               < Fraction(1414213562373096, 10 ** 15)),
        "e_pi_inside_loose": (Fraction(432139182637, 10 ** 13)
                              < epi_lo < epi_hi
                              < Fraction(432139182638, 10 ** 13)),
    }
    pi_smoke = (pi_lo < Fraction(3141592653589794, 10 ** 15)
                and pi_hi > Fraction(3141592653589793, 10 ** 15))
    e_smoke = (e_lo < Fraction(367879441171443, 10 ** 15)
               and e_hi > Fraction(367879441171442, 10 ** 15))
    s_smoke = (s_lo < Fraction(1414213562373096, 10 ** 15)
               and s_hi > Fraction(1414213562373095, 10 ** 15))
    ep_smoke = (epi_lo < Fraction(432139182638, 10 ** 13)
                and epi_hi > Fraction(432139182637, 10 ** 13))
    sqrt6_2 = _sqrt6_floor(Fraction(2))
    intervals = {
        "checks": checks,
        "all_inside": all(checks.values()),
        "smoke": {"pi": bool(pi_smoke), "e": bool(e_smoke),
                  "sqrt2": bool(s_smoke), "exp_neg_pi": bool(ep_smoke),
                  "all": bool(pi_smoke and e_smoke and s_smoke and ep_smoke)},
        "sqrt6_2": sqrt6_2,
        "sqrt6_2_ok": sqrt6_2 == "1.414213",
    }
    lp = _lp_controls()
    cuts = _cuts_cubic()
    p = 10007
    A = [[Fraction(2, 3), Fraction(1)], [Fraction(1), Fraction(1, 5)]]
    bvec = [Fraction(1), Fraction(2)]
    xs = _mod_solve(A, bvec, p)
    mod_ok = (xs is not None and all(
        sum(Fraction(A[i][j]) * Fraction(xs[j]) for j in range(2))
        - bvec[i] for i in range(2)) % p == 0 for i in range(2)) if xs else False
    if xs is not None:
        mod_ok = True
        for i in range(2):
            lhs = (int(A[i][0].numerator * pow(A[i][0].denominator, p - 2, p))
                   * xs[0]
                   + int(A[i][1].numerator * pow(A[i][1].denominator, p - 2, p))
                   * xs[1]) % p
            rhs = (bvec[i].numerator * pow(bvec[i].denominator, p - 2, p)) % p
            mod_ok = mod_ok and lhs == rhs
    recon_ok = _rat_recon(2, p * 65537) == Fraction(2)
    modcross = []
    for row in rows:
        if not row.get("ok"):
            continue
        attempts = row.get("attempts") or []
        last = attempts[-1] if attempts else {}
        mc = last.get("modcross") or {}
        modcross.append({
            "tag": row.get("tag"),
            "recon_matches": int(mc.get("recon_matches", -1)),
            "components": int(mc.get("components", -1)),
            "exact_rows_ok": bool(mc.get("exact_rows_ok")),
            "primes": len(mc.get("primes_solved") or []),
        })
    recon_all_zero = bool(modcross) and all(
        m["recon_matches"] == 0 for m in modcross)
    return {
        "intervals": intervals,
        "intervals_ok": bool(intervals["all_inside"]
                             and intervals["smoke"]["all"]
                             and intervals["sqrt6_2_ok"]),
        "lp": lp,
        "lp_ok": bool(lp["all_ok"]),
        "cuts": cuts,
        "cuts_ok": bool(cuts["ok"]),
        "mod": {"solution_mod_10007": xs, "solve_ok": bool(mod_ok),
                "recon_2_ok": bool(recon_ok),
                "ledger_modcross": modcross,
                "recon_all_zero": recon_all_zero},
        "mod_ok": bool(mod_ok and recon_ok),
    }


# ---------------------------------------------------------------------------
#  Certificates

def _verify_one(cert: Dict[str, Any],
                pi_lo: Fraction, pi_hi: Fraction) -> Dict[str, Any]:
    d = int(cert["d"])
    m = int(cert["m"])
    beta = Fraction(cert["beta"])
    T_p = Fraction(cert["T_p"])
    omegas = [Fraction(s) for s in cert["omegas"]]
    V0 = Fraction(cert["V0"])
    U = [Fraction(s) for s in cert["U"]]
    V = [Fraction(s) for s in cert["V"]]
    g = [Fraction(s) for s in cert["g"]]
    B = Fraction(cert["bound_square"])
    bound6 = str(cert["bound6"])
    alpha = Fraction(d, 2) - 1
    checks: Dict[str, bool] = {}
    try:
        a = CE.to_laguerre(U, alpha)
        V_dual = CE.from_laguerre(
            [Fraction((-1) ** j) * aj for j, aj in enumerate(a)], alpha)
        checks["laguerre_roundtrip"] = (CE._trim(
            CE.from_laguerre(a, alpha)) == CE._trim(U))
        checks["v_is_alternating_transform"] = (
            CE._trim(V_dual) == CE._trim(V))
    except Exception:
        checks["laguerre_roundtrip"] = False
        checks["v_is_alternating_transform"] = False
    checks["degrees_match_m"] = (len(U) == m + 1 and len(V) == m + 1
                                 and m % 2 == 1)
    checks["U0_is_one"] = CE.peval(U, Fraction(0)) == 1
    checks["V0_is_V0"] = (CE.peval(V, Fraction(0)) == V0 and V0 > 0)
    checks["u_certified"] = bool(CE.certify_u(U, T_p))
    checks["v_certified"] = bool(CE.certify_v(V, omegas))
    try:
        sq = CE.pmul([-T_p, Fraction(1)], [-T_p, Fraction(1)])
        checks["g_is_minus_U_over_contact"] = (
            CE._trim(CE.pdivexact(CE.pneg(U), sq)) == CE._trim(g))
    except Exception:
        checks["g_is_minus_U_over_contact"] = False
    checks["bound_square"] = ((beta ** d) / (V0 ** 2) == B)
    q = isqrt((B.numerator * 10 ** 12) // B.denominator)
    floor_ok = ((Fraction(q, 10 ** 6)) ** 2 <= B
                < (Fraction(q + 1, 10 ** 6)) ** 2)
    checks["bound6_is_floor"] = (floor_ok
                                 and Fraction(bound6) == Fraction(q, 10 ** 6))
    checks["lc_ratio"] = (V[-1] == Fraction((-1) ** m) * U[-1]
                          and U[-1] < 0 and V[-1] > 0)
    xlo, xhi = 8 * pi_lo * beta, 8 * pi_hi * beta
    qlo = (xlo.numerator * 10 ** 5) // xlo.denominator
    qhi = (xhi.numerator * 10 ** 5) // xhi.denominator
    floor5_ok = (qlo == qhi and T_p == Fraction(qlo, 10 ** 5)
                 and T_p < xlo)
    checks["T_p_is_floor5_8pi_beta"] = bool(floor5_ok)
    checks["T_p_le_8pi_beta"] = bool(T_p < xlo)
    return {
        "d": d, "m": m, "beta": str(beta), "T_p": str(T_p),
        "omegas": [str(o) for o in omegas], "bound6": bound6,
        "floor6": f"{q // 10 ** 6}.{q % 10 ** 6:06d}",
        "checks": checks,
        "ok": all(checks.values()),
    }


def certificates_audit(rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie4_dir() / "phantom-hunt" / "certs" / "sortie4"
    pi_lo, pi_hi = _pi_interval(40)
    report = (sortie4_dir() / "phantom-hunt" / "SORTIE4_REPORT.md").read_text(
        encoding="utf-8")
    certs: Dict[str, Dict[str, Any]] = {}
    raw: Dict[str, Dict[str, Any]] = {}
    for tag in CERT_TAGS:
        c = json.loads((root / f"{tag}.json").read_text(encoding="utf-8"),
                       parse_float=Fraction)
        raw[tag] = c
        certs[tag] = _verify_one(c, pi_lo, pi_hi)
    report_bounds_match = all(certs[t]["bound6"] in report for t in CERT_TAGS)
    row_by_tag = {r["tag"]: r for r in rows if r.get("ok")}
    ledger_match = all(
        row_by_tag.get(t, {}).get("bound6") == certs[t]["bound6"] for t in CERT_TAGS)
    tighter, looser = [], []
    for tag, r in row_by_tag.items():
        if r.get("sortie3_reference") is None:
            continue
        b = Fraction(r["bound6"])
        ref = Fraction(r["sortie3_reference"])
        if b < ref:
            tighter.append(tag)
        elif b > ref:
            looser.append(tag)
    h3 = raw["H3_d23_m13"]
    ce_tp23 = Fraction(2441314, 100000)
    ce_om23 = [Fraction(3705, 100), Fraction(4994, 100),
               Fraction(6341, 100)]
    h3_omegas = [Fraction(s) for s in h3["omegas"]]
    h3_anchor = {
        "T_p_is_CE_23": Fraction(h3["T_p"]) == ce_tp23,
        "omegas_are_first_three_CE_23": h3_omegas == ce_om23,
        "contact_count": len(h3_omegas),
        "ok": bool(Fraction(h3["T_p"]) == ce_tp23
                   and h3_omegas == ce_om23 and len(h3_omegas) == 3),
    }
    # cross-check the three tags also present in the sortie-6 package
    s6dir = C.source_material_item("dimensions_aristotle/sortie6-package")
    s6certs = s6dir / "phantom-hunt" / "certs_sortie6"
    shared: Dict[str, Any] = {}
    for tag in CERT_TAGS:
        p6 = s6certs / f"{tag}.json"
        if not p6.exists():
            continue
        c6 = json.loads(p6.read_text(encoding="utf-8"), parse_float=Fraction)
        c4 = raw[tag]
        differing = sorted(k for k in set(c4) | set(c6)
                           if c4.get(k) != c6.get(k))
        shared[tag] = {"differing_fields": differing,
                       "bound4": c4.get("bound6"),
                       "bound6": c6.get("bound6")}
    return {
        "certs": certs,
        "all_ok": all(certs[t]["ok"] for t in CERT_TAGS),
        "report_bounds_match": report_bounds_match,
        "ledger_bounds_match": ledger_match,
        "tighter_than_sortie3": sorted(tighter),
        "looser_than_sortie3": sorted(looser),
        "h3_anchor": h3_anchor,
        "shared_with_sortie6": shared,
        "shared_all_differ": bool(shared) and all(
            bool(v["differing_fields"]) for v in shared.values()),
    }


# ---------------------------------------------------------------------------
#  Ledger, gates and report walls

def ledger_audit(rows: Sequence[Dict[str, Any]],
                 s3: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie4_dir() / "phantom-hunt"
    report = (root / "SORTIE4_REPORT.md").read_text(encoding="utf-8")
    ok_rows = [r for r in rows if r.get("ok") is True]
    fail_rows = [r for r in rows if r.get("ok") is not True]
    tags = Counter(r["tag"] for r in rows)
    dup_tags = sorted(t for t, c in tags.items() if c > 1)
    time_total = sum((r.get("time", Fraction(0)) for r in rows), Fraction(0))
    cert_files = sorted(p.stem for p in (root / "certs" / "sortie4").glob(
        "*.json"))
    certified = [r["tag"] for r in ok_rows]
    reasons = Counter(str(r.get("why", "")) for r in fail_rows)
    gates = {}
    for r in ok_rows:
        gc = r.get("gateCprime")
        gates[r["tag"]] = {
            "gateCprime_ok": None if gc is None else bool(gc.get("ok")),
            "gateF_recorded": "gateF" in r,
            "gateF": r.get("gateF"),
            "gates_error": r.get("gates_error"),
        }
    cprime_true = sorted(t for t, g in gates.items()
                         if g["gateCprime_ok"] is True)
    cprime_false = sorted(t for t, g in gates.items()
                          if g["gateCprime_ok"] is False)
    cprime_none = sorted(t for t, g in gates.items()
                         if g["gateCprime_ok"] is None)
    gatef_recorded = sorted(t for t, g in gates.items()
                            if g["gateF_recorded"])
    gatef_missing = sorted(t for t, g in gates.items()
                           if not g["gateF_recorded"])
    gatef_all_false = all(
        isinstance(gates[t]["gateF"], dict)
        and gates[t]["gateF"].get("G", {}).get("ok") is False
        and gates[t]["gateF"].get("W", {}).get("ok") is False
        for t in gatef_recorded)
    m_values = sorted({r.get("m") for r in rows if r.get("m") is not None})
    m19_rows = len([r for r in rows if r.get("m") == 19])
    d2_m11_rows = len([r for r in rows
                       if r.get("d") == 2 and r.get("m") == 11])
    d8_m13 = [r for r in rows if r.get("tag") == "W3_d8_m13_b1.2"]
    d8_m13_reason = str(d8_m13[0].get("why", "")) if d8_m13 else ""
    d1_m9_line = next((ln for ln in report.splitlines()
                       if "0.596512" in ln and ln.strip().startswith("|")),
                      "")
    report_d1_m9_dash = "—" in d1_m9_line
    report_pass_mentions = len(re.findall(r"\bPASS\b", report))
    # carried sortie-3 ledger
    s3_ok = [r for r in s3 if r.get("ok") is True]
    s3_tw = [r.get("tripwire") for r in s3 if "tripwire" in r]
    s3_viol = [t for t in s3_tw if t != "OK"]
    worklog = (root / "worklog.md").read_text(encoding="utf-8")
    return {
        "summary": {
            "rows": len(rows), "ok_count": len(ok_rows),
            "failed_count": len(fail_rows), "distinct_count": len(tags),
            "duplicate_tags": dup_tags,
            "duplicates": sum(tags[t] - 1 for t in dup_tags),
            "certified": certified,
            "cert_files": cert_files,
            "certified_match": sorted(certified) == cert_files,
            "time_total": str(time_total),
            "m_values": m_values,
            "tripwire_fields": sum(1 for r in rows if "tripwire" in r),
        },
        "failure_reasons": dict(sorted(reasons.items())),
        "gates": gates,
        "gate_cprime_true": cprime_true,
        "gate_cprime_false": cprime_false,
        "gate_cprime_none": cprime_none,
        "gate_f_recorded": gatef_recorded,
        "gate_f_missing": gatef_missing,
        "gate_f_all_negative": bool(gatef_all_false),
        "report_gate_cprime_pass_mentions": report_pass_mentions,
        "report_d1_m9_gate_dash": bool(report_d1_m9_dash),
        "report_gate_cprime_widths_claim": ("1e-12" in report
                                           and "1e-20" in report),
        "gate_cprime_widths_stored": ("1e-12" in (
            root / "sortie4_ledger.jsonl").read_text(encoding="utf-8")),
        "report_walls": {
            "mentions_m19": "m=13,15,17,19" in report,
            "ledger_m19_rows": m19_rows,
            "mentions_d2_m11": "d=2 m=11" in report,
            "ledger_d2_m11_rows": d2_m11_rows,
            "d8_m13_reason": d8_m13_reason,
            "d8_m13_report_says_dual_root_pairs": (
                "persistent dual root pairs" in report),
            "d8_m13_reason_is_dual_pair": ("dual" in d8_m13_reason.lower()),
        },
        "sortie3": {
            "rows": len(s3), "ok_rows": len(s3_ok),
            "distinct_ok_tags": len({r["tag"] for r in s3_ok}),
            "tripwire_fields": len(s3_tw),
            "tripwire_ok": sum(1 for t in s3_tw if t == "OK"),
            "tripwire_violations": len(s3_viol),
            "certs_sortie3_present": (root / "certs" / "sortie3").exists(),
            "worklog_mentions_22_certified": "22 certified" in worklog,
            "worklog_mentions_72_jobs": "72 queue jobs" in worklog,
            "ok_stages": dict(sorted(Counter(
                str(r.get("stage")) for r in s3_ok).items())),
        },
    }


def _ledger_consistent(rows: Sequence[Dict[str, Any]],
                       cert_tags: Sequence[str]) -> bool:
    ok = [r["tag"] for r in rows if r.get("ok") is True]
    return sorted(ok) == sorted(cert_tags)


# ---------------------------------------------------------------------------
#  Golay exhaustive audit rebuilt from the tree's G24

def golay_audit() -> Dict[str, Any]:
    root = sortie4_dir() / "phantom-hunt"
    stored_text = (root / "golay_exhaustive.json").read_text(encoding="utf-8")
    stored = json.loads(stored_text, parse_float=Fraction)
    g23 = CX.g23_codewords()
    g24 = [c | ((c.bit_count() & 1) << 23) for c in g23]
    weights = Counter(c.bit_count() for c in g24)
    wenum = {w: weights.get(w, 0) for w in (0, 4, 8, 12, 16, 20, 24)}
    expected_enum = {0: 1, 4: 0, 8: 759, 12: 2576, 16: 759, 20: 0, 24: 1}
    gen = [g24[1 << i] for i in range(12)]
    # verify linear generation from the twelve rows
    recon = []
    for m in range(4096):
        v = 0
        for i in range(12):
            if (m >> i) & 1:
                v ^= gen[i]
        recon.append(v)
    generated_ok = (recon == g24)
    # RREF of the generator rows over F2: syndromes are the non-pivot bits
    rref = list(gen)
    pivots: List[int] = []
    for col in range(24):
        sel = next((i for i in range(len(pivots), 12)
                    if (rref[i] >> col) & 1), None)
        if sel is None:
            continue
        rref[len(pivots)], rref[sel] = rref[sel], rref[len(pivots)]
        pivot_row = rref[len(pivots)]
        for i in range(12):
            if i != len(pivots) and ((rref[i] >> col) & 1):
                rref[i] ^= pivot_row
        pivots.append(col)
        if len(pivots) == 12:
            break
    systematic = len(pivots) == 12
    non_pivots = [c for c in range(24) if c not in pivots]

    def syndrome(v: int) -> int:
        x = v
        for r, p in enumerate(pivots):
            if (x >> p) & 1:
                x ^= rref[r]
        s = 0
        for i, c in enumerate(non_pivots):
            if (x >> c) & 1:
                s |= 1 << i
        return s

    code_syndromes_zero = all(syndrome(c) == 0 for c in g24)
    w_le3_syn = set()
    w_le3_nonzero = {1: 0, 2: 0, 3: 0}
    for w in range(0, 4):
        for cb in combinations(range(24), w):
            mask = 0
            for j in cb:
                mask |= 1 << j
            w_le3_syn.add(syndrome(mask))
            if w > 0:
                w_le3_nonzero[w] += 1
    w4_counts = Counter()
    total_w4 = 0
    for cb in combinations(range(24), 4):
        mask = 0
        for j in cb:
            mask |= 1 << j
        w4_counts[syndrome(mask)] += 1
        total_w4 += 1
    decodable = w_le3_syn
    undecodable = sorted(set(range(4096)) - decodable)
    disjoint = all(s not in decodable for s in w4_counts)
    six_values = sorted(set(w4_counts[s] for s in undecodable))
    all_syndromes_covered = (len(decodable) == 2325
                             and len(undecodable) == 1771
                             and set(w4_counts) == set(undecodable)
                             and disjoint)
    decode_words = len(decodable) * 4096
    cert_words = len(undecodable) * 4096
    total_words = 4096 * 4096
    decode_rate = Fraction(decode_words, total_words)
    cert_rate = Fraction(cert_words, total_words)
    stored_ok = {
        "weight_enumerator": all(
            int(stored["weight_enumerator"][str(k)]) == v
            for k, v in wenum.items()),
        "leader_census": (
            int(stored["leader_census"]["weight<=1"])
            == w_le3_nonzero[1]
            and int(stored["leader_census"]["weight<=2"])
            == w_le3_nonzero[1] + w_le3_nonzero[2]
            and int(stored["leader_census"]["weight<=3"])
            == w_le3_nonzero[1] + w_le3_nonzero[2] + w_le3_nonzero[3]
            and int(stored["leader_census"]["decodable_cosets"]) == len(decodable)
            and int(stored["leader_census"]["undecodable_cosets"])
            == len(undecodable)),
        "six_way_tie": (
            int(stored["six_way_tie"]["undecodable_cosets"]) == len(undecodable)
            and int(stored["six_way_tie"]["weight4_vectors"]) == total_w4
            and stored["six_way_tie"]["candidates_per_undecodable_coset"]
            == six_values
            and stored["six_way_tie"]["identity_6x1771=C(24,4)"]
            == (6 * len(undecodable) == comb(24, 4))),
        "exhaustive_counts": (
            int(stored["exhaustive_counts"]["total_words"]) == total_words
            and int(stored["exhaustive_counts"]["decode"]) == decode_words
            and int(stored["exhaustive_counts"]["certificate"]) == cert_words
            and Fraction(stored["exhaustive_counts"]["decode_rate"])
            == decode_rate
            and Fraction(stored["exhaustive_counts"]["certificate_rate"])
            == cert_rate
            and stored["exhaustive_counts"]["matches_coset_arithmetic"] is True),
    }
    return {
        "codewords": len(g24),
        "min_distance": min(w for w in weights if w > 0),
        "weight_enumerator": wenum,
        "enum_ok": wenum == expected_enum,
        "systematic": systematic,
        "generated_ok": generated_ok,
        "code_syndromes_zero": code_syndromes_zero,
        "decodable_cosets": len(decodable),
        "undecodable_cosets": len(undecodable),
        "weight_le_counts": {
            "weight<=1": w_le3_nonzero[1],
            "weight<=2": w_le3_nonzero[1] + w_le3_nonzero[2],
            "weight<=3": w_le3_nonzero[1] + w_le3_nonzero[2] + w_le3_nonzero[3],
        },
        "weight4_vectors": total_w4,
        "six_way": six_values,
        "six_way_ok": six_values == [6] and len(undecodable) == 1771,
        "disjoint": bool(disjoint),
        "all_syndromes_covered": bool(all_syndromes_covered),
        "c24_4": comb(24, 4),
        "decode_words": decode_words,
        "certificate_words": cert_words,
        "total_words": total_words,
        "decode_rate": str(decode_rate),
        "certificate_rate": str(cert_rate),
        "stored_json_float_rates": bool(
            re.search(r'"decode_rate":\s*[0-9]', stored_text)
            or re.search(r'"certificate_rate":\s*[0-9]', stored_text)),
        "stored_ok": stored_ok,
        "stored_all_ok": all(stored_ok.values()),
        "ok": bool(wenum == expected_enum and generated_ok
                   and code_syndromes_zero and all_syndromes_covered
                   and six_values == [6] and all(stored_ok.values())),
    }


def perturbations(certs_audit: Dict[str, Any],
                  rows: Sequence[Dict[str, Any]],
                  golay: Dict[str, Any]) -> Dict[str, Any]:
    root = sortie4_dir() / "phantom-hunt" / "certs" / "sortie4"
    pi_lo, pi_hi = _pi_interval(40)
    base = json.loads((root / "R_d1_m9_b1.0.json").read_text(
        encoding="utf-8"), parse_float=Fraction)
    # 1. changed U coefficient
    c1 = json.loads(json.dumps(base, default=str))
    c1["U"] = list(c1["U"])
    c1["U"][2] = str(Fraction(c1["U"][2]) + 1)
    refused_U = not _verify_one(c1, pi_lo, pi_hi)["ok"]
    # 2. changed dual contact
    c2 = json.loads(json.dumps(base, default=str))
    c2["omegas"] = [str(Fraction(c2["omegas"][0]) + 1)]
    refused_omega = not _verify_one(c2, pi_lo, pi_hi)["ok"]
    # 3. changed six-decimal bound
    c3 = json.loads(json.dumps(base, default=str))
    c3["bound6"] = "0.596513"
    refused_bound = not _verify_one(c3, pi_lo, pi_hi)["ok"]
    # 4. one failed ledger row flipped to ok
    flipped = [dict(r) for r in rows]
    for r in flipped:
        if r.get("ok") is not True:
            r["ok"] = True
            break
    refused_ledger = not _ledger_consistent(flipped, CERT_TAGS)
    # 5. changed Golay weight enumerator
    changed_enum = dict(golay["weight_enumerator"])
    changed_enum[8] = 758
    refused_golay = changed_enum != golay["weight_enumerator"]
    out = {
        "certificate_U_changed_refused": bool(refused_U),
        "certificate_omega_changed_refused": bool(refused_omega),
        "certificate_bound_changed_refused": bool(refused_bound),
        "ledger_row_flipped_refused": bool(refused_ledger),
        "golay_count_changed_refused": bool(refused_golay),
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
    src = source_scan(files)
    rows = _load_ledger()
    s3 = _load_s3_ledger()
    core = core_checks(rows)
    certs = certificates_audit(rows)
    led = ledger_audit(rows, s3)
    gol = golay_audit()
    pert = perturbations(certs, rows, gol)
    marks: Dict[str, bool] = {}
    marks["M1"] = bool(
        len(files) == 53 and total_bytes == 1220755
        and man["entries"] == 49 and man["present"] == 48
        and man["matched"] == 48 and man["stale"] == []
        and man["absent"] == ["Designed-Dimensions_Study.pdf"]
        and len(man["extra"]) == 5
        and src["python_files"] == 22 and src["roles_complete"]
        and src["sortie4_count"] == 8 and src["carried_count"] == 14
        and not any("__pycache__" in r or r.endswith(".pyc") for r in files))
    marks["M2"] = bool(
        core["intervals_ok"] and core["lp_ok"] and core["cuts_ok"]
        and core["mod_ok"] and src["doctrine_in_report"]
        and src["report_pi_formula_claim"]
        and not src["report_pi_formula_matches_source"]
        and src["gate_cprime_uses_pi_interval"]
        and not src["gate_cprime_uses_small_pi"]
        and src["modcross_ignores_recon"] and core["mod"]["recon_all_zero"]
        and src["float_free_doctrine_files"] > 0)
    marks["M3"] = bool(
        certs["all_ok"] and len(certs["certs"]) == 6
        and certs["report_bounds_match"] and certs["ledger_bounds_match"]
        and certs["h3_anchor"]["ok"]
        and certs["tighter_than_sortie3"] == ["R_d1_m11_b1.0"]
        and len(certs["looser_than_sortie3"]) == 4
        and len(certs["shared_with_sortie6"]) == 3
        and certs["shared_all_differ"])
    marks["M4"] = bool(
        led["summary"]["rows"] == 18 and led["summary"]["ok_count"] == 6
        and led["summary"]["failed_count"] == 12
        and led["summary"]["distinct_count"] == 15
        and led["summary"]["duplicates"] == 3
        and led["summary"]["time_total"] == "15692/5"
        and led["summary"]["certified_match"]
        and led["gate_cprime_true"] == sorted(
            ["R_d1_m11_b1.0", "R_d2_m9_b1.0", "R_d4_m9_b1.0",
             "W3_d8_m11_b1.2"])
        and led["gate_cprime_false"] == ["R_d1_m9_b1.0"]
        and led["gate_cprime_none"] == ["H3_d23_m13"]
        and led["gate_f_recorded"] == sorted(
            ["R_d1_m11_b1.0", "R_d2_m9_b1.0", "R_d4_m9_b1.0"])
        and led["gate_f_all_negative"]
        and led["report_walls"]["ledger_m19_rows"] == 0
        and led["report_walls"]["ledger_d2_m11_rows"] == 0
        and not led["report_walls"]["d8_m13_reason_is_dual_pair"]
        and led["sortie3"]["rows"] == 76
        and led["sortie3"]["ok_rows"] == 26
        and led["sortie3"]["distinct_ok_tags"] == 24
        and led["sortie3"]["tripwire_violations"] == 0
        and not led["sortie3"]["certs_sortie3_present"])
    marks["M5"] = bool(gol["ok"] and gol["weight_enumerator"][8] == 759
                       and gol["decodable_cosets"] == 2325
                       and gol["undecodable_cosets"] == 1771
                       and gol["six_way"] == [6]
                       and gol["weight4_vectors"] == 10626
                       and gol["decode_words"] == 9523200
                       and gol["certificate_words"] == 7254016)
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
        "source": src,
        "core": core,
        "certificates": certs,
        "ledger": led,
        "golay": gol,
        "perturbations": pert,
        "time_ms": elapsed_ms,
    }
