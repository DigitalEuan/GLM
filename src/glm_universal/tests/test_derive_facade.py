"""Tests for ``reasoning.derive_facade`` -- one derive door, folded through the
rule (D24), step 3 of `studies/GLM_PATCH_REVIEW.md`.

*Created 14 December 2026 (Phase 273).*
"""

import dataclasses

from glm_universal.reasoning import derive_facade as facade

S1 = "A train covers 150 m in 25 s. What is its speed?"
S5 = "What is the molar mass of H2O, on the declared masses?"


def test_the_first_route_that_answers_stops_the_walk():
    got = facade.route(S1)
    assert got.answered and got.route == "semantic_plan"
    assert got.value == "6"


def test_a_later_route_answers_when_the_earlier_ones_cannot_read():
    got = facade.route(S5)
    assert got.answered and got.route == "derivation_planner"
    assert got.value == "18 g/mol"


def test_no_route_means_a_refusal_that_names_every_route():
    got = facade.route("how is the weather in Lisbon")
    assert not got.answered and got.route == "" and got.verdict == "refused"
    for name in facade.ROUTES:
        assert name in got.detail, name


def test_the_toolbox_is_the_last_route_and_its_catalogue_is_an_answer():
    got = facade.route("tools")
    assert got.answered and got.route == "toolbox"


def test_the_fold_counts_only_what_the_rule_passes():
    """The rule's own verdict is the facade's; nothing is counted twice."""
    assert facade.tally() == {"asked": 30, "derived": 6, "held": 24,
                             "refused": 0, "conflict": 0, "unfolded": 0}


def test_the_typed_planner_answer_is_compared_with_the_re_derived_value():
    rows = {row.answer.question: row for row in facade.fold()}
    s1 = rows[S1]
    assert s1.status == "derived" and s1.agrees is True and s1.counts
    #  A held refusal is a refusal the rule could check, and it is not a derive.
    u1 = next(row for row in rows.values() if row.status == "held")
    assert u1.checked.precondition and not u1.counts
    assert u1.answer.verdict == "refused"


def test_the_planner_route_shares_the_answer_key_so_it_cross_checks_nothing():
    row = next(row for row in facade.fold()
               if row.answer.route == "derivation_planner")
    assert row.agrees is None
    assert "answer key" in row.note


def test_a_conflicting_route_value_is_a_conflict_and_never_a_derive():
    row = next(row for row in facade.fold() if row.answer.route == "semantic_plan")
    wrong = facade.Faculty(dataclasses.replace(row.answer, value="7"),
                           row.record, row.checked)
    assert wrong.status == "conflict" and not wrong.counts
    assert facade.tally((wrong,))["conflict"] == 1


def test_an_answer_with_no_declared_record_is_unfolded_and_not_counted():
    got = facade.derive("tools")
    assert got.status == "unfolded" and not got.counts
    assert got.record is None and got.checked is None


def test_a_broken_route_is_named_and_the_walk_goes_on(monkeypatch):
    def boom(session, question):
        raise RuntimeError("route down")

    monkeypatch.setitem(facade._WALK, "semantic_plan", boom)
    got = facade.route(S1)
    assert got.answered and got.route == "derivation_planner"


def test_the_report_names_every_question_and_the_count():
    text = facade.report()
    assert text.splitlines()[0].startswith(
        "DERIVE FACADE (D24)  30 questions; the rule counts 6 as values, "
        "holds 24 refusals, refuses 0; 0 conflict, 0 unfolded")
    assert "semantic_plan 2" in text and "derivation_planner 4" in text
    assert text.count("[derived ]") == 6
    assert text.count("[held    ]") == 24
    assert facade.main() == 0
