"""
PHASE 1 — DIAGNOSTIC LANDSCAPE
==============================
Goal: Measure ALL candidate UBP signals over a clean range and find
out which actually correlates with primality.

Signals measured per n:
  1. NRCI24            — 24-bit Gray-Golay-Leech NRCI (Shadow)
  2. Snapped weight    — Hamming weight after Golay snap
  3. Snap distance     — Hamming distance from raw to snapped (corrections)
  4. NoumenalAtomic12  — XOR-irreducibility in 12-bit seed space
  5. TPE               — Topological Parity Error vs v(n-1)⊕v(n+1)
  6. TPE_window5       — 5-neighbour parity prediction
  7. Sovereign24       — NRCI > avg of 24 hamming-1 shadows
  8. Zeolla band       — 6n±1 generator membership
  9. Curvature         — |NRCI(n)-(NRCI(n-1)+NRCI(n+1))/2|
 10. Mod30 wheel       — residue class mod 30 (the genuine number-theory sieve)

Output: results/diagnostic_landscape.csv   +  summary by signal.

This is full-precision (exact Fractions where the engines demand it).
"""
import sys, os, csv, json, time
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engines'))
from core import GOLAY_ENGINE, LEECH_ENGINE

# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------
def to_gray_bits(n, width=24):
    n_clean = int(n) & ((1 << width) - 1)
    g = n_clean ^ (n_clean >> 1)
    return [(g >> i) & 1 for i in range(width - 1, -1, -1)]

def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)

# Cache NRCI per integer (Fractions are slow but exact)
_nrci_cache = {}
_weight_cache = {}
_snap_dist_cache = {}

def measure_24(n):
    """Returns (nrci_float, snapped_weight, snap_distance)."""
    if n in _nrci_cache:
        return _nrci_cache[n], _weight_cache[n], _snap_dist_cache[n]
    bits = to_gray_bits(n, 24)
    cw, _ = GOLAY_ENGINE.snap_to_codeword(bits)
    tax = LEECH_ENGINE.calculate_symmetry_tax(cw)
    nrci = float(Fraction(10, 1) / (Fraction(10, 1) + tax))
    w = sum(cw)
    d = hamming(bits, cw)
    _nrci_cache[n] = nrci
    _weight_cache[n] = w
    _snap_dist_cache[n] = d
    return nrci, w, d

# ------------------------------------------------------------------
# Noumenal Atomicity (12-bit XOR-irreducibility, "Prime Seeds")
# A 12-bit seed s is ATOMIC iff it CANNOT be written s = s_a XOR s_b
# where s_a, s_b are non-zero seeds of PRIME generators k < generator(s).
# We build the set of prime-generator seeds incrementally.
# ------------------------------------------------------------------
def is_prime_truth(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0: return False
    if n % 3 == 0: return n == 3
    i = 5
    while i * i <= n:
        if n % i == 0: return False
        if n % (i + 2) == 0: return False
        i += 6
    return True

def to_seed_12(n):
    return ((int(n) & 0xFFF) ^ ((int(n) & 0xFFF) >> 1))

def build_atomicity_table(N):
    """For each k from 2..N, decide if seed12(k) is XOR-irreducible
       within the set of prime-generator seeds seen so far."""
    prime_seeds = set()
    atomic = {}
    for k in range(2, N + 1):
        s = to_seed_12(k)
        if s == 0:
            atomic[k] = False
        else:
            reducible = False
            # Try s = a XOR b where a is a prior prime seed
            for a in prime_seeds:
                b = s ^ a
                if b == 0:
                    continue
                if b in prime_seeds:
                    reducible = True
                    break
            atomic[k] = (not reducible)
        if is_prime_truth(k):
            prime_seeds.add(s)
    return atomic

# ------------------------------------------------------------------
# Topological Parity Error
# ------------------------------------------------------------------
def tpe(n):
    vp = to_gray_bits(n - 1, 24)
    vc = to_gray_bits(n,     24)
    vn = to_gray_bits(n + 1, 24)
    pred = [a ^ b for a, b in zip(vp, vn)]
    return hamming(vc, pred)

def tpe_window5(n):
    """Predict v(n) from v(n-2)⊕v(n-1)⊕v(n+1)⊕v(n+2)."""
    parts = [to_gray_bits(n + k, 24) for k in (-2, -1, 1, 2)]
    pred = [0] * 24
    for p in parts:
        for i in range(24):
            pred[i] ^= p[i]
    return hamming(to_gray_bits(n, 24), pred)

# ------------------------------------------------------------------
# Sovereign Anchor (24D Hamming Ball)
# ------------------------------------------------------------------
def sovereign(n):
    bits = to_gray_bits(n, 24)
    nrci_n, _, _ = measure_24(n)
    shadows = []
    for i in range(24):
        sb = list(bits); sb[i] ^= 1
        cw, _ = GOLAY_ENGINE.snap_to_codeword(sb)
        tax = LEECH_ENGINE.calculate_symmetry_tax(cw)
        shadows.append(float(Fraction(10, 1) / (Fraction(10, 1) + tax)))
    avg = sum(shadows) / 24.0
    return (nrci_n > avg), (nrci_n / avg if avg > 0 else 0.0)

# ------------------------------------------------------------------
# Zeolla band + curvature
# ------------------------------------------------------------------
def zeolla_band(p):
    if (p + 1) % 6 == 0: return -1, (p + 1) // 6
    if (p - 1) % 6 == 0: return  1, (p - 1) // 6
    return 0, None

def curvature(n):
    a, _, _ = measure_24(n - 1)
    b, _, _ = measure_24(n)
    c, _, _ = measure_24(n + 1)
    return abs(b - (a + c) / 2.0)

# ------------------------------------------------------------------
# Main sweep
# ------------------------------------------------------------------
def main(lo=2, hi=3000, out='results/diagnostic_landscape.csv'):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    print(f"Building atomicity table up to {hi+1} ...")
    atomic_tbl = build_atomicity_table(hi + 1)

    print(f"Sweeping n = {lo}..{hi} ...")
    t0 = time.time()
    rows = []
    for n in range(lo, hi + 1):
        nrci, w, sd = measure_24(n)
        zb, gen = zeolla_band(n)
        rows.append({
            'n':            n,
            'is_prime':     int(is_prime_truth(n)),
            'mod30':        n % 30,
            'nrci24':       nrci,
            'snap_weight':  w,
            'snap_dist':    sd,
            'atomic12':     int(atomic_tbl[n]),
            'tpe':          tpe(n),
            'tpe5':         tpe_window5(n),
            'zeolla_band':  zb,
            'curvature':    curvature(n),
        })
        if (n - lo) % 250 == 0:
            print(f"  n={n}  elapsed={time.time()-t0:.1f}s")
    # Sovereign separately — slowest
    print("Computing Sovereign Anchor for each n ...")
    for r in rows:
        sov, ratio = sovereign(r['n'])
        r['sovereign'] = int(sov)
        r['sov_ratio'] = ratio

    print(f"Writing {out} ...")
    with open(out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    print(f"Done. Total time: {time.time()-t0:.1f}s")
    return rows

if __name__ == '__main__':
    main(2, 3000)
