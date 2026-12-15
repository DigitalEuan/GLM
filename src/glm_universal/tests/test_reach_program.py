"""Tests for the elf method carried onto the GLM (Phase 198).

``studies/ELF_METHOD_STUDY.md`` declares five marks.  These tests pin the
behaviour the marks rest on: a price is the least length inside the declared
budget, the program it writes replays on the item's own interpreter, the two
landmarks past the layer cap are refused by name, and the cost is relative to
the given.

Created 11 December 2026.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.reasoning import elf_program as ep
from glm_universal.reasoning import exactness
from glm_universal.reasoning import reach_program as rp


@pytest.fixture(scope="module")
def wide_report():
    """The wider search's report, taken once for the tests that read it."""
    return rp.wide_reach_report()


def test_price_24_is_three_exact_steps():
    """24 costs three instructions from 1, 2, 3, and the program replays."""
    priced = rp.price(24)
    assert priced["steps"] == 3
    assert priced["program"]
    assert rp.write_program(priced["program"], rp.SEEDS, 24) == (
        "1+3=4; 2*3=6; 4*6=24")


def test_no_shorter_program_writes_24():
    """The search one instruction shorter finds nothing: 3 is the least."""
    with pytest.raises(rp.ReachRefusal) as refused:
        rp.price(24, budget=2)
    assert refused.value.cause == "undecided_within_budget"


@pytest.mark.parametrize("target,steps", [(48, 3), (240, 4), (759, 5),
                                          (4096, 4)])
def test_landmark_costs(target, steps):
    """Five landmark counts, each priced at the length the study records."""
    assert rp.price(target)["steps"] == steps


def test_a_landmark_is_never_given_a_guessed_length():
    """Past the layer cap the price is a refusal with the cause named."""
    for target in (196560, 196883):
        with pytest.raises(rp.ReachRefusal) as refused:
            rp.price(target)
        assert refused.value.cause == "undecided_within_budget"
        assert str(rp.LAYER_CAP) in refused.value.detail


def test_the_cost_is_relative_to_the_given():
    """24 costs 3 from 1, 2, 3 and 2 from 2, 3, 4."""
    assert rp.price(24)["steps"] == 3
    assert rp.price(24, (2, 3, 4))["steps"] == 2


def test_a_given_value_costs_nothing():
    """A target already in the given needs no instruction."""
    priced = rp.price(3)
    assert priced["steps"] == 0 and priced["program"] == ()


def test_a_seed_outside_the_limit_is_refused_by_name():
    """The rule is the elf rule: every value sits inside 1 to the limit."""
    with pytest.raises(rp.ReachRefusal) as refused:
        rp.price(10, (1, 20))
    assert refused.value.cause == "seed_out_of_range"


def test_a_target_outside_the_limit_is_refused_by_name():
    with pytest.raises(rp.ReachRefusal) as refused:
        rp.price(0)
    assert refused.value.cause == "target_out_of_range"


def test_the_written_program_is_the_item_interpreter_s_own():
    """The price is replayed by ``elf_program``, not by a second arithmetic."""
    priced = rp.price(759)
    puzzle = ep.Puzzle(id="t", starting_values=rp.SEEDS, targets=(759,),
                       value_limit=759, registers=rp.REGISTERS)
    verdict = ep.check_program(puzzle, priced["program"])
    assert verdict["ok"] and verdict["instructions"] == 5


def test_the_answer_text_states_the_cost_and_the_program():
    text = rp.answer_text(24)
    assert "3 exact steps" in text
    assert "4*6=24" in text
    assert "no program of 2 instructions" in text


def test_the_census_prices_five_and_refuses_two():
    rows = rp.landmark_census()
    assert len(rows) == 7
    assert sum(1 for r in rows if r["steps"] is not None) == 5
    assert sum(1 for r in rows if r["steps"] is None) == 2


def test_the_report_holds_every_declared_mark():
    report = rp.reach_report()
    assert report["holds"] is True
    assert report["held"] == report["of"] == 5
    assert [m["mark"] for m in report["marks"]] == ["R1", "R2", "R3", "R4",
                                                   "R5"]


def test_the_module_holds_no_float():
    assert not exactness.module_float_sites(Path(rp.__file__))


def test_the_price_is_deterministic():
    first = rp.price(4096)
    second = rp.price(4096)
    assert first["program"] == second["program"]
    assert first["states"] == second["states"]


def test_the_wider_search_prices_196560_at_six():
    """196560 costs 6 exact steps in the wider search, and no 5-step program."""
    priced = rp.wide_price(196560)
    assert priced["steps"] == 6
    assert rp.write_program(priced["program"], rp.SEEDS, 196560) == (
        "1+3=4; 4*4=16; 16*16=256; 256*256=65536; 65536-16=65520; "
        "65520*3=196560")
    with pytest.raises(rp.ReachRefusal) as refused:
        rp.wide_price(196560, budget=5)
    assert refused.value.cause == "undecided_within_budget"


def test_the_wider_report_prices_all_seven_and_holds_its_marks(wide_report):
    """The wider census prices all seven landmarks and R6-R8 hold."""
    rows = wide_report["census"]
    assert len(rows) == 7
    assert all(row["steps"] is not None for row in rows)
    by_value = {row["value"]: row for row in rows}
    assert by_value[196560]["steps"] == 6
    assert by_value[196883]["steps"] == 8
    assert wide_report["holds"] is True
    assert wide_report["held"] == wide_report["of"] == 3
    assert [mark["mark"] for mark in wide_report["marks"]] == [
        "R6", "R7", "R8"]
    assert by_value[196883]["program"] == (
        "3*3=9; 9*9=81; 1+81=82; 9-2=7; 7*7=49; 49*49=2401; "
        "82*2401=196882; 196882+1=196883")


def test_the_wider_answer_text_states_the_cost_and_search():
    text = rp.wide_answer_text(196560)
    assert "6 exact steps" in text
    assert "65520*3=196560" in text
    assert "no program of 5 instructions" in text


def test_wide_search_prices_from_a_state_that_holds_only_one():
    """From 1 alone the first step writes 2 (1 + 1); the growth bound must
    not prune that branch, and the layer search agrees on the cost."""
    assert rp.wide_price(2, (1,), limit=10)["steps"] == 1
    assert rp.wide_price(3, (1,), limit=10)["steps"] == 2
    assert rp.wide_price(4, (1,), limit=10)["steps"] == 2
    assert rp.price(3, (1,), limit=10)["steps"] == 2


def test_wide_search_uses_a_quotient_of_equal_values():
    """5/5 = 1 is one exact step, and 5 + 1 = 6 is the second."""
    priced = rp.wide_price(6, (5,), limit=10)
    assert priced["steps"] == 2
    assert rp.write_program(priced["program"], (5,), 10) == "5/5=1; 1+5=6"
