"""Exact finite proof obligations for the definitions present in pirg_lattice.

Run from source_material/ToDo/hiding_in_floats:

    PYTHONPATH=. python -m formal_checks

These checks use exhaustive finite domains and exact integer/Fraction
arithmetic. They are executable proof obligations for the implemented
contracts, not universal proofs of the missing T2 or C1-C4 statements.
"""
from fractions import Fraction
from math import gcd

from pirg_lattice.core.decide import decide
from pirg_lattice.core.fibre import orbit, radix_split, terminates
from pirg_lattice.core.pirg_core import (
    farey_det,
    reduce_pair,
    reconstruct_mod,
    stern_brocot_bracket,
)
from pirg_lattice.expand.anchor import Anchor, congruent, embed

MODULUS = 10009
HEIGHT_BOUND = 40


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_reduction():
    count = 0
    for denominator in range(1, 33):
        for numerator in range(-64, 65):
            reduced = reduce_pair(numerator, denominator)
            rn, rd = reduced
            require(rd > 0, f"denominator sign: {reduced}")
            require(gcd(abs(rn), rd) == 1, f"not reduced: {reduced}")
            require(Fraction(*reduced) == Fraction(numerator, denominator), "ratio changed")
            count += 1
    return count


def check_farey_and_decision():
    bracket_count = 0
    decision_count = 0
    for denominator in range(1, 25):
        for numerator in range(0, 49):
            x = Fraction(numerator, denominator)
            bracket = stern_brocot_bracket(x, 64)
            a, b, c, d = bracket
            require(farey_det(bracket) == 1, f"Farey determinant: {bracket}")
            lo = Fraction(a, b)
            require(lo <= x, f"lower enclosure: {x}, {bracket}")
            if d:
                require(x <= Fraction(c, d), f"upper enclosure: {x}, {bracket}")
            bracket_count += 1
            for boundary in (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)):
                label, _ = decide(x, boundary, 64)
                require(label in {"cert_event", "cert_not_event", "inconclusive"}, label)
                if label == "cert_event":
                    require(x < boundary, f"unsound event certificate: {x}, {boundary}")
                if label == "cert_not_event":
                    require(x >= boundary, f"unsound non-event certificate: {x}, {boundary}")
                decision_count += 1
    return bracket_count, decision_count


def check_reconstruction():
    count = 0
    for denominator in range(1, HEIGHT_BOUND + 1):
        for numerator in range(-HEIGHT_BOUND, HEIGHT_BOUND + 1):
            if gcd(numerator, denominator) != 1 or gcd(denominator, MODULUS) != 1:
                continue
            residue = (numerator % MODULUS) * pow(denominator, -1, MODULUS) % MODULUS
            recovered = reconstruct_mod(residue, MODULUS, HEIGHT_BOUND)
            require(recovered is not None, f"no reconstruction: {(numerator, denominator)}")
            require(reduce_pair(*recovered) == reduce_pair(numerator, denominator), "wrong reconstruction")
            count += 1
    residue = (-39 % MODULUS) * pow(29, -1, MODULUS) % MODULUS
    require(reconstruct_mod(residue, MODULUS, HEIGHT_BOUND) == (-39, 29), "negative branch")
    return count + 1


def check_radix_and_orbit():
    count = 0
    for denominator in range(1, 65):
        for numerator in range(-denominator, denominator + 1):
            _, rd = reduce_pair(numerator, denominator)
            base_part, perpendicular = radix_split(rd)
            require(base_part * perpendicular == rd, "radix factorisation")
            remainder = base_part
            for prime in (2, 5):
                while remainder % prime == 0:
                    remainder //= prime
            require(remainder == 1 and gcd(perpendicular, 10) == 1, "radix factors")
            require(terminates(numerator, denominator) == (perpendicular == 1), "termination")
            residues, digits, mu, lam = orbit(numerator, denominator)
            require(len(residues) == len(digits) and lam == len(residues) - mu, "orbit metadata")
            for index, (residue, digit) in enumerate(zip(residues, digits)):
                require(digit == (10 * residue) // rd, "orbit digit")
                next_residue = (10 * residue) % rd
                expected_next = residues[index + 1] if index + 1 < len(residues) else residues[mu]
                require(next_residue == expected_next, "orbit recurrence")
            count += 1
    return count


def check_anchor_contracts():
    defined_count = 0
    undefined_count = 0
    for modulus in (3, 5, 7):
        for denominator in range(1, 13):
            for numerator in range(-12, 13):
                x = Fraction(numerator, denominator)
                residue = embed(x, modulus)
                if gcd(x.denominator, modulus) == 1:
                    require(residue is not None, "defined anchor returned None")
                    require(congruent(x, residue, modulus), "anchor congruence")
                    anchor = Anchor(x, modulus)
                    anchor.lift()
                    require(all(h is not None for h in anchor.hats), "defined lift became undefined")
                    defined_count += 1
                else:
                    require(residue is None, "split anchor returned residue")
                    undefined_count += 1
    return defined_count, undefined_count


def main():
    reduction = check_reduction()
    brackets, decisions = check_farey_and_decision()
    reconstructions = check_reconstruction()
    fibres = check_radix_and_orbit()
    anchors, undefined = check_anchor_contracts()
    print("formal finite checks: PASS")
    print(f"  reductions={reduction}; brackets={brackets}; decisions={decisions}")
    print(f"  reconstructions={reconstructions}; fibres={fibres}")
    print(f"  defined_anchor_cases={anchors}; undefined_anchor_cases={undefined}")
    print("  scope: exact finite proof obligations only; T2 and C1-C4 remain blocked/open")


if __name__ == "__main__":
    main()
