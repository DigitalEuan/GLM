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
    "WIDE_INSTRUCTION_BUDGET",
    "ReachRefusal",
    "answer_text",
    "landmark_census",
    "price",
    "reach_report",
    "wide_answer_text",
    "wide_landmark_census",
    "wide_price",
    "wide_reach_report",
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

#: The wider instruction budget used by the goal-directed search when the
#: layer search stops.  The two landmarks past the layer cap cost 6 and 8.
WIDE_INSTRUCTION_BUDGET = 8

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


def _wide_candidates(state: frozenset, limit: int) -> Dict[int, Tuple[str, int, int]]:
    """Every value one exact step writes from ``state``, with its step.

    The same four moves as :func:`_written`, keyed by the value so a state
    offers each new value once.  Nothing outside ``1`` to ``limit`` is written.
    """
    ordered = sorted(state)
    out: Dict[int, Tuple[str, int, int]] = {}
    count = len(ordered)
    for index, left in enumerate(ordered):
        for right in ordered[index:]:
            total = left + right
            if total <= limit and total not in state and total not in out:
                out[total] = ("+", left, right)
            if right > left:
                difference = right - left
                if difference not in state and difference not in out:
                    out[difference] = ("-", right, left)
            product = left * right
            if product <= limit and product not in state and product not in out:
                out[product] = ("*", left, right)
            if left and right % left == 0:
                quotient = right // left
                if quotient not in state and quotient not in out:
                    out[quotient] = ("/", right, left)
    return out


def _step_between(left: int, right: int, target: int) -> Optional[Tuple[str, int, int]]:
    """One exact step from two values that writes ``target``, or ``None``."""
    if left + right == target:
        return ("+", left, right)
    if left > right and left - right == target:
        return ("-", left, right)
    if right > left and right - left == target:
        return ("-", right, left)
    if left * right == target:
        return ("*", left, right)
    if right and left % right == 0 and left // right == target:
        return ("/", left, right)
    if left and right % left == 0 and right // left == target:
        return ("/", right, left)
    return None


def _target_step(state: frozenset, target: int) -> Optional[Tuple[str, int, int]]:
    """One exact step from values in ``state`` that writes ``target``."""
    ordered = sorted(state)
    for index, left in enumerate(ordered):
        for right in ordered[index:]:
            step = _step_between(left, right, target)
            if step is not None:
                return step
    return None


def _grows_to(max_value: int, steps: int, target: int) -> bool:
    """Whether ``max_value`` can reach ``target`` in ``steps`` squarings.

    Each exact step can write at most the square of the largest value held
    (for values at least two), so after ``steps`` steps no value is larger
    than ``max_value ** (2 ** steps)``.  A state that holds only ``1`` writes
    ``2`` in its first step (``1 + 1``), so the bound starts from ``2`` there.
    This bound prunes a branch that cannot reach the target; it never removes
    a branch that can.
    """
    if max_value <= 1:
        if target <= 1:
            return True
        if steps < 1:
            return False
        max_value = 2
        steps -= 1
    value = max_value
    for _ in range(steps):
        value = value * value
        if value >= target:
            return True
    return value >= target


def _candidate_score(value: int, target: int) -> int:
    """The order candidates are tried in: target, divisors, then size."""
    score = 0
    if value == target:
        score += 1_000_000_000
    if target % value == 0:
        score += 1_000_000
    score += value.bit_length()
    if value > target // 2:
        score += 500
    return score


def _goal_search(state: frozenset, target: int, limit: int, remaining: int,
                 path: List[Tuple[str, int, int, int]],
                 failed: set, counter: List[int]) -> Optional[List[Tuple[str, int, int, int]]]:
    """Depth-bounded exact search for a program writing ``target``.

    ``remaining`` instructions are left.  A state is the set of values held,
    so the search is exact: every exact step from any held pair is generated,
    and the growth bound only prunes branches that cannot reach the target.
    """
    counter[0] += 1
    if remaining <= 0:
        return None
    if not _grows_to(max(state), remaining, target):
        return None
    if remaining == 1:
        direct = _target_step(state, target)
        if direct is not None:
            return path + [(direct[0], direct[1], direct[2], target)]
        return None
    key = (state, remaining)
    if key in failed:
        return None
    candidates = _wide_candidates(state, limit)
    if remaining == 2:
        for value in sorted(candidates, key=lambda v: (-_candidate_score(v, target), v)):
            op, left, right = candidates[value]
            if value == target:
                return path + [(op, left, right, value)]
            if limit == target:
                rest = target - value
                if rest > 0 and rest in state:
                    return path + [(op, left, right, value),
                                   ("+", value, rest, target)]
                if value and target % value == 0 and (target // value) in state:
                    return path + [(op, left, right, value),
                                   ("*", value, target // value, target)]
                if value + value == target:
                    return path + [(op, left, right, value),
                                   ("+", value, value, target)]
                if value * value == target:
                    return path + [(op, left, right, value),
                                   ("*", value, value, target)]
                continue
            for partner in sorted(state):
                step = _step_between(value, partner, target)
                if step is not None:
                    return path + [(op, left, right, value),
                                   (step[0], step[1], step[2], target)]
            step = _step_between(value, value, target)
            if step is not None:
                return path + [(op, left, right, value),
                               (step[0], step[1], step[2], target)]
        failed.add(key)
        return None
    current_max = max(state)
    for value in sorted(candidates, key=lambda v: (-_candidate_score(v, target), v)):
        op, left, right = candidates[value]
        if value == target:
            return path + [(op, left, right, value)]
        grown_max = current_max if current_max >= value else value
        if not _grows_to(grown_max, remaining - 1, target):
            continue
        result = _goal_search(state | {value}, target, limit, remaining - 1,
                              path + [(op, left, right, value)], failed, counter)
        if result is not None:
            return result
    failed.add(key)
    return None


def _steps_to_program(steps: Sequence[Tuple[str, int, int, int]],
                      seeds: Sequence[int]) -> Tuple[Step, ...]:
    """Turn a value-level derivation into the elf rule's register program."""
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


def wide_price(target: int, seeds: Sequence[int] = SEEDS,
               budget: int = WIDE_INSTRUCTION_BUDGET,
               limit: Optional[int] = None) -> Dict[str, object]:
    """The shortest program in the wider goal-directed search, or a refusal.

    Iterative deepening tries every depth from 1 up to ``budget``, so the
    length reported is the least one inside the budget and the value limit.
    The state is the set of values written so far, the same exact rule as
    :func:`price`, and the two growth and order prunings keep no branch that
    could reach the target.  The refusal names ``undecided_within_budget``
    when no program inside the budget writes the target.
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
                "search": "goal",
                "milliseconds": (time.perf_counter_ns() - started) // 1_000_000}
    state = frozenset(seeds)
    failed: set = set()
    counter = [0]
    steps: Optional[List[Tuple[str, int, int, int]]] = None
    for depth in range(1, budget + 1):
        steps = _goal_search(state, target, limit, depth, [], failed, counter)
        if steps is not None:
            break
    if steps is None:
        raise ReachRefusal(
            "undecided_within_budget",
            f"{target} is not written inside {budget} instructions from the "
            f"seeds {', '.join(str(s) for s in seeds)}")
    program = _steps_to_program(steps, seeds)
    _replay(program, seeds, target, limit)
    return {"target": target, "seeds": seeds, "limit": limit,
            "steps": len(program), "program": program,
            "states": counter[0], "search": "goal",
            "milliseconds": (time.perf_counter_ns() - started) // 1_000_000}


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
    step_word = "step" if int(priced["steps"]) == 1 else "steps"
    return (f"{target} from {given}: {priced['steps']} exact {step_word} inside the "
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


def wide_landmark_census(seeds: Sequence[int] = SEEDS) -> List[Dict[str, object]]:
    """The GLM's landmark counts, each priced by layer or goal search.

    The layer search runs first so the five smaller landmarks keep the
    programs their study records; where its layer cap stops, the wider
    goal-directed search prices the landmark or refuses by name.
    """
    rows: List[Dict[str, object]] = []
    for name, value in LANDMARKS:
        priced: Optional[Dict[str, object]] = None
        try:
            priced = price(value, seeds)
        except ReachRefusal:
            try:
                priced = wide_price(value, seeds)
            except ReachRefusal as refusal:
                rows.append({"name": name, "value": value, "steps": None,
                             "cause": refusal.cause, "detail": refusal.detail})
                continue
        rows.append({"name": name, "value": value, "steps": priced["steps"],
                     "program": write_program(priced["program"], seeds,
                                              priced["limit"]),
                     "program_steps": priced["program"],
                     "states": priced["states"],
                     "search": priced.get("search", "layer"),
                     "milliseconds": priced["milliseconds"]})
    return rows


def wide_answer_text(target: int, seeds: Sequence[int] = SEEDS) -> str:
    """One price in the wider search, in the words a reader gets."""
    seeds = tuple(int(s) for s in seeds)
    given = ", ".join(str(s) for s in seeds)
    try:
        priced = wide_price(target, seeds)
    except ReachRefusal as refusal:
        return (f"{target} from {given}: refused, {refusal.cause}: "
                f"{refusal.detail}")
    if priced["steps"] == 0:
        return (f"{target} from {given}: already given, so it costs no "
                f"instruction at all.")
    shorter = int(priced["steps"]) - 1
    word = "instruction" if shorter == 1 else "instructions"
    step_word = "step" if int(priced["steps"]) == 1 else "steps"
    return (f"{target} from {given}: {priced['steps']} exact {step_word} inside the "
            f"limit of {priced['limit']} -- "
            f"{write_program(priced['program'], seeds, priced['limit'])}. The search is "
            f"exhaustive by iterative deepening, so no program of {shorter} {word} "
            f"writes it, and the program replays under the elf rule.")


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


def _wide_check_marks(seeds: Sequence[int] = SEEDS,
                      rows: Optional[Sequence[Dict[str, object]]] = None) -> List[Dict[str, object]]:
    """The marks of ``studies/ELF_METHOD_STUDY.md`` §8, as asked."""
    by_value = {int(row["value"]): row for row in (rows or [])}
    marks: List[Dict[str, object]] = []
    for mark, target, expected in (("R6", 196560, 6), ("R7", 196883, 8)):
        row = by_value.get(target)
        if row is not None and row.get("steps") is not None:
            steps = int(row["steps"])
            program = row["program_steps"]
            program_text = str(row["program"])
        else:
            priced = wide_price(target, seeds)
            steps = int(priced["steps"])
            program = priced["program"]
            program_text = write_program(program, seeds, priced["limit"])
        verdict = _replay(program, seeds, target, target)
        try:
            wide_price(target, seeds, budget=steps - 1)
            shorter_refused = False
            cause = ""
        except ReachRefusal as refusal:
            shorter_refused = True
            cause = refusal.cause
        marks.append({
            "mark": mark,
            "says": f"{target} is priced at {expected} exact steps, the program "
                    f"replays under the elf rule, and no shorter program writes it",
            "holds": (steps == expected and verdict["ok"]
                      and shorter_refused
                      and cause == "undecided_within_budget"),
            "steps": steps,
            "program": program_text,
            "shorter_refused": shorter_refused,
        })
    expected_small = ((24, 3), (48, 3), (240, 4), (759, 5), (4096, 4))
    agreed = []
    for value, expected in expected_small:
        try:
            got = wide_price(value, seeds)["steps"]
        except ReachRefusal as refusal:
            got = refusal.cause
        agreed.append({"value": value, "expected": expected, "got": got})
    marks.append({
        "mark": "R8",
        "says": "the wide search agrees with the layer search on the five "
                "smaller landmarks (24 in 3, 48 in 3, 240 in 4, 759 in 5, 4096 in 4)",
        "holds": all(item["got"] == item["expected"] for item in agreed),
        "agreed": agreed,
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


def wide_reach_report(seeds: Sequence[int] = SEEDS) -> Dict[str, object]:
    """The marks of ``studies/ELF_METHOD_STUDY.md`` §8, with the census."""
    started = time.perf_counter_ns()
    census = wide_landmark_census(seeds)
    marks = _wide_check_marks(seeds, census)
    return {
        "marks": marks,
        "holds": all(mark["holds"] for mark in marks),
        "held": sum(1 for mark in marks if mark["holds"]),
        "of": len(marks),
        "seeds": tuple(seeds),
        "budget": WIDE_INSTRUCTION_BUDGET,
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
