"""Tests for the Phase 309 spoken power phrases in the school forms.

``studies/SCHOOL_PHRASES_STUDY.md`` declares marks E1-E6.  These tests pin the
declared phrases, the eight routed answers, the refusal controls, the old
controls, exactness, routing and the stored measurement.

*Created 16 December 2026 (Phase 309).*

*Last altered 23 December 2026 (Phase 487, COLOUR_CONVERSATION_FULL_STUDY:
the language pins are leveled to the live 1,876 records, 541 YAML and 362
study manifests).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY: the new
study manifest joins the harvest, so the live totals read 1,870 records
(45 prose, 535 YAML including 356 study manifests, 87 derivations and
1,290 structured records); the pins and stored language reports follow
the live harvest).*

*Last altered 16 December 2026 (Phase 310: the school-form count is 22 after
the indefinite-integral form; the declared spoken-power fragments are
unchanged).*
"""

from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import school_forms as SF
from glm_universal.reasoning import school_phrase_tasks as T
from glm_universal.reasoning import school_phrases as SP
from glm_universal.runtime.router import ask_routed, reader_of
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


def _said(answer) -> str:
    return ((answer.answer or "") + " "
            + (getattr(answer, "error", "") or ""))


class TestTheSpokenPowerQuestions:

    @pytest.mark.parametrize("qid,question,fragments", T.DIALOGUES)
    def test_a_declared_question_answers_on_the_ordinary_path(
            self, session, qid, question, fragments):
        assert reader_of(question) == "planner"
        answer = ask_routed(session, question)
        assert answer.ok, qid
        text = _said(answer)
        for fragment in fragments:
            assert fragment.lower() in text.lower()


class TestTheReading:

    @pytest.mark.parametrize("phrase,target", T.PHRASES)
    def test_each_declared_phrase_reads_as_its_caret_power(
            self, phrase, target):
        got = SF.read(f"what is the derivative of x {phrase}")
        assert got is not None
        assert got[0] == "derivative"
        assert got[1][0] == "x" + target

    def test_a_phrase_outside_the_declaration_stays_unread(self):
        got = SF.read("what is the derivative of x to the banana power")
        assert got is not None
        assert SF.residue(got[0], "what is the derivative of x to the "
                          "banana power", got[2]) == ()
        with pytest.raises(SF.FormRefusal):
            SF.solve(got[0], *got[1])

    def test_the_form_count_is_unchanged(self):
        assert len(SF.FORMS) == len({form.id for form in SF.FORMS}) == 22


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
        assert exactness.module_float_sites(Path(SP.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = SP.school_phrase_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = SP.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["language"]["total"] >= T.LANGUAGE_TOTAL
        assert stored["language"]["yaml"] >= T.YAML_TOTAL
        assert stored["language"]["prose"] == 45
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6), ("phase_307", 6),
                          ("phase_308", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == SP.module_digest()
        assert stored["sources"] == SP.source_digests()

    def test_the_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = SP.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["sources"])
        moved = dict(live)
        moved["yaml"] = "0" * 64
        monkeypatch.setattr(SP, "source_digests", lambda: moved)
        state = SP.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "SCHOOL_PHRASES_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 309." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
