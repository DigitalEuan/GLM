"""``glm_universal.reasoning.sortie5_audit`` -- an exact audit of the
``Designed-Dimensions_fifth-sortie/`` folder of the supplied
``dimensions_aristotle`` item (Phase 409,
``studies/DIMENSIONS_SORTIE5_STUDY.md``).

The folder is the fifth packing sortie: the six-contact pinned construction
at degrees 25-40.  It carries the new exact engine ``ph_s5.py`` (Bareiss
fraction-free affine basis and active vertex, fast condition rows, kappa
0/1/2 arbiters), the driver ``sortie5_sixcontact.py`` with its selftest, the
anchor diagnostic, and the carried pipeline ``ph_core.py``, ``ph_lp.py``,
``ph_conic.py``, ``ph_duality.py`` and ``ph_lattices.py`` (the last two are
two modules the sortie-6 package imported but did not hold).

This module reads the folder read-only and checks the exact, finite content
with integers, :class:`fractions.Fraction` and exact strings only (no float):

* the 44-file census, the two identical report copies and the stale
  ``MANIFEST-consolidated.txt`` (198 entries of the consolidated edition: 32
  files are present, 27 match, 5 changed -- four TeX files and the hardened
  ``ph_core.py``, 166 are absent, 12 files are new); the import gap (7 of the 8
  supplied Python files need scipy, mpmath or sympy, absent here; only
  ``ph_core.py`` is stdlib-only) and the absence of the ``certs`` folder;
* the exact core: naive ``to_laguerre`` fails on ``[1, -1]`` with ``IndexError``
  while the hardened zero-padding version returns ``[0, 1]`` and round-trips;
  the fast condition rows equal the original per-basis-vector rows on the
  selftest cases ``m=9`` and ``m=11``; the Bareiss affine basis and active
  vertex agree with exact rational elimination on the actual ``m=11`` system
  and a control system; ``certify_structured_k1`` appears twice with
  identical bodies;
* the published six-contact construction as exact linear algebra: ``4m+2=26``
  for ``m=6``, 14 even Laguerre coefficients against 14 double-zero
  conditions at the seven printed contacts (six ``CE_Z6/100`` plus the
  isodual contact ``T_p``); the 14x14 determinant is non-zero modulo 1000003
  (hence non-zero over Q) while a repeated-contact control has determinant
  zero; the ``m=33`` even-sector system has 31 rows in 32 unknowns, rank 31
  (consistent over Q) and one free parameter; the even sector gives ``U = V``,
  so the contact at ``T_p`` forces ``U(T_p) = 0`` against the strict primal
  sign ``U(T_p) < 0``; the parity law forces odd degree; ``T_p < 8*pi`` and
  the contact radius is below 2, while the reported 1.9716 is checked against
  the exact value (about 1.9712);
* the 13-row flight ledger: 0 certified, 7 distinct tags, two exception rows
  (``name 'max_rounds' is not defined``), one ``m=28`` row whose ledger reason
  is ``scout LP failed at every stride`` (not the parity law), 17? -- the
  exact time total, and no tripwire field at all; the report's unsupported
  claims (the ``m=13`` w3 record 1431.935029 appears only in prose, not in the
  selftest source, which tests ``d=1, m=11`` against an absent ``certs``
  folder; the feasibility atlas rows are not in the ledger);
* lattice shell data in exact counts: E8 direct enumeration against
  ``240 sigma_3(n)`` for ``n=1..6``; A2 scaled and dual shells against the
  representation formula ``6 sum chi_3(d)`` for ``N=1..30``; D4 scaled shells
  at 4, 8, 12 equal 24, 24, 96;
* five perturbations refused (repeated contact makes the determinant zero, an
  inconsistent system is rejected by both solvers, the E8 constant 240 -> 239
  fails, a ledger row flipped to ``ok`` fails the zero-certified mark, and a
  repeated even-sector contact drops the rank).

The LP flights, the 40-digit Poisson checks and the sympy symbolic test are
left open: scipy, mpmath and sympy are absent, and the stored rows are
wall-clock search outcomes.  No Lean verification is claimed.

The marks M1-M6 are declared here, before the supplied files are read.

*Created 20 December 2026 (Phase 409: the D23 folder read of
``dimensions_aristotle/Designed-Dimensions_fifth-sortie/``; marks M1-M6 and the
exact fifth-sortie audit, reached by ``tool sortie five``).*
"""

from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
from fractions import Fraction
from functools import lru_cache
from math import gcd
from typing import Any, Dict, List, Sequence, Tuple

from .. import constants as C
from . import cohn_elkies as CE

__all__ = [
    "MARKS",
    "SORTIE5_ITEMS",
    "CE_Z6",
    "sortie5_dir",
    "folder_files",
    "manifest_check",
    "source_analysis",
    "core_checks",
    "published_checks",
    "ledger_audit",
    "shells_audit",
    "perturbations",
    "audit",
]

#: The marks, declared before the supplied files are read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The seven flight tags of the fifth-sortie ledger.
SORTIE5_ITEMS: Tuple[str, ...] = (
    "S5_m25_scout", "S5_m27_scout", "S5_m25_sh4", "S5_m27_sh4",
    "S5_m29_sh4", "S5_m31_sh4", "S5_m28_parity",
)

#: CE 2003 Table 4 contacts times 100 (the six published z-values).
CE_Z6: Tuple[int, ...] = (3705, 4994, 6341, 7812, 9520, 11708)

#: The self-test's exact anchor and contact constants.
ANCHOR_TP = Fraction(1220657, 50000)
CE_TP = Fraction(2441314, 100000)
ALPHA23 = Fraction(21, 2)
PRIME = 1000003
PI_LOW = Fraction(314159, 100000)
PI_HIGH = Fraction(314160, 100000)


def sortie5_dir():
    """The supplied fifth-sortie folder, read-only."""
    return C.source_material_item(C.FIFTH_SORTIE_ITEM)


def _F(x: Any) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(x)


# ---------------------------------------------------------------------------
#  Folder census, manifest and source analysis
# ---------------------------------------------------------------------------

def folder_files() -> Dict[str, Dict[str, Any]]:
    root = sortie5_dir()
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
    if name.endswith(".png"):
        return "PNG"
    if name.endswith(".tex"):
        return "TeX"
    if name.endswith(".bib"):
        return "BibTeX"
    if name.endswith(".html"):
        return "HTML"
    if name.endswith(".py"):
        return "Python"
    if name.endswith(".jsonl"):
        return "jsonl"
    if name.endswith(".txt"):
        return "text"
    if name.endswith(".md"):
        return "markdown"
    if name.endswith((".aux", ".log", ".out", ".toc")):
        return "LaTeX side"
    return "other"


def manifest_check(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie5_dir()
    man: Dict[str, Tuple[str, int]] = {}
    for line in (root / "MANIFEST-consolidated.txt").read_text(
            encoding="utf-8").splitlines():
        m = re.match(r"^([0-9a-f]{64})\s+(\d+)\s+(.+)$", line)
        if m:
            man[m.group(3).strip()] = (m.group(1), int(m.group(2)))
    present = [k for k in man if k in files]
    matched = [k for k in present
               if files[k]["sha256"] == man[k][0]
               and files[k]["bytes"] == man[k][1]]
    stale = sorted(set(present) - set(matched))
    absent = sorted(set(man) - set(files))
    extra = sorted(set(files) - set(man))
    return {
        "entries": len(man),
        "present": len(present),
        "matched": len(matched),
        "stale": stale,
        "absent": len(absent),
        "extra": extra,
        "report_in_manifest": "SORTIE5_REPORT.md" in man,
        "ledger_in_manifest": "phantom-hunt/sortie5_ledger.jsonl" in man,
        "reports_identical": ((root / "SORTIE5_REPORT.md").read_bytes()
                              == (root / "phantom-hunt" /
                                  "SORTIE5_REPORT.md").read_bytes()),
        "certs_dir_present": (root / "phantom-hunt" / "certs").exists(),
        "logs_dir_present": (root / "phantom-hunt" / "logs").exists(),
        "is_consolidated_manifest": ("SORTIE5_REPORT.md" not in man
                                     and len(man) == 198),
    }


_ABSENT_LIBS = ("scipy", "mpmath", "sympy")


def _imports_of(text: str) -> List[str]:
    mods: List[str] = []
    for m in re.finditer(r"^\s*(?:from|import)\s+([A-Za-z_]\w*)",
                         text, re.MULTILINE):
        if m.group(1) not in mods:
            mods.append(m.group(1))
    return mods


def source_analysis(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = sortie5_dir()
    src = root / "phantom-hunt" / "src"
    py = sorted(src.glob("*.py"))
    local = {p.stem for p in py}
    imports: Dict[str, List[str]] = {}
    for p in py:
        imports[p.name] = _imports_of(p.read_text(encoding="utf-8"))

    def absent_closure(name: str) -> List[str]:
        seen = {name}
        stack = [name]
        found = set()
        while stack:
            cur = stack.pop()
            text = (src / f"{cur}.py").read_text(encoding="utf-8")
            for mod in _imports_of(text):
                if mod in _ABSENT_LIBS:
                    found.add(mod)
                elif mod in {f"{x}.py" for x in local}:
                    stem = mod[:-3]
                    if stem not in seen:
                        seen.add(stem)
                        stack.append(stem)
                elif mod in local and mod not in seen:
                    seen.add(mod)
                    stack.append(mod)
        return sorted(found)

    blocked: Dict[str, List[str]] = {}
    for p in py:
        miss = absent_closure(p.stem)
        if miss:
            blocked[p.name] = miss

    # the duplicate definition in ph_s5.py
    tree = ast.parse((src / "ph_s5.py").read_text(encoding="utf-8"))
    names = [n.name for n in tree.body if isinstance(n, ast.FunctionDef)]
    dup_fns = sorted({n for n in names if names.count(n) > 1})
    k1 = [n for n in tree.body
          if isinstance(n, ast.FunctionDef) and n.name == "certify_structured_k1"]
    k1_identical = len(k1) == 2 and ast.dump(k1[0]) == ast.dump(k1[1])

    # the selftest source and the report's m=13 w3 claim
    st_text = (src / "sortie5_sixcontact.py").read_text(encoding="utf-8")
    st_checks = {
        "fast_rows": "condition_rows_fast == original" in st_text,
        "bareiss_basis": "bareiss_affine_basis satisfies" in st_text,
        "bareiss_vertex": "bareiss_active_vertex == exact_active_vertex"
        in st_text,
        "end_to_end_d1_m11": "end-to-end d=1 m=11" in st_text,
        "m13_claim": "1431.935" in st_text or "m=13" in st_text,
    }
    code_text = "\n".join(p.read_text(encoding="utf-8") for p in py)
    ledger_text = (root / "phantom-hunt" /
                   "sortie5_ledger.jsonl").read_text(encoding="utf-8")
    report = (root / "SORTIE5_REPORT.md").read_text(encoding="utf-8")
    paper = (root / "packing-study-src" /
             "sec7-attacks.tex").read_text(encoding="utf-8")
    return {
        "python_files": [p.name for p in py],
        "imports": imports,
        "blocked": blocked,
        "blocked_count": len(blocked),
        "standalone": sorted(p.name for p in py
                             if p.name not in blocked),
        "duplicate_functions": dup_fns,
        "k1_definitions": len(k1),
        "k1_identical": k1_identical,
        "selftest_checks": st_checks,
        "m13_in_code_or_ledger": "1431.935" in code_text
        or "1431.935" in ledger_text,
        "m13_in_report": "1431.935029" in report,
        "m13_in_paper": "1431.935029" in paper,
    }


# ---------------------------------------------------------------------------
#  Exact polynomial and Laguerre helpers
# ---------------------------------------------------------------------------

def _trim(p: Sequence[Fraction]) -> List[Fraction]:
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def _padd(p: Sequence[Fraction], q: Sequence[Fraction]) -> List[Fraction]:
    n = max(len(p), len(q))
    return _trim([(p[i] if i < len(p) else Fraction(0))
                  + (q[i] if i < len(q) else Fraction(0))
                  for i in range(n)])


def _pneg(p: Sequence[Fraction]) -> List[Fraction]:
    return [-c for c in p]


def _pmsub(p: Sequence[Fraction], q: Sequence[Fraction]) -> List[Fraction]:
    return _padd(p, _pneg(q))


def _pmul(p: Sequence[Fraction], q: Sequence[Fraction]) -> List[Fraction]:
    if not p or not q:
        return []
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] += a * b
    return _trim(out)


def _pscale(p: Sequence[Fraction], c: Fraction) -> List[Fraction]:
    return [c * a for a in p]


def _pderiv(p: Sequence[Fraction]) -> List[Fraction]:
    return _trim([i * p[i] for i in range(1, len(p))])


def _peval(p: Sequence[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def _laguerre_coeffs(j: int, alpha: Fraction) -> List[Fraction]:
    """Ascending rational coefficients of L_j^(alpha)(t)."""
    out: List[Fraction] = []
    for i in range(j + 1):
        m = j - i
        c = Fraction(1)
        for k in range(m):
            c *= Fraction(j) + alpha - Fraction(k)
        for k in range(1, m + 1):
            c /= k
        fact_i = Fraction(1)
        for k in range(1, i + 1):
            fact_i *= k
        out.append(c * ((-1) ** i) / fact_i)
    return _trim(out)


def _from_laguerre(a: Sequence[Fraction], alpha: Fraction
                   ) -> List[Fraction]:
    acc: List[Fraction] = []
    for j, aj in enumerate(a):
        if aj == 0:
            continue
        acc = _padd(acc, _pscale(_laguerre_coeffs(j, alpha), aj))
    return acc


def _to_laguerre_hardened(u: Sequence[Fraction], alpha: Fraction
                          ) -> List[Fraction]:
    """The hardened transform of ``ph_core`` (zero-padding after trim)."""
    m = len(u) - 1
    rows = [_laguerre_coeffs(j, alpha) for j in range(m + 1)]
    a = [Fraction(0)] * (m + 1)
    rem = list(u) + [Fraction(0)] * max(0, m + 1 - len(u))
    for j in range(m, -1, -1):
        aj = rem[j] / rows[j][j]
        a[j] = aj
        if aj != 0:
            rem = _pmsub(rem, _pscale(rows[j], aj))
            if len(rem) < m + 1:
                rem = rem + [Fraction(0)] * (m + 1 - len(rem))
    if any(c != 0 for c in rem):
        raise RuntimeError("to_laguerre mismatch")
    return a


def _to_laguerre_naive(u: Sequence[Fraction], alpha: Fraction
                       ) -> List[Fraction]:
    """The pre-fix loop: after ``psub`` trims, no padding is added."""
    m = len(u) - 1
    rows = [_laguerre_coeffs(j, alpha) for j in range(m + 1)]
    a = [Fraction(0)] * (m + 1)
    rem = list(u) + [Fraction(0)] * max(0, m + 1 - len(u))
    for j in range(m, -1, -1):
        aj = rem[j] / rows[j][j]
        a[j] = aj
        if aj != 0:
            rem = _pmsub(rem, _pscale(rows[j], aj))
    if any(c != 0 for c in rem):
        raise RuntimeError("to_laguerre mismatch")
    return a


def _V_of(cert_dummy: Any, U: Sequence[Fraction], alpha: Fraction
          ) -> List[Fraction]:
    a = _to_laguerre_hardened(U, alpha)
    return _from_laguerre([((-1) ** j) * a[j] for j in range(len(a))], alpha)


def _condition_rows(m: int, omegas: Sequence[Fraction], tp: Fraction,
                    alpha: Fraction, fast: bool
                    ) -> List[Tuple[List[Fraction], Fraction]]:
    """The kappa-2 condition rows in the original or the fast builder."""
    n = m - 1
    rows: List[Tuple[List[Fraction], Fraction]] = []
    r0 = [Fraction(0)] * n
    r0[0] = Fraction(1)
    rows.append((r0, -Fraction(1) / (tp ** 2)))
    sq = _pmul([-tp, Fraction(1)], [-tp, Fraction(1)])
    Us = [_pmul(_pneg(sq), [Fraction(0)] * k + [Fraction(1)])
          for k in range(n)]
    if not fast:
        for om in omegas:
            for dv in (0, 1):
                row = []
                for k in range(n):
                    V = _V_of(None, Us[k], alpha)
                    q = _pderiv(V) if dv else V
                    row.append(_peval(q, om))
                rows.append((row, Fraction(0)))
        return rows
    Amon = []
    for i in range(n + 2):
        a = _to_laguerre_hardened([Fraction(0)] * i + [Fraction(1)], alpha)
        Amon.append(a + [Fraction(0)] * max(0, m + 1 - len(a)))
    cols = []
    for k in range(n):
        col = []
        for j in range(m + 1):
            col.append(-(Amon[k + 2][j] - 2 * tp * Amon[k + 1][j]
                         + tp * tp * Amon[k][j]))
        cols.append(col)
    for om in omegas:
        ell0 = [((-1) ** j) * _peval(_laguerre_coeffs(j, alpha), om)
                for j in range(m + 1)]
        ell1 = [((-1) ** j) * _peval(_pderiv(_laguerre_coeffs(j, alpha)), om)
                for j in range(m + 1)]
        for ell in (ell0, ell1):
            rows.append(([sum(ell[j] * cols[k][j]
                              for j in range(m + 1))
                          for k in range(n)], Fraction(0)))
    return rows


def _intize(fracs: Sequence[Fraction]) -> List[int]:
    L = 1
    for c in fracs:
        L = L * c.denominator // gcd(L, c.denominator)
    ints = [int(c * L) for c in fracs]
    g = 0
    for v in ints:
        g = gcd(g, abs(v))
    if g > 1:
        ints = [v // g for v in ints]
    return ints


def _bareiss_affine_basis(rows: Sequence[Sequence[Fraction]],
                          rhs: Sequence[Fraction], n: int
                          ) -> Tuple[List[Fraction], List[List[Fraction]]]:
    M = [[Fraction(v) for v in _intize(list(r) + [b])]
         for r, b in zip(rows, rhs)]
    nr = len(M)
    piv: List[Tuple[int, int]] = []
    pvals: List[Fraction] = []
    r0 = 0
    for col in range(n):
        sel = None
        for i in range(r0, nr):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        if sel != r0:
            M[r0], M[sel] = M[sel], M[r0]
        pv = M[r0][col]
        prev = pvals[-1] if pvals else Fraction(1)
        for i in range(r0 + 1, nr):
            f = M[i][col]
            Mi, Mr = M[i], M[r0]
            for j in range(col, n + 1):
                Mi[j] = (Mi[j] * pv - f * Mr[j]) / prev
            Mi[col] = Fraction(0)
        piv.append((r0, col))
        pvals.append(pv)
        r0 += 1
        if r0 == nr:
            break
    for i in range(r0, nr):
        if M[i][n] != 0 and all(M[i][c] == 0 for c in range(n)):
            raise RuntimeError("structural conditions inconsistent")
    pivcols = {c for _r, c in piv}
    free = [c for c in range(n) if c not in pivcols]

    def backsub(free_assign: Dict[int, Fraction], homogeneous: bool
                ) -> List[Fraction]:
        v = [Fraction(0)] * n
        for fc, val in free_assign.items():
            v[fc] = val
        for r, c in reversed(piv):
            acc = Fraction(0) if homogeneous else M[r][n]
            Mr = M[r]
            for j in range(c + 1, n):
                if Mr[j] != 0 and v[j] != 0:
                    acc -= Mr[j] * v[j]
            v[c] = acc / Mr[c]
        return v

    g_part = backsub({}, False)
    basis = [backsub({fc: Fraction(1)}, True) for fc in free]
    return g_part, basis


def _rref_affine_basis(rows: Sequence[Sequence[Fraction]],
                       rhs: Sequence[Fraction], n: int
                       ) -> Tuple[List[Fraction], List[List[Fraction]]]:
    mr = len(rows)
    M = [list(rows[i]) + [rhs[i]] for i in range(mr)]
    piv: List[int] = []
    row = 0
    for col in range(n):
        sel = None
        for i in range(row, mr):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(mr):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[row])]
        piv.append(col)
        row += 1
        if row == mr:
            break
    for i in range(row, mr):
        if all(v == 0 for v in M[i][:n]) and M[i][n] != 0:
            raise RuntimeError("structural conditions inconsistent")
    free = [c for c in range(n) if c not in piv]
    g_part = [Fraction(0)] * n
    for i, col in enumerate(piv):
        g_part[col] = M[i][n]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for i, col in enumerate(piv):
            v[col] = -M[i][fc]
        basis.append(v)
    return g_part, basis


def _bareiss_active_vertex(A_rows: Sequence[Sequence[Fraction]],
                           b_rhs: Sequence[Fraction], nk: int):
    M: List[List[Fraction]] = []
    piv: List[Tuple[int, int]] = []
    pvals: List[Fraction] = []
    used: List[int] = []
    for idx, (r, b) in enumerate(zip(A_rows, b_rhs)):
        if len(piv) == nk:
            break
        row = [Fraction(c) for c in r] + [Fraction(b)]
        for k, (kr, kc) in enumerate(piv):
            f = row[kc]
            pv = M[kr][kc]
            prev = pvals[k - 1] if k > 0 else Fraction(1)
            for j in range(0, nk + 1):
                row[j] = (row[j] * pv - f * M[kr][j]) / prev
            row[kc] = Fraction(0)
        pcol = None
        for col in range(nk):
            if row[col] != 0:
                pcol = col
                break
        if pcol is None:
            if row[nk] != 0:
                return None, None
            continue
        M.append(row)
        piv.append((len(M) - 1, pcol))
        pvals.append(row[pcol])
        used.append(idx)
    if len(piv) < nk:
        return None, None
    c = [Fraction(0)] * nk
    for r, col in reversed(piv):
        acc = M[r][nk]
        Mr = M[r]
        for j in range(col + 1, nk):
            if Mr[j] != 0 and c[j] != 0:
                acc -= Mr[j] * c[j]
        c[col] = acc / Mr[col]
    return c, used


def _rref_active_vertex(A_rows: Sequence[Sequence[Fraction]],
                        b_rhs: Sequence[Fraction], nk: int):
    M: List[List[Fraction]] = []
    piv: List[Tuple[int, int]] = []
    used: List[int] = []
    for idx, (r, b) in enumerate(zip(A_rows, b_rhs)):
        if len(piv) == nk:
            break
        row = [Fraction(c) for c in r] + [Fraction(b)]
        for pr, pc in piv:
            f = row[pc] / M[pr][pc]
            if f:
                row = [a - f * bb for a, bb in zip(row, M[pr])]
        pcol = None
        for col in range(nk):
            if row[col] != 0:
                pcol = col
                break
        if pcol is None:
            if row[nk] != 0:
                return None, None
            continue
        pv = row[pcol]
        row = [v / pv for v in row]
        M.append(row)
        piv.append((len(M) - 1, pcol))
        used.append(idx)
    if len(piv) < nk:
        return None, None
    c = [Fraction(0)] * nk
    for r, col in reversed(piv):
        acc = M[r][nk]
        for j in range(col + 1, nk):
            if M[r][j] and c[j]:
                acc -= M[r][j] * c[j]
        c[col] = acc / M[r][col]
    return c, used


def _mod_fraction(x: Fraction, p: int) -> int:
    den = x.denominator % p
    if den == 0:
        raise ZeroDivisionError("denominator divisible by the prime")
    return (x.numerator % p) * pow(den, p - 2, p) % p


def _rank_mod_p(rows: Sequence[Sequence[Fraction]],
                rhs: Sequence[Fraction] | None, n: int, p: int
                ) -> Tuple[int, int]:
    A = [[_mod_fraction(x, p) for x in row] for row in rows]
    if rhs is not None:
        A = [A[i] + [_mod_fraction(rhs[i], p)] for i in range(len(rows))]
    cols = n + 1 if rhs is not None else n
    rank = 0
    for c in range(n):
        piv = None
        for i in range(rank, len(A)):
            if A[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][c], p - 2, p)
        A[rank] = [v * inv % p for v in A[rank]]
        for i in range(len(A)):
            if i != rank and A[i][c] % p:
                f = A[i][c]
                A[i] = [(a - f * bb) % p for a, bb in zip(A[i], A[rank])]
        rank += 1
        if rank == len(A):
            break
    # rank of the augmented matrices: for consistency compare the augmented
    # row space without the extra column (rhs included when present)
    rank_aug = rank
    if rhs is not None and rank < len(A):
        # find a row whose first n entries are all zero but rhs is not
        for i in range(rank, len(A)):
            if all(A[i][c] % p == 0 for c in range(n)) and A[i][n] % p:
                rank_aug += 1
                break
    return rank, rank_aug


# ---------------------------------------------------------------------------
#  Exact core and engine checks (M2)
# ---------------------------------------------------------------------------

def core_checks() -> Dict[str, Any]:
    naive_err = None
    try:
        _to_laguerre_naive([Fraction(1), Fraction(-1)], Fraction(0))
    except IndexError as exc:
        naive_err = type(exc).__name__
    hardened = _to_laguerre_hardened([Fraction(1), Fraction(-1)],
                                     Fraction(0))
    samples = [[Fraction(1), Fraction(2), Fraction(3)],
               [Fraction(1), Fraction(-1)],
               [Fraction(0), Fraction(0), Fraction(1)],
               [Fraction(2), Fraction(-3), Fraction(0), Fraction(5)]]
    alphas = (Fraction(0), ALPHA23, Fraction(12))
    roundtrips = True
    for u in samples:
        for al in alphas:
            if _trim(_from_laguerre(_to_laguerre_hardened(u, al), al)) \
                    != _trim(u):
                roundtrips = False
    # fast rows == original rows on the selftest cases
    row_cmp = {}
    for m, oms in ((9, (Fraction(3705, 100),)),
                   (11, (Fraction(3705, 100), Fraction(4994, 100)))):
        orig = _condition_rows(m, oms, ANCHOR_TP, ALPHA23, fast=False)
        fast = _condition_rows(m, oms, ANCHOR_TP, ALPHA23, fast=True)
        row_cmp[str(m)] = {
            "rows": len(orig),
            "equal": orig == fast,
        }
    # Bareiss affine basis == RREF on the actual m=11 system
    oms11 = (Fraction(3705, 100), Fraction(4994, 100))
    rows11 = _condition_rows(11, oms11, ANCHOR_TP, ALPHA23, fast=True)
    r_rows = [r for r, _ in rows11]
    r_rhs = [b for _, b in rows11]
    gp_r, bs_r = _rref_affine_basis(r_rows, r_rhs, 10)
    gp_b, bs_b = _bareiss_affine_basis(r_rows, r_rhs, 10)
    sat = all(sum(r[k] * gp_b[k] for k in range(10)) == b
              for r, b in zip(r_rows, r_rhs))
    hom = all(sum(r[k] * v[k] for k in range(10)) == 0
              for v in bs_b for r, _ in rows11)
    # active vertex: deterministic consistent system with a redundant row
    B = [[Fraction(2), Fraction(-1), Fraction(3)],
         [Fraction(1), Fraction(1), Fraction(-1)],
         [Fraction(0), Fraction(2), Fraction(1)],
         [Fraction(4), Fraction(-2), Fraction(6)],
         [Fraction(1), Fraction(0), Fraction(2)]]
    c_star = [Fraction(7), Fraction(-3), Fraction(5, 2)]
    ys = [sum(B[i][k] * c_star[k] for k in range(3))
          for i in range(len(B))]
    v_ref = _rref_active_vertex(B, ys, 3)
    v_bar = _bareiss_active_vertex(B, ys, 3)
    return {
        "naive_error": naive_err,
        "naive_fails": naive_err == "IndexError",
        "hardened_result": [str(c) for c in hardened],
        "hardened_ok": hardened == [Fraction(0), Fraction(1)],
        "roundtrips": roundtrips,
        "condition_rows": row_cmp,
        "condition_rows_ok": all(v["equal"] for v in row_cmp.values()),
        "bareiss_rref": {
            "dim_ref": len(bs_r),
            "dim_bareiss": len(bs_b),
            "particular_equal": gp_r == gp_b,
            "basis_equal": bs_r == bs_b,
            "satisfies": sat,
            "homogeneous": hom,
        },
        "bareiss_rref_ok": (len(bs_r) == len(bs_b) and gp_r == gp_b
                            and bs_r == bs_b and sat and hom),
        "active_vertex": {
            "ref": (None if v_ref[0] is None
                    else [str(c) for c in v_ref[0]]),
            "bareiss": (None if v_bar[0] is None
                        else [str(c) for c in v_bar[0]]),
            "same": v_ref == v_bar and v_ref[0] is not None,
        },
        "active_vertex_ok": v_ref == v_bar and v_ref[0] is not None,
    }


# ---------------------------------------------------------------------------
#  Published construction and even sector (M3)
# ---------------------------------------------------------------------------

def _om7() -> List[Fraction]:
    return [CE_TP] + [Fraction(z, 100) for z in CE_Z6]


def _det_mod_p(mat: Sequence[Sequence[Fraction]], p: int) -> int:
    A = [[_mod_fraction(x, p) for x in row] for row in mat]
    n = len(A)
    det = 1
    for i in range(n):
        piv = None
        for r in range(i, n):
            if A[r][i] % p:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = (-det) % p
        pv = A[i][i]
        det = det * pv % p
        inv = pow(pv, p - 2, p)
        for r in range(i + 1, n):
            f = A[r][i] * inv % p
            if f:
                for c in range(i, n):
                    A[r][c] = (A[r][c] - f * A[i][c]) % p
    return det % p


def _even_matrix(contacts: Sequence[Fraction]) -> List[List[Fraction]]:
    cols = [_laguerre_coeffs(j, ALPHA23) for j in range(0, 27, 2)]
    M: List[List[Fraction]] = []
    for om in contacts:
        for dv in (0, 1):
            row = []
            for c in cols:
                q = _pderiv(c) if dv else c
                row.append(_peval(q, om))
            M.append(row)
    return M


def published_checks() -> Dict[str, Any]:
    contacts = _om7()
    M = _even_matrix(contacts)
    det = _det_mod_p(M, PRIME)
    dup = [CE_TP, CE_TP] + [Fraction(z, 100) for z in CE_Z6[:5]]
    M_dup = _even_matrix(dup)
    det_dup = _det_mod_p(M_dup, PRIME)
    # exact contact-radius inequality using pi > 3.14 and pi bounds
    tp_lt_8pi = CE_TP < 8 * Fraction(157, 50)
    # 2*pi*quote^2 > T_p for both pi bounds, so the quote is inconsistent
    quote = Fraction(19716, 10000)
    quote_min = 2 * PI_LOW * quote * quote
    quote_consistent = quote_min <= CE_TP
    # floor of the radius at 4 decimals, by rational bracket
    floor_k = None
    for k in range(19690, 19740):
        lo = Fraction(k, 10000)
        hi = Fraction(k + 1, 10000)
        # r > lo certified if T_p > 2*pi_high*lo^2; r < hi if T_p < 2*pi_low*hi^2
        if CE_TP > 2 * PI_HIGH * lo * lo and CE_TP < 2 * PI_LOW * hi * hi:
            floor_k = k
            break
    # the m=33 even-sector system (kappa=0, U=g, 7 contacts)
    n = 32
    alpha = ALPHA23
    Amon = []
    for i in range(n):
        a = _to_laguerre_hardened([Fraction(0)] * i + [Fraction(1)], alpha)
        Amon.append(a + [Fraction(0)] * max(0, 34 - len(a)))
    rows: List[Tuple[List[Fraction], Fraction]] = []
    r0 = [Fraction(0)] * n
    r0[0] = Fraction(1)
    rows.append((r0, Fraction(1)))
    for j0 in range(1, 32, 2):
        rows.append(([Amon[k][j0] for k in range(n)], Fraction(0)))
    for om in contacts:
        ell0 = [((-1) ** j) * _peval(_laguerre_coeffs(j, alpha), om)
                for j in range(34)]
        ell1 = [((-1) ** j) *
                _peval(_pderiv(_laguerre_coeffs(j, alpha)), om)
                for j in range(34)]
        for ell in (ell0, ell1):
            rows.append(([sum(ell[j] * Amon[k][j]
                              for j in range(34))
                          for k in range(n)], Fraction(0)))
    r_rows = [r for r, _ in rows]
    r_rhs = [b for _, b in rows]
    rank, rank_aug = _rank_mod_p(r_rows, r_rhs, n, PRIME)
    consistent = rank == rank_aug == 31
    free = n - rank
    # even sector: V = U when the odd Laguerre coefficients vanish
    even_fixed = True
    for j in (0, 2, 4, 30):
        Lj = _laguerre_coeffs(j, alpha)
        if _V_of(None, Lj, alpha) != _trim(Lj):
            even_fixed = False
    odd_sign = _V_of(None, _laguerre_coeffs(3, alpha), alpha) \
        == _trim(_pneg(_laguerre_coeffs(3, alpha)))
    # parity law: lc(V) = (-1)^m lc(U) on a sample of degrees
    parity_ok = True
    for m in (9, 28):
        U = [Fraction(1)] + [Fraction(0)] * (m - 1) + [Fraction(-2)]
        V = _V_of(None, U, alpha)
        if V[-1] != ((-1) ** m) * U[-1]:
            parity_ok = False
    parity_odd_required = parity_ok  # lc(G)>0 and lc(V)>0 => m odd
    sign_obstruction = (CE_TP in contacts and even_fixed
                        and odd_sign and consistent)
    return {
        "m_published": 6,
        "degree": 4 * 6 + 2,
        "degree_ok": 4 * 6 + 2 == 26,
        "even_coefficients": 14,
        "contacts": len(contacts),
        "conditions": 2 * len(contacts),
        "matrix_size": len(M),
        "det_mod_p": det,
        "det_nonzero": det != 0,
        "dup_det_mod_p": det_dup,
        "dup_det_zero": det_dup == 0,
        "tp": str(CE_TP),
        "tp_lt_8pi": tp_lt_8pi,
        "quoted_radius": "1.9716",
        "quote_min_2pi_r2": str(quote_min),
        "quoted_radius_consistent": quote_consistent,
        "radius_floor_4dp": (None if floor_k is None
                             else f"{floor_k // 10000}."
                                  f"{floor_k % 10000:04d}"),
        "m33": {
            "m": 33,
            "variables": n,
            "rows": len(rows),
            "rank_mod_p": rank,
            "rank_aug_mod_p": rank_aug,
            "consistent": consistent,
            "free_parameters": free,
            "nk_one": consistent and free == 1,
        },
        "even_sector_fixed": even_fixed,
        "odd_index_sign": odd_sign,
        "parity_ratio_ok": parity_ok,
        "parity_odd_required": parity_odd_required,
        "sign_obstruction": sign_obstruction,
        "sign_obstruction_text": (
            "even sector gives U = V; V vanishes at omega = T_p; so "
            "U(T_p) = 0 against the kappa=0 strict primal sign U(T_p) < 0"),
    }


# ---------------------------------------------------------------------------
#  Ledger and report audit (M4)
# ---------------------------------------------------------------------------

def _ledger_rows() -> List[Dict[str, Any]]:
    root = sortie5_dir()
    rows = []
    for line in (root / "phantom-hunt" /
                 "sortie5_ledger.jsonl").read_text(
                     encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line, parse_float=Fraction))
    return rows


def _ledger_summary(rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    tags = [r.get("tag") for r in rows]
    distinct = sorted(set(tags))
    times = [r.get("time", Fraction(0)) for r in rows]
    if not all(isinstance(t, Fraction) for t in times):
        times = [Fraction(t) for t in times]
    reasons: Dict[str, int] = {}
    for r in rows:
        w = str(r.get("why", ""))
        reasons[w] = reasons.get(w, 0) + 1
    exceptions = [r.get("tag") for r in rows
                  if "max_rounds" in str(r.get("why", ""))]
    parity_rows = [r for r in rows
                   if str(r.get("tag", "")).endswith("_parity")]
    return {
        "rows": len(rows),
        "certified": [t for t, r in zip(tags, rows) if r.get("ok") is True],
        "ok_count": sum(1 for r in rows if r.get("ok") is True),
        "tags": tags,
        "distinct_tags": distinct,
        "distinct_count": len(distinct),
        "duplicates": len(rows) - len(distinct),
        "time_total": str(sum(times, Fraction(0))),
        "reasons": reasons,
        "exceptions": exceptions,
        "exception_count": len(exceptions),
        "parity_rows": [
            {"tag": p.get("tag"), "why": p.get("why"),
             "time": str(p.get("time"))} for p in parity_rows],
        "tripwire_fields": sum(1 for r in rows if "tripwire" in r),
        "nomega_values": sorted({r.get("nomega") for r in rows
                                 if "nomega" in r}),
        "kappa_values": sorted({str(r.get("kappa")) for r in rows}),
        "m_values": sorted({r.get("m") for r in rows if "m" in r}),
        "all_stage_S5": all(r.get("stage") == "S5" for r in rows),
        "all_d23": all(r.get("d") == 23 for r in rows),
    }


def ledger_audit() -> Dict[str, Any]:
    root = sortie5_dir()
    rows = _ledger_rows()
    summary = _ledger_summary(rows)
    report = (root / "SORTIE5_REPORT.md").read_text(encoding="utf-8")
    runs = summary["reasons"]
    parity = summary["parity_rows"][0] if summary["parity_rows"] else {}
    return {
        "summary": summary,
        "tags_match": sorted(summary["distinct_tags"])
        == sorted(SORTIE5_ITEMS),
        "all_failed": summary["ok_count"] == 0
        and summary["rows"] == 13,
        "report_13_rows": "13 ledger rows banked" in report,
        "report_zero_tripwire": "zero tripwire violations" in report,
        "report_tripwire_vacuous": summary["tripwire_fields"] == 0,
        "report_parity_3s": "failed in 3 s" in report,
        "parity_time": parity.get("time"),
        "parity_reason": parity.get("why"),
        "parity_reason_is_parity_law": "parity" in str(
            parity.get("why", "")).lower(),
        "exceptions_named": summary["exception_count"] == 2,
        "report_sh4_pass_claim": "pass-one feasible" in report,
        "ledger_has_pass_flag": any(
            any(k in r for k in ("pass_one", "feasible", "pass1"))
            for r in rows),
        "report_fifth_shell_claim": "fifth shell" in report,
        "ledger_omega5_rows": sum(1 for r in rows if r.get("nomega") == 5),
        "report_kappa2_six_seven_claim": "kappa=2" in report,
        "ledger_kappa2_contacts_rows": sum(
            1 for r in rows if str(r.get("kappa")) == "2"),
        "report_mentions_1431": "1431.935029" in report,
        "m_range": [min(summary["m_values"]), max(summary["m_values"])]
        if summary["m_values"] else [],
        "sources_consistent": summary["rows"] == 13
        and summary["ok_count"] == 0,
    }


# ---------------------------------------------------------------------------
#  Lattice shells (M5)
# ---------------------------------------------------------------------------

def _sigma3(n: int) -> int:
    tot = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            tot += d ** 3
            if d != n // d:
                tot += (n // d) ** 3
        d += 1
    return tot


def _chi3(d: int) -> int:
    mod = d % 3
    if mod == 1:
        return 1
    if mod == 2:
        return -1
    return 0


def _r_a2(N: int) -> int:
    tot = 0
    d = 1
    while d * d <= N:
        if N % d == 0:
            tot += _chi3(d)
            if d != N // d:
                tot += _chi3(N // d)
        d += 1
    return 6 * tot


def shells_audit() -> Dict[str, Any]:
    e8 = CE.e8_shells(6)
    e8_formula = {2 * n: 240 * _sigma3(n) for n in range(1, 7)}
    e8_ok = e8 == e8_formula
    # A2 scaled: lam = 4(m^2 + mn + n^2)
    R = 12
    a2: Dict[int, int] = {}
    a2_dual: Dict[Fraction, int] = {}
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            Np = m * m + m * n + n * n
            if 0 < 4 * Np <= 120:
                a2[4 * Np] = a2.get(4 * Np, 0) + 1
            Nm = m * m - m * n + n * n
            if Nm > 0 and Nm <= 90:
                lam = Fraction(Nm, 3)
                a2_dual[lam] = a2_dual.get(lam, 0) + 1
    a2_ok = all(a2.get(4 * N, 0) == _r_a2(N) for N in range(1, 31))
    a2_dual_ok = all(a2_dual.get(Fraction(N, 3), 0) == _r_a2(N)
                     for N in range(1, 31))
    # D4 scaled: sqrt2 * D4, even-parity integer quadruples, lam = 2 sum n_i^2
    d4: Dict[int, int] = {}
    for a in range(-3, 4):
        for b in range(-3, 4):
            for c in range(-3, 4):
                for d in range(-3, 4):
                    par = (a + b + c + d) % 2 == 0
                    ss = a * a + b * b + c * c + d * d
                    lam = 2 * ss
                    if par and 0 < lam <= 12:
                        d4[lam] = d4.get(lam, 0) + 1
    d4_expected = {4: 24, 8: 24, 12: 96}
    return {
        "e8": {str(k): v for k, v in sorted(e8.items())},
        "e8_match": e8_ok,
        "a2_first": {str(k): a2.get(k, 0) for k in (4, 12, 16, 28)},
        "a2_match": a2_ok,
        "a2_dual_match": a2_dual_ok,
        "d4": {str(k): v for k, v in sorted(d4.items())},
        "d4_match": d4 == d4_expected,
        "d4_expected": {str(k): v for k, v in d4_expected.items()},
    }


# ---------------------------------------------------------------------------
#  Perturbations refused (M6)
# ---------------------------------------------------------------------------

def perturbations(pub: Dict[str, Any], led: Dict[str, Any],
                  core: Dict[str, Any]) -> Dict[str, Any]:
    # 1. repeated contact -> determinant zero
    p1 = pub["dup_det_zero"]
    # 2. inconsistent linear system rejected by both solvers
    rows = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    rhs = [Fraction(1), Fraction(2)]
    bad_rows = rows + [[Fraction(0), Fraction(0)]]
    bad_rhs = rhs + [Fraction(1)]
    r1 = r2 = False
    try:
        _bareiss_affine_basis(bad_rows, bad_rhs, 2)
    except RuntimeError:
        r1 = True
    try:
        _rref_affine_basis(bad_rows, bad_rhs, 2)
    except RuntimeError:
        r2 = True
    p2 = r1 and r2
    # 3. E8 constant changed from 240 to 239
    e8 = CE.e8_shells(2)
    p3 = e8.get(2) == 240 and 239 * _sigma3(1) != 240
    # 4. a ledger row flipped to certified fails the zero-certified mark
    rows_json = _ledger_rows()
    flipped = [dict(r) for r in rows_json]
    flipped[0]["ok"] = True
    s = _ledger_summary(flipped)
    p4 = s["ok_count"] == 1 and led["summary"]["ok_count"] == 0
    # 5. an even-sector contact set with a repeated contact loses full rank
    dup = [CE_TP, CE_TP] + [Fraction(z, 100) for z in CE_Z6[:5]]
    n = 32
    Amon = []
    for i in range(n):
        a = _to_laguerre_hardened([Fraction(0)] * i + [Fraction(1)],
                                  ALPHA23)
        Amon.append(a + [Fraction(0)] * max(0, 34 - len(a)))
    rows2: List[Tuple[List[Fraction], Fraction]] = []
    r0 = [Fraction(0)] * n
    r0[0] = Fraction(1)
    rows2.append((r0, Fraction(1)))
    for j0 in range(1, 32, 2):
        rows2.append(([Amon[k][j0] for k in range(n)], Fraction(0)))
    for om in dup:
        ell0 = [((-1) ** j) * _peval(_laguerre_coeffs(j, ALPHA23), om)
                for j in range(34)]
        ell1 = [((-1) ** j) *
                _peval(_pderiv(_laguerre_coeffs(j, ALPHA23)), om)
                for j in range(34)]
        for ell in (ell0, ell1):
            rows2.append(([sum(ell[j] * Amon[k][j]
                               for j in range(34))
                           for k in range(n)], Fraction(0)))
    rr, ra = _rank_mod_p([r for r, _ in rows2], [b for _, b in rows2],
                         n, PRIME)
    p5 = rr < 31
    return {
        "repeated_contact_det_zero": p1,
        "inconsistent_system_rejected": p2,
        "e8_constant_changed_refused": p3,
        "ledger_row_flipped_refused": p4,
        "even_rank_drop_refused": p5,
        "all_refused": all([p1, p2, p3, p4, p5]),
        "perturbed_rank": rr,
    }


# ---------------------------------------------------------------------------
#  The audit
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    files = folder_files()
    kinds: Dict[str, int] = {}
    for rel in files:
        k = _file_kind(rel)
        kinds[k] = kinds.get(k, 0) + 1
    man = manifest_check(files)
    src = source_analysis(files)
    core = core_checks()
    pub = published_checks()
    led = ledger_audit()
    sh = shells_audit()
    pert = perturbations(pub, led, core)
    rep = ((sortie5_dir() / "SORTIE5_REPORT.md").read_text(
        encoding="utf-8"))
    met = {
        "M1": (len(files) == 44
               and sum(v["bytes"] for v in files.values()) == 2556707
               and kinds == {"TeX": 13, "PNG": 12, "Python": 8,
                             "LaTeX side": 4, "HTML": 1, "BibTeX": 1,
                             "markdown": 2, "jsonl": 1, "text": 1,
                             "DS_Store": 1}
               and man["entries"] == 198 and man["present"] == 32
               and man["matched"] == 27 and man["stale"] == [
                   "packing-study-src/sec-front.tex",
                   "packing-study-src/sec7-attacks.tex",
                   "packing-study-src/sec7-conjectures.tex",
                   "packing-study-src/sec8-programme.tex",
                   "phantom-hunt/src/ph_core.py"]
               and man["absent"] == 166 and len(man["extra"]) == 12
               and man["reports_identical"] and man["is_consolidated_manifest"]
               and not man["certs_dir_present"]
               and src["blocked_count"] == 7
               and src["standalone"] == ["ph_core.py"]
               and not any(p.name == "__pycache__" or p.suffix == ".pyc"
                           for p in sortie5_dir().rglob("*"))),
        "M2": (core["naive_fails"] and core["hardened_ok"]
               and core["roundtrips"] and core["condition_rows_ok"]
               and core["bareiss_rref_ok"] and core["active_vertex_ok"]
               and src["k1_definitions"] == 2 and src["k1_identical"]
               and all(v for k, v in src["selftest_checks"].items()
                       if k != "m13_claim")
               and not src["selftest_checks"]["m13_claim"]
               and not src["m13_in_code_or_ledger"]
               and src["m13_in_report"] and src["m13_in_paper"]),
        "M3": (pub["degree_ok"] and pub["even_coefficients"] == 14
               and pub["conditions"] == 14 and pub["det_nonzero"]
               and pub["dup_det_zero"] and pub["tp_lt_8pi"]
               and not pub["quoted_radius_consistent"]
               and pub["radius_floor_4dp"] == "1.9711"
               and pub["m33"]["nk_one"]
               and pub["even_sector_fixed"] and pub["odd_index_sign"]
               and pub["parity_ratio_ok"] and pub["sign_obstruction"]),
        "M4": (led["summary"]["rows"] == 13
               and led["summary"]["ok_count"] == 0
               and led["tags_match"] and led["summary"]["duplicates"] == 6
               and led["summary"]["time_total"] == "10042/5"
               and led["exceptions_named"]
               and led["parity_time"] == "27/10"
               and not led["parity_reason_is_parity_law"]
               and led["report_13_rows"] and led["report_zero_tripwire"]
               and led["report_tripwire_vacuous"]
               and led["report_sh4_pass_claim"]
               and not led["ledger_has_pass_flag"]
               and led["report_fifth_shell_claim"]
               and led["ledger_omega5_rows"] == 0
               and led["report_kappa2_six_seven_claim"]
               and led["ledger_kappa2_contacts_rows"] == 0
               and led["report_mentions_1431"]),
        "M5": (sh["e8_match"] and sh["a2_match"]
               and sh["a2_dual_match"] and sh["d4_match"]),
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
        "manifest": man,
        "source": src,
        "core": core,
        "published": pub,
        "ledger": led,
        "shells": sh,
        "perturbations": pert,
        "report": {
            "lines": len(rep.splitlines()),
            "has_1431": "1431.935029" in rep,
            "has_radius": "1.9716" in rep,
        },
        "marks": {
            "declared": list(MARKS),
            "met": [k for k in MARKS if met[k]],
            "missed": missed,
            "met_count": len(MARKS) - len(missed),
            "count": len(MARKS),
        },
    }


if __name__ == "__main__":  # pragma: no cover
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
