"""``glm_universal.reasoning.hidden_memory`` -- the hidden-memory note's benchmark, verified.

*Created 9 December 2026* (the `hidden_memory` round, mark I1 of
`studies/HIDDEN_MEMORY_STUDY.md` §3).

The supplied note (`source_material/ToDo/hidden_memory`) asks for one thing
before anything is measured: *verify the benchmark*.  Two situations must reach
the same visible state with different hidden state and diverge afterwards; a
Markov control must have no such pair; and a predictor given the hidden state
must be exact, so the task is solvable at all.  This module is that benchmark
and that verification, in exact integers.

The environment
---------------
A configuration is a visible state ``X`` (3 bits, 8 values) and a hidden state
``Y`` (2 bits, 4 values).  The agent sees ``X`` and never ``Y``.  One action
``a`` in ``{0, 1}``.  A hidden-family rule is ``(perm, m0, m1, carry)``:

    Y' = perm(Y) ⊕ lin(X) ⊕ (carry · a)
    X' = (X + a + 5·Y) mod 8

``lin(X)`` is a 2×3 matrix over GF(2) written as two 3-bit masks, ``perm`` is
one of three 2-bit maps, and ``5·Y`` takes distinct values at every ``Y``, so
the hidden state always reaches the visible state.  All 3 · 8 · 8 · 4 = 768
rules are enumerated, not sampled, which is what "exhaustively where feasible"
asks of a benchmark this small.

The Markov control is the same action set with

    X' = (X + a + 1) mod 8

so no hidden value can change the future, and any memory gain there is a false
detection.

What is returned
----------------
:func:`verification` gives counts, a witness and two booleans, every one of
them an ``int``, a ``bool``, a tuple or ``None`` -- no float is built on this
path (D7).  :func:`report` prints the same as a short table.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Dict, Iterator, List, Mapping, Optional, Sequence, Tuple

__all__ = [
    "VISIBLE_BITS", "HIDDEN_BITS", "VISIBLE", "HIDDEN", "ACTIONS",
    "MEMORY_BITS", "HISTORY", "WALK", "MIN_GAIN",
    "Rule", "hidden_next", "markov_next", "rules", "split", "verification",
    "report", "measurement", "measurement_report", "controls", "controls_report",
]

#: ``X`` is 3 bits and ``Y`` is 2 bits: the smallest pair that lets two
#: configurations share ``X`` and differ in ``Y``, which the note requires.
VISIBLE_BITS = 3
HIDDEN_BITS = 2
VISIBLE = 1 << VISIBLE_BITS
HIDDEN = 1 << HIDDEN_BITS
ACTIONS: Tuple[int, ...] = (0, 1)


@dataclass(frozen=True)
class Rule:
    """One hidden-family rule: a hidden map and no more.

    ``perm`` picks the 2-bit map applied to ``Y`` (0 identity, 1 swap, 2
    ``y ⊕ (y >> 1)``), ``m0`` and ``m1`` are the rows of the GF(2) matrix that
    maps ``X`` into ``Y``'s two bits, and ``carry`` is what the action adds.
    """

    perm: int
    m0: int
    m1: int
    carry: int


def _parity(n: int) -> int:
    """The parity of ``n``'s bits, as 0 or 1."""
    return bin(n).count("1") % 2


def _perm(kind: int, y: int) -> int:
    if kind == 0:
        return y
    if kind == 1:
        return ((y & 1) << 1) | ((y >> 1) & 1)
    return y ^ ((y >> 1) & 1)


def _linear(rule: Rule, x: int) -> int:
    """The GF(2) matrix ``m0``, ``m1`` applied to the visible state."""
    return _parity(x & rule.m0) | (_parity(x & rule.m1) << 1)


def hidden_next(rule: Rule, x: int, y: int, a: int) -> Tuple[int, int]:
    """One tick of a hidden-family rule: ``(X', Y')``."""
    y2 = _perm(rule.perm, y) ^ _linear(rule, x) ^ (rule.carry if a else 0)
    x2 = (x + a + 5 * y) % VISIBLE
    return x2, y2


def markov_next(x: int, y: int, a: int) -> Tuple[int, int]:
    """One tick of the Markov control: ``X'`` never sees ``Y``.

    ``Y`` still moves, so the two families are the same shape; the difference
    is the one that matters -- whether the hidden state can reach the future.
    """
    del y
    return (x + a + 1) % VISIBLE, (x + a) % HIDDEN


def rules() -> Tuple[Rule, ...]:
    """Every hidden-family rule, in a fixed order."""
    return tuple(Rule(perm, m0, m1, carry)
                 for perm in range(3)
                 for m0 in range(1 << VISIBLE_BITS)
                 for m1 in range(1 << VISIBLE_BITS)
                 for carry in range(HIDDEN))


def split(held_every: int = 8) -> Tuple[Tuple[Rule, ...], Tuple[Rule, ...]]:
    """``(build, held_out)``: every ``held_every``-th rule is held out.

    The note asks for held-out **rules**, not held-out examples: a rule used to
    build a table never appears in the measurement.
    """
    every = rules()
    build = tuple(r for i, r in enumerate(every) if i % held_every)
    held_out = tuple(r for i, r in enumerate(every) if not i % held_every)
    return build, held_out


def configurations() -> Iterator[Tuple[int, int]]:
    """Every ``(X, Y)`` pair."""
    for x in range(VISIBLE):
        for y in range(HIDDEN):
            yield x, y


def _separating(rule: Optional[Rule]) -> List[Tuple[int, int, int, int]]:
    """The cases where one visible state has two hidden states with different
    futures: ``(x, a, y1, y2)``.  ``rule=None`` reads the Markov control."""
    out: List[Tuple[int, int, int, int]] = []
    for x in range(VISIBLE):
        for a in ACTIONS:
            futures: Dict[int, int] = {}
            for y in range(HIDDEN):
                nxt = (hidden_next(rule, x, y, a) if rule is not None
                       else markov_next(x, y, a))[0]
                futures.setdefault(nxt, y)
            if len(futures) > 1:
                values = sorted(futures)
                out.append((x, a, futures[values[0]], futures[values[1]]))
    return out


def _oracle_counts() -> Tuple[int, int]:
    """``(hits, total)`` for an oracle given ``(X, Y, a)``.

    The table is built from the build rules and scored on the held-out ones, so
    the check is about the benchmark and not about one rule: if the oracle is
    exact, the future is fixed by the state the oracle is given.
    """
    build, held_out = split()
    table: Dict[Tuple[int, int, int], int] = {}
    for rule in build:
        for x, y in configurations():
            for a in ACTIONS:
                table[(x, y, a)] = hidden_next(rule, x, y, a)[0]
    hits = total = 0
    for rule in held_out:
        for x, y in configurations():
            for a in ACTIONS:
                total += 1
                if table.get((x, y, a)) == hidden_next(rule, x, y, a)[0]:
                    hits += 1
    return hits, total


def _control_counts() -> Tuple[int, int]:
    """The same check on the Markov control: ``X`` and the action fix ``X'``."""
    hits = total = 0
    for x in range(VISIBLE):
        for a in ACTIONS:
            futures = {markov_next(x, y, a)[0] for y in range(HIDDEN)}
            total += 1
            if len(futures) == 1:
                hits += 1
    return hits, total


def verification() -> Dict[str, object]:
    """The note's own verification step, as counts.

    ``hidden_separating`` -- cases where the same ``X`` with different ``Y``
    has different futures, over the whole family.  Must be above zero.
    ``markov_separating`` -- the same over the control.  Must be zero.
    ``oracle_exact_*`` -- whether ``(X, Y, a)`` fixes the next ``X`` in each
    family, so an oracle given the hidden state is exact.  Must be true.
    """
    fam = rules()
    hidden_cases = 0
    witness: Optional[Dict[str, object]] = None
    for rule in fam:
        found = _separating(rule)
        hidden_cases += len(found)
        if witness is None and found:
            x, a, y1, y2 = found[0]
            witness = {
                "rule": [rule.perm, rule.m0, rule.m1, rule.carry],
                "x": x, "action": a, "y1": y1, "y2": y2,
                "next_x1": hidden_next(rule, x, y1, a)[0],
                "next_x2": hidden_next(rule, x, y2, a)[0],
            }
    markov_cases = len(_separating(None))
    hidden_hits, hidden_total = _oracle_counts()
    control_hits, control_total = _control_counts()

    return {
        "rules": len(fam),
        "hidden_separating": hidden_cases,
        "markov_separating": markov_cases,
        "witness": witness,
        "oracle_hits_hidden": hidden_hits,
        "oracle_total_hidden": hidden_total,
        "oracle_exact_hidden": hidden_hits == hidden_total,
        "oracle_hits_markov": control_hits,
        "oracle_total_markov": control_total,
        "oracle_exact_markov": control_hits == control_total,
        "verified": bool(hidden_cases > 0 and markov_cases == 0
                         and hidden_hits == hidden_total
                         and control_hits == control_total),
    }


def report() -> str:
    """The verification as a short table of counted facts."""
    v = verification()
    lines = [
        "hidden-memory benchmark, verified",
        f"  rules                {v['rules']}",
        f"  hidden separating    {v['hidden_separating']} cases (X equal, Y different, futures different)",
        f"  Markov separating    {v['markov_separating']} cases (must be 0)",
        f"  oracle exact         hidden {v['oracle_exact_hidden']} "
        f"({v['oracle_hits_hidden']}/{v['oracle_total_hidden']}), Markov {v['oracle_exact_markov']} "
        f"({v['oracle_hits_markov']}/{v['oracle_total_markov']})",
        f"  verified             {v['verified']}",
    ]
    w = v["witness"]
    if isinstance(w, dict):
        lines.append(f"  first witness        rule {w['rule']}, X={w['x']}, a={w['action']}: "
                     f"Y={w['y1']} -> {w['next_x1']}, Y={w['y2']} -> {w['next_x2']}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
#  I3: the four systems, scored on the held-out rules
# ---------------------------------------------------------------------------

#: Bits of the memory register the first run used, declared before that run.
MEMORY_BITS = 2
MEMORY_STATES = 1 << MEMORY_BITS
#: How many past (observation, action) pairs the buffer baseline receives.
HISTORY = 3

#: The smallest gain I3 accepts, declared on the owner's instruction *before* the
#: figures were re-read: **one hundredth**, one percentage point of prediction.
#: The reason is in the run itself: one standard error of a difference between
#: two proportions near 0.27 on 6,144 predictions is about 0.006, so a gain below
#: two of those (about 0.012) cannot be told from scatter.  A floor of `1/100` is
#: under that and still far above the 0.0048 the third register showed, so the
#: floor is not tailored to the answer: it would refuse a gain of half a point
#: whichever register produced it.
MIN_GAIN = Fraction(1, 100)

#: The registers a memory system may keep, in bits: the first is the one the
#: first run used, the other two are declared here before either is run.
#: ``low-bits`` shifts in the low bit of each observation; ``observation``
#: holds the whole last observation; ``triple`` holds the last state, action
#: and observation together, which is the smallest register from which the
#: hidden state can be read at all (``X' = X + a + 5Y`` fixes ``Y``).
REGISTERS: Dict[str, int] = {"low-bits": 2, "observation": 3, "triple": 7}
DEFAULT_REGISTER = "low-bits"
#: The length of every action sequence the tables are built and scored on.
WALK = 4


def _sequences() -> Tuple[Tuple[int, ...], ...]:
    """Every action sequence of length :data:`WALK`."""
    return tuple(tuple((s >> i) & 1 for i in range(WALK)) for s in range(1 << WALK))


def _counts(pairs: Sequence[Tuple[object, int]]) -> Dict[object, List[int]]:
    """Outcome counts per key: a list of :data:`VISIBLE` integers."""
    table: Dict[object, List[int]] = {}
    for key, out in pairs:
        row = table.setdefault(key, [0] * VISIBLE)
        row[out] += 1
    return table


def _predict(table: Mapping[object, Sequence[int]], key: object) -> int:
    """The most frequent outcome, the lowest state on a tie (declared)."""
    row = table.get(key)
    if not row:
        return 0
    best = 0
    for value in range(1, len(row)):
        if row[value] > row[best]:
            best = value
    return best


class _Stream:
    """A seeded 64-bit integer stream, for the random probe and nothing else.

    It is a generator, not a library: the random probe needs a bit it cannot
    choose, and `random` is on the list D7 scans for.  One bit per call.
    """

    _MASK = (1 << 64) - 1

    def __init__(self, seed: int) -> None:
        self.state = seed & self._MASK

    def bit(self) -> int:
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) & self._MASK
        return self.state >> 63


def _memory_next(h: int, x: int, a: int, x2: int, register: str) -> int:
    """One tick of the memory register named ``register``."""
    if register == "low-bits":
        return ((h << 1) | (x2 & 1)) & (MEMORY_STATES - 1)
    if register == "observation":
        return x2
    if register == "triple":
        return ((x << 1 | a) << VISIBLE_BITS) | x2
    raise ValueError(f"_memory_next: unknown register {register!r}")


def _tables(rules: Sequence[Rule], step,
            register: str = DEFAULT_REGISTER) -> Dict[str, Dict[object, List[int]]]:
    """The four tables, built from ``rules`` alone."""
    none: List[Tuple[object, int]] = []
    mem: List[Tuple[object, int]] = []
    hist: List[Tuple[object, int]] = []
    oracle: List[Tuple[object, int]] = []
    for rule in rules:
        for x0 in range(VISIBLE):
            for y0 in range(HIDDEN):
                for acts in _sequences():
                    x, y, h = x0, y0, 0
                    buf: Tuple[Tuple[int, int], ...] = ()
                    for a in acts:
                        x2, y2 = step(rule, x, y, a)
                        none.append(((x, a), x2))
                        mem.append(((x, a, h), x2))
                        hist.append(((a, buf), x2))
                        oracle.append(((x, y, a), x2))
                        h = _memory_next(h, x, a, x2, register)
                        buf = (buf + ((x, a),))[-HISTORY:]
                        x, y = x2, y2
    return {"no memory": _counts(none), "memory": _counts(mem),
            "history": _counts(hist), "oracle": _counts(oracle)}


def _score(rules: Sequence[Rule], step,
           tables: Mapping[str, Mapping[object, Sequence[int]]],
           register: str = DEFAULT_REGISTER) -> Dict[str, Tuple[int, int]]:
    """``(hits, total)`` of each system on ``rules``."""
    hits = {name: 0 for name in tables}
    total = 0
    for rule in rules:
        for x0 in range(VISIBLE):
            for y0 in range(HIDDEN):
                for acts in _sequences():
                    x, y, h = x0, y0, 0
                    buf: Tuple[Tuple[int, int], ...] = ()
                    for a in acts:
                        x2, y2 = step(rule, x, y, a)
                        total += 1
                        if _predict(tables["no memory"], (x, a)) == x2:
                            hits["no memory"] += 1
                        if _predict(tables["memory"], (x, a, h)) == x2:
                            hits["memory"] += 1
                        if _predict(tables["history"], (a, buf)) == x2:
                            hits["history"] += 1
                        if _predict(tables["oracle"], (x, y, a)) == x2:
                            hits["oracle"] += 1
                        h = _memory_next(h, x, a, x2, register)
                        buf = (buf + ((x, a),))[-HISTORY:]
                        x, y = x2, y2
    return {name: (value, total) for name, value in hits.items()}


def _probes(rules: Sequence[Rule], tables: Mapping[str, Mapping[object, Sequence[int]]],
            *, chosen: bool, register: str = DEFAULT_REGISTER) -> Tuple[int, int]:
    """``(hits, total)`` of the memory table when one probe may be taken first.

    A **chosen** probe is the smallest action whose prediction under the memory
    table differs from the prediction under the no-memory table -- the action
    where having a memory changes the answer.  A **random** probe takes the
    first action of the control stream below, so both spend exactly one action.
    """
    hits = total = 0
    stream = _Stream(20261209)
    for rule in rules:
        for x0 in range(VISIBLE):
            for y0 in range(HIDDEN):
                for acts in _sequences():
                    x, y, h = x0, y0, 0
                    for a in acts:
                        if chosen:
                            probe = 0
                            for candidate in ACTIONS:
                                if (_predict(tables["memory"], (x, candidate, h))
                                        != _predict(tables["no memory"], (x, candidate))):
                                    probe = candidate
                                    break
                        else:
                            probe = stream.bit()
                        xp, yp = _step_probe(rule, x, y, probe)
                        h = _memory_next(h, x, probe, xp, register)
                        x2, y2 = _step_probe(rule, xp, yp, a)
                        total += 1
                        if _predict(tables["memory"], (xp, a, h)) == x2:
                            hits += 1
                        x, y = x2, y2
    return hits, total


def _step_probe(rule: Rule, x: int, y: int, a: int) -> Tuple[int, int]:
    """One tick of the hidden family, the probe included."""
    return hidden_next(rule, x, y, a)


@lru_cache(maxsize=8)
def measurement(register: str = DEFAULT_REGISTER) -> Dict[str, object]:
    """I3: the four systems on the held-out rules, and the probe as a fifth.

    Cached: the tables are built from the same 672 rules every time, so the
    figures do not move between calls and no caller should pay for them twice.

    Every figure is a :class:`~fractions.Fraction` of a counted number of
    predictions.  Nothing is sampled: the tables are built on the build rules
    and scored on the held-out ones, and the control is scored the same way.
    """
    if register not in REGISTERS:
        raise ValueError(f"measurement: unknown register {register!r}")
    build, held_out = split()
    hidden_step = lambda rule, x, y, a: hidden_next(rule, x, y, a)
    control_step = lambda rule, x, y, a: markov_next(x, y, a)
    tables = _tables(build, hidden_step, register)
    hidden = _score(held_out, hidden_step, tables, register)
    #  The control gets its own tables: its law is a different one, and scoring
    #  it against tables built on the hidden family would measure nothing.
    control = _score(held_out, control_step, _tables(build, control_step, register), register)
    chosen = _probes(held_out, tables, chosen=True, register=register)
    random = _probes(held_out, tables, chosen=False, register=register)

    def frac(pair: Tuple[int, int]) -> Fraction:
        return Fraction(pair[0], pair[1])

    figures = {name: frac(pair) for name, pair in hidden.items()}
    control_figures = {name: frac(pair) for name, pair in control.items()}
    gain = figures["memory"] - figures["no memory"]
    gain_hidden = gain > 0
    no_gain_control = control_figures["memory"] == control_figures["no memory"]
    beats_history = figures["memory"] >= figures["history"]
    conditions = {"gain on the hidden family": gain_hidden,
                  "no gain on the Markov control": no_gain_control,
                  "matches or beats the history buffer": beats_history}
    solvable = (figures["oracle"] == 1 and control_figures["oracle"] == 1
                and figures["no memory"] < figures["oracle"])
    return {
        "register": register,
        "memory_bits": REGISTERS[register],
        "memory_states": 1 << REGISTERS[register],
        "held_out_rules": len(held_out),
        "build_rules": len(build),
        "predictions": hidden["no memory"][1],
        "hidden": figures,
        "control": control_figures,
        "probe": {"chosen": frac(chosen), "random": frac(random)},
        "conditions": conditions,
        "gain": gain,
        "min_gain": MIN_GAIN,
        "meets_floor": gain >= MIN_GAIN,
        "probe_helps": frac(chosen) > frac(random),
        "solvable": solvable,
        "bar_met": bool(solvable and sum(1 for v in conditions.values() if v) >= 2
                        and gain >= MIN_GAIN),
    }


def _control_score(rules: Sequence[Rule], step, tables: Mapping[str, Mapping[object, Sequence[int]]],
                   register: str, mode: str) -> Tuple[int, int]:
    """The memory table under one of the study's two ablations.

    ``reset`` zeroes the register after every transition, so the table sees a
    memory that is always empty.  ``shuffle`` keeps the current observation and
    takes the history from a *different* walk of the same rule -- the same
    experiment with ``Y`` set to its other value -- so the observation is right
    and the history is wrong.
    """
    hits = total = 0
    for rule in rules:
        for x0 in range(VISIBLE):
            for y0 in range(HIDDEN):
                for acts in _sequences():
                    x, y = x0, y0
                    xs, ys, hs = x0, (y0 + 1) % HIDDEN, 0
                    for a in acts:
                        x2, y2 = step(rule, x, y, a)
                        sx2, sy2 = step(rule, xs, ys, a)
                        total += 1
                        key_h = 0 if mode == "reset" else hs
                        if _predict(tables["memory"], (x, a, key_h)) == x2:
                            hits += 1
                        hs = _memory_next(hs, xs, a, sx2, register)
                        x, y = x2, y2
                        xs, ys = sx2, sy2
    return hits, total


def controls(register: str = "triple") -> Dict[str, object]:
    """The two ablations the study declares, on ``register``.

    A gain that survives a zeroed memory is capacity, not memory, and a gain
    that survives a falsified history is not a statement about hidden state.
    """
    build, held_out = split()
    step = hidden_next
    tables = _tables(build, step, register)
    reset = _control_score(held_out, step, tables, register, "reset")
    shuffle = _control_score(held_out, step, tables, register, "shuffle")
    base = measurement(register)
    figures = {"no memory": base["hidden"]["no memory"], "memory": base["hidden"]["memory"]}
    reset_figure = Fraction(reset[0], reset[1])
    shuffle_figure = Fraction(shuffle[0], shuffle[1])
    return {
        "register": register,
        "memory": figures["memory"],
        "no memory": figures["no memory"],
        "reset": reset_figure,
        "shuffle": shuffle_figure,
        "gain": figures["memory"] - figures["no memory"],
        "gain_after_reset": reset_figure - figures["no memory"],
        "gain_after_shuffle": shuffle_figure - figures["no memory"],
    }


def controls_report(register: str = "triple") -> str:
    """The two ablations as a short table."""
    c = controls(register)
    lines = [f"hidden-memory ablations, register {register}",
             f"  no memory            {c['no memory']}",
             f"  memory               {c['memory']}   (gain {c['gain']})",
             f"  memory reset         {c['reset']}   (gain {c['gain_after_reset']})",
             f"  history shuffled     {c['shuffle']}   (gain {c['gain_after_shuffle']})"]
    return "\n".join(lines)


def measurement_report(register: str = DEFAULT_REGISTER) -> str:
    """The I3 figures as a short table of exact fractions."""
    m = measurement(register)
    hidden = m["hidden"]
    control = m["control"]
    lines = [f"hidden-memory measurement, register {register} "
             f"({m['memory_bits']} bits), held-out rules",
             f"  rules                {m['build_rules']} build, {m['held_out_rules']} held out",
             f"  predictions          {m['predictions']}",
             "  system               hidden family        Markov control"]
    for name in ("no memory", "memory", "history", "oracle"):
        lines.append(f"  {name:<20} {str(hidden[name]):<20} {str(control[name])}")
    lines.append(f"  probe                chosen {m['probe']['chosen']}, random {m['probe']['random']}")
    for name, held in m["conditions"].items():
        lines.append(f"  {name:<32} {held}")
    lines.append(f"  gain                 {m['gain']}  (floor {m['min_gain']}, "
                 f"{'met' if m['meets_floor'] else 'not met'})")
    lines.append(f"  solvable             {m['solvable']}")
    lines.append(f"  bar met              {m['bar_met']}")
    return "\n".join(lines)
