"""Repository-local validation helpers for Santa 2026 elf programs.

The module intentionally has no external project dependencies. It validates the
program format and execution semantics directly from a puzzles CSV and a
submission CSV, and can emit machine-readable reports for reproducibility.
"""
from __future__ import annotations

import csv
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

OPS = frozenset({"+", "-", "*", "/"})


@dataclass(frozen=True)
class Puzzle:
    id: str
    seeds: tuple[int, ...]
    targets: tuple[int, ...]
    value_limit: int
    registers: int = 48


@dataclass(frozen=True)
class ValidationResult:
    id: str
    valid: bool
    instructions: int | None
    error: str | None
    missing_targets: tuple[int, ...] = ()

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


def _json_field(row: Mapping[str, str], name: str, path: Path) -> Any:
    try:
        return json.loads(row[name])
    except KeyError as exc:
        raise ValueError(f"{path}: missing column {name!r}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: invalid JSON in column {name!r}") from exc


def load_puzzles(path: str | Path) -> dict[str, Puzzle]:
    path = Path(path)
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    required = {"id", "starting_values", "targets", "value_limit"}
    if not rows:
        raise ValueError(f"{path}: no puzzle rows found")
    missing = required - set(rows[0])
    if missing:
        raise ValueError(f"{path}: missing columns {sorted(missing)}")
    puzzles: dict[str, Puzzle] = {}
    for row in rows:
        pid = row["id"]
        if pid in puzzles:
            raise ValueError(f"{path}: duplicate puzzle id {pid}")
        seeds = tuple(_json_field(row, "starting_values", path))
        targets = tuple(_json_field(row, "targets", path))
        try:
            limit = int(row["value_limit"])
            registers = int(row.get("registers") or 48)
        except ValueError as exc:
            raise ValueError(f"{path}: non-integer limit/register count for {pid}") from exc
        puzzles[pid] = Puzzle(pid, seeds, targets, limit, registers)
    return puzzles


def load_submission(path: str | Path) -> dict[str, list[list[Any]]]:
    path = Path(path)
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"{path}: no submission rows found")
    fields = set(rows[0])
    id_column = "id" if "id" in fields else "ID" if "ID" in fields else None
    if id_column is None or "program" not in fields:
        raise ValueError(f"{path}: expected id/program or ID/program columns")
    programs: dict[str, list[list[Any]]] = {}
    for row in rows:
        pid = row[id_column]
        if pid in programs:
            raise ValueError(f"{path}: duplicate submission id {pid}")
        try:
            program = json.loads(row["program"])
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}: invalid program JSON for {pid}") from exc
        if not isinstance(program, list):
            raise ValueError(f"{path}: program for {pid} is not a list")
        programs[pid] = program
    return programs


def validate_program(puzzle: Puzzle, program: Sequence[Sequence[Any]]) -> ValidationResult:
    registers: list[int | None] = [None] * puzzle.registers
    targets = set(puzzle.targets)
    hit = set(puzzle.seeds) & targets
    if len(puzzle.seeds) > puzzle.registers:
        return ValidationResult(puzzle.id, False, None, "too_many_seeds")
    for index, seed in enumerate(puzzle.seeds):
        if not isinstance(seed, int) or isinstance(seed, bool):
            return ValidationResult(puzzle.id, False, None, f"bad_seed@{index}")
        if not 1 <= seed <= puzzle.value_limit:
            return ValidationResult(puzzle.id, False, None, f"seed_out_of_range@{index}")
        registers[index] = seed

    for step, instruction in enumerate(program):
        if not isinstance(instruction, (list, tuple)) or len(instruction) != 4:
            return ValidationResult(puzzle.id, False, None, f"bad_instruction_shape@{step}")
        op, src_a, src_b, dst = instruction
        if op not in OPS:
            return ValidationResult(puzzle.id, False, None, f"bad_op@{step}")
        if not all(isinstance(x, int) and not isinstance(x, bool) for x in (src_a, src_b, dst)):
            return ValidationResult(puzzle.id, False, None, f"bad_register_type@{step}")
        if not all(0 <= x < puzzle.registers for x in (src_a, src_b, dst)):
            return ValidationResult(puzzle.id, False, None, f"register_out_of_range@{step}")
        x, y = registers[src_a], registers[src_b]
        if x is None or y is None:
            return ValidationResult(puzzle.id, False, None, f"uninitialized_read@{step}")
        if op == "+":
            value = x + y
        elif op == "-":
            if x <= y:
                return ValidationResult(puzzle.id, False, None, f"nonpositive_subtraction@{step}")
            value = x - y
        elif op == "*":
            value = x * y
        else:
            if y == 0 or x % y:
                return ValidationResult(puzzle.id, False, None, f"nonexact_division@{step}")
            value = x // y
        if not 1 <= value <= puzzle.value_limit:
            return ValidationResult(puzzle.id, False, None, f"value_out_of_range@{step}")
        registers[dst] = value
        if value in targets:
            hit.add(value)

    missing = tuple(sorted(targets - hit))
    if missing:
        return ValidationResult(puzzle.id, False, None, f"missing_targets:{len(missing)}", missing)
    return ValidationResult(puzzle.id, True, len(program), None)


def validate_submission(puzzles: Mapping[str, Puzzle], programs: Mapping[str, list[list[Any]]]) -> list[ValidationResult]:
    puzzle_ids, program_ids = set(puzzles), set(programs)
    results: list[ValidationResult] = []
    for pid in sorted(puzzle_ids - program_ids):
        results.append(ValidationResult(pid, False, None, "missing_submission_row"))
    for pid in sorted(program_ids - puzzle_ids):
        results.append(ValidationResult(pid, False, None, "unknown_puzzle_id"))
    for pid in sorted(puzzle_ids & program_ids):
        results.append(validate_program(puzzles[pid], programs[pid]))
    return results


def summarize(results: Iterable[ValidationResult]) -> dict[str, Any]:
    rows = list(results)
    valid = [r for r in rows if r.valid]
    invalid = [r for r in rows if not r.valid]
    lengths = [r.instructions for r in valid if r.instructions is not None]
    return {
        "puzzles": len(rows),
        "valid": len(valid),
        "invalid": len(invalid),
        "instruction_total": sum(lengths),
        "instruction_min": min(lengths) if lengths else None,
        "instruction_max": max(lengths) if lengths else None,
        "instruction_avg": sum(lengths) / len(lengths) if lengths else None,
        "invalid_rows": [r.as_dict() for r in invalid],
    }
