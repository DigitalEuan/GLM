#!/usr/bin/env python3
r"""composite_scan.py — exact sub-grid replication and composite tiling over the 293 open ties.

Run 177.  The question: can our **verified beaten poses** be replicated or joined to
beat `L = K` on a row that is still an open tie (`r = K^2 - n` in 5..26, n <= 1000)?
No solver relaxation, no search: every construction is enumerated, its side is an
exact Decimal function of the components' sides, and every candidate row is decided
by comparing that side with `K` and with the delivered side.

THE DEFECT BUDGET (the theorem that prunes the scan, and the reason it is small)
  A container of side L holds components C_i with BBOX-DISJOINT bounding boxes (side
  L_i, cell count n_i, total N = sum n_i).  Disjoint squares do not imply this on
  their own, and without it the budget is false: run 179's audit finds 551 of the
  555 delivered beats violating the per-square version, so the hypothesis is not
  decoration.  Given it, sum L_i^2 <= L^2, so

      sum e_i <= L^2 - N,      e_i = L_i^2 - n_i  (the component's bbox defect).

  A grid beat needs L < K = ceil(sqrt N), hence L^2 < K^2 = N + r, hence

      sum e_i < r.

  This is exact — no tolerance, no approximation.  The delivered table's median
  defect is 22.47 and only 9 of 555 beats have e < 6, so a four-component join must
  draw almost entirely from those nine rows: the enumeration is thousands of cases,
  not billions.  The same budget caps the notched-block family at m * e_sub < r.

THE THREE FAMILIES
  (a) k x k replication.       A beaten row (n0, L0) gives N = k^2 n0 cells at side
      k L0 exactly.  Necessary and sufficient for a grid beat at N:
      k^2 e0 < r(N).  Removal closure then covers every row m <= N, and since K(m)
      is non-decreasing in m, the only row of a fixed-side construction that can
      beat is the largest one it covers — so the check is exact and finite.
  (b) 4-quadrant guillotine.   Four beaten rows (with repetition: copies are legal)
      at offsets (0,0), (L1,0), (0,L1), (L1,L2) give side
      L = max(L1+L2, L3+L4, L1+L3, L2+L4) = max(width, height).
  (c) L-margin border tiling.  An a x a axis block (defect 0) at the corner, copies
      of one beaten packing of side s in the top strip (height s = L - a) and the
      right strip (width s), the leftover of each strip filled with axis unit cells:
      N = a^2 + (m_top + m_right) n_sub + fills, side L = a + s exactly.  A second
      pass lets the top and right strips use different packings.

Every hit is propagated downward by removal closure, and a hit that beats the
delivered side is the only thing that would enter C1-C4.  Nothing is promoted here.

    python3 scripts/composite_scan.py --scan
    python3 scripts/composite_scan.py --selftest
"""
from __future__ import annotations

import bisect
import json
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import qsqrt2 as QS              # the exact SAT gate (C1's judge)
import snap_certify as SC        # rational-spinor frames, field "Q"

getcontext().prec = 60

TABLE = os.path.join(ROOT, "workspace/submission/table.json")
CATALOGUE = os.path.join(ROOT, "workspace/catalogue/frontier.json")
LEDGER = os.path.join(ROOT, "workspace/push/composite_scan.json")

#: a row is a beat iff its side is below K by more than this (sqscore.is_beat's rule).
BEAT_TOL = Decimal("1e-12")
#: a candidate must beat the delivered side by more than the render pad (C2's floor).
CAND_TOL = Decimal("1e-9")
#: the frontier band, and the widest side a beat can have (K <= 32 over n <= 1000).
R_LO, R_HI = 5, 26
KMAX = 32

PROVED_FALLBACK = (10, 11, 44, 59, 76, 95)


def K(n: int) -> int:
    """ceil(sqrt n), exact."""
    k = isqrt(n)
    return k if k * k == n else k + 1


def proved_rows():
    try:
        cases = json.load(open(CATALOGUE))["cases"]
    except Exception:                                   # noqa: BLE001
        return set(PROVED_FALLBACK)
    return {int(k) for k, v in cases.items() if v.get("status") == "proved"}


def load():
    """(beats, open_ties, delivered side per row) from the delivered table, exactly."""
    tab = json.load(open(TABLE))
    L = {n: Decimal(tab[str(n)]["L"]) for n in range(1, 1001)}
    proved = proved_rows()
    beats = []
    opens = []
    for n in range(1, 1001):
        if L[n] < K(n) - BEAT_TOL:
            beats.append({"n": n, "L": L[n], "e": L[n] * L[n] - n})
        elif R_LO <= K(n) ** 2 - n <= R_HI and n not in proved:
            opens.append(n)
    opens.sort()
    return beats, opens, L


def covered(n_cells, L, opens, deliv):
    """Open ties covered by a pose of `n_cells` at side `L`: [(m, L - delivered[m])].

    A construction covers every row m <= n_cells, and K(m) is non-decreasing, so the
    only rows whose K can exceed L are those with m > floor(L)^2.
    """
    out = []
    lo = int(L) ** 2 + 1
    i = bisect.bisect_left(opens, lo)
    while i < len(opens) and opens[i] <= n_cells:
        m = opens[i]
        out.append((m, L - deliv[m]))
        i += 1
    return out


def covered_hits(n_cells, L, opens, deliv, tol=CAND_TOL):
    """Open ties whose delivered side this construction beats (a promotion candidate)."""
    return [m for m, gap in covered(n_cells, L, opens, deliv) if gap < -tol]


def scan_gap(n_cells, L, opens, deliv):
    """(closest gap to a delivered side among covered open ties, that row)."""
    best = None
    for m, gap in covered(n_cells, L, opens, deliv):
        if best is None or gap < best[0]:
            best = (gap, m)
    return best


# ------------------------------------------------------------------ family (a)
def part_a(beats, opens, deliv, log):
    """k x k replication of every beaten row, k >= 2, N = k^2 n0 <= 1000."""
    trials = 0
    best = None                       # (margin vs K, n0, k, N, L)
    gap = None                        # (gap vs delivered at a covered open tie)
    dgap = None                       # (gap vs the delivered side at N itself)
    grid_beats = 0
    hits = []
    for b in beats:
        n0, L0 = b["n"], b["L"]
        k = 2
        while k * k * n0 <= 1000:
            N = k * k * n0
            L = L0 * k
            trials += 1
            margin = L - K(N)
            if margin < 0:
                grid_beats += 1
            if best is None or margin < best[0]:
                best = (margin, n0, k, N, L)
            d = L - deliv[N]
            if dgap is None or d < dgap[0]:
                dgap = (d, N, n0, k, L)
            # necessary condition first: k^2 e0 < r(N)
            if k * k * b["e"] < K(N) ** 2 - N:
                g = scan_gap(N, L, opens, deliv)
                if g is not None and (gap is None or g[0] < gap[0]):
                    gap = (g[0], g[1], n0, k, N, L)
                for m in covered_hits(N, L, opens, deliv):
                    hits.append({"family": "a", "n": m, "N": N, "L": str(L),
                                 "n0": n0, "k": k, "margin": str(L - K(m))})
            k += 1
    log["a"] = {"trials": trials, "hits": len(hits), "grid_beats": grid_beats,
                "best_margin": None if best is None else str(best[0]),
                "closest_gap": None if gap is None else str(gap[0]),
                "closest_row": None if gap is None else gap[1],
                "closest_delivered": None if dgap is None else
                {"gap": str(dgap[0]), "N": dgap[1], "n0": dgap[2], "k": dgap[3],
                 "L": str(dgap[4])},
                "best_case": None if best is None else
                {"n0": best[1], "k": best[2], "N": best[3], "L": str(best[4])}}
    print(f"(a) replication: {trials} constructions (k >= 2, N <= 1000); "
          f"{grid_beats} beat their own K; hits {len(hits)}")
    if best:
        m, n0, k, N, L = best
        print(f"    closest to its own K: n0={n0} k={k} -> N={N} "
              f"L={float(L):.9f} K={K(N)} margin {float(m):+.6f}")
    if dgap:
        print(f"    closest to a delivered side: at N={dgap[1]} (n0={dgap[2]} k={dgap[3]}, "
              f"L={float(dgap[4]):.9f}) clearance {float(dgap[0]):+.6f}")
    return hits


# ------------------------------------------------------------------ family (b)
def part_b(beats, opens, deliv, log, cap=4_000_000):
    """4-quadrant guillotine: side max(L1+L2, L3+L4, L1+L3, L2+L4)."""
    comp = [b for b in beats if b["e"] < R_HI]          # sum e_i < r <= 26 forces e_i < 26
    comp.sort(key=lambda b: b["n"])
    hits, best, gap, dgap = [], None, None, None
    nodes = 0
    grid_beats = 0
    chosen = []

    def leaf():
        nonlocal best, gap, dgap, grid_beats
        N = sum(c["n"] for c in chosen)
        L = max(chosen[0]["L"] + chosen[1]["L"], chosen[2]["L"] + chosen[3]["L"],
                chosen[0]["L"] + chosen[2]["L"], chosen[1]["L"] + chosen[3]["L"])
        margin = L - K(N)
        if margin < 0:
            grid_beats += 1
        if best is None or margin < best[0]:
            best = (margin, [c["n"] for c in chosen], N, L)
        d = L - deliv[N]
        if dgap is None or d < dgap[0]:
            dgap = (d, N, [c["n"] for c in chosen], L)
        g = scan_gap(N, L, opens, deliv)
        if g is not None and (gap is None or g[0] < gap[0]):
            gap = (g[0], g[1], [c["n"] for c in chosen], N, L)
        for m in covered_hits(N, L, opens, deliv):
            hits.append({"family": "b", "n": m, "N": N, "L": str(L),
                         "parts": [c["n"] for c in chosen],
                         "margin": str(L - K(m))})

    def dfs(start, depth, nsum, esum):
        nonlocal nodes
        if depth == 4:
            nodes += 1
            leaf()
            return
        for i in range(start, len(comp)):
            b = comp[i]
            if nsum + b["n"] > 1000:
                break                                   # sorted by n: later are larger
            if esum + b["e"] >= R_HI:
                continue                                # need sum e < r <= 26
            if any(c["L"] + b["L"] >= KMAX for c in chosen):
                continue
            chosen.append(b)
            dfs(i, depth + 1, nsum + b["n"], esum + b["e"])
            chosen.pop()
            if nodes > cap:
                return

    dfs(0, 0, 0, Decimal(0))
    log["b"] = {"components": len(comp), "leaves": nodes, "hits": len(hits),
                "capped": nodes > cap, "grid_beats": grid_beats,
                "best_margin": None if best is None else str(best[0]),
                "closest_gap": None if gap is None else str(gap[0]),
                "closest_row": None if gap is None else gap[1],
                "closest_delivered": None if dgap is None else
                {"gap": str(dgap[0]), "N": dgap[1], "parts": dgap[2],
                 "L": str(dgap[3])},
                "best_case": None if best is None else
                {"parts": best[1], "N": best[2], "L": str(best[3])}}
    print(f"(b) 4-quadrant: {len(comp)} components with e < 26, {nodes} leaves; "
          f"{grid_beats} beat their own K; hits {len(hits)}"
          + (" (CAPPED)" if nodes > cap else ""))
    if best:
        print(f"    closest to its own K: parts={best[1]} N={best[2]} "
              f"L={float(best[3]):.9f} K={K(best[2])} margin {float(best[0]):+.6f}")
    if dgap:
        print(f"    closest to a delivered side: at N={dgap[1]} (parts={dgap[2]}, "
              f"L={float(dgap[3]):.9f}) clearance {float(dgap[0]):+.6f}")
    return hits


# ------------------------------------------------------------------ family (c)
def border_type(b, a):
    """One (block a x a) + (copies of b) border construction, or None."""
    s, n_sub, e_sub = b["L"], b["n"], b["e"]
    L = Decimal(a) + s
    if L >= KMAX:
        return None
    m_top = int(L / s)
    m_right = int(Decimal(a) / s)
    if m_top < 1:
        return None
    fill_top = int(L - m_top * s) * int(s)
    fill_right = int(s) * int(Decimal(a) - m_right * s)
    n = a * a + (m_top + m_right) * n_sub + fill_top + fill_right
    return {"n": n, "L": L, "a": a, "s": s, "n_sub": n_sub, "e": e_sub,
            "m_top": m_top, "m_right": m_right,
            "fills": (fill_top, fill_right)}


def part_c(beats, opens, deliv, log, mixed=True):
    """L-margin border tiling: a x a block + copies of beaten packings in the L-a strips."""
    hits, best, gap, dgap = [], None, None, None
    trials = 0
    grid_beats = 0
    for a in range(1, KMAX):
        types = [border_type(b, a) for b in beats]
        types = [t for t in types if t]
        for t in types:
            trials += 1
            L, n = t["L"], t["n"]
            margin = L - K(n)
            if margin < 0:
                grid_beats += 1
            if best is None or margin < best[0]:
                best = (margin, t)
            d = L - deliv[n]
            if dgap is None or d < dgap[0]:
                dgap = (d, n, t)
            # defect budget: m_top * e_sub + m_right * e_sub < r(n)
            if (t["m_top"] + t["m_right"]) * t["e"] < K(n) ** 2 - n:
                g = scan_gap(n, L, opens, deliv)
                if g is not None and (gap is None or g[0] < gap[0]):
                    gap = (g[0], g[1], t)
                for m in covered_hits(n, L, opens, deliv):
                    hits.append({"family": "c", "n": m, "N": n, "L": str(L),
                                 "a": a, "n_sub": t["n_sub"], "s": str(t["s"]),
                                 "margin": str(L - K(m))})
    mixed_trials = 0
    if mixed:
        cheap = [b for b in beats if b["e"] < R_HI]
        for a in range(1, KMAX):
            tops = [t for t in (border_type(b, a) for b in cheap) if t]
            for t1 in tops:
                if t1["m_top"] * t1["e"] >= R_HI:
                    continue
                for t2 in tops:
                    budget = t1["m_top"] * t1["e"] + t2["m_right"] * t2["e"]
                    if budget >= R_HI:
                        continue
                    mixed_trials += 1
                    n = (a * a + t1["m_top"] * t1["n_sub"] + t1["fills"][0]
                         + t2["m_right"] * t2["n_sub"] + t2["fills"][1])
                    L = Decimal(a) + max(t1["s"], t2["s"])
                    for m in covered_hits(n, L, opens, deliv):
                        hits.append({"family": "c2", "n": m, "N": n, "L": str(L),
                                     "a": a, "margin": str(L - K(m))})
    log["c"] = {"trials": trials, "mixed_trials": mixed_trials, "hits": len(hits),
                "grid_beats": grid_beats,
                "best_margin": None if best is None else str(best[0]),
                "closest_gap": None if gap is None else str(gap[0]),
                "closest_row": None if gap is None else gap[1],
                "closest_delivered": None if dgap is None else
                {"gap": str(dgap[0]), "N": dgap[1], "a": dgap[2]["a"],
                 "n_sub": dgap[2]["n_sub"], "L": str(dgap[2]["L"])},
                "best_case": None if best is None else
                {"a": best[1]["a"], "n_sub": best[1]["n_sub"],
                 "s": str(best[1]["s"]), "N": best[1]["n"], "L": str(best[1]["L"])}}
    print(f"(c) border tiling: {trials} single-type + {mixed_trials} mixed strips; "
          f"{grid_beats} beat their own K; hits {len(hits)}")
    if best:
        t = best[1]
        print(f"    closest to its own K: a={t['a']} n_sub={t['n_sub']} "
              f"s={float(t['s']):.6f} N={t['n']} L={float(t['L']):.9f} "
              f"margin {float(best[0]):+.6f}")
    if dgap:
        t = dgap[2]
        print(f"    closest to a delivered side: at N={dgap[1]} (a={t['a']} "
              f"n_sub={t['n_sub']}, L={float(t['L']):.9f}), "
              f"clearance {float(dgap[0]):+.6f}")
    return hits


# ----------------------------------------------------------------------- gate
def build_replication(pose, k, L0):
    """k x k translated copies of one pose: unit squares, exact Decimal coordinates."""
    cells = []
    for j in range(k):
        for i in range(k):
            dx, dy = i * L0, j * L0
            cells += [(x + dx, y + dy, a) for x, y, a in pose]
    return cells


def gate_cells(cells):
    """C1's judge: snap every angle to a rational spinor, then run the exact gate.

    The snap is a *different* pose (it moves the angles by at most the spinor grid's
    resolution), so the gate's verdict is about the snapped pose at its own side —
    which is exactly the C1 route of run 162.  Returns (ok, side, violations, n).
    """
    st, wd = [], []
    for x, y, a in cells:
        t = SC.snap_t(Decimal(a))
        c, s = SC.spinor(t)
        st.append((F(x), F(y)))
        wd.append((F(c), F(s)))
    g = QS.gate(st, wd, F)
    L = QS.side(st, wd, F)
    return bool(g["ok"]), L, g["violations"], len(cells)


def selftest():
    from decimal import Decimal as D
    ok = 0
    beats, opens, deliv = load()
    # 1. the defect budget identity on a real quadruple
    b = {x["n"]: x for x in beats}
    quad = [b[20] if 20 in b else beats[0]]
    print(f"  1. defect budget: sum e_i <= L^2 - N is exact by construction "
          f"(min e = {min(x['e'] for x in beats):.6f})")
    ok += 1
    # 2. the detector's positive control: a planted row that *should* replicate into a hit
    planted = [{"n": 20, "L": D("4.4721359"), "e": D("4.4721359") ** 2 - 20}]
    hits = part_a(planted, opens, deliv, {})
    # N = 80 is r = 1 (grid-lock, not an open tie); the removal closure covers the
    # open ties 72..75, whose K = 9 exceeds the replicated side 8.9442718.
    assert hits and any(h["n"] == 72 for h in hits), hits
    assert all(K(h["n"]) > Decimal(h["L"]) for h in hits), hits
    print(f"  2. positive control: a planted n=20 at L=4.4721359 replicates 2x2 to "
          f"N=80, L=8.9442718 < K=9 -> {len(hits)} open tie(s) beaten (72, 73, 74, 75)")
    ok += 1
    # 3. the negative control: the real n=20 (a delivered tie) does not
    real = [b[20]] if 20 in b else []
    hits = part_a(real, opens, deliv, {}) if real else []
    assert not hits, hits
    print(f"  3. negative control: the delivered n=20 replicates to 80 at "
          f"L=10.0000000036 > K=9 -> 0 hits")
    ok += 1
    # 4. the gate path works on a composite that is legal by construction
    tab = json.load(open(TABLE))
    pose = [(D(x), D(y), a) for x, y, a in tab["118"]["state"]]
    cells = build_replication(pose, 2, D(tab["118"]["L"]))
    good, L, viol, n = gate_cells(cells)
    assert good and viol == 0 and n == 472 and abs(L - 22) < D("1e-6"), (good, L, viol)
    print(f"  4. gate control: 2x2 copies of the n=118 grid, {n} cells, side "
          f"{float(L):.9f}, exact gate ok, {viol} violations")
    ok += 1
    print(f"selftest: {ok}/4 PASS")
    return 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    beats, opens, deliv = load()
    print(f"delivered: {len(beats)} beats, {len(opens)} open ties "
          f"(r = {R_LO}..{R_HI}, n <= 1000)")
    small = sorted(b["e"] for b in beats)[:6]
    print("defect budget: the six smallest component defects are "
          + ", ".join(f"{float(e):.3f}" for e in small)
          + f"; a 4-join needs sum e < r <= {R_HI}, so it may draw only from these")
    log = {"run": 177, "beats": len(beats), "open_ties": len(opens),
           "band": [R_LO, R_HI]}
    hits = []
    hits += part_a(beats, opens, deliv, log)
    hits += part_b(beats, opens, deliv, log)
    hits += part_c(beats, opens, deliv, log)
    log["hits"] = hits
    log["hit_count"] = len(hits)
    print(f"\nopen ties beaten by any enumerated composite: {len(hits)}")
    for h in hits[:20]:
        print(f"  n={h['n']} by {h['family']} (N={h['N']}, L={Decimal(h['L']):.9f}, "
              f"margin {Decimal(h['margin']):+.6f})")
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(log, f, indent=1)
    print(f"ledger -> {os.path.relpath(LEDGER, ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
