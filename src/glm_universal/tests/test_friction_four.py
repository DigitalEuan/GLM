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
    return f4.measure(knowledge)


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


def test_the_four_marks_that_must_hold_do(reading):
    for mark in ("F1", "F3", "F4", "F5"):
        assert reading["marks"][mark], mark


def test_the_reading_is_the_same_twice(knowledge, reading):
    again = f4.measure(knowledge)
    assert again["prompts"] == reading["prompts"]
    assert again["basin"] == reading["basin"]
    assert again["moved"] == reading["moved"]
    assert again["marks"] == reading["marks"]


def test_the_report_names_every_declared_mark(reading):
    assert f4.MARKS == ("F1", "F2", "F3", "F4", "F5")
    assert set(reading["marks"]) == set(f4.MARKS)
    assert reading["basin"] in dict(reading["counts"])
