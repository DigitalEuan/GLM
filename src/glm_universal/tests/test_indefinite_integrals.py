"""Tests for the Phase 310 indefinite-integral school form.

``studies/INDEFINITE_INTEGRAL_STUDY.md`` declares marks I1-I6.  These tests pin
the new form, the eight routed answers, the refusal controls, the old controls,
exactness, routing and the stored measurement.

*Created 16 December 2026 (Phase 310).*

*Last altered 23 December 2026 (Phase 487, COLOUR_CONVERSATION_FULL_STUDY:
the language pins are leveled to the live 1,876 records, 541 YAML and 362
study manifests).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY: the new
study manifest joins the harvest, so the live totals read 1,870 records
(45 prose, 535 YAML including 356 study manifests, 87 derivations and
1,290 structured records); the pins and stored language reports follow
the live harvest).*

"""

from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import school_forms as SF
from glm_universal.reasoning import indefinite_integral_tasks as T
from glm_universal.reasoning import indefinite_integrals as II
from glm_universal.runtime.router import ask_routed, reader_of
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


def _said(answer) -> str:
    return ((answer.answer or "") + " "
            + (getattr(answer, "error", "") or ""))


class TestTheIndefiniteIntegralQuestions:

    @pytest.mark.parametrize("qid,question,fragments", T.DIALOGUES)
    def test_a_declared_question_answers_on_the_ordinary_path(
            self, session, qid, question, fragments):
        assert reader_of(question) == "planner"
        answer = ask_routed(session, question)
        assert answer.ok, qid
        text = _said(answer)
        for fragment in fragments:
            assert fragment.lower() in text.lower()


class TestTheFormAndReading:

    def test_the_form_count_is_22_and_declared_once(self):
        assert len(SF.FORMS) == len({form.id for form in SF.FORMS}) == 22
        assert "indefinite-integral" in SF.FORMS_BY_ID

    def test_the_reader_answers_with_the_constant_of_integration(self):
        got = SF.read("what is the integral of x squared?")
        assert got is not None
        assert got[0] == "indefinite-integral"
        value, answer = SF.solve(got[0], *got[1])
        assert value == "(1/3)x^3 + C"
        assert "constant of integration C" in answer

    def test_the_definite_integral_keeps_its_own_form(self):
        got = SF.read("what is the integral from 0 to 2 of x squared dx?")
        assert got is not None
        assert got[0] == "definite-integral"
        assert SF.solve(got[0], *got[1])[0] == "8/3"

    def test_a_form_without_a_limit_does_not_claim_the_definite_form(self):
        got = SF.read("what is the integral of x squared?")
        assert got is not None and got[0] != "definite-integral"


class TestTheRefusals:

    @pytest.mark.parametrize("rid,question,marker,fragments",
                             T.REFUSAL_CONTROLS)
    def test_a_refusal_control_refuses_by_name(self, session, rid, question,
                                               marker, fragments):
        answer = ask_routed(session, question)
        assert not answer.ok, rid
        text = _said(answer)
        for fragment in fragments:
            assert fragment.lower() in text.lower()


class TestTheOldControls:

    @pytest.mark.parametrize("oid,question,fragments", T.OLD_CONTROLS)
    def test_an_old_answer_is_kept(self, session, oid, question, fragments):
        answer = ask_routed(session, question)
        assert answer.ok, oid
        text = _said(answer)
        for fragment in fragments:
            assert fragment.lower() in text.lower()

    def test_the_forty_supplied_questions_are_unchanged(self):
        from glm_universal.evaluation import school_forty as sf40
        report = sf40.school_report()
        total = report["total"]
        assert report["held"] == report["of"] == 12
        assert total["right"] == 25 and total["wrong"] == 0
        assert total["read"]["right"] == 26
        assert total["read"]["wrong"] == 0


class TestTheMeasurement:

    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(SF.__file__)) == {}
        assert exactness.module_float_sites(Path(II.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = II.indefinite_integral_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = II.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["forms"]["count"] == 22
        assert stored["language"]["total"] >= T.LANGUAGE_TOTAL
        assert stored["language"]["structured"] >= T.STRUCTURED_TOTAL
        assert stored["language"]["yaml"] >= T.YAML_TOTAL
        assert stored["language"]["prose"] == 45
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6), ("phase_307", 6),
                          ("phase_308", 6), ("phase_309", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == II.module_digest()
        assert stored["sources"] == II.source_digests()

    def test_the_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = II.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["sources"])
        moved = dict(live)
        moved["yaml"] = "0" * 64
        monkeypatch.setattr(II, "source_digests", lambda: moved)
        state = II.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "INDEFINITE_INTEGRAL_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 310." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
