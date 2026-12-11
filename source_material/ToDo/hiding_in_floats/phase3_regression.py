"""Phase 3 regressions for the reproducible portions of the ledger.

Run from source_material/ToDo/hiding_in_floats:
    PYTHONPATH=. python -m phase3_regression

The T2 check is explicitly a height-refinement proxy because the original
tri-graded rewrite operators are not present in this checkout. The T3 check
audits modular anchor congruence only; it is not a proof of rational similarity.
"""
from fractions import Fraction
from random import Random

from pirg_lattice.core.decide import decide
from pirg_lattice.core.pirg_core import farey_det, stern_brocot_bracket
from pirg_lattice.expand.anchor import Anchor, congruent

SEED = 20261211
CASES = 500
ANCHOR_CASES = 200


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def t2_height_refinement_proxy():
    rng = Random(SEED)
    certified = 0
    for i in range(CASES):
        x = Fraction(rng.randint(1, 2000), rng.randint(1, 2000))
        boundary = Fraction(rng.randint(1, 2000), rng.randint(1, 2000))
        low = decide(x, boundary, 2**8)
        high = decide(x, boundary, 2**10)
        require(farey_det(low[1]) == 1, f"low determinant failed at case {i}")
        require(farey_det(high[1]) == 1, f"high determinant failed at case {i}")
        for label, cap in (low, high):
            if label == "cert_event":
                require(x < boundary, f"unsound event certificate at case {i}, cap={cap}")
                certified += 1
            elif label == "cert_not_event":
                require(x >= boundary, f"unsound non-event certificate at case {i}, cap={cap}")
                certified += 1
            else:
                require(label == "inconclusive", f"unknown label at case {i}: {label}")
        if low[0] != "inconclusive":
            require(low[0] == high[0], f"height refinement changed certificate at case {i}")
    return certified


def t3_anchor_audit():
    rng = Random(SEED + 1)
    checked = 0
    for i in range(ANCHOR_CASES):
        x = Fraction(rng.randint(1, 500), rng.randint(1, 500))
        m0 = (3, 5, 7)[i % 3]
        anchor = Anchor(x, m0)
        for _ in range(2):
            anchor.lift()
        for modulus, residue in zip(anchor.levels, anchor.hats):
            if residue is None:
                continue
            require(congruent(x, residue, modulus), f"anchor congruence failed at case {i}")
            require(anchor.audit_S3(residue, modulus), f"anchor audit failed at case {i}")
            checked += 1
    return checked


def main():
    certified = t2_height_refinement_proxy()
    anchor_checks = t3_anchor_audit()
    print("T2 height-refinement proxy: PASS")
    print(f"  cases={CASES}, seed={SEED}, certified-observations={certified}")
    print("T3 modular-anchor audit: PASS")
    print(f"  anchor-cases={ANCHOR_CASES}, congruence-checks={anchor_checks}")
    print("  status: proxy/audit only; original T2 operators and full T3 theorem remain open")


if __name__ == "__main__":
    main()
