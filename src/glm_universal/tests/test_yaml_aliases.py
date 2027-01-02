"""Tests for the Phase 316 YAML anchors-and-aliases slice harvest.

``studies/YAML_ALIASES_STUDY.md`` declares marks A1-A6.  These tests pin the
slice records, their live source check, the alias shape, the composition
answers with provenance, the refusals, the old answers, the absence of a float
on the path, and the stored measurement.

*Created 17 December 2026 (Phase 316).*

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
manifests, 87 derivations and 1,290 structured records; the 77 slice records
are unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live totals are 1,704 records, 445 YAML and 266 study
manifests; the 77 slice records are unchanged).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's manifest join the harvest, so the live totals are 1,703 records,
445 YAML and 266 study manifests; the 77 slice records are unchanged).*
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
from glm_universal.reasoning import yaml_alias_tasks as T
from glm_universal.reasoning import yaml_aliases as YA
from glm_universal.reasoning import yaml_grammar_tasks as YGT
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


class TestTheAliasHarvest:

    def test_slice_records_carry_gloss_address_and_pattern(self, harvested):
        scalar_rows = [r for r in harvested.all_records()
                       if r.kind == "yaml"
                       and r.facet("pattern") == T.SCALAR_PATTERN]
        alias_rows = [r for r in harvested.all_records()
                      if r.kind == "yaml"
                      and r.facet("pattern") == T.ALIAS_PATTERN]
        assert {r.term for r in scalar_rows} == {
            DH.normalise_term(term) for term in T.SCALAR_TERMS}
        assert {r.term for r in alias_rows} == {
            DH.normalise_term(term) for term in T.ALIAS_TERMS}
        assert len(scalar_rows) == T.MINIMUM_SCALARS
        assert len(alias_rows) == T.MINIMUM_ALIASES
        for record in scalar_rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address").startswith(T.SOURCE + "#")
            assert record.ref == record.facet("address")
            assert record.source == "yaml:" + record.facet("address")
            assert record.facet("yaml_type") == "scalar"
            assert record.facet("address") == (
                f"{T.SOURCE}#{record.facet('yaml_path')}")
        declared = {DH.normalise_term(path): (target, anchor)
                    for path, target, anchor in T.ALIASES}
        for record in alias_rows:
            assert record.complete is True
            assert record.facet("gloss") == (
                f"alias of {record.facet('alias_of')}")
            assert record.facet("address").startswith(T.SOURCE + "#")
            assert record.ref == record.facet("address")
            assert record.source == "yaml:" + record.facet("address")
            assert record.facet("yaml_type") == "alias"
            assert record.facet("address") == (
                f"{T.SOURCE}#{record.facet('yaml_path')}")
            assert declared[record.term] == (
                record.facet("alias_of"), record.facet("anchor"))

    def test_alias_paths_do_not_duplicate_scalar_records(self, harvested):
        scalar_rows = [r for r in harvested.all_records()
                       if r.kind == "yaml"
                       and r.facet("pattern") == T.SCALAR_PATTERN]
        alias_rows = [r for r in harvested.all_records()
                      if r.kind == "yaml"
                      and r.facet("pattern") == T.ALIAS_PATTERN]
        alias_paths = {r.facet("yaml_path") for r in alias_rows}
        assert alias_paths == {"items[11].evidence", "items[12].evidence"}
        for record in scalar_rows:
            path = record.facet("yaml_path")
            assert not any(path == alias_path or path.startswith(alias_path + ".")
                           or path.startswith(alias_path + "[")
                           for alias_path in alias_paths)
        terms = {r.term for r in scalar_rows}
        assert DH.normalise_term("items[11].studies[0]") in terms
        assert DH.normalise_term("items[11].evidence[0]") not in terms
        assert DH.normalise_term("items[12].studies[1]") in terms
        assert DH.normalise_term("items[12].evidence[1]") not in terms

    def test_total_records_live_check_and_a_change_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert checked["derivations_rechecked"] == 87
        fresh = YA.extract_records()
        assert len(fresh) == T.MINIMUM_NEW_RECORDS
        record = [r for r in harvested.all_records()
                  if r.kind == "yaml"
                  and r.facet("pattern") == T.SCALAR_PATTERN][0]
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
        assert all(YA.source_digests().values())
        rows = YA.extract_records()
        assert len(rows) == T.MINIMUM_NEW_RECORDS
        assert {r["pattern"] for r in rows} == {
            T.SCALAR_PATTERN, T.ALIAS_PATTERN}
        by_term = {r["term"]: r for r in rows}
        assert by_term["items[11].id"]["gloss"] == "devops_ladder"
        assert by_term["items[12].id"]["gloss"] == "GLM_Pipeline_Kit"
        assert by_term["items[11].evidence"]["gloss"] == (
            "alias of items[11].studies")
        assert by_term["items[12].evidence"]["gloss"] == (
            "alias of items[12].studies")
        assert ("anchor", "id001") in by_term["items[11].evidence"]["facets"]
        assert ("anchor", "id002") in by_term["items[12].evidence"]["facets"]


class TestTheAliasComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "yaml:" in got.answer
        assert "INTAKE_snapshot.yaml#" in got.answer

    def test_the_router_and_default_command_line_answer_alias_paths(
            self, session):
        first = router.route(session, "what is items[11].evidence?")
        assert first.answered is True
        assert "alias of items[11].studies" in first.text
        assert "INTAKE_snapshot.yaml#items[11].evidence" in first.text
        last = router.route(session, "what is items[12].studies[1]?")
        assert last.answered is True
        assert "PIPELINE_ASK_STUDY" in last.text
        assert "INTAKE_snapshot.yaml#items[12].studies[1]" in last.text
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is items[11].evidence?"], out=out) == 0
        assert "alias of items[11].studies" in out.getvalue()

    def test_the_declared_terms_are_exactly_the_live_terms(self):
        expected = {DH.normalise_term(term) for term in
                    T.SCALAR_TERMS + T.ALIAS_TERMS}
        assert {row["term"] for row in YA.extract_records()} == expected

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_alias_term_refuses_with_the_gap_named(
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
                   if r.facet("pattern") == T.SCALAR_PATTERN) == 75
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == T.ALIAS_PATTERN) == 2


class TestTheMeasurement:

    def test_no_float_site_on_the_alias_path(self):
        assert exactness.module_float_sites(Path(YA.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = YA.yaml_aliases_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = YA.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["shapes"]["records"] == 77
        assert stored["shapes"]["by_pattern"] == {
            T.SCALAR_PATTERN: 75, T.ALIAS_PATTERN: 2}
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"] == {
            "studies": 391, "witness": 1, "yaml": 570}
        assert stored["structured"]["records_total"] == 1290
        assert stored["structured"]["intact"] is True
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6), ("phase_307", 6),
                          ("phase_308", 6), ("phase_309", 6),
                          ("phase_310", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == YA.module_digest()
        assert stored["shapes"]["sources"] == YA.source_digests()

    def test_the_alias_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = YA.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["yaml_aliases"] = "0" * 64
        monkeypatch.setattr(YA, "source_digests", lambda: moved)
        state = YA.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "YAML_ALIASES_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 316." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
