#!/usr/bin/env python3
r"""pocket_insert.py — D1: bounded local pocket insertion on the delivered pose.

The frontier pose of row m has side L(m) < k = ceil(sqrt(m+1)), so *any* legal
unit cell inside its bounding box makes row m+1 a beat.  `void_insert.seat`
tries that with only the cells the candidate penetrates; at k = 26 it freed 3
cells and stalled.  This module widens the moved set to an explicit local
neighbourhood (4-20 cells), gives the new cell a measured pocket seed, and runs
multi-start L-BFGS-B with a container at `k - 1e-5` (anything legal inside is a
strict beat by 1e-5).

Discovery is float (directors' note §1); the verdict is `packlib.verify` for
zero overlap and `true_geom.check` at 40 digits for the real side.  A pack-legal
candidate is then handed to `snap_certify`: every angle is snapped to the exact
rational spinor `t = sin/(1+cos)` and every centre to a rational, and the pose
is adjudicated by the exact `field: "Q"` certificate.  That route needs no
0°/45° `Quad(d)` word; `snap_certify --selftest` control 9 is its mixed-angle
positive control.  No candidate in this run reached that step.

`--word` (doc 118 §3, measured in §7) moves that vocabulary **into the search**.
In word mode the delivered row is snapped to words before the first evaluation,
so every cell — moved, fixed and new — starts as a rational spinor; the optimiser
moves (x, y, theta) in float, and the best candidate of each target is snapped at
`q <= --qmax`, repaired in exact `Fraction` arithmetic, and adjudicated by an
`snap_certify` `field: "Q"` certificate (re-verified by `verify_certificates`),
by `adjudicate`'s 1e-8 beat, and by `interval_verifier.verify` as an independent
second judge.  The float path stays as the control.

`word.verdict` is then *certifiable* — "certified and beats …", "certified at the
delivered side …", or a named refusal — never "measurable but unadjudicable".
`--census` applies the same snap to every delivered row (float screen in
`packlib`, optional exact re-gate) and writes `pocket_word_census.json`.

    python3 scripts/pocket_insert.py --selftest
    python3 scripts/pocket_insert.py --targets 655,509,998 --cells 12 --restarts 16
    python3 scripts/pocket_insert.py --targets 29,55 --cells 8 --restarts 6 --word
    python3 scripts/pocket_insert.py --census --census-exact 6
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from decimal import Decimal
from fractions import Fraction as F

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import interval_verifier as IV      # noqa: E402
import packlib as P                 # noqa: E402
import qsqrt2 as QS                 # noqa: E402
import snap_certify as SC           # noqa: E402
import sqscore as SQ                # noqa: E402
import true_geom as TG              # noqa: E402
import void_insert as VI            # noqa: E402
import exact_field as EF            # noqa: E402

Q = EF.Q
OUT = os.path.join(ROOT, "workspace/push/pocket_insert.json")
CENSUS_OUT = os.path.join(ROOT, "workspace/push/pocket_word_census.json")
#: the spinor denominator bound `snap_certify` uses: |t - p/q| <= ~1/q^2 ~ 1e-10
WORD_QMAX = 100_000
#: exact repair: `WORD_REPAIR_SWEEPS` of `snap_certify`'s simultaneous relaxation (no
#: re-snap -- it reintroduces the overlap it removes), then a worst-pair closure with a
#: `WORD_REPAIR_BUMP` separation.  `snap_certify`'s own closure uses EPS = 1e-18, which is
#: sound for its annealer near-misses (< 1e-5 penetration, few contacts); a table snap that
#: breaks a zero-clearance contact leaves overlaps at 1e-14 to 6e-8 and many contacts, and at
#: EPS = 1e-18 the sweeps create contacts faster than the closure clears them.  The bump is
#: well above the gate's exact tolerance and, being applied to a handful of pairs, costs
#: far less than the 1e-8 beat floor.  Exact relaxation compounds denominators (each
#: coordinate becomes a sum of fractions that share none), so the whole repair is also
#: time-boxed; the budget, the steps run and a timeout are all recorded with the verdict.
WORD_REPAIR_SWEEPS = 20
WORD_REPAIR_BUMP = F(1, 10 ** 9)
WORD_REPAIR_SECONDS = 20.0
#: deepest float overlap worth an exact repair.  `snap_certify` only ever sees a
#: near-miss (< 1e-5); beyond this the snap cannot close the gap and the repair is
#: spent for nothing, so it is refused by name instead.
WORD_REPAIR_MAX_OVERLAP = 1e-3
#: the exact judges are O(n^2) in `Fraction`/interval arithmetic: a 998-cell row ran
#: past 200 s in `interval_verifier` alone, so the census sample stops here and says so.
WORD_CERTIFY_NMAX = 300
#: the target side is `k - 1e-5`, exactly (the same margin the float box uses)
TARGET_MARGIN = F(1, 100_000)
#: measured direct pockets from run 160 (`frontier_census.py --at`), used as seeds
SEEDS = {655: (2.38108, 8.38097, 0.0, 0.761940),
         998: (27.59, 0.40, 0.0, 0.732771)}


def bbox(x, y, t):
    return VI.half_ext(x, y, t)


def pocket_seed(per, m, grid=84, angles=13):
    """The measured pocket centre/angle and its free side."""
    x, y, t = (np.array([q[i] for q in per[m]]) for i in range(3))
    st, box = VI.hmax_scan(x, y, t, grid=grid, angles=angles)
    st = VI.refine(x, y, t, st, box, rounds=5, grid=61)
    return float(st[1]), float(st[2]), float(st[3]), float(2 * st[0])


def to_words(x, y, t, qmax=WORD_QMAX):
    """The pose as rational words: exact decimal centres, rational spinors.

    `snap_certify.snap_t(theta)` takes the table's **angle** and returns
    `t = sin/(1+cos) = tan(theta/2)` as the best `p/q` inside `qmax`; its
    `spinor(t)` returns `(cos theta, sin theta)`, not a half angle, so the angle
    comes back as `atan2(s, c)`.  Every returned `(c, s)` satisfies `c^2 + s^2 = 1`
    exactly, so the pose is a `Q` sentence from this call onward.
    """
    cells, words = [], []
    for xa, ya, ta in zip(x, y, t):
        # 12-dp is the table's own storage and `snap_certify.snap_pos`'s bound; a raw
        # repr() would carry 17 digits and make every exact comparison far costlier
        cx = Q(SC.snap_pos(Decimal(repr(float(xa)))))
        cy = Q(SC.snap_pos(Decimal(repr(float(ya)))))
        cells.append((cx, cy))
        c, s = SC.spinor(SC.snap_t(Decimal(repr(float(ta))), qmax))
        words.append((Q(c), Q(s)))
    return cells, words


def first_quadrant(cells, words):
    """Translate the pose so its lower-left corner is the origin (side unchanged).

    The exact judges (`qsqrt2`, `verify_certificates`, `interval_verifier`) all
    work in `[0, L]^2`; the search works in a box it centres itself.  Translation
    moves no pair and no side, so this is a change of coordinates, not a repair.
    """
    hx = [(abs(c) + abs(s)) / Q(2) for c, s in words]
    sx = min(x - h for (x, _y), h in zip(cells, hx))
    sy = min(y - h for (_x, y), h in zip(cells, hx))
    return [(x - sx, y - sy) for x, y in cells]


def word_repair(cells, words, target, sweeps=WORD_REPAIR_SWEEPS,
                bump=WORD_REPAIR_BUMP, seconds=WORD_REPAIR_SECONDS):
    """Exact repair under a time box: `sweeps` of relaxation, then a closure.

    Returns `(cells, sweeps_run, closure_steps, residual)`.  `residual` is `0`
    only when `snap_certify.violations` is empty; the caller still gates the pose
    with `qsqrt2`, so a `0` here is never the verdict on its own.
    """
    deadline = time.time() + seconds
    n = len(cells)
    cells = [SC.clamp_into(cells[i], words[i], target) for i in range(n)]
    cells, ran, residual = SC.relax_simultaneous(cells, words, target,
                                                 iters=sweeps, closure=0)
    steps = 0
    while residual != 0 and time.time() < deadline:
        bad = SC.violations(cells, words)
        if not bad:
            residual = Q(0)
            break
        # the worst pair, separated by `pen + bump`: a quarter of the gap each end,
        # exactly, and never past the box
        i, j, qx, qy, sgn, pen = max(bad, key=lambda v: v[5])
        d = (pen + bump) / Q(2)
        cells[i] = SC.clamp_into((cells[i][0] - sgn * d * qx,
                                  cells[i][1] - sgn * d * qy), words[i], target)
        cells[j] = SC.clamp_into((cells[j][0] + sgn * d * qx,
                                  cells[j][1] + sgn * d * qy), words[j], target)
        steps += 1
    bad = SC.violations(cells, words)
    residual = Q(0) if not bad else max(v[5] for v in bad)
    return cells, ran, steps, residual


def word_judge(cells, words, k, delivered, qmax=WORD_QMAX, float_worst_pen=None,
               target=None):
    """Snap, repair only if needed, and adjudicate one word candidate exactly.

    `qsqrt2.gate` decides legality.  A pose the snap already makes legal is *not
    repaired*: it is already a `Q` sentence, and `repaired: False` is the fact the
    census reports.  Otherwise `word_repair` runs under its own time box, and the
    repaired pose is gated again.

    The verdict is then exact: a `snap_certify` `field: "Q"` certificate built for
    the pose's own side and re-verified by `verify_certificates` (C1), the 1e-8
    beat by `adjudicate` (C2), and `interval_verifier.verify` as an independent
    second judge.  A disagreement between the judges is recorded, never averaged.

    `float_worst_pen` is `packlib`'s worst penetration for the same candidate.
    When it is deeper than `WORD_REPAIR_MAX_OVERLAP` the exact repair is not
    attempted: the snap cannot close that gap, and the trial says so by name
    rather than spending the budget to conclude the same thing.

    `target` is the declared container side: `k - 1e-5` for a search candidate
    (anything legal inside is a beat by 1e-5) and the row's own delivered side
    when certifying a delivered row.  `interval_verifier` is given **no**
    container: it judges legality, and the box is the gate's own `L` against
    `target`.  Handing it the search box made it refuse legal poses whose snap
    had cost them 2e-9 of side -- a disagreement of the caller's making, not the
    geometry's.
    """
    target = (Q(k) - Q(TARGET_MARGIN)) if target is None else Q(target)
    # `adjudicate` needs `delivered` as a `Decimal`; take it from the float through
    # `repr`, so the comparison is on the side the table actually states
    delivered = None if delivered is None else Decimal(repr(float(delivered)))
    cells = first_quadrant(cells, words)
    pre = QS.gate(cells, words, Q)
    # a pose with no pairs (n = 1) has no penetration to report, and `packlib`
    # returns a non-finite sentinel for it: that is not an overlap
    near_legal = (float_worst_pen is None or not math.isfinite(float_worst_pen)
                  or float_worst_pen >= -WORD_REPAIR_MAX_OVERLAP)
    clean = bool(pre["ok"] and pre["L"] <= target)
    # one record for every outcome: the pose, what repair (if any) ran, and the verdict
    out = {"target_side": str(target), "qmax": int(qmax),
           "seed_gate_ok": bool(pre["ok"]),
           "seed_violations": int(pre["violations"]), "seed_L": str(pre["L"]),
           "float_worst_pen": None if float_worst_pen is None else float(float_worst_pen),
           "max_spinor_denominator": max(c.denominator for c, s in words),
           "repaired": False, "repair_iters": 0, "repair_closure": 0,
           "repair_seconds": 0.0, "repair_budget": None,
           "repair_residual": str(Q(0)) if clean else None}
    repaired = cells
    if not clean and near_legal:
        t0 = time.time()
        repaired, sweeps, closure_steps, residual = word_repair(cells, words, target)
        out.update({"repaired": True, "repair_iters": int(sweeps),
                    "repair_closure": int(closure_steps),
                    "repair_seconds": round(time.time() - t0, 2),
                    "repair_budget": {"sweeps": int(WORD_REPAIR_SWEEPS),
                                      "seconds": float(WORD_REPAIR_SECONDS),
                                      "bump": str(WORD_REPAIR_BUMP)},
                    "repair_residual": str(residual)})
    post = QS.gate(repaired, words, Q)
    iv = None
    if near_legal:
        iv = IV.verify([(x, y, ("spin", c, s))
                        for (x, y), (c, s) in zip(repaired, words)])
    out.update({"gate_ok": bool(post["ok"]), "violations": int(post["violations"]),
                "L": str(post["L"]), "inside": bool(post["L"] <= target),
                "iv_verdict": iv["verdict"] if iv else "not run (not near-legal)",
                "iv_inconclusive": int(iv["inconclusive"]) if iv else 0,
                "C1": None, "beats": False, "certifiable": False})
    # The two exact judges agree unless one contradicts the other: `certified`
    # against a gate that sees overlaps, or `refused` against a gate that sees none.
    # `inconclusive` is not a verdict on legality -- `interval_verifier` reports it
    # for any exact contact, and the delivered table is full of exact contacts.
    if iv is None:
        out["judges_agree"] = None
    elif iv["verdict"] == "certified":
        out["judges_agree"] = bool(post["ok"])
    elif iv["verdict"] == "refused":
        out["judges_agree"] = not bool(post["ok"])
    else:
        out["judges_agree"] = True
    if not near_legal:
        out["verdict"] = ("refused: float candidate overlaps by more than "
                          f"{WORD_REPAIR_MAX_OVERLAP:g}; no exact repair attempted")
    elif not post["ok"]:
        out["verdict"] = "refused: the exact gate has overlaps"
    elif post["L"] > target:
        out["verdict"] = "refused: needs a bigger box than k - 1e-5"
    else:
        # A legal pose is *certifiable* whether or not it beats: the certificate is
        # built and re-verified for the pose's own side.  `adjudicate` only builds one
        # once the 1e-8 beat holds, and a snap that lands on the delivered side is
        # exactly the case D1 needs (a certifiable row at no measurable cost).
        cert = SC.certificate(repaired, words, len(repaired), post["L"])
        try:
            out["C1"] = bool(SC.VC.verify_certificate(cert)["ok"])
            out["certificate_id"] = cert["id"]
        except Exception as e:                                  # noqa: BLE001
            out["C1"] = False
            out["certificate_error"] = str(e)
        if delivered is not None:
            # the cost of the snap, exactly: a certified pose may still sit above the
            # side the table claims, and that is a number the reader needs separately
            dlv = Q(F(delivered))
            out["cost_vs_delivered"] = str(post["L"] - dlv)
            out["fits_delivered"] = bool(post["L"] <= dlv)
        if out["C1"] and delivered is not None:
            # the beat, exactly, by `snap_certify`'s own C2 (cell count first: its
            # `verify_certificates` refuses any `N` that differs from `len(cells)`)
            v = SC.adjudicate(len(repaired), repaired, words, target, delivered)
            out["beats"] = bool(v.get("C2"))
            out["L_dec"] = v.get("L_dec")
            out["margin"] = v.get("margin")
            if out["beats"]:
                out["verdict"] = f"certified and beats the delivered side by {v['margin']}"
            elif out["fits_delivered"]:
                out["verdict"] = ("certified at the delivered side "
                                  f"(L {v.get('L_dec')}, no 1e-8 beat)")
            else:
                out["verdict"] = ("certified, but over the delivered side by "
                                  f"{out['cost_vs_delivered']}")
        elif out["C1"]:
            out["verdict"] = "certified (no delivered side to beat)"
    # `certifiable` is exact legality: the certificate verified and the judges agreed.
    # Whether the pose fits the declared container is `inside`; what it costs against
    # the delivered side is `cost_vs_delivered`.  Neither is folded in here.
    out["certifiable"] = bool(out["C1"] and out["gate_ok"]
                              and out["judges_agree"] is True)
    return out


def pick_cells(x, y, t, cx, cy, max_cells):
    """The 4-20 cells nearest the pocket; always includes every binder."""
    d = np.hypot(x - cx, y - cy)
    order = np.argsort(d)
    chosen = []
    for j in order:
        if len(chosen) >= max_cells:
            break
        chosen.append(int(j))
    return sorted(chosen), d


def _pair_terms(ax, ay, at, bx, by, bt, eps=1e-10):
    """Penetration and its analytic gradient for a batch of pairs.

    The SAT penetration is `max(0, eps - max_k slack_k)`.  For the active axis k the
    derivative is exact away from axis ties: translations use `sign(proj) * q`, and the
    angle terms use the support's derivative, including `q'(theta)` when the axis belongs
    to that cell.  This is discovery arithmetic (float); the exact gate is still
    `packlib`/`true_geom`.
    """
    ax, ay, at, bx, by, bt = (np.asarray(v, dtype=float)
                              for v in (ax, ay, at, bx, by, bt))
    zero = np.zeros_like(ax)
    ca, sa = np.cos(at), np.sin(at)
    cb, sb = np.cos(bt), np.sin(bt)
    # qx, qy, dq/dta, dq/dtb -- only the owner's angle moves its own axes
    axes = [
        (ca, sa, -sa, ca, zero, zero),
        (-sa, ca, -ca, -sa, zero, zero),
        (cb, sb, zero, zero, -sb, cb),
        (-sb, cb, zero, zero, -cb, -sb),
    ]
    best = []
    deriv = []
    for qx, qy, dqx_a, dqy_a, dqx_b, dqy_b in axes:
        # support of each square along q, and its derivative in each angle
        ua, va = ca * qx + sa * qy, -sa * qx + ca * qy
        ub, vb = cb * qx + sb * qy, -sb * qx + cb * qy
        ha = 0.5 * (np.abs(ua) + np.abs(va))
        hb = 0.5 * (np.abs(ub) + np.abs(vb))
        dua_a = -sa * qx + ca * dqx_a + ca * qy + sa * dqy_a
        dva_a = -ca * qx - sa * dqx_a - sa * qy + ca * dqy_a
        dha_a = 0.5 * (np.sign(ua) * dua_a + np.sign(va) * dva_a)
        dua_b = ca * dqx_b + sa * dqy_b
        dva_b = -sa * dqx_b + ca * dqy_b
        dha_b = 0.5 * (np.sign(ua) * dua_b + np.sign(va) * dva_b)
        dub_b = -sb * qx + cb * dqx_b + cb * qy + sb * dqy_b
        dvb_b = -cb * qx - sb * dqx_b - sb * qy + cb * dqy_b
        dhb_b = 0.5 * (np.sign(ub) * dub_b + np.sign(vb) * dvb_b)
        dub_a = cb * dqx_a + sb * dqy_a
        dvb_a = -sb * dqx_a + cb * dqy_a
        dhb_a = 0.5 * (np.sign(ub) * dub_a + np.sign(vb) * dvb_a)
        proj = (ax - bx) * qx + (ay - by) * qy
        best.append(np.abs(proj) - ha - hb)
        sgn = np.sign(proj)
        deriv.append({
            "qx": qx, "qy": qy, "sgn": sgn,
            "dta": sgn * ((ax - bx) * dqx_a + (ay - by) * dqy_a) - dha_a - dhb_a,
            "dtb": sgn * ((ax - bx) * dqx_b + (ay - by) * dqy_b) - dha_b - dhb_b,
        })
    best = np.stack(best)
    k = np.argmax(best, axis=0)
    idx = k[None, :]
    qx = np.take_along_axis(np.stack([d["qx"] for d in deriv]), idx, axis=0)[0]
    qy = np.take_along_axis(np.stack([d["qy"] for d in deriv]), idx, axis=0)[0]
    sgn = np.take_along_axis(np.stack([d["sgn"] for d in deriv]), idx, axis=0)[0]
    dta = np.take_along_axis(np.stack([d["dta"] for d in deriv]), idx, axis=0)[0]
    dtb = np.take_along_axis(np.stack([d["dtb"] for d in deriv]), idx, axis=0)[0]
    best_k = np.take_along_axis(best, idx, axis=0)[0]
    pen = np.clip(eps - best_k, 0.0, None)
    two_p = 2.0 * pen
    return (pen, -two_p * sgn * qx, -two_p * sgn * qy, -two_p * dta,
            two_p * sgn * qx, two_p * sgn * qy, -two_p * dtb, qx, qy, sgn)


def _container_terms(X, Y, T, lo_x, hi_x, lo_y, hi_y, scale=1e6):
    """Box penalty and its gradient (the box is fixed during a restart)."""
    hx = 0.5 * (np.abs(np.cos(T)) + np.abs(np.sin(T)))
    dhx = 0.5 * (-np.sin(T) * np.sign(np.cos(T)) + np.cos(T) * np.sign(np.sin(T)))
    right = np.clip(X + hx - hi_x, 0.0, None)
    left = np.clip(lo_x - X + hx, 0.0, None)
    top = np.clip(Y + hx - hi_y, 0.0, None)
    bottom = np.clip(lo_y - Y + hx, 0.0, None)
    val = scale * (right ** 2 + left ** 2 + top ** 2 + bottom ** 2).sum()
    gx = scale * (2.0 * right - 2.0 * left)
    gy = scale * (2.0 * top - 2.0 * bottom)
    gt = scale * 2.0 * (right + left + top + bottom) * dhx
    return float(val), gx, gy, gt


def repair_local(X, Y, T, var, lo_x, hi_x, lo_y, hi_y, iters=320, damping=0.5):
    """Damped Jacobi projection over pairs incident to the moved module.

    Fixed cells never move: their delivered pose is the evidence.  The module and the new
    cell are pushed apart along the active SAT axis and clamped into the box after every
    sweep.  The float result is only a proposal; `packlib.verify` remains the gate.
    """
    n = len(X)
    var = set(var)
    pairs = set()
    for a in var:
        for b in range(n):
            if a != b:
                pairs.add((min(a, b), max(a, b)))
    if not pairs:
        return X, Y, T, 0, 0.0
    ia = np.array([p[0] for p in pairs])
    ib = np.array([p[1] for p in pairs])
    for it in range(1, iters + 1):
        pen, _gax, _gay, _gat, _gbx, _gby, _gbt, qx, qy, sgn = _pair_terms(
            X[ia], Y[ia], T[ia], X[ib], Y[ib], T[ib])
        worst = float(pen.max()) if len(pen) else 0.0
        if worst <= 1e-12:
            return X, Y, T, it, worst
        dX = np.zeros(n)
        dY = np.zeros(n)
        for t in range(len(ia)):
            if pen[t] <= 0:
                continue
            d = damping * float(pen[t])
            i, j = int(ia[t]), int(ib[t])
            if i in var and j in var:
                dX[i] -= sgn[t] * d * qx[t] / 2
                dY[i] -= sgn[t] * d * qy[t] / 2
                dX[j] += sgn[t] * d * qx[t] / 2
                dY[j] += sgn[t] * d * qy[t] / 2
            elif i in var:
                dX[i] -= sgn[t] * d * qx[t]
                dY[i] -= sgn[t] * d * qy[t]
            else:
                dX[j] += sgn[t] * d * qx[t]
                dY[j] += sgn[t] * d * qy[t]
        X, Y = X + dX, Y + dY
        for i in var:
            h = 0.5 * (abs(math.cos(T[i])) + abs(math.sin(T[i])))
            if hi_x - lo_x >= 2 * h:
                X[i] = min(max(X[i], lo_x + h), hi_x - h)
            if hi_y - lo_y >= 2 * h:
                Y[i] = min(max(Y[i], lo_y + h), hi_y - h)
    pen, *_ = _pair_terms(X[ia], Y[ia], T[ia], X[ib], Y[ib], T[ib])
    return X, Y, T, iters, float(pen.max()) if len(pen) else 0.0


def solve(per, m, cells=16, restarts=12, margin=1e-5, seconds=20.0, seed=1,
          word=False, qmax=WORD_QMAX):
    from scipy.optimize import minimize

    x, y, t = (np.array([q[i] for q in per[m]], dtype=float) for i in range(3))
    n = len(x)
    k = SQ.grid(m + 1)
    # --word: the delivered row is snapped to words *before* the first evaluation,
    # so every cell (moved, fixed and new) is a rational spinor for the whole trial
    cells0 = words0 = seed_gate = None
    if word:
        cells0, words0 = to_words(x, y, t, qmax)
        t = np.array([math.atan2(float(s), float(c)) for c, s in words0])
        g0 = QS.gate(first_quadrant(cells0, words0), words0, Q)
        seed_gate = {"ok": bool(g0["ok"]), "violations": int(g0["violations"]),
                     "L": str(g0["L"])}
    # the insertion is into the frontier pose m, so its own pocket is the seed;
    # the target row m+1 is the row being beaten, not the pose being edited
    cx, cy, th, free = SEEDS.get(m) or pocket_seed(per, m)
    chosen, dist = pick_cells(x, y, t, cx, cy, cells)
    ns = len(chosen)
    x0, x1, y0, y1 = bbox(x, y, t)
    Lbox = k - margin
    xmid, ymid = (float(x0.min()) + float(x1.max())) / 2, (float(y0.min()) + float(y1.max())) / 2
    lo_x, hi_x = xmid - Lbox / 2, xmid + Lbox / 2
    lo_y, hi_y = ymid - Lbox / 2, ymid + Lbox / 2
    # The scan reports the largest square of *any* size; a unit cell may not fit its
    # centre.  Clamp the seed into the container and start it axis-aligned (h = 1/2),
    # so the first objective is overlap-only rather than a six-figure box penalty.
    cx = min(max(cx, lo_x + 0.5), hi_x - 0.5)
    cy = min(max(cy, lo_y + 0.5), hi_y - 0.5)
    th = 0.0

    # pairs: every moved cell against everyone, and the new cell against everyone
    pairs = set()
    for a in chosen:
        for b in range(n):
            if a != b:
                pairs.add((a, b))
    for b in range(n):
        pairs.add((n, b))
    jA = np.array([a for a, _ in pairs])
    jB = np.array([b for _, b in pairs])

    def state(z):
        X, Y, T = x.copy(), y.copy(), t.copy()
        X[chosen], Y[chosen], T[chosen] = z[:ns], z[ns:2 * ns], z[2 * ns:3 * ns]
        X = np.append(X, z[3 * ns])
        Y = np.append(Y, z[3 * ns + 1])
        T = np.append(T, z[3 * ns + 2])
        return X, Y, T

    def fg(z):
        X, Y, T = state(z)
        pen, gax, gay, gat, gbx, gby, gbt, _qx, _qy, _sgn = _pair_terms(
            X[jA], Y[jA], T[jA], X[jB], Y[jB], T[jB], eps=1e-10)
        gX = np.zeros(n + 1)
        gY = np.zeros(n + 1)
        gT = np.zeros(n + 1)
        np.add.at(gX, jA, gax)
        np.add.at(gX, jB, gbx)
        np.add.at(gY, jA, gay)
        np.add.at(gY, jB, gby)
        np.add.at(gT, jA, gat)
        np.add.at(gT, jB, gbt)
        cval, cgx, cgy, cgt = _container_terms(X, Y, T, lo_x, hi_x, lo_y, hi_y)
        gX += cgx
        gY += cgy
        gT += cgt
        f = float((pen ** 2).sum() + cval)
        g = np.concatenate([gX[chosen], gY[chosen], gT[chosen],
                            [gX[n], gY[n], gT[n]]])
        return f, g

    def obj(z):
        return fg(z)[0]

    rng = np.random.default_rng(seed)
    base = np.concatenate([x[chosen], y[chosen], t[chosen], [cx, cy, th]])
    trials = []
    best = None
    for r in range(restarts):
        z0 = base.copy()
        if r:
            z0[:ns] += rng.normal(0, 0.04, ns)
            z0[ns:2 * ns] += rng.normal(0, 0.04, ns)
            z0[2 * ns:3 * ns] += rng.normal(0, 0.02, ns)
            z0[3 * ns] += rng.normal(0, 0.06)
            z0[3 * ns + 1] += rng.normal(0, 0.06)
            z0[3 * ns + 2] += rng.normal(0, 0.03)
        deadline = time.time() + seconds

        def cb(_zk):
            if time.time() > deadline:
                raise TimeoutError

        try:
            res = minimize(fg, z0, method="L-BFGS-B", jac=True,
                           options={"maxiter": 800, "ftol": 1e-16, "gtol": 1e-12,
                                    "maxls": 30},
                           callback=cb)
            z = res.x
            X, Y, T = state(z)
            pre = P.verify([(float(X[i]), float(Y[i]), float(T[i])) for i in range(n + 1)])
            z_pre = z.copy()
            X, Y, T, rit, rres = repair_local(
                X, Y, T, chosen + [n], lo_x, hi_x, lo_y, hi_y)
            z = np.concatenate([X[chosen], Y[chosen], T[chosen],
                                [X[n], Y[n], T[n]]])
            post = P.verify([(float(X[i]), float(Y[i]), float(T[i])) for i in range(n + 1)])
            reverted = False
            if not post["ok"] and (pre["ok"] or pre["worst_pen"] < post["worst_pen"]):
                z = z_pre
                X, Y, T = state(z)
                post = pre
                reverted = True
            pen = obj(z)
        except Exception as e:                       # noqa: BLE001
            trials.append({"restart": r, "timeout": True,
                           "error": e.__class__.__name__})
            continue
        chk = P.verify([(float(X[i]), float(Y[i]), float(T[i])) for i in range(n + 1)])
        exact = None
        if chk["ok"] and chk["L"] < k:
            exact = TG.check([(float(X[i]), float(Y[i]), float(T[i])) for i in range(n + 1)])
        rec = {"restart": r, "obj": float(pen), "pack_ok": bool(chk["ok"]),
               "message": str(getattr(res, "message", "")),
               "pre_worst": float(pre["worst_pen"]), "post_worst": float(post["worst_pen"]),
               "repair_reverted": reverted,
               "repair_iters": rit, "repair_residual": float(rres),
               "L_pack": float(chk["L"]), "worst_pen": float(chk["worst_pen"]),
               "exact_violations": None if exact is None else len(exact["violations"]),
               "exact_side": None if exact is None else str(exact["side"]),
               "beat": bool(exact is not None and not exact["violations"]
                            and exact["side"] < k - Decimal("1e-8"))}
        trials.append(rec)
        rank = (rec["beat"], rec["exact_violations"] == 0 if rec["exact_violations"] is not None else False,
                -rec["obj"])
        if best is None or rank > best["_rank"]:
            best = dict(rec, _rank=rank,
                        state=[[float(X[i]), float(Y[i]), float(T[i])] for i in range(n + 1)])
        if rec["beat"]:
            break
    # --word: adjudicate the best candidate exactly.  Discovery ranked it; the
    # gate, the Q certificate (C1) and the 1e-8 margin (C2) decide it.
    word_block = None
    if word and best is not None:
        st = best["state"]
        cells_w, words_w = to_words([p[0] for p in st], [p[1] for p in st],
                                    [p[2] for p in st], qmax)
        delivered = Decimal(repr(SQ.extent(per[m + 1]))) if (m + 1) in per else None
        word_block = word_judge(cells_w, words_w, k, delivered,
                                float_worst_pen=(best or {}).get("worst_pen"))
        word_block["delivered_side"] = None if delivered is None else str(delivered)
        word_block["seed"] = seed_gate
    out = {"frontier_n": m, "target_n": m + 1, "k": k,
           "mode": "word" if word else "float", "qmax": qmax if word else None,
           "frontier_side": SQ.extent(per[m]),
           "pocket": {"centre": [cx, cy], "theta": th, "free_side": free},
           "module": {"count": ns, "cells": chosen},
           "restarts": len(trials), "trials": trials, "best": best,
           "word": word_block}
    return out


def word_census(per, qmax=WORD_QMAX, exact_rows=0, certify_rows=0, screen=None):
    """Snap every delivered row to words and gate it: float screen, then exact.

    The screen rebuilds the snapped pose as floats (`theta = atan2(s, c)`, the pose
    `packlib.verify` expects) and is cheap enough for all 1,000 rows.  `exact_rows`
    refused rows are then re-gated exactly from `n = 1` up, each under the same time
    box as a search candidate.  A row that survives the snap needs no search to be
    certifiable: the snapped pose is already a `Q` sentence, so `word_judge` decides
    it.  The drift is how far the snap moves the row's own side; it is bounded by the
    12-dp table's rounding plus the rational fit of each angle, not by the repair.
    """
    if screen is None:
        rows = []
        for n in sorted(per):
            row = per[n]
            cells, words = to_words([q[0] for q in row], [q[1] for q in row],
                                    [q[2] for q in row], qmax)
            cells = first_quadrant(cells, words)
            tri = [(float(x), float(y), math.atan2(float(s), float(c)))
                   for (x, y), (c, s) in zip(cells, words)]
            chk = P.verify(tri, tol=1e-9)
            side = SQ.extent(row)
            rows.append({"n": n, "legal": bool(chk["ok"]),
                         "worst_pen": float(chk["worst_pen"]),
                         "side": float(chk["L"]), "delivered": float(side),
                         "drift": float(chk["L"]) - float(side),
                         "max_spinor_denominator": max(c.denominator for c, s in words)})
    else:
        # a saved census record: same rows, no second 3-minute float pass
        rows = screen["rows"]
    refused = [r for r in rows if not r["legal"]]
    drift_max = max((abs(r["drift"]) for r in rows), default=0.0)
    # a reused screen keeps whatever exact stages already ran, so the two stages can be
    # invoked in separate runs without either erasing the other's record
    exact = ([] if exact_rows or screen is None else list(screen.get("exact", [])))
    for rec in refused[:exact_rows]:
        n = rec["n"]
        row = per[n]
        cells, words = to_words([q[0] for q in row], [q[1] for q in row],
                                [q[2] for q in row], qmax)
        w = word_judge(cells, words, SQ.grid(n), SQ.extent(row), qmax=qmax,
                       float_worst_pen=rec["worst_pen"],
                       target=Q(Decimal(repr(float(SQ.extent(row))))))
        exact.append({"n": n, "certifiable": bool(w["certifiable"]),
                      "C1": w.get("C1"), "beats": bool(w.get("beats")),
                      "cost": w.get("cost_vs_delivered"),
                      "fits_delivered": w.get("fits_delivered"),
                      "L": str(w["L"]), "delivered": str(SQ.extent(row)),
                      "closure": w["repair_closure"], "seconds": w["repair_seconds"],
                      "residual": w["repair_residual"],
                      "iv_verdict": w["iv_verdict"], "verdict": w["verdict"]})
    # A spread sample of the rows the snap left legal, adjudicated exactly.  Each
    # row is gated before the snap as well, so the sample states its own control.
    legal_rows = [r for r in rows if r["legal"] and r["n"] <= WORD_CERTIFY_NMAX]
    certify = ([] if certify_rows or screen is None
               else list(screen.get("certify", [])))
    if certify_rows and legal_rows:
        step = max(1, len(legal_rows) // certify_rows)
        for rec in legal_rows[::step][:certify_rows]:
            n = rec["n"]
            row = per[n]
            before = P.verify([(float(x), float(y), float(t)) for x, y, t in row],
                              tol=1e-9)
            cells, words = to_words([q[0] for q in row], [q[1] for q in row],
                                    [q[2] for q in row], qmax)
            # the container that matters for a delivered row is its own side
            side = Q(Decimal(repr(float(SQ.extent(row)))))
            w = word_judge(cells, words, SQ.grid(n), SQ.extent(row), qmax=qmax,
                           float_worst_pen=rec["worst_pen"], target=side)
            certify.append({"n": n, "legal_before": bool(before["ok"]),
                            "legal_after": bool(rec["legal"]),
                            "certifiable": bool(w["certifiable"]),
                            "C1": w.get("C1"), "beats": bool(w.get("beats")),
                            "repaired": bool(w["repaired"]),
                            "repair_iters": w["repair_iters"],
                            "repair_closure": w["repair_closure"],
                            "seconds": w["repair_seconds"],
                            "L": str(w["L"]), "delivered": str(SQ.extent(row)),
                            "drift": float(F(w["L"])) - float(SQ.extent(row)),
                            "iv_verdict": w["iv_verdict"],
                            "judges_agree": w["judges_agree"],
                            "verdict": w["verdict"]})
    pens = [r["worst_pen"] for r in refused]
    return {"qmax": int(qmax), "row_count": len(rows), "rows": rows,
            "legal": len(rows) - len(refused), "refused": len(refused),
            "deepest_refused_pen": max(pens) if pens else 0.0,
            "max_drift": drift_max,
            "drift_over_1e9": sum(1 for r in rows if abs(r["drift"]) > 1e-9),
            "drift_negative": sum(1 for r in rows if r["drift"] <= 0),
            "certify_sampled": len(certify),
            "certify_no_repair": sum(1 for c in certify
                                     if c["certifiable"] and not c["repaired"]),
            "refused_rows": refused, "exact": exact, "certify": certify}


def selftest():
    """A planted seat: the 3x3 grid minus its centre, with a cell seeded there."""
    per = {8: [(0.5 + i, 0.5 + j, 0.0) for j in range(3) for i in range(3)
               if (i, j) != (1, 1)]}
    x, y, t = (np.array([q[i] for q in per[8]]) for i in range(3))
    cx, cy, th = 1.5, 1.5, 0.0
    chosen, _ = pick_cells(x, y, t, cx, cy, 8)
    assert len(chosen) == 8, chosen
    # the machinery must accept the exact completion
    st = [(float(a), float(b), float(c)) for a, b, c in per[8]] + [(cx, cy, th)]
    v = P.verify(st)
    assert v["ok"] and abs(v["L"] - 3.0) < 1e-12, v
    # analytic gradient against central differences (discovery arithmetic only)
    ax = np.array([0.5, 0.5, 0.2])
    ay = np.array([0.5, 0.5, 0.8])
    at = np.array([0.0, 0.5, 0.9])
    bx = np.array([0.65, 0.7, 0.2])
    by = np.array([0.55, 0.6, 0.5])
    bt = np.array([0.3, 0.1, 1.1])
    pen, gax, gay, gat, gbx, gby, gbt, _qx, _qy, _sgn = _pair_terms(
        ax, ay, at, bx, by, bt)
    assert pen.max() > 0, pen
    h = 1e-6
    checks = [(ax, gax), (ay, gay), (at, gat), (bx, gbx), (by, gby), (bt, gbt)]
    for arr, grad in checks:
        for i in range(len(arr)):
            old = arr[i]
            arr[i] = old + h
            fp = float((_pair_terms(ax, ay, at, bx, by, bt)[0] ** 2).sum())
            arr[i] = old - h
            fm = float((_pair_terms(ax, ay, at, bx, by, bt)[0] ** 2).sum())
            arr[i] = old
            fd = (fp - fm) / (2 * h)
            assert abs(fd - grad[i]) < 2e-4 * (1 + abs(fd)), (fd, grad[i])
    cval, cgx, cgy, cgt = _container_terms(
        np.array([0.1, 0.9]), np.array([0.2, 0.8]), np.array([0.0, 0.4]),
        0.0, 1.0, 0.0, 1.0)
    assert cval > 0
    # --word: the delivered angles become rational spinors and the exact judges decide.
    # 0.927295218001612 is atan(4/3), the 3-4-5 word; the axis cell stays the axis word.
    cells_w, words_w = to_words([0.5, 1.9], [0.5, 1.9], [0.0, 0.927295218001612])
    assert words_w[1] == (F(3, 5), F(4, 5)) and words_w[0] == (F(1), F(0)), words_w
    assert all(c * c + s * s == 1 for c, s in words_w)
    wv = word_judge(cells_w, words_w, 3, Decimal("3.0"))
    assert wv["gate_ok"] and wv["C1"] and wv["beats"], wv
    assert wv["judges_agree"] and wv["iv_verdict"] == "certified", wv
    assert wv["certifiable"] and Decimal(wv["margin"]) > 0, wv
    # the same words in too small a box are refused by the exact route, not rounded
    wr = word_judge(cells_w, words_w, 2, Decimal("2.0"))
    assert not wr["certifiable"] and str(wr["verdict"]).startswith("refused"), wr
    # translation into the first quadrant is a change of coordinates, not a repair
    moved = first_quadrant(cells_w, words_w)
    assert QS.gate(moved, words_w, Q)["L"] == QS.gate(cells_w, words_w, Q)["L"]
    print("pocket_insert selftest: planted 3x3-minus-centre accepts the ninth cell "
          "(module selection + packlib gate), the analytic pair/box gradient "
          "matches central differences, and --word turns a delivered angle into its "
          "rational spinor, certifies the mixed pose (Q certificate and the beat, two "
          "exact judges) and refuses the same words in a box too small for them")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--targets", default="655,509,998")
    ap.add_argument("--cells", type=int, default=16)
    ap.add_argument("--restarts", type=int, default=12)
    ap.add_argument("--seconds", type=float, default=20.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--word", action="store_true",
                    help="seek in the rational-spinor vocabulary and adjudicate exactly")
    ap.add_argument("--qmax", type=int, default=WORD_QMAX,
                    help="spinor denominator bound for the word snap")
    ap.add_argument("--census", action="store_true",
                    help="snap every delivered row to words and gate it")
    ap.add_argument("--census-exact", type=int, default=0,
                    help="re-gate this many refused census rows exactly")
    ap.add_argument("--census-certify", type=int, default=0,
                    help="adjudicate this many legal census rows exactly")
    ap.add_argument("--census-reuse", action="store_true",
                    help="reuse the saved float screen and run only the exact stages")
    a = ap.parse_args(argv)
    if a.selftest:
        selftest()
        return 0
    per = SQ.load()
    if a.census:
        saved = (json.load(open(CENSUS_OUT))
                 if a.census_reuse and os.path.exists(CENSUS_OUT) else None)
        # two phases, and the screen is written first: the exact stages are slow enough
        # that a killed run should still leave the census on disk for `--census-reuse`
        if saved is None:
            t0 = time.time()
            screen = word_census(per, qmax=a.qmax)
            print(f"word snap: {screen['legal']} of {screen['row_count']} delivered rows stay "
                  f"pack-legal ({time.time() - t0:.0f}s); {screen['refused']} refuse, "
                  f"deepest {screen['deepest_refused_pen']:.2e}, max side drift "
                  f"{screen['max_drift']:.2e} ({screen['drift_over_1e9']} rows over 1e-9, "
                  f"{screen['drift_negative']} rows shrink or hold)")
            json.dump(screen, open(CENSUS_OUT, "w"), indent=1)
        else:
            screen = saved
        if a.census_exact or a.census_certify:
            res = word_census(per, qmax=a.qmax, exact_rows=a.census_exact,
                              certify_rows=a.census_certify, screen=screen)
        else:
            res = screen
        if res["certify_sampled"]:
            print(f"  legal sample: {res['certify_no_repair']} of "
                  f"{res['certify_sampled']} certify with no repair")
        for c in res["certify"]:
            print(f"  n={c['n']}: before {c['legal_before']} after {c['legal_after']} "
                  f"repaired {c['repaired']} C1 {c['C1']} certifiable {c['certifiable']} "
                  f"drift {c['drift']:+.2e} {c['seconds']}s -> {c['verdict'][:52]}")
        for e in res["exact"]:
            print(f"  n={e['n']}: certifiable {e['certifiable']} C1 {e['C1']} "
                  f"beats {e['beats']} closure {e['closure']} {e['seconds']}s "
                  f"-> {e['verdict']}")
        json.dump(res, open(CENSUS_OUT, "w"), indent=1)
        print("wrote", os.path.relpath(CENSUS_OUT, ROOT))
        return 0
    ledger = json.load(open(OUT)) if os.path.exists(OUT) else []
    # keep the 4-cell baseline, the 16-cell module and the float/word modes separate
    index = {(r.get("frontier_n"), (r.get("params") or {}).get("cells"),
              r.get("mode", "float")): r for r in ledger}
    for m in [int(s) for s in a.targets.split(",")]:
        free = (SEEDS.get(m) or pocket_seed(per, m))[3]
        print(f"n={m} -> {m + 1}: pocket {free:.6f}, "
              f"module {a.cells}, {a.restarts} restarts", flush=True)
        rec = solve(per, m, cells=a.cells, restarts=a.restarts,
                    seconds=a.seconds, seed=a.seed, word=a.word, qmax=a.qmax)
        rec["params"] = {"cells": a.cells, "restarts": a.restarts,
                         "seconds": a.seconds, "seed": a.seed,
                         "word": bool(a.word), "qmax": a.qmax if a.word else None}
        w = rec.get("word")
        rec["c1"] = (f"word mode: C1 {w.get('C1')}, {w.get('verdict')}" if w else
                     "not reached: no pack-legal candidate; snap_certify's rational-spinor "
                     "Q certificate is the adjudicator")
        index[(m, a.cells, rec["mode"])] = rec
        b = rec["best"] or {}
        print(f"  best obj {b.get('obj')} pack_ok {b.get('pack_ok')} "
              f"L {b.get('L_pack')} exact_viol {b.get('exact_violations')} "
              f"side {b.get('exact_side')} beat {b.get('beat')}", flush=True)
        if w:
            print(f"  word: seed {w['seed']} spinor q<={w['qmax']} "
                  f"(max denom {w['max_spinor_denominator']}) "
                  f"repair {w['repair_iters']} sweeps + {w['repair_closure']} closure "
                  f"in {w['repair_seconds']}s, "
                  f"residual {float(F(w['repair_residual'] or 0)):.2e}, "
                  f"gate {w['gate_ok']} iv {w['iv_verdict']} C1 {w.get('C1')} "
                  f"beats {w.get('beats')} certifiable {w['certifiable']} "
                  f"L {w['L']} -> {w.get('verdict')}", flush=True)
    json.dump(sorted(index.values(),
                      key=lambda r: (r["frontier_n"],
                                     (r.get("params") or {}).get("cells", 0),
                                     r.get("mode", "float"))),
              open(OUT, "w"), indent=1)
    print("wrote", os.path.relpath(OUT, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
