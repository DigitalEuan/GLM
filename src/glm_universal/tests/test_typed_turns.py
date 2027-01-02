"""Tests for the cold typed multi-turn state (T9 Stage 1).

Created 28 December 2026 (T9 Stage 1, ``BUILD_ORDER.md`` #5).  The tests pin
the typed state alone: single and set-valued referents, ambiguity asks that
stay asks until resolved, refusal carry-forward, the three set operations, a
scale-safe exact sum, and the rule that no float enters (D7).

*Last altered 28 December 2026 (T9 Stage 2/3: tests for the session recording
and the router's typed follow-up route).*

*Last altered 28 December 2026 (T9 cold prep: tests for the adapter helpers
and the lazy render import, so the hot batch stays small).*
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from glm_universal.reasoning import typed_turns as tt


class TestRecordingAndReferents:
    def test_an_answer_records_one_single_referent(self):
        state = tt.TurnState().answer("which row?", ("row a",))
        assert state.last is not None
        assert state.last.outcome == "answer"
        assert state.last.members == ("row a",)
        assert state.last.value is None

    def test_a_set_referent_describes_every_member_in_order(self):
        state = tt.TurnState().answer(
            "which rows tie?", ("row c", "row a", "row b"))
        after, got = state.describe_all()
        assert got["ok"] is True
        assert got["outcome"] == "answer"
        assert got["members"] == ("row c", "row a", "row b")
        assert "row c" in str(got["detail"])
        assert after == state

    def test_a_follow_up_before_any_answer_refuses_and_carries(self):
        state = tt.TurnState()
        after, got = state.describe_all()
        assert got["ok"] is False
        assert got["outcome"] == "refuse"
        assert got["reason"] == "no-antecedent"
        assert after.last is not None and after.last.outcome == "refuse"
        again_state, again = after.describe_all()
        assert again["outcome"] == "carry"
        assert again["reason"] == "no-antecedent"
        assert again["carried"] is True
        assert again_state == after

    def test_a_single_row_refuses_a_set_operation(self):
        state = tt.TurnState().answer("which row?", ("row a",))
        after, got = state.describe_all()
        assert got["ok"] is False
        assert got["reason"] == "number-mismatch"
        assert "row a" in str(got["detail"])
        assert after.last is not None and after.last.outcome == "refuse"

    def test_an_answer_needs_a_member_and_a_refusal_needs_a_reason(self):
        with pytest.raises(ValueError):
            tt.TurnState().answer("empty", ())
        with pytest.raises(ValueError):
            tt.TurnState().refuse("empty", "")


class TestAmbiguity:
    def test_an_ambiguity_is_an_ask_naming_its_candidates(self):
        state = tt.TurnState().ask("which one?", ("row a", "row b"))
        after, got = state.describe_all()
        assert got["ok"] is False
        assert got["outcome"] == "ask"
        assert got["reason"] == "ambiguous-antecedent"
        assert got["candidates"] == ("row a", "row b")
        assert "row a" in str(got["detail"])
        assert "row b" in str(got["detail"])
        assert after == state

    def test_an_ask_blocks_every_set_operation(self):
        state = tt.TurnState().ask("which one?", ("row a", "row b"))
        table = {"row a": {"height": 3}, "row b": {"height": 5}}
        _after, described = state.describe_all()
        _after2, each = state.field_of_each("height", table)
        _after3, extreme = state.extremum_over_present("height", "largest", table)
        for got in (described, each, extreme):
            assert got["outcome"] == "ask"
            assert got["candidates"] == ("row a", "row b")

    def test_choose_resolves_an_ask_and_refuses_a_stranger(self):
        state = tt.TurnState().ask("which one?", ("row a", "row b"))
        chosen, got = state.choose("row b")
        assert got["ok"] is True
        assert got["members"] == ("row b",)
        assert chosen.last is not None and chosen.last.members == ("row b",)

        refused_state, refused = state.choose("row z")
        assert refused["ok"] is False
        assert refused["reason"] == "not-a-candidate"
        assert "row a" in str(refused["detail"])
        assert refused_state.last is not None
        assert refused_state.last.outcome == "refuse"
        _after, carried = refused_state.describe_all()
        assert carried["outcome"] == "carry"
        assert carried["reason"] == "not-a-candidate"

    def test_choose_without_an_open_ask_is_refused(self):
        state = tt.TurnState().answer("which row?", ("row a",))
        after, got = state.choose("row a")
        assert got["ok"] is False
        assert got["reason"] == "no-pending-ask"
        assert after.last is not None and after.last.outcome == "refuse"


class TestSetOperations:
    def table(self):
        return {
            "row a": {"height": Fraction(3)},
            "row b": {"height": Fraction(5)},
            "row c": {},
        }

    def test_field_of_each_keeps_present_exact_values_and_names_absences(self):
        state = tt.TurnState().answer("which rows?", ("row a", "row b", "row c"))
        _after, got = state.field_of_each("height", self.table())
        assert got["ok"] is True
        assert got["op"] == "field-of-each"
        assert got["present"] == (("row a", Fraction(3)),
                                  ("row b", Fraction(5)))
        assert got["absent"] == ("row c",)
        assert "row c" in str(got["detail"])

    def test_field_of_each_refuses_a_field_absent_from_every_row(self):
        state = tt.TurnState().answer("which rows?", ("row a", "row b"))
        after, got = state.field_of_each("width", self.table())
        assert got["ok"] is False
        assert got["reason"] == "field-absent"
        assert "width" in str(got["detail"])
        _again, carried = after.field_of_each("width", self.table())
        assert carried["outcome"] == "carry"
        assert carried["reason"] == "field-absent"

    def test_extremum_over_present_names_one_winner_and_the_omitted_row(self):
        state = tt.TurnState().answer("which rows?", ("row a", "row b", "row c"))
        _after, large = state.extremum_over_present(
            "height", "largest", self.table())
        assert large["ok"] is True
        assert large["op"] == "extremum-over-present"
        assert large["exact"] == Fraction(5)
        assert large["winners"] == ("row b",)
        assert large["omitted"] == ("row c",)
        assert "row b" in str(large["detail"])
        assert "row c" in str(large["detail"])
        _after2, small = state.extremum_over_present(
            "height", "smallest", self.table())
        assert small["exact"] == Fraction(3)
        assert small["winners"] == ("row a",)
        assert small["omitted"] == ("row c",)

    def test_extremum_over_present_names_every_tied_winner(self):
        state = tt.TurnState().answer("which rows?", ("row a", "row b", "row c"))
        table = {
            "row a": {"height": Fraction(5)},
            "row b": {"height": Fraction(5)},
            "row c": {},
        }
        _after, got = state.extremum_over_present("height", "largest", table)
        assert got["exact"] == Fraction(5)
        assert got["winners"] == ("row a", "row b")
        assert got["omitted"] == ("row c",)

    def test_extremum_refuses_when_no_row_has_the_field(self):
        state = tt.TurnState().answer("which rows?", ("row a", "row b"))
        after, got = state.extremum_over_present(
            "width", "smallest", self.table())
        assert got["ok"] is False
        assert got["reason"] == "field-absent"
        assert after.last is not None and after.last.outcome == "refuse"

    def test_an_unknown_end_is_a_programming_error(self):
        state = tt.TurnState().answer("which rows?", ("row a", "row b"))
        with pytest.raises(ValueError):
            state.extremum_over_present("height", "middle", self.table())


class TestSumAndRefusalCarry:
    def test_two_scales_are_refused_with_both_scales_named(self):
        state = (tt.TurnState()
                 .answer("first?", ("row a",), value="5", scale="m")
                 .answer("second?", ("row b",), value="30", scale="cm"))
        after, got = state.sum_answers()
        assert got["ok"] is False
        assert got["reason"] == "scale-conflict"
        assert "m" in str(got["detail"])
        assert "cm" in str(got["detail"])
        _again, carried = after.sum_answers()
        assert carried["outcome"] == "carry"
        assert carried["reason"] == "scale-conflict"

    def test_one_scale_is_summed_exactly(self):
        state = (tt.TurnState()
                 .answer("first?", ("row a",), value="1/3", scale="m")
                 .answer("second?", ("row b",), value="1/3", scale="m"))
        _after, got = state.sum_answers()
        assert got["ok"] is True
        assert got["op"] == "sum"
        assert got["value"] == Fraction(2, 3)
        assert got["total"] == "2/3"
        assert got["scale"] == "m"
        assert isinstance(got["value"], Fraction)

    def test_a_sum_needs_two_numeric_answers(self):
        state = tt.TurnState().answer("first?", ("row a",), value="5", scale="m")
        after, got = state.sum_answers()
        assert got["ok"] is False
        assert got["reason"] == "needs-two-answers"
        state2 = (state.answer("which row?", ("row b",)))
        _after2, got2 = state2.sum_answers()
        assert got2["reason"] == "needs-two-answers"
        assert after.last is not None and after.last.outcome == "refuse"

    def test_a_refusal_is_carried_not_walked_past(self):
        state = (tt.TurnState()
                 .answer("first?", ("row a",), value="5", scale="m")
                 .answer("second?", ("row b",), value="3", scale="m")
                 .refuse("bad follow-up", "ambiguous-antecedent"))
        _after, got = state.sum_answers()
        assert got["ok"] is False
        assert got["outcome"] == "carry"
        assert got["reason"] == "ambiguous-antecedent"
        assert got["carried"] is True


class TestAdapterHelpers:
    def test_value_of_answer_reads_a_number_and_unit(self):
        assert tt.value_of_answer("height = 5 m") == (Fraction(5), "m")
        assert tt.value_of_answer("the total is 1/3 m") == (Fraction(1, 3), "m")
        assert tt.value_of_answer("the half is 0.5 m") == (Fraction(1, 2), "m")
        assert tt.value_of_answer("no number here") == (None, None)

    def test_record_solution_records_a_single_answer_and_its_value(self):
        class Solution:
            ok = True
            answer = "height = 5 m"
            payload = {}
            error = ""
        state = tt.record_solution(tt.TurnState(), "which height?", Solution())
        assert state.last is not None
        assert state.last.outcome == "answer"
        assert state.last.members == ("whole",)
        assert state.last.value == Fraction(5)
        assert state.last.scale == "m"

    def test_record_solution_keeps_a_set_from_the_payload(self):
        class Solution:
            ok = True
            answer = "the tie has 3 rows"
            payload = {"answer_rows": ("row a", "row b", "row c")}
            error = ""
        state = tt.record_solution(tt.TurnState(), "which rows?", Solution())
        assert state.last is not None
        assert state.last.members == ("row a", "row b", "row c")
        after, got = state.describe_all()
        assert got["ok"] is True
        assert got["members"] == ("row a", "row b", "row c")
        assert after == state

    def test_explicit_members_win_over_the_payload(self):
        class Solution:
            ok = True
            answer = "5 m"
            payload = {"members": ("row a", "row b")}
            error = ""
        state = tt.record_solution(
            tt.TurnState(), "which row?", Solution(), members=("row z",))
        assert state.last is not None and state.last.members == ("row z",)

    def test_record_solution_refuses_with_its_reason_and_carries(self):
        class Solution:
            ok = False
            answer = "refused: field-absent"
            payload = {"reason": "field-absent"}
            error = "refused: field-absent"
        state = tt.record_solution(tt.TurnState(), "bad turn", Solution())
        assert state.last is not None
        assert state.last.outcome == "refuse"
        assert state.last.reason == "field-absent"
        _after, got = state.describe_all()
        assert got["outcome"] == "carry"
        assert got["reason"] == "field-absent"

    def test_record_routed_reads_answered_text_and_refusal_text(self):
        class Routed:
            answered = True
            text = "total = 2/3 m"
            payload = {"members": ("row a",)}
        state = tt.record_routed(tt.TurnState(), "ask", Routed())
        assert state.last is not None
        assert state.last.members == ("row a",)
        assert state.last.value == Fraction(2, 3)
        assert state.last.scale == "m"

        class Refused:
            answered = False
            text = "refused: no-antecedent"
            payload = {}
        refused = tt.record_routed(tt.TurnState(), "ask", Refused())
        assert refused.last is not None
        assert refused.last.outcome == "refuse"
        assert refused.last.reason == "no-antecedent"

    def test_record_outcome_accepts_plain_fields(self):
        state = tt.record_outcome(
            tt.TurnState(), "which rows?", ok=True, answer="2 m",
            payload={"rows": ["row a", "row b"]})
        assert state.last is not None
        assert state.last.members == ("row a", "row b")
        assert state.last.value == Fraction(2)
        refused = tt.record_outcome(
            tt.TurnState(), "bad", ok=False, error="refused: scale-conflict")
        assert refused.last is not None
        assert refused.last.reason == "scale-conflict"


class TestExactnessAndColdness:
    def test_exact_values_refuse_floats(self):
        with pytest.raises(TypeError):
            tt.TurnState().answer("q", ("row a",), value=0.5)
        state = tt.TurnState().answer("q", ("row a", "row b"))
        with pytest.raises(TypeError):
            state.field_of_each("height", {"row a": {"height": 0.5}})

    def test_exact_value_rejects_a_boolean_and_bad_text(self):
        with pytest.raises(TypeError):
            tt.exact_value(True)
        with pytest.raises(TypeError):
            tt.exact_value("not a number")

    def test_no_float_sits_in_the_module(self):
        import pathlib
        from glm_universal.reasoning import exactness
        sites = exactness.module_float_sites(pathlib.Path(tt.__file__))
        assert not sites

    def test_the_module_has_no_runtime_wiring(self):
        import pathlib
        text = pathlib.Path(tt.__file__).read_text(encoding="utf-8")
        assert "runtime.session" not in text
        assert "runtime.router" not in text
        assert "from ..runtime" not in text

    def test_importing_the_module_does_not_load_the_derivation_planner(self):
        import os
        import subprocess
        import sys
        code = (
            "import sys; "
            "from glm_universal.reasoning import typed_turns; "
            "print(int('glm_universal.reasoning.derivation_planner' in sys.modules))")
        done = subprocess.run([sys.executable, "-c", code],
                              capture_output=True, text=True,
                              env=os.environ, timeout=30)
        assert done.returncode == 0, done.stderr
        assert done.stdout.strip() == "0"

    def test_the_lazy_render_produces_the_same_exact_text(self):
        state = (tt.TurnState()
                 .answer("first?", ("row a",), value="1/3", scale="m")
                 .answer("second?", ("row b",), value="1/3", scale="m"))
        _after, got = state.sum_answers()
        assert got["total"] == "2/3"
        assert "2/3 m" in str(got["detail"])


class TestSessionAndRouterWiring:
    def _session(self):
        from glm_universal.runtime.session import GeometricSession
        return GeometricSession()

    def test_an_answer_is_recorded_and_a_sum_routes_to_it(self):
        from glm_universal.runtime import router
        session = self._session()
        router.ask_routed(session, "how many cm in 2 m")
        router.ask_routed(session, "how many cm in 4 m")
        last = session.typed_state.last
        assert last is not None and last.outcome == "answer"
        assert last.value is not None and last.scale
        routed = router.route(session, "add the two answers")
        assert routed.answered is True
        assert "600 centimetres" in routed.text
        after = session.typed_state.last
        assert after is not None and after.outcome == "answer"

    def test_set_follow_ups_route_to_the_typed_state(self):
        from glm_universal.runtime import router
        session = self._session()
        router.ask_routed(session, "largest abstract_concrete in carrier:lexicon")
        last = session.typed_state.last
        assert last is not None and len(last.members) >= 2
        described = router.route(session, "describe them all")
        assert described.answered is True
        assert all(name in described.text for name in last.members)
        each = router.route(
            session, "field electronegativity_pauling of each of them")
        assert each.answered is True
        assert "carbon" in each.text and "absent:" in each.text
        extreme = router.route(
            session, "which of them has the largest electronegativity_pauling")
        assert extreme.answered is True
        assert "chlorine" in extreme.text
        assert session.typed_state.last.members == ("chlorine",)

    def test_a_fresh_session_keeps_the_older_route(self):
        from glm_universal.runtime import router
        session = self._session()
        routed = router.route(session, "describe them all")
        assert routed.answered is False
        assert session.typed_state.last is not None
        assert session.typed_state.last.outcome == "refuse"

    def test_a_router_verdict_is_recorded_when_the_planner_did_not_record(self):
        from glm_universal.runtime import router
        session = self._session()
        before = len(session.typed_state.turns)
        router.ask_routed(session, "tools")
        assert len(session.typed_state.turns) == before + 1
        assert session.typed_state.last.outcome == "answer"
