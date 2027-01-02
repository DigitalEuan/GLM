"""Tests for the Phase 305 prose-shape harvest.

``studies/PROSE_SHAPES_STUDY.md`` declares marks S1-S6.  These tests pin the
definition-table rows and plain-term bullets, their live source check, the
composition answers with provenance, the refusals, the old answers, the
absence of a float on the path, and the stored measurement.

*Created 16 December 2026 (Phase 305).*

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
harvest pins are leveled to the live 1,869 records, 534 YAML, 87 derivations
and 1,290 structured records; the Phase 305 baseline is unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live total is 1,704, prose 45, structured 1,214 and YAML 445;
the Phase 305 baseline accepts the later records).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's study manifest join the harvest, so the live total is 1,703,
prose 45, structured 1,214 and YAML 445; the Phase 305 baseline accepts the
later records).*

*Last altered 16 December 2026 (Phase 312: the ARC_AGI_STUDY manifest joins
the harvest, so the live total is 1,584, prose 45, structured 1,214 and YAML
325; the Phase 305 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest and indefinite-integral form join the harvest, so the live total is
1,583, prose 45, structured 1,214 and YAML 324; the Phase 305 baseline
accepts the later records).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the live total is 1,583, prose 45 and YAML 324; the
Phase 305 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records and this round's manifest join the harvest, so the live total is
1,580, prose 45 and YAML 322; the Phase 305 baseline accepts the later
records).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records
and this round's manifest join the harvest, so the live total is 1,518, prose
45 and YAML 260; the Phase 305 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 306: 11 code-block prose records and
this round's manifest join the harvest, so the live total is 1,510 and the
Phase 305 baseline check accepts the later records).*

*Last altered 16 December 2026 (Phase 305 review: a changed supplemental
facet fails the live check, a moved source digest names the stored
measurement stale, and a gloss with a trailing period renders cleanly).*
"""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest

from glm_universal.reasoning import definition_harvest as DH
from glm_universal.reasoning import exactness
from glm_universal.reasoning import language_sources as LS
from glm_universal.reasoning import language_tasks as L304
from glm_universal.reasoning import nl_composition as NC
from glm_universal.reasoning import prose_definition_tasks as P303
from glm_universal.reasoning import prose_shape_tasks as T
from glm_universal.reasoning import prose_shapes as PS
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


class TestTheShapeHarvest:

    def test_object_definition_table_rows_carry_their_columns(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.OBJECT_TABLE_PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(t) for t in T.OBJECT_TABLE_TERMS}
        assert len(rows) == len(T.OBJECT_TABLE_TERMS)
        by_term = {r.term: r for r in rows}
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("why_it_matters")
            assert record.source == "prose:" + record.facet("address")
            assert record.ref == record.facet("address")
            assert record.facet("address").startswith(
                T.OBJECT_TABLE_SOURCE + "#l")
        assert "best-axis slack is exactly 0" in by_term["contact"].facet(
            "gloss")
        assert "must move away from" in by_term["pin"].facet(
            "why_it_matters")
        assert "shortest relational obstruction" in by_term[
            "bottleneck chain"].facet("why_it_matters")

    def test_term_definition_table_rows_carry_symbol_and_example(
            self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.TERM_TABLE_PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(t) for t in T.TERM_TABLE_TERMS}
        assert len(rows) == len(T.TERM_TABLE_TERMS)
        by_term = {r.term: r for r in rows}
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("example")
            assert record.source == "prose:" + record.facet("address")
            assert record.ref == record.facet("address")
            assert record.facet("address").startswith(
                T.TERM_TABLE_SOURCE + "#l")
        assert by_term["operation contract"].facet("symbol") == "£"
        assert by_term["transfer mapping"].facet("symbol") == "Τ"
        assert "Accumulator state" in by_term["transfer mapping"].facet(
            "example")
        assert "proposed, structural" in by_term["evidence level"].facet(
            "example")

    def test_plain_term_colon_bullets_join_wrapped_lines(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.BULLET_PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(t) for t in T.BULLET_TERMS}
        assert len(rows) == len(T.BULLET_TERMS)
        by_term = {r.term: r for r in rows}
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.source == "prose:" + record.facet("address")
            assert record.ref == record.facet("address")
            assert record.facet("address").startswith(T.BULLET_SOURCE + "#l")
        assert "converge iff" in by_term["truth"].facet("gloss")
        assert "single rounding" in by_term["f64 baseline verdict"].facet(
            "gloss")
        assert "Stern-Brocot bracket" in by_term["pirg x verdict"].facet(
            "gloss")

    def test_total_records_live_check_and_a_change_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["checked"] >= T.TOTAL_RECORDS
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert checked["derivations_rechecked"] == 87
        fresh = PS.extract_records()
        assert len(fresh) == T.MINIMUM_NEW_RECORDS
        record = [r for r in harvested.all_records()
                  if r.kind == "prose"
                  and r.facet("pattern") == T.OBJECT_TABLE_PATTERN][0]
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

        term_record = [r for r in harvested.all_records()
                       if r.kind == "prose"
                       and r.facet("pattern") == T.TERM_TABLE_PATTERN][0]
        changed_facets = tuple(
            (key, value + " changed" if key == "example" else value)
            for key, value in term_record.facets)
        facet_changed = dataclasses.replace(term_record,
                                            facets=changed_facets)

        class _ChangedFacet:
            counts = {}
            records = {}
            aliases = {}
            records_total = 1

            def all_records(self):
                return (facet_changed,)

        got_facet = DH.verify_harvest(_ChangedFacet())  # type: ignore[arg-type]
        assert got_facet["ok"] is False
        assert any("live source check disagrees" in x
                   for x in got_facet["failed"])

    def test_the_declared_shape_sources_are_live_from_disk(self):
        digests = PS.source_digests()
        assert all(digests.values())
        table_rows = PS.extract_table_records()
        assert len(table_rows) == 12
        bullet_rows = PS.extract_bullet_records()
        assert len(bullet_rows) == 3
        assert {r["pattern"] for r in PS.extract_records()} == {
            T.OBJECT_TABLE_PATTERN, T.TERM_TABLE_PATTERN, T.BULLET_PATTERN}


class TestTheShapeComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_shape_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "prose:" in got.answer
        assert "#l" in got.answer

    def test_the_router_and_default_command_line_answer_new_shapes(
            self, session):
        table = router.route(session, "what is a contact?")
        assert table.answered is True
        assert "best-axis slack is exactly 0" in table.text
        assert "70-RELATIONAL.md#l19" in table.text
        bullet = router.route(session, "what is the PIRG-X verdict?")
        assert bullet.answered is True
        assert "Stern-Brocot bracket" in bullet.text
        assert "PREREGISTRATION.md#l8" in bullet.text
        import importlib.util
        import io
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is an evidence level?"], out=out) == 0
        assert "How strongly a claim is supported" in out.getvalue()

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_shape_term_refuses_with_the_gap_named(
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
        assert sum(1 for r in prose
                   if r.source.startswith("prose:" + P303.SOURCE)
                   and not r.facet("pattern").startswith("codeblock:")) == 6
        assert sum(1 for r in prose
                   if r.facet("pattern") == "bullet:bold-term") == 6
        assert sum(1 for r in all_records
                   if r.kind == "prose"
                   and r.facet("pattern") == "copula:is") >= 1
        assert len(LS.extract_prose_records()) == 6
        assert len(LS.extract_yaml_records()) >= T.YAML_MINIMUM
        assert sum(1 for r in all_records
                   if r.kind == "yaml"
                   and r.facet("pattern") == "yaml:witness") == 1
        assert L304.LANGUAGE_MINIMUMS["prose"] == 12
        assert L304.TOTAL_RECORDS == 1559


class TestTheMeasurement:

    def test_no_float_site_on_the_shape_path(self):
        assert exactness.module_float_sites(Path(PS.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = PS.prose_shape_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = PS.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["shapes"]["records"] == 15
        assert stored["shapes"]["by_pattern"] == {
            T.OBJECT_TABLE_PATTERN: 4,
            T.TERM_TABLE_PATTERN: 8,
            T.BULLET_PATTERN: 3,
        }
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"]["studies"] == 391
        assert stored["structured"]["records_total"] == 1290
        assert stored["prior_studies"]["phase_302"]["held"] == 8
        assert stored["prior_studies"]["phase_303"]["held"] == 6
        assert stored["prior_studies"]["phase_304"]["held"] == 6
        assert stored["prior_studies"]["phase_304"]["stored_current"] is True
        assert stored["module_digest"] == PS.module_digest()
        assert stored["shapes"]["sources"] == PS.source_digests()

    def test_a_trailing_period_does_not_make_dot_semicolon(self, harvested):
        text = DH.render_meaning(harvested, "pirg x verdict") or ""
        assert "N=2^16; harvested:" in text
        assert "N=2^16.;" not in text

    def test_the_shape_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = PS.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["object_table"] = "0" * 64
        monkeypatch.setattr(PS, "source_digests", lambda: moved)
        state = PS.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "PROSE_SHAPES_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 305." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
