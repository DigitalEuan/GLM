"""The one definition of the pinned take, read on its own.

*Created 12 December 2026 (Phase 226: the pattern `friction_four` and
`contact_basin` had written twice, tested where it now lives).*
"""
from __future__ import annotations

from glm_universal.knowledge import friction_four as f4
from glm_universal.knowledge import contact_basin as cb
from glm_universal.knowledge import take_pin as tp


def test_nothing_stored_is_named_absent(tmp_path):
    path = tmp_path / "take.json"
    assert tp.stored(path) is None
    condition = tp.state(path, "a" * 64)
    assert condition["verdict"] == "absent"
    assert condition["fresh"] is False


def test_a_take_carries_the_corpus_it_read(tmp_path):
    path = tmp_path / "take.json"
    tp.write(path, {"corpus_digest": "b" * 64, "marks": {"X1": True}})
    assert tp.state(path, "b" * 64)["verdict"] == "current"
    assert tp.state(path, "b" * 64)["fresh"] is True
    assert tp.state(path, "c" * 64)["verdict"] == "stale"
    assert tp.stored(path)["marks"] == {"X1": True}


def test_the_stored_take_is_the_reading_of_record(tmp_path):
    path = tmp_path / "take.json"
    tp.write(path, {"corpus_digest": "d" * 64, "prompts": 64})
    stored = tp.measure(path, lambda: {"prompts": 1}, "d" * 64)
    assert stored["source"] == "stored"
    assert stored["corpus"] == "current"
    assert stored["prompts"] == 64
    live = tp.measure(path, lambda: {"prompts": 1}, "e" * 64)
    assert live["source"] == "live"
    assert live["corpus"] == "stale"
    assert live["prompts"] == 1


def test_a_broken_take_is_not_a_take(tmp_path):
    path = tmp_path / "take.json"
    path.write_text("{not json", encoding="utf-8")
    assert tp.stored(path) is None
    assert tp.state(path, "f" * 64)["verdict"] == "absent"


def test_both_friction_takes_use_the_one_module():
    assert f4.tp is tp
    assert cb.tp is tp
