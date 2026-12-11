"""The elf calculator's method carried onto the GLM: a costed derivation.

Created 11 December 2026 from the intake item ``hiding_in_floats/elf``.

What the method is
------------------
The item's calculator is a small exact machine.  A puzzle gives seeds, a value
limit and targets.  A program is a list of four-part instructions
``[op, a, b, dst]`` over the four exact moves ``+``, ``-``, ``*`` and ``/``, and
the score is the number of instructions.  A value either is written by an exact
step and checked against the limit, or the step is refused by name; nothing is
rounded and nothing is guessed.

The item's own record keeps the programs.  The method this module takes is the
other half: given the seeds and a target, **write the shortest program the tree
can find, and say what it costs** -- or refuse by name when the declared budget
or the declared layer cap stops the search.

So a GLM number here is not a figure on a page.  It is a derivation from a
declared set of given values, and its cost is the number of exact instructions
the derivation takes.  The search runs layer by layer, so a program of length
``d`` is found only after every shorter program has been ruled out: the length
it reports is the least one inside the budget and the value limit, not an
estimate.

The program it writes is replayed by :func:`glm_universal.reasoning.elf_program.
check_program` on a puzzle built from the same seeds, so the certificate is read
by the item's own rule rather than by this module's arithmetic.  One machine,
one rule (*D21*).

The declared given is :data:`SEEDS`.  A cost is relative to it: the same target
priced from different seeds costs a different number of instructions, and the
study takes that as a control.

Last altered 11 December 2026.
"""

from __future__ import annotations

import time
from typing import Dict, List, Optional, Sequence, Tuple

from . import elf_program

__all__ = [
    "INSTRUCTION_BUDGET",
    "LANDMARKS",
    "LAYER_CAP",
    "REGISTERS",
    "SEEDS",
    "ReachRefusal",
    "answer_text",
    "landmark_census",
    "price",
    "reach_report",
]

#: The declared given: the values every price starts from.  One definition
#: (D21).  Small, so the search stays cheap, and the GLM's own landmark counts
#: are built from them.
SEEDS: Tuple[int, ...] = (1, 2, 3)

#: The declared instruction budget.  Longer derivations are not searched, and
#: the refusal says so rather than guessing a length.
INSTRUCTION_BUDGET = 6

#: The declared cap on one search layer.  A layer that grows past it stops the
#: search with a named refusal, so an answer keeps its cost in time.
LAYER_CAP = 40_000

#: The register file a written program may use, as the supplied puzzles have it.
REGISTERS = 48

#: The GLM's own landmark counts, priced by the method in ``reach_report``.
LANDMARKS: Tuple[Tuple[str, int], ...] = (
    ("the Leech dimension", 24),
    ("the ternary Golay length", 48),
    ("the E8 roots", 240),
    ("the octads of the Golay code", 759),
    ("the words of the Golay code", 4096),
    ("the Leech kissing number", 196560),
    ("the Monster's degree", 196883),
)

Step = Tuple[str, int, int, int]


class ReachRefusal(ValueError):
    """A price the machine will not give, with its cause named.

    ``undecided_within_budget`` is the boundary study's own answer
    (``UNDECIDED_WITHIN_BUDGET``): the search stopped -- at the instruction
    budget, at the layer cap, or because no new value is written -- and the
    target is not claimed to be out of reach, only not reached here.
    """

    def __init__(self, cause: str, detail: str) -> None:
        super().__init__(f"{cause}: {detail}")
        self.cause = cause
        self.detail = detail


def _written(values: frozenset, limit: int) -> List[Tuple[str, int, int, int]]:
    """Every value one exact step writes from ``values``, with its step.

    The moves are the elf rule's moves: a sum, a difference from a strictly
    larger minuend, a product, and an exact quotient by a non-zero divisor.
    A value outside ``1`` to ``limit`` is not written.
    """
    ordered = sorted(values)
    out: List[Tuple[str, int, int, int]] = []
    for index, left in enumerate(ordered):
        for right in ordered[index:]:
            for op, value in (("+", left + right),
                              ("-", right - left if right > left else 0),
                              ("*", left * right),
                              ("/", right // left if left and right % left == 0 else 0)):
                if op in "-" and left == right:
                    continue
                if op == "/" and (left == 0 or left == right or right % left):
                    continue
                if 1 <= value <= limit:
                    out.append((op, left if op != "-" and op != "/" else right,
                                right if op != "-" and op != "/" else left, value))
    return out


def _program(state: frozenset, parent: Dict[frozenset, object],
             seeds: Sequence[int]) -> Tuple[Step, ...]:
    """The instruction list that reached ``state``, oldest step first."""
    steps = []
    cursor = state
    while parent[cursor] is not None:
        previous, op, left, right, value = parent[cursor]  # type: ignore[misc]
        steps.append((op, left, right, value))
        cursor = previous
    steps.reverse()
    registers = list(seeds)
    home = {value: index for index, value in enumerate(registers)}
    program: List[Step] = []
    for op, left, right, value in steps:
        a, b = home[left], home[right]
        dst = len(registers)
        registers.append(value)
        home[value] = dst
        program.append((op, a, b, dst))
    return tuple(program)


def _replay(program: Sequence[Step], seeds: Sequence[int], target: int,
            limit: int) -> Dict[str, object]:
    """Run the written program on the elf rule, and refuse if it does not."""
    puzzle = elf_program.Puzzle(
        id=f"reach_{target}",
        starting_values=tuple(int(s) for s in seeds),
        targets=(int(target),),
        value_limit=int(limit),
        registers=REGISTERS)
    verdict = elf_program.check_program(puzzle, program)
    if not verdict["ok"]:
        raise ReachRefusal(
            "replay_refused",
            f"the written program does not replay: {verdict['cause']}: "
            f"{verdict['detail']}")
    return verdict


def price(target: int, seeds: Sequence[int] = SEEDS,
          budget: int = INSTRUCTION_BUDGET, layer_cap: int = LAYER_CAP,
          limit: Optional[int] = None) -> Dict[str, object]:
    """The shortest program that writes ``target`` from ``seeds``, or a refusal.

    The search is breadth-first by instruction count, so every program of a
    shorter length is ruled out before a longer one is written.  Returns the
    length, the program and the number of states searched; raises
    :class:`ReachRefusal` when the budget, the layer cap or the value limit
    stops it.
    """
    target = int(target)
    seeds = tuple(int(s) for s in seeds)
    limit = target if limit is None else int(limit)
    if not seeds:
        raise ReachRefusal("seed_count", "no seed value was given")
    if len(seeds) > REGISTERS - budget:
        raise ReachRefusal(
            "seed_count",
            f"{len(seeds)} seeds leave no register for {budget} instructions "
            f"inside the {REGISTERS} the machine has")
    if not 1 <= target <= limit:
        raise ReachRefusal(
            "target_out_of_range",
            f"the target {target} is outside 1 to {limit}")
    for seed in seeds:
        if not 1 <= seed <= limit:
            raise ReachRefusal(
                "seed_out_of_range",
                f"the seed {seed} is outside 1 to {limit}")
    started = time.perf_counter_ns()
    if target in seeds:
        return {"target": target, "seeds": seeds, "limit": limit, "steps": 0,
                "program": (), "states": 0,
                "milliseconds": (time.perf_counter_ns() - started) // 1_000_000}
    start = frozenset(seeds)
    parent: Dict[frozenset, object] = {start: None}
    frontier = [start]
    states = 1
    for depth in range(1, budget + 1):
        following: List[frozenset] = []
        hit = None
        for state in frontier:
            for op, left, right, value in _written(state, limit):
                grown = frozenset(state | {value})
                if grown in parent:
                    continue
                parent[grown] = (state, op, left, right, value)
                following.append(grown)
                states += 1
                if value == target:
                    hit = grown
                    break
                if len(following) > layer_cap:
                    raise ReachRefusal(
                        "undecided_within_budget",
                        f"the layer at depth {depth} grew past the declared cap "
                        f"of {layer_cap} states before {target} was written")
            if hit is not None:
                break
        if hit is not None:
            program = _program(hit, parent, seeds)
            _replay(program, seeds, target, limit)
            return {"target": target, "seeds": seeds, "limit": limit,
                    "steps": len(program), "program": program, "states": states,
                    "milliseconds":
                        (time.perf_counter_ns() - started) // 1_000_000}
        if not following:
            raise ReachRefusal(
                "undecided_within_budget",
                f"no new value is written inside 1 to {limit} from the seeds "
                f"{', '.join(str(s) for s in seeds)}")
        frontier = following
    raise ReachRefusal(
        "undecided_within_budget",
        f"{target} is not written inside {budget} instructions from the seeds "
        f"{', '.join(str(s) for s in seeds)}")


def write_program(program: Sequence[Step], seeds: Sequence[int],
                  limit: int) -> str:
    """A program in the words a reader can check by hand.

    The values are the item's own interpreter's, not this module's arithmetic:
    the program is run again on the elf rule and each value is printed as that
    run wrote it.
    """
    puzzle = elf_program.Puzzle(
        id="write", starting_values=tuple(int(s) for s in seeds),
        targets=(), value_limit=int(limit), registers=REGISTERS)
    answer = elf_program.run_program(puzzle, program)
    registers = list(seeds)
    parts = []
    for (op, a, b, _dst), value in zip(program, answer["values"]):
        parts.append(f"{registers[a]}{op}{registers[b]}={value}")
        registers.append(value)
    return "; ".join(parts)


def answer_text(target: int, seeds: Sequence[int] = SEEDS) -> str:
    """One price in the words a reader gets from the tool."""
    seeds = tuple(int(s) for s in seeds)
    given = ", ".join(str(s) for s in seeds)
    try:
        priced = price(target, seeds)
    except ReachRefusal as refusal:
        return (f"{target} from {given}: refused, {refusal.cause}: "
                f"{refusal.detail}")
    if priced["steps"] == 0:
        return (f"{target} from {given}: already given, so it costs no "
                f"instruction at all.")
    shorter = int(priced["steps"]) - 1
    word = "instruction" if shorter == 1 else "instructions"
    return (f"{target} from {given}: {priced['steps']} exact steps inside the "
            f"limit of {priced['limit']} -- "
            f"{write_program(priced['program'], seeds, priced['limit'])}. The search is "
            f"exhaustive by layer, so no program of {shorter} {word} writes it, "
            f"and the program replays under the elf rule.")


def landmark_census(seeds: Sequence[int] = SEEDS) -> List[Dict[str, object]]:
    """The GLM's landmark counts, each priced or refused by name."""
    rows: List[Dict[str, object]] = []
    for name, value in LANDMARKS:
        try:
            priced = price(value, seeds)
        except ReachRefusal as refusal:
            rows.append({"name": name, "value": value, "steps": None,
                         "cause": refusal.cause, "detail": refusal.detail})
            continue
        rows.append({"name": name, "value": value, "steps": priced["steps"],
                     "program": write_program(priced["program"], seeds,
                                              priced["limit"]),
                     "states": priced["states"],
                     "milliseconds": priced["milliseconds"]})
    return rows


def _check_marks(seeds: Sequence[int] = SEEDS) -> List[Dict[str, object]]:
    """The five marks of ``studies/ELF_METHOD_STUDY.md`` §2, as asked."""
    census = landmark_census(seeds)
    priced = [row for row in census if row["steps"] is not None]
    refused = [row for row in census if row["steps"] is None]
    marks: List[Dict[str, object]] = []

    #  R1 -- every priced landmark's program replays under the elf rule.
    replays = []
    for row in priced:
        program = price(int(row["value"]), seeds)["program"]
        verdict = _replay(program, seeds, int(row["value"]), int(row["value"]))
        replays.append({"value": row["value"], "ok": verdict["ok"],
                        "registers_used": verdict["registers_used"]})
    marks.append({
        "mark": "R1",
        "says": "every priced landmark's program replays under the elf rule "
                "with every value inside the limit and the target reached",
        "holds": all(item["ok"] for item in replays) and bool(replays),
        "priced": len(priced),
        "replays": replays,
    })

    #  R2 -- no shorter program exists: the search one instruction shorter
    #  finds nothing, so the length is the least inside the budget.
    shorter = []
    for row in priced:
        value = int(row["value"])
        try:
            price(value, seeds, budget=int(row["steps"]) - 1)
            shorter.append({"value": value, "refused": False})
        except ReachRefusal as refusal:
            shorter.append({"value": value, "refused": True,
                            "cause": refusal.cause})
    marks.append({
        "mark": "R2",
        "says": "no priced landmark is written by a shorter program: the same "
                "search one instruction shorter finds none",
        "holds": all(item["refused"] for item in shorter),
        "shorter": shorter,
    })

    #  R3 -- the two largest landmarks are refused by name, not guessed.
    marks.append({
        "mark": "R3",
        "says": "the two landmarks past the declared layer cap are refused "
                "with the cause undecided_within_budget and the cap named",
        "holds": (len(refused) == 2
                  and all(row["cause"] == "undecided_within_budget"
                          for row in refused)),
        "refused": [(row["name"], row["cause"]) for row in refused],
    })

    #  R4 -- the cost is relative to the given: the same target from other
    #  seeds costs a different number of instructions.
    from_seeds = {}
    for given in (SEEDS, (2, 3, 4)):
        try:
            from_seeds[given] = price(24, given)["steps"]
        except ReachRefusal as refusal:
            from_seeds[given] = refusal.cause
    marks.append({
        "mark": "R4",
        "says": "the cost is relative to the given: 24 priced from 1, 2, 3 "
                "and from 2, 3, 4 gives two different instruction counts",
        "holds": (from_seeds[SEEDS] != from_seeds[(2, 3, 4)]
                  and isinstance(from_seeds[SEEDS], int)
                  and isinstance(from_seeds[(2, 3, 4)], int)),
        "costs": {", ".join(str(s) for s in k): v
                  for k, v in from_seeds.items()},
    })

    #  R5 -- no float on the path.
    from . import exactness
    from pathlib import Path
    sites = exactness.module_float_sites(Path(__file__))
    marks.append({
        "mark": "R5",
        "says": "the module holds no float literal and no float() call",
        "holds": not sites,
        "sites": sites,
    })
    return marks


def reach_report(seeds: Sequence[int] = SEEDS) -> Dict[str, object]:
    """The marks of ``studies/ELF_METHOD_STUDY.md`` §2, with the census."""
    started = time.perf_counter_ns()
    marks = _check_marks(seeds)
    census = landmark_census(seeds)
    return {
        "marks": marks,
        "holds": all(mark["holds"] for mark in marks),
        "held": sum(1 for mark in marks if mark["holds"]),
        "of": len(marks),
        "seeds": tuple(seeds),
        "budget": INSTRUCTION_BUDGET,
        "layer_cap": LAYER_CAP,
        "census": census,
        "milliseconds": (time.perf_counter_ns() - started) // 1_000_000,
    }


if __name__ == "__main__":  # pragma: no cover
    report = reach_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
    for row in report["census"]:
        if row["steps"] is None:
            print(f"{row['value']:>7}  refused, {row['cause']}: "
                  f"{row['detail']}")
        else:
            print(f"{row['value']:>7}  {row['steps']} steps  {row['program']}")
    print(f"{report['held']} of {report['of']} marks hold, "
          f"{report['milliseconds']} ms")
