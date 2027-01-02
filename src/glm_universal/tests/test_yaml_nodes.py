"""Tests for the Phase 318 YAML non-scalar node harvest.

``studies/YAML_NODES_STUDY.md`` declares marks N1-N6.  These tests pin the
node records, their live source check, the node shape, the composition answers
with provenance, the refusals, the old answers, the absence of a float on the
path, and the stored measurement.

*Created 17 December 2026 (Phase 318).*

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

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY: the
harvest pins are leveled to the live 1,869 records, 534 YAML, 355 study
manifests, 87 derivations and 1,290 structured records; the 40 non-scalar
records are unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live totals are 1,704 records, 445 YAML and 266 study
manifests; the 40 non-scalar node records are unchanged).*

*Last altered 17 December 2026 (Phase 318 review: the node records and live
terms are checked in declared document order).*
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
from glm_universal.reasoning import yaml_alias_tasks as YAT
from glm_universal.reasoning import yaml_grammar_tasks as YGT
from glm_universal.reasoning import yaml_node_tasks as T
from glm_universal.reasoning import yaml_nodes as YN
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


class TestTheNodeHarvest:

    def test_node_records_carry_gloss_address_and_facets(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "yaml"
                and r.facet("pattern") == T.PATTERN]
        assert [r.term for r in rows] == [
            DH.normalise_term(term) for term in T.TERMS]
        assert len(rows) == T.MINIMUM_NEW_RECORDS
        kinds = {"mapping": 0, "sequence": 0}
        empty = 0
        for record in rows:
            path = record.facet("yaml_path")
            kind = record.facet("yaml_type")
            size = record.facet("yaml_size")
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address") == f"{T.SOURCE}#{path}"
            assert record.ref == record.facet("address")
            assert record.source == "yaml:" + record.facet("address")
            assert kind in kinds
            assert size and size.isdigit()
            assert record.facet("yaml_empty") == (
                "yes" if size == "0" else "no")
            assert record.facet("gloss").startswith(kind + " with ")
            kinds[kind] += 1
            if size == "0":
                empty += 1
        assert kinds == {"mapping": 14, "sequence": 26}
        assert empty == 18
        by_term = {r.term: r for r in rows}
        assert by_term["controls"].facet("gloss") == "sequence with 0 items"
        assert by_term["file refs"].facet("gloss") == (
            "mapping with 8 entries")
        assert by_term["directives"].facet("gloss") == "sequence with 1 item"
        assert by_term["sections"].facet("gloss") == "sequence with 10 items"
        assert by_term["sections[0]"].facet("gloss") == (
            "mapping with 2 entries")

    def test_no_scalar_record_sits_at_a_node_path(self, harvested):
        node_terms = {r.term for r in harvested.all_records()
                      if r.kind == "yaml"
                      and r.facet("pattern") == T.PATTERN}
        scalar_terms = {r.term for r in harvested.all_records()
                        if r.kind == "yaml"
                        and r.facet("pattern") == YGT.PATTERN}
        assert node_terms
        assert scalar_terms
        assert node_terms.isdisjoint(scalar_terms)

    def test_total_records_live_check_and_a_change_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert checked["derivations_rechecked"] == 87
        fresh = YN.extract_records()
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
        assert all(YN.source_digests().values())
        rows = YN.extract_records()
        assert len(rows) == T.MINIMUM_NEW_RECORDS
        assert {r["pattern"] for r in rows} == {T.PATTERN}
        by_term = {r["term"]: r for r in rows}
        assert by_term["controls"]["gloss"] == "sequence with 0 items"
        assert by_term["file refs"]["gloss"] == "mapping with 8 entries"
        assert ("yaml_empty", "yes") in by_term["controls"]["facets"]
        assert ("yaml_empty", "no") in by_term["file refs"]["facets"]
        assert ("yaml_size", "10") in by_term["sections"]["facets"]


class TestTheNodeComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "yaml:" in got.answer
        assert "LEECHLEAN_STUDY.yaml#" in got.answer

    def test_the_router_and_default_command_line_answer_node_paths(
            self, session):
        first = router.route(session, "what is controls?")
        assert first.answered is True
        assert "sequence with 0 items" in first.text
        assert "LEECHLEAN_STUDY.yaml#controls" in first.text
        last = router.route(session, "what is sections[0]?")
        assert last.answered is True
        assert "mapping with 2 entries" in last.text
        assert "LEECHLEAN_STUDY.yaml#sections[0]" in last.text
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is file_refs?"], out=out) == 0
        assert "mapping with 8 entries" in out.getvalue()

    def test_the_declared_terms_are_exactly_the_live_terms(self):
        expected = [DH.normalise_term(term) for term in T.TERMS]
        assert [row["term"] for row in YN.extract_records()] == expected

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_node_term_refuses_with_the_gap_named(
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
                   if r.facet("pattern") == YGT.PATTERN) == 61
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == YAT.SCALAR_PATTERN) == 75
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == YAT.ALIAS_PATTERN) == 2
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == T.PATTERN) == 40


class TestTheMeasurement:

    def test_no_float_site_on_the_node_path(self):
        assert exactness.module_float_sites(Path(YN.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = YN.yaml_nodes_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = YN.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["shapes"]["records"] == 40
        assert stored["shapes"]["by_pattern"] == {T.PATTERN: 40}
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"] == {
            "studies": 391, "witness": 1, "yaml": 570,
            "scalar_paths": 61, "slice_scalars": 75, "slice_aliases": 2,
            "non_scalar": 40}
        assert stored["structured"]["records_total"] == 1290
        assert stored["structured"]["intact"] is True
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6), ("phase_307", 6),
                          ("phase_308", 6), ("phase_309", 6),
                          ("phase_310", 6), ("phase_316", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == YN.module_digest()
        assert stored["shapes"]["sources"] == YN.source_digests()

    def test_the_node_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = YN.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["yaml_nodes"] = "0" * 64
        monkeypatch.setattr(YN, "source_digests", lambda: moved)
        state = YN.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "YAML_NODES_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 318." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
        assert "25 tests" in text
