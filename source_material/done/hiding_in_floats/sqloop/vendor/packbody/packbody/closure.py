"""Exact propagation of a gain to other n, working directly on rational
certificates: removing squares keeps the side; wrapping a unit L-strip adds 1
to the side and makes room for 2*floor(side)+1 more squares."""
import math
from fractions import Fraction as F

from .certify import DEN, _square, check


def _make(squares):
    ok, side, msg = check(squares)
    if not ok:
        raise ValueError("propagated certificate failed: " + msg)
    ceil15 = -((-side.numerator * DEN) // side.denominator)
    return {"n": len(squares), "side_upper_bound": "%d.%015d" % divmod(ceil15, DEN), "side_exact": str(side),
            "squares_x_y_tanhalf": [[str(v) for v in q] for q in squares]}


def _squares(cert):
    return [tuple(F(v) for v in q) for q in cert["squares_x_y_tanhalf"]]


def removed(cert, m):
    return _make(_squares(cert)[:m])


def l_strip(cert, m):
    sq = _squares(cert)
    pts = [p for q in sq for p in _square(*q)[4]]
    x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
    sq = [(x - x0, y - y0, t) for x, y, t in sq]
    S = F(cert["side_exact"])
    k, h, zero = math.floor(S), F(1, 2), F(0)
    new = [(i + h, S + h, zero) for i in range(k)] + [(S + h, j + h, zero) for j in range(k)] + [(S + h, S + h, zero)]
    extra = m - len(sq)
    if not 0 < extra <= len(new):
        raise ValueError("the strip cannot supply that many squares")
    return _make(sq + new[:extra])


def propagate(sides, improved, noise=1e-7):
    """sides: {n: best known side}; improved: {n: certificate}.
    Returns {m: (certificate, how)} for every other n the improvements also lower."""
    best = dict(sides)
    certs, out = dict(improved), {}
    for n, c in improved.items():
        best[n] = min(best[n], float(c["side_upper_bound"]))
    queue = sorted(improved)
    while queue:
        n = queue.pop(0)
        L = float(certs[n]["side_upper_bound"])
        k = int(math.floor(L))
        cand = [(m, L, "remove", "%d square(s) removed from n=%d" % (n - m, n)) for m in range(1, n)]
        cand += [(m, L + 1, "strip", "unit L-strip on n=%d" % n) for m in range(n + 1, n + 2 * k + 2)]
        for m, side, kind, how in cand:
            if m in best and side < best[m] - noise:
                c = (removed if kind == "remove" else l_strip)(certs[n], m)
                best[m] = float(c["side_upper_bound"]); certs[m] = c; out[m] = (c, how); queue.append(m)
    return out
