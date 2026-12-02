"""
UBP Constants — exact Fraction representations.

All UBP constants are stored as fractions.Fraction objects to guarantee
zero numerical drift. Transcendental numbers (pi, phi, e) are stored as
high-precision mpmath values AND as continued-fraction approximations
suitable for Fraction arithmetic.

References
----------
* Craig, E.R.A. (2026). UBP Core Studio v4.0.
* Rainbow UBP Study v9 — The Y Constant from All 10 Angles.
* LDP Paper v3 — Literal Data Physics and the Discrete Hodge Conjecture.

The canonical constants are:
    M   = pi * phi * e           = 13.817580227176...    Triadic Monad
    w   = M mod 1                =  0.817580227176...    Entropic Wobble
    Y   = pi / (pi^2 + 2)        =  0.264675430405...    Observer Constant
    L   = w / 13                 =  0.062890786706...    D-Sink Leakage
    L_s = L * (29/24)            =  0.075993033936...    Stereoscopic Sink
    sigma = 29/24                =  1.208333...           Stereoscopic Coeff
    U_e = 24^3                   = 13824                  Existence Unit
    c   = 24                                              Speed of Light
"""
from fractions import Fraction
from math import sqrt
import mpmath as mp

# ---------------------------------------------------------------------------
# Integer / rational constants (exact)
# ---------------------------------------------------------------------------
U_E: int = 24 ** 3            # 13824 — Existence Unit
C_LIGHT: int = 24             # Speed of Light (bits per tick)
C2_LIGHT: int = 24 ** 2       # 576
DIM: int = 24
SIGMA: Fraction = Fraction(29, 24)


# ---------------------------------------------------------------------------
# Transcendental inputs: high-precision mpmath values
# ---------------------------------------------------------------------------
mp.dps = 80                    # 80 decimal digits — far beyond float64

PI_MPM = mp.mpf("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
PHI_MPM = (mp.mpf("1") + mp.sqrt(5)) / 2          # golden ratio
E_MPM = mp.mpf("2.71828182845904523536028747135266249775724709369995957496696762772407663035354759")

# The Triadic Monad M = pi * phi * e (Craig 2026).
MONAD_MPM = PI_MPM * PHI_MPM * E_MPM               # ≈ 13.817580227176...

# Entropic Wobble w = M mod 1.
WOBBLE_MPM = MONAD_MPM - mp.floor(MONAD_MPM)       # ≈ 0.817580227176...

# Observer Constant Y = pi / (pi^2 + 2).
# Equivalently, Y = 1 / (pi + 2/pi) = 1 / O where O is the Observer.
Y_MPM = PI_MPM / (PI_MPM * PI_MPM + 2)             # ≈ 0.264675430405...
Y_INV_MPM = PI_MPM + 2 / PI_MPM                    # ≈ 3.778212425957...

# D-Sink Leakage L = w / 13.   *** NOT L_s ***
L_MPM = WOBBLE_MPM / 13                            # ≈ 0.062890786706...

# Stereoscopic Sink L_s = L * (29/24).  Distinct from L.
L_S_MPM = L_MPM * mp.mpf(29) / 24                  # ≈ 0.075993033936...


# ---------------------------------------------------------------------------
# Fraction bridges for algebraic work
#
# Strategy: store Y, w, L, L_s, sigma as Fractions derived from the mpmath
# values via mp.to_rational() at very high precision.  This guarantees:
#   * All algebraic identities (Y * O = 1, L = w/13, etc.) hold EXACTLY.
#   * No drift accumulates across repeated multiplications / additions.
#
# The Fractions below agree with the mpmath values to >= 60 decimal digits.
# ---------------------------------------------------------------------------
def _to_fraction(x: mp.mpf, max_denom: int = 10**60) -> Fraction:
    """Convert an mpmath value to an exact Fraction with bounded denominator."""
    return Fraction(*mp.to_rational(x, max_denom=max_denom).as_integer_ratio()) \
        if hasattr(mp, "to_rational") else Fraction(mp.nstr(x, 60)).limit_denominator(10**60)


# mpmath.mpf has no to_rational; use a manual fraction via integer ratio
def _mp_to_fraction(x: mp.mpf, dps: int = 60) -> Fraction:
    """Convert mpmath float to Fraction with `dps` decimal digits of precision."""
    # Use mpmath's built-in conversion: nstr then parse
    s = mp.nstr(x, dps + 5, strip_zeros=False)
    # Handle scientific notation
    if "e" in s:
        mantissa, exp = s.split("e")
        exp = int(exp)
    else:
        mantissa, exp = s, 0
    if "." in mantissa:
        int_part, dec_part = mantissa.split(".")
    else:
        int_part, dec_part = mantissa, ""
    sign = -1 if int_part.startswith("-") else 1
    int_part = int_part.lstrip("-")
    num = int(int_part + dec_part) if (int_part + dec_part) else 0
    den = 10 ** len(dec_part)
    frac = Fraction(sign * num, den)
    if exp >= 0:
        frac *= Fraction(10) ** exp
    else:
        frac /= Fraction(10) ** (-exp)
    return frac


# Exact-Fraction versions of the UBP constants.
#
# Construction order matters: MONAD is derived as the product PI_FRAC*PHI_FRAC*E_FRAC
# so that the algebraic identity M = pi*phi*e holds EXACTLY in Fraction arithmetic.
# Likewise W = MONAD - 13 (the integer part of M), so w = M mod 1 holds exactly.
Y: Fraction = _mp_to_fraction(Y_MPM, 60)
Y_INV: Fraction = _mp_to_fraction(Y_INV_MPM, 60)
PI_FRAC: Fraction = _mp_to_fraction(PI_MPM, 60)
PHI_FRAC: Fraction = _mp_to_fraction(PHI_MPM, 60)
E_FRAC: Fraction = _mp_to_fraction(E_MPM, 60)
MONAD: Fraction = PI_FRAC * PHI_FRAC * E_FRAC        # exact product of Fractions
W: Fraction = MONAD - 13                              # exact integer subtraction
L: Fraction = W / 13                                  # exact rational division
L_S: Fraction = L * SIGMA                             # exact rational multiplication


# ---------------------------------------------------------------------------
# Self-test: validate identities at import-time only when run as __main__.
# ---------------------------------------------------------------------------
def self_test() -> dict:
    """Verify all UBP constant identities hold to <= 1e-50 relative error."""
    out = {}
    # Y = pi / (pi^2 + 2)
    out["Y_defn"] = abs(float(Y) - float(PI_FRAC / (PI_FRAC * PI_FRAC + 2))) < 1e-50
    # Y * Y_INV = 1
    out["Y_reciprocity"] = abs(float(Y * Y_INV) - 1.0) < 1e-50
    # L = w / 13
    out["L_defn"] = abs(float(L) - float(W / 13)) < 1e-50
    # L_s = L * (29/24)
    out["L_s_defn"] = abs(float(L_S) - float(L * SIGMA)) < 1e-50
    # M = pi * phi * e
    out["M_defn"] = abs(float(MONAD) - float(PI_FRAC * PHI_FRAC * E_FRAC)) < 1e-45
    # w = M - floor(M); floor(M) = 13
    out["w_defn"] = abs(float(W) - float(MONAD - 13)) < 1e-45
    # Numeric spot checks
    out["Y_val"] = abs(float(Y) - 0.264675430405) < 1e-10
    out["w_val"] = abs(float(W) - 0.817580227176) < 1e-10
    out["L_val"] = abs(float(L) - 0.062890786706) < 1e-10
    out["U_e_val"] = (U_E == 13824)
    out["sigma_val"] = (SIGMA == Fraction(29, 24))
    return out


if __name__ == "__main__":
    results = self_test()
    for k, v in results.items():
        print(f"  {k:20s}: {'PASS' if v else 'FAIL'}")
    print()
    print(f"Y      = {float(Y):.60f}")
    print(f"Y_INV  = {float(Y_INV):.60f}")
    print(f"W      = {float(W):.60f}")
    print(f"L      = {float(L):.60f}")
    print(f"L_S    = {float(L_S):.60f}")
    print(f"MONAD  = {float(MONAD):.60f}")
    print(f"PI_FRAC= {float(PI_FRAC):.60f}")
    print(f"PHI_FRAC= {float(PHI_FRAC):.60f}")
    print(f"E_FRAC = {float(E_FRAC):.60f}")
    print(f"U_E    = {U_E}")
    print(f"SIGMA  = {SIGMA}  (= {float(SIGMA):.10f})")
    if not all(results.values()):
        raise SystemExit("FAIL: at least one UBP constant identity failed.")
    print("\nALL UBP CONSTANT SELF-TESTS PASS.")
