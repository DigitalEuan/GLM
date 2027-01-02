"""Tests for grade-ranked definition answers (Phase 610).

*Created 2 January 2027 (Phase 610).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.knowledge import grade_ranked_define as gr
from glm_universal.reasoning import exactness


def test_rank_orders_by_score_and_keeps_context_ties():
    low = {"strength": 2, "source": "docstring", "support": 0}
    high = {"strength": 1, "source": "state document", "support": 4}
    middle_a = {"strength": 2, "source": "docstring", "support": 3}
    middle_b = {"strength": 2, "source": "archive or supplied", "support": 2}
    rows = [low, middle_a, high, middle_b]
    ranked = gr.rank_candidates(rows)
    assert ranked[0] is high
    assert ranked[1] is middle_a and ranked[2] is middle_b
    assert ranked[3] is low


def _synthetic(agree: int = 11) -> dict:
    rows = []
    for i in range(37):
        term = gr.ADDED_ANSWERED[i] if i < 3 else f"term {i}"
        if i < 25:
            is_added = term in gr.ADDED_ANSWERED
            rows.append({
                "term": term, "group": "friction" if is_added else "appendix",
                "answered": True, "address": "paper.md#x",
                "ranked_grade": 2 if i < agree else 0,
                "ranked_agree": i < agree,
                "baseline_grade": 2 if i < 5 else 0,
                "baseline_agree": i < 5,
                "moved": False,
                "quality": {"strength": 0, "source": "docstring",
                            "support": 2},
            })
        else:
            rows.append({
                "term": term, "group": "appendix", "answered": False,
                "ranked_grade": 0, "ranked_agree": False,
                "baseline_grade": 0, "baseline_agree": False,
                "refusal": "no declared pattern", "mentions": 1,
            })
    return {
        "terms": 37,
        "rows": rows,
        "answered": 25,
        "described": 25,
        "baseline_answered": 25,
        "baseline_answered_terms": [f"term {i}" for i in range(3, 25)]
        + list(gr.ADDED_ANSWERED),
        "agree": agree,
        "total_grade": 36,
        "mismatched_total": 7,
        "held_out": 19,
        "leaks": 0,
    }


def test_marks_follow_the_declared_bars():
    good = gr._marks(_synthetic())
    assert good == {"R1": True, "R2": True, "R3": True,
                    "R4": True, "R5": True}
    assert gr.marks({"marks": good}) == good

    assert gr._marks(_synthetic(agree=10))["R3"] is False
    report = _synthetic()
    for row in report["rows"]:
        if row["term"] in gr.ADDED_ANSWERED:
            row["ranked_agree"] = False
            row["ranked_grade"] = 0
    assert gr._marks(report)["R4"] is False
    report = _synthetic()
    report["leaks"] = 1
    assert gr._marks(report)["R1"] is False
    report = _synthetic()
    report["answered"] = 24
    assert gr._marks(report)["R2"] is False
    report = _synthetic()
    report["total_grade"] = 32
    assert gr._marks(report)["R5"] is False


def test_baseline_constants_match_phase_609():
    assert gr.BASELINE_ANSWERED == 25
    assert gr.BASELINE_AGREE == 10
    assert gr.BASELINE_TOTAL == 32
    assert gr.ADDED_ANSWERED == ("Heat", "Rank", "Observer")
    assert len(gr.wg.wider_glossary()) == 37


def test_no_float_site():
    path = Path(gr.__file__)
    assert exactness.module_float_sites(path) == {}
    assert not exactness.module_certain_float_divisions(path)
