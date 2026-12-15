"""The weighted contact reading: the marks G1 to G4 of §8 of the fourth line.

*Created 12 December 2026 (Phase 225: the reading declared in
``studies/FRICTION_FOUR_STUDY.md`` §8, read on the module that computes it).*
"""
from __future__ import annotations

import pytest

from glm_universal.knowledge import contact_basin as cb
from glm_universal.knowledge import friction as fr
from glm_universal.knowledge import friction_four as f4
from glm_universal.knowledge import model as mdl


@pytest.fixture(scope="module")
def knowledge():
    return mdl.load()


@pytest.fixture(scope="module")
def reading(knowledge):
    return cb.read(knowledge)


def test_the_mark_of_record_honours_the_declaration(knowledge):
    model, rows = f4._prompt_rows(knowledge)
    basin = dict(f4.census(rows)["counts"])
    total = len(rows)
    for row in rows:
        assert cb.weighted_choice(model, row["prompt"], basin, total,
                                  weighted=False) == \
            fr.contact_predict(model, row["prompt"])
    assert total == f4.SAMPLE


def test_the_weight_is_the_only_difference(knowledge):
    """Both readings read the same 64 prompts of the same held-out model.

    Every prompt the plain reading answered is answered by the weighted one
    less the new refusals; the weight may settle a tie the plain score left,
    so the weighted reading can answer more, never fewer.
    """
    once = cb.compute(knowledge)
    assert once["prompts"] == f4.SAMPLE
    assert len(once["choices"]) == f4.SAMPLE
    assert once["weighted_answered"] >= \
        once["plain_answered"] - once["new_refusals"]


def test_an_unweighted_score_is_the_contact_score(knowledge):
    """With the weight at one, the weighted score is ``R·(1 + A)`` exactly."""
    model, rows = f4._prompt_rows(knowledge)
    once = cb.weighted_choice(model, rows[0]["prompt"], {}, 1)
    assert once == fr.contact_predict(model, rows[0]["prompt"])


def test_the_marks_that_must_hold_do(reading):
    """G1 is accounting, G4 is determinism; G2, G3 and H1 are findings."""
    for mark in ("G1", "G4"):
        assert reading["marks"][mark], mark
    for mark in ("G2", "G3", "H1"):
        assert isinstance(reading["marks"][mark], bool)


def test_one_run_decides_only_the_marks_it_can(knowledge):
    """compute() cannot compare a run with another, so it must not claim to."""
    once = cb.compute(knowledge)
    assert set(once["marks"]) == {"G1", "G2", "G3", "H1"}
    assert set(cb.read(knowledge)["marks"]) == set(cb.MARKS)


def test_the_anchor_is_read_for_what_it_does(reading):
    """H1 asks for the informative switches kept, not for fewer changes."""
    readers = reading["steady"]["readers"]
    assert set(readers) == {"frictionless", "stick 1/4", "anchor"}
    for stats in readers.values():
        assert set(stats) == {"switches", "into_truth", "final_correct"}
        assert stats["into_truth"] <= stats["switches"]
        assert stats["final_correct"] <= reading["steady"]["read"]
    assert reading["steady"]["read"] == f4.SAMPLE


def test_the_reading_is_the_same_twice(knowledge, reading):
    again = cb.measure(knowledge)
    assert again["moved"] == reading["moved"]
    assert again["marks"] == reading["marks"]
    assert again["sample_digest"] == reading["sample_digest"]


def test_the_take_records_the_corpus_it_read(reading):
    assert len(reading["corpus_digest"]) == 64
    assert len(reading["sample_digest"]) == 64


def test_the_anchor_is_read_on_the_same_prompts(reading):
    assert reading["steady"]["read"] <= reading["prompts"]
    assert reading["steady"]["anchor"] >= 0
    assert reading["steady"]["quarter"] >= 0


def test_the_reading_of_record_is_the_take_while_the_corpus_matches(
        monkeypatch, tmp_path):
    monkeypatch.setattr(cb, "DATA_PATH", tmp_path / "take.json")
    assert cb.state()["verdict"] == "absent"
    cb.take()
    condition = cb.state()
    assert condition["fresh"], condition
    assert condition["verdict"] == "current"
    stored = cb.measure()
    assert stored["source"] == "stored"
    assert stored["corpus"] == "current"
    assert set(stored["marks"]) == set(cb.MARKS)
