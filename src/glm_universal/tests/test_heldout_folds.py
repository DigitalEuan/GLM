"""Tests for the held-out folds dealt by path digest (Phase 351).

*Created 18 December 2026 (Phase 351).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal import integrity
from glm_universal.knowledge import confidence_curve as ccv
from glm_universal.knowledge import heldout_folds as hf
from glm_universal.knowledge import heldout_folds_tasks as tasks
from glm_universal.knowledge import reader as rd
from glm_universal.knowledge import source_tiers as stt
from glm_universal.knowledge import study as cks
from glm_universal.reasoning import exactness


def _docs(paths):
    documents = []
    for path in paths:
        doc = rd.read_bytes(path, b"One small sentence about the fold deal.")
        assert doc is not None, path
        documents.append(doc)
    return tuple(documents)


def test_report_meets_marks_and_has_no_float_site():
    report = hf.folds_report()
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["F1", "F2", "F3", "F4"], "missed": [],
    }
    assert report["checks"]["one_definition_ok"] is True
    assert report["checks"]["stored_measurements_unchanged"] is True
    for name, statement, held in hf.marks(report):
        assert statement == dict(hf.MARKS)[name]
        assert held is True
    root = Path(hf.__file__).resolve().parent.parent
    for name in hf._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name


def test_fold_map_is_path_digest_and_fold_4_held():
    declared = tasks.FOLD_MAP
    pairs = declared["folds_by_path"]
    assert cks.FOLDS == declared["folds"] == 5
    assert cks.HELD == declared["held_fold"] == 4
    for path, fold in pairs:
        assert cks.fold_of(path) == fold
        assert fold == int(integrity.sha256_hex(path.encode("utf-8")), 16) % 5
    train, held = cks.heldout_split(_docs([p for p, _ in pairs]))
    assert [d.path for d in held] == ["notes/larch.md"]
    assert [d.path for d in train] == [
        "notes/elm.md", "notes/maple.md", "notes/oak.md", "notes/pine.md"]
    assert sorted(d.path for d in train + held) == sorted(p for p, _ in pairs)


def test_adding_a_document_keeps_existing_folds_and_sides():
    declared = tasks.STABLE_ADD
    base = declared["base"]
    added = declared["added"]
    assert cks.fold_of(added) == declared["added_fold"] == 1
    base_folds = {p: cks.fold_of(p) for p in base}
    before_train, before_held = cks.heldout_split(_docs(base))
    after_train, after_held = cks.heldout_split(_docs(base + (added,)))
    assert [d.path for d in before_held] == list(declared["base_held"])
    assert [d.path for d in before_train] == list(declared["base_train"])
    assert [d.path for d in after_held] == list(declared["after_held"])
    assert [d.path for d in after_train] == list(declared["after_train"])
    for path in base:
        assert cks.fold_of(path) == base_folds[path]
        assert (path in [d.path for d in after_train]) == (
            path in [d.path for d in before_train])
        assert (path in [d.path for d in after_held]) == (
            path in [d.path for d in before_held])
    rev_train, rev_held = cks.heldout_split(_docs(tuple(reversed(base))))
    assert [d.path for d in rev_train] == [d.path for d in before_train]
    assert [d.path for d in rev_held] == [d.path for d in before_held]
    sorted_after = sorted(base + (added,))
    assert [p for i, p in enumerate(sorted_after) if i % 5 == 4] == \
        list(declared["old_index_held_after"])


def test_fold_rule_is_shared_and_stored_measurements_untouched():
    assert ccv.fold_of is cks.fold_of
    assert (ccv.FOLDS, ccv.HELD_FOLD, ccv.CALIBRATION_FOLD) == \
        (cks.FOLDS, cks.HELD, 3) == (5, 4, 3)
    before = {
        "study": (cks.state(), Path(cks.DATA_PATH).read_bytes()
                  if Path(cks.DATA_PATH).exists() else None),
        "source_tiers": (stt.state(), Path(stt.DATA_PATH).read_bytes()
                         if Path(stt.DATA_PATH).exists() else None),
    }
    report = hf.folds_report()
    after = {
        "study": (cks.state(), Path(cks.DATA_PATH).read_bytes()
                  if Path(cks.DATA_PATH).exists() else None),
        "source_tiers": (stt.state(), Path(stt.DATA_PATH).read_bytes()
                         if Path(stt.DATA_PATH).exists() else None),
    }
    assert before == after
    assert report["checks"]["stored_measurements_unchanged"] is True
