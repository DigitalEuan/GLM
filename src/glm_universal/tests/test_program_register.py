"""The program-text register: the source index, its file claims, and its marks.

*Created 11 December 2026 (the roadmap's P6; ``PROGRAM_REGISTER_STUDY``).*
*Last altered 30 December 2026 (T12(a): a focused test shows that ``where is X
written/declared/proved/stated`` and ``which module defines X`` /
``where does X live`` reach the program register for a Python name, refuse an
ambiguous name with the files named, and keep a Lean declaration on the address
book).*
*Last altered 12 December 2026 (four tests: the 60 answers read again from the file text, the import each shared answer rests on read as text, and the ambiguous name asked in English showing the refusal that names the files; then Phase 222: the scope's two exclusions checked by name, because no sampled unique name is written in a second file any more).*

The tests read the tree's own source, so they are slower than the arithmetic
tests: the index is built once for the module and the measurement once.
The text search of the last three tests never calls the register: it reads
the files as words, so an answer that the register and the file disagree on
is found here and not by the register agreeing with itself.
"""
from __future__ import annotations

import re

import pytest

from glm_universal.reasoning import program_register as pr
from glm_universal.runtime import toolbox


@pytest.fixture(scope="module")
def register():
    return pr.index()


@pytest.fixture(scope="module")
def measured():
    return pr.measure()


def test_the_register_covers_the_source(register, measured):
    assert measured["declared"] == measured["entries"] == len(register["entries"])
    assert measured["missing_fields"] == 0
    assert measured["sample"] == [pr.SAMPLE, pr.SAMPLE]


def test_every_entry_carries_its_facts(register):
    for entry in (register["entries"][0], register["entries"][-1]):
        assert set(pr.FIELDS) <= set(entry)
        assert entry["span"][0] in register["files"]
        assert entry["span"][1] <= entry["span"][2]
        assert entry["module"].startswith("glm_universal.")
        assert pr.agree(entry)


def test_a_unique_name_is_answered_with_its_file(register, measured):
    row = [r for r in measured["queries"] if r["kind"] == "unique"][0]
    found = pr.locate(register, row["name"])
    assert found["answer"] == row["expected"]
    assert found["span"][0] == row["expected"]


def test_a_shared_name_is_resolved_through_the_import_graph(register, measured):
    row = [r for r in measured["queries"] if r["kind"] == "shared"][0]
    found = pr.locate(register, row["name"], row["module"])
    assert found["answer"] == row["expected"]
    assert row["module"] in found["evidence"]
    assert len(row["lexical"]) > 1


def test_an_ambiguous_name_is_refused_by_naming_the_files(register):
    found = pr.locate(register, "Interval")
    assert found["answer"] is None
    assert "ambiguous" in found["reason"]
    assert "reasoning/intervals.py" in found["reason"]
    assert pr.render(found).startswith("source: refused")


def test_a_register_that_disagrees_with_the_source_is_refused(register):
    altered = pr.mutations(register)[0]
    broken = {"entries": [altered], "files": register["files"],
              "modules": register["modules"]}
    found = pr.locate(broken, altered["name"])
    assert found["answer"] is None
    assert found["reason"].startswith("the register and the source disagree")


def test_the_six_marks_hold(measured):
    assert measured["failed"] == []
    assert measured["unique"]["of"] == pr.UNIQUE
    assert measured["unique"]["wrong"] == measured["shared"]["wrong"] == 0
    assert measured["shared"]["lexical_single"] == 0
    assert measured["mutations"]["refused"] == measured["mutations"]["of"] == pr.MUTATIONS


def test_the_tool_answers_and_the_phrase_reaches_it(measured):
    row = [r for r in measured["queries"] if r["kind"] == "unique"][0]
    answered = toolbox.run_tool("tool source " + row["name"])
    assert answered.ok and row["expected"] in answered.text
    census = toolbox.run_tool("tool source")
    assert census.ok and "definitions" in census.text
    assert not toolbox.run_tool("tool source span").ok
    assert toolbox.phrase_tool("which file defines Interval") == "tool source Interval"


# ---------------------------------------------------------------------------
# The independent check: the files read as text, not by the register
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def texts():
    """Every file's text, read once. No entry, import or digest is used."""
    base = pr.PACKAGE
    return {path.relative_to(base).as_posix(): path.read_text(encoding="utf-8")
            for path in pr.sources(base)}


def _named_by_a_def(text: str, name: str) -> list:
    """The lines of ``text`` that start a def or a class with ``name``."""
    pattern = re.compile(r"^([ \t]*)(?:async[ \t]+)?(?:def|class)[ \t]+"
                         + re.escape(name) + r"\b", re.MULTILINE)
    return [(number, match)
            for number, line in enumerate(text.splitlines(), 1)
            for match in [pattern.match(line)] if match]


def _written_in(texts: dict, name: str) -> list:
    """Every file whose text writes ``name`` as a def or a class."""
    return sorted(rel for rel, text in texts.items()
                  if _named_by_a_def(text, name))


def _imports_in(text: str) -> list:
    """The file's import statements, continuation lines joined by hand."""
    out, joined, depth = [], None, 0
    for line in text.splitlines():
        piece = line.strip()
        if joined is None:
            if not (piece.startswith("from ") or piece.startswith("import ")):
                continue
            joined = piece
        else:
            joined += " " + piece
        depth += joined.count("(") - joined.count(")")
        if depth <= 0 and not joined.endswith("\\"):
            out.append(joined)
            joined, depth = None, 0
    if joined:
        out.append(joined)
    return out


def _inside_a_string(text: str, wanted: int) -> bool:
    """Is line ``wanted`` inside a triple-quoted string? Read as text."""
    inside = None
    for number, line in enumerate(text.splitlines(), 1):
        rest = line
        while True:
            if inside is None:
                spots = [at for at in (rest.find('"""'), rest.find("'''"))
                         if at >= 0]
                if not spots:
                    break
                at = min(spots)
                inside = rest[at:at + 3]
                rest = rest[at + 3:]
            else:
                at = rest.find(inside)
                if at < 0:
                    break
                rest = rest[at + 3:]
                inside = None
        if number == wanted:
            return inside is not None
    return False


def test_the_answer_file_writes_the_name_at_the_claimed_line(measured, texts):
    """60 of 60: the file the register names says so in its own text."""
    checked = 0
    for row in measured["queries"]:
        assert row["answer"] is not None, row["reason"]
        wanted = row["span"][1]
        line = texts[row["answer"]].splitlines()[wanted - 1].strip()
        assert re.match(r"(async\s+)?(def|class)\s+"
                        + re.escape(row["name"]) + r"\b", line), \
            (row["name"], row["answer"], wanted, line)
        checked += 1
    assert checked == pr.UNIQUE + pr.SHARED


def test_the_text_search_finds_the_same_files(measured, texts):
    """The 30 unique names: the text search adds no file the register missed.

    Where a second file writes the name, the occurrence there is not an entry
    of the register's scope: it is indented (a definition inside a function
    body) or it sits inside a triple-quoted string (a synthesised script).
    Today no sampled name is written in a second file, so the loop asserts the
    weaker thing that still holds -- the answer is one of the files that write
    the name, and any other occurrence is not a definition -- and the two
    declared examples are checked by name in the test below.
    """
    unique = [r for r in measured["queries"] if r["kind"] == "unique"]
    assert len(unique) == pr.UNIQUE
    for row in unique:
        files = _written_in(texts, row["name"])
        assert row["answer"] in files, row["name"]
        for extra in [rel for rel in files if rel != row["answer"]]:
            for number, match in _named_by_a_def(texts[extra], row["name"]):
                if match.group(1):
                    continue
                assert _inside_a_string(texts[extra], number), \
                    (row["name"], extra, number)


def test_the_two_hidden_occurrences_are_where_the_register_says(texts):
    """A nested def, and a def inside a script string: both are left out.

    The sample moves with the tree, so the evidence for the scope's two
    exclusions is checked by name: `fit` is written twice inside function
    bodies of `reasoning/colour_induction.py`, and `top_of` is written inside a
    synthesised script held as a string constant in
    `reasoning/stepwise_script.py`. The register answers neither file with
    those words, and it is right not to.
    """
    colour = texts["reasoning/colour_induction.py"]
    fit_hits = _named_by_a_def(colour, "fit")
    assert len(fit_hits) == 2
    assert all(match.group(1) for _number, match in fit_hits)
    script = texts["reasoning/stepwise_script.py"]
    top_hits = _named_by_a_def(script, "top_of")
    assert top_hits
    assert all(_inside_a_string(script, number) for number, _match in top_hits)


def test_the_import_a_shared_answer_rests_on_is_in_the_text(measured, texts):
    """30 of 30: the calling module's file names the answering module."""
    shared = [r for r in measured["queries"] if r["kind"] == "shared"]
    assert len(shared) == pr.SHARED
    for row in shared:
        here = row["module"][len("glm_universal."):].replace(".", "/") + ".py"
        parts = row["answer"][:-3].split("/")
        named = parts[-2] if parts[-1] == "__init__" else parts[-1]
        word = re.compile(r"\b" + re.escape(named) + r"\b")
        assert any(word.search(statement) for statement in _imports_in(texts[here])), \
            (row["name"], row["module"], named)


def test_an_ambiguous_name_asked_in_english_shows_the_refusal(measured):
    """The English opening keeps the refusal, and the refusal names the files."""
    from glm_universal.runtime import router
    from glm_universal.runtime.session import GeometricSession

    asked = router.route(GeometricSession(), "which file defines Interval")
    assert not asked.answered and asked.surface == "toolbox"
    assert "reasoning/intervals.py" in asked.text
    assert "ambiguous" in asked.text
    reached = 0
    session = GeometricSession()
    for row in [r for r in measured["queries"] if r["kind"] == "unique"]:
        got = router.route(session, f"where is {row['name']} defined")
        if got.surface == "toolbox":
            assert got.answered and row["answer"] in got.text, row["name"]
            reached += 1
    assert reached > 0


def test_the_where_is_question_reaches_the_program_register():
    """T12(a): where is X written/declared goes to tool source, not one row."""
    from glm_universal.runtime import router
    from glm_universal.runtime.session import GeometricSession

    session = GeometricSession()
    written = router.route(session, "where is fit written")
    assert written.answered and written.surface == "toolbox"
    assert "reasoning/frame_operators.py" in written.text
    ambiguous = router.route(session, "where is Interval written")
    assert not ambiguous.answered and ambiguous.surface == "toolbox"
    assert "reasoning/intervals.py" in ambiguous.text
    assert "ambiguous" in ambiguous.text
    declared = router.route(session, "where is Interval declared")
    assert not declared.answered and declared.surface == "toolbox"
    assert "ambiguous" in declared.text
    lean = router.route(session, "where is GLM.NormFamily.family_tower declared?")
    assert lean.answered and lean.surface == "planner"
    assert "NormFamily.lean" in lean.text
    module = router.route(session, "which module defines fit")
    assert module.answered and module.surface == "toolbox"
    assert "reasoning/frame_operators.py" in module.text
    live = router.route(session, "where does Interval live")
    assert not live.answered and live.surface == "toolbox"
    assert "reasoning/intervals.py" in live.text
    assert "ambiguous" in live.text
    in_module = router.route(session, "in which module is rung_audit defined?")
    assert in_module.answered and in_module.surface == "toolbox"
    assert "norm_escalation" in in_module.text
