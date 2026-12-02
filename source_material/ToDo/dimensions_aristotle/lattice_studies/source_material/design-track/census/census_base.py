#!/usr/bin/env python3
"""
census_base.py -- census extension, Part 0-2 (Task CP-1/CP-2).

Loads the delivered DS-4 machinery (void_complex.py, execution slice through
the candidate definitions) and then:

  Part A  CORRECTED CENSUS.  The delivered a_census b-pool formula is
          s*(S + 2*X[i0] - 2*Xw[w]); the exact inner product of X with
          b_vector(w,i0,s) (w_{i0}=1 for every B_LIST entry) is
          s*(S + 4*X[i0] - 2*Xw[w]).
          Derivation: <X,b> = 3s*X[i0] + sum_{i!=i0} s(1-2w_i)X_i
                            = s(3X[i0] + (S - X[i0]) - 2(Xw[w] - X[i0]))
                            = s(S + 4X[i0] - 2Xw[w]).
          We first PROVE the coefficient empirically (direct dots on a
          deterministic sample), then use the corrected closed form.

  Part B  PARITY LAW (new THM-grade certificates):
          For X in Lx with |X|^2 = 64 and B(X) = {v in Min : <X,v> = 32}:
          (P1) v -> X - v is a fixed-point-free involution of B(X)
               (|X-v|^2 = 64 - 64 + 32 = 32, <X, X-v> = 32)  => |B| even;
          (P2) the nearest set of c = X/2 is EXACTLY {0, X} u B(X):
               a norm-48 nearest point v (<v,X> = 48) would force
               u = 2v - X with |u|^2 = 64 and u = X + 2w, w in Lx,
               |w|^2 = 16 -- impossible, Lx norms are 8 x (4,6,8,...) = 32,48,64,...
               (norm-64 != X impossible by Cauchy-Schwarz equality);
          (P3) nearest_total = 2 + |B| is even; doubles = 1 + |B|/2.

  Part C  RE-AUDIT of the 16 delivered candidate classes with the corrected
          census: full deep path (boundary, shell-48, nearest assembly,
          rank, exact diagram iso against the 23 sourced extended diagrams,
          mark consistency).  Outputs corrected CSV/JSON; the delivered
          DS-4 artifacts are not modified.

HARD CONSTRAINTS: no floats, no randomness, no numpy, no square roots.
"""

import json, sys, time, csv, io, os
from fractions import Fraction

# [path patch 2026-10-12, see reports/REORGANISATION-LOG.md] original: "/home/z/my-project/scripts/design-track"
BASE_DIR = os.environ.get("DT_BASE_DIR", os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
# original: "/home/z/my-project/download/design-track"
OUT_DIR = os.environ.get("DT_OUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "reproduction"))
# original: "/home/z/my-project/work/census23_scratch"
SCRATCH = os.environ.get("DT_SCRATCH", "/tmp/census23_scratch")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(SCRATCH, exist_ok=True)

SLICE_END = 1412          # exec lines 1..1412 (through the candidate list)

t_start = time.time()
LOG = []
CHECKS = {"pass": 0, "fail": 0}
RES = {"audit": [], "parity": {}, "erratum": {}}


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


def check(cid, desc, pclass, ok, detail=""):
    ok = bool(ok)
    CHECKS["pass" if ok else "fail"] += 1
    line = "[%s] %s : %s" % ("PASS" if ok else "FAIL", cid, desc)
    if detail:
        line += "  -- " + detail
    log(line)
    RES.setdefault("checks", []).append(
        {"id": cid, "claim": desc, "class": pclass, "pass": ok})
    return ok


# ----------------------------------------------------------------------
# Part 0: load the delivered machinery (execution slice)
# ----------------------------------------------------------------------
log("=== Part 0: exec void_complex.py lines 1..%d ===" % SLICE_END)
src = io.open(BASE_DIR + "/void_complex.py", "r").read().splitlines(True)
G = {"__name__": "void_base_ns"}
exec(compile("".join(src[:SLICE_END]), "void_base_slice", "exec"), G)
G["OUT"] = SCRATCH          # redirect any later check-failure writes
log("base loaded at %.0fs; candidates: %d" % (time.time() - t_start,
                                              len(G["CANDIDATES"])))

dot = G["dot"]
a_vec = G["a_vec"]
b_vector = G["b_vector"]
c_vector = G["c_vector"]
c_vec_oct = G["c_vec_oct"]
CODE24 = G["CODE24"]
OCTADS = G["OCTADS"]
OCT_SUPP = G["OCT_SUPP"]
B_LIST = G["B_LIST"]
MIN_VECS = G["MIN_VECS"]
NIEMEIER = G["NIEMEIER"]
DIAGRAMS = G["DIAGRAMS"]
CANDIDATES = G["CANDIDATES"]
graph_iso_match = G["graph_iso_match"]
_exact_rank = G["_exact_rank"]
from collections import defaultdict as _dd

# ----------------------------------------------------------------------
# Part A: the corrected b-pool coefficient
# ----------------------------------------------------------------------
log("")
log("=== Part A: corrected b-pool inner-product coefficient ===")


def direct_dot_census(X):
    """t = <X, v> for ALL 196,560 minimal vectors by DIRECT dots
    (slow, exact; used only to certify the closed forms)."""
    t = {}
    for v in MIN_VECS:
        t[v] = dot(X, v)
    return t


def a_census_fixed(X):
    """Closed-form census with the CORRECTED b-pool coefficient
    s*(S + 4*X[i0] - 2*Xw[w]).  Returns (a, X2) exactly like the
    delivered a_census (a-pool and c-pool formulas unchanged -- those
    were re-derived and are exact)."""
    X2 = dot(X, X)
    a = {}
    # type-a: direct (1,104 vectors, sparse)
    for v in G["gens_a"]:
        t = 0
        for i in range(24):
            if v[i]:
                t += X[i] * v[i]
        a[tuple(v)] = t
    # type-c: t = 2*(sum_j s_j X_j), even-minus patterns only
    for k, supp in enumerate(OCT_SUPP):
        xs = [X[c] for c in supp]
        x0, x1, x2, x3, x4, x5, x6, x7 = xs
        s0 = x0 + x1 + x2 + x3 + x4 + x5 + x6 + x7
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
    # type-b: CORRECTED closed form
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


# certify the corrected coefficient: direct dots vs closed forms on a
# deterministic probe X (the AB candidate), b-pool only, full pool
_cname, (_m1, _m2) = CANDIDATES[2]          # "AB"
assert _cname == "AB"
_Xprobe = [_m1[i] + _m2[i] for i in range(24)]
_t0 = time.time()
_direct = direct_dot_census(_Xprobe)
_closed_old = G["a_census"](_Xprobe, 2)[0]
_closed_new, _X2p = a_census_fixed(_Xprobe)
_bad_old = sum(1 for v in MIN_VECS if _direct[v] != _closed_old[v])
_bad_new = sum(1 for v in MIN_VECS if _direct[v] != _closed_new[v])
check("CP-A1",
      "corrected census validated against direct dots on the AB probe X: "
      "delivered formula mismatches = %d/196560, corrected = %d/196560 "
      "(b-pool coefficient 2 -> 4)" % (_bad_old, _bad_new),
      "EXH", _bad_new == 0, "%.0fs" % (time.time() - _t0))
if _bad_new != 0:
    _ex = [v for v in MIN_VECS if _direct[v] != _closed_new[v]][:3]
    for v in _ex:
        log("   MISMATCH %s direct=%d closed=%d" %
            (v[:6], _direct[v], _closed_new[v]))
    # fall back: use direct census everywhere (slow but exact)
    check("CP-A1b", "corrected closed form still imperfect -> "
          "aborting closed-form path", "EXH", False)
    sys.exit(1)

RES["erratum"] = {
    "defect": "delivered a_census b-pool coefficient: s*(S + 2*X[i0] - "
              "2*Xw[w]); exact value s*(S + 4*X[i0] - 2*Xw[w]) since "
              "w_{i0}=1 for every B_LIST entry",
    "probe_class": "AB",
    "mismatched_vectors_delivered": _bad_old,
    "mismatched_vectors_corrected": _bad_new,
    "affects": "boundary sets of candidates with b-pool boundary vectors "
               "(AB, CBout classes); AA/CC0 boundaries are b-free",
}

# ----------------------------------------------------------------------
# Part B: corrected deep verification (clone of deep_verify with the
# corrected census), plus the parity-law certificates
# ----------------------------------------------------------------------
log("")
log("=== Part B: parity law + corrected deep verification ===")


def deep_verify_fixed(X, D):
    """delivered deep_verify with the corrected census; identical logic."""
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
    shell_ok = worst[0] <= T
    return {"phi2_num": best, "phi2_den": D2, "is_deep": True,
            "boundary": boundary, "a": a, "X2": X2,
            "shell48_ok": shell_ok, "worst48": worst[0], "T48": T}


def nearest_assembly(X, D, a):
    """full nearest set of c = X/D at clearance 16*D^2:
    {0, X} u {v in Min : a_v = 16 D} u {norm-48 shell: v = m+r,
    <m,r> = -8, a_m + a_r = 24 D}.  Returns sorted pts, n48 count."""
    D2 = D * D
    pts = {(0,) * 24, tuple(X)}
    bset = sorted(set(v for v, t in a.items() if t == 16 * D))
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
    """full classification of the center c = X/D: clearance, parity law,
    nearest set, rank, diagram iso (+ target check), marks."""
    res = deep_verify_fixed(X, D)
    rec = {"X": list(X), "D": D,
           "phi2_num": res["phi2_num"], "phi2_den": res["phi2_den"],
           "is_deep": res["is_deep"]}
    if not res["is_deep"]:
        return rec
    a = res["a"]
    # P1: involution closure on the minimal boundary
    bset = set(v for v, t in a.items() if t == 16 * D)
    closed = all(tuple(X[k] - v[k] for k in range(24)) in bset for v in bset)
    no_fixed = all(v != tuple(X[k] - v[k] for k in range(24)) for v in bset)
    rec["boundary_min"] = len(bset)
    rec["involution_closed"] = closed
    rec["involution_fixed_free"] = no_fixed
    rec["boundary_even"] = (len(bset) % 2 == 0)
    # P2/P3: nearest assembly
    pts, nb, n48 = nearest_assembly(X, D, a)
    rec["nearest_total"] = len(pts)
    rec["n48_extra"] = n48
    rec["nearest_even"] = (len(pts) % 2 == 0)
    # shell
    rec["shell48_ok"] = res["shell48_ok"]
    # rank
    cF = [Fraction(x, D) for x in X]
    rowsU = [[Fraction(lam[i]) - cF[i] for i in range(24)] for lam in pts]
    rankU = _exact_rank(rowsU)
    rec["nearest_rank"] = rankU
    rec["is_vertex"] = (rankU == 24)
    if not rec["is_vertex"]:
        return rec
    # diagram
    edges = []
    dbl = []
    gram_vals = {}
    minset = set(v for v, t in a.items() if t == 16 * D)
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            diff = [pts[i][k] - pts[j][k] for k in range(24)]
            d2 = dot(diff, diff)
            if pts[i] in minset and pts[j] in minset:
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
    # iso against all 23 sourced diagrams (or the target only)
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


# P-law check on the probe: the corrected AB record must satisfy parity
_t0 = time.time()
_recAB = classify_center(_Xprobe, 2)
check("CP-B1",
      "AB (corrected): |B|=%d even=%s, involution closed=%s, nearest=%d "
      "even=%s, doubles=%d (law 1+|B|/2=%s), rank=%s, match=%s, marks=%s"
      % (_recAB.get("boundary_min", -1), _recAB.get("boundary_even"),
         _recAB.get("involution_closed"), _recAB.get("nearest_total", -1),
         _recAB.get("nearest_even"), _recAB.get("doubles", -1),
         _recAB.get("doubles_law_ok"), _recAB.get("nearest_rank"),
         _recAB.get("diagram_match"), _recAB.get("marks_consistent")),
      "CERT", _recAB.get("boundary_even") and _recAB.get("involution_closed")
      and _recAB.get("nearest_even") and _recAB.get("doubles_law_ok"),
      "%.0fs" % (time.time() - _t0))
RES["audit"].append(_recAB)

# ----------------------------------------------------------------------
# Part C: re-audit of all 16 delivered candidate classes
# ----------------------------------------------------------------------
log("")
log("=== Part C: re-audit of the 16 delivered candidate classes ===")
_csv_rows = []
for (cname, (m1, m2)) in CANDIDATES:
    X = [m1[i] + m2[i] for i in range(24)]
    t0 = time.time()
    rec = classify_center(X, 2)
    rec["class"] = cname
    RES["audit"].append(rec)
    _csv_rows.append([cname, rec["phi2_num"], rec["phi2_den"],
                      rec["is_deep"], rec.get("boundary_min", ""),
                      rec.get("nearest_total", ""), rec.get("n48_extra", ""),
                      rec.get("nearest_rank", ""), rec.get("is_vertex", ""),
                      rec.get("edges", ""), rec.get("doubles", ""),
                      rec.get("diagram_match", ""),
                      rec.get("marks_consistent", ""),
                      "%.1f" % (time.time() - t0)])
    log("  %-8s deep=%s |B|=%s nearest=%s rank=%s vertex=%s match=%s "
        "marks=%s (%.1fs)" % (cname, rec["is_deep"],
                              rec.get("boundary_min", "-"),
                              rec.get("nearest_total", "-"),
                              rec.get("nearest_rank", "-"),
                              rec.get("is_vertex", "-"),
                              rec.get("diagram_match", "-"),
                              rec.get("marks_consistent", "-"),
                              time.time() - t0))

# erratum table vs the delivered CSV
delivered = {}
with io.open(BASE_DIR + "/void_hole_candidates.csv") as f:  # path patch: input lives in design-track/
    for row in csv.DictReader(f):
        delivered[row["class"]] = row
_err = []
for r in _csv_rows:
    d = delivered.get(r[0])
    if not d:
        continue
    diff = []
    if str(d["boundary_min"]) != str(r[4]):
        diff.append("boundary %s->%s" % (d["boundary_min"], r[4]))
    if str(d["nearest_total"]) != str(r[5]):
        diff.append("nearest %s->%s" % (d["nearest_total"], r[5]))
    if str(d["diagram_match"]) != str(r[11]):
        diff.append("match %s->%s" % (d["diagram_match"], r[11]))
    if diff:
        _err.append({"class": r[0], "changes": diff})
RES["erratum"]["per_class"] = _err
log("erratum vs delivered CSV: %d classes changed" % len(_err))
for e in _err:
    log("   %s: %s" % (e["class"], "; ".join(e["changes"])))

# overall audit verdict
_verts = [r for r in _csv_rows if r[8] is True]
_matched = [r for r in _verts if r[11]]
check("CP-C1",
      "re-audit of %d classes: %d rank-24 vertices, %d diagram-matched "
      "(corrected census)" % (len(_csv_rows), len(_verts), len(_matched)),
      "EXH", len(_verts) > 0)

# ----------------------------------------------------------------------
# outputs
# ----------------------------------------------------------------------
with io.open(OUT_DIR + "/census23_candidates.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["class", "phi2_num", "phi2_den", "is_deep", "boundary_min",
                "nearest_total", "n48_extra", "nearest_rank", "is_vertex",
                "edges", "doubles", "diagram_match", "marks_consistent",
                "time_s"])
    for row in _csv_rows:
        w.writerow(row)
RES["runtime_s"] = time.time() - t_start
with io.open(OUT_DIR + "/census23_audit.json", "w") as f:
    json.dump(RES, f, indent=1, default=str)
with io.open(OUT_DIR + "/census23_log.txt", "w") as f:
    f.write("\n".join(LOG) + "\n")
log("")
log("census_base done at %.0fs: %d/%d checks PASS"
    % (time.time() - t_start, CHECKS["pass"],
       CHECKS["pass"] + CHECKS["fail"]))
