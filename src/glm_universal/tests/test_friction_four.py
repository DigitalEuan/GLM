"""The fourth friction line: the address sample and the attractor census.

*Created 12 December 2026 (Phase 223: the marks of
``studies/FRICTION_FOUR_STUDY.md`` §3, read on the module that computes them).*
"""
from __future__ import annotations

import pytest

from glm_universal.knowledge import friction as fr
from glm_universal.knowledge import friction_four as f4
from glm_universal.knowledge import model as mdl


@pytest.fixture(scope="module")
def knowledge():
    return mdl.load()


@pytest.fixture(scope="module")
def sample(knowledge):
    return f4.address_sample(knowledge)


@pytest.fixture(scope="module")
def reading(knowledge):
    return f4.read(knowledge)


def test_the_sample_is_choosen_by_address(sample):
    assert len(sample) == f4.SAMPLE
    addresses = [f4._address(s) for s in sample]
    assert addresses == sorted(addresses)
    assert len({s.address for s in sample}) == len(sample)


def test_the_sample_sits_inside_the_held_out_sentences(sample, knowledge):
    held = {s.address for s in fr.sample(knowledge)}
    assert all(s.address in held for s in sample)


def test_the_census_accounts_for_every_prompt(reading):
    counts = dict(reading["counts"])
    assert reading["prompts"] == f4.SAMPLE
    assert sum(count for _token, count in reading["counts"]) + \
        reading["refused"] >= reading["basin_count"]
    assert counts


def test_the_basin_is_the_most_taken_token(reading):
    top = reading["counts"][0]
    assert top[0] == reading["basin"]
    assert top[1] == reading["basin_count"]
    assert all(count <= reading["basin_count"]
               for _token, count in reading["counts"])


def test_a_token_everyone_takes_scores_nothing(knowledge):
    """If every candidate is in the basin, every score is zero: a refusal."""
    model = fr.hold_out_model(knowledge, fr.sample(knowledge)[:1])
    history = ["the"]
    top = fr.tallest(model, history, fr.TOUCH)
    assert top, "the row has a candidate"
    total = 64
    every = {token: total for token, _count in top}
    assert f4.discounted_choice(model, history, every, total) is None


def test_the_marks_that_must_hold_do(reading):
    """F1 is accounting, F4 and F5 are determinism; F2 and F3 are findings."""
    for mark in ("F1", "F4", "F5"):
        assert reading["marks"][mark], mark
    assert isinstance(reading["marks"]["F2"], bool)
    assert isinstance(reading["marks"]["F3"], bool)


def test_one_run_decides_only_three_marks(knowledge):
    """compute() cannot compare a run with another, so it must not claim to."""
    once = f4.compute(knowledge)
    assert set(once["marks"]) == {"F1", "F2", "F3"}
    assert set(f4.read(knowledge)["marks"]) == set(f4.MARKS)


def test_the_reading_is_the_same_twice(knowledge, reading):
    again = f4.measure(knowledge)
    assert again["prompts"] == reading["prompts"]
    assert again["basin"] == reading["basin"]
    assert again["moved"] == reading["moved"]
    assert again["marks"] == reading["marks"]


def test_the_report_names_every_declared_mark(reading):
    assert f4.MARKS == ("F1", "F2", "F3", "F4", "F5")
    assert set(reading["marks"]) == set(f4.MARKS)
    assert isinstance(reading["basin"], str)


def test_a_take_records_the_corpus_it_read(reading):
    """A take says which corpus it read, so a moved corpus can be named."""
    assert len(reading["corpus_digest"]) == 64
    assert len(reading["sample_digest"]) == 64


def test_the_reading_of_record_is_the_take_while_the_corpus_matches(
        monkeypatch, tmp_path):
    monkeypatch.setattr(f4, "DATA_PATH", tmp_path / "take.json")
    assert f4.state()["verdict"] == "absent"
    f4.take()
    condition = f4.state()
    assert condition["fresh"], condition
    assert condition["verdict"] == "current"
    reading = f4.measure()
    assert reading["source"] == "stored"
    assert reading["corpus"] == "current"
    assert set(reading["marks"]) == set(f4.MARKS)
