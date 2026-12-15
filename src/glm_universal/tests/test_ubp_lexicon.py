"""Tests for the fold of the two UBP tables (``ubp_system_kb`` and ``ubp_lang_kb_combined_v4``)."""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.reasoning import ubp_lexicon as ubp


class TheTwoTablesTest(unittest.TestCase):
    def test_the_system_table_holds_752_entries_and_751_ids(self) -> None:
        table = ubp.load(ubp.SYSTEM)
        self.assertEqual(len(table), 752)
        self.assertEqual(len(set(table.ids())), 751)

    def test_the_combined_table_holds_1086_entries_and_1041_ids(self) -> None:
        table = ubp.load(ubp.COMBINED)
        self.assertEqual(len(table), 1086)
        self.assertEqual(len(set(table.ids())), 1041)

    def test_the_system_table_repeats_one_id(self) -> None:
        table = ubp.load(ubp.SYSTEM)
        repeated = tuple(name for name, rows in table.by_id().items() if len(rows) > 1)
        self.assertEqual(repeated, ("LAW_BOND_TAXONOMY_001",))


class TheFoldTest(unittest.TestCase):
    def setUp(self) -> None:
        self.table = ubp.fold()

    def test_the_fold_holds_1838_entries(self) -> None:
        self.assertEqual(len(self.table), 1838)

    def test_the_two_tables_share_no_address(self) -> None:
        system = ubp.load(ubp.SYSTEM)
        combined = ubp.load(ubp.COMBINED)
        self.assertEqual(set(system.by_address()) & set(combined.by_address()), set())

    def test_the_fold_keeps_every_entry_from_both(self) -> None:
        system = ubp.load(ubp.SYSTEM)
        combined = ubp.load(ubp.COMBINED)
        self.assertEqual(len(self.table.entries), len(system.entries) + len(combined.entries))
        self.assertEqual(set(self.table.by_address()),
                         set(system.by_address()) | set(combined.by_address()))

    def test_the_fold_keeps_the_duplicate_ids_rather_than_choosing(self) -> None:
        counts = ubp.census(self.table)
        self.assertEqual(int(counts["ids appearing more than once"]), 45)
        self.assertIn("LAW_BOND_TAXONOMY_001", str(counts["duplicated ids"]))

    def test_the_fold_has_exactly_one_entry_without_a_24_bit_vector(self) -> None:
        """Pinned: `LAW_GRAVITY_RESONANCE_001` carries an empty vector, not 24 bits."""
        problems = ubp.check(self.table)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("LAW_GRAVITY_RESONANCE_001", problems[0])
        counts = ubp.census(self.table)
        self.assertEqual(int(counts["entries without a 24-bit vector"]), 1)
        self.assertEqual(str(counts["those entries"]), "LAW_GRAVITY_RESONANCE_001")


class TheStudyFigureTest(unittest.TestCase):
    def setUp(self) -> None:
        self.table = ubp.fold()

    def test_the_declared_figure_cannot_discriminate(self) -> None:
        """Pinned: no grade is a share of 24, so both counts are 0."""
        figures = ubp.measure(self.table)
        self.assertEqual(int(figures["entries with a 24-bit vector"]), 1837)
        self.assertEqual(int(figures["entries left out"]), 1)
        self.assertEqual(int(figures["grade equals popcount/24"]), 0)
        self.assertEqual(int(figures["the same count, shuffled"]), 0)

    def test_the_grade_is_a_function_of_the_popcount(self) -> None:
        """14 of the 17 popcounts carry exactly one grade; the other 3 differ in last digits."""
        by_bits = {}
        for entry in self.table.entries:
            if len(entry.vector) == 24:
                by_bits.setdefault(entry.popcount, set()).add(entry.grade)
        self.assertEqual(len(by_bits), 17)
        self.assertEqual(sum(1 for grades in by_bits.values() if len(grades) == 1), 14)

    def test_the_grade_falls_as_the_bits_rise(self) -> None:
        by_bits = {}
        for entry in self.table.entries:
            if len(entry.vector) == 24:
                by_bits.setdefault(entry.popcount, []).append(entry.grade)
        low = max(by_bits[0])
        high = min(by_bits[24])
        self.assertEqual(low, Fraction(1))
        self.assertLess(high, low)

    def test_the_real_tau_is_pinned(self) -> None:
        figures = ubp.rank_agreement(self.table)
        self.assertEqual(figures["tau"], Fraction(-708800, 843183))
        self.assertEqual(int(figures["concordant"]), 0)
        self.assertEqual(int(figures["discordant"]), 1417600)
        self.assertEqual(int(figures["ties"]), 268766)

    def test_the_control_is_far_apart_and_weak(self) -> None:
        figures = ubp.rank_agreement(self.table)
        self.assertEqual(figures["far-apart tau"], Fraction(70124, 281061))
        self.assertGreater(int(figures["far-apart concordant"]), 0)
        self.assertLess(figures["tau"], figures["far-apart tau"])

    def test_the_rank_agreement_counts_pairs_on_a_small_table(self) -> None:
        def entry(name: str, grade: Fraction, bits: int) -> ubp.Entry:
            vector = tuple(1 if i < bits else 0 for i in range(24))
            return ubp.Entry(name, name, "", (), vector, grade, Fraction(1), ())

        rising = ubp.Table((entry("a", Fraction(1, 3), 8),
                            entry("b", Fraction(2, 3), 12)), ("test",))
        figures = ubp.rank_agreement(rising)
        self.assertEqual(int(figures["concordant"]), 1)
        self.assertEqual(int(figures["discordant"]), 0)
        self.assertEqual(figures["tau"], Fraction(1))

        falling = ubp.Table((entry("a", Fraction(2, 3), 8),
                             entry("b", Fraction(1, 3), 12)), ("test",))
        self.assertEqual(ubp.rank_agreement(falling)["tau"], Fraction(-1))


class TheFieldsTest(unittest.TestCase):
    def test_the_grade_is_an_exact_rational_in_the_unit_interval(self) -> None:
        for entry in ubp.load(ubp.SYSTEM).entries[:50]:
            self.assertIsInstance(entry.grade, Fraction)
            self.assertTrue(Fraction(0) <= entry.grade <= Fraction(1), entry.id)

    def test_the_float_copy_of_the_grade_is_not_read(self) -> None:
        """The item carries the grade twice; the module keeps the exact one."""
        self.assertNotIn("nrci_val", ubp.Entry.__dataclass_fields__)

    def test_the_vector_is_24_bits_and_the_tiling_24_rows(self) -> None:
        entry = ubp.load(ubp.SYSTEM).entries[0]
        self.assertEqual(len(entry.vector), 24)
        self.assertEqual(len(entry.tensor), 24)
        self.assertEqual(entry.popcount, sum(entry.vector))

    def test_the_report_names_the_counts_and_the_one_problem(self) -> None:
        text = ubp.report(ubp.fold())
        self.assertIn("1838", text)
        self.assertIn("problems:", text)
        self.assertIn("LAW_GRAVITY_RESONANCE_001", text)


class TheMarksTest(unittest.TestCase):
    """The four marks `tool ubp-lexicon` prints before the table."""

    def test_the_declared_equality_count_is_the_one_that_misses(self) -> None:
        got = {name: held for name, _statement, held in ubp.marks()}
        self.assertEqual(got, {"U1": True, "U2": True, "U3": False, "U4": True})
        self.assertEqual(ubp.marks_report()["missed"], ["U3"])

    def test_the_declared_fold_is_the_count_the_study_gives(self) -> None:
        self.assertEqual(ubp.DECLARED_FOLD, 1838)
        self.assertEqual(len(ubp.fold()), ubp.DECLARED_FOLD)

    def test_every_mark_carries_its_declared_statement(self) -> None:
        declared = dict(ubp.MARKS)
        self.assertEqual(list(declared), ["U1", "U2", "U3", "U4"])
        for name, statement, held in ubp.marks():
            self.assertEqual(statement, declared[name])
            self.assertIsInstance(held, bool)


if __name__ == "__main__":
    unittest.main()
