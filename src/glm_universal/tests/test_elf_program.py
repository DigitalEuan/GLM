"""An exact interpreter for the supplied elf calculator programs.

Created 11 December 2026.  The marks are those of
``studies/ELF_PROGRAM_STUDY.md`` §2, declared before the module was written.

Last altered 15 December 2026: the supplied ``submission.csv`` changed in
``a0d5c059``, so its total is re-measured at 180,961, not 185,797.
"""

from __future__ import annotations

import pytest

from glm_universal.reasoning import elf_program as ep


SMALL = ep.Puzzle(id="small", starting_values=(2, 3), targets=(5, 6),
                  value_limit=100, registers=48)


class TestTheInterpreter:
    def test_a_program_that_reaches_every_target_is_valid(self):
        verdict = ep.check_program(SMALL, (("+", 0, 1, 2), ("*", 0, 1, 3)))
        assert verdict["ok"] is True
        assert verdict["instructions"] == 2
        assert verdict["cause"] == ""

    def test_the_values_are_the_steps_own_numbers(self):
        answer = ep.run_program(SMALL, (("+", 0, 1, 2), ("*", 0, 1, 3)))
        assert answer["values"] == (5, 6)
        assert answer["targets_hit"] == 2
        assert answer["registers"][:4] == (2, 3, 5, 6)

    def test_a_seed_that_is_a_target_is_reached_before_the_program(self):
        puzzle = ep.Puzzle(id="seed", starting_values=(4, 2), targets=(4, 8),
                           value_limit=100, registers=48)
        verdict = ep.check_program(puzzle, (("*", 0, 1, 2),))
        assert verdict["ok"] is True

    def test_an_exact_division_is_valid(self):
        puzzle = ep.Puzzle(id="div", starting_values=(6, 3), targets=(2,),
                           value_limit=100, registers=48)
        assert ep.check_program(puzzle, (("/", 0, 1, 2),))["ok"] is True

    def test_a_division_that_is_not_exact_is_refused_by_name(self):
        puzzle = ep.Puzzle(id="div", starting_values=(7, 2), targets=(3,),
                           value_limit=100, registers=48)
        verdict = ep.check_program(puzzle, (("/", 0, 1, 2),))
        assert verdict["ok"] is False
        assert verdict["cause"] == "not_exact"

    def test_a_division_by_zero_is_refused_by_name(self):
        puzzle = ep.Puzzle(id="zero", starting_values=(7, 0), targets=(1,),
                           value_limit=100, registers=48)
        verdict = ep.check_program(puzzle, (("/", 0, 1, 2),))
        assert verdict["cause"] == "divide_by_zero"

    def test_a_value_outside_the_limit_is_refused_by_name(self):
        puzzle = ep.Puzzle(id="limit", starting_values=(9, 9), targets=(81,),
                           value_limit=50, registers=48)
        verdict = ep.check_program(puzzle, (("*", 0, 1, 2),))
        assert verdict["cause"] == "value_limit"
        assert "50" in verdict["detail"]

    def test_a_target_that_is_not_reached_is_refused_and_named(self):
        verdict = ep.check_program(SMALL, (("+", 0, 1, 2),))
        assert verdict["cause"] == "missing_targets"
        assert "6" in verdict["detail"]

    def test_a_subtraction_that_is_not_above_zero_is_refused(self):
        puzzle = ep.Puzzle(id="sub", starting_values=(2, 3), targets=(5,),
                           value_limit=100, registers=48)
        verdict = ep.check_program(puzzle, (("-", 0, 1, 2),))
        assert verdict["cause"] == "sub_not_positive"

    def test_a_program_past_the_cap_is_refused_before_it_runs(self):
        verdict = ep.check_program(SMALL, (("+", 0, 1, 2), ("+", 0, 1, 3)), cap=1)
        assert verdict["cause"] == "instruction_cap"
        assert "1" in verdict["detail"]

    def test_a_register_outside_the_puzzle_is_refused(self):
        narrow = ep.Puzzle(id="narrow", starting_values=(2, 3), targets=(5,),
                           value_limit=100, registers=4)
        verdict = ep.check_program(narrow, (("+", 0, 1, 9),))
        assert verdict["cause"] == "register_out_of_range"

    def test_an_unknown_op_is_refused_at_read(self):
        with pytest.raises(ep.ProgramRefusal) as error:
            ep.read_program('[["%", 0, 1, 2]]')
        assert error.value.cause == "unknown_op"


class TestTheSuppliedPrograms:
    def test_both_files_are_one_thousand_valid_programs(self):
        report = ep.elf_report()
        for name in (ep.DECLARED_FILE, ep.SECOND_FILE):
            figures = report["files"][name]
            assert figures["rows"] == 1000
            assert figures["decided"] == 1000
            assert figures["valid"] == 1000
            assert figures["refusals"] == {}

    def test_the_declared_file_matches_the_item_own_total(self):
        figures = ep.elf_report()["files"][ep.DECLARED_FILE]
        assert figures["total_instructions"] == 196_967

    def test_the_second_file_is_shorter_and_the_report_does_not_name_it(self):
        #  The supplied file changed in a0d5c059 on 11 December 2026, after
        #  the study's first measurement; 180,961 is the current file's total.
        figures = ep.elf_report()["files"][ep.SECOND_FILE]
        assert figures["total_instructions"] == 180_961
        assert figures["total_instructions"] < 196_967

    def test_the_longest_program_is_inside_the_cap(self):
        programs = ep.load_programs()
        assert max(len(program) for program in programs.values()) <= ep.INSTRUCTION_CAP

    def test_no_supplied_program_uses_more_than_its_registers(self):
        puzzles = ep.load_puzzles()
        for puzzle_id, program in ep.load_programs().items():
            used = max(int(step[3]) for step in program) + 1
            assert used <= puzzles[puzzle_id].registers


class TestTheMarks:
    def test_all_five_marks_hold(self):
        report = ep.elf_report()
        failed = [mark["mark"] for mark in report["marks"] if not mark["holds"]]
        assert failed == []
        assert report["held"] == report["of"] == 5

    def test_the_module_holds_no_float(self):
        sites = ep.elf_report()["marks"][4]
        assert sites["mark"] == "E5"
        assert sites["sites"] == {}

    def test_the_report_takes_under_two_seconds(self):
        figures = ep.elf_report()["files"]
        assert sum(f["milliseconds"] for f in figures.values()) < 2000
