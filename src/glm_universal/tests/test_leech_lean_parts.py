"""Tests for the ``leechlean`` part lexer and address book (Phase 354).

*Created 18 December 2026 (Phase 354).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import leech_lean as ll
from glm_universal.reasoning import leech_lean_parts_tasks as tasks
from glm_universal.reasoning import lean_parts as lp
from glm_universal.runtime import toolbox
from glm_universal.substrate import leech2


def test_report_meets_marks_and_has_no_float_site():
    report = ll.parts_report()
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["P1", "P2", "P3", "P4", "P5"], "missed": [],
    }
    assert report["checks"]["codebook_unchanged"] is True
    assert report["checks"]["exact_path_ok"] is True
    assert report["corpus"]["files"] > 0
    assert report["corpus"]["failures"] == []
    assert report["corpus"]["files_unchanged"] is True
    root = Path(ll.__file__).resolve().parent.parent
    for name in tasks.SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert exactness.module_certain_float_divisions(root / name) == (), name


def test_lexer_round_trips_and_names_parts():
    text = ("/- a /- nested -/ comment -/\n"
            "theorem foo (x : Nat) : x = x := by\n"
            "  simp [bar]\n-- tail\n")
    toks = lp.tokenize(text)
    assert "".join(t.text for t in toks) == text
    keys = [t.key for t in toks]
    assert "kw:theorem" in keys and "ident:foo" in keys and "sym::=" in keys
    assert [t.text for t in toks if t.kind == "comment"][0] == \
        "/- a /- nested -/ comment -/"
    assert "b:kw:theorem|ident:foo" in lp.bigrams(toks)
    frames = lp.decl_frames(toks)
    assert len(frames) == 1 and frames[0].startswith("f:theorem|body=by|len2=")
    assert "t:simp" in lp.tactic_heads(toks)
    unicode_toks = lp.tokenize("def αβ : Prop := True")
    assert "".join(t.text for t in unicode_toks) == "def αβ : Prop := True"
    assert "ident:αβ" in [t.key for t in unicode_toks]
    assert lp.module_of("RequestProject/GLM/Golay/Code.lean") == "Golay"
    assert ll.parts_of_text("x") == ("ident:x",)


def test_codebook_is_injective_leech_and_exact():
    book = ll.load()
    report = ll.codebook_report()
    assert report["parts"] == len(book.parts) == 39992
    assert report["distinct_addresses"] == report["parts"]
    assert report["collisions"] == 0
    assert report["not_in_leech"] == []
    assert report["energy_mismatches"] == []
    first = next(iter(book.parts.values()))
    assert ll.address_of(first.key) == first.address
    assert leech2.in_leech(first.address)
    assert leech2.norm2(first.address) // 8 == first.energy
    assert ll.address_of("ident:__not_a_real_part__") is None


def test_permuted_control_loses_the_addressing():
    report = ll.parts_report()
    a = report["agreement"]
    assert a["real"]["undisplaced"]["fraction"] >= tasks.MIN_UNDISPLACED
    assert a["drop_all"] >= tasks.MIN_DROP
    assert a["drop_undisplaced"] >= tasks.MIN_DROP
    assert a["real"]["all"]["fraction"] > a["permuted"]["all"]["fraction"]
    permuted = ll.permuted_addresses()
    real = {p.key: p.address for p in ll.load().parts.values()}
    assert sorted(permuted.values()) == sorted(real.values())
    assert permuted != real


def test_corpus_coverage_and_missing_parts_are_named():
    corpus = ll.corpus_report()
    assert corpus["files"] == corpus["exact_round_trips"]
    assert corpus["held_parts"] > 0
    assert corpus["held_missing_addresses"] == 0
    assert corpus["held_distinct_addresses"] == corpus["held_parts"]
    assert corpus["held_parts"] + len(corpus["missing_parts"]) == \
        corpus["distinct_parts"]
    assert corpus["held_occurrences"] + corpus["missing_occurrences"] == \
        corpus["tokens"]
    book = ll.load()
    assert all(key not in book.parts for key in corpus["missing_parts"])
    assert corpus["missing_parts"] == sorted(corpus["missing_parts"])


def test_tool_reaches_the_part_address_book():
    tool = toolbox.tool_named("lean parts")
    assert tool.module == "reasoning.leech_lean"
    result = tool.run("")
    assert result.ok is True
    assert "round-trip byte-exact" in result.text
    one = tool.run("kw:theorem")
    assert one.ok is True
    assert "address" in one.text
    refused = tool.run("ident:__not_a_real_part__")
    assert refused.ok is False and "refused" in refused.text
