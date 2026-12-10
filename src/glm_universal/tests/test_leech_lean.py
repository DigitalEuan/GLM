"""Tests for the ``leechlean`` item's six Lean files, as they stand in the tree.

The item's own Python engine is not imported here.  This test reads the Lean
files and checks what can be checked **without a Lean toolchain**: that the six
files are present, that each is imported by ``AxiomAuditAll.lean``, that every
import inside them names a module that exists, that the codec's literal holds
4096 distinct 24-bit codewords closed under XOR with its twelve basis rows, and
that no file carries a ``sorry``, an ``admit``, a ``native_decide`` or an
``axiom`` outside a comment.

Nothing here is a build.  The owner's ``scripts/rebuild_lean.sh`` is the build;
this file says only that the files are imported and statically checked.

*Created 9 December 2026.*
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

LEAN = Path(__file__).resolve().parents[2] / "lean"
CHECKS = LEAN / "RequestProject" / "GLM" / "IntakeChecks"
AUDIT = LEAN / "RequestProject" / "GLM" / "AxiomAuditAll.lean"

#: The item's six files, by module name.
FILES = ("Derivability", "LeechLeanCodec", "LeechLeanGolay", "NextTerm",
         "RuleThirtyBits", "SporadicOrderCheck")

#: The extended Golay code: 2^12 words, minimum distance 8, length 24.
WORDS = 4096
LENGTH = 24
MIN_DISTANCE = 8


def _text(name: str) -> str:
    return (CHECKS / f"{name}.lean").read_text(encoding="utf-8")


def _without_comments(text: str) -> str:
    """The file with its block comments and its line comments removed.

    A docstring that says "no `sorry`" is not a sorry, so the scan reads code
    only.  A ``--`` inside a string would be cut too; no file here has one.
    """
    text = re.sub(r"/-.*?-/", "", text, flags=re.S)
    return "\n".join(line.split("--")[0] for line in text.splitlines())


def _imports(text: str) -> tuple:
    return tuple(re.findall(r"^import\s+(RequestProject[\w.]*)", text, re.M))


def _codewords() -> tuple:
    match = re.search(r"def golayWords : List Nat := \[(.*?)\]", _text("LeechLeanCodec"), re.S)
    assert match is not None, "the codec no longer declares golayWords as a literal"
    return tuple(int(x) for x in match.group(1).replace("\n", " ").split(",") if x.strip())


class TheFilesTest(unittest.TestCase):
    def test_the_six_files_are_in_the_tree(self) -> None:
        for name in FILES:
            self.assertTrue((CHECKS / f"{name}.lean").is_file(), name)

    def test_every_file_is_imported_by_the_audit(self) -> None:
        audit = AUDIT.read_text(encoding="utf-8")
        for name in FILES:
            self.assertIn(f"import RequestProject.GLM.IntakeChecks.{name}", audit, name)

    def test_every_import_names_a_module_that_exists(self) -> None:
        for name in FILES:
            for module in _imports(_text(name)):
                path = LEAN / (module.replace(".", "/") + ".lean")
                self.assertTrue(path.is_file(), f"{name} imports {module}, which is not a file")

    def test_the_codec_imports_the_golay_file_by_its_own_name(self) -> None:
        """The item shipped `LechLeanGolay`; the file is `LeechLeanGolay`."""
        imports = _imports(_text("LeechLeanCodec"))
        self.assertIn("RequestProject.GLM.IntakeChecks.LeechLeanGolay", imports)
        self.assertNotIn("RequestProject.GLM.IntakeChecks.LechLeanGolay", imports)


class TheCodeTest(unittest.TestCase):
    def test_the_literal_holds_4096_distinct_24_bit_words(self) -> None:
        words = _codewords()
        self.assertEqual(len(words), WORDS)
        self.assertEqual(len(set(words)), WORDS)
        self.assertTrue(all(0 <= w < 2 ** LENGTH for w in words))

    def test_every_word_is_zero_or_at_least_eight_ones(self) -> None:
        for word in _codewords():
            weight = bin(word).count("1")
            self.assertTrue(weight == 0 or weight >= MIN_DISTANCE, (word, weight))

    def test_the_code_is_closed_under_xor_with_its_basis_rows(self) -> None:
        """The generator is `[I12 | B]`: twelve rows, each with one low bit set."""
        words = set(_codewords())
        basis = tuple(w for w in words if bin(w & 0xFFF).count("1") == 1)
        self.assertEqual(len(basis), 12, "the twelve generator rows carry one low bit each")
        for word in words:
            for row in basis:
                self.assertIn(word ^ row, words, (word, row))


class TheHoleScanTest(unittest.TestCase):
    def test_no_file_carries_a_hole_outside_a_comment(self) -> None:
        banned = re.compile(r"\b(sorry|admit|axiom)\b|native_decide")
        for name in FILES:
            code = _without_comments(_text(name))
            found = banned.search(code)
            self.assertIsNone(found, f"{name} carries {found.group(0) if found else ''}")


if __name__ == "__main__":
    unittest.main()
