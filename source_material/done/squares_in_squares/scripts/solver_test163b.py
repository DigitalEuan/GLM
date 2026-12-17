#!/usr/bin/env python3
r"""solver_test163b.py — the harder push, and the criterion scored as a distance.

WHY THIS EXISTS.  Run 163B applied doc 119's kill criterion as a 240 s *time* budget
(4 × the ~60 s the calibration cases cost).  The document does not say that: it says
"0 / 5 within 4× the target gap", which is a *distance*.  The recorded energies cannot be
converted into a distance, so the run is repeated on the near miss (n = 132) with a much
larger budget, a continuation ladder, and the three numbers that make a distance verdict
possible:

  * `E`            — 0 exactly at a legal pose, positive otherwise;
  * `side_best`    — the minimal container of the best pose found (the distance measure);
  * `pen_worst`    — the deepest single overlap in side units (how far from legal).

`--control` evaluates the energy at the *delivered* (house) pose.  It must be 0: that
proves the target basin exists and that this instrument can see it, so a negative is
about reachability from our pose and not about an infeasible target.

USAGE
    python3 scripts/solver_test163b.py --control 132
    python3 scripts/solver_test163b.py --row 132 --budget 280
    python3 scripts/solver_test163b.py --row 132 --budget 280 --resume
    python3 scripts/solver_test163b.py --report
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import sqscore
from solver_test163 import (AFTER, BEFORE, LED, ROOT, ensure_start, energy, grad_analytic,
                            load_csv, pair_index)

OUT = ROOT / "workspace/push/solver_test163b.json"
STATE = ROOT / "workspace/push/solver_state_163b.json"


def state_file(n):
    """One checkpoint per row.  The old combined `store["_state"]` was overwritten by
    every invocation, so only the last row's pose survived (doc 124 §3A)."""
    return ROOT / f"workspace/push/solver_state_163b_{int(n)}.json"


def bounds(L, n):
    return [(0.0, L), (0.0, L), (None, None)] * n


def relax(z, n, i, j, L, maxiter=600):
    r = minimize(energy, z, args=(n, i, j, L), jac=grad_analytic, method="L-BFGS-B",
                 bounds=bounds(L, n),
                 options={"maxiter": maxiter, "maxfun": maxiter * 10,
                          "ftol": 1e-22, "gtol": 1e-15})
    return r.x, float(r.fun)


def kick(z, n, L, rng, scale=0.02, cluster=0.25, turn=0.25):
    p = z.reshape(n, 3).copy()
    m = max(2, int(cluster * n))
    idx = rng.choice(n, size=m, replace=False)
    p[idx, 2] += rng.normal(0.0, turn, size=m)      # collective rotation of a cluster
    p[:, 0] = np.clip(p[:, 0] + rng.normal(0.0, scale, n), 0, L)
    p[:, 1] = np.clip(p[:, 1] + rng.normal(0.0, scale, n), 0, L)
    return p.ravel()


def worst_pen(z, n, i, j):
    """Deepest single overlap, in side units (>0 means the pose is illegal)."""
    p = z.reshape(n, 3)
    x, y, t = p[:, 0], p[:, 1], p[:, 2]
    c, s = np.cos(t), np.sin(t)
    dx, dy = x[i] - x[j], y[i] - y[j]
    a = c[i] * dx + s[i] * dy
    b = -s[i] * dx + c[i] * dy
    e = c[j] * dx + s[j] * dy
    f = -s[j] * dx + c[j] * dy
    d = t[i] - t[j]
    h = 0.5 + 0.5 * (np.abs(np.cos(d)) + np.abs(np.sin(d)))
    Q = np.maximum(np.maximum(np.abs(a), np.abs(b)), np.maximum(np.abs(e), np.abs(f)))
    v = h - Q
    # walls too: a square outside [0, L] is also illegal
    return float(max(v.max(), 0.0))


def side_of(z, n):
    """Minimal container of the pose.  `sqscore.extent` takes angles in radians (raw CSV)."""
    p = z.reshape(n, 3)
    return sqscore.extent([(p[k, 0], p[k, 1], p[k, 2]) for k in range(n)])


def save(store):
    OUT.write_text(json.dumps(store, indent=1) + "\n")
    state = store.get("_state", {})
    STATE.write_text(json.dumps(state, indent=1) + "\n")
    for k, v in state.items():
        state_file(k).write_text(json.dumps({str(k): v}, indent=1) + "\n")


def main() -> int:
    ensure_start()
    led = json.load(open(LED))
    tgt = {r["n"]: r["rendered_side_f"] for r in led["rows"] if r.get("applied")}
    before, after = load_csv(BEFORE), load_csv(AFTER)
    store = json.loads(OUT.read_text()) if OUT.exists() else {"rows": {}}
    state = json.loads(STATE.read_text()) if STATE.exists() else {}

    if "--report" in sys.argv:
        for n, r in sorted(store["rows"].items(), key=lambda kv: int(kv[0])):
            print(f"n={r['n']:4d} gap {r['gap']:.6e}  E {r['E_best']:.3e}  "
                  f"side_best {r['side_best']:.9f}  need {r['need']:+.3e}  "
                  f"pen {r['pen_worst']:.3e}  legal {r['legal']}  {r['seconds']:.0f}s")
        return 0

    if "--control" in sys.argv:
        n = int(sys.argv[sys.argv.index("--control") + 1])
        i, j = pair_index(n)
        L = tgt[n]
        z_house = np.asarray(after[n], dtype=float).ravel()
        z_old = np.asarray(before[n], dtype=float).ravel()
        print(f"n={n}: L_target {L:.9f}")
        for name, z in (("house/target", z_house), ("our old pose", z_old)):
            E = energy(z, n, i, j, L)
            print(f"  {name:13s} E(L_target) = {E:.3e}   side {side_of(z, n):.9f}   "
                  f"pen {worst_pen(z, n, i, j):.3e}")
        return 0

    n = int(sys.argv[sys.argv.index("--row") + 1])
    budget = float(sys.argv[sys.argv.index("--budget") + 1]) if "--budget" in sys.argv else 280.0
    hard = float(sys.argv[sys.argv.index("--hard") + 1]) if "--hard" in sys.argv else 0.0
    resume = "--resume" in sys.argv
    L = tgt[n]
    i, j = pair_index(n)
    rng = np.random.default_rng(n + 7)
    t0 = time.time()
    deadline = t0 + hard if hard > 0 else None

    st = np.asarray(before[n], dtype=float)
    L_start = sqscore.extent(st)
    gap = L_start - L
    ex = 0.5 * (np.abs(np.cos(st[:, 2])) + np.abs(np.sin(st[:, 2])))
    st[:, 0] -= (st[:, 0] - ex).min()
    st[:, 1] -= (st[:, 1] - ex).min()
    z0 = st.ravel()

    z = z0.copy()
    best_E = energy(z0, n, i, j, L)
    best_z = z0.copy()
    rounds = 0
    latched = False

    one = {}
    if state_file(n).exists():
        one = json.loads(state_file(n).read_text()).get(str(n), {})
    elif str(n) in state:
        one = state[str(n)]
    if resume and one.get("z"):
        z = np.asarray(one["z"], dtype=float)
        best_z = z.copy()
        best_E = float(one["E"])
        rounds = int(one.get("rounds", 0))
        latched = bool(one.get("latched"))
        print(f"  resumed at E {best_E:.3e} after {rounds} rounds")

    if not latched and not resume:
        # ---- phase 1: continuation ladder from our side down to theirs
        steps = 16
        for k in range(1, steps + 1):
            if deadline is not None and time.time() >= deadline:
                print(f"  hard cap {hard:.0f}s reached in the ladder")
                break
            Lk = L_start + (L - L_start) * k / steps
            for _ in range(4):
                z, E = relax(z, n, i, j, Lk, 500)
                if E <= 1e-14:
                    break
                z = kick(z, n, Lk, rng, scale=0.01, cluster=0.4, turn=0.15)
            if E <= 1e-14 and E < best_E + 1e-14:
                best_z, best_E = z.copy(), min(best_E, E)
            if E > 1e-14:
                print(f"  ladder stalled at L = {Lk:.9f} (E {E:.3e}) after {k}/{steps} steps")
                break
        if best_E <= 1e-14:
            latched = True
        print(f"  ladder done in {time.time()-t0:.1f}s: E {best_E:.3e} at L_target")

    # ---- phase 2: push at L_target until the budget runs out
    while (not latched and time.time() - t0 < budget
           and (deadline is None or time.time() < deadline)):
        rounds += 1
        if rounds % 3 == 1:
            p = best_z.reshape(n, 3).copy()
            cen = p[:, :2].mean(axis=0)
            p[:, :2] = cen + (p[:, :2] - cen) * (L / L_start)
            z = np.clip(p, 0, L).ravel()
        else:
            z = kick(best_z, n, L, rng,
                     scale=float(os.environ.get("KICK_SCALE", "0.015")) * (1 + rounds % 4),
                     cluster=0.2 + 0.1 * (rounds % 3),
                     turn=float(os.environ.get("KICK_TURN", "0.3")))
        z, E = relax(z, n, i, j, L, 800)
        if E < best_E:
            best_E, best_z = E, z.copy()
        if best_E <= 1e-14:
            latched = True
        if rounds % 10 == 0:
            state[str(n)] = {"z": best_z.tolist(), "E": best_E, "rounds": rounds,
                             "latched": latched}
            save(store)

    side_best = side_of(best_z, n)
    rec = {"n": n, "L_target": L, "L_start": L_start, "gap": gap,
           "E_best": best_E, "side_best": side_best, "need": side_best - L,
           "pen_worst": worst_pen(best_z, n, i, j), "legal": best_E <= 1e-14,
           "closed_frac": (L_start - side_best) / gap if gap else 0.0,
           "rounds": rounds, "seconds": time.time() - t0}
    store["rows"][str(n)] = rec
    store.setdefault("_state", {})[str(n)] = {"z": best_z.tolist(), "E": best_E,
                                               "rounds": rounds, "latched": latched}
    save(store)
    print(f"  E {best_E:.3e}  side_best {side_best:.9f}  need {side_best-L:+.3e}  "
          f"pen {rec['pen_worst']:.3e}  closed {100*rec['closed_frac']:.2f}%  "
          f"legal {rec['legal']}  rounds {rounds}  {rec['seconds']:.0f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
