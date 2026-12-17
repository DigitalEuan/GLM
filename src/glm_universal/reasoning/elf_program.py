"""An exact interpreter for the supplied elf calculator programs.

Created 11 December 2026 from the intake item ``hiding_in_floats/elf``.

What the item gives the machine
-------------------------------
The item supplies 1,000 puzzles and 1,000 programs for the Santa 2026 elf
calculator.  A puzzle gives seed values, targets, a value limit and a register
count.  A program is a list of four-part instructions ``[op, a, b, dst]``.  The
score is the number of instructions a valid program uses.

The item's own rule checker, ``validate_submission.validate_program``, is not in
the supplied tree: its scripts point at ``/home/z/my-project``.  The rule below
is therefore read from the item's own exact verifier, ``verify_full`` in
``study4_elf_puzzles_opt.py`` (its header states 100% exact int arithmetic, 0
floats, 1,000/1,000 verified against ``puzzles.csv``), and cross-checked against
``dump_program.py`` and ``per_puzzle.csv``:

* the register file is ``registers`` long (48 on every supplied puzzle), and the
  seeds fill its first registers from 0;
* a seed that is also a target is reached before the program starts;
* ``+`` and ``*`` take both operands as they stand; ``-`` needs the minuend
  strictly above the subtrahend; a division needs a non-zero divisor and an
  exact quotient -- the item's verifier refuses any other division, so a
  program never rounds;
* every value a step writes must lie in ``1`` to ``value_limit`` inclusive;
* a step whose value is a target counts that target as reached;
* the program is valid when every target is reached.

This module reads that rule and runs it.  Nothing is approximated: the values
are integers, so a step is exact or refused by name.  No float is built here.

The item's report claims 1,000 valid programs at 196,967 instructions.  That
total belongs to ``1_submission.csv`` (and its Kaggle-ready copy,
``submission_ID_header.csv``).  ``submission.csv`` is a second supplied file
that is also valid and shorter, at 180,961 instructions; the report does not
name it, and :func:`score_submission` records both.  The second file changed in
commit ``a0d5c059`` on 11 December 2026, after the study's first measurement,
so its total is re-measured here.

Last altered 17 December 2026 (Phase 323: the supplied item is absorbed and
filed in ``source_material/done/hiding_in_floats``, so ``ELF_DIR`` reads it
through ``SOURCE_DONE_DIR``).

Last altered 15 December 2026 (the supplied ``submission.csv`` changed in
``a0d5c059``; its total is re-measured at 180,961).
"""

from __future__ import annotations

import json
import time
from csv import DictReader
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Mapping, Optional, Sequence, Tuple

from ..constants import SOURCE_DONE_DIR

__all__ = [
    "DECLARED_FILE",
    "ELF_DIR",
    "INSTRUCTION_CAP",
    "OPS",
    "SECOND_FILE",
    "Instruction",
    "ProgramRefusal",
    "answer_text",
    "Puzzle",
    "check_program",
    "elf_report",
    "load_programs",
    "load_puzzles",
    "read_program",
    "read_puzzle",
    "run_program",
    "score_submission",
]

#: The supplied item, byte as supplied.  One definition (D21).
ELF_DIR = SOURCE_DONE_DIR / "hiding_in_floats" / "elf"

#: The file the item's own validation report is written about: 1,000 valid
#: programs, 196,967 instructions.
DECLARED_FILE = "1_submission.csv"

#: A second supplied program file, valid and shorter, that the report does not
#: name: 1,000 valid programs, 180,961 instructions.
SECOND_FILE = "submission.csv"

#: The instruction ceiling this module enforces.  Declared, and anchored in the
#: item: its own engines stop a program at 1200 instructions (``if len(prog) >
#: 1200`` in ``Study 4_ .../study4_elf_circuit_machine.py``).  The longest
#: supplied program is shorter, so the cap refuses nothing the item ships.
INSTRUCTION_CAP = 1200

#: The four operations a supplied program may use.
OPS = ("+", "-", "*", "/")

Instruction = Tuple[str, int, int, int]


class ProgramRefusal(ValueError):
    """A program the rule refuses, with the cause named.

    The cause is one word, and every refusal carries it, so a caller can count
    refusals by cause instead of reading text.
    """

    def __init__(self, cause: str, detail: str) -> None:
        super().__init__(f"{cause}: {detail}")
        self.cause = cause
        self.detail = detail


@dataclass(frozen=True)
class Puzzle:
    """One supplied puzzle: its seeds, its targets, its limit and its registers."""

    id: str
    starting_values: Tuple[int, ...]
    targets: Tuple[int, ...]
    value_limit: int
    registers: int


def read_puzzle(row: Mapping[str, str]) -> Puzzle:
    """One row of ``puzzles.csv`` as a :class:`Puzzle`."""
    seeds = json.loads(row["starting_values"])
    targets = json.loads(row["targets"])
    registers = int(row["registers"])
    return Puzzle(
        id=str(row["id"]),
        starting_values=tuple(int(v) for v in seeds),
        targets=tuple(int(v) for v in targets),
        value_limit=int(row["value_limit"]),
        registers=registers,
    )


def load_puzzles(path: Optional[Path] = None) -> Dict[str, Puzzle]:
    """Every puzzle of the supplied file, keyed by id."""
    path = Path(path) if path is not None else ELF_DIR / "puzzles.csv"
    with open(path, newline="", encoding="utf-8-sig") as handle:
        return {p.id: p for p in (read_puzzle(row) for row in DictReader(handle))}


def read_program(text: str) -> Tuple[Instruction, ...]:
    """A written program (the CSV cell) as instructions of four parts."""
    steps = json.loads(text)
    program = []
    for step in steps:
        if not isinstance(step, (list, tuple)) or len(step) != 4:
            raise ProgramRefusal(
                "program_shape", f"an instruction is four parts, not {step!r}")
        op, a, b, dst = step
        if op not in OPS:
            raise ProgramRefusal("unknown_op", f"{op!r} is not one of {OPS}")
        program.append((str(op), int(a), int(b), int(dst)))
    return tuple(program)


def load_programs(path: Optional[Path] = None) -> Dict[str, Tuple[Instruction, ...]]:
    """Every program of one supplied file, keyed by id."""
    path = Path(path) if path is not None else ELF_DIR / DECLARED_FILE
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = DictReader(handle)
        #  `submission_ID_header.csv` writes the id column as `ID`; the programs
        #  are the same bytes otherwise, so both headers are read the same way.
        fields = {name.lower(): name for name in (reader.fieldnames or [])}
        id_field, program_field = fields.get("id", "id"), fields.get("program", "program")
        return {str(row[id_field]): read_program(row[program_field]) for row in reader}


def _operand(register: int, puzzle: Puzzle) -> int:
    if register < 0 or register >= puzzle.registers:
        raise ProgramRefusal(
            "register_out_of_range",
            f"register {register} is outside the {puzzle.registers} registers "
            f"the puzzle names")
    return register


def run_program(puzzle: Puzzle, program: Sequence[Sequence[object]],
                cap: int = INSTRUCTION_CAP) -> Dict[str, object]:
    """Run ``program`` on ``puzzle`` and report every target and every value.

    Returns the instruction count, the registers at the end, the targets
    reached and the values written.  A step the rule refuses raises
    :class:`ProgramRefusal` with its cause named, and nothing is guessed.
    """
    if len(program) > cap:
        raise ProgramRefusal(
            "instruction_cap",
            f"{len(program)} instructions is past the declared cap of {cap}")
    registers = [0] * puzzle.registers
    if len(puzzle.starting_values) > puzzle.registers:
        raise ProgramRefusal(
            "seed_count",
            f"{len(puzzle.starting_values)} seeds into {puzzle.registers} registers")
    for index, seed in enumerate(puzzle.starting_values):
        registers[index] = int(seed)
    targets = set(puzzle.targets)
    hit = set(puzzle.starting_values) & targets
    values = []
    for step, (op, a, b, dst) in enumerate(program, start=1):
        left = registers[_operand(int(a), puzzle)]
        right = registers[_operand(int(b), puzzle)]
        _operand(int(dst), puzzle)
        if op == "+":
            value = left + right
        elif op == "-":
            if left <= right:
                raise ProgramRefusal(
                    "sub_not_positive",
                    f"step {step}: {left} - {right} is not above zero")
            value = left - right
        elif op == "*":
            value = left * right
        elif op == "/":
            if right == 0:
                raise ProgramRefusal(
                    "divide_by_zero", f"step {step}: {left} / 0")
            if left % right:
                raise ProgramRefusal(
                    "not_exact",
                    f"step {step}: {left} / {right} is not an exact quotient")
            value = left // right
        else:  # pragma: no cover -- `read_program` refuses an unknown op first
            raise ProgramRefusal("unknown_op", f"step {step}: {op!r}")
        if not 1 <= value <= puzzle.value_limit:
            raise ProgramRefusal(
                "value_limit",
                f"step {step}: {value} is outside 1 to {puzzle.value_limit}")
        registers[int(dst)] = value
        values.append(value)
        if value in targets:
            hit.add(value)
    missing = sorted(targets - hit)
    if missing:
        raise ProgramRefusal(
            "missing_targets",
            f"{len(missing)} of {len(targets)} targets are not reached, "
            f"first {missing[0]}")
    return {
        "id": puzzle.id,
        "instructions": len(program),
        "registers": tuple(registers),
        "targets": len(targets),
        "targets_hit": len(hit),
        "values": tuple(values),
    }


def check_program(puzzle: Puzzle, program: Sequence[Sequence[object]],
                  cap: int = INSTRUCTION_CAP) -> Dict[str, object]:
    """The verdict on one program: valid, or refused with its cause named."""
    used = max((int(step[3]) for step in program), default=-1)
    try:
        answer = run_program(puzzle, program, cap=cap)
    except ProgramRefusal as refusal:
        return {"ok": False, "cause": refusal.cause, "detail": refusal.detail,
                "instructions": len(program), "registers_used": used + 1}
    return {"ok": True, "cause": "", "detail": "",
            "instructions": answer["instructions"],
            "registers_used": used + 1}


def score_submission(puzzles: Mapping[str, Puzzle],
                     programs: Mapping[str, Tuple[Instruction, ...]],
                     cap: int = INSTRUCTION_CAP) -> Dict[str, object]:
    """Decide every program of one file and count what it costs.

    The count of refusals is kept by cause, so a file that fails one way is not
    read as a file that fails another.
    """
    started = time.perf_counter_ns()
    valid = 0
    total = 0
    refused: Dict[str, int] = {}
    missing = sorted(set(puzzles) - set(programs))
    unknown = sorted(set(programs) - set(puzzles))
    for puzzle_id in sorted(set(puzzles) & set(programs)):
        verdict = check_program(puzzles[puzzle_id], programs[puzzle_id], cap=cap)
        if verdict["ok"]:
            valid += 1
            total += int(verdict["instructions"])
        else:
            refused[str(verdict["cause"])] = refused.get(str(verdict["cause"]), 0) + 1
    elapsed_ms = (time.perf_counter_ns() - started) // 1_000_000
    return {
        "rows": len(programs),
        "decided": len(set(puzzles) & set(programs)),
        "valid": valid,
        "invalid": len(programs) - valid,
        "total_instructions": total,
        "refusals": refused,
        "puzzles_without_program": missing,
        "programs_without_puzzle": unknown,
        "milliseconds": elapsed_ms,
    }


def _report_file(root: Path, name: str) -> Dict[str, object]:
    return score_submission(load_puzzles(root / "puzzles.csv"),
                            load_programs(root / name))


def _check_marks(root: Path) -> list:
    """The five marks of ``studies/ELF_PROGRAM_STUDY.md`` §2, as asked."""
    marks = []
    puzzles = load_puzzles(root / "puzzles.csv")
    declared = load_programs(root / DECLARED_FILE)
    report = score_submission(puzzles, declared)

    #  E1 -- every row read and decided, nothing dropped, nothing crashed.
    marks.append({
        "mark": "E1",
        "says": "all 1,000 supplied programs are read and decided, with 0 rows "
                "dropped and 0 crashes",
        "holds": (len(puzzles) == 1000 and report["rows"] == 1000
                  and report["decided"] == 1000
                  and not report["puzzles_without_program"]),
        "puzzles": len(puzzles),
        "programs": report["rows"],
        "decided": report["decided"],
    })

    #  E2 -- every declared-valid program reaches every target, inside the limit,
    #  with no inexact division, inside the registers the puzzle names.
    causes = sorted(report["refusals"])
    marks.append({
        "mark": "E2",
        "says": "every declared-valid program reaches every target, inside the "
                "value limit, with no inexact division and inside its registers",
        "holds": report["valid"] == 1000 and not causes,
        "valid": report["valid"],
        "causes": causes,
    })

    #  E3 -- the totals are the item's own.
    marks.append({
        "mark": "E3",
        "says": "the instruction total equals the item's own 196,967 and the "
                "valid count equals its 1,000",
        "holds": report["total_instructions"] == 196_967 and report["valid"] == 1000,
        "total_instructions": report["total_instructions"],
        "item_total": 196_967,
        "valid": report["valid"],
        "item_valid": 1000,
    })

    #  E4 -- three controls: a removed target, a program past the cap, and a
    #  division that is not exact.  Each is refused by name.
    small = Puzzle(id="control", starting_values=(2, 3, 7), targets=(6, 8),
                   value_limit=100, registers=48)
    controls = {}
    for name, program, cap in (
            # 2 * 3 = 6; 6 + 3 = 9, so the target 8 is never reached.
            ("missing_target", (("+", 0, 1, 3), ("*", 0, 1, 4)), INSTRUCTION_CAP),
            # 2 * 3 = 6 and 6 + 2 = 8; one step more than the cap of two.
            ("instruction_cap", (("+", 0, 1, 3), ("*", 2, 2, 3), ("-", 2, 0, 4)), 2),
            # 7 / 2 is not exact.
            ("not_exact", (("/", 2, 0, 3),), INSTRUCTION_CAP),
    ):
        verdict = check_program(small, program, cap=cap)
        controls[name] = {"ok": verdict["ok"], "cause": verdict["cause"]}
    marks.append({
        "mark": "E4",
        "says": "a removed target, a program past the cap and a division that "
                "is not exact are each refused by name",
        "holds": (controls["missing_target"]["cause"] == "missing_targets"
                  and controls["instruction_cap"]["cause"] == "instruction_cap"
                  and controls["not_exact"]["cause"] == "not_exact"),
        "controls": controls,
        "cap": INSTRUCTION_CAP,
    })

    #  E5 -- no float on the path.
    from . import exactness
    sites = exactness.module_float_sites(Path(__file__))
    marks.append({
        "mark": "E5",
        "says": "the module holds no float literal and no float() call",
        "holds": not sites,
        "sites": sites,
    })
    return marks


def elf_report(root: Optional[Path] = None) -> Dict[str, object]:
    """The marks of ``studies/ELF_PROGRAM_STUDY.md`` §2, with both files read."""
    root = Path(root) if root is not None else ELF_DIR
    marks = _check_marks(root)
    files = {name: _report_file(root, name)
             for name in (DECLARED_FILE, SECOND_FILE)}
    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "files": files,
    }


def answer_text(puzzle_id: str, root: Optional[Path] = None) -> str:
    """One program's answer, in the words a reader gets from the tool."""
    root = Path(root) if root is not None else ELF_DIR
    puzzle = load_puzzles(root / "puzzles.csv")[puzzle_id]
    program = load_programs(root / DECLARED_FILE)[puzzle_id]
    verdict = check_program(puzzle, program)
    if not verdict["ok"]:
        return (f"{puzzle_id}: refused, {verdict['cause']}: {verdict['detail']}")
    return (f"{puzzle_id}: {verdict['instructions']} instructions, all "
            f"{len(puzzle.targets)} targets reached inside the limit of "
            f"{puzzle.value_limit}, using {verdict['registers_used']} of "
            f"{puzzle.registers} registers. The score is the instruction count; "
            f"the item's own report gives 196,967 over 1,000 programs.")


if __name__ == "__main__":  # pragma: no cover
    report = elf_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['says']}")
    for name, figures in report["files"].items():
        print(f"{name}: {figures['valid']} valid, "
              f"{figures['total_instructions']} instructions, "
              f"refusals {figures['refusals'] or 'none'}, "
              f"{figures['milliseconds']} ms")
    print(f"{report['held']} of {report['of']} marks hold")
