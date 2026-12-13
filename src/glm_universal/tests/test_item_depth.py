"""D23: an item is read folder by folder, and the study says what each gave.

A folder of a supplied item that no study names is a folder nobody read.  The
rule was written after two rounds read only the top-level files of
``spatial_arithmetic_study`` and called the item measured; this file holds it
for that item, and the parser is tested against a planted name so the check
can fail.  The study's section 13 is the register: one row per folder, what it
holds, and its verdict.

Created 13 December 2026 (Phase 255).
"""

from typing import Dict

from glm_universal.constants import SOURCE_TODO_DIR, STUDIES_DIR

STUDY = STUDIES_DIR / "SPATIAL_ARITHMETIC_STUDY.md"
ITEM = SOURCE_TODO_DIR / "spatial_arithmetic_study"


def _register(text: str) -> Dict[str, str]:
    """The section 13 table: folder name in the first cell, the whole row after."""
    out: Dict[str, str] = {}
    inside = False
    for line in text.splitlines():
        if line.startswith("## 13."):
            inside = True
            continue
        if inside and line.startswith("## "):
            break
        if not inside or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] in ("folder", "") or set(cells[0]) <= {"-", ":"}:
            continue
        name = cells[0].strip("`").rstrip("/")
        out[name] = line
    return out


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
        assert "moved out" in named[name], f"{name} is named but not on disk"


def test_the_register_parser_can_fail():
    """The control: a planted row is read, and an unread folder is not."""
    planted = ("## 13. The folders\n\n| folder | holds | verdict |\n|---|---|---|\n"
               "| `made_up/` | nothing | not taken |\n")
    named = _register(planted)
    assert set(named) == {"made_up"}
    assert {"a_folder_nobody_read"} - set(named) == {"a_folder_nobody_read"}
