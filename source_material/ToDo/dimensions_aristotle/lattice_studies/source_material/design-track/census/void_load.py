#!/usr/bin/env python3
"""
void_load.py -- shared loader for the census extension (Task CP-*).

Executes the delivered DS-4 machinery slice (void_complex.py lines 1..1412,
i.e. everything through the 16 candidate-class definitions and the 23
derived extended diagrams) in a private namespace, then provides:

  a_census_fixed(X)        corrected closed-form census (b-pool coefficient
                           4 instead of 2; validated CP-A1 against direct
                           dots, 0/196560 mismatches)
  deep_verify_fixed(X, D)  delivered deep_verify logic on the corrected census
  nearest_assembly(X, D,a) full nearest-set assembly at scale D
  classify_center(X, D, t) clearance + parity law + rank + exact diagram
                           iso (+ optional target) + mark consistency
  direct_dot_census(X)     slow exact reference census

HARD CONSTRAINTS: no floats, no randomness, no numpy, no square roots.
"""

import io, os, time
from collections import defaultdict as _dd
from fractions import Fraction

# [path patch 2026-10-12, see reports/REORGANISATION-LOG.md] original: "/home/z/my-project/scripts/design-track"
BASE_DIR = os.environ.get("DT_BASE_DIR", os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
# original: "/home/z/my-project/download/design-track"
OUT_DIR = os.environ.get("DT_OUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "reproduction"))
# original: "/home/z/my-project/work/census23_scratch"
SCRATCH = os.environ.get("DT_SCRATCH", "/tmp/census23_scratch")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(SCRATCH, exist_ok=True)

SLICE_END = 1412

_T0 = time.time()
_src = io.open(BASE_DIR + "/void_complex.py", "r").read().splitlines(True)
G = {"__name__": "void_base_ns"}
exec(compile("".join(_src[:SLICE_END]), "void_base_slice", "exec"), G)
G["OUT"] = SCRATCH
LOAD_SECONDS = time.time() - _T0

dot = G["dot"]
a_vec = G["a_vec"]
b_vector = G["b_vector"]
c_vector = G["c_vector"]
c_vec_oct = G["c_vec_oct"]
CODE24 = G["CODE24"]
OCTADS = G["OCTADS"]
OCT_SUPP = G["OCT_SUPP"]
OCT_IDX = G["OCT_IDX"]
B_LIST = G["B_LIST"]
MIN_VECS = G["MIN_VECS"]
NIEMEIER = G["NIEMEIER"]
DIAGRAMS = G["DIAGRAMS"]
CANDIDATES = G["CANDIDATES"]
graph_iso_match = G["graph_iso_match"]
_exact_rank = G["_exact_rank"]
gens_a = G["gens_a"]


def a_census_fixed(X):
    """Corrected closed-form census: t = <X, v> for all 196,560 minimal
    vectors.  a-pool and c-pool formulas as delivered (re-derived, exact);
    b-pool corrected to s*(S + 4*X[i0] - 2*Xw[w]) -- the delivered
    coefficient 2 is valid only when X[i0] = 0."""
    X2 = dot(X, X)
    a = {}
    for v in gens_a:
        t = 0
        for i in range(24):
            if v[i]:
                t += X[i] * v[i]
        a[tuple(v)] = t
    for k, supp in enumerate(OCT_SUPP):
        xs = [X[c] for c in supp]
        x0, x1, x2, x3, x4, x5, x6, x7 = xs
        s0 = (x0 + x1 + x2 + x3 + x4 + x5 + x6 + x7)
        for pattern in range(256):
            if bin(pattern).count("1") % 2:
                continue
            s = s0
            if pattern & 1:
                s -= 2 * x0
            if pattern & 2:
                s -= 2 * x1
            if pattern & 4:
                s -= 2 * x2
            if pattern & 8:
                s -= 2 * x3
            if pattern & 16:
                s -= 2 * x4
            if pattern & 32:
                s -= 2 * x5
            if pattern & 64:
                s -= 2 * x6
            if pattern & 128:
                s -= 2 * x7
            a[tuple(c_vector(k, pattern))] = 2 * s
    S = sum(X)
    Xw = {}
    for w in CODE24:
        s = 0
        mm = w
        i = 0
        while mm:
            if mm & 1:
                s += X[i]
            mm >>= 1
            i += 1
        Xw[w] = s
    for (w, i0, sg) in B_LIST:
        a[tuple(b_vector(w, i0, sg))] = sg * (S + 4 * X[i0] - 2 * Xw[w])
    assert len(a) == 196560
    return a, X2


def direct_dot_census(X):
    t = {}
    for v in MIN_VECS:
        t[v] = dot(X, v)
    return t


def deep_verify_fixed(X, D):
    """delivered deep_verify logic on the corrected census."""
    a, X2 = a_census_fixed(X)
    D2 = D * D
    target = 16 * D2
    best = X2
    boundary = []
    if best == target:
        boundary.append((0,) * 24)
    for v, t in a.items():
        val = 32 * D2 - 2 * D * t + X2
        if val < best:
            best = val
    if best != target:
        return {"phi2_num": best, "phi2_den": D2, "is_deep": False,
                "boundary": [], "a": a, "X2": X2}
    for v, t in a.items():
        if 32 * D2 - 2 * D * t + X2 == target:
            boundary.append(v)
    T = 24 * D
    amax = max(a.values())
    high = [(v, t) for v, t in a.items() if t > T - amax]
    high.sort(key=lambda vt: -vt[1])
    worst = (-(1 << 60), None)
    for hi in range(len(high)):
        m, tm = high[hi]
        if tm + high[0][1] <= T:
            break
        for lo in range(len(high)):
            r, tr = high[lo]
            if tm + tr <= T:
                break
            if dot(m, r) == -8 and tm + tr > worst[0]:
                worst = (tm + tr, (m, r))
    return {"phi2_num": best, "phi2_den": D2, "is_deep": True,
            "boundary": boundary, "a": a, "X2": X2,
            "shell48_ok": worst[0] <= T, "worst48": worst[0], "T48": T}


def neg8_pairs_in_hyperplane(Xprobe, T):
    """all (m, r) pairs with <m,r> = -8 and a_m + a_r = T, where
    a_v = <Xprobe, v> (one census).  Returns the list of sums m+r
    (norm-48 vectors v with <v, Xprobe> = T), each with one witness."""
    a, _ = a_census_fixed(Xprobe)
    amax = max(a.values())
    high = [(v, t) for v, t in a.items() if t >= T - amax]
    by_t = _dd(list)
    for v, t in high:
        by_t[t].append(v)
    out = []
    seen = set()
    for tm, bucket in by_t.items():
        partners = by_t.get(T - tm, [])
        if not partners:
            continue
        for m in bucket:
            for r in partners:
                if tm == T - tm and r <= m:
                    continue
                if dot(m, r) == -8:
                    v48 = tuple(m[k] + r[k] for k in range(24))
                    if v48 not in seen:
                        seen.add(v48)
                        out.append(v48)
    return out, a


def nearest_assembly(X, D, a):
    """full nearest set of c = X/D at clearance 16 D^2 (uses a = census)."""
    pts = {(0,) * 24, tuple(X)}
    bset = set(v for v, t in a.items() if t == 16 * D)
    for v in bset:
        pts.add(v)
    T = 24 * D
    amax = max(a.values())
    high = [(v, t) for v, t in a.items() if t >= T - amax]
    n48 = 0
    by_t = _dd(list)
    for v, t in high:
        by_t[t].append(v)
    for tm, bucket in by_t.items():
        partners = by_t.get(T - tm, [])
        if not partners:
            continue
        for m in bucket:
            for r in partners:
                if tm == T - tm and r <= m:
                    continue
                if dot(m, r) == -8:
                    v48 = tuple(m[k] + r[k] for k in range(24))
                    if v48 not in pts:
                        pts.add(v48)
                        n48 += 1
    return sorted(pts), len(bset), n48


def classify_center(X, D, target_name=None):
    """clearance + parity law + rank + exact diagram iso + marks."""
    res = deep_verify_fixed(X, D)
    rec = {"X": list(X), "D": D,
           "phi2_num": res["phi2_num"], "phi2_den": res["phi2_den"],
           "is_deep": res["is_deep"]}
    if not res["is_deep"]:
        return rec
    a = res["a"]
    bset = set(v for v, t in a.items() if t == 16 * D)
    closed = all(tuple(X[k] - v[k] for k in range(24)) in bset for v in bset)
    rec["boundary_min"] = len(bset)
    rec["involution_closed"] = closed
    rec["boundary_even"] = (len(bset) % 2 == 0)
    pts, nb, n48 = nearest_assembly(X, D, a)
    rec["nearest_total"] = len(pts)
    rec["n48_extra"] = n48
    rec["nearest_even"] = (len(pts) % 2 == 0)
    rec["shell48_ok"] = res["shell48_ok"]
    cF = [Fraction(x, D) for x in X]
    rowsU = [[Fraction(lam[i]) - cF[i] for i in range(24)] for lam in pts]
    rankU = _exact_rank(rowsU)
    rec["nearest_rank"] = rankU
    rec["is_vertex"] = (rankU == 24)
    if not rec["is_vertex"]:
        return rec
    edges = []
    dbl = []
    gram_vals = {}
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            diff = [pts[i][k] - pts[j][k] for k in range(24)]
            d2 = dot(diff, diff)
            if pts[i] in bset and pts[j] in bset:
                ip = dot(pts[i], pts[j])
                gram_vals[ip] = gram_vals.get(ip, 0) + 1
            if d2 == 48:
                edges.append((i, j))
            elif d2 == 64:
                dbl.append((i, j))
    rec["edges"] = len(edges)
    rec["doubles"] = len(dbl)
    rec["gram_multiset"] = {str(k): v for k, v in sorted(gram_vals.items())}
    rec["doubles_law_ok"] = (len(dbl) == 1 + len(bset) // 2)
    match = None
    mapping = None
    for (name, comps, h) in NIEMEIER:
        if target_name is not None and name != target_name:
            continue
        dg = DIAGRAMS[name]
        if dg["n"] != n:
            continue
        ok, mp = graph_iso_match(edges, dbl, dg["edges"],
                                 dg.get("double_edges", []), n)
        if ok:
            match = name
            mapping = mp
            break
    rec["diagram_match"] = match
    if match:
        dg = DIAGRAMS[match]
        rec["components"] = dg["components"]
        node_comp = []
        for ci, comp in enumerate(dg["components"]):
            kind, k = comp
            node_comp += [ci] * (k + 1)
        inv = {v: kk for kk, v in mapping.items()}
        ok_marks = True
        comp_sums = {}
        for u in range(n):
            ci = node_comp[u]
            mv = dg["marks"][u]
            lam = pts[inv[u]]
            s = comp_sums.setdefault(ci, [0] * 24)
            for i in range(24):
                s[i] += mv * lam[i]
        for ci, s in comp_sums.items():
            wsum = sum(dg["marks"][u] for u in range(n)
                       if node_comp[u] == ci)
            for i in range(24):
                if Fraction(s[i], 1) != wsum * cF[i]:
                    ok_marks = False
        rec["marks_consistent"] = ok_marks
    else:
        rec["marks_consistent"] = None
    return rec
