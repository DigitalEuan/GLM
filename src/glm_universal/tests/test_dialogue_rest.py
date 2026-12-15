"""Tests for the rest of dialogue (Phase 301).

*Created 15 December 2026.*

``studies/DIALOGUE_REST_STUDY.md`` declared the dialogues and the eight marks
(W1, W2, N1, N2, E1, E2, E3, P) before the code of the round.  These tests
pin:

* the **window**: a reply after 0..5 unrelated turns is read, after 6 it is
  late and ``expired_fit`` names the question, and the least window over the
  declared schedule is 5;
* **named open questions**: order (``first``, ``second``, ``older``,
  ``newest``, ``last``), question text and turn topic, and the turn-number
  control; ambiguous and unmatched names refuse by name;
* **outside-head evidence**: a true reply that is no option refuses
  ``outside-head``, names witnesses outside the head, and leaves the question,
  head and turn count unchanged; options, malformed texts and whole queries
  keep their old reading;
* the **controls**: with ``OPEN_TIE_STACK`` off the Phase 172 reading stays;
* the **stored measurement**, when current, meets all eight marks.
"""

from __future__ import annotations

import io
from pathlib import Path

import pytest

from glm_universal.reasoning import adversarial_dialogue_study as ad
from glm_universal.reasoning import dialogue_rest as dr
from glm_universal.reasoning import dialogue_rest_tasks as T
from glm_universal.reasoning import timed_question as tq
from glm_universal.runtime.conversation import Conversation, FollowUpError
from glm_universal.runtime.discourse import Discourse

_ALBEDO = "locate physics:albedo"
_ACOUSTIC = "locate physics:acoustic_absorption"


def _conv() -> Conversation:
    return Conversation(session=ad._session())


def _open(turns):
    conv = _conv()
    for t in turns:
        conv.ask(t)
    return conv


def test_declarations_are_in_the_study_before_the_measurement():
    study = (Path(__file__).resolve().parents[3] / "studies"
             / "DIALOGUE_REST_STUDY.md").read_text(encoding="utf-8")
    for mark in T.MARKS:
        assert f"**{mark}**" in study
    assert T.GAPS == (0, 1, 2, 3, 4, 5, 6, 7, 8)
    assert T.REQUIRED_GAPS == (0, 1, 2, 3, 4, 5)


def test_named_open_questions_bind_to_their_turn_and_token():
    for _key, turns, text, exp_turn, exp_token, _note in T.NAMED_DIALOGUES:
        conv = _open(turns)
        binding = conv.resolve(text)
        assert binding.shape == "reply"
        assert binding.antecedent_turn == exp_turn
        assert binding.name == exp_token


def test_named_open_questions_refuse_when_not_unique_or_known():
    for _key, turns, text, expected, _note in T.NAMED_REFUSALS:
        conv = _open(turns)
        before = len(conv.turns)
        try:
            conv.resolve(text)
        except FollowUpError as error:
            assert error.reason == expected
            assert len(conv.turns) == before
        else:                                   # pragma: no cover -- guarded
            raise AssertionError(f"{text!r} was bound")
    conv = _open((_ALBEDO,))
    assert conv.shape_of("turn 5: no") is None


def test_outside_head_reply_is_evidence_and_does_not_move_the_head():
    conv = _conv()
    sol = conv.ask(_ACOUSTIC)
    head = tuple(ad._tie(sol)["live"])
    before_turns = len(conv.turns)
    before_ties = [(t.index, dict(t.question)) for t in conv.open_ties()]
    try:
        conv.ask("Pa")
    except FollowUpError as error:
        assert error.reason == "outside-head"
        message = str(error)
        assert "no option" in message
        assert "outside the head" in message
        assert "evidence" in message
        assert "stays open" in message
        assert "turn 0" in message
        assert error.witnesses
        assert error.considered == ()
        assert all(w not in head for w in error.witnesses)
        assert len(conv.turns) == before_turns
        assert [(t.index, dict(t.question))
                for t in conv.open_ties()] == before_ties
    else:                                       # pragma: no cover -- guarded
        raise AssertionError("outside reply was not refused")


def test_named_outside_head_reply_is_evidence_too():
    conv = _open((_ACOUSTIC,))
    assert conv.shape_of("the unit question: Pa") == "reply"
    try:
        conv.resolve("the unit question: Pa")
    except FollowUpError as error:
        assert error.reason == "outside-head"
        assert "turn 0" in str(error)
        assert error.witnesses and error.considered == ()
    else:                                       # pragma: no cover -- guarded
        raise AssertionError("named outside reply was not refused")


def test_options_malformed_and_whole_queries_keep_their_reading():
    conv = _conv()
    conv.ask(_ACOUSTIC)
    binding = conv.resolve("dB")
    assert binding.shape == "reply" and binding.antecedent_turn == 0
    assert binding.name == "dB"
    for text in ("yes or no", "maybe", "field atomic_weight_u of carbon"):
        c = _open((_ACOUSTIC,))
        assert c.shape_of(text) != "reply"
        assert c.outside_evidence(text) is None
    for text in ad.MALFORMED:
        c = _open((_ACOUSTIC,))
        assert c.shape_of(text) != "reply", text
        assert c.outside_evidence(text) is None, text
    assert _conv().outside_evidence("Pa") is None


def test_plain_outside_evidence_reaches_an_older_open_question():
    conv = _open((_ACOUSTIC, _ALBEDO))
    before = len(conv.turns)
    with pytest.raises(FollowUpError) as caught:
        conv.ask("Pa")
    assert caught.value.reason == "outside-head"
    assert "turn 0" in str(caught.value)
    assert caught.value.witnesses
    assert len(conv.turns) == before
    assert [t.index for t in conv.open_ties()] == [1, 0]
    with pytest.raises(FollowUpError) as named:
        conv.ask("the unit question: Pa")
    assert named.value.reason == "outside-head"
    assert len(conv.turns) == before


def test_third_question_and_to_forms_bind_as_declared():
    conv = _open((_ALBEDO, _ACOUSTIC, _ALBEDO))
    binding = conv.resolve("the third question: no")
    assert binding.antecedent_turn == 2 and binding.name == "no"
    binding = conv.resolve("to the second question, dB")
    assert binding.antecedent_turn == 1 and binding.name == "dB"


def test_discourse_evidence_is_refused_without_adding_a_turn():
    layer = Discourse(session=ad._session())
    layer.ask(_ACOUSTIC)
    before = len(layer.turns)
    with pytest.raises(FollowUpError) as caught:
        layer.ask("Pa")
    assert caught.value.reason == "outside-head"
    assert len(layer.turns) == before
    for _ in range(len(T.REQUIRED_GAPS) + 2):
        with pytest.raises(FollowUpError) as named:
            layer.ask("the unit question: Pa")
        assert named.value.reason == "outside-head"
        assert len(layer.turns) == before
    assert [t.index for t in layer.open_ties()] == [0]
    assert layer.resolve("dB").antecedent_turn == 0


def test_converse_surface_prints_the_outside_head_refusal():
    from GLM import main as glm_main
    out = io.StringIO()
    code = glm_main(["--converse", _ACOUSTIC, "--converse", "Pa",
                     "--converse", "dB"], out=out)
    text = out.getvalue()
    assert code == 1
    assert "REFUSED outside-head" in text
    assert "no option" in text and "outside the head" in text
    assert "Pa (chemistry)" not in text
    assert "BOUND   reply bound to dB" in text
    assert "turn 0" in text


def test_outside_witness_reads_an_attribute_and_a_choice():
    conv = _conv()
    conv.ask(_ACOUSTIC)
    record = conv.open_tie().question
    witnesses = tq.outside_witness(record, "Pa")
    assert witnesses and all(w.startswith("physics:") for w in witnesses)
    tie = tq.junction_tie(["physics:albedo", "physics:absorptance"])
    choice = tq.question_record(tie, tq.question_of(tie, "choice"))
    other = next(label for label in sorted(tq.register_objects())
                 if label not in ("physics:albedo", "physics:absorptance"))
    assert other in tq.outside_witness(choice, other)
    assert tq.outside_witness(choice, "albedo") == ()


def test_window_boundary_and_controls():
    with dr.window(5):
        for tie in T.TIES:
            for gap in (5, 6):
                row = dr.window_run(tie, gap, 5)
                assert row["opened"]
                if gap == 5:
                    assert row["read"] and row["bound"] == 0
                else:
                    assert not row["read"] and row["expired"] == (0,)
    part = dr._window_marks()
    assert part["W1"]["required_read"] == part["W1"]["required"]
    assert part["W1"]["past_unread"] == part["W1"]["past"]
    assert part["W2"]["least"] == 5 == part["W2"]["declared"]
    assert not part["W2"]["controls_captured"]


def test_stack_off_keeps_the_phase_172_reading():
    conv = _open((_ALBEDO, _ACOUSTIC))
    old = __import__("glm_universal.runtime.conversation", fromlist=["x"])
    was = old.OPEN_TIE_STACK
    old.OPEN_TIE_STACK = False
    try:
        assert conv.shape_of("the first question: no") is None
        assert conv.shape_of("the unit question: dB") is None
        assert conv.shape_of("turn 1: dB") is None
        assert conv.outside_evidence("Pa") is None
        assert conv.shape_of("Pa") is None
        assert [t.index for t in conv.open_ties()] == [1]
        assert conv.resolve("dB").antecedent_turn == 1
    finally:
        old.OPEN_TIE_STACK = was


def test_stored_measurement_meets_every_mark():
    report = dr.current()
    if report is None:
        return
    assert report["met"] == report["taken"] == len(T.MARKS)
    assert set(report["marks"]) == set(T.MARKS)
