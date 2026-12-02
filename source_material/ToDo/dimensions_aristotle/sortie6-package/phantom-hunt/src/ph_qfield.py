#!/usr/bin/env python3
"""ph_qfield.py -- quadratic-field pinned-contact certificates (sortie 6).

The algebraic window on the pinned-contact (r, z) optimisation: contact
positions omega live in a REAL quadratic field K = Q(sqrt(s)), s > 1
squarefree, so the (r, z) geometry can move along algebraic directions
that no rational grid contains.  Everything is exact:

  * K-arithmetic: elements (a, b) meaning a + b*sqrt(s), a, b in Q.
  * the CE odd/even construction (ph_pinned.ce_build, paper p. 705) is
    re-solved over K: g = odd Laguerre part with root at 0 and double
    roots at the omegas (K-nullspace, dim 1 required); h = even part with
    double roots at the omegas and g + h doubly zero at T_p (K-square
    solve); U = h - g normalised to U(0) = 1; V = g + h so that V(0) = 1.
  * certification reduces to Q: a K-polynomial P = A + B*sqrt(s) has a
    real root at xi > 0  IFF  A(xi) = B(xi) = 0  (1 and sqrt(s) are
    Q-linearly independent), so the real roots of P are exactly the
    positive roots of gcd(A, B) over Q[t], counted by the pipeline's
    Sturm engine.  The SIGN of P at a rational point is exact by the
    comparison a^2  vs  s b^2.  The parity law's lenient admission
    carries over: the multiplicity of xi in P equals its multiplicity in
    h = gcd(A, B), so even-multiplicity admission is "sqfree(h) has no
    root in the region".

The bound is unchanged: bound^2 = beta^d / V(0)^2 = beta^d (V(0) = 1 by
construction, in Q).  A certificate at algebraic contacts with the SAME
bound^2 as its rational neighbour is exact evidence that the optimal face
is FLAT along that algebraic direction -- the six-way tie extending from
Q into Q(sqrt(s)) as geometry, not arithmetic accident.

No floats, no RNG, no hashing, no mpmath.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import os, sys, json, time
from fractions import Fraction as F
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph_core import (laguerre_coeffs, from_laguerre, padd, pmul, pscale,
                     pneg, peval, pdivmod, pderiv, _trim, count_roots_open,
                     pgcd, psqfree, multiplicity_audit)


# ---------------------------------------------------------------- K arithmetic

class K:
    """the real quadratic field Q(sqrt(s)); elements are (a, b) pairs."""

    def __init__(self, s):
        s = F(s)
        assert s > 0
        if s.denominator == 1 and s > 1:
            # squarefree normalisation of an integer radicand
            ss = int(s)
            sq, r = 1, 2
            while r * r <= ss:
                while ss % (r * r) == 0:
                    ss //= r * r
                    sq *= r
                r += 1
            self.s = F(ss)
            self.sqrt_int_part = sq
        else:
            self.s = s
            self.sqrt_int_part = 1

    def el(self, a, b=0):
        return (F(a), F(b))

    def add(self, x, y):
        return (x[0] + y[0], x[1] + y[1])

    def neg(self, x):
        return (-x[0], -x[1])

    def mul(self, x, y):
        return (x[0] * y[0] + self.s * x[1] * y[1],
                x[0] * y[1] + x[1] * y[0])

    def scale(self, x, c):
        c = F(c)
        return (x[0] * c, x[1] * c)

    def inv(self, x):
        d = x[0] * x[0] - self.s * x[1] * x[1]
        assert d != 0, "zero division in K"
        return (x[0] / d, -x[1] / d)

    def is_zero(self, x):
        return x[0] == 0 and x[1] == 0

    def sign(self, x):
        """exact sign of a + b*sqrt(s) (s > 1 squarefree)."""
        a, b = x
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        cmp = a * a - self.s * b * b
        if a > 0:                     # b < 0: a + b sqrt(s) > 0 iff a^2 > s b^2
            return (cmp > 0) - (cmp < 0)
        # a < 0, b > 0: positive iff s b^2 > a^2
        return (cmp < 0) - (cmp > 0)

    def conj(self, x):
        return (x[0], -x[1])


# --------------------------------------------------------- K-polynomial layer

def kpeval(k, p, x):
    """Horner evaluation of a K-coefficient polynomial at a K-point."""
    acc = k.el(0)
    for c in reversed(p):
        acc = k.add(k.mul(acc, x), c)
    return acc


def kpadd(k, p, q):
    n = max(len(p), len(q))
    out = []
    for i in range(n):
        a = p[i] if i < len(p) else k.el(0)
        b = q[i] if i < len(q) else k.el(0)
        out.append(k.add(a, b))
    return _ktrim(k, out)


def _ktrim(k, p):
    p = list(p)
    while p and k.is_zero(p[-1]):
        p.pop()
    return p


def kpscale(k, p, c):
    return [k.scale(x, c) for x in p]


def kpmul(k, p, q):
    if not p or not q:
        return []
    out = [k.el(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if k.is_zero(a):
            continue
        for j, b in enumerate(q):
            if k.is_zero(b):
                continue
            out[i + j] = k.add(out[i + j], k.mul(a, b))
    return _ktrim(k, out)


def kpderiv(k, p):
    return _ktrim(k, [k.scale(p[i], F(i)) for i in range(1, len(p))])


def kpdivmod(k, p, q):
    p = _ktrim(k, list(p)); q = _ktrim(k, list(q))
    assert q, "K division by zero polynomial"
    if not p:
        return [], []
    quot = [k.el(0)] * max(0, len(p) - len(q) + 1)
    rem = list(p)
    lcv = q[-1]
    lcvi = k.inv(lcv)
    while True:
        rem = _ktrim(k, rem)
        if not rem or len(rem) < len(q):
            break
        shift = len(rem) - len(q)
        c = k.mul(rem[-1], lcvi)
        quot[shift] = c
        for i in range(len(q)):
            rem[shift + i] = k.add(rem[shift + i], k.neg(k.mul(c, q[i])))
    return _ktrim(k, quot), _ktrim(k, rem)


def kparts(k, p):
    """split a K-polynomial into (A, B) with P = A + B*sqrt(s)."""
    A = [x[0] for x in p]
    B = [x[1] for x in p]
    return _trim(A), _trim(B)


# ------------------------------------------------------- K linear algebra

def _knullspace1(k, rows, n):
    """nullspace over K of a list of K-rows (length n); dim must be 1.
    Returns the (unique up to scale) null vector, or None."""
    M = [list(r) for r in rows]
    piv = []
    row = 0
    for col in range(n):
        sel = None
        for i in range(row, len(M)):
            if not k.is_zero(M[i][col]):
                sel = i
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = k.inv(M[row][col])
        M[row] = [k.mul(v, pv) for v in M[row]]
        for i in range(len(M)):
            if i != row and not k.is_zero(M[i][col]):
                f = M[i][col]
                M[i] = [k.add(M[i][j], k.neg(k.mul(f, M[row][j])))
                        for j in range(n)]
        piv.append(col)
        row += 1
        if row == len(M):
            break
    for i in range(row, len(M)):
        if all(k.is_zero(v) for v in M[i]):
            continue
        # inconsistent only matters for square systems; nullspace call
        # tolerates rank-deficiency by design
        break
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return None
    fc = free[0]
    v = [k.el(0)] * n
    v[fc] = k.el(1)
    for i, col in enumerate(piv):
        v[col] = k.neg(M[i][fc])
    return v


def _ksolve_square(k, rows, rhs, n):
    """solve a square K-system rows . x == rhs (Gauss over K)."""
    M = [list(r) + [b] for r, b in zip(rows, rhs)]
    for col in range(n):
        sel = None
        for i in range(col, n):
            if not k.is_zero(M[i][col]):
                sel = i
                break
        if sel is None:
            return None
        M[col], M[sel] = M[sel], M[col]
        pv = k.inv(M[col][col])
        M[col] = [k.mul(v, pv) for v in M[col]]
        for i in range(n):
            if i != col and not k.is_zero(M[i][col]):
                f = M[i][col]
                M[i] = [k.add(M[i][j], k.neg(k.mul(f, M[col][j])))
                        for j in range(n + 1)]
    return [M[i][n] for i in range(n)]


# ------------------------------------------------- the construction over K

def ce_build_K(kK, d, beta, T_p, omegas):
    """the CE odd/even construction with algebraic contacts omega in K."""
    t0 = time.time()
    beta, T_p = F(beta), F(T_p)
    omegas = [x if isinstance(x, tuple) else kK.el(x) for x in omegas]
    mz = len(omegas)
    mU = 4 * mz + 3
    alpha = F(d) / 2 - 1
    basis = [laguerre_coeffs(j, alpha) for j in range(mU + 1)]
    odd_idx = list(range(1, mU + 1, 2))
    even_idx = list(range(0, mU + 1, 2))
    one = kK.el(1)
    zero = kK.el(0)

    def ev(j, x):
        return kpeval(kK, [kK.el(c) for c in basis[j]], x)

    def evd(j, x):
        # d/dt of basis_j evaluated at the K-point x (note the shift:
        # the coefficient list [i*c_i] represents t*P'(t), so drop i=0)
        dp = [kK.el(c * F(i)) for i, c in enumerate(basis[j])][1:]
        return kpeval(kK, dp, x)

    # odd system: g(0) = 0, g(omega) = g'(omega) = 0
    orows = []
    orows.append([ev(j, kK.el(0)) for j in odd_idx])
    for om in omegas:
        orows.append([ev(j, om) for j in odd_idx])
        orows.append([evd(j, om) for j in odd_idx])
    a_odd = _knullspace1(kK, orows, len(odd_idx))
    if a_odd is None:
        return {"ok": False, "why": "odd system degenerate (nullspace != 1)"}
    g_polyK = [zero] * (mU + 1)
    for kk, j in enumerate(odd_idx):
        gj = a_odd[kk]
        if kK.is_zero(gj):
            continue
        for i in range(len(basis[j])):
            g_polyK[i] = kK.add(g_polyK[i],
                                kK.mul(kK.el(basis[j][i]), gj))
    g_polyK = _ktrim(kK, g_polyK)

    # even system: h(omega) = h'(omega) = 0; (g+h)(T_p) = (g+h)'(T_p) = 0
    erows, erhs = [], []
    tpK = kK.el(T_p)
    for om in omegas:
        erows.append([ev(j, om) for j in even_idx])
        erhs.append(zero)
        erows.append([evd(j, om) for j in even_idx])
        erhs.append(zero)
    erows.append([ev(j, tpK) for j in even_idx])
    erhs.append(kK.neg(kpeval(kK, g_polyK, tpK)))
    erows.append([evd(j, tpK) for j in even_idx])
    erhs.append(kK.neg(kpeval(kK, kpderiv(kK, g_polyK), tpK)))
    b_even = _ksolve_square(kK, erows, erhs, len(even_idx))
    if b_even is None:
        return {"ok": False, "why": "even system singular at these parameters"}
    h_polyK = [zero] * (mU + 1)
    for eidx, j in enumerate(even_idx):
        hj = b_even[eidx]
        if kK.is_zero(hj):
            continue
        for i in range(len(basis[j])):
            h_polyK[i] = kK.add(h_polyK[i],
                                kK.mul(kK.el(basis[j][i]), hj))
    h_polyK = _ktrim(kK, h_polyK)
    g_polyK = _ktrim(kK, g_polyK)

    # U = h - g normalised to U(0) = 1; V = g + h (V(0) = 1 automatically)
    UK = kpadd(kK, h_polyK, [kK.neg(c) for c in g_polyK])
    U0 = kpeval(kK, UK, kK.el(0))
    if kK.is_zero(U0):
        return {"ok": False, "why": "f(0) = 0"}
    U0i = kK.inv(U0)
    UK = [kK.mul(c, U0i) for c in UK]
    VK = kpadd(kK, g_polyK, h_polyK)
    VK = [kK.mul(c, U0i) for c in VK]
    UK = _ktrim(kK, UK)
    VK = _ktrim(kK, VK)

    # structural checks: V doubly zero at each omega and at T_p
    for om in list(omegas) + [tpK]:
        lin = [kK.neg(om), one]
        sq = kpmul(kK, lin, lin)
        _, rem = kpdivmod(kK, VK, sq)
        if _ktrim(kK, rem):
            return {"ok": False,
                    "why": "V does not vanish doubly at a contact"}
    return {"ok": True, "U": UK, "V": VK, "g": g_polyK, "h": h_polyK,
            "mU": mU, "mz": mz, "t_build": time.time() - t0}


# ------------------------------------------------------------- certifiers

def kcertify(kK, d, beta, T_p, built):
    """strict arbiter for the K-construction; exact, reduces to Q."""
    info = {}
    UK, VK = built["U"], built["V"]
    zero, one = kK.el(0), kK.el(1)
    U0 = kpeval(kK, UK, zero)
    V0 = kpeval(kK, VK, zero)
    if kK.sign(U0) <= 0:
        return False, {"why": "U(0) <= 0"}
    if kK.sign(V0) <= 0:
        return False, {"why": "V(0) <= 0"}
    if U0 != one or V0 != one:
        return False, {"why": "normalisation != 1"}
    # ---- V side: W = V / prod(t-omega)^2 / (t-T_p)^2 must be > 0 on [0, oo)
    W = list(VK)
    tpK = kK.el(T_p)
    for om in [kK.el(x) if not isinstance(x, tuple) else x
               for x in built.get("omegas", [])]:
        lin = [kK.neg(om), one]
        W, rem = kpdivmod(kK, W, kpmul(kK, lin, lin))
        if _ktrim(kK, rem):
            return False, {"why": "V not order-2 at omega"}
    lin = [kK.neg(tpK), one]
    W, rem = kpdivmod(kK, W, kpmul(kK, lin, lin))
    if _ktrim(kK, rem):
        return False, {"why": "V not order-2 at T_p"}
    A, B = kparts(kK, W)
    if not _trim(A) and not _trim(B):
        return False, {"why": "W zero"}
    # W(0) > 0 in K
    w0A = A[0] if len(A) > 0 else F(0)
    w0B = B[0] if len(B) > 0 else F(0)
    if kK.sign((w0A, w0B)) <= 0:
        return False, {"why": "W(0) <= 0"}
    lcA = A[-1] if _trim(A) else F(0)
    lcB = B[-1] if _trim(B) else F(0)
    if kK.sign((lcA, lcB)) <= 0:
        return False, {"why": "lc(W) <= 0"}
    h = pgcd(A, B) if _trim(A) and _trim(B) else []
    nW = count_roots_open(h, F(0)) if _trim(h) and len(_trim(h)) > 1 else 0
    if nW != 0:
        return False, {"why": f"W has {nW} distinct roots in (0, oo)"}
    info["W"] = {"W0": str(w0A) + "+" + str(w0B) + "*s^0.5",
                 "roots": 0}
    # ---- U side: Ubar = U / prod(t-omega)^2 must be <= 0 on [T_p, oo)
    Ubar = list(UK)
    for om in [kK.el(x) if not isinstance(x, tuple) else x
               for x in built.get("omegas", [])]:
        lin = [kK.neg(om), one]
        Ubar, rem = kpdivmod(kK, Ubar, kpmul(kK, lin, lin))
        if _ktrim(kK, rem):
            return False, {"why": "U not order-2 at omega"}
    Au, Bu = kparts(kK, Ubar)
    utA = peval(Au, T_p) if _trim(Au) else F(0)
    utB = peval(Bu, T_p) if _trim(Bu) else F(0)
    sT = kK.sign((utA, utB))
    if sT > 0:
        return False, {"why": f"Ubar(T_p) > 0"}
    hU = pgcd(Au, Bu) if _trim(Au) and _trim(Bu) else []
    nU = count_roots_open(hU, T_p) if _trim(hU) and len(_trim(hU)) > 1 else 0
    if nU != 0:
        return False, {"why": f"Ubar has {nU} distinct roots in (T_p, oo)"}
    info["U"] = {"U_T": str(utA) + "+" + str(utB) + "*s^0.5",
                 "roots": 0}
    return True, info


# ------------------------------------------------------------------ driver

def run_qcert(d, s, beta, T_p, omegas_alg, tag="", note=""):
    """one algebraic-contact certificate attempt; ledger row."""
    t0 = time.time()
    kK = K(s)
    row = {"tag": tag, "d": d, "s": str(kK.s),
           "beta": str(F(beta)), "T_p": str(F(T_p)),
           "omegas": [f"({x[0]})+({x[1]})*r{s}" for x in omegas_alg],
           "note": note, "engine": "sortie6 quadratic-field pinned contacts"}
    built = ce_build_K(kK, d, beta, T_p, omegas_alg)
    if not built.get("ok"):
        row.update({"ok": False, "why": built["why"],
                    "time": round(time.time() - t0, 1)})
        return row
    built["omegas"] = omegas_alg
    ok, info = kcertify(kK, d, beta, T_p, built)
    if not ok:
        row.update({"ok": False, "why": info.get("why", "")[:120],
                    "time": round(time.time() - t0, 1)})
        return row
    sq = F(beta) ** d                    # V(0) = 1 exactly
    from ph_pinned import exact_sqrt9
    row.update({"ok": True, "arbiter": "strict (K via gcd+Sturm)",
                "mU": built["mU"], "bound_square": str(sq),
                "bound9": exact_sqrt9(sq), "info": info,
                "t_build": round(built["t_build"], 1),
                "time": round(time.time() - t0, 1)})
    return row
