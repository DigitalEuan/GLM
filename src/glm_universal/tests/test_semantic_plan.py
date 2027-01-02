"""Tests for the typed planner and its held-out measurement.

What is pinned here is the *discipline* before the score: a plan is only
ever an operation the machine already has or an exact computation over a
declared definition; the answer is given only when every licensed plan
agrees; with no licensed plan the answer is the grammar's own; and nothing on
the path constructs a float.  The machine-checked counterparts are in
``RequestProject/GLM/SemanticPlan.lean`` -- ``accept_perm``,
``accept_eq_answered_iff``, ``disagreement_is_ambiguous``,
``planned_conservative`` and the two refutations of the first-licensed rule.

The score is pinned only where it is a safety claim: no wrong answer on the
adversarial set, and the stress set's first run frozen as it was taken.

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY: pin
`rung-count`, derived from the generated norm-family family rungs through the
declared bases and scaling rule with the existing `count` fields plan
agreeing, its refusal and no-plan controls, and the unchanged non-rung
questions).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: pin
`dimension-derive`, derived from the declared unit string through exact unit
definitions with the existing field plan agreeing, its refusal and no-plan
controls, and the unchanged non-dimension composition questions).*

*Last altered 2 January 2027 (Phase 615, TYPED_PLANNER_ORDINARY_STUDY: pin
`prime-limit`, derived from the positive rational or an interval's declared
ratio with the field plan agreeing, its non-positive refusals, and the seven
answered derivation-law operations on the typed `law-derivation` plan with a
refused law reading kept on the frames surface).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.evaluation import heldout as HO
from glm_universal.reasoning import blockers as BL
from glm_universal.reasoning import derive_dashboard as DD
from glm_universal.reasoning import typed_plans as TP
from glm_universal.runtime import question_frames as QF
from glm_universal.runtime import router as RT
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

LEAN = (Path(__file__).resolve().parents[3]
        / "src" / "lean" / "RequestProject" / "GLM" / "SemanticPlan.lean")


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


def _outcome(licensed: bool, value: str, name: str = "p") -> SP.Outcome:
    plan = SP.Plan(name, "field", (), query=name)
    return SP.Outcome(plan, licensed, value, value)


class TestCleaning:

    def test_number_words_become_digits(self):
        assert SP.clean("is ninety-one prime?") == "is 91 prime"
        assert SP.clean("add two and two") == "add 2 and 2"

    def test_american_metre_is_folded(self):
        assert SP.clean("convert 3 meters into feet") == \
            "convert 3 metres into feet"

    def test_numbers_are_exact(self):
        assert SP.parse_number("3/2") == Fraction(3, 2)
        assert SP.parse_number("2.5") == Fraction(5, 2)
        assert SP.parse_number("-7") == Fraction(-7)
        assert SP.parse_number("1/0") is None


class TestExactComputation:

    def test_rounding_is_half_even_and_integer(self):
        assert SP.decimal_places(Fraction(1250, 127), 4) == "9.8425"
        assert SP.decimal_places(Fraction(1, 8), 2) == "0.12"
        assert SP.decimal_places(Fraction(3, 8), 2) == "0.38"

    def test_prime_witness(self):
        assert SP.prime_witness(91) == 7
        assert SP.prime_witness(97) is None
        assert SP.prime_witness(1000003) is None

    def test_every_unit_factor_is_a_positive_rational(self, subtests):
        for unit in SP.UNITS:
            with subtests.test(unit=unit.name):
                assert isinstance(unit.factor, Fraction)
                assert unit.factor > 0
                assert unit.source

    def test_the_international_foot_is_exact(self):
        assert SP.unit_named("feet").factor == Fraction(3048, 10000)


class TestTheLicensingRule:
    """The shipped form of ``GLM.SemanticPlan.accept``."""

    def test_agreement_answers(self):
        verdict, chosen, _ = SP.accept([_outcome(True, "6", "a"),
                                        _outcome(True, "6", "b"),
                                        _outcome(False, "", "c")])
        assert verdict == "answered" and chosen.value == "6"

    def test_disagreement_is_ambiguous(self):
        verdict, chosen, reason = SP.accept([_outcome(True, "True", "a"),
                                             _outcome(True, "False", "b")])
        assert verdict == "ambiguous" and chosen is None
        assert "disagree" in reason

    def test_order_does_not_matter(self):
        outcomes = [_outcome(True, "x", "a"), _outcome(False, "", "b"),
                    _outcome(True, "y", "c")]
        assert SP.accept(outcomes)[0] == SP.accept(outcomes[::-1])[0]

    def test_no_plan_falls_through_and_no_licence_refuses(self):
        assert SP.accept([])[0] == "fallthrough"
        assert SP.accept([_outcome(False, "")])[0] == "refused"

    def test_the_lean_file_states_the_rule(self):
        text = LEAN.read_text(encoding="utf-8")
        for name in ("accept_perm", "accept_eq_answered_iff",
                     "disagreement_is_ambiguous", "planned_conservative",
                     "planned_sound", "planned_refuses_only_on_disagreement",
                     "first_licensed_order_dependent",
                     "first_licensed_answers_a_disagreement"):
            assert f"theorem {name}" in text
        assert "sorry" not in text


class TestPlansOverTheSession:

    @pytest.mark.parametrize("question, fragment", [
        ("what is the atomic weight of carbon?", "12.011"),
        ("is 91 prime?", "not prime"),
        ("convert 3 metres to feet", "9.8425"),
        ("is energy more abstract than water?", "energy is more abstract"),
        ("what is the derivative of position?", "velocity"),
        ("which element has the largest atomic weight?", "og"),
    ])
    def test_a_question_reaches_its_operation(self, session, question,
                                              fragment):
        solution = SP.ask_planned(session, question)
        assert solution.ok
        assert fragment in solution.answer.lower()
        assert solution.expected["plan"]

    @pytest.mark.parametrize("question, reason", [
        ("what is 7 divided by 0?", "division by zero"),
        ("is 3/2 prime?", "integers"),
        ("convert 3 metres to kilograms", "different quantities"),
    ])
    def test_a_failed_precondition_is_named(self, session, question, reason):
        solution = SP.ask_planned(session, question)
        assert not solution.ok
        assert reason in (solution.error or "")

    def test_dimensions_answer_on_the_si_layer_with_the_extended_note(
            self, session):
        """Phase 456, REACH_GAPS_STUDY §2.2: the word dimensions names SI7;
        the answer states the extended-layer plane-angle difference too."""
        solution = SP.ask_planned(
            session, "does energy have the same dimensions as torque?")
        assert solution.ok
        assert solution.expected["holds"] == "True"
        assert solution.answer.startswith("True in SI dimensions")
        assert "plane angle" in solution.answer
        assert "A^-1" in solution.answer
        assert solution.expected["layer"] == "dimension_si7"
        unlike = SP.ask_planned(session,
                                "does force have the same dimensions as mass?")
        assert unlike.ok and unlike.expected["holds"] == "False"

    def test_no_plan_is_the_grammar_exactly(self, session):
        text = "what is the capital of france?"
        assert SP.candidate_plans(text, SP.Grounder(session)) == ()
        bare, planned = session.ask(text), SP.ask_planned(session, text)
        assert (bare.ok, bare.answer) == (planned.ok, planned.answer)

    def test_the_session_method_is_the_planner(self, session):
        assert session.ask_planned("what is 7 times 8?").answer == \
            SP.ask_planned(session, "what is 7 times 8?").answer


class TestTheHeldOutSets:

    def test_the_declared_sizes(self):
        assert len(HO.PARAPHRASES) == 60
        assert len(HO.COMPOSITIONS) == 30
        assert len(HO.ADVERSARIAL) == 20
        assert len(HO.STRESS) == 47

    def test_keys_are_unique(self):
        keys = [q.key for s in HO.ALL_SETS.values() for q in s]
        assert len(keys) == len(set(keys))

    def test_scoring_rule(self):
        item = HO.HeldOut("k", "q", ("6",))
        assert HO.score_answer(item, True, "gcd = 6") == "correct"
        assert HO.score_answer(item, True, "gcd = 7") == "wrong"
        assert HO.score_answer(item, False, "") == "refused"
        refuse = HO.HeldOut("k", "q", None)
        assert HO.score_answer(refuse, True, "x") == "wrong"
        assert HO.score_answer(refuse, False, "") == "correct-refusal"


@pytest.fixture(scope="module")
def report():
    data = TP.current()
    if data is None:
        pytest.fail("the typed-plans cache is stale; run "
                    "`python3 -m glm_universal.tools plans --write`")
    return data


class TestTheMeasurement:

    def test_no_wrong_answer_on_the_adversarial_set(self, report):
        assert report["tallies"]["adversarial"]["planned"]["wrong"] == 0

    def test_no_wrong_answer_on_the_stress_set(self, report):
        assert report["tallies"]["stress"]["planned"]["wrong"] == 0

    def test_the_first_stress_run_is_frozen(self):
        assert dict(TP.STRESS_FIRST_RUN) == {
            "correct": 28, "wrong": 0, "refused": 13, "correct-refusal": 6}

    def test_the_probe_pass_mark_is_read_not_asserted(self, report):
        probe = report["frozen_probe"]
        mark = report["pass_mark"]
        assert report["probe_passed"] == (
            probe["correct"] >= mark["correct_at_least"]
            and probe["wrong"] <= mark["wrong_at_most"])

    def test_every_gain_is_classified(self, report):
        assert report["gained_total"] == sum(
            1 for row in report["rows"]
            if row["gained"] and row["verdict"] == "answered")
        assert set(report["gains"]) == {"table", "address", "derive"}


class TestOrdinaryDerivationPlans:

    @pytest.mark.parametrize("question, value", [
        ("what is the prime limit of 3/2?", "3"),
        ("what prime limit does the ratio 3/2 have?", "3"),
        ("give the prime limit of the perfect fifth", "3"),
        ("what is the prime limit of the interval 3/2?", "3"),
        ("what is the prime limit of 5/4?", "5"),
        ("the prime limit of a perfect fifth", "3"),
        ("what is the prime limit of 7/5?", "7"),
        ("what is the prime limit of 14/9?", "7"),
        ("what is the prime limit of 6/5?", "5"),
        ("what is the prime limit of 1/1?", "1"),
    ])
    def test_prime_limit_derives_from_the_ratio(self, session, question, value):
        planned = SP.plan_question(session, question)
        assert planned.verdict == "answered"
        chosen = planned.chosen
        assert chosen is not None
        assert chosen.plan.frame == "prime-limit"
        assert chosen.plan.compute == "prime-limit"
        assert chosen.faculty == "derive"
        assert chosen.value == value
        routed = RT.route(session, question)
        assert routed.answered and routed.surface == "planner"
        assert DD.plan_of(routed.solution) == "prime-limit"
        assert DD.faculty_of(routed.solution) == "derive"
        assert DD.reader_of(routed.solution) == "typed planner"
        assert routed.solution.expected["value"] == value
        assert "derived from" in routed.text
        if "perfect fifth" in question:
            assert "declared ratio 3/2" in routed.text

    @pytest.mark.parametrize("question, value", [
        ("what is the prime limit of 3/2?", "3"),
        ("what prime limit does the ratio 3/2 have?", "3"),
        ("give the prime limit of the perfect fifth", "3"),
        ("what is the prime limit of the interval 3/2?", "3"),
        ("what is the prime limit of 5/4?", "5"),
        ("the prime limit of a perfect fifth", "3"),
    ])
    def test_the_field_plan_agrees(self, session, question, value):
        planned = SP.plan_question(session, question)
        field = [o for o in planned.outcomes if o.plan.frame == "field"]
        compute = [o for o in planned.outcomes
                   if o.plan.frame == "prime-limit"]
        assert field and compute
        assert all(o.licensed and o.value == value for o in field)
        assert all(o.licensed and o.value == value for o in compute)
        assert planned.chosen.plan.frame == "prime-limit"

    @pytest.mark.parametrize("question", [
        "what is the prime limit of 0?",
        "what is the prime limit of -3/2?",
    ])
    def test_non_positive_values_are_refused(self, session, question):
        planned = SP.plan_question(session, question)
        assert planned.verdict == "refused"
        solution = SP.ask_planned(session, question)
        assert not solution.ok
        assert "positive rational" in (solution.error or "") + solution.answer
        routed = RT.route(session, question)
        assert not routed.answered

    def test_a_non_numeric_subject_has_no_prime_limit_plan(self, session):
        text = "what is the prime limit of silence?"
        assert SP.candidate_plans(text, SP.Grounder(session)) == ()
        assert not RT.route(session, text).answered

    def test_the_seven_answered_laws_get_a_typed_plan(self, session):
        laws = [q for q in BL.PROBE if q.key.startswith("law-")]
        assert len(laws) == 7
        for item in laws:
            for text in (item.question, item.paraphrase):
                routed = RT.route(session, text)
                assert routed.answered and routed.surface == "planner"
                assert DD.plan_of(routed.solution) == "law-derivation"
                assert DD.faculty_of(routed.solution) == "derive"
                assert DD.reader_of(routed.solution) == "typed planner"
                assert SP.plan_question(session, text).verdict == "answered"
                assert routed.text == QF.read(text).body()

    def test_a_refused_law_reading_stays_on_the_frames_surface(self, session):
        text = "derive decimation-in-frequency fft for N = 6"
        reading = QF.read(text)
        assert not reading.answered
        routed = RT.route(session, text)
        assert routed.surface == "frames"
        assert not routed.answered
        assert routed.text == reading.body()
        assert "law-derivation" not in routed.text


class TestOrdinaryDimensionDerivation:

    @pytest.mark.parametrize("question, value", [
        ("what is the dimension of force?", "L M T^-2"),
        ("what dimensions does force have?", "L M T^-2"),
        ("give me the dimensions of force", "L M T^-2"),
        ("what are the dimensions of energy?", "L^2 M T^-2"),
        ("what are the dimensions of pressure?", "L^-1 M T^-2"),
        ("what is the dimension of velocity?", "L T^-1"),
        ("what is the dimension of acceleration?", "L T^-2"),
        ("what is the dimension of power?", "L^2 M T^-3"),
        ("what is the dimension of density?", "L^-3 M"),
    ])
    def test_dimension_derives_from_the_declared_unit(self, session, question,
                                                       value):
        planned = SP.plan_question(session, question)
        assert planned.verdict == "answered"
        chosen = planned.chosen
        assert chosen is not None
        assert chosen.plan.frame == "dimension-derive"
        assert chosen.plan.compute == "dimension-derive"
        assert chosen.faculty == "derive"
        assert chosen.value == value
        field = [o for o in planned.outcomes if o.plan.frame == "dimension"]
        compute = [o for o in planned.outcomes
                   if o.plan.frame == "dimension-derive"]
        assert field and compute
        assert all(o.licensed and o.value == value for o in field)
        assert all(o.licensed and o.value == value for o in compute)
        routed = RT.route(session, question)
        assert routed.answered and routed.surface == "planner"
        assert DD.plan_of(routed.solution) == "dimension-derive"
        assert DD.faculty_of(routed.solution) == "derive"
        assert DD.reader_of(routed.solution) == "typed planner"
        assert routed.solution.expected["value"] == value
        assert "derived from its declared unit" in routed.text
        assert f"EXT10 {value}" in routed.text

    def test_both_probe_wordings_answer_with_the_derive_plan(self, session):
        item = next(q for q in BL.PROBE if q.key == "phys-dimension")
        for text in (item.question, item.paraphrase):
            routed = RT.route(session, text)
            assert routed.answered and routed.surface == "planner"
            assert DD.plan_of(routed.solution) == "dimension-derive"
            assert DD.faculty_of(routed.solution) == "derive"
            assert DD.reader_of(routed.solution) == "typed planner"
            assert routed.solution.expected["value"] == "L M T^-2"
            assert "force" in routed.text and "L M T^-2" in routed.text

    @pytest.mark.parametrize("question, reason", [
        ("what is the dimension of silence?", "no harvested definition"),
        ("what is the dimension of carbon?", "carbon has no harvested dimension"),
    ])
    def test_refusal_controls_keep_no_typed_plan(self, session, question,
                                                 reason):
        plans = SP.candidate_plans(question, SP.Grounder(session))
        assert not any(p.frame == "dimension-derive" for p in plans)
        assert SP.plan_question(session, question).chosen is None
        routed = RT.route(session, question)
        assert not routed.answered
        assert DD.plan_of(routed.solution) in ("", None)
        assert reason in routed.text

    def test_an_unreadable_unit_is_refused_with_the_unit_named(self):
        with pytest.raises(SP.Refusal) as caught:
            SP._compute_dimension_derivation("force", "N/")
        message = str(caught.value)
        assert "cannot be read" in message and "N/" in message

    def test_a_non_dimension_phrase_gets_no_dimension_plan(self, session):
        text = "what does velocity mean?"
        plans = SP.candidate_plans(text, SP.Grounder(session))
        assert not any(p.frame == "dimension-derive" for p in plans)
        routed = RT.route(session, text)
        assert routed.answered
        assert DD.reader_of(routed.solution) == "nl composition"
        assert DD.plan_of(routed.solution) == ""
        assert "velocity vector" in routed.text


class TestOrdinaryRungCountDerivation:

    @pytest.mark.parametrize("question", [
        "how many rungs does the norm family have?",
        "count the rungs of the norm family",
        "how many rungs are in the norm family?",
        "what is the number of rungs of the norm family?",
        "the norm family has how many rungs?",
        "how many rungs does the norm family ladder have?",
        "how many rungs are there in the norm family?",
        "what is the number of rungs in the norm family?",
        "count the rungs of the norm family ladder",
        "the norm family ladder has how many rungs?",
    ])
    def test_rung_count_derives_from_generated_family_rungs(self, session,
                                                              question):
        planned = SP.plan_question(session, question)
        assert planned.verdict == "answered"
        chosen = planned.chosen
        assert chosen is not None
        assert chosen.plan.frame == "rung-count"
        assert chosen.plan.compute == "rung-count"
        assert chosen.faculty == "derive"
        assert chosen.value == "25"
        field = [o for o in planned.outcomes if o.plan.frame == "count"]
        compute = [o for o in planned.outcomes
                   if o.plan.frame == "rung-count"]
        assert field and compute
        assert all(o.licensed and o.value == "25" for o in field)
        assert all(o.licensed and o.value == "25" for o in compute)
        routed = RT.route(session, question)
        assert routed.answered and routed.surface == "planner"
        assert DD.plan_of(routed.solution) == "rung-count"
        assert DD.faculty_of(routed.solution) == "derive"
        assert DD.reader_of(routed.solution) == "typed planner"
        assert routed.solution.expected["value"] == "25"
        assert "derived by counting the generated family_rungs() keys" in routed.text
        assert "max_log2 11" in routed.text

    def test_both_probe_wordings_answer_with_the_derive_plan(self, session):
        item = next(q for q in BL.PROBE if q.key == "prog-count")
        for text in (item.question, item.paraphrase):
            routed = RT.route(session, text)
            assert routed.answered and routed.surface == "planner"
            assert DD.plan_of(routed.solution) == "rung-count"
            assert DD.faculty_of(routed.solution) == "derive"
            assert DD.reader_of(routed.solution) == "typed planner"
            assert routed.solution.expected["value"] == "25"
            assert "norm family has 25 rungs" in routed.text

    @pytest.mark.parametrize("question", [
        "how many rungs does the triangle have?",
        "count the rungs of silence",
    ])
    def test_refusal_controls_keep_no_typed_plan(self, session, question):
        plans = SP.candidate_plans(question, SP.Grounder(session))
        assert not any(p.frame == "rung-count" for p in plans)
        assert SP.plan_question(session, question).chosen is None
        routed = RT.route(session, question)
        assert not routed.answered
        assert DD.plan_of(routed.solution) in ("", None)

    def test_the_bound_qualified_control_keeps_no_rung_count_plan(self,
                                                                   session):
        text = "how many rungs does the norm family have at max_log2 5?"
        plans = SP.candidate_plans(text, SP.Grounder(session))
        assert not any(p.frame == "rung-count" for p in plans)
        routed = RT.route(session, text)
        assert not routed.answered
        assert "half read" in routed.text

    def test_wrong_row_or_field_is_refused_by_name(self, session):
        with pytest.raises(SP.Refusal) as bad_row:
            SP._compute_rung_count(session, "silence", "rungs")
        assert "silence" in str(bad_row.value)
        with pytest.raises(SP.Refusal) as bad_field:
            SP._compute_rung_count(
                session, "glm_universal.substrate.norm_family.completeness",
                "gaps")
        assert "gaps" in str(bad_field.value)

    def test_a_non_rung_question_gets_no_rung_count_plan(self, session):
        text = "what is the atomic number of gold?"
        plans = SP.candidate_plans(text, SP.Grounder(session))
        assert not any(p.frame == "rung-count" for p in plans)
        routed = RT.route(session, text)
        assert routed.answered
        assert routed.solution.expected["value"] == "79"


class TestOrdinaryReturnedFieldsDerivation:

    COMPLETENESS = ("bases_used_by_the_chain, complete, filled, gaps, "
                    "max_log2, norms, rungs, why_interleaving_is_needed")
    MOLECULES = ("charged, collisions, coordinates, derived_fields, "
                 "distinct_elements_used, elements_used, "
                 "largest_by_atom_count, largest_by_mass, method, "
                 "missing_by_field, molecules")
    COVERAGE = ("complete_fields, counts, elements, filled_cells, "
                "sparse_fields, sparsest, total_cells")

    @pytest.mark.parametrize("question,expected", [
        ("what does glm_universal.substrate.norm_family.completeness return?",
         COMPLETENESS),
        ("describe what completeness returns", COMPLETENESS),
        ("what does completeness return?", COMPLETENESS),
        ("what fields does glm_universal.substrate.norm_family.completeness return?",
         COMPLETENESS),
        ("what is returned by glm_universal.substrate.norm_family.completeness?",
         COMPLETENESS),
        ("what keys does completeness return?", COMPLETENESS),
        ("what does molecules_report return?", MOLECULES),
        ("what is returned by coverage_table?", COVERAGE),
    ])
    def test_returned_fields_derive_from_function_source(self, session,
                                                         question, expected):
        planned = SP.plan_question(session, question)
        assert planned.verdict == "answered"
        chosen = planned.chosen
        assert chosen is not None
        assert chosen.plan.frame == "returns-derive"
        assert chosen.plan.compute == "returns-derive"
        assert chosen.faculty == "derive"
        assert chosen.value == expected
        field = [o for o in planned.outcomes if o.plan.frame == "returns"]
        compute = [o for o in planned.outcomes
                   if o.plan.frame == "returns-derive"]
        assert field and compute
        assert all(o.licensed and o.value == expected for o in field)
        assert all(o.licensed and o.value == expected for o in compute)
        routed = RT.route(session, question)
        assert routed.answered and routed.surface == "planner"
        assert DD.plan_of(routed.solution) == "returns-derive"
        assert DD.faculty_of(routed.solution) == "derive"
        assert DD.reader_of(routed.solution) == "typed planner"
        assert routed.solution.expected["value"] == expected
        assert "derived from the return mapping keys written in its source" in routed.text
        assert expected in routed.text

    def test_both_probe_wordings_answer_with_the_derive_plan(self, session):
        item = next(q for q in BL.PROBE if q.key == "prog-behaviour")
        for text in (item.question, item.paraphrase):
            routed = RT.route(session, text)
            assert routed.answered and routed.surface == "planner"
            assert DD.plan_of(routed.solution) == "returns-derive"
            assert DD.faculty_of(routed.solution) == "derive"
            assert DD.reader_of(routed.solution) == "typed planner"
            assert routed.solution.expected["value"] == self.COMPLETENESS
            assert "complete" in routed.text

    def test_refusal_control_keeps_no_typed_plan(self, session):
        text = "what does silence return?"
        plans = SP.candidate_plans(text, SP.Grounder(session))
        assert not any(p.frame == "returns-derive" for p in plans)
        assert SP.plan_question(session, text).chosen is None
        routed = RT.route(session, text)
        assert not routed.answered
        assert DD.plan_of(routed.solution) in ("", None)

    def test_undeclared_row_is_refused_by_name(self, session):
        for row in ("silence", "glm_universal.substrate.norm_family.silence"):
            with pytest.raises(SP.Refusal) as bad:
                SP._compute_returned_fields(row)
            assert row in str(bad.value)

    def test_a_non_returns_field_question_gets_no_returns_derive_plan(self,
                                                                     session):
        text = "what is the atomic weight of carbon?"
        plans = SP.candidate_plans(text, SP.Grounder(session))
        assert not any(p.frame == "returns-derive" for p in plans)
        routed = RT.route(session, text)
        assert routed.answered
        assert DD.plan_of(routed.solution) == "field"
        assert DD.faculty_of(routed.solution) == "table"


class TestOrdinaryGroupBlockDerivation:

    @pytest.mark.parametrize("question,expected", [
        ("which block of the periodic table is chlorine in?", "Halogen"),
        ("what block does chlorine belong to?", "Halogen"),
        ("what block is chlorine in?", "Halogen"),
        ("which group does chlorine belong to?", "Halogen"),
        ("what kind of element is chlorine?", "Halogen"),
        ("which block of the periodic table is sodium in?", "Alkali metal"),
        ("what group does neon belong to?", "Noble gas"),
        ("which block is fluorine in?", "Halogen"),
        ("which block is iron in?", "Transition metal"),
        ("what is the block of iron?", "Transition metal"),
        ("what is the family of neon?", "Noble gas"),
        ("what block does carbon have?", "Nonmetal"),
        ("sodium's group?", "Alkali metal"),
    ])
    def test_group_block_derives_from_atomic_number_and_position(self, session,
                                                                  question,
                                                                  expected):
        planned = SP.plan_question(session, question)
        assert planned.verdict == "answered"
        chosen = planned.chosen
        assert chosen is not None
        assert chosen.plan.frame == "group-block"
        assert chosen.plan.compute == "group-block"
        assert chosen.faculty == "derive"
        assert chosen.value == expected
        field = [o for o in planned.outcomes if o.plan.frame == "field"]
        compute = [o for o in planned.outcomes
                   if o.plan.frame == "group-block"]
        assert field and compute
        assert all(o.licensed and o.value == expected for o in field)
        assert all(o.licensed and o.value == expected for o in compute)
        routed = RT.route(session, question)
        assert routed.answered and routed.surface == "planner"
        assert DD.plan_of(routed.solution) == "group-block"
        assert DD.faculty_of(routed.solution) == "derive"
        assert DD.reader_of(routed.solution) == "typed planner"
        assert routed.solution.expected["value"] == expected
        assert "derived from its declared atomic number" in routed.text
        assert expected in routed.text

    def test_both_probe_wordings_answer_with_the_derive_plan(self, session):
        item = next(q for q in BL.PROBE if q.key == "chem-group")
        for text in (item.question, item.paraphrase):
            routed = RT.route(session, text)
            assert routed.answered and routed.surface == "planner"
            assert DD.plan_of(routed.solution) == "group-block"
            assert DD.faculty_of(routed.solution) == "derive"
            assert DD.reader_of(routed.solution) == "typed planner"
            assert routed.solution.expected["value"] == "Halogen"
            assert "Halogen" in routed.text

    @pytest.mark.parametrize("question", [
        "which block is the triangle in?",
        "what kind of element is silence?",
    ])
    def test_refusal_controls_keep_no_typed_plan(self, session, question):
        plans = SP.candidate_plans(question, SP.Grounder(session))
        assert not any(p.frame == "group-block" for p in plans)
        assert SP.plan_question(session, question).chosen is None
        routed = RT.route(session, question)
        assert not routed.answered
        assert DD.plan_of(routed.solution) in ("", None)

    def test_wrong_row_or_field_is_refused_by_name(self, session):
        with pytest.raises(SP.Refusal) as bad_row:
            SP._compute_group_block(session, "silence", "group_block")
        assert "silence" in str(bad_row.value)
        with pytest.raises(SP.Refusal) as bad_field:
            SP._compute_group_block(session, "chlorine", "atomic_weight_u")
        assert "atomic_weight_u" in str(bad_field.value)

    def test_the_rule_matches_all_118_element_categories(self):
        from glm_universal.data_objects import elements as el
        rows = el.load_element_register()
        assert len(rows) == 118
        assert all(SP._group_block_category(e.z) == e.group_block
                   for e in rows)

    def test_a_non_group_field_question_gets_no_group_block_plan(self,
                                                                 session):
        text = "what is the atomic weight of carbon?"
        plans = SP.candidate_plans(text, SP.Grounder(session))
        assert not any(p.frame == "group-block" for p in plans)
        routed = RT.route(session, text)
        assert routed.answered
        assert DD.plan_of(routed.solution) == "field"
        assert DD.faculty_of(routed.solution) == "table"
