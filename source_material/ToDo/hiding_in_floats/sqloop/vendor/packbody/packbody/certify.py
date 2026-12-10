#!/usr/bin/env python3
"""Exact certification (standard library only; no float enters a verdict).

A float state is converted once into rational data:
    t = tan(theta/2) in Q  ->  cos = (1-t^2)/(1+t^2), sin = 2t/(1+t^2)
so every square is exactly a unit square with rational corners.  Disjointness is
then decided by the separating axis theorem in Fraction arithmetic, and the box
side is the exact maximum extent.  A valid certificate proves  s(n) <= side.

    python3 -m packbody.certify cert.json [more.json ...]
"""
import json
import math
import sys
from fractions import Fraction as F

DEN = 10 ** 15


def _rat(x):
    return F(round(x * DEN), DEN)


def _square(x, y, t):
    d = 1 + t * t
    c, s = (1 - t * t) / d, 2 * t / d
    h = F(1, 2)
    pts = [(x + a * c - b * s, y + a * s + b * c) for a, b in ((h, h), (-h, h), (-h, -h), (h, -h))]
    return (x, y, c, s, pts)


def _separated(P, Q):
    """True iff some face of P or of Q has the whole other square on its far side."""
    h = F(1, 2)
    for A, B in ((P, Q), (Q, P)):
        x, y, c, s, _ = A
        for mx, my in ((c, s), (-s, c), (-c, -s), (s, -c)):
            if all(mx * (px - x) + my * (py - y) >= h for px, py in B[4]):
                return True
    return False


def check(squares):
    """squares: list of (x, y, t) Fractions.  Returns (ok, side, message)."""
    S = [_square(*q) for q in squares]
    # Two unit squares can only overlap if their centres are closer than sqrt(2)
    # < 3/2, so with exact integer buckets of width 3/2 only adjacent buckets matter.
    cells = {}
    for i, q in enumerate(S):
        kx, ky = math.floor(q[0] * F(2, 3)), math.floor(q[1] * F(2, 3))
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                for j in cells.get((kx + a, ky + b), ()):
                    dx, dy = q[0] - S[j][0], q[1] - S[j][1]
                    if dx * dx + dy * dy >= 2:      # circumcircles do not overlap
                        continue
                    if not _separated(S[j], q):
                        return False, None, "squares %d and %d overlap" % (j, i)
        cells.setdefault((kx, ky), []).append(i)
    xs = [p[0] for q in S for p in q[4]]
    ys = [p[1] for q in S for p in q[4]]
    return True, max(max(xs) - min(xs), max(ys) - min(ys)), "ok"


def certify(state, clearance=1e-12):
    """Turn a float state into a verified certificate dict (or raise)."""
    eps = clearance
    for _ in range(12):
        sq = []
        for x, y, a in state:
            a = math.remainder(float(a), math.pi / 2)   # squares are 90-degree symmetric
            sq.append((_rat(float(x) * (1 + eps)), _rat(float(y) * (1 + eps)), _rat(math.tan(a / 2))))
        ok, side, msg = check(sq)
        if ok:
            ceil15 = -((-side.numerator * DEN) // side.denominator)
            return {"n": len(sq),
                    "side_upper_bound": "%d.%015d" % divmod(ceil15, DEN),
                    "side_exact": str(side),
                    "squares_x_y_tanhalf": [[str(v) for v in q] for q in sq]}
        eps *= 10
    raise ValueError("could not certify: " + msg)


def verify_certificate(cert):
    sq = [tuple(F(v) for v in q) for q in cert["squares_x_y_tanhalf"]]
    if len(sq) != cert["n"]:
        return False, "square count differs from n"
    ok, side, msg = check(sq)
    if not ok:
        return False, msg
    if side > F(cert["side_exact"]) or side > F(cert["side_upper_bound"]):
        return False, "claimed side is smaller than the true extent"
    return True, "s(%d) <= %s verified exactly" % (cert["n"], cert["side_upper_bound"])


if __name__ == "__main__":
    bad = 0
    for path in sys.argv[1:]:
        with open(path) as fh:
            ok, msg = verify_certificate(json.load(fh))
        bad += not ok
        print(("PASS " if ok else "FAIL ") + path + ": " + msg)
    sys.exit(1 if bad or len(sys.argv) < 2 else 0)
