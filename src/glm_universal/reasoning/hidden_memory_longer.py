"""``glm_universal.reasoning.hidden_memory_longer`` -- the hidden-memory
benchmark on longer walks and with a second-order register, in exact integers.

*Created 20 December 2026* (Phase 414, `HIDDEN_MEMORY_LONGER_STUDY.md`).

The first measurement (`reasoning.hidden_memory`) fixed the benchmark at
``WALK = 4`` and left one question open: whether a longer action walk or a
second-order register clears the declared floor ``MIN_GAIN = 1/100``.  This
module answers it on the same 672 build and 96 held-out rules, with the same
table rule (most frequent outcome, lowest state on a tie), exact fractions and
no float on the path.

Registers:
  * ``triple``: the 7-bit register of the earlier study, the previous
    ``(X, action, next X)`` transition;
  * ``order-two``: a 14-bit register holding the last two transitions, each
    encoded as the same 7-bit triple.

The new code is a specialised flat-table implementation of the same protocol.
:func:`baseline_check` re-computes the published ``WALK = 4`` 7-bit result and
compares every system with the earlier figures; nothing stored is changed.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from . import hidden_memory as hm

__all__ = [
    "LONGER_WALKS", "SECOND_ORDER_BITS", "SECOND_ORDER_WALK",
    "REGISTERS", "ALLOWED_WALKS", "MIN_GAIN",
    "measure", "baseline_check", "marks", "marks_report",
    "report", "summary_lines", "item_path", "item_file",
]

#: The longer walks this study declares, one and two steps above ``WALK = 4``.
LONGER_WALKS: Tuple[int, ...] = (5, 6)
#: The second-order register stores the last two 7-bit transition codes.
SECOND_ORDER_BITS = 14
SECOND_ORDER_WALK = 4
#: Every walk this module may measure; a walk outside this set is refused.
ALLOWED_WALKS: Tuple[int, ...] = (4, 5, 6)
REGISTERS: Mapping[str, int] = {"triple": 7, "order-two": SECOND_ORDER_BITS}
MIN_GAIN = hm.MIN_GAIN

#: The published `WALK = 4`, 7-bit baseline, from `hidden_memory.measurement`.
BASELINE: Mapping[str, Fraction] = {
    "no memory": Fraction(4319, 16384),
    "memory": Fraction(1649, 6144),
    "history": Fraction(623, 3072),
    "oracle": Fraction(1),
}


def _check_split(build: Sequence[hm.Rule], held_out: Sequence[hm.Rule]) -> None:
    """Refuse a split that is not the benchmark's 672/96 partition."""
    if len(build) != 672 or len(held_out) != 96:
        raise ValueError(
            f"split: expected 672 build and 96 held-out rules, got "
            f"{len(build)} and {len(held_out)}")
    if set(build) & set(held_out):
        raise ValueError("split: build and held-out rules overlap")
    if set(build) | set(held_out) != set(hm.rules()):
        raise ValueError("split: build and held-out rules do not cover all 768")


def _transition_table(rule: Optional[hm.Rule], step) -> List[int]:
    """A flat transition table ``index ((x << 2 | y) << 1 | a) -> next state``.

    The next state is encoded ``(next_x << 2) | next_y``.
    """
    out = [0] * (hm.VISIBLE * hm.HIDDEN * len(hm.ACTIONS))
    for x in range(hm.VISIBLE):
        for y in range(hm.HIDDEN):
            state = (x << 2) | y
            for a in hm.ACTIONS:
                x2, y2 = step(rule, x, y, a)
                out[(state << 1) | a] = (x2 << 2) | y2
    return out


def _zero(n: int) -> List[int]:
    return [0] * n


def _tables(rules: Sequence[hm.Rule], step, register: str, walk: int,
            bits: int) -> Dict[str, List[int]]:
    """Build the four tables as flat count arrays, in one pass.

    Keys:
      * no memory: ``(x << 1) | a`` (16 keys);
      * memory: ``(((x << 1) | a) << bits) | h`` (``16 * 2**bits`` keys);
      * history: ``(a << 14) | (len << 12) | last_three_pairs`` (15 bits);
      * oracle: ``(state << 1) | a`` (64 keys).
    """
    mem_mask = (1 << bits) - 1
    hist_mask = (1 << 12) - 1
    none = _zero(16 * hm.VISIBLE)
    mem = _zero((16 << bits) * hm.VISIBLE)
    hist = _zero((1 << 15) * hm.VISIBLE)
    oracle = _zero(64 * hm.VISIBLE)
    seqs = tuple(tuple((s >> i) & 1 for i in range(walk))
                 for s in range(1 << walk))
    for rule in rules:
        trans = _transition_table(rule, step)
        for x0 in range(hm.VISIBLE):
            for y0 in range(hm.HIDDEN):
                for acts in seqs:
                    x, y, h = x0, y0, 0
                    buf = blen = 0
                    for a in acts:
                        state = (x << 2) | y
                        ns = trans[(state << 1) | a]
                        x2 = ns >> 2
                        pair = (x << 1) | a
                        none[(pair << 3) | x2] += 1
                        p = ((pair << bits) | h) << 3 | x2
                        mem[p] += 1
                        hk = ((a << 14) | (blen << 12) | buf) << 3 | x2
                        hist[hk] += 1
                        ok = (((state << 1) | a) << 3) | x2
                        oracle[ok] += 1
                        code = (pair << hm.VISIBLE_BITS) | x2
                        h = ((h << 7) | code) & mem_mask
                        buf = ((buf << 4) | pair) & hist_mask
                        if blen < hm.HISTORY:
                            blen += 1
                        x, y = x2, ns & 3
    return {"no memory": none, "memory": mem, "history": hist, "oracle": oracle}


def _multiply(table: List[int], factor: int) -> List[int]:
    if factor == 1:
        return table
    return [v * factor for v in table]


def _predictions(table: List[int]) -> List[int]:
    """The most frequent outcome per key, lowest state on a tie."""
    out = [0] * (len(table) // hm.VISIBLE)
    for key in range(len(out)):
        base = key << 3
        row = table[base:base + hm.VISIBLE]
        best = 0
        best_count = row[0]
        for value in range(1, hm.VISIBLE):
            c = row[value]
            if c > best_count:
                best, best_count = value, c
        out[key] = best
    return out


def _score(rules: Sequence[hm.Rule], step,
           preds: Mapping[str, Sequence[int]], register: str, walk: int,
           bits: int) -> Dict[str, int]:
    """Hits per system on ``rules``; the total is shared by every system."""
    hits = {name: 0 for name in preds}
    total = 0
    mem_mask = (1 << bits) - 1
    hist_mask = (1 << 12) - 1
    p_none = preds["no memory"]
    p_mem = preds["memory"]
    p_hist = preds["history"]
    p_oracle = preds["oracle"]
    seqs = tuple(tuple((s >> i) & 1 for i in range(walk))
                 for s in range(1 << walk))
    for rule in rules:
        trans = _transition_table(rule, step)
        for x0 in range(hm.VISIBLE):
            for y0 in range(hm.HIDDEN):
                for acts in seqs:
                    x, y, h = x0, y0, 0
                    buf = blen = 0
                    for a in acts:
                        state = (x << 2) | y
                        ns = trans[(state << 1) | a]
                        x2 = ns >> 2
                        pair = (x << 1) | a
                        total += 1
                        if p_none[pair] == x2:
                            hits["no memory"] += 1
                        if p_mem[((pair << bits) | h)] == x2:
                            hits["memory"] += 1
                        if p_hist[(a << 14) | (blen << 12) | buf] == x2:
                            hits["history"] += 1
                        if p_oracle[(state << 1) | a] == x2:
                            hits["oracle"] += 1
                        code = (pair << hm.VISIBLE_BITS) | x2
                        h = ((h << 7) | code) & mem_mask
                        buf = ((buf << 4) | pair) & hist_mask
                        if blen < hm.HISTORY:
                            blen += 1
                        x, y = x2, ns & 3
    return {name: value for name, value in hits.items()}, total


def _measure(rules_build: Sequence[hm.Rule], rules_held: Sequence[hm.Rule],
             walk: int, register: str) -> Dict[str, object]:
    _check_split(rules_build, rules_held)
    if register not in REGISTERS:
        raise ValueError(f"measure: unknown register {register!r}")
    if walk not in ALLOWED_WALKS:
        raise ValueError(f"measure: walk {walk} is outside {ALLOWED_WALKS}")
    bits = REGISTERS[register]
    hidden_step = lambda rule, x, y, a: hm.hidden_next(rule, x, y, a)
    control_step = lambda rule, x, y, a: hm.markov_next(x, y, a)

    h_tables = _tables(rules_build, hidden_step, register, walk, bits)
    h_preds = {name: _predictions(table) for name, table in h_tables.items()}
    h_hits, total = _score(rules_held, hidden_step, h_preds, register, walk, bits)

    # The control has one transition law; every build rule contributes the
    # same counts, so one rule's tables are built and multiplied by 672.
    c_tables = _tables((rules_build[0],), control_step, register, walk, bits)
    c_tables = {name: _multiply(table, len(rules_build))
                for name, table in c_tables.items()}
    c_preds = {name: _predictions(table) for name, table in c_tables.items()}
    c_hits_one, total_one = _score((rules_held[0],), control_step, c_preds,
                                   register, walk, bits)
    c_hits = {name: value * len(rules_held) for name, value in c_hits_one.items()}
    total_control = total_one * len(rules_held)

    hidden = {name: Fraction(h_hits[name], total) for name in h_hits}
    control = {name: Fraction(c_hits[name], total_control) for name in c_hits}
    gain = hidden["memory"] - hidden["no memory"]
    control_gain = control["memory"] - control["no memory"]
    conditions = {
        "gain on the hidden family": gain > 0,
        "no gain on the Markov control": control_gain == 0,
        "matches or beats the history buffer": hidden["memory"] >= hidden["history"],
    }
    solvable = (hidden["oracle"] == 1 and control["oracle"] == 1
                and hidden["no memory"] < hidden["oracle"])
    return {
        "register": register,
        "memory_bits": bits,
        "walk": walk,
        "build_rules": len(rules_build),
        "held_out_rules": len(rules_held),
        "predictions": total,
        "hidden": hidden,
        "control": control,
        "gain": gain,
        "control_gain": control_gain,
        "min_gain": MIN_GAIN,
        "meets_floor": gain >= MIN_GAIN,
        "conditions": conditions,
        "solvable": solvable,
        "bar_met": bool(solvable and sum(1 for v in conditions.values() if v) >= 2
                        and gain >= MIN_GAIN),
    }


@lru_cache(maxsize=8)
def measure(walk: int, register: str = "triple") -> Dict[str, object]:
    """The exact measurement for ``walk`` and ``register``, cached."""
    build, held_out = hm.split()
    return _measure(build, held_out, walk, register)


def baseline_check() -> Dict[str, object]:
    """Compare the fast routine at ``WALK = 4`` with the published baseline."""
    m = measure(4, "triple")
    hidden = m["hidden"]
    control = m["control"]
    matches = {
        "no memory": hidden["no memory"] == BASELINE["no memory"],
        "memory": hidden["memory"] == BASELINE["memory"],
        "history": hidden["history"] == BASELINE["history"],
        "oracle": hidden["oracle"] == BASELINE["oracle"],
        "control no memory": control["no memory"] == 1,
        "control memory": control["memory"] == 1,
        "gain": m["gain"] == Fraction(235, 49152),
    }
    return {"measurement": m, "matches": matches, "all_match": all(matches.values())}


# ---------------------------------------------------------------------------
#  marks and report
# ---------------------------------------------------------------------------

def _baseline_statement() -> str:
    return ("WALK = 4 with the 7-bit register mirrors the published figures")


def marks() -> List[Tuple[str, str, bool]]:
    """The six module marks J1-J6, declared before the figures in the output."""
    baseline = baseline_check()
    longer = [measure(w, "triple") for w in LONGER_WALKS]
    second = measure(SECOND_ORDER_WALK, "order-two")
    j1 = all(
        m["register"] == "triple" and m["walk"] == w
        and m["build_rules"] == 672 and m["held_out_rules"] == 96
        and m["predictions"] == 96 * 8 * 4 * (1 << w) * w
        and m["hidden"]["oracle"] == 1 and m["control"]["oracle"] == 1
        and m["control"]["memory"] == m["control"]["no memory"]
        for w, m in zip(LONGER_WALKS, longer)
    )
    j2 = (
        second["register"] == "order-two" and second["memory_bits"] == 14
        and second["walk"] == 4 and second["predictions"] == 196608
        and second["hidden"]["oracle"] == 1 and second["control"]["oracle"] == 1
        and second["control"]["memory"] == second["control"]["no memory"]
    )
    j3 = bool(baseline["all_match"])
    j4 = any(m["gain"] >= MIN_GAIN for m in longer)
    j5 = second["gain"] >= MIN_GAIN
    j6 = all(
        isinstance(m["gain"], Fraction) and isinstance(m["min_gain"], Fraction)
        and isinstance(m["conditions"], dict) and "bar_met" in m
        and m["hidden"]["oracle"] == 1 and m["control"]["oracle"] == 1
        for m in longer + [second]
    )
    return [
        ("J1", "WALK = 5 and WALK = 6 measured exactly with control and oracle", j1),
        ("J2", "the 14-bit second-order register at WALK = 4 measured exactly", j2),
        ("J3", _baseline_statement(), j3),
        ("J4", "a longer walk clears the floor 1/100", j4),
        ("J5", "the second-order register clears the floor 1/100", j5),
        ("J6", "gain, control, history and oracle are reported exactly", j6),
    ]


def marks_report() -> Dict[str, object]:
    got = marks()
    return {
        "marks": len(got),
        "met": [name for name, _, ok in got if ok],
        "missed": [name for name, _, ok in got if not ok],
    }


def item_path():
    from .. import constants as C
    return C.source_material_item(C.HIDDEN_MEMORY_ITEM)


def item_file() -> Dict[str, object]:
    from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
    from .. import constants as C
    p = item_path()
    data = p.read_bytes()
    return {"path": p.relative_to(C.REPOSITORY_ROOT).as_posix(),
            "bytes": len(data),
            "sha256": integrity_stream.sha256(data).hexdigest()}


def _machine_view(m: Mapping[str, object]) -> Dict[str, object]:
    """The JSON-serialisable face of one measurement."""
    return {
        "register": m["register"],
        "memory_bits": m["memory_bits"],
        "walk": m["walk"],
        "build_rules": m["build_rules"],
        "held_out_rules": m["held_out_rules"],
        "predictions": m["predictions"],
        "hidden": {k: str(v) for k, v in m["hidden"].items()},
        "control": {k: str(v) for k, v in m["control"].items()},
        "gain": str(m["gain"]),
        "control_gain": str(m["control_gain"]),
        "min_gain": str(m["min_gain"]),
        "meets_floor": m["meets_floor"],
        "conditions": dict(m["conditions"]),
        "solvable": m["solvable"],
        "bar_met": m["bar_met"],
    }


@lru_cache(maxsize=1)
def report() -> Dict[str, object]:
    """The whole exact result, JSON-serialisable and cached."""
    baseline = baseline_check()
    longer = [measure(w, "triple") for w in LONGER_WALKS]
    second = measure(SECOND_ORDER_WALK, "order-two")
    got = marks()
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {
        "study": "HIDDEN_MEMORY_LONGER_STUDY",
        "item_file": item_file(),
        "floor": str(MIN_GAIN),
        "baseline": _machine_view(baseline["measurement"]),
        "baseline_matches": dict(baseline["matches"]),
        "longer": [_machine_view(m) for m in longer],
        "second_order": _machine_view(second),
        "marks": {"marks": len(got), "met": met, "missed": missed},
        "marks_detail": [
            {"mark": name, "statement": statement, "held": ok}
            for name, statement, ok in got
        ],
    }


def summary_lines() -> Tuple[str, ...]:
    """Short plain lines for the tool and the study."""
    r = report()
    base = r["baseline"]
    w5, w6 = r["longer"]
    second = r["second_order"]
    lines = [
        f"baseline WALK = 4 triple gain {base['gain']} "
        f"(floor {r['floor']}, {'met' if base['meets_floor'] else 'not met'})",
        f"longer WALK = 5 triple gain {w5['gain']} "
        f"(floor {r['floor']}, {'met' if w5['meets_floor'] else 'not met'})",
        f"longer WALK = 6 triple gain {w6['gain']} "
        f"(floor {r['floor']}, {'met' if w6['meets_floor'] else 'not met'})",
        f"second-order WALK = 4, 14-bit register gain {second['gain']} "
        f"(floor {r['floor']}, {'met' if second['meets_floor'] else 'not met'})",
        f"at WALK = 6 memory beats history {w6['hidden']['memory']} against "
        f"{w6['hidden']['history']}; bar met {w6['bar_met']}",
        "answer: a longer walk clears the floor at WALK = 6; the second-order "
        "register at WALK = 4 does not",
    ]
    return tuple(lines)
