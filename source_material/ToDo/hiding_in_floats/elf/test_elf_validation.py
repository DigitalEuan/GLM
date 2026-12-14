#!/usr/bin/env python3
import json
import csv
import tempfile
import unittest
from pathlib import Path

from elf_validation import Puzzle, load_puzzles, load_submission, summarize, validate_program, validate_submission

ROOT = Path(__file__).resolve().parent


class ValidationTests(unittest.TestCase):
    def test_valid_program(self):
        puzzle = Puzzle("p", (2, 3), (5,), 10, 4)
        result = validate_program(puzzle, [["+", 0, 1, 2]])
        self.assertTrue(result.valid)
        self.assertEqual(result.instructions, 1)

    def test_invalid_nonexact_division(self):
        puzzle = Puzzle("p", (5, 2), (3,), 10, 4)
        result = validate_program(puzzle, [["/", 0, 1, 2]])
        self.assertFalse(result.valid)
        self.assertEqual(result.error, "nonexact_division@0")

    def test_invalid_uninitialized_read(self):
        puzzle = Puzzle("p", (2,), (4,), 10, 4)
        result = validate_program(puzzle, [["+", 0, 1, 2]])
        self.assertFalse(result.valid)
        self.assertEqual(result.error, "uninitialized_read@0")

    def test_id_and_schema_loading(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text(
                "id,starting_values,targets,value_limit,registers\n"
                'p,"[2,3]","[5]",10,4\n', encoding="utf-8"
            )
            self.assertEqual(load_puzzles(path)["p"].seeds, (2, 3))
            submission = Path(directory) / "submission.csv"
            with submission.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(["ID", "program"])
                writer.writerow(["p", json.dumps([["+", 0, 1, 2]])])
            self.assertEqual(load_submission(submission)["p"][0][0], "+")

    def test_checked_in_submission(self):
        puzzles = load_puzzles(ROOT / "puzzles.csv")
        programs = load_submission(ROOT / "submission.csv")
        summary = summarize(validate_submission(puzzles, programs))
        self.assertEqual(summary["puzzles"], 1000)
        self.assertEqual(summary["valid"], 1000)
        self.assertEqual(summary["invalid"], 0)
        self.assertEqual(summary["instruction_total"], 180961)


if __name__ == "__main__":
    unittest.main()
