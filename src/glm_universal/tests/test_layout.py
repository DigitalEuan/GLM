"""The repository's faces, and the moves the map declares.

Every test here answers one question: does the tree still have one place for
each kind of file?  The rule itself lives in :mod:`glm_universal.layout`; this
file holds it against the tree as it stands.

*Created 13 December 2026 (Phase 233: the repository, reorganised to the
directive).*
"""
from __future__ import annotations

from glm_universal import layout
from glm_universal import tools
from glm_universal.constants import REPOSITORY_MAP_DOCUMENT


def test_every_top_level_entry_has_one_face():
    report = layout.report()
    assert report["unplaced"] == [], report["unplaced"]
    assert report["ok"]


def test_the_map_names_the_same_five_faces():
    assert set(layout.FACES) == {"machine", "knowledge", "supply", "record",
                                 "state"}
    assert layout.report()["map_problems"] == []
    text = REPOSITORY_MAP_DOCUMENT.read_text(encoding="utf-8")
    for face in layout.FACES:
        assert f"`{face}`" in text


def test_a_path_is_put_in_its_face_by_its_first_part():
    assert layout.face_of("src/glm_universal/layout.py") == "machine"
    assert layout.face_of("src/lean/RequestProject/GLM/LeechShells.lean") == "machine"
    assert layout.face_of("studies/TOOL_MACHINE_STUDY.md") == "knowledge"
    assert layout.face_of("source_material/ToDo/anything/at/all.txt") == "supply"
    assert layout.face_of("archive/MASTER_PLAN_ARCHIVE.md") == "record"
    assert layout.face_of("STATUS.md") == "state"
    assert layout.face_of("./README.md") == "state"


def test_a_path_with_no_declared_first_part_has_no_face():
    assert layout.face_of("no_such_folder/file.md") is None
    assert layout.face_of("UNPLACED.md") is None
    assert layout.face_of("") is None


def test_every_face_holds_something():
    counts = layout.report()["faces"]
    for face in layout.FACES:
        assert counts[face] > 0, face


def test_each_declared_move_says_where_it_goes_and_why():
    declared = layout.moves()
    assert len(declared) == layout.report()["moves_declared"]
    for move in declared:
        assert move["to"].startswith("archive/"), move["to"]
        assert layout.face_of(move["to"]) == "record"
        assert len(str(move["why"])) > 40, move["why"]
        # a move is either still at its source or already at its target
        assert move["source"] or move["target"], move


def test_the_move_status_is_read_from_the_tree(tmp_path):
    (tmp_path / "archive").mkdir()
    (tmp_path / "MASTER_PLAN.md").write_text("the log\n", encoding="utf-8")
    # WHITEBOARD.md has moved: its target is there and its source is not
    (tmp_path / "archive" / "WHITEBOARD.md").write_text("the record\n",
                                                        encoding="utf-8")
    status = {m["from"]: m["landed"] for m in layout.moves(tmp_path)}
    assert status["MASTER_PLAN.md"] is False
    assert status["WHITEBOARD.md"] is True


def test_a_move_left_in_both_places_has_not_landed(tmp_path):
    (tmp_path / "archive").mkdir()
    (tmp_path / "WHITEBOARD.md").write_text("the round\n", encoding="utf-8")
    (tmp_path / "archive" / "WHITEBOARD.md").write_text("the record\n",
                                                        encoding="utf-8")
    status = {m["from"]: m["landed"] for m in layout.moves(tmp_path)}
    assert status["WHITEBOARD.md"] is False


def test_an_undeclared_entry_is_reported_as_unplaced(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "NOTES.md").write_text("scratch\n", encoding="utf-8")
    assert layout.unplaced(tmp_path) == ("NOTES.md",)


def test_the_tool_answers_and_exits_clean():
    assert tools.run(["layout"]) == 0
    assert tools.run(["layout", "--json"]) == 0
