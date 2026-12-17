"""
study4_active_cluster_relaxer.py
Monotonic Gauss-Seidel Active-Cluster Relaxer + Bidirectional Container Breathe:
  - Exact SAT minimum-penetration axis (ux, uy) and contact-normal push
    accumulation across all active neighbors + container walls.
  - Monotonic line-search (alpha in [1, 1/2, 1/4, 1/8]) guarantees local Phi_i
    never spikes, avoiding Jacobi ping-pong oscillation.
  - Container L breathes open (target_L + 0.30) and squeezes back toward target_L.

UBP-compliant: pure Python stdlib, fractions.Fraction / int only, zero floats.
"""
from fractions import Fraction
from typing import List, Optional, Tuple

from study4_square_packing_engine import (
    ExactSquare,
    MR,
    packing_potential,
    square_half_extents,
)
from study4_packing_application import build_strip1_procedural
from study4_autonomous_relaxer import local_square_phi


def pair_sat_min_axis(a: ExactSquare, b: ExactSquare) -> Tuple[MR, MR, MR]:
    dx = b.x - a.x
    dy = b.y - a.y
    axes = [(a.c, a.s), (-a.s, a.c), (b.c, b.s), (-b.s, b.c)]
    half = MR.rat(Fraction(1, 2))
    best_gap: Optional[MR] = None
    best_u = (MR.rat(Fraction(1, 1)), MR.rat(Fraction(0, 1)))
    for ux, uy in axes:
        dot = dx * ux + dy * uy
        center_proj = dot.abs_mr()
        ra = ((a.c * ux + a.s * uy).abs_mr() + (-a.s * ux + a.c * uy).abs_mr()) * half
        rb = ((b.c * ux + b.s * uy).abs_mr() + (-b.s * ux + b.c * uy).abs_mr()) * half
        gap = center_proj - (ra + rb)
        if best_gap is None or (gap - best_gap).sign() > 0:
            best_gap = gap
            best_u = (ux, uy) if dot.sign() >= 0 else (-ux, -uy)
    assert best_gap is not None
    return best_gap, best_u[0], best_u[1]


def monotonic_gs_cluster(sqs: List[ExactSquare], box_L: MR, sweeps: int = 20) -> List[ExactSquare]:
    cur = sqs[:]
    n = len(cur)
    zero = MR.rat(Fraction(0, 1))
    for _ in range(sweeps):
        moved = False
        for i in range(n):
            sq = cur[i]
            xi, yi = sq.x.bracket(8)[0], sq.y.bracket(8)[0]
            nbrs = [
                j for j in range(n)
                if j != i and abs(xi - cur[j].x.bracket(8)[0]) <= 2 and abs(yi - cur[j].y.bracket(8)[0]) <= 2
            ]
            phi_i, v_i = local_square_phi(i, cur, box_L, nbrs)
            if v_i == 0:
                continue
            dx = dy = zero
            hx, hy = square_half_extents(sq)
            if (hx - sq.x).sign() > 0:
                dx = dx + (hx - sq.x)
            if (sq.x + hx - box_L).sign() > 0:
                dx = dx - (sq.x + hx - box_L)
            if (hy - sq.y).sign() > 0:
                dy = dy + (hy - sq.y)
            if (sq.y + hy - box_L).sign() > 0:
                dy = dy - (sq.y + hy - box_L)
            for j in nbrs:
                gap, ux, uy = pair_sat_min_axis(sq, cur[j])
                if gap.sign() < 0:
                    pen = -gap
                    dx = dx - ux * pen
                    dy = dy - uy * pen
            for alpha in (Fraction(1, 1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)):
                am = MR.rat(alpha)
                cand = ExactSquare(sq.x + dx * am, sq.y + dy * am, sq.c, sq.s)
                tr = cur[:]
                tr[i] = cand
                pn, _ = local_square_phi(i, tr, box_L, nbrs)
                if (pn - phi_i).sign() < 0:
                    cur[i] = cand
                    moved = True
                    break
        if not moved:
            break
    return cur


if __name__ == "__main__":
    sqs, _, _ = build_strip1_procedural(4)
    sqs[0] = ExactSquare.upright(MR.rat(Fraction(3, 4)), MR.rat(Fraction(3, 4)))
    sqs.append(ExactSquare.upright(MR.rat(Fraction(41, 10)), MR.rat(Fraction(41, 10))))

    phi0, v0 = packing_potential(sqs, MR.rat(Fraction(49, 10)))
    print(f"BEFORE: viol={v0}, phi~{float(phi0.bracket(12)[0]):.6f}")

    cur_L = MR.rat(Fraction(52, 10))
    cur = monotonic_gs_cluster(sqs, cur_L, sweeps=20)
    for cand_L_f in [Fraction(51, 10), Fraction(50, 10), Fraction(49, 10)]:
        cand_L = MR.rat(cand_L_f)
        cur = monotonic_gs_cluster(cur, cand_L, sweeps=20)
    phi_end, v_end = packing_potential(cur, MR.rat(Fraction(49, 10)))
    print(f"AFTER (Monotonic GS + Container Breathe 5.20->4.90): viol={v_end}, phi~{float(phi_end.bracket(12)[0]):.6f}")

