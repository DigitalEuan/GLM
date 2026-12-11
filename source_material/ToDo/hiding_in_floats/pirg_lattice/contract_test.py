"""Deterministic exactness-contract pilot for pirg_lattice.

Run from source_material/ToDo/hiding_in_floats:
    PYTHONPATH=. python -m pirg_lattice.contract_test

The fixed seed and case counts are part of the reproducibility record. These
are executable contracts, not formal proofs over every possible integer.
"""
from fractions import Fraction
from math import gcd
from random import Random

from .core.decide import decide
from .core.fibre import orbit, radix_split, terminates
from .core.pirg_core import (
    farey_det,
    reduce_pair,
    reconstruct_mod,
    stern_brocot_bracket,
)

SEED = 20261211
R = Random(SEED)
COUNTS = {
    "pairs": 500,
    "brackets": 500,
    "decisions": 1000,
    "reconstructions": 250,
    "fibres": 500,
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def same_ratio(pair, n, d):
    return reduce_pair(*pair) == reduce_pair(n, d)


def test_reduced_pairs():
    for _ in range(COUNTS["pairs"]):
        n = R.randint(-10000, 10000)
        d = R.randint(1, 10000)
        rn, rd = reduce_pair(n, d)
        require(rd > 0, f"non-positive reduced denominator: {(rn, rd)}")
        require(gcd(abs(rn), rd) == 1, f"not reduced: {(rn, rd)}")
        require(Fraction(rn, rd) == Fraction(n, d), f"ratio changed: {(n, d)} -> {(rn, rd)}")


def test_brackets():
    for _ in range(COUNTS["brackets"]):
        n = R.randint(1, 1000)
        d = R.randint(1, 1000)
        x = Fraction(n, d)
        cap = R.randint(2, 128)
        br = stern_brocot_bracket(x, cap)
        a, b, c, e = br
        require(farey_det(br) == 1, f"Farey determinant failed: {br}")
        lo = Fraction(a, b)
        require(lo <= x, f"lower enclosure failed: {x}, {br}")
        if e:
            hi = Fraction(c, e)
            require(x <= hi, f"upper enclosure failed: {x}, {br}")
        else:
            require(x >= lo, f"right-ray enclosure failed: {x}, {br}")


def test_decision_soundness():
    for _ in range(COUNTS["decisions"]):
        x = Fraction(R.randint(1, 2000), R.randint(1, 2000))
        boundary = Fraction(R.randint(1, 2000), R.randint(1, 2000))
        label, bracket = decide(x, boundary, R.randint(2, 128))
        require(label in {"cert_event", "cert_not_event", "inconclusive"}, label)
        if label == "cert_event":
            require(x < boundary, f"unsound event certificate: {x}, {boundary}, {bracket}")
        elif label == "cert_not_event":
            require(x >= boundary, f"unsound non-event certificate: {x}, {boundary}, {bracket}")


def test_reconstruction():
    # The modulus must exceed the square scale of the numerator/denominator
    # bound for unique bounded reconstruction.
    modulus = 10009
    height_bound = 40
    negative_residue = (-39 % modulus) * pow(29, -1, modulus) % modulus
    negative_rec = reconstruct_mod(negative_residue, modulus, height_bound)
    require(negative_rec is not None and same_ratio(negative_rec, -39, 29), "negative numerator regression failed")
    for _ in range(COUNTS["reconstructions"]):
        d = R.randint(1, height_bound)
        n = R.randint(-height_bound, height_bound)
        if gcd(n, d) != 1 or gcd(d, modulus) != 1:
            continue
        residue = (n % modulus) * pow(d, -1, modulus) % modulus
        rec = reconstruct_mod(residue, modulus, height_bound)
        require(rec is not None, f"failed reconstruction: {(n, d)}, residue={residue}")
        require(same_ratio(rec, n, d), f"wrong reconstruction: {(n, d)} -> {rec}")


def test_fibres():
    for _ in range(COUNTS["fibres"]):
        n = R.randint(-1000, 1000)
        d = R.randint(1, 1000)
        rn, rd = reduce_pair(n, d)
        d_base, d_perp = radix_split(rd)
        require(d_base * d_perp == rd, f"radix factorisation failed: {rd}")
        base_remainder = d_base
        for p in (2, 5):
            while base_remainder % p == 0:
                base_remainder //= p
        require(base_remainder == 1, f"bad base factor: {d_base}")
        require(gcd(d_perp, 10) == 1, f"bad perpendicular factor: {d_perp}")
        require(terminates(n, d) == (d_perp == 1), f"termination mismatch: {(n, d)}")

        residues, digits, mu, lam = orbit(n, d)
        require(residues and lam and mu is not None, f"missing orbit cycle: {(n, d)}")
        require(len(residues) == len(digits), "residue/digit length mismatch")
        for i, (residue, digit) in enumerate(zip(residues, digits)):
            nxt = (10 * residue) % rd
            require(digit == (10 * residue) // rd, f"digit mismatch at {i}: {(n, d)}")
            require(residues[(i + 1) % len(residues)] == nxt or i + 1 == len(residues), "orbit recurrence failed")
        require(lam == len(residues) - mu, "cycle length metadata failed")
        require((10 * residues[-1]) % rd == residues[mu], "final cycle transition failed")


def main():
    test_reduced_pairs()
    test_brackets()
    test_decision_soundness()
    test_reconstruction()
    test_fibres()
    total = sum(COUNTS.values())
    print(f"exactness-contract pilot: PASS ({total} scheduled cases, seed={SEED})")
    print(f"case counts: {COUNTS}")


if __name__ == "__main__":
    main()
