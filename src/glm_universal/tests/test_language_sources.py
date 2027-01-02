"""Tests for the Phase 304 language-source harvest.

``studies/LANGUAGE_SOURCES_STUDY.md`` declares marks L1-L6.  These tests pin
the six bullet-prose records, the YAML study and witness records, their live
source check, the composition answers with provenance, the refusals, the old
answers, the absence of a float on the path, and the stored measurement.

*Created 16 December 2026 (Phase 304).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY: the
language pins are leveled to the live 1,905 records, 570 YAML and 391 study
manifests, 398 extracted records and 392 YAML rows, and the stored reports
are re-taken).*

*Last altered 28 December 2026 (T12 bookkeeping: the language pins are
leveled to the live 1,877 records, 542 YAML and 363 study manifests, and the
stored language and prose-definition reports are re-taken).*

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
harvest pins are leveled to the live 1,869 records -- 45 prose, 534 YAML
including 355 study manifests, 87 derivations and 1,290 structured records --
and the stored language report counts follow the live harvest).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live total is 1,704, prose 45 and YAML 445; this study's
extractor returns 273 records).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's manifest join the harvest, so the live total is 1,703, prose 45
and YAML 444; this study's extractor returns 272 records).*

*Last altered 17 December 2026 (Phase 316: the YAML_ALIASES_STUDY manifest and
its 77 slice records join the harvest, so the live total is 1,662, prose 45
and YAML 403; this study's extractor adds the new manifest to its YAML set,
271 records).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest joins the harvest, so the live total is 1,583, prose 45 and YAML 324;
this study's extractor adds the new manifest to its YAML set, 269 records).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the live total is 1,583, prose 45 and YAML 324; this
study's extractor adds the new manifest to its YAML set, 269 records).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records and this round's manifest join the harvest, so the live total is
1,580, prose 45 and YAML 322; this study's extractor adds the new manifest
to its YAML set, 267 records).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records
and this round's manifest join the harvest, so the live total is 1,518, prose
45 and YAML 260; this study's extractor adds the new manifest to its YAML
set, 266 records).*

*Last altered 16 December 2026 (Phase 306: 11 code-block prose records and
this round's manifest join the harvest, so the live total is 1,510, prose 38
and YAML 259; this study's extractor adds the new manifest to its YAML set,
265 records).*

*Last altered 16 December 2026 (Phase 305: 15 definition-table and
plain-term-bullet prose records and this round's manifest join the harvest,
so the live total is 1,498, prose 27 and YAML 258; this study's extractor
adds the new manifest to its YAML set, 264 records).*

*Last altered 16 December 2026 (review: study facets are checked from the
declared field list, and the default command line is checked too).*
"""

from __future__ import annotations

import dataclasses
from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import definition_harvest as DH
from glm_universal.reasoning import exactness
from glm_universal.reasoning import language_sources as LS
from glm_universal.reasoning import language_tasks as T
from glm_universal.reasoning import nl_composition as NC
from glm_universal.reasoning import prose_definitions as PD
from glm_universal.reasoning import prose_shape_tasks as PT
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


class TestTheLanguageHarvest:

    def test_six_bullet_prose_records_carry_their_lines_and_pattern(
            self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.source.startswith("prose:" + T.BULLET_SOURCE)]
        assert {r.term for r in rows} == {
            DH.normalise_term(term) for term in T.BULLET_TERMS}
        assert len(rows) == len(T.BULLET_TERMS)
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address")
            assert record.facet("pattern") == "bullet:bold-term"
            assert record.ref == record.facet("address")
            assert record.source == f"prose:{record.facet('address')}"
            assert record.facet("address").startswith(T.BULLET_SOURCE + "#l")
        by_term = {r.term: r for r in rows}
        assert "four outward normals" in by_term["non overlap"].facet("gloss")
        assert "[0, L]" in by_term["walls"].facet("gloss")
        assert "contact forces" in by_term["squeeze"].facet("gloss")

    def test_study_manifests_are_read_as_yaml_language_records(self, harvested):
        rows = [r for r in harvested.all_records() if r.kind == "yaml"]
        studies = [r for r in rows if r.source.startswith("yaml:studies/")]
        assert len(studies) >= T.STUDY_MINIMUM
        by_term = {r.term: r for r in studies}
        record = by_term["square table study"]
        assert record.complete is True
        assert record.facet("pattern") == "yaml:verdict"
        assert record.facet("address") == "studies/SQUARE_TABLE_STUDY.yaml#verdict"
        assert record.source == "yaml:" + record.facet("address")
        assert record.ref == record.facet("address")
        assert record.facet("title")
        assert record.facet("question")
        assert "authoritative" in record.facet("verdict")
        assert record.facet("deciding_figure")
        for row in studies:
            assert row.facet("pattern") == "yaml:verdict"
            assert row.facet("address").startswith("studies/")
            for key in T.YAML_STUDY_FIELDS:
                if key != "id":
                    assert row.facet(key), (row.term, key)

    def test_the_witness_yaml_is_read_with_exact_rational_fields(self,
                                                                 harvested):
        witness = [r for r in harvested.all_records()
                   if r.facet("pattern") == "yaml:witness"]
        assert len(witness) == 1
        record = witness[0]
        assert record.term == DH.normalise_term(T.YAML_WITNESS_TERM)
        assert record.complete is True
        assert record.facet("n") == "299"
        assert record.facet("squares") == "299"
        assert record.facet("square_size") == "1"
        side = record.facet("side")
        assert side.startswith("3560247706795812422293947620670679551/")
        assert str(Fraction(side)) == side
        assert Fraction(side) > 1
        assert record.facet("address") == T.YAML_WITNESS + "#witness"
        assert record.source == "yaml:" + record.facet("address")
        assert "299 unit squares" in record.facet("gloss")

    def test_total_records_and_live_check_hold_and_a_change_fails(
            self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert PT.TOTAL_RECORDS > T.TOTAL_RECORDS
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert len(harvested.all_records()) == 1905
        fresh = LS.extract_records()
        assert len(fresh) == 398
        record = [r for r in harvested.all_records()
                  if r.kind == "yaml"][0]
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

    def test_the_declared_sources_are_live_from_disk(self):
        assert LS.bullet_source_digest()
        assert LS.yaml_source_digest()
        rows = LS.extract_records()
        assert {r["kind"] for r in rows} == {"prose", "yaml"}
        bullet = LS.extract_prose_records()
        assert [r["term"] for r in bullet] == [
            DH.normalise_term(t) for t in T.BULLET_TERMS]
        yaml_rows = LS.extract_yaml_records()
        assert len(yaml_rows) == 392
        assert sum(1 for r in yaml_rows
                   if r["pattern"] == "yaml:witness") == 1


class TestTheLanguageComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_language_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        prefix = "yaml:" if qid in ("L6", "L7", "L8") else "prose:"
        assert prefix in got.answer

    def test_the_router_answers_a_bullet_definition_and_a_yaml_study(
            self, session):
        bullet = router.route(session, "what is non-overlap?")
        assert bullet.answered is True
        assert "four outward normals" in bullet.text
        assert "PACKBODY-CONTACT-MODEL.md#l40" in bullet.text
        study = router.route(session, "what is the square table study?")
        assert study.answered is True
        assert "445 rows" in study.text
        assert "studies/SQUARE_TABLE_STUDY.yaml#verdict" in study.text
        witness = router.route(session, "what is W-candidate-n299?")
        assert witness.answered is True
        assert "299 unit squares" in witness.text
        assert "s299_T263.yaml#witness" in witness.text
        import importlib.util
        import io
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is non-overlap?"], out=out) == 0
        assert "four outward normals" in out.getvalue()
        out = io.StringIO()
        assert glm.main(["-q", "what is W-candidate-n299?"], out=out) == 0
        assert "299 unit squares" in out.getvalue()

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_language_term_refuses_with_the_gap_named(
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


class TestTheMeasurement:

    def test_no_float_site_on_the_language_path(self):
        assert exactness.module_float_sites(Path(LS.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = LS.language_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = LS.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"]["counts"] == {
            "studies": 391, "witness": 1, "yaml": 570}
        assert stored["structured"]["records_total"] == 1290
        assert stored["prior_studies"]["phase_302"]["held"] == 8
        assert stored["prior_studies"]["phase_303"]["held"] == 6
        assert stored["prior_studies"]["phase_303"]["stored_current"] is True
        assert stored["module_digest"] == LS.module_digest()
        assert stored["sources"] == {
            "prose_canonical": PD.source_digest(),
            "prose_bullet": LS.bullet_source_digest(),
            "yaml": LS.yaml_source_digest(),
        }

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "LANGUAGE_SOURCES_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 304." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
