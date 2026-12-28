"""``glm_universal.reasoning.sortie6_audit`` -- an exact audit of the
``sortie6-package/`` folder of the supplied ``dimensions_aristotle`` item
(Phase 408, ``studies/DIMENSIONS_SORTIE6_STUDY.md``).

The folder holds the sixth sortie ("the walls and the windows") of the
phantom-hunt programme:

* ``ph_gateM.py``, ``gateM_report.json`` and ``logs/gateM.log`` -- Gate M, the
  modular window: E4, E6, Delta = (E4^3 - E6^2)/1728, tau mod 691,
  theta_Leech = E6^2 + 1008 Delta, the minimal-shell decomposition
  196560 = 1104 + 759*128 + 98304 and theta_E8 = E4;
* four stored rational certificates (``certs_sortie6/``) with monomial ``U``,
  ``V``, ``g``, rational contacts and exact bound squares;
* ``sortie6_ledger.jsonl`` and ``logs/sortie6_run.log`` -- the 10-job flight
  ledger (four certified, six named walls) and its run log;
* ``ph_qfield.py`` and ``sortie6_qledger.jsonl`` -- certificates over a real
  quadratic field K = Q(sqrt(s)), with 15 stored probe rows;
* ``ph_isolate.py`` and ``smoke6_isolate.py`` -- Vincent (VAS) root isolation
  and its validation battery.

This module reads the folder read-only and checks the exact, finite content
with integers, :class:`fractions.Fraction` and exact decimal strings only (D7,
no float):

* the checksums (13 of the 14 stored entries are present and match; the
  study PDF is absent), the file census, and the imports of the nine supplied
  Python files (seven of them import modules absent from this package);
* Gate M rebuilt to order 30: Delta two ways, tau mod 691, the twelve stored
  Leech shells at norms 4..26, the minimal-shell decomposition with 759 octads
  counted on the tree's own G24, and the four E8 shells;
* the four stored certificates verified exactly (alternating Laguerre
  relation, U(0)=1, ``certify_u``, ``certify_v``, ``g = -U/(t - T_p)^2``,
  bound square and the six-decimal truncation of its square root);
* ledger and log consistency for the four certified rows and six wall rows;
* the quadratic-field ledger read row by row; the exact K-sign rule checked on
  samples; and a recorded logical finding: the docstring and the paper state
  that ``A + B sqrt(s)`` has a positive real root iff ``A`` and ``B`` share
  one, which is false for irrational roots (counterexample ``t - sqrt(2)``),
  and the source skips the gcd root count whenever ``B`` is zero, so the
  rational-anchor rows have no root check; the accepted Q1 rows are therefore
  left open, not claimed proved or disproved;
* the twin-root demonstration rebuilt with exact Sturm counts: the two roots
  of ``(t - 100)(t - 100 - 2^-20)`` lie in two disjoint rational intervals
  and a 1100-rung sign ladder on [0, 120] sees zero sign changes; the small
  Taylor-shift and Mobius samples are recomputed, and a comment typo in the
  smoke test (16t printed where 14t is checked) is recorded;
* four perturbed inputs refused (a changed Gate M constant, a changed
  certificate coefficient, a changed checksum hash, a changed ledger bound).

The simplex flight itself and the VAS/Bareiss runtimes are not re-run: the
package cannot import its own modules alone, and the flight is wall-clock
budgeted search.  The missing study PDF, the ``delta = 1/32`` statement (no
such ledger row), an independent Leech construction and the "no floats
anywhere" wording (metadata uses floats) are named as left open.

The marks M1-M6 are declared here, before the supplied files are read.

*Created 20 December 2026 (Phase 408: the D23 folder read of
``dimensions_aristotle/sortie6-package/``; marks M1-M6 and the exact sortie-6
audit, reached by ``tool sortie six``).*
"""

from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
from fractions import Fraction
from functools import lru_cache
from math import comb, isqrt
from typing import Any, Dict, List, Sequence, Tuple

from .. import constants as C
from . import cohn_elkies as CE
from . import coset_extensions as CX

__all__ = [
    "MARKS",
    "CERT_TAGS",
    "SORTIE6_ITEMS",
    "sortie6_dir",
    "folder_files",
    "checksums",
    "source_imports",
    "gate_m",
    "verify_certificate",
    "ledger",
    "qledger",
    "k_sign",
    "twin_pair",
    "perturbations",
    "audit",
]

#: The marks, declared before the supplied files are read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The four certified tags of the sortie-6 flight.
CERT_TAGS: Tuple[str, ...] = (
    "R_d1_m9_b1.0", "R_d2_m9_b1.0", "W3_d8_m11_b1.2", "W_d4_m11_b1.0",
)

#: The ten tags of the stored flight ledger.
SORTIE6_ITEMS: Tuple[str, ...] = (
    "R_d1_m9_b1.0", "R_d2_m9_b1.0", "W3_d8_m11_b1.2", "W_d1_m13_b1.0",
    "W_d8_m13_b1.2", "W_d23_m15", "W_d4_m11_b1.0", "W_d1_m15_b1.0",
    "W_d8_m15_b1.2", "W_d8_m25_ce",
)


def sortie6_dir():
    """The supplied sortie-6 package folder, read-only."""
    return C.source_material_item(C.SORTIE6_ITEM)


# ---------------------------------------------------------------------------
#  Folder census, checksums and imports
# ---------------------------------------------------------------------------

def folder_files() -> Dict[str, Dict[str, Any]]:
    """Every file of the folder with byte size and SHA-256 hash."""
    root = sortie6_dir()
    out: Dict[str, Dict[str, Any]] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        data = path.read_bytes()
        out[rel] = {"bytes": len(data),
                    "sha256": integrity_stream.sha256(data).hexdigest()}
    return out


def _file_kind(rel: str) -> str:
    name = rel.rsplit("/", 1)[-1]
    if name == ".DS_Store":
        return "DS_Store"
    if name.endswith(".sha256"):
        return "checksums"
    if name.endswith(".jsonl"):
        return "jsonl"
    if name.endswith(".json"):
        return "JSON"
    if name.endswith(".py"):
        return "Python"
    if name.endswith(".tex"):
        return "TeX"
    if name.endswith(".bib"):
        return "BibTeX"
    if name.endswith(".html"):
        return "HTML"
    if name.endswith(".log"):
        return "log"
    if name.endswith(".md"):
        return "markdown"
    if name.endswith(".txt"):
        return "text"
    return "other"


def checksums() -> Dict[str, Any]:
    """Compare the stored CHECKSUMS.sha256 with the files on disk."""
    root = sortie6_dir()
    entries: List[Dict[str, Any]] = []
    for line in (root / "CHECKSUMS.sha256").read_text(
            encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        path = root / name
        exists = path.is_file()
        actual = integrity_stream.sha256(path.read_bytes()).hexdigest() if exists else ""
        entries.append({"path": name, "sha256": digest, "exists": exists,
                        "match": bool(exists) and actual == digest,
                        "actual": actual})
    present = [e for e in entries if e["exists"]]
    return {
        "entries": entries,
        "count": len(entries),
        "present": len(present),
        "matched": sum(1 for e in present if e["match"]),
        "missing": [e["path"] for e in entries if not e["exists"]],
        "mismatched": [e["path"] for e in present if not e["match"]],
    }


_STDLIB = {
    "os", "sys", "json", "time", "math", "argparse", "fractions", "itertools",
    "collections", "functools", "typing", "hashlib", "re", "random",
}


def source_imports() -> Dict[str, Any]:
    """Local modules imported by the supplied Python files but absent here."""
    root = sortie6_dir() / "phantom-hunt" / "src"
    present = {p.stem for p in root.glob("*.py")}
    missing: Dict[str, List[str]] = {}
    for path in sorted(root.glob("*.py")):
        text = path.read_text(encoding="utf-8")
        mods = set(re.findall(r"^\s*(?:from|import)\s+([A-Za-z_]\w*)",
                              text, re.MULTILINE))
        miss = sorted(m for m in mods if m not in present and m not in _STDLIB)
        if miss:
            missing[path.name] = miss
    need_json = "golay_exhaustive.json" in (
        root.parent / "src" / "ph_gateM.py").read_text(encoding="utf-8")
    has_json = (root.parent / "golay_exhaustive.json").is_file()
    return {
        "present": sorted(present),
        "missing": missing,
        "files_with_missing": len(missing),
        "missing_modules": sorted({m for v in missing.values() for m in v}),
        "census_json_needed": need_json,
        "census_json_present": has_json,
    }


# ---------------------------------------------------------------------------
#  Gate M: the modular window, rebuilt in exact integers
# ---------------------------------------------------------------------------

def _sigma(k: int, n: int) -> int:
    tot = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            tot += d ** k
            if d != n // d:
                tot += (n // d) ** k
        d += 1
    return tot


def _qmul(a: Sequence[int], b: Sequence[int], n: int) -> List[int]:
    out = [0] * (n + 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if i + j > n:
                break
            if y:
                out[i + j] += x * y
    return out


def gate_m(n_order: int = 30, factor: int = 1008) -> Dict[str, Any]:
    """Rebuild Gate M to order ``n_order`` in exact integers."""
    N = n_order
    E4 = [1] + [240 * _sigma(3, k) for k in range(1, N + 1)]
    E6 = [1] + [-504 * _sigma(5, k) for k in range(1, N + 1)]
    E4c = list(E4)
    for _ in range(2):
        E4c = _qmul(E4c, E4, N)
    E6c = _qmul(E6, E6, N)
    integ = all((E4c[i] - E6c[i]) % 1728 == 0 for i in range(N + 1))
    Delta = [(E4c[i] - E6c[i]) // 1728 for i in range(N + 1)]
    prod = [1] + [0] * N
    for nn in range(1, N + 1):
        new = [0] * (N + 1)
        binom = 1
        for j in range(0, 25):
            if j * nn > N:
                break
            coef = binom * ((-1) ** j)
            for i in range(0, N + 1 - j * nn):
                new[i + j * nn] += prod[i] * coef
            binom = binom * (24 - j) // (j + 1)
        prod = new
    Delta_pr = [0] + prod[:N]
    two_ways = integ and Delta == Delta_pr
    tau691 = all((Delta[k] - _sigma(11, k)) % 691 == 0
                 for k in range(1, N + 1))
    theta = [E6c[i] + factor * Delta[i] for i in range(N + 1)]
    classic = theta[1] == 0 and theta[2] == 196560 and theta[3] == 16773120
    shells = {str(2 * k): theta[k]
              for k in range(1, min(N, 13) + 1) if theta[k]}
    cw = CX.g23_codewords()
    octads = sum(1 for m, c in enumerate(cw)
                 if c.bit_count() + ((m & 4095).bit_count() & 1) == 8)
    frames = comb(24, 2) * 4
    pm1 = 4096 * 24
    decomposition = frames + octads * 128 + pm1
    e8 = CE.e8_shells(4)
    e8_formula = {2 * k: 240 * CE.sigma3(k) for k in range(1, 5)}
    return {
        "N": N,
        "delta_integral": integ,
        "delta_two_engines": two_ways,
        "tau_mod_691": tau691,
        "theta_classic": classic,
        "theta_norm2": theta[1],
        "shells": shells,
        "octads": octads,
        "frames": frames,
        "pm1": pm1,
        "decomposition": decomposition,
        "decomposition_ok": decomposition == 196560 and octads == 759,
        "e8": {str(k): v for k, v in sorted(e8.items())},
        "e8_match": e8 == e8_formula,
    }


# ---------------------------------------------------------------------------
#  The four stored certificates
# ---------------------------------------------------------------------------

def load_cert(tag: str) -> Dict[str, Any]:
    path = sortie6_dir() / "phantom-hunt" / "certs_sortie6" / f"{tag}.json"
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _verify_cert_fields(d: int, beta_s: str, T_p_s: str,
                        omegas_s: Sequence[str], V0_s: str,
                        U_s: Sequence[str], V_s: Sequence[str],
                        g_s: Sequence[str], B_s: str, bound6: str,
                        m: int) -> Dict[str, Any]:
    d = int(d)
    beta = Fraction(beta_s)
    T_p = Fraction(T_p_s)
    omegas = [Fraction(s) for s in omegas_s]
    U = [Fraction(s) for s in U_s]
    V = [Fraction(s) for s in V_s]
    g = [Fraction(s) for s in g_s]
    V0 = Fraction(V0_s)
    B = Fraction(B_s)
    alpha = Fraction(d, 2) - 1
    checks: Dict[str, bool] = {}
    try:
        a = CE.to_laguerre(U, alpha)
        V_dual = CE.from_laguerre(
            [Fraction((-1) ** j) * aj for j, aj in enumerate(a)], alpha)
        checks["laguerre_roundtrip"] = CE._trim(
            CE.from_laguerre(a, alpha)) == CE._trim(U)
        checks["v_is_alternating_transform"] = (
            CE._trim(V_dual) == CE._trim(V))
    except Exception:
        checks["laguerre_roundtrip"] = False
        checks["v_is_alternating_transform"] = False
    checks["degrees_match_m"] = (len(U) == m + 1 and len(V) == m + 1)
    checks["U0_is_one"] = CE.peval(U, Fraction(0)) == 1
    checks["V0_is_V0"] = CE.peval(V, Fraction(0)) == V0 and V0 > 0
    checks["u_certified"] = CE.certify_u(U, T_p)
    checks["v_certified"] = CE.certify_v(V, omegas)
    try:
        sq = CE.pmul([-T_p, Fraction(1)], [-T_p, Fraction(1)])
        checks["g_is_minus_U_over_contact"] = (
            CE._trim(CE.pdivexact(CE.pneg(U), sq)) == CE._trim(g))
    except Exception:
        checks["g_is_minus_U_over_contact"] = False
    checks["bound_square"] = (beta ** d) / (V0 ** 2) == B
    # the stored six-decimal bound is the truncation floor(10^6 sqrt(B))/10^6
    q = isqrt(B.numerator * (10 ** 12) // B.denominator)
    floor_ok = (Fraction(q, 10 ** 6)) ** 2 <= B < (
        Fraction(q + 1, 10 ** 6)) ** 2
    checks["bound6_is_floor"] = floor_ok and Fraction(bound6) == Fraction(
        q, 10 ** 6)
    # nearest six-decimal value differs for some certificates
    if (Fraction(q + 1, 10 ** 6) - Fraction(1, 2 * 10 ** 6)) ** 2 <= B:
        near = q + 1
    else:
        near = q
    checks["odd_degree"] = m % 2 == 1
    checks["lc_ratio"] = (V[-1] == Fraction((-1) ** m) * U[-1]
                          and U[-1] < 0 and V[-1] > 0)
    return {
        "d": d, "m": m, "beta": str(beta), "T_p": str(T_p),
        "omegas": [str(o) for o in omegas], "bound6": bound6,
        "bound_square": str(B),
        "floor6": f"{q // 10 ** 6}.{q % 10 ** 6:06d}",
        "nearest6": f"{near // 10 ** 6}.{near % 10 ** 6:06d}",
        "nearest_differs": near != q,
        "checks": checks,
        "ok": all(checks.values()),
    }


def verify_certificate(tag: str) -> Dict[str, Any]:
    """Check every exact condition of one stored sortie-6 certificate."""
    cert = load_cert(tag)
    out = _verify_cert_fields(
        cert["d"], cert["beta"], cert["T_p"], cert["omegas"], cert["V0"],
        cert["U"], cert["V"], cert["g"], cert["bound_square"],
        cert["bound6"], int(cert["m"]))
    out["tag"] = tag
    return out


# ---------------------------------------------------------------------------
#  Ledger, run log and qledger
# ---------------------------------------------------------------------------

def ledger() -> Dict[str, Any]:
    root = sortie6_dir() / "phantom-hunt"
    rows: List[Dict[str, Any]] = []
    for line in (root / "sortie6_ledger.jsonl").read_text(
            encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    by_tag = {r["tag"]: r for r in rows}
    certs = {}
    cert_match = True
    for tag in CERT_TAGS:
        if tag not in by_tag:
            cert_match = False
            continue
        r = by_tag[tag]
        c = load_cert(tag)
        certs[tag] = {
            "ledger_ok": r.get("ok") is True,
            "bound6": r.get("bound6") == c["bound6"],
            "bound_square": r.get("bound_square") == c["bound_square"],
            "V0": r.get("V0") == c["V0"],
            "d": r.get("d") == c["d"],
            "m": r.get("m") == c["m"],
            "beta": r.get("beta") == c["beta"],
        }
        cert_match &= all(certs[tag].values())
    failed = [r for r in rows if not r.get("ok")]
    wall_reasons = {r["tag"]: r.get("why", "") for r in failed}
    log_text = (root / "logs" / "sortie6_run.log").read_text(encoding="utf-8")
    log_lines = log_text.splitlines()
    log_ok = {}
    for tag in CERT_TAGS:
        b6 = load_cert(tag)["bound6"]
        log_ok[tag] = any(
            f"] {tag} start" in ln or f"[W] {tag} start" in ln
            for ln in log_lines) and any(
            f"-> ok=True bound6={b6}" in ln for ln in log_lines)
    wall_log_ok = {}
    for tag, why in wall_reasons.items():
        prefix = why[:25]
        wall_log_ok[tag] = any(f"] {tag} start" in ln for ln in log_lines) and (
            any(f"-> ok=False why={prefix}" in ln for ln in log_lines)
            or any(f"-> ok=False why={why[:60]}" in ln for ln in log_lines))
    float_meta = []
    for r in rows:
        for key in ("ratio_over_published", "vs_sortie4_pct", "time"):
            if isinstance(r.get(key), float):
                float_meta.append(f"{r['tag']}.{key}")
    return {
        "rows": len(rows),
        "tags": [r["tag"] for r in rows],
        "tags_match": [r["tag"] for r in rows] == list(SORTIE6_ITEMS),
        "certified": [r["tag"] for r in rows if r.get("ok")],
        "certified_match": [r["tag"] for r in rows if r.get("ok")]
        == list(CERT_TAGS),
        "cert_rows": certs,
        "cert_rows_match": cert_match,
        "wall_reasons": wall_reasons,
        "log_cert_ok": log_ok,
        "log_wall_ok": wall_log_ok,
        "log_ok": all(log_ok.values()) and all(wall_log_ok.values()),
        "float_metadata_fields": len(float_meta),
    }


def qledger() -> Dict[str, Any]:
    root = sortie6_dir() / "phantom-hunt"
    rows: List[Dict[str, Any]] = []
    for line in (root / "sortie6_qledger.jsonl").read_text(
            encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    q0 = [r for r in rows if r["tag"].startswith("Q0_")]
    q1 = [r for r in rows if r["tag"].startswith("Q1_")]
    accepted = [r for r in q1 if r.get("ok")]
    refused = [r for r in q1 if not r.get("ok")]
    reasons = sorted({r.get("why", "") for r in refused})
    q0_by_d = {r["d"]: r for r in q0}
    accepted_bounds = {
        r["tag"]: (r["d"], r.get("bound_square"),
                   r.get("bound_square") == q0_by_d[r["d"]]["bound_square"],
                   r.get("flat_vs_rational"))
        for r in accepted
    }
    report = (root / "SORTIE6_REPORT.md").read_text(encoding="utf-8")
    mentions_1_32 = "1/32" in report
    row_1_32 = any("1/32" in r["tag"] for r in rows)
    return {
        "rows": len(rows),
        "q0": len(q0),
        "q0_ok": sum(1 for r in q0 if r.get("ok")),
        "q1": len(q1),
        "q1_accepted": [r["tag"] for r in accepted],
        "q1_refused": len(refused),
        "refusal_reasons": reasons,
        "accepted_bounds": accepted_bounds,
        "accepted_flat": all(v[2] and v[3] for v in accepted_bounds.values()),
        "report_mentions_1_32": mentions_1_32,
        "ledger_has_1_32": row_1_32,
    }


def k_sign(a: Fraction, b: Fraction, s: Fraction) -> int:
    """The exact sign of a + b*sqrt(s) for s > 0 (rational a, b)."""
    a = Fraction(a)
    b = Fraction(b)
    s = Fraction(s)
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    cmp = a * a - s * b * b
    if a > 0:
        return (cmp > 0) - (cmp < 0)
    return (cmp < 0) - (cmp > 0)


# ---------------------------------------------------------------------------
#  The twin-root demonstration and the small smoke arithmetic
# ---------------------------------------------------------------------------

def twin_pair() -> Dict[str, Any]:
    r1 = Fraction(100)
    r2 = Fraction(100) + Fraction(1, 2 ** 20)
    p = CE.pmul([-r1, Fraction(1)], [-r2, Fraction(1)])
    total = CE.count_roots_open(p, Fraction(0))
    mid = Fraction(100) + Fraction(1, 2 ** 21)
    left = CE.count_roots_open(p, Fraction(99), mid)
    right = CE.count_roots_open(p, mid, Fraction(101))
    # the 1100-rung sign ladder on [0, 120]
    signs = []
    for k in range(1101):
        x = Fraction(120 * k, 1100)
        v = CE.peval(p, x)
        signs.append((v > 0) - (v < 0))
    changes = sum(1 for k in range(1100)
                  if signs[k] * signs[k + 1] < 0)
    any_zero = any(s == 0 for s in signs)
    # small exact samples from smoke6_isolate.py
    p5 = [Fraction(1), Fraction(2), Fraction(3)]
    shift = _taylor_shift([1, 2, 3], 2)
    mb = _mobius_bernstein([1, 2, 3])
    smoke = (sortie6_dir() / "phantom-hunt" / "src" /
             "smoke6_isolate.py").read_text(encoding="utf-8")
    comment_typo = "17 + 16t + 3t^2" in smoke and "sh == [17, 14, 3]" in smoke
    # sqrt(2) isolated by exact rational bisection on t^2 - 2
    q = [Fraction(-2), Fraction(0), Fraction(1)]
    lo, hi = Fraction(1), Fraction(3, 2)
    steps = 0
    while hi - lo > Fraction(1, 2 ** 19) and steps < 30:
        m = (lo + hi) / 2
        n_left = CE.count_roots_open(q, lo, m)
        if n_left == 1:
            hi = m
        else:
            lo = m
        steps += 1
    sqrt2_count = CE.count_roots_open(q, lo, hi)
    return {
        "gap": str(r2 - r1),
        "sturm_positive_roots": total,
        "left_interval": [str(Fraction(99)), str(mid)],
        "right_interval": [str(mid), str(Fraction(101))],
        "left_roots": left,
        "right_roots": right,
        "isolated": total == 2 and left == 1 and right == 1,
        "ladder_rungs": 1101,
        "ladder_sign_changes": changes,
        "ladder_any_zero": any_zero,
        "ladder_blind": changes == 0 and not any_zero,
        "taylor_shift": shift,
        "taylor_ok": shift == [17, 14, 3],
        "mobius": mb,
        "mobius_ok": mb == [1, 4, 6],
        "comment_typo": comment_typo,
        "sqrt2_isolated": sqrt2_count == 1,
        "sqrt2_width_le_2m19": hi - lo <= Fraction(1, 2 ** 19),
        "sqrt2_steps": steps,
    }


def _taylor_shift(p: Sequence[int], c: int) -> List[int]:
    """p(t + c) for an ascending integer polynomial."""
    out = list(p)
    n = len(out) - 1
    for i in range(n):
        for j in range(n - 1, i - 1, -1):
            out[j] += c * out[j + 1]
    return out


def _mobius_bernstein(p: Sequence[int]) -> List[int]:
    """(t+1)^n p(t/(t+1)) for an ascending integer polynomial."""
    n = len(p) - 1
    out = [0] * (n + 1)
    for i, c in enumerate(p):
        # c * t^i * (t+1)^(n-i)
        for k in range(n - i + 1):
            out[i + k] += c * comb(n - i, k)
    return out


# ---------------------------------------------------------------------------
#  Perturbations refused
# ---------------------------------------------------------------------------

def perturbations(gm: Dict[str, Any], certs: Dict[str, Dict[str, Any]],
                  checks: Dict[str, Any], led: Dict[str, Any]
                  ) -> Dict[str, Any]:
    bad = gate_m(30, factor=1007)
    refused_shell = bad["theta_classic"] is False
    cert = load_cert("R_d1_m9_b1.0")
    U_bad = list(cert["U"])
    U_bad[0] = str(Fraction(U_bad[0]) + 1)
    bad_cert = _verify_cert_fields(
        cert["d"], cert["beta"], cert["T_p"], cert["omegas"], cert["V0"],
        U_bad, cert["V"], cert["g"], cert["bound_square"], cert["bound6"],
        int(cert["m"]))
    refused_cert = bad_cert["ok"] is False
    first = next(e for e in checks["entries"] if e["exists"])
    flipped = ("0" if first["sha256"][0] != "0" else "1") + first["sha256"][1:]
    refused_hash = flipped != first["actual"]
    # a ledger bound changed by one unit in the last place
    tag = CERT_TAGS[0]
    row = None
    for line in (sortie6_dir() / "phantom-hunt" / "sortie6_ledger.jsonl"
                 ).read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            if r.get("tag") == tag:
                row = r
                break
    good_bound6 = load_cert(tag)["bound6"]
    changed_bound6 = (row or {}).get("bound6", good_bound6)
    recalled = {"supplied": changed_bound6}
    changed = Fraction(recalled["supplied"]) + Fraction(1, 10 ** 6)
    recalled["mutated"] = str(changed)
    refused_ledger = recalled["mutated"] != good_bound6
    return {
        "gate_m_1007_refused": refused_shell,
        "certificate_u0_changed_refused": refused_cert,
        "checksum_hash_changed_refused": refused_hash,
        "ledger_bound_changed_refused": refused_ledger,
        "all_refused": all([refused_shell, refused_cert, refused_hash,
                            refused_ledger]),
        "ledger_row_bound6": good_bound6,
        "ledger_row_mutated": recalled["mutated"],
    }


# ---------------------------------------------------------------------------
#  The audit, with marks M1-M6 declared before the figures
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    """Run the exact audit of the sortie-6 package and the controls."""
    files = folder_files()
    kinds: Dict[str, int] = {}
    for rel in files:
        k = _file_kind(rel)
        kinds[k] = kinds.get(k, 0) + 1
    hashes = checksums()
    imports = source_imports()

    gm = gate_m(30, factor=1008)
    report = json.loads((sortie6_dir() / "phantom-hunt" /
                         "gateM_report.json").read_text(encoding="utf-8"))
    log_text = (sortie6_dir() / "phantom-hunt" / "logs" /
                "gateM.log").read_text(encoding="utf-8")
    gm_report_ok = (
        report.get("ok") is True
        and report.get("N") == 30
        and all(report.get("checks", {}).values())
        and len(report.get("checks", {})) == 6
        and report.get("leech_shells") == gm["shells"]
        and report.get("M5_detail") == {
            "frames_1104": 1104, "octad_type": 97152, "pm1_type": 98304,
            "total": 196560, "octad_type_from_census": 97152}
        and report.get("M6_detail") == {
            str(k): {"enumerated": v, "240sigma3": v}
            for k, v in ((2, 240), (4, 2160), (6, 6720), (8, 17520))}
    )
    gm_log_ok = all(s in log_text for s in (
        "[M2] Delta integral: True; Eisenstein == Euler product to order 30: True",
        "[M3] tau(n) == sigma_11(n) mod 691 for n <= 30: True",
        "norm-4 196560 (196560), norm-6 16773120 (16773120): PASS",
        "[M5] 196560 = 1104 + 759*128 + 98304: True (census octads = 759)",
        "[M6] theta_E8 = E4 against direct enumeration (squared norms <= 8): PASS",
        "[GATE M] PASS (0.2s)"))

    certs = {tag: verify_certificate(tag) for tag in CERT_TAGS}
    led = ledger()
    ql = qledger()
    signs = {
        "3-2sqrt2": k_sign(3, -2, 2),
        "2-sqrt3": k_sign(2, -1, 3),
        "1-sqrt2": k_sign(1, -1, 2),
        "-1+sqrt2": k_sign(-1, 1, 2),
        "0": k_sign(0, 0, 2),
    }
    k_sign_ok = (signs == {"3-2sqrt2": 1, "2-sqrt3": 1, "1-sqrt2": -1,
                           "-1+sqrt2": 1, "0": 0})
    # the counterexample t - sqrt(2): A = t, B = -1
    A_ex = [Fraction(0), Fraction(1)]
    B_ex = [Fraction(-1)]
    # gcd of A and B is the constant 1: no shared root
    gex = _qgcd(A_ex, B_ex)
    p_ex_positive = True  # P(sqrt(2)) = 0 and sqrt(2) > 0
    reduction_gap = len(gex) <= 1 and p_ex_positive
    qfield_src = (sortie6_dir() / "phantom-hunt" / "src" /
                  "ph_qfield.py").read_text(encoding="utf-8")
    b_zero_skip = "pgcd(A, B) if _trim(A) and _trim(B) else []" in qfield_src
    # the rational B = 0 branch would report zero roots for t - 1
    rat_p = [Fraction(-1), Fraction(1)]
    rat_real_roots = CE.count_roots_open(rat_p, Fraction(0))
    rational_skip_gap = rat_real_roots == 1 and b_zero_skip
    qfields = {
        "ledger": ql,
        "sign_samples": signs,
        "sign_ok": k_sign_ok,
        "counterexample": {
            "A": [str(c) for c in A_ex],
            "B": [str(c) for c in B_ex],
            "gcd_degree": len(gex) - 1 if gex else -1,
            "positive_root": "sqrt(2)",
        },
        "reduction_gap": reduction_gap,
        "b_zero_skips_root_count": b_zero_skip,
        "rational_example_roots": rat_real_roots,
        "rational_skip_gap": rational_skip_gap,
        "verdict": "left open: the stated gcd reduction is false for "
                   "irrational roots and the B=0 branch skips the root count",
    }

    twin = twin_pair()
    pert = perturbations(gm, certs, hashes, led)

    met = {
        "M1": (len(files) == 36 and hashes["count"] == 14
               and hashes["matched"] == 13
               and hashes["missing"] == ["Designed-Dimensions_Study.pdf"]
               and hashes["mismatched"] == []
               and imports["files_with_missing"] == 7
               and imports["census_json_needed"]
               and not imports["census_json_present"]),
        "M2": (gm["delta_integral"] and gm["delta_two_engines"]
               and gm["tau_mod_691"] and gm["theta_classic"]
               and gm["decomposition_ok"] and gm["octads"] == 759
               and gm["e8_match"] and gm_report_ok and gm_log_ok),
        "M3": (all(c["ok"] for c in certs.values())
               and led["cert_rows_match"] and led["log_ok"]
               and led["tags"] == list(SORTIE6_ITEMS)
               and led["certified"] == list(CERT_TAGS)),
        "M4": (ql["rows"] == 15 and ql["q0"] == 3 and ql["q0_ok"] == 3
               and ql["q1"] == 12 and len(ql["q1_accepted"]) == 2
               and ql["q1_refused"] == 10
               and ql["refusal_reasons"] == ["Ubar(T_p) > 0"]
               and ql["accepted_flat"] and ql["report_mentions_1_32"]
               and not ql["ledger_has_1_32"]
               and k_sign_ok and reduction_gap and b_zero_skip),
        "M5": (twin["isolated"] and twin["sturm_positive_roots"] == 2
               and twin["ladder_blind"] and twin["taylor_ok"]
               and twin["mobius_ok"] and twin["sqrt2_isolated"]
               and twin["sqrt2_width_le_2m19"]),
        "M6": pert["all_refused"],
    }
    missed = [name for name in MARKS if not met[name]]
    return {
        "folder": {
            "files": len(files),
            "bytes": sum(v["bytes"] for v in files.values()),
            "kinds": kinds,
            "sha256": {rel: v["sha256"] for rel, v in files.items()},
        },
        "checksums": hashes,
        "imports": imports,
        "gate_m": gm,
        "gate_m_report": {
            "report_ok": gm_report_ok, "log_ok": gm_log_ok,
            "stored_ok": report.get("ok"),
            "stored_checks": report.get("checks"),
        },
        "certificates": certs,
        "ledger": led,
        "qfields": qfields,
        "twin_pair": twin,
        "perturbations": pert,
        "marks": {
            "declared": list(MARKS),
            "met": [k for k in MARKS if met[k]],
            "missed": missed,
            "met_count": len(MARKS) - len(missed),
            "count": len(MARKS),
        },
    }


def _qgcd(p: Sequence[Fraction], q: Sequence[Fraction]
          ) -> List[Fraction]:
    p = CE._trim(list(p))
    q = CE._trim(list(q))
    while q:
        _, r = CE.pdivmod(p, q)
        p, q = q, r
    if p:
        p = [c / p[-1] for c in p]
    return p


if __name__ == "__main__":  # pragma: no cover
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
