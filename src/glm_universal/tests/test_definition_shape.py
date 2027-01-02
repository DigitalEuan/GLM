"""Tests for gloss-blind definition shapes (Phase 612).

*Created 2 January 2027 (Phase 612).*
"""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from glm_universal.knowledge import answer as ans
from glm_universal.knowledge import definition_shape as ds
from glm_universal.reasoning import exactness


def _sentence(text: str, address: str = "doc.md#p0.s0",
              document: str = "doc.md",
              tokens: tuple | None = None) -> SimpleNamespace:
    return SimpleNamespace(text=text, address=address, document=document,
                           tokens=tokens if tokens is not None
                           else ans.tokens_of(text))


def test_both_shapes_fire_on_their_forms_and_stay_bounded():
    # S: the colon follows a short subject phrase after the opening term.
    rank = _sentence("rank of map G -> F2^len : number of distinct images")
    assert ds.extended_colon_gloss(rank, ("rank",)) == "number of distinct images"
    # A direct colon after the term is define's own pattern, not the shape.
    direct = _sentence("Rank: number of independent degrees")
    assert ds.extended_colon_gloss(direct, ("rank",)) is None
    # A table row and a heading are never shape candidates.
    table = _sentence("| Rank | number of images | note |")
    assert ds.extended_colon_gloss(table, ("rank",)) is None

    # A: the term opens the clause after a colon and is followed by "as".
    heat = _sentence(
        "The plan asked for a thermomechanical analogy:\nheat as "
        "concentration or disagreement, and an actuation that answers it.")
    assert ds.colon_as_gloss(heat, ("heat",)) == (
        "concentration or disagreement, and an actuation that answers it.")
    # A longer tail is bounded out, and a non-clause-start term is skipped.
    long_tail = _sentence("analogy: heat as " + "word " * 20)
    assert ds.colon_as_gloss(long_tail, ("heat",)) is None
    middle = _sentence("The plan: a heat as temperature relation.")
    assert ds.colon_as_gloss(middle, ("heat",)) is None


def _synthetic(agree: int = 11, total: int = 35) -> dict:
    rows = []
    for i in range(37):
        term = ds.ADDED_TERMS[i] if i < 3 else f"term {i}"
        if i < 25:
            rows.append({
                "term": term, "answered": True,
                "address": "doc.md#p0.s0",
                "grade": 2 if i < agree else 0,
                "agrees": i < agree,
                "candidate_agrees": i < 3,
                "quality": {"strength": 0, "source": "docstring",
                            "support": 2},
                "removed": {rule: 0 for rule in ds.dh.RULES},
                "shapes": {shape: 0 for shape in ds.SHAPES},
            })
        else:
            rows.append({
                "term": term, "answered": False,
                "refusal": "no declared pattern", "mentions": 1,
            })
    return {
        "terms": 37,
        "rows": rows,
        "answered": 25,
        "described": 25,
        "baseline_answered": 25,
        "baseline_answered_terms": [f"term {i}" for i in range(3, 25)]
        + list(ds.ADDED_TERMS),
        "agree": agree,
        "total_grade": total,
        "mismatched_total": 7,
        "held_out": 19,
        "leaks": 0,
        "shape_counts": {shape: 2 for shape in ds.SHAPES},
        "kept_artefacts": 0,
        "added_candidate_agree": {term: True for term in ds.ADDED_TERMS},
    }


def test_marks_follow_the_declared_bars():
    good = ds._marks(_synthetic())
    assert good == {"S1": True, "S2": True, "S3": True,
                    "S4": True, "S5": True}
    assert ds.marks({"marks": good}) == good

    report = _synthetic()
    report["shape_counts"]["colon_as"] = 0
    assert ds._marks(report)["S2"] is False
    report = _synthetic()
    report["kept_artefacts"] = 1
    assert ds._marks(report)["S2"] is False
    report = _synthetic()
    report["answered"] = 24
    assert ds._marks(report)["S3"] is False
    report = _synthetic()
    report["added_candidate_agree"] = {term: False for term in ds.ADDED_TERMS}
    assert ds._marks(report)["S4"] is False
    report = _synthetic()
    report["leaks"] = 1
    assert ds._marks(report)["S1"] is False
    report = _synthetic(agree=10)
    assert ds._marks(report)["S5"] is False
    report = _synthetic(total=34)
    assert ds._marks(report)["S5"] is False


def test_baseline_constants_and_no_float_site():
    assert ds.BASELINE_ANSWERED == 25
    assert ds.BASELINE_CONTEXT_AGREE == 10
    assert ds.BASELINE_CONTEXT_TOTAL == 32
    assert ds.BASELINE_HYGIENE_AGREE == 11
    assert ds.BASELINE_HYGIENE_TOTAL == 35
    assert ds.ADDED_TERMS == ("Heat", "Rank", "Observer")
    assert ds.SHAPES == ("extended_colon", "colon_as")
    assert ds.is_own_source("studies/DEFINITION_SHAPE_STUDY.md#p0.s0")
    assert ds.is_own_source("src/glm_universal/knowledge/definition_shape.py#p0.s1")
    assert not ds.is_own_source("studies/GLM_ACADEMIC_PAPER.md#p616.s0")
    assert len(ds.wg.wider_glossary()) == 37
    path = Path(ds.__file__)
    assert exactness.module_float_sites(path) == {}
    assert not exactness.module_certain_float_divisions(path)
