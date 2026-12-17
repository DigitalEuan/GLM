from fractions import Fraction
from math import gcd

def reduce_pair(n, d):
    g = gcd(abs(n), d)
    return (n//g, d//g) if g else (n, d)

def stern_brocot_bracket(x: Fraction, N: int):
    """Farey bracket [a/b, c/d] with height cap N. cb-ad=1, lo <= x <= hi.
    CLOSED bracket: x may sit on an endpoint (exact hit returns that endpoint
    as m_num/m_den). decide() applies strict endpoint polarity on top."""
    a,b,c,d = 0,1,1,0
    while True:
        m_num, m_den = a+c, b+d
        if m_den > N:
            return a,b,c,d
        if x.numerator*m_den == x.denominator*m_num:
            return a,b,m_num,m_den
        if x.numerator*m_den > x.denominator*m_num:
            a,b = m_num,m_den
        else:
            c,d = m_num,m_den

def farey_det(br):
    a,b,c,d = br
    return c*b - a*d

def interval_contains_interior_boundary(br, boundary: Fraction):
    a,b,c,d = br
    lo = Fraction(a,b) if b else None
    hi = Fraction(c,d) if d else None
    above_lo = (lo is None) or (boundary > lo)
    below_hi = (hi is None) or (boundary < hi)
    return above_lo and below_hi

def embed_m(n, d, m):
    """(n * d^-1) mod m; None if d not invertible mod m (split modulus:
    honest incompleteness, matching the README/anchor.py contract)."""
    if gcd(d, m) != 1:
        return None
    return (n % m) * pow(d, -1, m) % m

def reconstruct_mod(xhat, m, hb):
    """Rational reconstruction: any (n,d) with n = d*xhat mod m, 1<=d<=hb, |n|<=hb, gcd=1... None if none."""
    g0, x0 = m, 0
    g1, x1 = xhat % m, 1
    if g1 == 0:                       # xhat == 0 reconstructs the zero rational
        return (0, 1) if 1 <= hb else None
    while g1 > hb:
        q = g0 // g1
        g0, g1 = g1, g0 - q*g1
        x0, x1 = x1, x0 - q*x1
    if g1 == 0: return None
    # candidate n = g1 (positive) with d ≡ x1 (mod m)
    d0 = x1 % m
    if 1 <= d0 <= hb and g1 <= hb and gcd(g1, d0)==1 and g1 == (xhat % m)*d0 % m:
        return (g1, d0)
    d0 = (m - x1) % m
    if 1 <= d0 <= hb and g1 <= hb and gcd(g1, d0)==1 and (-g1) % m == (xhat % m)*d0 % m:
        return (-g1, d0)
    return None
