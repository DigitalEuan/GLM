"""L4/ANCHOR expansion (D14): Hensel ladder m_{j+1} = m_j**2. Square anchors.

A square anchor is a pair (x, xhat_m) where x is an exact rational and xhat_m
is its residue embedding mod m: xhat_m = x mod m (via modular inverse of the
denominator).  The ladder m_{j+1} = m_j**2 doubles the modulo-class height per
level, so a fixed number of levels certifies congruence at heights that no
materialised expansion reaches (the paper's D9 point: precision is a budget,
modulus is a certificate).
"""
from fractions import Fraction
from math import gcd
from ..core.pirg_core import reduce_pair

def hensel_lift_level(m): return m*m

def congruent(x, xhat, m):
    """x = xhat (mod m) as rationals: m divides (x - xhat) when x.denominator
    is invertible mod m, i.e. m | (x.numerator - xhat * x.denominator).
    Integer % on Fractions is NOT divisibility; test the numerator instead."""
    return (x.numerator - xhat * x.denominator) % m == 0

def embed(x: Fraction, m: int):
    """x mod m as an integer residue; None if denominator not invertible mod m."""
    n, d = reduce_pair(x.numerator, x.denominator)
    g = gcd(d, m)
    if g != 1: return None
    return n * pow(d, -1, m) % m

class Anchor:
    def __init__(self, x: Fraction, m0: int):
        self.x = x
        self.levels = [m0]
        self.hats = [embed(x, m0)]   # None => split prime: honest incompleteness
    def lift(self):
        m = hensel_lift_level(self.levels[-1])
        self.levels.append(m)
        self.hats.append(embed(self.x, m))
        return m
    def certified_upto(self):
        """Largest level at which the embedding is defined (S3-auditable)."""
        return self.levels[self.hats.index(None)] if None in self.hats else self.levels[-1]
    def audit_S3(self, yhat, m):
        """Check claimed residue yhat against x at modulus m (spectral audit)."""
        xh = embed(self.x, m)
        return xh is not None and (xh - yhat) % m == 0
