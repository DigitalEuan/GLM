"""Tests for the wider definition glossary (Phase 609).

*Created 2 January 2027 (Phase 609).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.knowledge import wide_glossary as wg
from glm_universal.reasoning import exactness


def test_wider_glossary_has_37_declared_entries():
    entries = wg.wider_glossary()
    terms = [t for t, _ in entries]
    assert len(entries) == 37
    assert len(set(terms)) == 37
    assert entries[:27] == wg.gl.GLOSSARY
    added = [t for t, _ in entries[27:]]
    assert added == [
        "Heat", "Actuation", "Thermal expansion", "Thermoelectric generation",
        "Sintering", "Dimension / ambient dimension", "Rank",
        "Projection / puncturing", "Lens", "Observer",
    ]
    assert all(g.strip() for _, g in entries)


def test_parse_block_reads_only_the_declared_section():
    text = ("## Part I — Test\n\n"
            "- **A:** first\n"
            "- **B:** second\n"
            "  continued here\n\n"
            "not an entry\n"
            "- **C:** later\n")
    assert wg.parse_block(text, "## Part I — Test") == (
        ("A", "first"), ("B", "second continued here"))
    assert wg.parse_block(text, "## Missing") == ()
    entries = wg.wider_glossary()
    lens = dict(entries)["Lens"]
    assert lens.endswith("camera matrix.")
    assert lens.startswith("every choice")


def _synthetic(answered: int = 23, old_answered: int = 22) -> dict:
    rows = []
    terms = list(wg.OLD_ANSWERED)
    extra = [f"extra {i}" for i in range(37 - len(terms))]
    all_terms = terms + extra
    for i, term in enumerate(all_terms):
        group = ("appendix" if i < 27 else
                 "friction" if i < 32 else "dimension")
        is_answered = (i < old_answered) or (len(terms) <= i < answered)
        if is_answered:
            rows.append({
                "term": term, "group": group, "answered": True,
                "address": "paper.md#x", "grade": 2, "agrees": True,
                "quality": {"strength": 0, "source": "docstring",
                            "support": 3},
            })
        else:
            rows.append({
                "term": term, "group": group, "answered": False,
                "refusal": "no declared pattern", "mentions": 1,
            })
    return {
        "terms": 37,
        "group_counts": {"appendix": 27, "friction": 5, "dimension": 5},
        "duplicates": [],
        "answered": answered,
        "described": answered,
        "held_out": 10,
        "leaks": 0,
        "rows": rows,
    }


def test_marks_follow_the_declared_bars():
    good = wg._marks(_synthetic())
    assert good == {"W1": True, "W2": True, "W3": True,
                    "W4": True, "W5": True}
    assert wg.marks({"marks": good}) == good

    not_wider = wg._marks(_synthetic(answered=22))
    assert not_wider["W2"] is False
    lost_old = wg._marks(_synthetic(old_answered=21))
    assert lost_old["W3"] is False

    report = _synthetic()
    report["leaks"] = 1
    assert wg._marks(report)["W4"] is False
    report = _synthetic()
    report["rows"][0].pop("quality")
    assert wg._marks(report)["W5"] is False


def test_no_float_site_and_sources_are_read_only():
    path = Path(wg.__file__)
    assert exactness.module_float_sites(path) == {}
    assert not exactness.module_certain_float_divisions(path)
    assert wg.FRICTION_SOURCE.exists() and wg.DIMENSION_SOURCE.exists()
    assert len(wg._read_block(wg.FRICTION_SOURCE, wg.FRICTION_HEADING)) == 5
    assert len(wg._read_block(wg.DIMENSION_SOURCE, wg.DIMENSION_HEADING)) == 5
