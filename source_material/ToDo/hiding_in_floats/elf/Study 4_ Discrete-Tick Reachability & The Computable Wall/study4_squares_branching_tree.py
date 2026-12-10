"""
study4_squares_branching_tree.py
Ports the Executable Failure -> Patch -> Test + Tip-Harvesting + Tool-Relative Wall
(Thinner Vine + Moisture Wall-Breaker: SOAK -> EXPAND -> SLURRY -> DISSOLVE -> CONTRACT)
onto 2D Square Packing (downloads/squares/submission.csv).

All promotions strictly certified by pure-Fraction exact_sat_audit (0 fudge).
Computes exact Kaggle score: sum_{n=1}^{1000} (L(n)/sqrt(n) - 1).
"""
import collections
import csv
import math
import time
from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from study4_squares_stress_test import exact_sat_audit, taylor_cos_sin_rat
from study4_sparse_active_lp import sparse_lp_optimize_grid
from study4_joint_slp import joint_slp_step, taylor_cos_sin_frac


def load_grid_exact(sq_rows: List[Dict[str, str]]):
    coords = []
    thetas = []
    for r in sq_rows:
        x = Fraction(r["x"]).limit_denominator(10**12)
        y = Fraction(r["y"]).limit_denominator(10**12)
        th = Fraction(r["angle"]).limit_denominator(10**12)
        c, s = taylor_cos_sin_rat(r["angle"], terms=14)
        c = c.limit_denominator(10**12)
        s = s.limit_denominator(10**12)
        coords.append((x, y, c, s))
        thetas.append(th)
    min_x = min(x - (abs(c) + abs(s)) / 2 for x, y, c, s in coords)
    min_y = min(y - (abs(c) + abs(s)) / 2 for x, y, c, s in coords)
    coords = [(x - min_x, y - min_y, c, s) for x, y, c, s in coords]
    L_exact = max(
        max(x + (abs(c) + abs(s)) / 2 for x, y, c, s in coords),
        max(y + (abs(c) + abs(s)) / 2 for x, y, c, s in coords),
    )
    return coords, thetas, L_exact


def verify_exact_grid(coords: List[Tuple[Fraction, Fraction, Fraction, Fraction]], L_exact: Fraction) -> bool:
    for x, y, c, s in coords:
        h = (abs(c) + abs(s)) / 2
        if x - h < 0 or y - h < 0 or x + h > L_exact or y + h > L_exact:
            return False
    viol, _ = exact_sat_audit(coords, L_exact)
    return viol == 0


def moisture_wallbreaker_grid(
    coords: List[Tuple[Fraction, Fraction, Fraction, Fraction]],
    thetas: List[Fraction],
    L_cur: Fraction,
) -> Optional[Tuple[Fraction, List[Tuple[Fraction, Fraction, Fraction, Fraction]], List[Fraction]]]:
    """
    SOAK -> EXPAND -> SLURRY -> DISSOLVE -> CONTRACT for 2D Square Packing:
    Escapes the Law-2 separating-axis convex cell by temporarily expanding L,
    applying deterministic shear/angle slurry to tilted squares, and contracting
    via sequential Joint SLP + exact_sat_audit.
    """
    tilted_idx = {i for i, th in enumerate(thetas) if abs(float(th)) > 1e-4}
    if not tilted_idx:
        return None

    best_L = L_cur
    best_c = None
    best_th = None

    for delta_L, th_amp, xy_amp in [(0.012, 0.012, 0.005), (0.025, 0.025, 0.008)]:
        scale = (float(L_cur) + delta_L) / float(L_cur)
        scale_f = Fraction(scale).limit_denominator(10**10)
        slurry_c = []
        slurry_th = []
        for i, ((x, y, c, s), th) in enumerate(zip(coords, thetas)):
            nx = x * scale_f
            ny = y * scale_f
            if i in tilted_idx:
                sgn = 1 if (i % 2 == 0) else -1
                dth = Fraction(sgn * th_amp).limit_denominator(10**10)
                nth = th + dth
                nc, ns = taylor_cos_sin_frac(nth, terms=12)
                nx += Fraction(sgn * xy_amp).limit_denominator(10**10)
                ny -= Fraction(sgn * xy_amp).limit_denominator(10**10)
                slurry_c.append((nx, ny, nc, ns))
                slurry_th.append(nth)
            else:
                slurry_c.append((nx, ny, c, s))
                slurry_th.append(th)

        min_x = min(x - (abs(c) + abs(s)) / 2 for x, y, c, s in slurry_c)
        min_y = min(y - (abs(c) + abs(s)) / 2 for x, y, c, s in slurry_c)
        cur_c = [(x - min_x, y - min_y, c, s) for x, y, c, s in slurry_c]
        cur_th = slurry_th
        cur_L = max(
            max(x + (abs(c) + abs(s)) / 2 for x, y, c, s in cur_c),
            max(y + (abs(c) + abs(s)) / 2 for x, y, c, s in cur_c),
        )

        # CONTRACT: up to 4 rounds of Joint SLP to pull L back down
        m_pos, m_th = 0.03, 0.02
        for _ in range(4):
            out = joint_slp_step(cur_c, cur_th, cur_L, m_pos, m_th)
            if out is None:
                m_pos *= 0.5
                m_th *= 0.5
                continue
            cand_L, cand_c, cand_th = out
            if cand_L < cur_L:
                cur_L, cur_c, cur_th = cand_L, cand_c, cand_th
            else:
                break

        if cur_L < best_L - Fraction(1, 10**9) and verify_exact_grid(cur_c, cur_L):
            best_L, best_c, best_th = cur_L, cur_c, cur_th

    if best_c is not None:
        return best_L, best_c, best_th
    return None


def run_squares_tree(n: int, coords, thetas, L_init: Fraction):
    best_c = coords
    best_th = thetas
    best_L = L_init
    trace = []
    gen = 0

    while gen < 5:
        gen += 1
        # PATCH A: Sparse Active-Set Fixed-Angle LP
        out_A = sparse_lp_optimize_grid(best_c, best_L, max_cuts=6)
        if out_A is not None:
            cand_L, cand_c = out_A
            if cand_L < best_L - Fraction(1, 10**9) and verify_exact_grid(cand_c, cand_L):
                trace.append(f"G{gen}:PATCH_A(-{float(best_L - cand_L):.2e})")
                best_L, best_c = cand_L, cand_c
                continue

        # PATCH B: Joint (dx, dy, dtheta, L) SLP
        out_B = joint_slp_step(best_c, best_th, best_L, 0.02, 0.005)
        if out_B is not None:
            cand_L, cand_c, cand_th = out_B
            if cand_L < best_L - Fraction(1, 10**9) and verify_exact_grid(cand_c, cand_L):
                trace.append(f"G{gen}:PATCH_B(-{float(best_L - cand_L):.2e})")
                best_L, best_c, best_th = cand_L, cand_c, cand_th
                continue

        # Tool-Relative Wall -> THINNER VINE 1: Tighter trust region Joint SLP (0.003)
        out_V1 = joint_slp_step(best_c, best_th, best_L, 0.003, 0.002)
        if out_V1 is not None:
            cand_L, cand_c, cand_th = out_V1
            if cand_L < best_L - Fraction(1, 10**9) and verify_exact_grid(cand_c, cand_L):
                trace.append(f"G{gen}:VINE1_TIGHT(-{float(best_L - cand_L):.2e})")
                best_L, best_c, best_th = cand_L, cand_c, cand_th
                continue

        # MOISTURE WALL-BREAKER: SOAK -> EXPAND -> SLURRY -> DISSOLVE -> CONTRACT
        out_M = moisture_wallbreaker_grid(best_c, best_th, best_L)
        if out_M is not None:
            cand_L, cand_c, cand_th = out_M
            if cand_L < best_L - Fraction(1, 10**9) and verify_exact_grid(cand_c, cand_L):
                trace.append(f"G{gen}:MOISTURE(-{float(best_L - cand_L):.2e})")
                best_L, best_c, best_th = cand_L, cand_c, cand_th
                continue

        trace.append(f"G{gen}:WALL")
        break

    return best_L, best_c, best_th, trace


if __name__ == "__main__":
    by_n = collections.defaultdict(list)
    with open("downloads/squares/submission.csv") as f:
        for r in csv.DictReader(f):
            by_n[int(r["n"])].append(r)

    base_score = 0.0
    for n in range(1, 1001):
        xs = [float(r["x"]) for r in by_n[n]]
        ys = [float(r["y"]) for r in by_n[n]]
        angs = [float(r["angle"]) for r in by_n[n]]
        hs = [0.5 * (abs(math.cos(a)) + abs(math.sin(a))) for a in angs]
        Lx = max(x + h for x, h in zip(xs, hs)) - min(x - h for x, h in zip(xs, hs))
        Ly = max(y + h for y, h in zip(ys, hs)) - min(y - h for y, h in zip(ys, hs))
        base_score += max(Lx, Ly) / math.sqrt(n) - 1.0
    print(f"Baseline Kaggle score: {base_score:.9f}")

    # Test on 25 non-algebraic / Class D grids (including known looseness targets + high-n)
    test_ns = [
        29, 41, 55, 70, 87, 138, 180, 240, 300, 344, 382, 423,
        500, 631, 682, 735, 800, 850, 900, 968, 970, 980, 990, 995, 998,
    ]
    t0 = time.perf_counter()
    total_score_delta = 0.0
    improved = 0

    for n in test_ns:
        if time.perf_counter() - t0 > 200.0:
            print(f"Time budget reached at n={n}")
            break
        coords, thetas, L_init = load_grid_exact(by_n[n])
        if not verify_exact_grid(coords, L_init):
            print(f"  n={n}: initial exact_sat_audit failed/skipped")
            continue
        new_L, new_c, new_th, trace = run_squares_tree(n, coords, thetas, L_init)
        dL = float(L_init) - float(new_L)
        dScore = (float(new_L) - float(L_init)) / math.sqrt(n)
        if dL > 1e-9:
            improved += 1
            total_score_delta += dScore
            print(f"  [WIN] n={n}: L {float(L_init):.9f} -> {float(new_L):.9f} (-{dL:.9f}, score {dScore:+.9f}) | {' -> '.join(trace)}")
        else:
            print(f"  [WALL] n={n}: L={float(L_init):.9f} | {' -> '.join(trace)}")

    print(f"\nSquares Tree Test ({time.perf_counter()-t0:.2f}s): {improved}/{len(test_ns)} improved | Score: {base_score:.9f} -> {base_score + total_score_delta:.9f} (delta={total_score_delta:+.9f})")
