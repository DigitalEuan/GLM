"""Tests for the other corpus readers read by tier (Phase 355).

*Created 18 December 2026 (Phase 355).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.knowledge import source_tiers as stt
from glm_universal.knowledge import tier_readers as tr
from glm_universal.knowledge import tier_readers_tasks as tasks
from glm_universal.knowledge import word_address as wa
from glm_universal.reasoning import exactness


def test_report_meets_marks_on_control_corpus_and_has_no_float_site():
    whole, written = tr._control_knowledge()
    report = tr.tier_readers_report(knowledge=whole, written=written)
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["R1", "R2", "R3", "R4", "R5"], "missed": [],
    }
    assert report["checks"]["stored_measurements_unchanged"] is True
    assert report["checks"]["exact_path_ok"] is True
    assert all(held for _, _, held in tr.marks(report))
    assert all(report["control"]["checks"].values())
    root = Path(tr.__file__).resolve().parent.parent
    for name in tr._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name


def test_control_corpus_slices_by_tier():
    written_docs, supplied_docs = tr._control_documents()
    assert len(written_docs) == tasks.CONTROL["documents"]["written"]
    assert len(supplied_docs) == tasks.CONTROL["documents"]["supplied"]
    assert all(stt.tier_of(d.path) != "supplied" for d in written_docs)
    assert all(stt.tier_of(d.path) == "supplied" for d in supplied_docs)
    whole, written = tr._control_knowledge()
    assert len(whole.documents) == tasks.CONTROL["documents"]["whole"]
    assert len(written.documents) == tasks.CONTROL["documents"]["written"]
    assert all(stt.tier_of(d.path) != "supplied" for d in written.documents)


def test_control_readers_change_as_declared_when_supplied_is_added():
    control = tr._control_report()
    declared = tasks.CONTROL
    assert control["checks"] == {
        "slices_ok": True, "similar_ok": True, "contexts_ok": True,
        "address_ok": True, "respell_ok": True,
    }
    for word, expected in declared["similar"].items():
        assert control["similar"][word]["written"] == expected["written"]
        assert control["similar"][word]["whole"] == expected["whole"]
        assert control["similar"][word]["written"] != control["similar"][word]["whole"]
    assert control["contexts"]["alpha"]["written"] == declared["context_sets"]["alpha"]["written"]
    assert control["contexts"]["alpha"]["whole"] == declared["context_sets"]["alpha"]["whole"]
    assert control["address"]["whole_only"] == list(declared["address"]["whole_extra"])
    assert control["respell"]["lost"] == list(declared["respell"]["lost"])
    assert control["respell"]["gained"] == list(declared["respell"]["gained"])
    assert control["respell"]["alpha_coordinates_differ"] is True


def test_slice_reading_reports_similar_address_context_and_respell():
    whole, written = tr._control_knowledge()
    report = tr.tier_readers_report(knowledge=whole, written=written)
    reading = report["reading"]
    assert reading["probes"] == ["alpha", "beta"]
    sim = reading["similar"]
    assert sim["probes"] == 2
    assert sum(sim["counts"].values()) == sim["probes"]
    assert sim["counts"]["changed"] == 2
    addr = reading["address"]
    assert addr["same_address"] + addr["changed_address"] == addr["shared_words"]
    assert addr["distinct_vectors"] == addr["distinct_addresses"]
    assert addr["whole_only"] == ["gamma", "joins"]
    assert addr["probe_counts"]["changed"] == 2
    ctx = reading["contexts"]
    assert ctx["shared_words"] == 24
    assert ctx["same_sets"] == 21
    assert ctx["grown_sets"] == 3
    assert ctx["written_only"] == []
    rsp = reading["respell"]
    assert rsp["gained"] == []
    assert rsp["lost"] == ["gamma", "joins"]
    assert rsp["same_coordinates"] == 0
    assert rsp["changed_coordinates"] == 24


def test_slice_builder_keeps_only_written_documents():
    whole, _ = tr._control_knowledge()
    written = tr._written_slice(whole)
    assert len(written.documents) == 24
    assert all(stt.tier_of(d.path) != "supplied" for d in written.documents)
    assert "gamma" not in written.contexts
    assert "gamma" in whole.contexts
    #  The address book of the written slice has its own digest and anchors.
    book = wa.address_book(written, "window")
    assert book["digest"] == written.digest
    assert len(book["anchors"]) == 24
