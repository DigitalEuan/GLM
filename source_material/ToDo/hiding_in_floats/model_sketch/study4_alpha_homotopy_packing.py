"""
study4_alpha_homotopy_packing.py
Base-Substrate Zero-Overlap Homotopy (alpha(t) -> 1) + Exact Jelly-Gap Repulsion:
  - Squares start at side alpha(0) < 1 where Phi_alpha == 0 (zero overlap).
  - At each tick, exact jelly-gap repulsion moves squares strictly inside the
    Phi_alpha == 0 feasible region to maximize their minimum SAT clearance g_min.
  - Then alpha(t) grows toward 1 via exact rational steps / bisection, never
    entering an overlapping state (no tunneling, no arbitrary spinor hacks).

UBP-compliant: pure Python stdlib, fractions.Fraction / int only, zero floats.
"""
from fractions import Fraction
from typing import List, Optional, Tuple

from study4_square_packing_engine import (
    ExactSquare,
    MR,
    square_half_extents,
)
from study4_packing_application import build_strip1_procedural
from study4_active_cluster_relaxer import pair_sat_min_axis


def scaled_pair_gap(a: ExactSquare, b: ExactSquare, alpha: Fraction) -> Tuple[MR, MR, MR]:
    """Return (gap_alpha, ux, uy) for squares of side `alpha`."""
    dx = b.x - a.x
    dy = b.y - a.y
    axes = [(a.c, a.s), (-a.s, a.c), (b.c, b.s), (-b.s, b.c)]
    half_a = MR.rat(alpha / 2)
    best_gap: Optional[MR] = None
    best_u = (MR.rat(Fraction(1, 1)), MR.rat(Fraction(0, 1)))
    for ux, uy in axes:
        dot = dx * ux + dy * uy
        center_proj = dot.abs_mr()
        ra = ((a.c * ux + a.s * uy).abs_mr() + (-a.s * ux + a.c * uy).abs_mr()) * half_a
        rb = ((b.c * ux + b.s * uy).abs_mr() + (-b.s * ux + b.c * uy).abs_mr()) * half_a
        gap = center_proj - (ra + rb)
        if best_gap is None or (gap - best_gap).sign() > 0:
            best_gap = gap
            best_u = (ux, uy) if dot.sign() >= 0 else (-ux, -uy)
    assert best_gap is not None
    return best_gap, best_u[0], best_u[1]


def min_clearance_for_square(i: int, sqs: List[ExactSquare], box_L: MR, alpha: Fraction, nbrs: List[int]) -> MR:
    sq = sqs[i]
    hx, hy = square_half_extents(sq)
    am = MR.rat(alpha)
    hx_a, hy_a = hx * am, hy * am
    best = sq.x - hx_a
    for c in (box_L - hx_a - sq.x, sq.y - hy_a, box_L - hy_a - sq.y):
        if (c - best).sign() < 0:
            best = c
    for j in nbrs:
        gap, _, _ = scaled_pair_gap(sq, sqs[j], alpha)
        if (gap - best).sign() < 0:
            best = gap
    return best


def global_min_clearance(sqs: List[ExactSquare], box_L: MR, alpha: Fraction) -> MR:
    n = len(sqs)
    best: Optional[MR] = None
    xs = [sq.x.bracket(8)[0] for sq in sqs]
    ys = [sq.y.bracket(8)[0] for sq in sqs]
    for i in range(n):
        nbrs = [j for j in range(n) if j != i and abs(xs[i] - xs[j]) <= 2 and abs(ys[i] - ys[j]) <= 2]
        c = min_clearance_for_square(i, sqs, box_L, alpha, nbrs)
        if best is None or (c - best).sign() < 0:
            best = c
    assert best is not None
    return best


def jelly_maximize_clearance(sqs: List[ExactSquare], box_L: MR, alpha: Fraction, sweeps: int = 8) -> List[ExactSquare]:
    """Move each square strictly within Phi_alpha == 0 to maximize its local minimum clearance g_min."""
    cur = sqs[:]
    n = len(cur)
    zero = MR.rat(Fraction(0, 1))
    margin = MR.rat(Fraction(1, 2))
    for _ in range(sweeps):
        moved = False
        xs = [sq.x.bracket(8)[0] for sq in cur]
        ys = [sq.y.bracket(8)[0] for sq in cur]
        for i in range(n):
            sq = cur[i]
            nbrs = [j for j in range(n) if j != i and abs(xs[i] - xs[j]) <= 2 and abs(ys[i] - ys[j]) <= 2]
            g0 = min_clearance_for_square(i, cur, box_L, alpha, nbrs)
            # Compute jelly-pressure direction away from tightest walls/neighbors
            hx, hy = square_half_extents(sq)
            am = MR.rat(alpha)
            hx_a, hy_a = hx * am, hy * am
            dx = dy = zero
            for w_gap, wx, wy in [
                (sq.x - hx_a, MR.rat(1), zero),
                (box_L - hx_a - sq.x, MR.rat(-1), zero),
                (sq.y - hy_a, zero, MR.rat(1)),
                (box_L - hy_a - sq.y, zero, MR.rat(-1)),
            ]:
                if (margin - w_gap).sign() > 0:
                    w = margin - w_gap
                    dx = dx + wx * w
                    dy = dy + wy * w
            for j in nbrs:
                gap, ux, uy = scaled_pair_gap(sq, cur[j], alpha)
                if (margin - gap).sign() > 0:
                    w = margin - gap
                    dx = dx - ux * w
                    dy = dy - uy * w
            if dx.is_zero() and dy.is_zero():
                continue
            for step in (Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 32)):
                sm = MR.rat(step)
                cand = ExactSquare(sq.x + dx * sm, sq.y + dy * sm, sq.c, sq.s)
                tr = cur[:]
                tr[i] = cand
                g1 = min_clearance_for_square(i, tr, box_L, alpha, nbrs)
                if (g1 - g0).sign() > 0:
                    cur[i] = cand
                    xs[i] = cand.x.bracket(8)[0]
                    ys[i] = cand.y.bracket(8)[0]
                    moved = True
                    break
        if not moved:
            break
    return cur


def homotopy_grow_alpha(sqs: List[ExactSquare], box_L: MR, alpha_start: Fraction) -> Tuple[List[ExactSquare], Fraction]:
    """Grow square side alpha -> 1 while preserving Phi_alpha == 0 at every tick!"""
    cur = sqs[:]
    assert global_min_clearance(cur, box_L, alpha_start).sign() >= 0, "Initial alpha_start must be Phi==0!"
    alpha = alpha_start
    for step in (Fraction(1, 8), Fraction(1, 16), Fraction(1, 32), Fraction(1, 64), Fraction(1, 128)):
        while alpha < Fraction(1, 1):
            cur = jelly_maximize_clearance(cur, box_L, alpha, sweeps=6)
            nxt_a = min(Fraction(1, 1), alpha + step)
            if global_min_clearance(cur, box_L, nxt_a).sign() >= 0:
                alpha = nxt_a
            else:
                break
        if alpha == Fraction(1, 1):
            break
    return cur, alpha


if __name__ == "__main__":
    # Grid 1: Perturbed n = 5 in L5 = 2 + sqrt(2)/2
    half = MR.rat(Fraction(1, 2))
    L5 = MR.rat(Fraction(2, 1)) + MR.sqrt2(Fraction(1, 2))
    sqs5 = [
        ExactSquare.upright(half + MR.rat(Fraction(1, 4)), half + MR.rat(Fraction(1, 4))),
        ExactSquare.upright(L5 - half - MR.rat(Fraction(1, 8)), half),
        ExactSquare.upright(half, L5 - half - MR.rat(Fraction(1, 8))),
        ExactSquare.upright(L5 - half, L5 - half),
        ExactSquare.deg45(L5 * half - MR.rat(Fraction(1, 4)), L5 * half),
    ]
    _, a5 = homotopy_grow_alpha(sqs5, L5, Fraction(1, 2))
    print(f"Grid 1 (perturbed n=5 at L5): alpha reached = {a5} (~{float(a5):.6f}), Phi_alpha==0!")

    # Grid 2: Perturbed 18-sq Strip1(4)+1 in L = 4.90 (previously stalled at viol=3->2!)
    sqs18, _, _ = build_strip1_procedural(4)
    L49 = MR.rat(Fraction(49, 10))
    sqs18[0] = ExactSquare.upright(MR.rat(Fraction(3, 4)), MR.rat(Fraction(3, 4)))
    sqs18.append(ExactSquare.upright(MR.rat(Fraction(41, 10)), MR.rat(Fraction(41, 10))))
    # Find starting alpha_start <= 1 where Phi == 0
    a0 = Fraction(1, 2)
    while global_min_clearance(sqs18, L49, a0).sign() < 0:
        a0 = a0 / 2
    _, a18 = homotopy_grow_alpha(sqs18, L49, a0)
    print(f"Grid 2 (perturbed n=18 at L=4.90): alpha_start={a0} -> alpha reached = {a18} (~{float(a18):.6f}), Phi_alpha==0!")

    # Grid 3: Perturbed Strip1(3) (n=10, K=4) in L = 3 + sqrt(2)/2
    sqs10, L10, _ = build_strip1_procedural(3)
    sqs10[0] = ExactSquare.upright(sqs10[0].x + MR.rat(Fraction(1, 8)), sqs10[0].y + MR.rat(Fraction(1, 8)))
    a0_10 = Fraction(3, 4)
    while global_min_clearance(sqs10, L10, a0_10).sign() < 0:
        a0_10 = a0_10 / 2
    _, a10 = homotopy_grow_alpha(sqs10, L10, a0_10)
    print(f"Grid 3 (perturbed n=10 at L=3+sqrt(2)/2): alpha_start={a0_10} -> alpha reached = {a10} (~{float(a10):.6f}), Phi_alpha==0!")

