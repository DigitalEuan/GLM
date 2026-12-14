"""Tests for ``reasoning.derive_rule`` -- a derive counts only when a fresh
interpreter re-derives it.

*Created 14 December 2026 (Phase 271, directive D24, step 2 of the review).*
"""

from fractions import Fraction

import pytest

from glm_universal.reasoning import derive_rule as rule


def test_the_three_declared_derivations_are_re_derived():
    """Each value is checked in its own interpreter, from premises alone."""
    checked = rule.ledger()
    assert [item.id for item in checked] == [
        "stepwise-power-36", "thermal-voltage-300", "fb-trace-resistance"]
    for item in checked:
        assert item.status == "derived", item.detail
        assert item.rederived == item.value
        assert item.counts
    assert rule.count() == {"derived": 3, "of": 3}


def test_the_values_are_the_tree_s_own():
    """36 W, the thermal voltage, and the fb trace's resistance."""
    from glm_universal.reasoning import device_budget as budget

    values = {item.id: item.value for item in rule.ledger()}
    assert values["stepwise-power-36"] == 36
    assert values["thermal-voltage-300"] == (
        budget.BOLTZMANN * Fraction(300) / budget.ELEMENTARY_CHARGE)
    assert values["thermal-voltage-300"] > 0
    assert values["fb-trace-resistance"] == Fraction(687, 15_625_000)


def test_a_claim_one_away_from_its_proof_is_refused():
    """The rule can fail: the re-derivation disagrees, and both are named."""
    tampered = rule.Derivation(
        id="planted", claim="one away", value=Fraction(37),
        premises={"V": "12", "R": "4"}, produced_by="planted",
        rederive=rule.DECLARED[0].rederive)
    got = rule.verify(tampered)
    assert got.status == "refused"
    assert not got.counts
    assert got.rederived == Fraction(36)
    assert "disagrees" in got.detail


def test_a_value_with_no_re_derivation_never_counts():
    silent = rule.Derivation(
        id="silent", claim="no script", value=Fraction(1), premises={},
        produced_by="planted")
    got = rule.verify(silent)
    assert got.status == "refused" and got.rederived is None
    assert "no re-derivation script" in got.detail


def test_a_broken_script_is_refused_with_the_interpreter_s_own_words():
    broken = rule.Derivation(
        id="broken", claim="cannot run", value=Fraction(1), premises={},
        produced_by="planted", rederive=rule._script("value = 1 / 0"))
    got = rule.verify(broken)
    assert got.status == "refused"
    assert "failed" in got.detail


def test_the_record_refuses_a_float_value_and_an_unnamed_source():
    with pytest.raises(rule.RuleError):
        rule.Derivation(id="f", claim="a float", value=1.5,
                        premises={}, produced_by="planted")
    with pytest.raises(rule.RuleError):
        rule.Derivation(id="u", claim="no source", value=Fraction(1),
                        premises={}, produced_by="")


def test_the_report_names_every_record_and_its_verdict():
    text = rule.report()
    assert text.startswith("DERIVE RULE (D24)  3 of 3")
    for row in rule.DECLARED:
        assert row.id in text
    assert text.count("[derived]") == 3


def test_the_rule_s_own_checks_all_hold():
    got = rule.check()
    assert got["met"] == len(got["marks"]) == 4
    assert all(got["marks"].values())
    assert got["count"] == {"derived": 3, "of": 3}
