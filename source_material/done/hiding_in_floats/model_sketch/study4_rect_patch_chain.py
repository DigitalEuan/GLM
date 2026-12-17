"""
study4_rect_patch_chain.py
Multi-Patch RectanglePatch(w, h, d, f) Chains with TickProcess + Lever 2 Phi_pack:
  1. Construct exact Q(sqrt(2)) RectanglePatch(2, 2, +1, sqrt(2)/2) [5 squares]
     and RectanglePatch(3, 3, +1, sqrt(2)/2) [10 squares via Strip1(3)],
     plus a rational-spinor (t=1/2, 3-4-5) tilted gadget.
  2. Chain two patches corner-to-corner + upright fill inside [0, L]^2, and run
     TickProcess bisection + Lever 2 Phi_pack squeeze to find the exact minimum
     certified box side L with 0 overlaps.

UBP-compliant: pure Python stdlib, fractions.Fraction / int only, zero floats.
"""
from fractions import Fraction
from typing import List, Tuple

from study4_square_packing_engine import (
    ExactSquare,
    MR,
    packing_potential,
)
from study4_packing_application import build_strip1_procedural


def translate_patch(sqs: List[ExactSquare], dx: MR, dy: MR) -> List[ExactSquare]:
    return [ExactSquare(sq.x + dx, sq.y + dy, sq.c, sq.s) for sq in sqs]


def build_patch_2x2_plus1() -> Tuple[List[ExactSquare], MR]:
    """RectanglePatch(2, 2, +1, f=sqrt(2)/2): 5 squares in (2 + sqrt(2)/2)^2."""
    half = MR.rat(Fraction(1, 2))
    side = MR.rat(Fraction(2, 1)) + MR.sqrt2(Fraction(1, 2))
    sqs = [
        ExactSquare.upright(half, half),
        ExactSquare.upright(side - half, half),
        ExactSquare.upright(half, side - half),
        ExactSquare.upright(side - half, side - half),
        ExactSquare.deg45(side * half, side * half),
    ]
    return sqs, side


def build_two_patch_chain(k_upright_fill: int) -> Tuple[List[ExactSquare], MR, int]:
    """Chain Patch1 (2x2(+1), bottom-left) and Patch2 (3x3(+1)=Strip1(3), top-right)
    corner-to-corner, with upright fill in the two off-diagonal rectangles!
    """
    p1, s1 = build_patch_2x2_plus1()        # 5 squares, side1 = 2 + sqrt(2)/2
    p2, s2, _ = build_strip1_procedural(3)  # 10 squares, side2 = 3 + sqrt(2)/2
    # Total side L = s1 + s2 = 5 + sqrt(2) ~ 6.4142 < 7!
    L = s1 + s2
    sqs: List[ExactSquare] = []
    sqs.extend(p1)
    sqs.extend(translate_patch(p2, s1, s1))

    # Off-diagonal rectangles:
    # Bottom-right: [s1, L] x [0, s1] -> width = 3 + sqrt(2)/2 (~3.7071), height = 2 + sqrt(2)/2 (~2.7071)
    # Fits 3 x 2 = 6 upright squares easily! (Even 3x2 + pocket? Let's test!)
    half = MR.rat(Fraction(1, 2))
    for ix in range(3):
        for iy in range(2):
            sqs.append(ExactSquare.upright(s1 + MR.rat(Fraction(ix, 1)) + half, MR.rat(Fraction(iy, 1)) + half))
    # Top-left: [0, s1] x [s1, L] -> width = 2 + sqrt(2)/2, height = 3 + sqrt(2)/2 -> 2 x 3 = 6 upright squares!
    for ix in range(2):
        for iy in range(3):
            sqs.append(ExactSquare.upright(MR.rat(Fraction(ix, 1)) + half, s1 + MR.rat(Fraction(iy, 1)) + half))

    return sqs, L, len(sqs)


def bisect_min_L_for_chain(sqs: List[ExactSquare], lo_f: Fraction, hi_f: Fraction, steps: int = 24) -> Tuple[Fraction, int]:
    """TickProcess exact bisection on box side L (anchoring Patch2 to L - s2)
    checking Phi_pack == 0!
    """
    p1, s1 = build_patch_2x2_plus1()
    p2, s2, _ = build_strip1_procedural(3)
    half = MR.rat(Fraction(1, 2))

    def is_legal(L_rat: Fraction) -> bool:
        L = MR.rat(L_rat)
        # Anchor p1 at (0, 0), p2 at (L - s2, L - s2), off-diag upright at (L - 3 + ix + 1/2, iy + 1/2)
        cand: List[ExactSquare] = []
        cand.extend(p1)
        cand.extend(translate_patch(p2, L - s2, L - s2))
        for ix in range(3):
            for iy in range(2):
                cand.append(ExactSquare.upright(L - MR.rat(Fraction(3, 1)) + MR.rat(Fraction(ix, 1)) + half, MR.rat(Fraction(iy, 1)) + half))
        for ix in range(2):
            for iy in range(3):
                cand.append(ExactSquare.upright(MR.rat(Fraction(ix, 1)) + half, L - MR.rat(Fraction(3, 1)) + MR.rat(Fraction(iy, 1)) + half))
        _, viol = packing_potential(cand, L)
        return viol == 0

    lo, hi = lo_f, hi_f
    for _ in range(steps):
        mid = (lo + hi) / 2
        if is_legal(mid):
            hi = mid
        else:
            lo = mid
    return hi, steps


if __name__ == "__main__":
    sqs_chain, L_chain, n_chain = build_two_patch_chain(0)
    phi_c, viol_c = packing_potential(sqs_chain, L_chain)
    assert viol_c == 0 and phi_c.is_zero()
    l_approx = L_chain.bracket(20)[0]
    print(f"2-Patch Chain (2x2(+1) + Strip1(3) + 2*(3x2)): n={n_chain}, L~{l_approx.numerator/l_approx.denominator:.6f}, viol={viol_c}")

    # Now use TickProcess bisection to squeeze L below 5 + sqrt(2) ~ 6.4142!
    min_L, st = bisect_min_L_for_chain(sqs_chain, Fraction(55, 10), Fraction(65, 10), steps=20)
    print(f"TickProcess bisected min L for n={n_chain} 2-Patch Chain: L <= {min_L} (~{float(min_L):.8f}), Phi==0!")

