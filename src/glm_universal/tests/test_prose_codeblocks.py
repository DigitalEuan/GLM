"""Tests for the Phase 306 code-block prose harvest.

``studies/PROSE_CODEBLOCKS_STUDY.md`` declares marks C1-C6.  These tests pin
the notation-block lines and fenced equation blocks, their live source check,
the composition answers with provenance, the refusals, the old answers, the
absence of a float on the path, and the stored measurement.

*Created 16 December 2026 (Phase 306).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY: the harvest pins follow the live 1,905 records, 570 YAML and the stored report is re-taken).*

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
and 1,290 structured records; the Phase 306 records are unchanged).*

*Last altered 17 December 2026 (Phase 319: this round's manifest joins the
harvest, so the live total is 1,704, prose 45, structured 1,214 and YAML 445;
the Phase 306 baseline accepts the later records).*

*Last altered 17 December 2026 (Phase 318: 40 non-scalar YAML node records and
this round's study manifest join the harvest, so the live total is 1,703,
prose 45, structured 1,214 and YAML 445; the Phase 306 baseline accepts the
later records).*

*Last altered 16 December 2026 (Phase 312: the ARC_AGI_STUDY manifest joins
the harvest, so the live total is 1,584, prose 45, structured 1,214 and YAML
325; the Phase 306 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest and indefinite-integral form join the harvest, so the live total is
1,583, prose 45, structured 1,214 and YAML 324; the Phase 306 baseline
accepts the later records).*

*Last altered 16 December 2026 (Phase 309: this round's new study manifest
joins the harvest, so the live total is 1,583, prose 45 and YAML 324; the
Phase 306 baseline accepts the later records).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records and this round's manifest join the harvest, so the live total is
1,580, prose 45 and YAML 322; the Phase 306 baseline accepts the later
records).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records
and this round's manifest join the harvest, so the live total is 1,518, prose
45 and YAML 260; the Phase 306 baseline accepts the later records).*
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
from glm_universal.reasoning import prose_code_tasks as T
from glm_universal.reasoning import prose_codeblocks as PC
from glm_universal.reasoning import prose_definition_tasks as P303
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


class TestTheCodeblockHarvest:

    def test_notation_lines_carry_gloss_address_and_pattern(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.NOTATION_PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(term) for term in T.NOTATION_TERMS}
        assert len(rows) == len(T.NOTATION_TERMS)
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address").startswith(T.NOTATION_SOURCE + "#l")
            assert record.ref == record.facet("address")
            assert record.source == "prose:" + record.facet("address")
        by_term = {r.term: r for r in rows}
        assert "ceil(sqrt n)" in by_term["k(n)"].facet("gloss")
        assert "grid deficit" in by_term["r(n)"].facet("gloss")
        assert "exact sign tests" in by_term["gate(s)"].facet("gloss")
        assert by_term["k(n)"].facet("address") == T.NOTATION_SOURCE + "#l518"
        assert by_term["gate(s)"].facet("address") == T.NOTATION_SOURCE + "#l525"

    def test_equation_blocks_carry_gloss_address_and_pattern(self, harvested):
        rows = [r for r in harvested.all_records()
                if r.kind == "prose"
                and r.facet("pattern") == T.EQUATION_PATTERN]
        assert {r.term for r in rows} == {
            DH.normalise_term(term) for term in T.EQUATION_TERMS}
        assert len(rows) == len(T.EQUATION_TERMS)
        for record in rows:
            assert record.complete is True
            assert record.facet("gloss")
            assert record.facet("address").startswith("source_material/")
            assert record.ref == record.facet("address")
            assert record.source == "prose:" + record.facet("address")
        by_term = {r.term: r for r in rows}
        assert "floor(n * dy / dx)" in by_term[
            DH.normalise_term(T.EQUATION_TERMS[0])].facet("gloss")
        assert "r += dy / dx" in by_term[
            DH.normalise_term(T.EQUATION_TERMS[1])].facet("gloss")
        assert "2 n n^T - I2" in by_term[
            DH.normalise_term(T.EQUATION_TERMS[2])].facet("gloss")

    def test_an_equation_fence_must_declare_text_language(
            self, tmp_path, monkeypatch):
        sample = tmp_path / "README.md"
        sample.write_text(
            "# Sample\n\n## Definition\n\n"
            "The alpha widget is\n\n```python\nalpha = 1\n```\n\n"
            "The beta widget is\n\n```text\nbeta = 2\n```\n",
            encoding="utf-8")
        monkeypatch.setattr(PC, "_path", lambda _relative: sample)
        monkeypatch.setattr(PC.T, "EQUATION_SOURCES", ("README.md",))
        rows = PC.extract_equation_records()
        assert [r["term"] for r in rows] == ["beta widget"]
        assert rows[0]["gloss"] == "beta = 2"

    def test_total_records_live_check_and_a_change_fails(self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert checked["derivations_rechecked"] == 87
        fresh = PC.extract_records()
        assert len(fresh) == T.MINIMUM_NEW_RECORDS
        record = [r for r in harvested.all_records()
                  if r.kind == "prose"
                  and r.facet("pattern") == T.NOTATION_PATTERN][0]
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

        equation = [r for r in harvested.all_records()
                    if r.kind == "prose"
                    and r.facet("pattern") == T.EQUATION_PATTERN][0]
        changed_gloss = dataclasses.replace(
            equation, facets=tuple(
                (key, value + " changed" if key == "gloss" else value)
                for key, value in equation.facets))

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

    def test_the_declared_sources_are_live_from_disk(self):
        assert all(PC.source_digests().values())
        rows = PC.extract_records()
        assert len(rows) == T.MINIMUM_NEW_RECORDS
        assert {r["pattern"] for r in rows} == {
            T.NOTATION_PATTERN, T.EQUATION_PATTERN}
        assert len(PC.extract_notation_records()) == len(T.NOTATION_TERMS)
        assert len(PC.extract_equation_records()) == len(T.EQUATION_TERMS)
        notation = PC.extract_notation_records()
        by_term = {r["term"]: r for r in notation}
        assert "ceil(sqrt n)" in by_term["k(n)"]["gloss"]
        assert "grid deficit" in by_term["r(n)"]["gloss"]
        assert "exact sign tests" in by_term["gate(s)"]["gloss"]


class TestTheCodeblockComposition:

    @pytest.mark.parametrize("qid, question, fragments, note", T.DIALOGUES)
    def test_each_declared_codeblock_question_answers_with_its_source(
            self, qid, question, fragments, note):
        got = NC.answer(question)
        assert got is not None and got.ok is True, (qid, got)
        for fragment in fragments:
            assert _contains(got.answer, fragment), (qid, fragment)
        assert "harvested:" in got.answer
        assert "prose:" in got.answer
        assert "#l" in got.answer

    def test_the_router_and_default_command_line_answer_new_blocks(
            self, session):
        notation = router.route(session, "what is K(n)?")
        assert notation.answered is True
        assert "ceil(sqrt n)" in notation.text
        assert "128-EXACT-SYSTEM-DEFINITION.md#l518" in notation.text
        equation = router.route(session, "what is the symmetric traceless Q-tensor?")
        assert equation.answered is True
        assert "2 n n^T - I2" in equation.text
        assert "nematic-q-tensor/README.md#l12" in equation.text
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is gate(S)?"], out=out) == 0
        assert "exact sign tests" in out.getvalue()

    def test_the_declared_terms_are_exactly_the_live_terms(self):
        expected = {
            T.NOTATION_PATTERN: {
                DH.normalise_term(term) for term in T.NOTATION_TERMS},
            T.EQUATION_PATTERN: {
                DH.normalise_term(term) for term in T.EQUATION_TERMS},
        }
        got = {pattern: set() for pattern in expected}
        for row in PC.extract_records():
            got[row["pattern"]].add(row["term"])
        assert got == expected

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_codeblock_term_refuses_with_the_gap_named(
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
        assert sum(1 for r in prose
                   if r.facet("pattern") in {
                       P305.OBJECT_TABLE_PATTERN, P305.TERM_TABLE_PATTERN,
                       P305.BULLET_PATTERN}) == 15
        yaml_rows = [r for r in all_records if r.kind == "yaml"]
        assert len(yaml_rows) == 570
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == "yaml:witness") == 1


class TestTheMeasurement:

    def test_no_float_site_on_the_codeblock_path(self):
        assert exactness.module_float_sites(Path(PC.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = PC.prose_code_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = PC.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["shapes"]["records"] == 11
        assert stored["shapes"]["by_pattern"] == {
            T.NOTATION_PATTERN: 8,
            T.EQUATION_PATTERN: 3,
        }
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"] == {
            "studies": 391, "witness": 1, "yaml": 570}
        assert stored["structured"]["records_total"] == 1290
        assert stored["structured"]["intact"] is True
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == PC.module_digest()
        assert stored["shapes"]["sources"] == PC.source_digests()

    def test_the_codeblock_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = PC.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["bresenham"] = "0" * 64
        monkeypatch.setattr(PC, "source_digests", lambda: moved)
        state = PC.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "PROSE_CODEBLOCKS_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 306." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
