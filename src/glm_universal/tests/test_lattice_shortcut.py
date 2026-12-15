"""The item's Leech-lattice shortcut, held where it stands (§15).

The Aristotle submission ``07_leech_lattice/`` maps an integer to a Golay
codeword and measures the step in 24 dimensions.  ``reasoning/lattice_shortcut``
reads it on the machine's own code; this file holds the figures, including the
item's own aggregates and the two tie rules.  Created 13 December 2026
(Phase 256).
"""

from fractions import Fraction

from glm_universal.reasoning import lattice_shortcut as ls
from glm_universal.substrate.golay_decode import decode_complete


def test_the_integer_map_is_the_items_three_gray_bytes():
    """The shift encoder: three bytes, Gray-coded, MSB-first."""
    assert ls.encode_shift(0) == 0
    word = ls.encode_shift(1_000_003)
    assert word == 0b000100001100011001000110
    assert ls.encode_shift(-5) == ls.encode_shift(5)


def test_the_o_one_formula_equals_the_direct_raw_distance():
    """V3: the XOR, the shift and the popcount, on 1,600 pairs."""
    for a in range(1_000_000, 1_000_040):
        for b in range(1_000_000, 1_000_040):
            assert ls.raw_d2(a, b) == ls.popcount(ls.encode_shift(a)
                                                  ^ ls.encode_shift(b))
    assert ls.check()["shortcut"] is True


def test_every_snapped_state_is_a_codeword_within_four_bits():
    """V1: the item's guarantees, on the machine's code."""
    got = ls.check()
    assert got["marks"]["V1"] is True
    assert got["all_codewords"] and got["within_covering_radius"]
    assert got["quantised"] and got["norms"]
    for n in range(1_000_000, 1_000_100):
        snapped = ls.snap(ls.encode_shift(n))
        assert decode_complete(int(snapped["codeword"])).status == "codeword"
        assert int(snapped["weight"]) <= 4


def test_the_items_aggregates_are_reproduced_exactly():  # noqa: D103
    """V2: 526 states, 25.17 % collisions, 74.83 % octads on 10,000 integers."""
    got = ls.check()
    window = got["window"]
    assert got["distinct_states"] == 526
    assert window["collisions"] == 2517
    assert window["collision_rate_pct"] == Fraction(2517, 100)
    assert window["octads"] == 7482
    assert window["octad_rate_pct"] == Fraction(7483, 100)
    assert window["all_quantised_by_4"] is True


def test_the_two_tie_rules_are_different_rules():
    """V4: the item's code and its docstring disagree, and the machine refuses."""
    got = ls.check()
    assert got["tie_rules_differ"] > 0
    assert got["ties"] > 0
    assert got["distinct_states_smallest_mask"] != got["distinct_states"]
    differ = sum(1 for n in range(1_000_000, 1_000_200)
                 if ls.smallest_mask_snap(ls.encode_shift(n))
                 != ls.snap(ls.encode_shift(n))["codeword"])
    assert differ > 0


def test_a_weight_four_snap_names_six_candidates_and_chooses_one():
    """The machine's refusal and the item's choice, on the same word."""
    word = ls.encode_shift(1_000_003)
    snapped = ls.snap(word)
    assert snapped["tie"] is True
    assert len(snapped["candidates"]) == 6
    assert snapped["status"] == "ambiguous"
    assert decode_complete(word).corrected is None
    assert snapped["codeword"] in snapped["candidates"]
