"""The item's totient kinetics, held where it stands (§14).

The folder ``spatial_totient_kinetics/`` of the supplied item states a closed
form for the internal sub-cycles of a regular N-gon and a defect equation for
the change in them when two polygons are joined.  ``reasoning/totient_cycles``
reads both exactly; this file holds the figures, including the item's own
reaction census.  Created 13 December 2026 (Phase 255).
"""

from glm_universal.reasoning import totient_cycles as tc


def test_the_closed_form_equals_the_walking_definition():
    """U1: 997 polygons, the jump-walk and the closed form, no mismatch."""
    got = tc.check()
    assert got["identity_values"] == 997
    assert got["identity_misses"] == 0
    for n in range(3, 200):
        assert tc.sub_cycles(n) == tc.sub_cycles_closed(n)


def test_the_totient_is_read_twice_and_agrees():
    """U2: the product formula against a sieve, 997 values."""
    sieve = tc.totient_sieve(999)
    for n in range(3, 1000):
        assert tc.totient(n) == sieve[n]
    assert tc.totient(1) == 1 and tc.totient(2) == 1 and tc.totient(12) == 4


def test_the_defect_equation_equals_the_direct_defect():
    """U3: 1,711 pairs, the equation against the three counts."""
    got = tc.check()
    assert got["defect_pairs"] == 1711 and got["defect_misses"] == 0
    for a in range(3, 40):
        for b in range(a, 40):
            assert tc.defect(a, b) == tc.defect_formula(a, b)


def test_the_census_reproduces_the_items_three_counts():
    """U4: 124,251 reactions, the item's own three figures."""
    got = tc.census()
    assert got["pairs"] == 124251
    assert got["exothermic"] == 66649
    assert got["endothermic"] == 55054
    assert got["iso"] == 2548
    assert got["matches_item"] is True


def test_a_polygon_of_two_edges_has_no_reading():
    """The declared refusal: below three edges the definitions do not apply."""
    assert tc.sub_cycles(2) == 0 and tc.sub_cycles_closed(2) == 0
    try:
        tc.totient(0)
    except ValueError as exc:
        assert "n >= 1" in str(exc)
    else:
        raise AssertionError("a totient of zero must refuse")


def test_the_known_polygons():
    """A handful of counts a person can draw: 4, 5, 9 and 12 edges."""
    assert tc.sub_cycles(4) == 1
    assert tc.sub_cycles(5) == 0
    assert tc.sub_cycles(9) == 1
    assert tc.sub_cycles(12) == 4
    assert tc.sub_cycles_closed(24) == 12 - tc.totient(24) // 2
