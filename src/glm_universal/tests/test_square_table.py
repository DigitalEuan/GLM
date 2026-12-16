"""An exact read of the supplied square table, and its score as a bound.

Created 11 December 2026.  The marks are those of
``studies/SQUARE_TABLE_STUDY.md`` §2, declared before the module was written.
"""

from __future__ import annotations

import pathlib
from fractions import Fraction
from functools import lru_cache

import pytest

from glm_universal.reasoning import square_table as st


@lru_cache(maxsize=1)
def _report():
    """The whole report once: it costs about twenty seconds and is read thrice."""
    return st.square_report()


class TestReadingTheTable:
    def test_the_table_reads_a_thousand_rows(self):
        rows = st.read_table()
        assert len(rows) == 1000
        assert sorted(rows) == list(range(1, 1001))
        assert rows[1].n == 1
        assert rows[1].side == Fraction(1)
        assert rows[1000].source == "grid"

    def test_every_number_is_exact(self):
        rows = st.read_table()
        for row in rows.values():
            assert isinstance(row.side, Fraction)
            for x, y, angle in row.squares:
                assert isinstance(x, Fraction)
                assert isinstance(y, Fraction)
                assert isinstance(angle, Fraction)
                assert not isinstance(x, float)

    def test_the_decimal_text_is_kept_whole(self):
        rows = st.read_table()
        #  A 39-place side is read as its own decimal, not as a binary float.
        assert rows[2].side == Fraction(2000000001, 1000000000)

    def test_the_submission_groups_into_puzzles(self):
        submission = st.read_submission()
        assert submission["rows"] == 500500
        puzzles = submission["puzzles"]
        assert len(puzzles) == 1000
        assert all(len(group) == n for n, group in puzzles.items())


class TestTheGrid:
    def test_the_grid_side_is_the_ceiling_of_the_root(self):
        assert st.grid_side(1) == 1
        assert st.grid_side(2) == 2
        assert st.grid_side(4) == 2
        assert st.grid_side(961) == 31
        assert st.grid_side(1000) == 32

    def test_the_boundary_is_decided_exactly(self):
        #  n = 2: the grid side is 2, so a side below 2 beats it and 2 does not.
        assert st.beats_grid(2, Fraction(3, 2)) is True
        assert st.beats_grid(2, Fraction(2)) is False
        #  n = 4: a side of exactly 2 equals the grid, so it does not beat it.
        assert st.beats_grid(4, Fraction(2)) is False
        assert st.beats_grid(4, Fraction(1999999999, 1000000000)) is True

    def test_the_area_bound_is_never_beaten(self):
        #  L**2 < n would be a packing below the area bound; the table has none.
        rows = st.read_table()
        assert not any(row.side * row.side < n for n, row in rows.items())


class TestTheFit:
    def test_two_squares_that_fit(self):
        squares = [(Fraction(1, 2), Fraction(1, 2), Fraction(0)),
                   (Fraction(3, 2), Fraction(1, 2), Fraction(0))]
        outcome = st.verify_row(2, Fraction(2), squares)
        assert outcome["ok"] is True
        assert outcome["overlaps"] == 0
        assert outcome["outside"] == 0
        assert outcome["pairs"] == 1

    def test_two_squares_that_overlap(self):
        squares = [(Fraction(1, 2), Fraction(1, 2), Fraction(0)),
                   (Fraction(4, 5), Fraction(1, 2), Fraction(0))]
        outcome = st.verify_row(2, Fraction(2), squares)
        assert outcome["ok"] is False
        assert outcome["overlaps"] == 1

    def test_a_square_outside_the_box(self):
        squares = [(Fraction(1, 2), Fraction(1, 2), Fraction(0))]
        outcome = st.verify_row(1, Fraction(1, 2), squares)
        assert outcome["ok"] is False
        assert outcome["outside"] == 1

    def test_the_clearance_is_the_items_own(self):
        #  The item stores each state 1e-9 past its side, exactly.
        squares = [(Fraction(500000001, 1000000000),
                    Fraction(500000001, 1000000000), Fraction(0))]
        outcome = st.verify_row(1, Fraction(1), squares)
        assert outcome["outside"] == 0
        assert outcome["within_clearance"] == 1
        assert outcome["worst_excess"] == Fraction(1, 10 ** 9)

    def test_a_rotated_square_is_refused_by_name(self):
        squares = [(Fraction(1, 2), Fraction(1, 2), Fraction(1, 4))]
        outcome = st.verify_row(1, Fraction(2), squares)
        assert outcome["refused"] == "rotated-square"
        assert outcome["ok"] is False

    def test_a_row_of_the_wrong_length_is_refused(self):
        with pytest.raises(st.SquareRefusal):
            st.verify_row(3, Fraction(2),
                          [(Fraction(1, 2), Fraction(1, 2), Fraction(0))])


class TestTheScore:
    def test_a_perfect_square_row_is_exact(self):
        rows = {1: st.Row(1, Fraction(1), (), "test")}
        interval = st.score_interval(16, rows)
        assert interval["low"] == 0
        assert interval["high"] == 0
        assert interval["bound"] == 0
        assert interval["exact_rows"] == 1

    def test_the_interval_holds_the_score_in_both_brackets(self):
        interval = st.score_interval(32)
        assert interval["low"] <= interval["high"]
        assert interval["bound"] > 0
        assert interval["low_text"].startswith("22.208484")
        assert interval["exact_rows"] == 31

    def test_a_deeper_interval_nests_inside_a_shallower_one(self):
        shallow = st.score_interval(32)
        deep = st.score_interval(64)
        assert shallow["low"] <= deep["low"] <= deep["high"] <= shallow["high"]

    def test_the_authoritative_score_sits_inside_the_interval(self):
        interval = st.score_interval(128)
        authoritative = Fraction(
            "22.2084843954324771046923660249729295109987")
        assert interval["low"] <= authoritative <= interval["high"]

    def test_a_negative_depth_is_refused(self):
        with pytest.raises(ValueError):
            st.score_interval(-1)


class TestTheReport:
    def test_all_five_marks_hold_and_the_stale_metadata_is_noted(self):
        report = _report()
        by_mark = {m["mark"]: m for m in report["marks"]}
        assert report["of"] == 5
        assert by_mark["S1"]["holds"] is True
        assert by_mark["S2"]["holds"] is True
        assert by_mark["S3"]["holds"] is True
        assert by_mark["S4"]["holds"] is True
        assert by_mark["S5"]["holds"] is True
        #  S3 checks the exact rational interval of the supplied rows; the
        #  metadata score_true is stale and is noted separately.
        s3 = by_mark["S3"]["measured"]
        assert s3["contains"] is False
        assert s3["metadata_stale"] is True
        assert s3["deeper_nested"] is True
        assert s3["low"].startswith("22.208484395")
        assert s3["score_true"].startswith("22.217428576")
        assert report["held"] == 5

    def test_the_counts_are_the_tables_own(self):
        report = _report()
        by_mark = {m["mark"]: m for m in report["marks"]}
        assert by_mark["S2"]["measured"]["verified"] == 445
        assert by_mark["S2"]["measured"]["refused_rotated"] == 555
        assert by_mark["S4"]["measured"]["beating_grid"] == 555
        assert by_mark["S4"]["measured"]["below_area_bound"] == 0

    def test_no_float_site_in_the_module(self):
        sites = st.module_float_sites(pathlib.Path(st.__file__))
        assert sites == {}
