#!/usr/bin/env python3
"""ph_lattices.py -- GATE C: per-lattice Fourier (Poisson) verification of the
reproduced certificates, shell by shell.

For the lattice cases of the reproduction (Z scaled to min distance 2, the
hexagonal lattice A2 scaled to min distance 2, sqrt2 * D4, sqrt2 * E8) we
verify, at 40 significant digits, the FULL Poisson identity

    sum_{x in L} f(x)  =  (1/covol) sum_{y in L*} fhat(y),

with f the certificate function and fhat its transform as computed from the
dual polynomial (study eq:lagft).  Both sides are evaluated from EXACT shell
data (squared norm lambda, multiplicity c) via

    sum_{x in L} |x|^{2i} e^{-pi beta |x|^2}
        = sum_{(lam, c)} c * lam^i * e^{-pi beta lam},

so every datum entering the check is an exact integer or rational.  This is
the lattice-level companion of Gate A's basis-element symbolic proof: it
exercises the duality, the shell bookkeeping and the sign data in one shot.

The E8 shell counts are additionally cross-checked by direct enumeration of
the lattice vectors up to squared norm 12 against the Eisenstein formula
    #{x in E8 : |x|^2 = 2n} = 240 sigma_3(n).
"""
import os, sys, math
from fractions import Fraction as F

import mpmath as mp
mp.mp.dps = 40

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph_core import peval

# ---------------------------------------------------------------- shell data

def shells_Z_scaled(lmax):
    """2Z: |x|^2 = 4 m^2, multiplicity 2 (m >= 1)."""
    out = {}
    m = 1
    while 4 * m * m <= lmax:
        out[4 * m * m] = 2
        m += 1
    return out


def shells_Zdual_scaled(lmax):
    """(2Z)* = (1/2)Z: |y|^2 = m^2/4, multiplicity 2 (m >= 1)."""
    out = {}
    m = 1
    while F(m * m, 4) <= lmax:
        out[F(m * m, 4)] = 2
        m += 1
    return out


def shells_A2_scaled(lmax):
    """A2 scaled to min distance 2 (Gram [[4,2],[2,4]]): |x|^2 = 4(m^2+mn+n^2)."""
    out = {}
    R = int(math.isqrt(lmax // 4)) + 2
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            N = m * m + m * n + n * n
            lam = 4 * N
            if 0 < lam <= lmax:
                out[lam] = out.get(lam, 0) + 1
    return out


def shells_A2dual_scaled(lmax):
    """(A2-scaled)* : |y|^2 = (m^2 - mn + n^2)/3."""
    out = {}
    R = int(math.isqrt(3 * lmax)) + 2
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            N = m * m - m * n + n * n
            if N == 0:
                continue
            lam = F(N, 3)
            if lam <= lmax:
                out[lam] = out.get(lam, 0) + 1
    return out


def _book_1D(half=False):
    """1D book: {n^2 : count} for Z, or {(n+1/2)^2 key parts} handled separately.
    Returns dict mapping n -> count over a generous range (n^2 <= 1700)."""
    book = {}
    for n in range(-42, 43):
        if n * n <= 1800:
            book[n] = book.get(n, 0) + 1
    return book


def _conv4_z4(lmax_half):
    """4-fold convolution of Z shells, tracking (sum n_i^2, sum of parities).
    Returns dict {(sum_sq, parity): count} with sum_sq <= lmax_half."""
    book = {}
    for n, c in _book_1D().items():
        if n * n <= lmax_half:
            key = (n * n, n % 2)
            book[key] = book.get(key, 0) + c
    def conv(a, b):
        out = {}
        for (l1, p1), c1 in a.items():
            for (l2, p2), c2 in b.items():
                if l1 + l2 <= lmax_half:
                    key = (l1 + l2, (p1 + p2) % 2)
                    out[key] = out.get(key, 0) + c1 * c2
        return out
    b2 = conv(book, book)
    b4 = conv(b2, b2)
    return b4


def shells_D4_scaled(lmax):
    """sqrt2 * D4 = sqrt2 * {x in Z^4 : sum even}: |x|^2 = 2 sum n_i^2,
    over even-parity quadruples."""
    b4 = _conv4_z4(lmax // 2 + 1)
    out = {}
    for (ssq, par), c in b4.items():
        if par == 0 and 0 < 2 * ssq <= lmax:
            out[2 * ssq] = out.get(2 * ssq, 0) + c
    return out


def shells_D4dual_scaled(lmax):
    """(sqrt2 D4)* = (Z^4  u  (Z^4 + (1/2,..,1/2))) / sqrt2.
    Z^4 part: |y|^2 = (sum n^2)/2.
    Coset:    |y|^2 = (sum n_i^2 + sum n_i + 1)/2."""
    # ---- Z^4 part (keys are SQUARED norms n^2)
    book = {}
    for n, c in _book_1D().items():
        if n * n <= 2 * lmax + 1:
            book[n * n] = book.get(n * n, 0) + c
    def conv_plain(a, b, cap):
        out = {}
        for l1, c1 in a.items():
            for l2, c2 in b.items():
                if l1 + l2 <= cap:
                    out[l1 + l2] = out.get(l1 + l2, 0) + c1 * c2
        return out
    sh2 = conv_plain(book, book, 2 * lmax + 1)
    sh4 = conv_plain(sh2, sh2, 2 * lmax + 1)
    out = {}
    for ssq, c in sh4.items():
        lam = F(ssq, 2)
        if 0 < lam <= lmax:
            out[lam] = out.get(lam, 0) + c
    # ---- coset part: track (sum n_i^2, sum n_i) through 4-fold convolution
    book2 = {}
    for n, c in _book_1D().items():
        if n * n + n <= 2 * lmax:      # n^2+n is what enters lambda
            key = (n * n, n)
            book2[key] = book2.get(key, 0) + c
    def conv_pair(a, b, cap):
        o = {}
        for (s2a, s1a), c1 in a.items():
            for (s2b, s1b), c2 in b.items():
                if (s2a + s2b) + (s1a + s1b) <= 2 * lmax:
                    key = (s2a + s2b, s1a + s1b)
                    o[key] = o.get(key, 0) + c1 * c2
        return o
    p2 = conv_pair(book2, book2, 2 * lmax)
    p4 = conv_pair(p2, p2, 2 * lmax)
    for (s2v, s1v), c in p4.items():
        lam = F(s2v + s1v + 1, 2)
        if 0 < lam <= lmax:
            out[lam] = out.get(lam, 0) + c
    return out


def _sigma3(n):
    tot = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            tot += d ** 3
            if d != n // d:
                tot += (n // d) ** 3
        d += 1
    return tot


def shells_E8_scaled(lmax):
    """sqrt2 * E8: |x|^2 = 4n with #{x in E8 : |x|^2 = 2n} = 240 sigma_3(n)."""
    out = {}
    n = 1
    while 4 * n <= lmax:
        out[4 * n] = 240 * _sigma3(n)
        n += 1
    return out


def shells_E8dual_scaled(lmax):
    """(sqrt2 * E8)* = E8/sqrt2: |y|^2 = n (n >= 1), count 240 sigma_3(n)."""
    out = {}
    n = 1
    while n <= lmax:
        out[n] = 240 * _sigma3(n)
        n += 1
    return out


def enumerate_E8_unscaled(nmax):
    """directly enumerate unscaled E8 vectors with 0 < |x|^2 <= 2*nmax.
    E8 = {x in Z^8 or Z^8 + (1/2,...,1/2) : sum x_i even}.  Returns {2n: count}."""
    out = {}
    # integer part
    def rec_int(idx, sqsum, par, bound):
        if idx == 8:
            if par == 0 and sqsum > 0:
                out[sqsum] = out.get(sqsum, 0) + 1
            return
        hi = int(math.isqrt(bound - sqsum)) if bound > sqsum else 0
        for v in range(-hi, hi + 1):
            s = sqsum + v * v
            if s <= bound:
                rec_int(idx + 1, s, (par + v) % 2, bound)
    rec_int(0, 0, 0, 2 * nmax)
    # half-integer part: x = n + 1/2, |x|^2 = sum n^2 + sum n + 2,
    # parity: sum x_i = sum n_i + 4 even  <=>  sum n_i even
    def rec_half(idx, sqsum, lin, par, bound):
        # |x|^2 = sqsum + lin + 2 + sum_future (n+1/2)^2 >= sqsum + lin + 2
        if sqsum + lin + 2 > bound:
            return
        if idx == 8:
            lam = sqsum + lin + 2
            if par == 0 and 0 < lam <= bound:
                out[lam] = out.get(lam, 0) + 1
            return
        hi = int(math.isqrt(bound)) + 2
        for v in range(-hi, hi + 1):
            rec_half(idx + 1, sqsum + v * v, lin + v, (par + v) % 2, bound)
    rec_half(0, 0, 0, 0, 2 * nmax)
    return out


# ---------------------------------------------------------------- theta sums

def theta_weighted_sum(shells, tau, ipow):
    """sum_{(lam,c)} c * lam^ipow * e^{-tau lam} at 40 digits."""
    tot = mp.mpf(0)
    t = mp.mpf(tau)
    for lam, c in shells.items():
        if isinstance(lam, F):
            l = mp.mpf(lam.numerator) / mp.mpf(lam.denominator)
        else:
            l = mp.mpf(lam)
        tot += mp.mpf(c) * (l ** ipow) * mp.e ** (-t * l)
    return tot


def lattice_sum_f(shells, U, beta):
    """sum_{x in L} f(x)  with  f = e^{-pi beta |x|^2} U(2 pi beta |x|^2)."""
    two_pi_beta = 2 * mp.pi * mp.mpf(beta)
    tot = mp.mpf(0)
    for i, u in enumerate(U):
        if u == 0:
            continue
        tot += mp.mpf(u.numerator) / mp.mpf(u.denominator) * (two_pi_beta ** i) \
            * theta_weighted_sum(shells, mp.pi * mp.mpf(beta), i)
    return tot


def dual_sum_fhat(shells_dual, V, beta, d):
    """sum_{y in L*} fhat(y)  with
    fhat = beta^{-d/2} e^{-pi|y|^2/beta} V(2 pi |y|^2/beta)."""
    two_pi_over_beta = 2 * mp.pi / mp.mpf(beta)
    tot = mp.mpf(0)
    for i, v in enumerate(V):
        if v == 0:
            continue
        tot += mp.mpf(v.numerator) / mp.mpf(v.denominator) * (two_pi_over_beta ** i) \
            * theta_weighted_sum(shells_dual, mp.pi / mp.mpf(beta), i)
    return mp.mpf(beta) ** (-mp.mpf(d) / 2) * tot


LATTICES = {
    1: ("Z scaled to min distance 2", shells_Z_scaled, shells_Zdual_scaled, mp.mpf(2)),
    2: ("A2 scaled to min distance 2", shells_A2_scaled, shells_A2dual_scaled,
        mp.sqrt(mp.mpf(12))),
    4: ("sqrt2 * D4", shells_D4_scaled, shells_D4dual_scaled, mp.mpf(8)),
    8: ("sqrt2 * E8", shells_E8_scaled, shells_E8dual_scaled, mp.mpf(16)),
}


def run_poisson_check(d, cert, log, lmax_cap=320):
    name, sh, shd, covol = LATTICES[d]
    beta = float(cert["beta"])
    U, V = cert["U"], cert["V"]
    tau = mp.pi * mp.mpf(beta)
    lmax_eff = min(int(75 / float(tau)) + 40, lmax_cap)
    S = sh(lmax_eff)
    Sd = shd(lmax_eff)
    lhs = lattice_sum_f(S, U, beta)
    # origin contributions (lambda = 0 shells are excluded by the builders):
    #   x = 0:  f(0) = U(0)      y = 0:  fhat(0) = beta^{-d/2} V(0)
    U0 = U[0] if U and U[0] != 0 else mp.mpf(0)
    lhs = lhs + (mp.mpf(U0.numerator) / mp.mpf(U0.denominator) if isinstance(U0, F)
                 else mp.mpf(U0))
    V0m = mp.mpf(cert["V0"].numerator) / mp.mpf(cert["V0"].denominator)
    rhs_raw = dual_sum_fhat(Sd, V, beta, d) + mp.mpf(beta) ** (-mp.mpf(d) / 2) * V0m
    rhs = rhs_raw / covol
    err = abs(lhs - rhs) / max(mp.mpf(1), abs(lhs))
    ok = err < mp.mpf(10) ** (-22)
    f0 = mp.mpf(cert["U"][0].numerator) / mp.mpf(cert["U"][0].denominator) \
        if cert["U"] and cert["U"][0] != 0 else mp.mpf(0)
    chain_hi = lhs <= f0 + mp.mpf(10) ** (-18)
    log(f"  [C:{d}] {name}: shells |L|={len(S)} |L*|={len(Sd)} (lambda <= {lmax_eff})")
    log(f"      sum_L f       = {mp.nstr(lhs, 22)}")
    log(f"      sum_L* fhat/V = {mp.nstr(rhs, 22)}")
    log(f"      rel err       = {mp.nstr(err, 3)}  -> {'PASS' if ok else 'FAIL'}")
    log(f"      chain S1 <= f(0): {'PASS' if chain_hi else 'FAIL'}")
    return ok and chain_hi


def run_e8_crosscheck(log, nmax=6):
    log("  [C:x] E8 shell cross-enumeration vs 240 sigma_3(n):")
    enum = enumerate_E8_unscaled(nmax)
    ok = True
    for n in range(1, nmax + 1):
        formula = 240 * _sigma3(n)
        got = enum.get(2 * n, 0)
        o = (got == formula)
        ok &= o
        log(f"      |x|^2 = {2*n}: enumerated {got:>7d}  formula {formula:>7d}  "
            f"{'PASS' if o else 'FAIL'}")
    return ok
