"""SPATIAL_ARITHMETIC_STUDY §9, the reading, held where it stands.

The module ``reasoning/spatial_arithmetic.py`` reads three claims of the
supplied item exactly: the encoding is a bijection on a declared range (I2),
the operator channel carries one integer read at a threshold (I3), and the
expressions agree with exact arithmetic under standard precedence while the
left-to-right control separates three of them (I4).  Created 7 December 2026.

*Last altered 13 December 2026 (Phase 253: the machine's own structures read
through the encoding, the channel at a structure's own scale, and the control
that makes the tool line fail when a structure falls out of the image).*
"""

from fractions import Fraction

import pytest

from glm_universal.reasoning import spatial_arithmetic as sa


def test_the_encoding_is_a_bijection_on_the_declared_range():
    r = sa.bijection()
    assert r["range"] == (-20, 20)
    assert r["values"] == r["node_counts"] == 41
    assert r["injective"] is True
    assert r["left_inverse"] is True
    assert r["node_span"] == (4, 45)


def test_the_node_counts_agree_with_the_item_table():
    assert sa.nodes(5) == 14
    assert sa.nodes(-3) == 11
    assert sa.nodes(0) == 4
    assert sa.decode(14) == 5 and sa.decode(11) == -3 and sa.decode(4) == 0


def test_a_count_below_the_base_decodes_as_zero():
    assert sa.decode(3) == sa.decode(0) == 0
    assert sa.bijection()["below_base"] == 0


def test_every_value_round_trips_through_its_count():
    for v in range(-20, 21):
        assert sa.decode(sa.nodes(v)) == v


def test_the_table_has_four_distinct_multipliers_in_order():
    assert sorted(sa.OPCODES) == [3, 4, 5, 6]
    assert len(set(sa.OPCODES.values())) == 4
    assert sa.check()["table_distinct"] is True


def test_the_threshold_holds_inside_the_half_interval():
    r = sa.threshold()
    assert r["interior_reads"] == 16 and r["interior_equal"] is True
    for m in sa.OPCODES:
        assert r["interior"][str(m)] == [m, m, m, m]


def test_the_ties_land_on_the_even_neighbour():
    r = sa.threshold()
    assert r["ties"] == {"3+1/2": 4, "4+1/2": 4, "5+1/2": 6, "6+1/2": 6}
    assert r["ties_in_table"] == 4


def test_a_ratio_far_outside_the_table_reads_nothing():
    assert sa.opcode(Fraction(17, 2)) is None
    assert sa.threshold()["outside"] is None
    assert sa.opcode(Fraction(3)) == 3 and sa.opcode(Fraction(7)) is None


def test_the_nine_expressions_agree_with_the_items_own_answers():
    r = sa.precedence()
    assert r["expressions"] == r["agree_with_item"] == 9
    assert [row["expression"] for row in r["rows"]] == \
        [e[2] for e in sa.EXPRESSIONS]


def test_the_left_to_right_control_separates_three_of_nine():
    r = sa.precedence()
    assert r["separated_count"] == 3
    assert r["separated"] == ["10-2x3", "1+2x3+4", "-5+3x(-2)"]


def test_division_is_exact_and_uses_no_float():
    assert sa.evaluate((7, 3), ("divide",)) == Fraction(7, 3)
    assert isinstance(sa.evaluate((7, 3), ("divide",)), Fraction)
    assert sa.evaluate((10, 4), ("divide",)) == Fraction(5, 2)


def test_precedence_and_left_reading_differ_only_where_announced():
    for values, ops, text, _answer in sa.EXPRESSIONS:
        std = sa.evaluate(values, ops, "precedence")
        left = sa.evaluate(values, ops, "left")
        assert (std != left) == (text in ("10-2x3", "1+2x3+4", "-5+3x(-2)"))


def test_the_reading_does_not_depend_on_the_arrangement_size():
    for m in sa.OPCODES:
        c = sa.reading_across_radii(m)
        assert c["same"] is True
        assert set(c["reads"].values()) == {m}
    assert sa.check()["placement_agrees"] == sa.check()["placement_controls"] == 4


def test_the_check_reports_every_figure_once():
    r = sa.check()
    assert r["bijection"]["values"] == 41
    assert r["threshold"]["interior_reads"] == 16
    assert r["precedence"]["agree_with_item"] == 9
    assert r["precedence"]["separated_count"] == 3


def test_a_divide_by_zero_is_an_error_not_a_float():
    with pytest.raises(ZeroDivisionError):
        sa.evaluate((1, 0), ("divide",))


def test_a_question_reaches_the_tool():
    """Phase 252: the item's three claims answer a question, marks first."""
    from glm_universal.runtime import toolbox as tb
    assert tb.phrase_tool("what is the spatial arithmetic") == \
        "tool spatial arithmetic"
    got = tb.run_tool("tool spatial arithmetic")
    assert got.ok, got.text
    assert got.text.startswith("spatial arithmetic: marks 3/3 read here met")
    assert "9 of 9 expressions agree" in got.text


def test_the_tool_line_moves_when_a_mark_does():
    """A tool line that cannot fail is no check: plant a wrong reading."""
    from glm_universal.runtime import toolbox as tb
    real = sa.check
    try:
        sa.check = lambda: {**real(), "precedence": {**real()["precedence"],
                                                     "agree_with_item": 8}}
        got = tb.run_tool("tool spatial arithmetic")
    finally:
        sa.check = real
    assert not got.ok
    assert "missed I4" in got.text


def test_the_machines_structures_read_their_size_only():
    """Phase 253: the counts are the machine's own, and each names its count."""
    st = sa.structures()
    assert [r["structure"] for r in st["rows"]] == [
        "the carrier's coordinates", "the Golay code's codewords",
        "the Golay code's octads"]
    assert [r["count"] for r in st["rows"]] == [24, 4096, 759]
    assert [r["value"] for r in st["rows"]] == [10, 2046, -377]
    assert st["read"] == st["round_trip"] == st["count"] == 3


def test_the_value_is_the_count_in_another_form():
    """S4's control: magnitude and sign are the count's own, nothing else."""
    for row in sa.structures()["rows"]:
        assert sa.nodes(row["value"]) == row["count"]
        assert abs(row["value"]) == row["magnitude"]
        assert row["sign_from_parity"] is True
    below = sa.structures()["below_base"]
    assert below == {"count": 3, "in_image": False, "guard": 0}


def test_at_a_structures_own_scale_the_channel_reads_nothing():
    """S5: a ratio to the whole extent cannot reach the table."""
    sc = sa.channel_at_scale()
    assert sc["extent"] == 24
    assert sc["distances"] == 25 and sc["read_nothing"] == 25
    assert sc["highest_ratio"] == "1"
    assert sc["control"] == {"3": 3, "4": 4, "5": 5, "6": 6}
    assert sc["control_reads"] == 4


def test_the_calculator_computes_from_the_layout_alone():
    """Phase 254, T1: the nine expressions, computed through the scene."""
    from glm_universal.reasoning import scene_calculator as scn
    got = scn.check()
    assert got["expressions"] == got["computed"] == got["agree"] == 9
    assert got["recovered"] == 9
    for row in got["rows"]:
        assert row["result"] == row["exact"]
    assert scn.evaluate_terms([20, "divide", 4, "add", 3]) == 8
    assert scn.evaluate_terms([7, "divide", 3]) == Fraction(7, 3)


def test_the_reader_recovers_the_expression_from_positions_alone():
    """T2: the reader is given sizes and positions, no order and no name."""
    from glm_universal.reasoning import scene_calculator as scn
    scene = scn.lay_out([1, "add", 2, "multiply", 3, "add", 4])
    counts, positions = scene["counts"], scene["positions"]
    shuffled = list(reversed(list(zip(positions, counts))))
    got = scn.read([c for _p, c in shuffled], [p for p, _c in shuffled])
    assert got["ok"] is True
    assert got["terms"] == [1, "add", 2, "multiply", 3, "add", 4]
    assert got["result"] == 11


def test_a_gap_that_carries_nothing_refuses():
    """T2's control: a distance outside the table is not an operation."""
    from glm_universal.reasoning import scene_calculator as scn
    got = scn.read([4, 6], [Fraction(0), Fraction(2)])
    assert got["ok"] is False and "carries nothing" in got["reason"]
    assert scn.read([4, 6], [Fraction(0), Fraction(7)])["ok"] is False


def test_the_join_names_the_sum_only_without_a_sign():
    """T3: the merge carries sizes; the sign is what it cannot carry."""
    from glm_universal.reasoning import scene_calculator as scn
    got = scn.check()
    assert got["join_non_negative"] == 7
    assert got["join_agrees_non_negative"] == 7
    assert got["join_agrees"] == 7 and got["join_pairs"] == 12
    for pair in got["joins"]:
        if pair["both_non_negative"]:
            assert pair["named"] == pair["sum"] == pair["a"] + pair["b"]
        else:
            assert pair["named"] != pair["sum"]
            assert pair["named"] == abs(pair["a"]) + abs(pair["b"]) or \
                pair["named"] == abs(pair["a"]) + abs(pair["b"]) + 1


def test_the_angle_channel_gives_twenty_operations_exactly():
    """T4: five modifiers over four operations, exact, with two refusals."""
    from glm_universal.reasoning import scene_calculator as scn
    got = scn.check()
    assert got["modifiers"] == 5 and got["operations"] == 20
    assert got["modifiers_ok"] == 5
    assert scn.modifier_edges() == (23, 68, 113, 158)
    assert scn.modify(7, 22)["result"] == 7
    assert scn.modify(7, 25)["result"] == 49
    assert scn.modify(7, 70)["result"] == -7
    assert scn.modify(7, 115)["result"] == Fraction(1, 7)
    assert scn.modify(-7, 160)["result"] == 7
    assert scn.modify(0, 120)["ok"] is False
    assert scn.modify(7, 181)["ok"] is False


def test_an_expression_parses_and_computes():
    """The calculator's own front door: `3+4*5` is 23 through the layout."""
    from glm_universal.reasoning import scene_calculator as scn
    assert scn.parse_expression("3+4*5") == [3, "add", 4, "multiply", 5]
    assert scn.evaluate_terms(scn.parse_expression("3+4*5")) == 23
    assert scn.evaluate_terms(scn.parse_expression("-5+3*-2")) == -11
    assert scn.evaluate_terms(scn.parse_expression("100/10-3")) == 7
    with pytest.raises(ValueError):
        scn.parse_expression("3+(4*5)")


def test_the_tool_line_moves_when_the_calculator_does_not():
    """T1's control on the line: a planted wrong computation makes it fail."""
    from glm_universal.reasoning import scene_calculator as scn
    from glm_universal.runtime import toolbox as tb
    real = scn.check
    try:
        scn.check = lambda: {**real(), "agree": 8}
        got = tb.run_tool("tool spatial arithmetic")
    finally:
        scn.check = real
    assert not got.ok
    assert "missed the calculator" in got.text


def test_the_tool_line_moves_when_a_structure_does_not_read():
    """S4's control on the line: a structure below the base makes it fail."""
    from glm_universal.runtime import toolbox as tb
    real = sa.check
    try:
        def planted():
            got = real()
            rows = got["structures"]["rows"] + [{
                "structure": "a structure of three parts", "count": 3,
                "in_image": False, "value": None, "round_trip": False,
                "magnitude": 0, "sign_from_parity": False}]
            return {**got, "structures": {**got["structures"], "rows": rows,
                                          "count": 4, "read": 3,
                                          "round_trip": 3}}
        sa.check = planted
        got = tb.run_tool("tool spatial arithmetic")
    finally:
        sa.check = real
    assert not got.ok
    assert "fell out of the image" in got.text
