"""The item's Hensel square anchors, held where they stand (§6).

The folder ``expand/`` of the supplied ``pirg_lattice`` package holds
``anchor.py``: an exact rational carried into a modulus, the modulus squared
level by level, and a claimed residue audited against the value.
``reasoning/residue_anchor`` takes the ladder and the corrected rule for the
level that works; this file holds the figures and the defect.
Created 13 December 2026 (Phase 258).
"""

import argparse
from fractions import Fraction
from math import gcd

from glm_universal.reasoning import residue_anchor as ra
from glm_universal import tools


def test_the_ladder_is_the_items_own():
    """W1: 97, its square, its fourth and its eighth power, all congruent."""
    got = ra.check()
    assert got["ladder"] == list(ra.ITEM_LEVELS)
    assert got["top"] == 97 ** 8 == 7_837_433_594_376_961
    for m, h in zip(got["ladder"], got["hats"]):
        assert ra.congruent(Fraction(1, 3), h, m)
    assert got["hats"] == [65, 6273, 59_019_521, 5_224_955_729_584_641]


def test_a_split_modulus_is_refused_and_never_gives_a_false_residue():
    """W2: over 2..60, the residue exists exactly when 3 is invertible."""
    x = Fraction(1, 3)
    for m in range(2, 61):
        h = ra.embed(x, m)
        if gcd(3, m) != 1:
            assert h is None, f"{m} shares a factor with 3 and gave {h}"
        else:
            assert h is not None and ra.congruent(x, h, m)


def test_the_audit_accepts_the_true_residue_and_refuses_a_wrong_one():
    """W3: four levels, four true residues accepted, four wrong ones refused."""
    got = ra.check()
    assert got["true_audits"] == 4 and got["wrong_audits"] == 0
    x = Fraction(1, 3)
    assert ra.audit(x, 65, 97) is True
    assert ra.audit(x, 66, 97) is False


def test_certified_upto_names_the_last_working_level_not_the_first_failing():
    """W4: the item's own rule says 6 for x = 1/3 at m = 6; the rule says none."""
    got = ra.check()
    assert got["corrected"] is None
    assert got["item"] == 6
    # The ladder cannot fail above a rung that works: one coprime modulus
    # squares to another, so a later rung never turns None.
    x = Fraction(1, 3)
    for m0 in (4, 25, 97):
        ladder = ra.anchor(x, m0, lifts=3)
        assert all(h is not None for h in ladder["hats"])
        assert ladder["certified"] == m0 ** 8


def test_no_float_is_made():
    """D7: every residue and level is an int, and the value is a Fraction."""
    x = Fraction(1, 3)
    assert isinstance(ra.embed(x, 97), int)
    for m in (7, 97, 9409):
        assert type(ra.embed(x, m)) is int
    assert type(ra.lift_level(97)) is int and type(ra.congruent(x, 65, 97)) is bool


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools residue-anchor` reads the marks and exits 0."""
    assert tools._residue_anchor(argparse.Namespace(json=False)) == 0
