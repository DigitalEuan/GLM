"""Focused tests for the I3 help round: ``reasoning/prime_checkpoint.py`` and
its ``tool prime checkpoint`` route.

Created 1 January 2027 (Phase 585, the I3 help round of thermal_drift_study_v2).
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import prime_checkpoint as pc
from glm_universal.runtime import toolbox as tb

ROOT = Path(__file__).resolve().parents[3]
MODULE = ROOT / "src" / "glm_universal" / "reasoning" / "prime_checkpoint.py"


def test_question_1_self_verification_and_ablations():
    r = pc.prime_checkpoint_report()
    q1 = r["question_1"]
    assert q1["trials"] == 2000
    assert q1["detected_by_self_verification"] == 2000
    assert q1["trial_division_alone_detected"] == 1751
    assert q1["set_order_alone_detected"] == 1572
    assert r["primes_below_limit"] == 9592


def test_question_2_wilson_holds_and_breaks_39_of_40():
    q2 = pc.prime_checkpoint_report()["question_2"]
    assert q2["wilson_holds"] is True
    assert q2["primes_checked"] == 40
    assert q2["last_prime"] == 173
    assert q2["primes_below_2000"] == 303
    assert q2["breaks_after_flip"] == 39


def test_question_3_float64_plausibility_against_bitwise_reference():
    q3 = pc.prime_checkpoint_report()["question_3"]
    assert q3["trials"] == 2000
    assert q3["plausibility_detected"] == 51
    assert q3["bitwise_reference_detected"] == 2000


def test_binary64_emulation_matches_known_patterns():
    assert pc.double_from_fraction(Fraction(1)) == 0x3FF0000000000000
    assert pc.double_from_fraction(Fraction(1, 2)) == 0x3FE0000000000000
    assert pc.double_from_fraction(Fraction(1009)) == 0x408F880000000000
    assert pc.recurrence_bits() == 0x3FE480264483CB9A
    assert pc.fraction_from_double(pc.INFINITY_BITS) == ("inf", None)
    kind, value = pc.fraction_from_double(0x7FF8000000000000)
    assert kind == "nan" and value is None


def test_the_path_is_exact_no_float_sites():
    assert exactness.module_float_sites(MODULE) == {}
    assert exactness.module_certain_float_divisions(MODULE) == ()
    assert pc.prime_checkpoint_report()["exact_path"] is True


def test_the_report_is_deterministic():
    assert pc.prime_checkpoint_report() == pc.prime_checkpoint_report()


def test_tool_answers_all_three_and_each_alone():
    got = tb.run_tool("tool prime checkpoint")
    assert got.ok, got.text
    assert "2000 of 2000" in got.text
    assert "1751" in got.text and "1572" in got.text
    assert "Wilson's theorem holds on the first 40 primes" in got.text
    assert "39 of 40" in got.text
    assert "51 of 2000" in got.text
    assert got.figures["q1_detected"] == 2000
    assert got.figures["q2_breaks"] == 39
    assert got.figures["q3_plausibility"] == 51
    one = tb.run_tool("tool prime checkpoint 1")
    assert one.ok and "question 1:" in one.text and "question 2:" not in one.text
    two = tb.run_tool("tool prime checkpoint 2")
    assert two.ok and "question 2:" in two.text and "question 1:" not in two.text
    three = tb.run_tool("tool prime checkpoint 3")
    assert three.ok and "question 3:" in three.text


def test_tool_refuses_what_it_cannot_answer():
    bad = tb.run_tool("tool prime checkpoint 4")
    assert bad.ok is False and "refused" in bad.text
    bad = tb.run_tool("tool prime checkpoint everything")
    assert bad.ok is False and "refused" in bad.text


def test_english_openings_reach_the_tool():
    assert tb.phrase_tool(
        "does a single bit-flip in a computed prime set break trial division or set order"
    ) == "tool prime checkpoint 1"
    assert tb.phrase_tool(
        "does Wilson theorem hold on the first 40 primes below 2000"
    ) == "tool prime checkpoint 2"
    assert tb.phrase_tool(
        "what share of float64 flips does a plausibility check catch"
    ) == "tool prime checkpoint 3"
    assert tb.phrase_tool("run the prime checkpoint") == "tool prime checkpoint"
