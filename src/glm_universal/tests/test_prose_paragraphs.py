"""Tests for the Phase 307 later-paragraph prose harvest.

``studies/PROSE_PARAGRAPHS_STUDY.md`` declares marks Q1-Q6.  These tests pin
the blockquoted labelled definitions and their continued quoted paragraphs,
their live source check, the composition answers with provenance, the
refusals, the old answers, the absence of a float on the path, and the stored
measurement.

*Created 16 December 2026 (Phase 307).*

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
and 1,290 structured records; the Phase 307 records are unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live total is 1,704, structured 1,214 and YAML 445; the
Phase 307 baseline accepts the later records).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's manifest join the harvest, so the live total is 1,703, structured
1,214 and YAML 445; the Phase 307 baseline accepts the later records).*

*Last altered 17 December 2026 (Phase 316: the YAML_ALIASES_STUDY manifest and
its 77 slice records join the harvest, so the live total is 1,662, structured
1,214 and YAML 403; the
Phase 307 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest and indefinite-integral form join the harvest, so the live total is
1,583, structured 1,214 and YAML 324; the Phase 307 baseline accepts the
later records).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the live total is 1,583 and YAML 324; the Phase 307
baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records and this round's manifest join the harvest, so the live total is
1,580 and YAML 322; the Phase 307 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 307 review: the sample checks that
a quoted label outside the declared section is ignored, and that quoted fence
delimiters are skipped while a non-quoted line ends the gloss; 27 tests).*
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
from glm_universal.reasoning import prose_paragraph_tasks as T
from glm_universal.reasoning import prose_paragraphs as PP
from glm_universal.reasoning import prose_shape_tasks as P305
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


class TestTheParagraphHarvest:

    def test_quoted_definitions_carry_gloss_address_and_pattern(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(term) for term in T.TERMS}
        assert len(rows) == len(T.TERMS)
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address").startswith(T.SOURCE + "#l")
            assert record.ref == record.facet("address")
            assert record.source == "prose:" + record.facet("address")
        by_term = {r.term: r for r in rows}
        assert by_term["molar planck constant"].facet("address") == (
            T.SOURCE + "#l73")
        assert "3.990 312 712 893 43" in by_term[
            "molar planck constant"].facet("gloss")
        assert by_term["signal speed and refractive index"].facet(
            "address") == T.SOURCE + "#l102"
        assert "Both are independent of" in by_term[
            "signal speed and refractive index"].facet("gloss")

    def test_later_quoted_lines_do_not_bleed_between_definitions(
            self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.PATTERN]
        by_term = {r.term: r.facet("gloss") for r in rows}
        assert "tick budget" not in by_term["work energy"]
        assert "cell duration" not in by_term["tick budget"]
        assert "v(T)" in by_term["signal speed and refractive index"]
        assert "n(T)" in by_term["signal speed and refractive index"]
        assert "Planck–Einstein period" in by_term["tick"]

    def test_a_non_quoted_definition_is_not_read(self, tmp_path, monkeypatch):
        sample = tmp_path / "report.md"
        sample.write_text(
            "# Sample\n\n## 1. The exact definitions\n\n"
            "**Definition 1 (alpha widget).** The alpha widget is one.\n\n"
            "> **Definition 2 (beta widget).** The beta widget is two.\n\n"
            "## 2. Another section\n\n"
            "> **Definition 3 (gamma widget).** The gamma widget is three.\n",
            encoding="utf-8")
        monkeypatch.setattr(PP, "_path", lambda _relative: sample)
        rows = PP.extract_records()
        assert [r["term"] for r in rows] == ["beta widget"]
        assert rows[0]["gloss"] == "The beta widget is two."

    def test_quoted_fences_are_skipped_and_a_non_quoted_line_ends_the_gloss(
            self, tmp_path, monkeypatch):
        sample = tmp_path / "report.md"
        sample.write_text(
            "# Sample\n\n## 1. The exact definitions\n\n"
            "> **Definition 1 (delta widget).** The delta widget has\n"
            "> a fenced block:\n"
            ">\n"
            "> ```\n"
            "> x = 1\n"
            "> ```\n"
            ">\n"
            "> and one later quoted paragraph.\n"
            "This unquoted line is not part of the definition.\n\n"
            "> **Definition 2 (epsilon widget).** The epsilon widget is two.\n",
            encoding="utf-8")
        monkeypatch.setattr(PP, "_path", lambda _relative: sample)
        rows = {r["term"]: r["gloss"] for r in PP.extract_records()}
        assert set(rows) == {"delta widget", "epsilon widget"}
        assert "x = 1" in rows["delta widget"]
        assert "one later quoted paragraph" in rows["delta widget"]
        assert "```" not in rows["delta widget"]
        assert "This unquoted line" not in rows["delta widget"]
        assert rows["epsilon widget"] == "The epsilon widget is two."

    def test_total_records_live_check_and_a_change_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert checked["derivations_rechecked"] == 87
        fresh = PP.extract_records()
        assert len(fresh) == T.MINIMUM_NEW_RECORDS
        record = [r for r in harvested.all_records()
                  if r.kind == "prose"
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
        assert all(PP.source_digests().values())
        rows = PP.extract_records()
        assert len(rows) == T.MINIMUM_NEW_RECORDS
        assert {r["pattern"] for r in rows} == {T.PATTERN}
        assert {r["address"] for r in rows} == {
            f"{T.SOURCE}#l{line}" for line in (73, 79, 85, 87, 91, 94, 102)}
        by_term = {r["term"]: r for r in rows}
        assert "190 000 J·mol⁻¹" in by_term["work anchor"]["gloss"]
        assert "Both are independent of" in by_term[
            "signal speed and refractive index"]["gloss"]


class TestTheParagraphComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_paragraph_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "prose:" in got.answer
        assert "#l" in got.answer

    def test_the_router_and_default_command_line_answer_new_paragraphs(
            self, session):
        first = router.route(session, "what is the molar Planck constant?")
        assert first.answered is True
        assert "3.990 312 712 893 43" in first.text
        assert "SUBSTRATE_LIGHTSPEED_REPORT.md#l73" in first.text
        last = router.route(
            session, "what is the signal speed and refractive index?")
        assert last.answered is True
        assert "Both are independent of" in last.text
        assert "SUBSTRATE_LIGHTSPEED_REPORT.md#l102" in last.text
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is the tick budget?"], out=out) == 0
        assert "24 bit-shifts" in out.getvalue()

    def test_the_declared_terms_are_exactly_the_live_terms(self):
        expected = {DH.normalise_term(term) for term in T.TERMS}
        assert {row["term"] for row in PP.extract_records()} == expected

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_paragraph_term_refuses_with_the_gap_named(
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
        yaml_rows = [r for r in all_records if r.kind == "yaml"]
        assert len(yaml_rows) == 570
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == "yaml:witness") == 1


class TestTheMeasurement:

    def test_no_float_site_on_the_paragraph_path(self):
        assert exactness.module_float_sites(Path(PP.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = PP.prose_paragraph_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = PP.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["shapes"]["records"] == 7
        assert stored["shapes"]["by_pattern"] == {T.PATTERN: 7}
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"] == {
            "studies": 391, "witness": 1, "yaml": 570}
        assert stored["structured"]["records_total"] == 1290
        assert stored["structured"]["intact"] is True
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == PP.module_digest()
        assert stored["shapes"]["sources"] == PP.source_digests()

    def test_the_paragraph_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = PP.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["paragraphs"] = "0" * 64
        monkeypatch.setattr(PP, "source_digests", lambda: moved)
        state = PP.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "PROSE_PARAGRAPHS_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 307." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
