#!/usr/bin/env python3
"""ph_core.py -- exact-arithmetic core of the phantom-hunt certificate pipeline.

Everything here runs over Q (fractions.Fraction).  No floating-point value is
ever trusted for a certificate claim; floats appear only inside the LP search,
whose output is re-built exactly before any claim is made.

Conventions (identical to the study's eq:laguerre / eq:lagft):
    f(x)   = e^{-pi*beta*|x|^2} * U(2*pi*beta*|x|^2),
    U(t)   = sum_j a_j L_j^(al)(t),            al = d/2 - 1,
    fhat(y)= beta^{-d/2} * e^{-pi*|y|^2/beta} * V(2*pi*|y|^2/beta),
    V(t)   = sum_j (-1)^j a_j L_j^(al)(t).

Sign conditions, in the rational variable t only:
    f  <= 0 off |x| >= r   <=>  U(t) <= 0 for t >= 2*pi*beta*r^2,
    fhat <= 0 off |y| >= s <=>  V(u) <= 0 for u >= 2*pi*s^2/beta.
Since 2*pi*beta*r^2 is irrational, we certify the STRONGER rational condition
    U(t) <= 0 for t >= T_p  with  T_p in Q, T_p <= 2*pi*beta*r^2,
and likewise T_q in Q, T_q <= 2*pi*s^2/beta.  The bound then reads
    Delta <= (s/r)^d * f(0)/fhat(0) = beta^d * (T_q/T_p)^{d/2} / V(0)
(with f(0) = U(0) normalised to 1), an exact algebraic number: its square
    Delta^2 <= beta^{2d} (T_q/T_p)^d / V(0)^2   is in Q.

Structured certificates (protocol step 3): U is built as
    U(t) = -(t - T_p)^2 * G(t),   G in Q[t],
so the boundary contact at T_p is an EXACT double root and
    U <= 0 on [T_p, oo)  <=>  G >= 0 on [T_p, oo).
V carries an exact double root at T_q by linear constraint.  The Sturm
certifier therefore verifies G > 0 on [T_p, oo) and V < 0 on (T_q, oo),
admitting (indeed enforcing) even-multiplicity contacts -- exactly the
"sharp-style interpolating polynomials" the first sortie's certifier
excluded.
"""
from fractions import Fraction as F
from math import gcd

# ---------------------------------------------------------------- poly ring Q[t]

def _trim(p):
    """strip trailing zeros of a coefficient list (ascending powers)."""
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def padd(p, q):
    n = max(len(p), len(q))
    return _trim([ (p[i] if i < len(p) else F(0)) + (q[i] if i < len(q) else F(0))
                   for i in range(n) ])


def pneg(p):
    return [ -c for c in p ]


def psub(p, q):
    return padd(p, pneg(q))


def pmul(p, q):
    if not p or not q:
        return []
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] += a * b
    return _trim(out)


def pscale(p, c):
    return [ c * a for a in p ]


def pderiv(p):
    return _trim([ i * p[i] for i in range(1, len(p)) ])


def peval(p, x):
    """Horner at rational x."""
    acc = F(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def pp_primitive(p):
    """scale so coefficients are integers with gcd(numerators)=1 pattern.

    Returns a rational polynomial proportional to p with coprime integer
    coefficients (sign preserved)."""
    p = _trim(p)
    if not p:
        return p
    num_g = 0
    den_l = 1
    for c in p:
        if c != 0:
            num_g = gcd(num_g, abs(c.numerator))
            den_l = den_l * c.denominator // gcd(den_l, c.denominator)
    if num_g == 0:
        return p
    k = F(den_l, num_g)
    return pscale(p, k)


def pdivmod(p, q):
    """polynomial division over Q; returns (quot, rem)."""
    p = _trim(list(p)); q = _trim(list(q))
    assert q, "division by zero polynomial"
    if not p:
        return [], []
    quot = [F(0)] * (len(p) - len(q) + 1)
    rem = list(p)
    lcv = q[-1]
    while True:
        rem = _trim(rem)
        if not rem or len(rem) < len(q):
            break
        shift = len(rem) - len(q)
        c = rem[-1] / lcv
        quot[shift] = c
        for i in range(len(q)):
            rem[shift + i] -= c * q[i]
    return _trim(quot), _trim(rem)


def pmonic(p):
    p = _trim(p)
    if not p:
        return None, F(0)
    lc = p[-1]
    return [ c / lc for c in p ], lc


def pgcd(p, q):
    """monic gcd over Q.

    Sortie-3 fix: normalise both inputs and every remainder to primitive
    integer polynomials inside the Euclidean loop.  Without this, the
    remainder coefficient bit-sizes explode at the sortie-3 degrees
    (m = 23..39, dyadic x Laguerre rationals) and the square-free part of
    the Sturm chain becomes the pipeline's wall."""
    p = _trim(list(p)); q = _trim(list(q))
    p = pp_primitive(p); q = pp_primitive(q)
    while q:
        _, r = pdivmod(p, q)
        r = pp_primitive(_trim(r))
        p, q = q, r
    m, _ = pmonic(p)
    return m if m is not None else []


def psqfree(p):
    """square-free part p / gcd(p, p'), monic."""
    d = pderiv(p)
    g = pgcd(p, d)
    if not g:
        return p
    q, r = pdivmod(p, g)
    assert not r, "gcd division failed"
    return q


def pdivexact(p, q):
    quot, rem = pdivmod(p, q)
    assert not rem, "division not exact"
    return quot

# ---------------------------------------------------------------- Laguerre basis

def laguerre_coeffs(j, alpha):
    """ascending rational coefficients of L_j^(alpha)(t), alpha rational.

    L_j^(alpha)(t) = sum_{i=0}^{j} (-1)^i binom(j+alpha, j-i) t^i / i!.
    """
    assert isinstance(alpha, F)
    out = []
    for i in range(j + 1):
        m = j - i
        c = F(1)
        for k in range(m):                       # prod (j+alpha-k)
            c *= (F(j) + alpha - F(k))
        for k in range(1, m + 1):                # / (j-i)!
            c /= F(k)
        fact_i = F(1)
        for k in range(1, i + 1):                # / i!
            fact_i *= F(k)
        out.append(c * ((-1) ** i) / fact_i)
    return _trim(out)


def laguerre_basis(m, alpha):
    return [ laguerre_coeffs(j, alpha) for j in range(m + 1) ]


def from_laguerre(a, alpha):
    """sum_j a_j L_j^(alpha)(t) as ascending monomial coeffs."""
    acc = []
    for j, aj in enumerate(a):
        if aj == 0:
            continue
        acc = padd(acc, pscale(laguerre_coeffs(j, alpha), aj))
    return acc


def to_laguerre(u, alpha):
    """monomial -> Laguerre coefficients (exact triangular solve)."""
    m = len(u) - 1
    rows = laguerre_basis(m, alpha)
    a = [F(0)] * (m + 1)
    rem = list(u) + [F(0)] * max(0, m + 1 - len(u))
    for j in range(m, -1, -1):
        lead = rows[j][j]
        aj = rem[j] / lead
        a[j] = aj
        if aj != 0:
            rem = psub(rem, pscale(rows[j], aj))
            # psub trims trailing zeros; structured inputs (e.g. the even
            # sector's vanishing top coefficients) can cancel rem down
            # below the next index.  Pad back -- pure zero extension,
            # exact-arithmetic neutral.
            if len(rem) < m + 1:
                rem = rem + [F(0)] * (m + 1 - len(rem))
    assert all(c == 0 for c in rem), "to_laguerre mismatch"
    return a

# ---------------------------------------------------------------- Sturm engine

def _sturm_chain(p):
    """Sturm chain of the square-free polynomial p (ascending lists)."""
    p = pp_primitive(psqfree(p))
    chain = [p, pp_primitive(pderiv(p))]
    while True:
        _, r = pdivmod(chain[-2], chain[-1])
        r = _trim(r)
        if not r:
            break
        chain.append(pp_primitive(pneg(r)))
        if len(chain) > 300:
            raise RuntimeError("sturm chain runaway")
    return chain


def _signs_at(chain, x):
    out = []
    for p in chain:
        v = peval(p, x)
        if v != 0:
            out.append(1 if v > 0 else -1)
    return out


def _variations(sig):
    v = 0
    last = None
    for s in sig:
        if last is not None and s != last:
            v += 1
        last = s
    return v


def _signs_at_inf(chain):
    out = []
    for p in chain:
        p = _trim(p)
        if not p:
            continue
        out.append(1 if p[-1] > 0 else -1)
    return out


def count_roots_open(p, lo, hi=None):
    """count DISTINCT real roots of p in (lo, hi); hi=None means +infinity.

    Requires peval(p, lo) != 0 when lo is not None, and peval(p, hi) != 0.
    """
    chain = _sturm_chain(p)
    va = _variations(_signs_at(chain, lo))
    vb = _variations(_signs_at_inf(chain)) if hi is None \
        else _variations(_signs_at(chain, hi))
    return va - vb

# ---------------------------------------------------------------- certifier

def certify_positive_halfline(g, T):
    """verify G(t) > 0 for all t >= T (T rational).  G(T) must be > 0."""
    g = _trim(list(g))
    if not g:
        return False, {"why": "zero polynomial"}
    gT = peval(g, T)
    if gT <= 0:
        return False, {"why": f"G(T) = {float(gT):.3e} <= 0"}
    n = count_roots_open(g, T)
    if n != 0:
        return False, {"why": f"{n} distinct roots of G in (T, oo)"}
    return True, {"G_T": str(gT), "roots_beyond_T": 0}


def certify_dual_halfline(v, Tq):
    """verify V(u) <= 0 for u >= Tq, with V(Tq) = V'(Tq) = 0 (structural).

    Divide V by (u - Tq)^2 exactly; the quotient W must be < 0 on [Tq, oo).
    """
    v = _trim(list(v))
    if not v:
        return False, {"why": "zero polynomial"}
    sq = pmul([F(-Tq), F(1)], [F(-Tq), F(1)])    # (u-Tq)^2
    w, rem = pdivmod(v, sq)
    if _trim(rem):
        return False, {"why": "V does not vanish to order >= 2 at Tq"}
    wT = peval(w, Tq)
    if wT >= 0:
        return False, {"why": f"W(Tq) = {float(wT):.3e} >= 0 (touch from above)"}
    n = count_roots_open(w, Tq)
    if n != 0:
        return False, {"why": f"{n} distinct roots of W in (Tq, oo)"}
    return True, {"W_Tq": str(wT), "roots_beyond_Tq": 0}


def multiplicity_audit(p, xi):
    """exact multiplicity of root xi and sign of the leading Taylor coefficient."""
    p = _trim(list(p))
    mult = 0
    rem = list(p)
    lin = [F(-xi), F(1)]
    while True:
        q, r = pdivmod(rem, lin)
        if _trim(r):
            break
        rem = q
        mult += 1
        if mult > 200:
            raise RuntimeError("multiplicity runaway")
    tay = peval(rem, xi) if _trim(rem) else F(0)
    return mult, tay

# ---------------------------------------------------------------- exact bound

def bound_square(d, beta, T_p, T_q, V0):
    """Delta <= beta^d (T_q/T_p)^{d/2} / V(0);  returns Delta^2 in Q."""
    return (F(beta) ** (2 * d)) * (F(T_q) / F(T_p)) ** d / (F(V0) ** 2)

# ---------------------------------------------------------------- grids

def make_grid(lo, hi, n_fine=40, n_coarse=200):
    """exact rational grid on [lo, hi]: one dense layer near lo, one squared
    layer over the span.  All points exact Fractions."""
    lo = F(lo); hi = F(hi)
    if hi <= lo:
        return [lo]
    pts = []
    span = hi - lo
    for i in range(0, n_fine + 1):
        pts.append(lo + span * F(i, 8 * n_fine))
    for i in range(0, n_coarse + 1):
        w = F(i, n_coarse)
        pts.append(lo + span * w * w)
    return sorted(set(p for p in pts if lo <= p <= hi))
