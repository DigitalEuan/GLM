"""The item's 24-bit class map, held where it stands (§7 of CENT_WHEELS).

The folder ``docs/`` of the supplied ``cent_compiler_v12`` package carries
``LEECH_ISOMORPHISM.md``: a lattice vector's coordinates in a row-HNF basis,
reduced mod 2, compose by XOR.  ``reasoning/leech_class_map`` audits that
statement on the machine's own ``LEECH_BASIS`` and on the F2 quadratic form the
note says it does not transplant.  Created 13 December 2026 (Phase 259).
"""

import argparse
from pathlib import Path

import pytest

from glm_universal.reasoning import leech_class_map as lc
from glm_universal.substrate import leech2
from glm_universal import tools

LIBRARY = Path("source_material/ToDo/leechlean/data")
CODEBOOK = LIBRARY / "codebook.json"
ARCHIVE = LIBRARY / "library_core.npz"


def test_the_basis_rows_are_the_24_unit_words():
    """X1: phi of basis row i is the i-th unit word, and the rank is 24."""
    got = lc.check()
    assert got["rank"] == 24
    assert [lc.class_bits(row) for row in leech2.LEECH_BASIS] == \
           [1 << i for i in range(24)]


def test_composition_is_xor():
    """X2: phi(x+y) = phi(x) XOR phi(y) on 576 pairs, shifted by 2 Lambda."""
    got = lc.check()
    assert got["composed"] == 576 and got["composition_misses"] == 0
    assert got["shifted"] == 576 and got["shift_misses"] == 0
    a, b = lc.class_bits(leech2.LEECH_BASIS[3]), lc.class_bits(leech2.LEECH_BASIS[7])
    assert lc.combine(a, b) == 1 << 3 ^ 1 << 7


def test_the_kernel_is_exactly_twice_the_lattice():
    """X3: 2x has class 0 for every basis row; every word has a representative."""
    got = lc.check()
    assert got["doubles_zero"] == 24
    assert got["represented"] == 125
    assert got["representative_misses"] == 0
    assert lc.in_kernel(lc.doubled(leech2.LEECH_BASIS[0]))
    assert not lc.in_kernel(leech2.LEECH_BASIS[0])


def test_the_quadratic_form_composes_the_way_the_tree_says():
    """X4: q(a XOR b) = q(a) + q(b) + B(a, b) on 576 class pairs."""
    got = lc.check()
    assert got["quadratic"] == 576 and got["quadratic_misses"] == 0


def test_the_item_corpus_figures_reproduce_from_the_studys_library():
    """The four figures, computed again here from the study's own archive.

    This is the test the earlier round lacked: it does not compare the module's
    recorded numbers with themselves.  If NumPy is absent the test skips with
    the reason; when it runs, a single wrong count fails it.
    """
    got = lc.audit_library(str(CODEBOOK), str(ARCHIVE))
    if not got["available"]:
        pytest.skip(str(got["reason"]))
    assert got["edges"] == 80_375
    assert got["moves"] == 80_361
    assert got["class_words"] == 63_257
    assert got["rank"] == 24
    assert got["zero_class"] == 1
    assert got["matches"] is True


def test_an_absent_library_is_a_named_refusal_not_a_guess():
    """A missing archive returns the reason, never a figure."""
    got = lc.audit_library("/no/such/codebook.json", "/no/such/library.npz")
    assert got["available"] is False
    assert "library" in got["reason"]


def test_the_recorded_figures_and_the_exported_corpus_flag():
    """The constants the study §7 quotes, and the artifact that stays unread."""
    got = lc.check()
    assert got["item_moves"] == lc.ITEM_MOVES == 80_361
    assert got["item_classes"] == lc.ITEM_CLASSES == 63_257
    assert got["item_rank"] == lc.ITEM_RANK == 24
    assert got["item_zero_class"] == lc.ITEM_ZERO_CLASS == 1
    assert lc.ITEM_ZERO_OCCURRENCES == 15
    assert got["corpus_run"] is False
    assert lc.word_count() == 1 << 24 == leech2.N_CLASSES


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools leech-class` reads the marks and exits 0."""
    assert tools._leech_class(argparse.Namespace(json=False)) == 0
