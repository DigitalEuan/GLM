"""Tests for definition extraction hygiene (Phase 611).

*Created 2 January 2027 (Phase 611).*
"""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from glm_universal.knowledge import definition_hygiene as dh
from glm_universal.reasoning import exactness


def _sentence(text: str, address: str = "doc.md#p0.s0",
              document: str = "doc.md") -> SimpleNamespace:
    return SimpleNamespace(text=text, address=address, document=document,
                           tokens=tuple(text.split()))


def test_three_rules_are_gloss_blind_and_fire_on_their_forms():
    # D: a JSON report under source_material is a data file on extension.
    data = {"address": "source_material/out/engine.json#p0.s0",
            "pattern": "gloss::", "text": "escalation: survives every scale read"}
    assert "data_file" in dh.classify("escalation", data, _sentence(data["text"]))
    # A Python or Markdown document is not a data file.
    code = {"address": "src/glm_universal/x.py#p0.s0",
            "pattern": "gloss::", "text": "Thing: a prose gloss here."}
    assert dh.classify("Thing", code, _sentence(code["text"])) == ()

    # C: a spaced colon is a relation expression, an attached colon is a gloss.
    spaced = {"address": "doc.md#p0.s0", "pattern": "gloss::",
              "text": "heat : temperature :: force : ?"}
    assert "detached_colon" in dh.classify("heat", spaced, _sentence(spaced["text"]))
    attached = {"address": "doc.md#p0.s0", "pattern": "gloss::",
                "text": "**Faculty:** address now reachable."}
    assert dh.classify("Faculty", attached, _sentence(attached["text"])) == ()

    # T: a short separator title with no sentence end is not a definition.
    title = {"address": "doc.py#p0.s0", "pattern": "gloss:—",
             "text": "OBSERVER — Active Execution Engine"}
    assert "heading_title" in dh.classify("Observer", title, _sentence(title["text"]))
    # The same line with a sentence end and a real predicate is kept.
    prose = {"address": "doc.md#p0.s0", "pattern": "gloss::",
             "text": "The Observer is the active engine."}
    assert dh.classify("Observer", prose, _sentence(prose["text"])) == ()


def test_filter_keeps_context_order_and_counts_each_rule():
    candidates = [
        {"sid": 0, "address": "a.json#p0.s0", "pattern": "gloss::",
         "text": "x: report line.", "support": 4},
        {"sid": 1, "address": "a.md#p0.s0", "pattern": "gloss::",
         "text": "heat : temperature :: force : ?", "support": 3},
        {"sid": 2, "address": "a.py#p0.s0", "pattern": "gloss:—",
         "text": "OBSERVER — Active Engine", "support": 2},
        {"sid": 3, "address": "a.md#p0.s0", "pattern": "copula:is",
         "text": "A term is a kept definition.", "support": 2},
        {"sid": 4, "address": "a.md#p0.s0", "pattern": "gloss::",
         "text": "Term: another kept definition.", "support": 1},
    ]
    sentences = [_sentence(c["text"], c["address"], c["address"].split("#")[0])
                 for c in candidates]
    kept, removed, counts = dh.filter_candidates("heat", candidates, sentences)
    assert [c["sid"] for c in kept] == [3, 4]
    assert counts == {"data_file": 1, "detached_colon": 1, "heading_title": 1}
    assert [r["address"] for r in removed] == [
        "a.json#p0.s0", "a.md#p0.s0", "a.py#p0.s0"]


def _synthetic(agree: int = 11) -> dict:
    rows = []
    for i in range(37):
        term = dh.ADDED_ANSWERED[i] if i < 3 else f"term {i}"
        if i < 25:
            rows.append({
                "term": term, "answered": True, "address": "doc.md#p0.s0",
                "grade": 2 if i < agree else 0,
                "agrees": i < agree,
                "quality": {"strength": 0, "source": "docstring",
                            "support": 2},
                "removed": {rule: 0 for rule in dh.RULES},
            })
        else:
            rows.append({
                "term": term, "answered": False, "refusal": "no declared pattern",
                "mentions": 1,
            })
    return {
        "terms": 37,
        "rows": rows,
        "answered": 25,
        "described": 25,
        "baseline_answered": 25,
        "baseline_answered_terms": [f"term {i}" for i in range(3, 25)]
        + list(dh.ADDED_ANSWERED),
        "agree": agree,
        "total_grade": 34,
        "mismatched_total": 7,
        "held_out": 19,
        "leaks": 0,
        "rule_counts": {rule: 2 for rule in dh.RULES},
        "kept_artefacts": 0,
    }


def test_marks_follow_the_declared_bars():
    good = dh._marks(_synthetic())
    assert good == {"H1": True, "H2": True, "H3": True,
                    "H4": True, "H5": True}
    assert dh.marks({"marks": good}) == good

    assert dh._marks(_synthetic(agree=10))["H4"] is False
    report = _synthetic()
    for row in report["rows"]:
        if row["term"] in dh.ADDED_ANSWERED:
            row["agrees"] = False
            row["grade"] = 0
    assert dh._marks(report)["H5"] is False
    report = _synthetic()
    report["rule_counts"]["detached_colon"] = 0
    assert dh._marks(report)["H2"] is False
    report = _synthetic()
    report["kept_artefacts"] = 1
    assert dh._marks(report)["H2"] is False
    report = _synthetic()
    report["leaks"] = 1
    assert dh._marks(report)["H1"] is False
    report = _synthetic()
    report["answered"] = 24
    assert dh._marks(report)["H3"] is False
    report = _synthetic()
    report["total_grade"] = 32
    assert dh._marks(report)["H4"] is False


def test_baseline_constants_and_no_float_site():
    assert dh.BASELINE_ANSWERED == 25
    assert dh.BASELINE_AGREE == 10
    assert dh.BASELINE_TOTAL == 32
    assert dh.ADDED_ANSWERED == ("Heat", "Rank", "Observer")
    assert len(dh.wg.wider_glossary()) == 37
    path = Path(dh.__file__)
    assert exactness.module_float_sites(path) == {}
    assert not exactness.module_certain_float_divisions(path)
