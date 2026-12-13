"""The item's 24-bit class map, held where it stands (§7 of CENT_WHEELS).

The folder ``docs/`` of the supplied ``cent_compiler_v12`` package carries
``LEECH_ISOMORPHISM.md``: a lattice vector's coordinates in a row-HNF basis,
reduced mod 2, compose by XOR.  ``reasoning/leech_class_map`` audits that
statement on the machine's own ``LEECH_BASIS`` and on the F2 quadratic form the
note says it does not transplant.  Created 13 December 2026 (Phase 259).
"""

import argparse

from glm_universal.reasoning import leech_class_map as lc
from glm_universal.substrate import leech2
from glm_universal import tools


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


def test_the_item_corpus_figures_are_the_ones_reproduced_in_phase_260():
    """The four figures, and the artifact that stays unread.

    Phase 260 reproduced 80,361 moves and 63,257 class words from the study's
    own library on this basis; the item's *exported* corpus (a 19.9 MB derived
    artifact) is in neither repository, so ``corpus_run`` stays false.
    """
    got = lc.check()
    assert got["item_moves"] == 80_361 == lc.ITEM_MOVES
    assert got["item_classes"] == 63_257 == lc.ITEM_CLASSES
    assert got["item_rank"] == 24 == lc.ITEM_RANK
    assert got["item_zero_class"] == 1 == lc.ITEM_ZERO_CLASS
    assert lc.ITEM_EDGES == 80_375 and lc.ITEM_ZERO_OCCURRENCES == 15
    assert got["corpus_run"] is False
    assert lc.word_count() == 1 << 24 == leech2.N_CLASSES


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools leech-class` reads the marks and exits 0."""
    assert tools._leech_class(argparse.Namespace(json=False)) == 0
