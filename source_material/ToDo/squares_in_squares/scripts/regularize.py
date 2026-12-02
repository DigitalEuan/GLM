#!/usr/bin/env python3
r"""regularize.py — order item 2: turn a float near-miss into an exact certificate, or refuse with a number.

WHY THIS EXISTS.  A solver proposes floats; the table accepts only exact certificates.  Between the two
sat `snap_certify` stage 2, which snaps to rational spinors and repairs *at a fixed box* with a clamped
Gauss-Seidel sweep — ~9 s per iteration at n = 127, and the clamp stalls exactly where a near-miss lives,
because the pose is already touching the walls.

THE INSTRUMENT.  Snap, then separate — with no box at all:

    snap      every orientation to an exact rational spinor (continued fraction, t = sin/(1+cos)),
              every centre to the exact rational value it was proposed as;
    separate  repeatedly take the DEEPEST overlapping pair, move its two squares apart along the pair's
              own best separating axis by exactly half the penetration each, in Q, with no clamp;
              stop when the float-free gate finds no overlapping pair;
    measure   the exact bounding-box side of the resulting pose, translate it to the origin (a rigid
              translation changes no gap), and emit a `verify_certificates` document, re-verified.

The output is not a tolerance.  The pose is legal in exact arithmetic, the side is a rational, and the
certificate is checked by the same float-free verifier the delivery path uses.  So the instrument's
"loss" is exactly zero — it cannot report a pose that is 1e-10 illegal, because the gate would refuse it.

WHAT IT REPORTS.  `legal_at_target`: whether the proved side is at or below the side asked for, with the
exact inflation or the exact distance (`min_side`) when it is not.  A refusal with a number is the useful
answer: it says how far a proposal is from counting, which a float energy never did.

THE ACCEPTANCE TEST (doc 119 §10), run by `--accept` before the module reports anything else:
  1. the undisturbed delivered pose certifies at its own side, with inflation EXACTLY zero;
  2. a planted pose, kicked 1e-3 in its positions, is illegal before and certifiable after, and its
     proved side exceeds the original by no more than the kick itself (4e-3);
  3. a box 1e-2 tighter than the target is refused — certified, but `legal_at_target` false;
  4. no record reports `certified` unless `verify_certificates` accepted its certificate (in code).

STATUS, 2 December 2026 — THE GATE FAILS, and the module therefore reports nothing (criterion 1 only):
  * n = 127, 132: the undisturbed pose certifies at its own side with inflation exactly 0 (PASS);
  * the planted kick is NOT certified: 200 exact worst-pair steps reach a pose still overlapping, at a
    side L0 + 2.0e-3 — the loop expands and never lands;
  * the tight-box control therefore has no certificate to compare and also fails.

  WHY, and this is the finding: the separation only ever PUSHES pairs apart.  A legal pose does exist
  at L0 + 1e-3 — the original arrangement — but reaching it needs cells to move TOWARDS each other as
  well, i.e. a two-sided least-squares projection onto the contact set (minimise |delta|^2 subject to
  every gap >= 0), not a one-way separation.  On an exactly-tight pose (all 127 cells in contact) the
  one-way move has no slack to work in and its overshoot generates a new worst pair every step.

  So the next attempt is a QP projection, not another tweak here: SLSQP or a projected-gradient step on
  the exact gaps, with the same gate and certificate as the decoder.  Nothing in this file may be quoted
  as a working regularizer until `--accept` prints PASS.

MEASURED AND ABANDONED (kept so the next reader does not repeat them):
  * the fixed-angle LP at the target (`declp.solve`) refuses every side of a kicked pose — it declares
    each pair on its tightest axis, which for an overlap is the wrong axis; overriding to the loosest
    axis also refused, so neither declaration is a repair;
  * a vectorised damped Jacobi (branch-free) stalls at 7e-7 of penetration — it has no mechanism to
    break the contact chain that the exact worst-pair order does;
  * the clamped exact closure of `snap_certify` stalls at an exactly-tight optimum for the same reason.

USAGE
    python3 scripts/regularize.py --accept [n ...]      # the §10 gate; exit 1 on failure
    python3 scripts/regularize.py --json proposal.json  # {n, L, cells: [[x, y, theta], ...]}
"""
from __future__ import annotations

import json
import math
import os
import sys
from decimal import Decimal, localcontext
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402

import declp  # noqa: E402
import snap_certify as SC  # noqa: E402

Q = F
EXACT = 10 ** 30          # centres are kept as proposed, not rounded to a grid


# ------------------------------------------------------------------- inputs ---
def read_delivered(path=None):
    """`{n: [(x, y, angle)]}` as exact Fractions, straight from the CSV text (radians)."""
    path = path or os.path.join(ROOT, "workspace/submission/submission.csv")
    per = {}
    with open(path) as f:
        names = [h.strip() for h in f.readline().split(",")]
        ix = {h: i for i, h in enumerate(names)}
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) < len(names):
                continue
            per.setdefault(int(p[ix["n"]]), []).append(
                (F(p[ix["x"]]), F(p[ix["y"]]), F(p[ix["angle"]])))
    return per


def _dec(q) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = 60
        return Decimal(q.numerator) / Decimal(q.denominator)


def proposal_of(cells):
    """Exact or float cells -> the `{"cells": [{"x","y","a"}]}` shape `snap_certify` reads."""
    return {"cells": [{"x": str(_dec(Q(x))), "y": str(_dec(Q(y))), "a": str(_dec(Q(a)))}
                      for x, y, a in cells]}


def snap(cells, qmax=None, dens=None):
    """Snap a pose to rational spinors and rational centres.  -> (cells, words), both in Q."""
    return SC.snap_pose(proposal_of(cells),
                        qmax=SC.QMAX if qmax is None else qmax,
                        dens=EXACT if dens is None else dens)


def gate(cells, words):
    return SC.QS.gate(cells, words, Q)


def half(c, s):
    return (abs(c) + abs(s)) / Q(2)


def extent(cells, words):
    """The exact bounding-box side.  (`QS.side` measures from the origin and is not this.)"""
    h = [half(c, s) for c, s in words]
    x0 = min(x - hi for (x, y), hi in zip(cells, h))
    x1 = max(x + hi for (x, y), hi in zip(cells, h))
    y0 = min(y - hi for (x, y), hi in zip(cells, h))
    y1 = max(y + hi for (x, y), hi in zip(cells, h))
    return max(x1 - x0, y1 - y0)


def rebase(cells, words):
    """Translate so the bounding box starts at the origin: a rigid move, so no gap changes."""
    h = [half(c, s) for c, s in words]
    x0 = min(x - hi for (x, y), hi in zip(cells, h))
    y0 = min(y - hi for (x, y), hi in zip(cells, h))
    return [(x - x0, y - y0) for x, y in cells]


# ------------------------------------------------------------------ the core ---
def qp_project(cells, th, weights=(1e2, 1e4, 1e6), iters=300):
    """Two-sided least-squares projection onto the contact set.

    Minimise  ||x - x0||^2 + w * sum(max(0, -gap)^2)  over the centres, anchored at the pose it was
    handed, by L-BFGS with an analytic gradient and w continued upward.  Unlike a one-way separation this
    may PULL cells together as well as push them apart, which is exactly what recovering a tight pose
    needs: the anchor makes the nearest legal arrangement a minimum rather than a direction it cannot
    move in.  Floats only — it proposes centres; the exact gate decides.
    """
    from scipy.optimize import minimize

    n = len(cells)
    x0 = np.array([[float(p[0]), float(p[1])] for p in cells]).ravel()
    c, s = np.cos(np.asarray(th, dtype=float)), np.sin(np.asarray(th, dtype=float))
    lo, hi = np.triu_indices(n, 1)
    ux = np.stack([c[lo], -s[lo], c[hi], -s[hi]])
    uy = np.stack([s[lo], c[lo], s[hi], c[hi]])
    hs = (0.5 * (np.abs(ux * c[lo] + uy * s[lo]) + np.abs(ux * -s[lo] + uy * c[lo]))
          + 0.5 * (np.abs(ux * c[hi] + uy * s[hi]) + np.abs(ux * -s[hi] + uy * c[hi])))
    col = np.arange(len(lo))

    def fg(v, w):
        x = v.reshape(n, 2)
        dx = x[hi, 0] - x[lo, 0]
        dy = x[hi, 1] - x[lo, 1]
        t = dx * ux + dy * uy
        gap = np.abs(t) - hs
        k = np.argmax(gap, axis=0)
        best = gap[k, col]
        viol = best < 0
        f = float(np.sum((v - x0) ** 2) + w * np.sum(best[viol] ** 2))
        g = 2.0 * (v - x0)
        if viol.any():
            d = 2.0 * w * best[viol]                 # d(penalty)/d(gap), gap negative
            qx = ux[k, col][viol]
            qy = uy[k, col][viol]
            sg = np.sign(t[k, col][viol])
            gx, gy = np.zeros(n), np.zeros(n)
            np.add.at(gx, lo[viol], -sg * d * qx)
            np.add.at(gy, lo[viol], -sg * d * qy)
            np.add.at(gx, hi[viol], sg * d * qx)
            np.add.at(gy, hi[viol], sg * d * qy)
            g[0::2] += gx
            g[1::2] += gy
        return f, g

    v = x0.copy()
    for w in weights:
        v = minimize(fg, v, args=(w,), jac=True, method="L-BFGS-B",
                     options={"maxiter": iters, "maxfun": iters * 2,
                              "ftol": 1e-18, "gtol": 1e-14}).x
    x = v.reshape(n, 2)
    return [(float(x[i, 0]), float(x[i, 1])) for i in range(n)]

GRID = 10 ** 12           # centres are re-snapped after every move: un-rounded, the rational
                          # displacements grow to astronomical denominators within ~50 steps and
                          # each worst-pair scan then takes seconds (measured, not feared).


def two_sided(cells, words, L_target, pad=1e-10):
    """QP to feasibility, then retract into the target box with the fixed-angle LP.

    The QP (anchor + overlap penalty) is the two-sided part: it can pull cells together.  It settles at
    a legal pose of whatever side the penalty needs, so the LP then retracts the box — and the LP is
    trustworthy here precisely because the pose handed to it is (nearly) legal, so its argmin-gap
    declaration is the binding axis rather than the wrong one.  `pad` leaves the clearance the exact snap
    needs; it costs 1e-10 of side, which is inside §10's 1e-9 budget.
    """
    th = [math.atan2(float(s), float(c)) for c, s in words]
    q = qp_project(cells, th)
    xy = np.array([[a, b] for a, b in q])
    thv = np.array(th)
    for extra in (Q(1, 10 ** 9), Q(1, 10 ** 6)):
        sol = declp.solve(xy, thv, float(Q(L_target) + extra), free=None, pad=pad)
        if sol is not None:
            return [(float(a), float(b)) for a, b in sol], True
    return q, False


def separate(cells, words, L_target, steps=60):
    """Two-sided projection, then exact steps for the snap residual.  -> (cells, ok, steps)."""
    proj, retracted = two_sided(cells, words, L_target)
    cells = [(Q(Decimal(repr(float(x)))), Q(Decimal(repr(float(y))))) for x, y in proj]
    margin = Q(1, 10 ** 11)
    for k in range(steps):
        w = SC.worst_pair(cells, words)
        if w is None:
            return cells, True, k
        pen, i, j, (qx, qy), _owner = w
        d = (pen + margin) / Q(2)
        xi, yi = cells[i]
        xj, yj = cells[j]
        t = (xj - xi) * qx + (yj - yi) * qy
        sgn = Q(1) if t >= 0 else Q(-1)
        for idx, sg in ((i, Q(-1)), (j, Q(1))):
            x0, y0 = cells[idx]
            cells[idx] = (SC.snap_pos(Decimal(str(_dec(x0 + sg * sgn * d * qx))), GRID),
                          SC.snap_pos(Decimal(str(_dec(y0 + sg * sgn * d * qy))), GRID))
    return cells, SC.worst_pair(cells, words) is None, steps


def certify(n, cells, words, L_target, steps=120):
    """Separate, measure, translate, gate, certificate.  `certified` only if the verifier accepts."""
    L_target = Q(L_target)
    # A pose that is already legal at the target must not be touched: inflation exactly zero.
    g0 = gate(cells, words)
    if g0["ok"] and extent(cells, words) <= L_target:
        L2 = extent(cells, words)
        cert = SC.certificate(cells, words, n, L2)
        try:
            summ = SC.VC.verify_certificate(cert)
        except SC.VC.Failure:
            summ = {"ok": False}
        if summ["ok"]:
            return {"n": n, "ok": True, "certified": True, "L_target": str(L_target),
                    "L": str(L2), "inflation": str(_dec(L2 - L_target)),
                    "legal_at_target": True, "min_side": str(L2), "steps": 0,
                    "certificate": cert,
                    "contact_slack": str(g0["clearance"]) if g0.get("clearance") is not None else None}
    cc, ok, k = separate(cells, words, L_target, steps)
    if not ok:
        return {"n": n, "ok": False, "certified": False, "stage": "no-certificate",
                "L_target": str(L_target), "why": "separation did not converge", "steps": k}
    L2 = extent(cc, words)
    cc = rebase(cc, words)
    g = gate(cc, words)
    cert = SC.certificate(cc, words, n, L2)
    try:
        summ = SC.VC.verify_certificate(cert)
    except SC.VC.Failure:
        summ = {"ok": False}
    good = bool(g["ok"] and summ["ok"])
    rec = {"n": n, "ok": good, "certified": good, "L_target": str(L_target), "L": str(L2),
           "inflation": str(_dec(L2 - L_target)), "legal_at_target": L2 <= L_target,
           "min_side": str(L2), "steps": k, "certificate": cert,
           "contact_slack": str(g["clearance"]) if g.get("clearance") is not None else None}
    if not good:
        rec["why"] = "gate or certificate refused"
    return rec


def regularize(n, cells, L_target, steps=120):
    """The instrument: an exact certificate at the target, or the proved side the pose actually needs."""
    base, words = snap(cells)
    base = rebase(base, words)
    rec = certify(n, base, words, L_target, steps)
    rec["L_snapped"] = str(extent(base, words))
    rec["stage"] = "certified"
    return rec


# --------------------------------------------------------------- acceptance ---
def plant(cells, amp=Q(1, 1000)):
    """Push a known packing off legality in its POSITIONS (angles untouched), deterministically."""
    return [(Q(x) + amp * F(math.sin(1.7 * i + 0.3)),
             Q(y) + amp * F(math.cos(2.3 * i + 1.1)), a)
            for i, (x, y, a) in enumerate(cells)]


def accept() -> int:
    """Doc 119 §10: exact at the target, cost no more than the kick, and a refused tight box."""
    deliv = read_delivered()
    want = [int(a) for a in sys.argv[1:] if a.isdigit()] or [127, 132, 269]
    ok = True
    for n in want:
        base, bw = snap(deliv[n])
        base = rebase(base, bw)
        L0 = extent(base, bw)

        # 1. undisturbed: certified at its own side, inflation exactly zero
        r0 = regularize(n, deliv[n], L0)
        intact = bool(r0.get("certified")) and Q(r0["L"]) == L0 and r0["inflation"] == "0"

        # 2. planted kick: illegal before, certified after, cost <= the kick
        knocked = plant(deliv[n])
        kc, kw = snap(knocked)
        kc = rebase(kc, kw)
        broken = not gate(kc, kw)["ok"]
        r = regularize(n, knocked, L0)
        cost = Q(r["L"]) - L0 if r.get("certified") else None
        kick_ok = (r.get("certified") is True and broken and cost is not None
                   and Q(0) <= cost <= Q(4, 1000))

        # 3. a box 1e-2 tighter must be refused, though the pose itself still certifies
        tight = regularize(n, knocked, L0 - Q(1, 100))
        refused = bool(tight.get("certified")) and tight.get("legal_at_target") is False

        good = intact and kick_ok and refused
        ok &= good
        print(f"n={n:<4} L0={float(L0):.9f} intact={intact} broken={broken} "
              f"kick_cost={float(cost) if cost is not None else 'n/a'} "
              f"certified={r.get('certified')} tight_refused={refused} steps={r.get('steps')}  "
              f"{'PASS' if good else 'FAIL'}")
    print(f"\nacceptance: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


# --------------------------------------------------------------------- main ---
def _from_json(path):
    d = json.load(open(path))
    n = int(d["n"])
    L = Q(Decimal(str(d["L"])))
    cells = [(Q(Decimal(str(x))), Q(Decimal(str(y))), Q(Decimal(str(a)))) for x, y, a in d["cells"]]
    r = regularize(n, cells, L)
    r.pop("certificate", None)
    print(json.dumps(r, indent=1))
    return 0 if r.get("legal_at_target") else 1


def main() -> int:
    if "--accept" in sys.argv or len(sys.argv) == 1:
        return accept()
    if "--json" in sys.argv:
        return _from_json(sys.argv[sys.argv.index("--json") + 1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
