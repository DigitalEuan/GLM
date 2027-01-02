"""Tests for the Phase 302 definition harvest and wider composition.

*Created 15 December 2026 (Phase 302; the declared benchmark is in
``reasoning/nl_composition_tasks.py`` and the measurement is stored in
``reasoning/_data/nl_composition_study.json``).*

*Last altered 2 January 2027 (Phase 619, GROUP_BLOCK_DERIVATION_STUDY: the
language pins are leveled to the live 1,917 records and 582 YAML with this
round's new study manifest; the stored language report follows the live
harvest).*

*Last altered 2 January 2027 (Phase 618, RETURNS_DERIVATION_STUDY: the
language pins are leveled to the live 1,916 records and 581 YAML with this
round's new study manifest; the stored language report follows the live
harvest).*

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY: the
language pins are leveled to the live 1,915 records and 580 YAML with this
round's new study manifest; the stored language report follows the live
harvest).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: the
language pins are leveled to the live 1,914 records and 579 YAML with the
study manifests added since Phase 606, including this round's manifest; the
stored language report follows the live harvest).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY:
the language pins are leveled to the live 1,905 records, 570 YAML and 391
study manifests).*

*Last altered 1 January 2027 (Phase 605, HARVEST_COUNT_DRIFT_TWO_STUDY:
the language pins are leveled to the live 1,904 records, 569 YAML and 390
study manifests).*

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

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY: the new
study manifest joins the harvest, so the totals read 1,869 records (45 prose,
534 YAML including 355 study manifests, 87 derivations and 1,290 structured
records); the pins and the stored report follow the live harvest).*

*Last altered 22 December 2026 (Phase 477: harvest count drift repair -- the
live harvest holds 1,868 records (45 prose, 533 YAML, 87 derivations and the
same 1,213 structured records across the other sources); the pins and the
stored report are level with the live harvest).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the totals are 1,704 records; the earlier records are unchanged).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's study manifest join the harvest, so the totals are 1,703
records; the earlier records are unchanged).*

*Last altered 16 December 2026 (Phase 312: the ARC_AGI_STUDY manifest joins
the harvest, so the totals are 1,584 records; the earlier records are
unchanged).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest and indefinite-integral form join the harvest, so the totals are
1,583 records; the earlier prose records are unchanged).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the totals are 1,583 records; the earlier records are
unchanged).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records plus this round's manifest join the harvest, so the totals are 1,580
records; the earlier records are unchanged).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records
plus this round's manifest join the harvest, so the totals are 1,518 records;
the earlier records are unchanged).*

*Last altered 16 December 2026 (Phase 306: 11 code-block prose records plus
this round's manifest join the harvest, so the totals are 1,510 records; the
earlier records are unchanged).*

*Last altered 16 December 2026 (Phase 305: 15 definition-table and
plain-term-bullet prose records plus this round's manifest join the harvest,
so the totals are 1,498 records; the earlier records are unchanged).*

*Last altered 16 December 2026 (Phase 304: six bullet prose definitions and
257 YAML records join the harvest, so the declared totals are 1,482 records
from 14 source groups).*

*Last altered 16 December 2026 (Phase 303: six prose definitions join the
harvest, so the declared totals are 1,219 records from 13 source groups).*

*Last altered 16 December 2026 (review: full-record freshness, formula and
symbol aliases, refreshable harvest and the class-mismatch wording).*
"""

from __future__ import annotations

import pytest

from glm_universal.reasoning import definition_harvest as DH
from glm_universal.reasoning import nl_composition as NC
from glm_universal.reasoning import nl_composition_tasks as T
from glm_universal.runtime import router
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def harvested():
    return DH.harvest()


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


class TestTheHarvest:
    """Every record has real meaning facets, a source and a live check."""

    def test_the_declared_minimum_counts_exactly(self, harvested):
        counts = {
            "prose": harvested.counts.get("prose", 0),
            "yaml": harvested.counts.get("yaml", 0),
            "physics": harvested.counts.get("physics", 0),
            "chemistry": harvested.counts.get("chemistry", 0),
            "molecules": harvested.counts.get("molecules", 0),
            "mathematics": harvested.counts.get("mathematics", 0),
            "harmonics": harvested.counts.get("harmonics", 0),
            "lexicon": harvested.counts.get("lexicon", 0),
            "units": harvested.counts.get("units", 0),
            "laws": harvested.counts.get("law", 0),
            "forms": harvested.counts.get("form", 0),
            "facts": harvested.counts.get("fact", 0),
            "measure_words": harvested.counts.get("measure", 0),
            "derivations": harvested.counts.get("derivation", 0),
        }
        assert counts == T.HARVEST_MINIMUMS
        assert harvested.records_total == sum(counts.values()) == 1917
        assert len(harvested.all_records()) == 1917

    def test_every_record_passes_the_live_source_check(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == 1917
        assert checked["fresh_total"] == 1917
        assert checked["derivations_rechecked"] == 87

    def test_a_record_without_meaning_or_source_fails(self, harvested):
        bad = DH.Meaning(term="ghost", kind="quantity", source="",
                         says="", complete=True)
        class _Broken:
            counts = {}
            records = {}
            aliases = {}
            records_total = 1

            def all_records(self):
                return (bad,)
        got = DH.verify_harvest(_Broken())          # type: ignore[arg-type]
        assert got["ok"] is False
        assert any("no source" in x for x in got["failed"])
        assert any("empty meaning" in x for x in got["failed"])

    def test_a_quantity_carries_gloss_unit_dimension_domain_and_relation(self, harvested):
        answer = DH.render_meaning(harvested, "acceleration")
        assert answer is not None
        for fragment in ("rate of change of velocity", "m/s^2",
                         "L T^-2", "kinematics",
                         "derivative_of velocity",
                         "registers.physics:acceleration"):
            assert fragment in answer

    def test_a_unit_carries_its_exact_definition(self, harvested):
        answer = DH.render_meaning(harvested, "foot")
        assert "0.3048" in answer
        assert "metre" in answer
        assert "1959 international yard and pound agreement" in answer

    def test_hot_carries_relations_and_contextual_magnitudes(self, harvested):
        answer = DH.render_meaning(harvested, "hot")
        assert "property_of temperature" in answer
        assert "opposite_of cold" in answer
        assert "comparison class" in answer
        assert "tea = 363 K" in answer
        assert "stellar_surface = 44000 K" in answer
        records = harvested.records_for("hot")
        assert {r.kind for r in records} == {"concept", "measure"}

    def test_a_fact_carries_its_condition(self, harvested):
        records = harvested.records_for("pure water")
        fact = [r for r in records if r.kind == "fact"][0]
        assert fact.value == "7"
        assert fact.condition == "25 degrees celsius"
        assert fact.source == "science_facts:pure-water-ph"

    def test_an_incomplete_judge_word_refuses_without_a_class(self):
        got = NC.answer("is 40 degrees Celsius hot?")
        assert got is not None and got.ok is False
        assert "meaning incomplete" in got.error
        assert "hot" in got.error
        assert "comparison class" in got.error
        assert "tea" in got.error and "stellar_surface" in got.error

    def test_a_class_of_the_wrong_quantity_is_refused(self):
        got = NC.answer("what is hot in walking?")
        assert got is not None and got.ok is False
        assert "class mismatch" in got.error
        assert "class mismatch: class mismatch" not in got.error
        assert "walking" in got.error
        assert "temperature" in got.error

    def test_a_changed_harvested_field_fails_the_live_check(self, harvested):
        import dataclasses
        record = harvested.records_for("acceleration")[0]
        changed = dataclasses.replace(record, unit="wrong-unit")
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

    def test_formula_and_symbol_aliases_reach_the_harvested_meaning(self, harvested):
        assert harvested.term_of("H2O") == "water"
        answer = DH.render_meaning(harvested, "H2O")
        assert answer is not None
        assert "formula H2O" in answer
        assert "water" in answer
        assert harvested.term_of("C") == "carbon"

    def test_refresh_harvest_rebuilds_from_live_sources(self, harvested):
        fresh = DH.refresh_harvest()
        assert fresh is not harvested
        assert fresh is DH.harvest()
        assert fresh.counts == harvested.counts
        assert fresh.records_total == harvested.records_total


class TestComposition:

    @pytest.mark.parametrize("question, fragments", [
        ("what is energy measured in?", ("joule", "J", "measured_in")),
        ("what is the unit of the quantity energy converts to?",
         ("watt", "energy", "converts_to", "power")),
        ("what is the dimension of the quantity that voltage drives?",
         ("I", "voltage", "drives", "current")),
        ("what is hot in tea?", ("363 K", "tea", "position 7/8")),
        ("what is the kinetic energy formula?",
         ("energy of motion", "J", "mass x speed^2 / 2")),
        ("what is the speed law?",
         ("speed = distance / time", "a distance", "a time")),
    ])
    def test_a_composed_meaning_is_derived(self, question, fragments):
        got = NC.answer(question)
        assert got is not None and got.ok is True
        for fragment in fragments:
            if any(ch.isupper() for ch in fragment):
                assert fragment in got.answer
            else:
                assert fragment.lower() in got.answer.lower()

    @pytest.mark.parametrize("question, marker, fragments", [
        ("what is the unit of the quantity temperature is related to?",
         "underivable", ("heat", "measured_in")),
        ("what is the unit of the quantity energy consumes?",
         "underivable", ("energy", "consumes")),
        ("what is the unit of flarg?",
         "no harvested definition", ("flarg",)),
    ])
    def test_an_underivable_answer_refuses_and_names_the_gap(self, question,
                                                             marker,
                                                             fragments):
        got = NC.answer(question)
        assert got is not None and got.ok is False
        assert marker in got.error
        for fragment in fragments:
            assert fragment in got.error.lower()


class TestTheRuntimeAndTheMeasurement:

    def test_other_questions_are_not_claimed(self):
        assert NC.answer("is cold in stellar_surface hotter than hot in tea?") is None
        assert NC.answer("what is the pH of pure water at 50 degrees Celsius?") is None
        assert NC.answer("what is energy divided by time?") is None

    def test_the_router_reads_a_meaning_and_a_named_refusal(self, session):
        answered = router.route(session, "what is acceleration?")
        assert answered.answered is True
        assert "rate of change of velocity" in answered.text
        refused = router.route(session, "is 40 degrees Celsius hot?")
        assert refused.answered is False
        assert "meaning incomplete" in refused.text
        assert "comparison class" in refused.text

    def test_the_old_answers_are_kept(self, session):
        for question, fragment in (
            ("what is the SI unit of force?", "newton"),
            ("convert 3 metres to feet", "9.8425"),
            ("what is the atomic weight of carbon?", "12.011"),
            ("what is 2 + 2?", "4"),
        ):
            got = router.route(session, question)
            assert got.answered is True, question
            assert fragment in got.text, (question, got.text)

    def test_the_declared_benchmark_and_stored_measurement_hold(self):
        stored = NC.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["marks_declared"] == list(T.MARKS)
        assert stored["held"] == stored["of"] == 8
        assert stored["marks_missed"] == []
        for group in ("dialogue", "composition", "paraphrase", "refusal", "old"):
            assert all(row["passed"] for row in stored["groups"][group]), group

    def test_the_study_declares_the_same_marks(self):
        from pathlib import Path
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "NL_COMPOSITION_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 302." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "8 of 8 marks" in text
