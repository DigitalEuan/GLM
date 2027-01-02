"""Tests for the Phase 319 YAML tags census.

``studies/YAML_TAGS_STUDY.md`` declares marks T1-T6.  The supplied YAML
documents carry no explicit tags, so these tests pin the census of all 51
supplied files (the growing ledger's line count is checked against its declared
minimum), the zero tag count, the positive and negative controls, the harvest
totals without a tag record, the live source check, the refusals, the old
answers, the absence of a float on the path, and the stored measurement.

*Created 17 December 2026 (Phase 319).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY: the harvest pins follow the live 1,905 records, 570 YAML and 391 study manifests; the supplied-YAML census pins follow the live 51 files (2 ToDo, 48 done) after the supplied Landauer study YAML joined; the stored report is re-taken).*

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
harvest pins and TOTAL_RECORDS are leveled to the live 1,869 records, 534
YAML, 355 study manifests, 87 derivations and 1,290 structured records; the
scan, controls and marks are unchanged).*

*Last altered 17 December 2026 (Phase 324: the absorbed `squares_in_squares`
item moves 31 supplied YAML files into `done/`, so the stored bucket pins and
the declared bucket floors follow the filing move to 2 `ToDo` and 47 `done`).*

*Last altered 17 December 2026 (Phase 320 review: the census line count is
checked against the declared minimum and the byte count is only positive,
because the ledger INTAKE.yaml grows with each intake record).*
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
from glm_universal.reasoning import yaml_node_tasks as YNT
from glm_universal.reasoning import yaml_tag_tasks as T
from glm_universal.reasoning import yaml_tags as YT
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def harvested():
    return DH.harvest()


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


class TestTheTagCensus:

    def test_the_scan_covers_every_supplied_yaml_file(self):
        scan = YT.scan_supplied()
        assert scan["files_total"] == T.FILES_MINIMUM == 51
        assert scan["buckets"] == {
            "ToDo": T.TODO_MINIMUM, "done": T.DONE_MINIMUM,
            "ledger": 1, "other": 0}
        assert scan["lines_total"] >= T.LINE_MINIMUM
        assert scan["bytes_total"] > 0
        assert scan["parse_errors"] == []
        assert scan["tag_count"] == 0
        assert scan["files_with_tags"] == []
        assert scan["tag_events"] == []

    def test_every_supplied_file_appears_once_with_its_bucket_and_size(self):
        scan = YT.scan_supplied()
        paths = [row["path"] for row in scan["files"]]
        assert len(paths) == len(set(paths)) == 51
        assert all(p.startswith(T.SOURCE_ROOT + "/") for p in paths)
        assert all(p.endswith((".yaml", ".yml")) for p in paths)
        root = Path(DH.__file__).resolve().parents[3]
        on_disk = sorted(
            f"{T.SOURCE_ROOT}/"
            + p.relative_to(root / T.SOURCE_ROOT).as_posix()
            for p in (set((root / T.SOURCE_ROOT).rglob("*.yaml"))
                      | set((root / T.SOURCE_ROOT).rglob("*.yml"))))
        assert sorted(paths) == on_disk
        for row in scan["files"]:
            assert row["lines"] > 0
            assert row["bytes"] > 0
            assert row["tags"] == 0
            if row["path"] == T.LEDGER:
                assert row["bucket"] == "ledger"
            else:
                assert row["bucket"] in ("ToDo", "done")

    def test_explicit_tags_reads_declared_tags_from_live_samples(self):
        first = YT.explicit_tags("a: !custom x\n")[0]
        assert first["line"] == 1
        assert first["column"] >= 1
        assert first["event"] == "ScalarEvent"
        assert first["tag"] == "!custom"
        rows = YT.explicit_tags("a: !!seq [1, 2]\n--- !!map\nx: 1\n")
        assert [(r["event"], r["tag"]) for r in rows] == [
            ("SequenceStartEvent", "tag:yaml.org,2002:seq"),
            ("MappingStartEvent", "tag:yaml.org,2002:map")]
        assert all(r["line"] >= 1 and r["column"] >= 1 for r in rows)


class TestTheControls:

    @pytest.mark.parametrize("cid, name, text, expected", T.POSITIVE_CONTROLS)
    def test_each_positive_control_yields_its_declared_tag(
            self, cid, name, text, expected):
        rows = YT.explicit_tags(text)
        assert tuple(row["tag"] for row in rows) == expected, (cid, rows)
        assert all(row["line"] >= 1 and row["column"] >= 1 for row in rows)
        assert all(row["event"] in {
            "ScalarEvent", "SequenceStartEvent",
            "MappingStartEvent"} for row in rows)

    @pytest.mark.parametrize("nid, name, text", T.NEGATIVE_CONTROLS)
    def test_each_negative_control_yields_no_tag(self, nid, name, text):
        assert YT.explicit_tags(text) == ()

    def test_the_positive_and_negative_controls_are_declared(self):
        assert len(T.POSITIVE_CONTROLS) == 7
        assert len(T.NEGATIVE_CONTROLS) == 5


class TestTheHarvest:

    def test_total_records_and_live_check_hold_and_a_change_fails(
            self, harvested):
        checked = DH.verify_harvest(harvested)
        assert checked["ok"] is True
        assert checked["failed"] == []
        assert checked["checked"] == checked["fresh_total"] == 1905
        assert checked["counts"].get("prose", 0) == 45
        assert checked["counts"].get("yaml", 0) == 570
        assert len(harvested.all_records()) == T.TOTAL_RECORDS == 1905
        assert checked["derivations_rechecked"] == 87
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
                   if r.facet("pattern") == YNT.PATTERN) == 40
        assert sum(1 for r in yaml_rows
                   if r.facet("pattern") == T.PATTERN) == 0
        assert any(r.source == "yaml:studies/YAML_TAGS_STUDY.yaml#verdict"
                   for r in yaml_rows)

    def test_no_tag_record_is_added(self, harvested):
        assert YT.extract_records() == ()
        rows = [r for r in harvested.all_records()
                if r.kind == "yaml"
                and (r.facet("pattern") == T.PATTERN
                     or "#tag" in r.source)]
        assert rows == []


class TestTheComposition:

    @pytest.mark.parametrize("oid, question, fragment", T.OLD_CONTROLS)
    def test_old_answers_are_kept(self, session, oid, question, fragment):
        from glm_universal.runtime import router
        routed = router.route(session, question)
        assert routed.answered is True, (oid, routed.text)
        assert fragment in routed.text

    @pytest.mark.parametrize("rid, question, marker, fragments",
                             T.REFUSAL_CONTROLS)
    def test_an_unknown_tag_term_refuses_with_the_gap_named(
            self, rid, question, marker, fragments):
        got = NC.answer(question)
        assert got is not None and got.ok is False
        assert marker in got.error
        for fragment in fragments:
            assert fragment in got.error.lower()

    def test_the_default_command_line_still_answers_a_supplied_node(self):
        root = Path(__file__).resolve().parents[3]
        spec = importlib.util.spec_from_file_location(
            "glm_entry", root / "src" / "GLM.py")
        glm = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(glm)
        out = io.StringIO()
        assert glm.main(["-q", "what is controls?"], out=out) == 0
        assert "sequence with 0 items" in out.getvalue()


class TestTheMeasurement:

    def test_no_float_site_on_the_tag_path(self):
        assert exactness.module_float_sites(Path(YT.__file__)) == {}
        assert exactness.module_float_sites(Path(T.__file__)) == {}

    def test_the_report_and_stored_measurement_hold(self):
        report = YT.yaml_tags_report()
        assert report["held"] == report["of"] == 6
        assert report["marks_missed"] == []
        stored = YT.current()
        assert stored is not None, \
            "the stored measurement is stale; run the report writer"
        assert stored["held"] == stored["of"] == 6
        assert stored["scan"]["files_total"] == 51
        assert stored["scan"]["buckets"] == {
            "ToDo": 2, "done": 48, "ledger": 1, "other": 0}
        assert stored["scan"]["lines_total"] >= T.LINE_MINIMUM
        assert stored["scan"]["bytes_total"] > 0
        assert stored["scan"]["tag_count"] == 0
        assert stored["scan"]["files_with_tags"] == []
        assert stored["scan"]["tag_events"] == []
        assert stored["scan"]["parse_errors"] == []
        assert len(stored["controls"]["positive"]) == 7
        assert all(row["passed"] for row in stored["controls"]["positive"])
        assert len(stored["controls"]["negative"]) == 5
        assert all(row["passed"] for row in stored["controls"]["negative"])
        assert stored["shapes"]["records"] == 0
        assert stored["shapes"]["by_pattern"] == {}
        assert stored["language"]["counts"] == {"prose": 45, "yaml": 570}
        assert stored["language"]["yaml"] == {
            "studies": 391, "witness": 1, "yaml": 570,
            "scalar_paths": 61, "slice_scalars": 75, "slice_aliases": 2,
            "non_scalar": 40, "tags": 0}
        assert stored["structured"]["records_total"] == 1290
        assert stored["structured"]["intact"] is True
        for key, held in (("phase_302", 8), ("phase_303", 6),
                          ("phase_304", 6), ("phase_305", 6),
                          ("phase_306", 6), ("phase_307", 6),
                          ("phase_308", 6), ("phase_309", 6),
                          ("phase_310", 6), ("phase_316", 6),
                          ("phase_318", 6)):
            assert stored["prior_studies"][key]["held"] == held
            assert stored["prior_studies"][key]["stored_current"] is True
        assert stored["module_digest"] == YT.module_digest()
        assert stored["shapes"]["sources"] == YT.source_digests()

    def test_the_tag_state_turns_stale_when_a_source_digest_moves(
            self, monkeypatch):
        stored = YT.measurements(refresh=True)
        assert stored is not None
        live = dict(stored["shapes"]["sources"])
        assert all(live.values())
        moved = dict(live)
        moved["yaml_tags"] = "0" * 64
        monkeypatch.setattr(YT, "source_digests", lambda: moved)
        state = YT.state()
        assert state["present"] is True
        assert state["fresh"] is False
        assert state["verdict"] == "stale"
        assert state["live_sources"] == moved

    def test_the_study_declares_the_same_marks(self):
        root = Path(__file__).resolve().parents[3]
        text = (root / "studies" / "YAML_TAGS_STUDY.md").read_text(
            encoding="utf-8")
        assert "This study is Phase 319." in text
        for mark in T.MARKS:
            assert f"**{mark}**" in text
        assert "6 of 6 marks" in text
        assert "30 tests" in text
