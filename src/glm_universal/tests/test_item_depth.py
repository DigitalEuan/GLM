"""D23: an item is read folder by folder, and the study says what each gave.

A folder of a supplied item that no study names is a folder nobody read.  The
rule was written after two rounds read only the top-level files of
``spatial_arithmetic_study`` and called the item measured.  This file holds the
rule for that item and, through ``reasoning/item_depth``, for every recent
item at a finished stage.  The parser is tested against a planted row and a
verdict it does not know, so the checks can fail.

Created 13 December 2026 (Phase 255; generalised in Phase 257).
"""

from typing import Dict

from glm_universal.constants import SOURCE_TODO_DIR, STUDIES_DIR
from glm_universal.reasoning import item_depth

STUDY = STUDIES_DIR / "SPATIAL_ARITHMETIC_STUDY.md"
ITEM = SOURCE_TODO_DIR / "spatial_arithmetic_study"


def _register(text: str) -> Dict[str, str]:
    """The study's register table, as the census reads it."""
    return item_depth.register(text)


def test_every_folder_of_the_item_is_named_in_the_register():
    """A folder on disk that the study does not name is a folder nobody read."""
    named = _register(STUDY.read_text(encoding="utf-8"))
    folders = {p.name for p in ITEM.iterdir() if p.is_dir()}
    missing = sorted(folders - set(named))
    assert not missing, f"read these folders and name their verdict: {missing}"


def test_a_named_folder_that_is_gone_says_it_moved():
    """A name the item no longer holds must say where it went."""
    named = _register(STUDY.read_text(encoding="utf-8"))
    folders = {p.name for p in ITEM.iterdir() if p.is_dir()}
    for name in sorted(set(named) - folders):
        assert named[name] == "moved out", f"{name} is named but not on disk"


def test_the_register_parser_can_fail():
    """The control: a planted row is read, and an unknown verdict is not."""
    planted = ("## 13. The folders, one at a time\n\n| folder | holds | verdict |\n"
               "|---|---|---|\n| `made_up/` | nothing | taken in §4 |\n"
               "| `half_read/` | something | maybe later |\n")
    named = _register(planted)
    assert named == {"made_up": "taken"}
    assert {"a_folder_nobody_read"} - set(named) == {"a_folder_nobody_read"}


def test_no_finished_item_carries_an_unread_folder():
    """The gate: an item at measured or later may not leave a folder unread."""
    data = item_depth.report()
    marks = item_depth.marks_report(data)
    assert marks["marks"]["I1"] is True, data["no_row"]
    assert marks["marks"]["I2"] is True, data["gate_failures"]


def test_every_recent_item_with_papers_has_a_register_or_a_named_gap():
    """An item taken since 10 December must carry a study, and a register."""
    data = item_depth.report()
    for item in data["recent"]:
        if item["study"] is None:
            assert item["id"] in data["no_study"]
            continue
        assert item["register"] > 0, f"{item['id']} has folders and no register"


def test_the_four_counts_of_a_missing_row_add_up_to_the_folders_on_disk():
    """A headline and its list cannot disagree: the four kinds partition the
    folders that have no row, and the total equals what is on the disk."""
    data = item_depth.report()
    total = (data["no_row"] + data["unregistered_folders"]
             + data["old_no_row"] + data["old_unregistered"])
    on_disk = sum(len(i["missing"]) for i in data["items"])
    assert total == on_disk
    assert data["no_row"] == sum(len(i["missing"]) for i in data["recent"]
                                 if i["study"] is not None)


def test_the_census_scopes_the_rule_to_the_owners_cutoff():
    """The rule holds for items taken since 10 December, and counts the older ones."""
    data = item_depth.report()
    assert data["recent_with_folders"] > 0
    assert data["recent_with_folders"] <= data["with_folders"]
    for name in data["recent_without_register"]:
        assert name in data["no_study"]
