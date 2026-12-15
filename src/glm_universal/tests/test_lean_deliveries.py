"""The Lean-delivery census: what a supplied delivery would add, measured.

*Created 15 November 2026 (platform round, P4 intake; Phase 189).*

These tests hold the census's own contract, not the numbers of one delivery:
the counts move as soon as an item is absorbed, filed in `done/` or edited,
which is exactly what the census is for.  What must not move is that every
supplied file is classified, that a classification is never invented, that the
import count cannot resolve more imports than it counted, and that taking the
census writes nothing.

The study is `studies/LEAN_DELIVERIES_CENSUS_STUDY.md`.

*Last altered 13 December 2026 (the `mog_cube_1` reading, Phase 234: the
contract of :func:`lean_deliveries.mog_cube_report`, which compares one
development against the copy filed under an absorbed item and against the
tree's language files; the study is `studies/MOG_CUBE_LANGUAGE_STUDY.md`).*
"""
from __future__ import annotations

import pytest

from glm_universal.constants import SOURCE_MATERIAL_DIR
from glm_universal.corpus import lean_deliveries as ld

VERDICTS = {"identical", "name", "new"}


class TestTheMogCubeReading:
    """The same contract for one development: every file classified, the
    language layer counted whole, and nothing written."""

    def test_every_item_file_is_classified_against_the_filed_copy(self):
        report = ld.mog_cube_report()
        assert report["item_files"] > 0, "the item's Lean root was not found"
        counted = (report["identical_to_archive"] + report["same_name_different"]
                   + len(set(report["tree_named_names"])))
        assert counted <= report["item_files"] + report["archive_files"]
        assert (len(report["archive_identical_names"])
                == report["identical_to_archive"])
        assert (len(report["archive_differ_names"])
                == report["same_name_different"])
        assert (len(report["tree_identical_names"])
                == report["identical_to_tree"])

    def test_the_language_layer_is_counted_whole(self):
        report = ld.mog_cube_report()
        present, absent = report["language_present"], report["language_absent"]
        assert sorted(set(present) | set(absent)) == sorted(ld.LANGUAGE_FILES)
        assert not set(present) & set(absent)
        assert report["language_files"] == len(ld.LANGUAGE_FILES)

    def test_the_language_files_are_the_items_own_names(self):
        for name in ld.LANGUAGE_FILES:
            assert name.endswith(".lean"), name
        assert "Learning.lean" in ld.LANGUAGE_FILES
        assert "Capstone.lean" in ld.LANGUAGE_FILES

    def test_the_reading_writes_nothing(self):
        before = sorted(p.name for p in SOURCE_MATERIAL_DIR.rglob("*") if p.is_file())
        first = ld.mog_cube_report()
        second = ld.mog_cube_report()
        after = sorted(p.name for p in SOURCE_MATERIAL_DIR.rglob("*") if p.is_file())
        assert before == after
        assert first == second

    def test_format_mog_cube_quotes_the_counts(self):
        report = ld.mog_cube_report()
        text = ld.format_mog_cube(report)
        assert f"mog_cube_1: {report['item_files']} Lean files" in text
        assert "byte-identical to that copy:" in text
        assert "language layer:" in text


class TestTheCensus:
    def test_every_supplied_file_is_classified(self):
        report = ld.census_report()
        assert report["rows"], "no supplied Lean file was found to classify"
        for row in report["rows"]:
            assert row["verdict"] in VERDICTS, row["path"]
            assert row["declarations"] >= row["decls_already_in_tree"], row["path"]
            assert row["decls_new"] >= 0, row["path"]
            assert row["sorry"] >= 0, row["path"]

    def test_a_byte_identical_copy_names_the_tree_file_it_duplicates(self):
        for row in ld.census_report()["rows"]:
            if row["verdict"] == "identical":
                assert row["identical_to"], row["path"]
            else:
                assert not row["identical_to"], row["path"]

    def test_the_import_count_cannot_resolve_more_than_it_counted(self):
        report = ld.census_report()
        assert 0 <= report["item_local_imports_resolved"] <= report["item_local_imports"]

    def test_the_items_add_up_to_the_rows(self):
        report = ld.census_report()
        for item, stats in report["items"].items():
            rows = [r for r in report["rows"] if r["item"] == item]
            assert stats["files"] == len(rows)
            assert stats["identical"] + stats["same_name"] + stats["new"] == len(rows)

    def test_the_tree_it_reads_is_the_build_tree(self):
        report = ld.census_report()
        assert report["tree_files"] > 400
        assert report["tree_declarations"] > 5000

    def test_taking_the_census_writes_nothing(self):
        before = sorted(p.name for p in SOURCE_MATERIAL_DIR.rglob("*") if p.is_file())
        first = ld.census_report()
        second = ld.census_report()
        after = sorted(p.name for p in SOURCE_MATERIAL_DIR.rglob("*") if p.is_file())
        assert before == after
        assert first["tree_files"] == second["tree_files"]
        assert len(first["rows"]) == len(second["rows"])

    def test_format_report_quotes_the_counts(self):
        report = ld.census_report()
        text = ld.format_report(report)
        assert f"build tree: {report['tree_files']} Lean files" in text
        assert "item-local imports:" in text

    @pytest.mark.parametrize("item", ld.ITEMS)
    def test_the_two_named_items_are_an_item_or_already_filed(self, item):
        report = ld.census_report([item])
        in_todo = (SOURCE_MATERIAL_DIR / "ToDo" / item).is_dir()
        in_done = (SOURCE_MATERIAL_DIR / "done" / item).is_dir()
        assert in_todo or in_done, f"{item} is neither in ToDo/ nor in done/"
        if not in_todo:
            assert item not in report["items"] or report["items"][item]["files"] == 0
