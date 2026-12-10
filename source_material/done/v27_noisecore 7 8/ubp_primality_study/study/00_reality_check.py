"""
Reality check: re-run the v3/v4 modules using the REAL UBP engines
to confirm we're getting same numbers as the user's notebook.
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engines'))

from core import GOLAY_ENGINE, LEECH_ENGINE, SUBSTRATE
from fractions import Fraction

def to_gray_24(n):
    n_clean = int(n) & 0xFFFFFF
    g = n_clean ^ (n_clean >> 1)
    return [(g >> i) & 1 for i in range(23, -1, -1)]

def nrci_of_bits(bits):
    cw, _ = GOLAY_ENGINE.snap_to_codeword(bits)
    tax = LEECH_ENGINE.calculate_symmetry_tax(cw)
    return Fraction(10,1) / (Fraction(10,1) + tax)

print("Reality check for v3/v4 cases (using real engines):")
print(f"{'P':<8} | {'NRCI(p)':<12} | {'snapped weight':<14}")
for p in [7, 25, 1013, 1015, 21673, 21675]:
    bits = to_gray_24(p)
    cw, _ = GOLAY_ENGINE.snap_to_codeword(bits)
    nrci = nrci_of_bits(bits)
    print(f"{p:<8} | {float(nrci):.6f}   | {sum(cw):<14}")
