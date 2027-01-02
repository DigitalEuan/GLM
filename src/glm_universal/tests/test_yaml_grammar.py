"""Tests for the Phase 308 general YAML grammar harvest.

``studies/YAML_GRAMMAR_STUDY.md`` declares marks Y1-Y6.  These tests pin the
scalar-path records, their live source check, the general grammar shape, the
composition answers with provenance, the refusals, the old answers, the
absence of a float on the path, and the stored measurement.

*Created 16 December 2026 (Phase 308).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY: the harvest pins follow the live 1,905 records, 570 YAML and 391 study manifests, and the stored report is re-taken).*

*Last altered 28 December 2026 (T12 bookkeeping: the language pins are
leveled to the live 1,877 records, 542 YAML and 363 study manifests).*

*Last altered 23 December 2026 (Phase 487, COLOUR_CONVERSATION_FULL_STUDY:
the language pins are leveled to the live 1,876 records, 541 YAML and 362
study manifests).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY: the new
study manifest joins the harvest, so the live totals read 1,870 records
(45 prose, 535 YAML including 356 study manifests, 87 derivations and
1,290 structured records); the pins and stored language reports follow
the live harvest).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY: the new
study manifest joins the harvest, so the live totals read 1,870 records
(45 prose, 535 YAML including 356 study manifests, 87 derivations and
1,290 structured records); the pins and stored language reports follow
the live harvest).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY: the
harvest pins are leveled to the live 1,869 records, 534 YAML, 355 study
manifests, 87 derivations and 1,290 structured records; the 61 scalar-path
records are unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live totals are 1,704 records, 445 YAML and 266 study
manifests; the 61 scalar-path records are unchanged).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's manifest join the harvest, so the live totals are 1,703 records,
445 YAML and 266 study manifests; the 61 scalar-path records are unchanged).*

*Last altered 17 December 2026 (Phase 316: the YAML_ALIASES_STUDY manifest and
its 77 slice records join the harvest, so the live totals are 1,662 records,
403 YAML and 264 study manifests; the 61 scalar-path records are unchanged).*

*Last altered 16 December 2026 (Phase 312: the ARC_AGI_STUDY manifest joins
the harvest, so the live totals are 1,584 records, 325 YAML and 263 study
manifests; the 61 scalar-path records are unchanged).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest and indefinite-integral form join the harvest, so the live totals are
1,583 records, 324 YAML and 262 study manifests; the 61 scalar-path records
are unchanged).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the live totals are 1,583 records, 324 YAML and 262
study manifests; the 61 scalar-path records are unchanged).**
"""

from __future__ import annotations

import dataclasses
import importlib.util
import io
from pathlib import Path

import pytest

from glm_universal.reasoning import definition_harvest as DH
from glm_universal.reasoning import exactness
from glm_universal.reasoning import nl_composition as NC
from glm_universal.reasoning import prose_code_tasks as P306
from glm_universal.reasoning import prose_definitions as PD
from glm_universal.reasoning import prose_paragraph_tasks as P307
from glm_universal.reasoning import prose_shape_tasks as P305
from glm_universal.reasoning import yaml_grammar as YG
from glm_universal.reasoning import yaml_grammar_tasks as T
from glm_universal.runtime import router
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def harvested():
    return DH.harvest()


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


def _contains(text: str, fragment: str) -> bool:
    if any(ch.isupper() for ch in fragment):
        return fragment in text
    return fragment.lower() in text.lower()


class TestTheYamlHarvest:

    def test_scalar_paths_carry_gloss_address_and_pattern(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "yaml"
                and r.facet("pattern") == T.PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(term) for term in T.TERMS}
        assert len(rows) == len(T.TERMS)
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address").startswith(T.SOURCE + "#")
            assert record.ref == record.facet("address")
            assert record.source == "yaml:" + record.facet("address")
            assert record.facet("yaml_type") == "scalar"
            assert record.facet("address") == (
                f"{T.SOURCE}#{record.facet('yaml_path')}")
        by_term = {r.term: r for r in rows}
        assert by_term["file refs.prose"].facet("gloss") == (
            "LEECHLEAN_STUDY.md")
        assert by_term["phase"].facet("gloss") == "0"
        assert by_term["layer.primary"].facet("gloss") == '""'
        assert "442 of 442 files" in by_term["verdict"].facet("gloss")

    def test_nested_sequence_and_mapping_paths_are_all_read(self, harvested):
        rows = {r.term: r.facet("address") for r in harvested.all_records()
                if r.kind == "yaml" and r.facet("pattern") == T.PATTERN}
        assert rows["file refs.lean[3]"] == (
            T.SOURCE + "#file_refs.lean[3]")
        assert rows["marks.met[1]"] == T.SOURCE + "#marks.met[1]"
        assert rows["sections[9].heading"] == (
            T.SOURCE + "#sections[9].heading")
        assert len(rows) == 61

    def test_a_non_scalar_node_is_not_a_record(self, tmp_path, monkeypatch):
        sample = tmp_path / "sample.yaml"
        sample.write_text(
            "alpha: one\n"
            "items:\n"
            "  - two\n"
            "  - name: three\n"
            "empty: []\n"
            "blank: ''\n",
            encoding="utf-8")
        monkeypatch.setattr(YG, "_path", lambda _relative: sample)
        rows = YG.extract_records()
        assert [r["term"] for r in rows] == [
            "alpha", "items[0]", "items[1].name", "blank"]
        by_term = {r["term"]: r for r in rows}
        assert by_term["alpha"]["gloss"] == "one"
        assert by_term["items[0]"]["gloss"] == "two"
        assert by_term["items[1].name"]["gloss"] == "three"
        assert by_term["blank"]["gloss"] == '""'

    def test_total_records_live_check_and_a_change_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert checked["derivations_rechecked"] == 87
        fresh = YG.extract_records()
        assert len(fresh) == T.MINIMUM_NEW_RECORDS
        record = [r for r in harvested.all_records()
                  if r.kind == "yaml"
                  and r.facet("pattern") == T.PATTERN][0]
        changed = dataclasses.replace(record, says="changed")

        class _Changed:
            counts = {}
            records = {}
            aliases = {}
            records_total = 1

            def all_records(self):
                return (changed,)

        got = DH.verify_harvest(_Changed())          # type: ignore[arg-type]
        assert got["ok"] is False
        assert any("live source check disagrees" in x for x in got["failed"])

        changed_gloss = dataclasses.replace(
            record, facets=tuple(
                (key, value + " changed" if key == "gloss" else value)
                for key, value in record.facets))

        class _ChangedGloss:
            counts = {}
            records = {}
            aliases = {}
            records_total = 1

            def all_records(self):
                return (changed_gloss,)

        got_gloss = DH.verify_harvest(_ChangedGloss())  # type: ignore[arg-type]
        assert got_gloss["ok"] is False
        assert any("live source check disagrees" in x
                   for x in got_gloss["failed"])

    def test_the_declared_source_is_live_from_disk(self):
        assert all(YG.source_digests().values())
        rows = YG.extract_records()
        assert len(rows) == T.MINIMUM_NEW_RECORDS
        assert {r["pattern"] for r in rows} == {T.PATTERN}
        by_term = {r["term"]: r for r in rows}
        assert by_term["file refs.prose"]["gloss"] == "LEECHLEAN_STUDY.md"
        assert by_term["marks.met[1]"]["gloss"] == "I3"
        assert by_term["phase"]["gloss"] == "0"


class TestTheYamlComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_yaml_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "yaml:" in got.answer
        assert "LEECHLEAN_STUDY.yaml#" in got.answer

    def test_the_router_and_default_command_line_answer_new_paths(
            self, session):
        first = router.route(session, "what is file_refs.prose?")
        assert first.answered is True
        assert "LEECHLEAN_STUDY.md" in first.text
        assert "LEECHLEAN_STUDY.yaml#file_refs.prose" in first.text
        last = router.route(session, "what is phase?")
        assert last.answered is True
        assert "0" in last.text
        assert "LEECHLEAN_STUDY.yaml#phase" in last.text
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is marks.met[1]?"], out=out) == 0
        assert "I3" in out.getvalue()

    def test_the_declared_terms_are_exactly_the_live_terms(self):
        expected = {DH.normalise_term(term) for term in T.TERMS}
        assert {row["term"] for row in YG.extract_records()} == expected

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_yaml_term_refuses_with_the_gap_named(
            self, rid, question, marker, fragments):
        got = NC.answer(question)
        assert got is not None and got.ok is False
        assert marker in got.error
        for fragment in fragments:
            assert fragment in got.error.lower()

    @pytest.mark.parametrize("oid, question, fragment", T.OLD_CONTROLS)
    def test_old_answers_are_kept(self, session, oid, question, fragment):
        routed = router.route(session, question)
        assert routed.answered is True, (oid, routed.text)
        assert fragment in routed.text

    def test_earlier_language_records_stay_intact(self, harvested):
        all_records = harvested.all_records()
        prose = [r for r in all_records if r.kind == "prose"]
        p303_sources = {r["source"] for r in PD.extract_records()}
        assert len(prose) == 45
        assert sum(1 for r in prose if r.source in p303_sources) == 6
        assert sum(1 for r in prose
                   if r.facet("pattern") == "bullet:bold-term") == 6
        assert sum(1 for r in prose
                   if r.facet("pattern") in {
                       P305.OBJECT_TABLE_PATTERN, P305.TERM_TABLE_PATTERN,
                       P305.BULLET_PATTERN}) == 15
        assert sum(1 for r in prose
                   if r.facet("pattern") in {
                       P306.NOTATION_PATTERN,
                       P306.EQUATION_PATTERN}) == 11
        assert sum(1 for r in prose
                   if r.facet("pattern") == P307.PATTERN) == 7
        yaml_rows = [r for r in all_records if r.kind == "yaml"]
        assert len(yaml_rows) == 570
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == "yaml:verdict") == 391
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == "yaml:witness") == 1
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == T.PATTERN) == 61


class TestTheMeasurement:

    def test_no_float_site_on_the_yaml_path(self):
        assert exactness.module_float_sites(Path(YG.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = YG.yaml_grammar_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = YG.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["shapes"]["records"] == 61
        assert stored["shapes"]["by_pattern"] == {T.PATTERN: 61}
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"] == {
            "studies": 391, "witness": 1, "yaml": 570}
        assert stored["structured"]["records_total"] == 1290
        assert stored["structured"]["intact"] is True
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6), ("phase_307", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == YG.module_digest()
        assert stored["shapes"]["sources"] == YG.source_digests()

    def test_the_yaml_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = YG.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["yaml_grammar"] = "0" * 64
        monkeypatch.setattr(YG, "source_digests", lambda: moved)
        state = YG.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "YAML_GRAMMAR_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 308." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
