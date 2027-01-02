"""Tests for the Phase 303 prose definition harvest.

``studies/PROSE_DEFINITIONS_STUDY.md`` declares marks P1-P6.  These tests pin
the six prose records, their live source check, the composition answers with
provenance, the unchanged structured answers, the absence of a float on the
prose path, and the stored measurement.

*Created 16 December 2026 (Phase 303).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY: the harvest pins follow the live 1,905 records and the stored report is re-taken).*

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
harvest pins are leveled to the live 1,869 records, 87 derivations and 1,290
structured records; the Phase 303 records and marks are unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live check covers 1,704 records; the Phase 303 records and
marks are unchanged).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's study manifest join the harvest, so the live check covers 1,703
records; the Phase 303 records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 312: the ARC_AGI_STUDY manifest joins
the harvest, so the live check covers 1,584 records; the Phase 303 records
and marks are unchanged).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest and indefinite-integral form join the harvest, so the live check
covers 1,583 records; the Phase 303 records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the live check covers 1,583 records; the Phase 303
records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records and this round's manifest join the harvest, so the live check covers
1,580 records; the Phase 303 records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records
and this round's manifest join the harvest, so the live check covers 1,518
records; the Phase 303 records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 306: 11 more code-block prose records
and this round's manifest join the harvest, so the live check covers 1,510
records; the Phase 303 records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 305: 15 more prose records and this
round's manifest join the harvest, so the live check covers 1,498 records;
the Phase 303 records and marks are unchanged).*

*Last altered 16 December 2026 (Phase 304: the Phase 303 assertions scope the
prose records to the declared canonical source and use the 1,482-record
total).*
"""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest

from glm_universal.reasoning import definition_harvest as DH
from glm_universal.reasoning import exactness
from glm_universal.reasoning import nl_composition as NC
from glm_universal.reasoning import prose_definition_tasks as T
from glm_universal.reasoning import prose_definitions as PD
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


class TestTheProseHarvest:

    def test_six_declared_prose_records_carry_gloss_address_and_pattern(self,
                                                                        harvested):
        records = [r for r in harvested.all_records()
                   if r.kind == "prose"
                   and r.source.startswith("prose:" + T.SOURCE)
                   and not r.facet("pattern").startswith("codeblock:")]
        assert {r.term for r in records} == set(T.TERMS)
        assert len(records) == 6
        for record in records:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address")
            assert record.facet("pattern")
            assert record.ref == record.facet("address")
            assert record.source == f"prose:{record.facet('address')}"
        by_term = {r.term: r for r in records}
        assert "finite set of unit squares" in by_term["packing"].facet("gloss")
        assert "smallest axis-aligned square" in by_term["side"].facet("gloss")
        assert "unit cells missing" in by_term["deficit"].facet("gloss")

    def test_live_check_passes_and_a_changed_prose_field_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["derivations_rechecked"] == 87
        record = [r for r in harvested.all_records()
                  if r.kind == "prose"
                  and r.source.startswith("prose:" + T.SOURCE)][0]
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

    def test_the_declared_source_is_the_one_read(self):
        assert PD.source_path().is_file()
        assert PD.source_digest() == PD.source_digest()
        rows = PD.extract_records()
        assert [r["term"] for r in rows] == list(T.TERMS)
        assert all(r["source"].startswith("prose:" + T.SOURCE)
                   for r in rows)


class TestTheProseComposition:

    @pytest.mark.parametrize("qid, question, fragments", T.DIALOGUES)
    def test_each_declared_prose_question_answers_with_its_source(
            self, qid, question, fragments):
        got = NC.answer(question)
        assert got is not None and got.ok is True
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "prose:" + T.SOURCE in got.answer

    def test_the_router_answers_a_prose_definition_with_its_address(self,
                                                                     session):
        routed = router.route(session, "what is a packing?")
        assert routed.answered is True
        assert "finite set of unit squares" in routed.text
        assert "128-EXACT-SYSTEM-DEFINITION.md#p6.s0" in routed.text

    def test_an_unknown_term_still_refuses_with_the_gap_named(self):
        got = NC.answer(T.REFUSAL_CONTROLS[0][1])
        assert got is not None and got.ok is False
        assert "no harvested definition" in got.error
        assert "flarg" in got.error.lower()

    @pytest.mark.parametrize("oid, question, fragment", T.OLD_CONTROLS)
    def test_old_structured_answers_are_kept(self, session, oid, question,
                                             fragment):
        routed = router.route(session, question)
        assert routed.answered is True, (oid, routed.text)
        assert fragment in routed.text


class TestTheMeasurement:

    def test_no_float_site_on_the_prose_path(self):
        assert exactness.module_float_sites(Path(PD.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = PD.prose_definition_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = PD.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["structured"]["records_total"] == 1290
        assert stored["prose"]["counts"] == {"prose": 6}
        assert stored["prior_benchmark"]["held"] == 8
        assert stored["prior_benchmark"]["stored_current"] is True
        assert stored["module_digest"] == PD.module_digest()

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "PROSE_DEFINITIONS_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 303." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
