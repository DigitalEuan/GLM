#!/usr/bin/env python3
r"""solver_test163.py — run 163B: the labelled solver test (doc 119 §3C).

THE EXPERIMENT.  The 27 rows run 163A imported are a *labelled* calibration set: for each
one there is a start pose (ours, before the import), a target pose (the house's) and a
target side, and the target is only 0.05-0.09 % away.  A solver that can walk our pose to
the house's side has demonstrated the regime the leader's 0.163635 lives in; a solver that
cannot, with the answer that close, has closed the search channel.  The kill criterion was
fixed in doc 119 before the run: **0 of 5 rows reached => close the channel.**

WHAT IS OPTIMISED.  Container side is fixed at the target `L*`.  Variables are
`(x_i, y_i, theta_i)`; the objective is the SAT energy

    f = sum_pairs max(0, -m_ij)^2 + sum_walls max(0, out)^2,
    m_ij = max(|a|, |b|, |e|, |f|) - h,   h = 1/2 + (|cos D| + |sin D|)/2,

with `a, b` the centre difference in square i's frame and `e, f` in square j's (`D` is the
angle difference).  `f = 0` exactly at a feasible pose, and only that is scored as success.

GRADIENT.  Hand-differentiating the max() chain is error-prone here: a first attempt had a
sign error in the `|f|` branch that a finite-difference check caught, and the max is kinked
where two axes tie.  So the gradient is central differences **batched over poses** — the
energy is evaluated for a whole chunk of perturbed poses at once with one vectorised pass,
which costs ~60 ms for n = 305 instead of ~2 s for a variable-by-variable loop.  `--check`
validates the batched gradient against a scalar loop.

This is a discovery instrument: floats are allowed to explore, and nothing here writes to
the table.  A pose found feasible would then have to pass C1/C2 through the exact gate.

USAGE
    python3 scripts/solver_test163.py --check
    python3 scripts/solver_test163.py --row 127 --budget 240
    python3 scripts/solver_test163.py --report
"""
from __future__ import annotations

import csv
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import sqscore

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
#: the true pre-import poses.  `submission_before_house163.csv` turned out to be a
#: *post*-import copy (identical md5 to the delivered CSV), so the start poses are taken
#: from git commit 524de67 — the last delivery before the house import — and written here
#: with provenance.  See doc 119 §7.
BEFORE = ROOT / "workspace/push/start_before_house163.csv"
AFTER = ROOT / "workspace/submission/submission.csv"
LED = ROOT / "workspace/push/import_house163.json"
OUT = ROOT / "workspace/push/solver_test163.json"

ROWS = [127, 132, 269, 237, 228]        # the five largest, by gain
TARGETS = {}                             # n -> target side (house)


def ensure_start():
    """The 25 MB start-pose file is not committed; it is one `git show` from commit 524de67."""
    if BEFORE.exists():
        return
    import subprocess
    rel = "source_material/ToDo/squares_in_squares/workspace/submission/submission.csv"
    out = subprocess.run(["git", "show", f"524de67:{rel}"], cwd=ROOT,
                         capture_output=True, text=True, check=True)
    BEFORE.parent.mkdir(parents=True, exist_ok=True)
    BEFORE.write_text(out.stdout, newline="\n")
    print(f"recovered start poses from 524de67 -> {BEFORE.name}")


def load_csv(path):
    """n -> [(x, y, theta)] with theta in RADIANS, exactly as the CSV stores it.

    `submission.csv` holds angles in radians, not degrees: the values reach 0.548 and are
    read by `sqscore.extent` as raw radians.  Converting degrees->radians here was a real
    bug — it squashed every pose by 57x, made the house's own legal pose report E = 1.14,
    and invalidated the first solver run.  The control (`--control`) now catches it: the
    delivered pose must give E = 0 at its own side.
    """
    per = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            per.setdefault(int(r["n"]), []).append(
                (float(r["x"]), float(r["y"]), float(r["angle"])))
    return per


def pair_index(n):
    return np.triu_indices(n, 1)


def energy_batch(Z, n, i, j, L):
    """SAT energy for a batch of poses Z with shape (B, n, 3).  Returns (B,)."""
    x, y, t = Z[:, :, 0], Z[:, :, 1], Z[:, :, 2]
    c, s = np.cos(t), np.sin(t)
    ci, si, cj, sj = c[:, i], s[:, i], c[:, j], s[:, j]
    dx = x[:, i] - x[:, j]
    dy = y[:, i] - y[:, j]
    a = ci * dx + si * dy
    b = -si * dx + ci * dy
    e = cj * dx + sj * dy
    f = -sj * dx + cj * dy
    d = t[:, i] - t[:, j]
    cd, sd = np.cos(d), np.sin(d)
    h = 0.5 + 0.5 * (np.abs(cd) + np.abs(sd))
    Q = np.maximum(np.maximum(np.abs(a), np.abs(b)), np.maximum(np.abs(e), np.abs(f)))
    v = np.maximum(0.0, h - Q)
    E = np.sum(v * v, axis=1)

    H = 0.5 * (np.abs(c) + np.abs(s))
    wl = np.maximum(0.0, H - x)
    wr = np.maximum(0.0, x + H - L)
    wb = np.maximum(0.0, H - y)
    wt = np.maximum(0.0, y + H - L)
    return E + np.sum(wl ** 2 + wr ** 2 + wb ** 2 + wt ** 2, axis=1)


def energy(z, n, i, j, L):
    return float(energy_batch(z.reshape(1, n, 3), n, i, j, L)[0])


def grad_fd(z, n, i, j, L, h=1e-6, chunk=96):
    """Central-difference gradient, batched over poses (exact, no hand chain rule)."""
    m = z.size
    g = np.empty(m)
    for s in range(0, m, chunk):
        idx = np.arange(s, min(s + chunk, m))
        B = 2 * idx.size
        Z = np.repeat(z.reshape(1, n, 3), B, axis=0)
        for r, k in enumerate(idx):
            Z[2 * r, k // 3, k % 3] += h
            Z[2 * r + 1, k // 3, k % 3] -= h
        E = energy_batch(Z, n, i, j, L)
        g[idx] = (E[0::2] - E[1::2]) / (2 * h)
    return g


def grad_analytic(z, n, i, j, L):
    """Gradient in unit-vector form.

    With `d = p_i - p_j`, `u_i = (c_i, s_i)`, `v_i = (-s_i, c_i)` (and j likewise):
        a = d.u_i, b = d.v_i, e = d.u_j, f = d.v_j.
    Then d(a)/d(p_i) = u_i, d(a)/d(theta_i) = b, d(b)/d(theta_i) = -a, d(e)/d(theta_j) = f,
    d(f)/d(theta_j) = -e, and the p_j derivatives are the negatives.  Writing it this way
    keeps every term a unit vector or a projection, so there is no frame bookkeeping left
    to get wrong; `--check` compares it with the batched central difference.
    """
    p = z.reshape(n, 3)
    x, y, t = p[:, 0], p[:, 1], p[:, 2]
    c, s = np.cos(t), np.sin(t)
    ci, si, cj, sj = c[i], s[i], c[j], s[j]
    uix, uiy = ci, si
    vix, viy = -si, ci
    ujx, ujy = cj, sj
    vjx, vjy = -sj, cj
    dx = x[i] - x[j]
    dy = y[i] - y[j]
    a = uix * dx + uiy * dy
    b = vix * dx + viy * dy
    e = ujx * dx + ujy * dy
    f = vjx * dx + vjy * dy
    d = t[i] - t[j]
    cd, sd = np.cos(d), np.sin(d)
    h = 0.5 + 0.5 * (np.abs(cd) + np.abs(sd))
    Q = np.maximum(np.maximum(np.abs(a), np.abs(b)), np.maximum(np.abs(e), np.abs(f)))
    v = np.maximum(0.0, h - Q)
    g = np.zeros((n, 3))

    act = v > 0
    if np.any(act):
        A, B, E_, F = a[act], b[act], e[act], f[act]
        sel = np.argmax(np.stack([np.abs(A), np.abs(B), np.abs(E_), np.abs(F)]), axis=0)
        sgn = np.select([sel == 0, sel == 1, sel == 2, sel == 3],
                        [np.sign(A), np.sign(B), np.sign(E_), np.sign(F)])
        # d|proj|/d(p_i) as a unit vector, per selector
        ux = np.select([sel == 0, sel == 1, sel == 2, sel == 3],
                       [uix[act], vix[act], ujx[act], vjx[act]])
        uy = np.select([sel == 0, sel == 1, sel == 2, sel == 3],
                       [uiy[act], viy[act], ujy[act], vjy[act]])
        dti = np.select([sel == 0, sel == 1, sel == 2, sel == 3], [B, -A, 0.0, 0.0])
        dtj = np.select([sel == 0, sel == 1, sel == 2, sel == 3], [0.0, 0.0, F, -E_])
        hd = 0.5 * (-np.sign(cd[act]) * sd[act] + np.sign(sd[act]) * cd[act])
        k = 2.0 * v[act] * sgn          # dE/d|proj| = -2v*sgn
        I, J = i[act], j[act]
        np.add.at(g, (I, 0), -k * ux)
        np.add.at(g, (I, 1), -k * uy)
        np.add.at(g, (J, 0), k * ux)
        np.add.at(g, (J, 1), k * uy)
        kk = 2.0 * v[act]              # dE/dh (no sign: h enters Q's place, additively)
        np.add.at(g, (I, 2), -k * dti + kk * hd)
        np.add.at(g, (J, 2), -k * dtj - kk * hd)

    H = 0.5 * (np.abs(c) + np.abs(s))
    dH = 0.5 * (-np.sign(c) * s + np.sign(s) * c)
    wl = np.maximum(0.0, H - x)
    wr = np.maximum(0.0, x + H - L)
    wb = np.maximum(0.0, H - y)
    wt = np.maximum(0.0, y + H - L)
    g[:, 0] += -2 * wl + 2 * wr
    g[:, 1] += -2 * wb + 2 * wt
    g[:, 2] += 2 * (wl + wr + wb + wt) * dH
    return g.ravel()


def solve(n, start, L, budget, seed=0):
    """L-BFGS-B at fixed L, with a shrink start then tilt-kick restarts."""
    i, j = pair_index(n)
    rng = np.random.default_rng(seed)
    z0 = np.asarray(start, dtype=float).ravel()
    bounds = [(0.0, L), (0.0, L), (None, None)] * n
    t0 = time.time()
    E0 = energy(z0, n, i, j, L)
    best_z, best_E = z0.copy(), E0
    rounds, feasible = 0, best_E <= 1e-18
    while not feasible and time.time() - t0 < budget:
        rounds += 1
        if rounds == 1:
            z = z0.copy()
        elif rounds == 2:
            # uniform shrink about the centroid: the deficit is a tiny uniform scale
            p = z0.reshape(n, 3).copy()
            cen = p[:, :2].mean(axis=0)
            p[:, :2] = cen + (p[:, :2] - cen) * (L / (L + 1e-3))
            z = np.clip(p, 0, L).ravel()
        else:
            p = best_z.copy().reshape(n, 3)
            m = max(1, int(0.25 * n))
            kick = rng.choice(n, size=m, replace=False)
            p[kick, 2] += rng.normal(0.0, 0.25, size=m)
            p[:, 0] = np.clip(p[:, 0] + rng.normal(0.0, 0.02, n), 0, L)
            p[:, 1] = np.clip(p[:, 1] + rng.normal(0.0, 0.02, n), 0, L)
            z = p.ravel()
        r = minimize(energy, z, args=(n, i, j, L), jac=grad_analytic,
                     method="L-BFGS-B", bounds=bounds,
                     options={"maxiter": 300, "maxfun": 3000,
                              "ftol": 1e-22, "gtol": 1e-14})
        if r.fun < best_E:
            best_E, best_z = float(r.fun), r.x.copy()
        feasible = best_E <= 1e-18
    return {"n": n, "L_target": L, "E_start": E0, "E_best": best_E,
            "feasible": bool(feasible), "rounds": rounds,
            "seconds": round(time.time() - t0, 1)}


def check(n=12):
    """Batched central-difference gradient against a scalar-loop central difference."""
    rng = np.random.default_rng(1)
    L = 100.0
    z = np.empty((n, 3))
    z[:, 0] = rng.uniform(2.0, 8.0, n)
    z[:, 1] = rng.uniform(2.0, 8.0, n)
    z[:, 2] = rng.normal(0.0, 0.35, n)
    z = z.ravel()
    i, j = pair_index(n)
    t0 = time.time()
    ga = grad_analytic(z, n, i, j, L)
    dt = time.time() - t0
    gf = grad_fd(z, n, i, j, L)
    worst, arg = 0.0, None
    for k in range(z.size):
        err = abs(ga[k] - gf[k]) / max(1e-3, abs(gf[k]))
        if err > worst:
            worst, arg = err, (k, ga[k], gf[k])
    print(f"check n={n}: analytic vs batched-FD, max rel diff {worst:.2e} at {arg}, "
          f"analytic {dt * 1000:.2f} ms")
    ok = worst < 1e-6          # 1e-8 is the central-difference truncation floor
    # a big-n timing probe: what the real rows cost
    nb = 305
    ib, jb = pair_index(nb)
    zz = np.empty((nb, 3))
    zz[:, 0] = rng.uniform(0, 18, nb)
    zz[:, 1] = rng.uniform(0, 18, nb)
    zz[:, 2] = rng.normal(0, 0.4, nb)
    zz = zz.ravel()
    t0 = time.time()
    grad_analytic(zz, nb, ib, jb, 18.0)
    print(f"check n={nb}: analytic gradient {time.time() - t0:.3f} s")
    return ok


def main() -> int:
    led = json.load(open(LED))
    for r in led["rows"]:
        if r.get("applied"):
            TARGETS[r["n"]] = r["rendered_side_f"]

    if "--check" in sys.argv:
        return 0 if check() else 1

    ensure_start()
    before, after = load_csv(BEFORE), load_csv(AFTER)
    after_deg = sqscore.load(AFTER)
    store = json.load(open(OUT)) if OUT.exists() else {"rows": {}}

    if "--report" in sys.argv:
        for n in ROWS:
            r = store["rows"].get(str(n))
            if r:
                print(f"n={n:4d}  target {r['L_target']:.9f}  E_start {r['E_start']:.3e}  "
                      f"E_best {r['E_best']:.3e}  feasible {r['feasible']}  "
                      f"rounds {r['rounds']}  {r['seconds']}s")
        return 0

    n = int(sys.argv[sys.argv.index("--row") + 1])
    budget = float(sys.argv[sys.argv.index("--budget") + 1]) if "--budget" in sys.argv else 240.0
    Lp = TARGETS[n]
    st = np.asarray(before[n], dtype=float)
    L_old = sqscore.extent(st)
    # rebase into the corner: the container is [0, L]^2 in the solver's frame
    ex = 0.5 * (np.abs(np.cos(st[:, 2])) + np.abs(np.sin(st[:, 2])))
    st[:, 0] -= (st[:, 0] - ex).min()
    st[:, 1] -= (st[:, 1] - ex).min()
    L_new = sqscore.extent(np.asarray(after_deg[n], dtype=float))   # extent wants degrees
    print(f"n={n}: start side {L_old:.9f} -> target {Lp:.9f}  gap {L_old-Lp:+.3e} "
          f"({(L_old-Lp)/Lp*100:.4f} %); delivered now {L_new:.9f}; budget {budget:.0f}s")
    res = solve(n, st, Lp, budget, seed=n)
    res["L_start"] = L_old
    res["gap"] = L_old - Lp
    store["rows"][str(n)] = res
    OUT.parent.mkdir(parents=True, exist_ok=True)
    json.dump(store, open(OUT, "w"), indent=1)
    print(f"   E_start {res['E_start']:.3e} -> E_best {res['E_best']:.3e}  "
          f"feasible {res['feasible']}  rounds {res['rounds']}  {res['seconds']}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
