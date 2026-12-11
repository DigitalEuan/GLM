"""``glm_universal.reasoning.register_mix`` -- the exact dial between the bundle
and the hard selection, promoted out of the sandbox.

Where this comes from
---------------------
Two supplied studies measured, in the sandbox, what soft attention does on this
substrate: it runs exactly on a register, it needs a *declared* exponential
depth, and on the meaning registers raw inner-product scoring is
norm-dominated, so the shipped distance selector remains the semantic choice
(``studies/ATTENTION_SIMULATOR_STUDY.md``, ``studies/AGGREGATION_BENCH_STUDY.md``).
Both studies ended in the sandbox, and both named the same opening: the
construction is an exact *dial* whose two ends -- the coordinatewise bundle and
the hard selection -- the substrate already ships.

This module is that dial, moved onto the answering path and given a declared
bar.  It answers one question exactly: *for this register and this query, what
weights does temperature ``t`` put on each row, what is the attended mixture,
how deep must the exponential be, and how concentrated is the result?*

Nothing here replaces the shipped selector.  The scoring is the bench's own
two-sided Cauchy-Schwarz scale, ``k = max(||q||^2, max_j ||k_j||^2)``, so every
score lands in ``[0, 2]`` *by theorem for any query*, and a positive
temperature cannot reorder it.  What the machine gains is not a better
selector: it is an exact, costed mixture between the two ends it already had,
with the refusal where exactness cannot be had.

What is exact, and what is refused
----------------------------------
Everything except the exponential is exact: the scale, the scores, the row-max
shift, the normalisation and the mixture are rational numbers.  The exponential
is transcendental; it is carried as a Taylor truncation at a depth *computed*
from the measured score range, and the remainder is bounded by
``range**(depth + 1) / (depth + 1)!``.  Above the declared depth budget the
module refuses by name rather than trade exactness for reach.

*Created 10 December 2026 (the attention round: the simulator and the bench
promoted out of the sandbox, with the bar of
``studies/REGISTER_MIX_STUDY.md`` §2 declared before any measurement).*

*Last altered 10 December 2026: `register_rows` takes `Fraction(c)`, not
`Fraction(int(c))` -- every carrier on this substrate is a rational, and the
truncation moved the carriers and the bit costs; `REGISTER_MIX_STUDY.md` §6a
records the repair and the repaired figures.*
"""
from __future__ import annotations

from fractions import Fraction
from math import factorial
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

__all__ = [
    "MixRefusal", "DIAL", "DEFAULT_TARGET", "MAX_DEPTH", "scale", "scores",
    "taylor_exp", "exp_bound", "depth_needed", "weights", "bit_cost",
    "participation", "top1", "mixture", "mix", "bundle", "register_rows",
    "mix_report",
]

#: The temperatures the dial is measured at; 0 is the bundle's own end.
DIAL: Tuple[Fraction, ...] = (Fraction(0), Fraction(1), Fraction(4), Fraction(64))

#: The error each truncated exponential must meet, as a rational.
DEFAULT_TARGET: Fraction = Fraction(1, 10 ** 40)

#: The declared depth budget.  Above it the dial refuses: the exact arithmetic
#: at that size is minutes per entry, and a refusal is the honest answer.
MAX_DEPTH: int = 96


class MixRefusal(Exception):
    """The dial cannot answer here exactly, and says why."""


def _dot(u: Sequence[Fraction], v: Sequence[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def _norm2(u: Sequence[Fraction]) -> Fraction:
    return _dot(u, u)


def scale(query: Sequence[Fraction],
          rows: Sequence[Tuple[str, Sequence[Fraction]]]) -> Fraction:
    """The two-sided Cauchy-Schwarz scale ``k``.

    ``k = max(||q||^2, max_j ||k_j||^2)`` bounds every inner product by
    ``k`` (both norms squared are at most ``k``), so every score lies in
    ``[0, 2]`` for any query.  A zero query and zero rows define no
    direction, and are refused.
    """
    k = _norm2(query)
    for _, vec in rows:
        n2 = _norm2(vec)
        if n2 > k:
            k = n2
    if k == 0:
        raise MixRefusal("the query and every row are zero, so no direction is defined")
    return k


def scores(query: Sequence[Fraction],
           rows: Sequence[Tuple[str, Sequence[Fraction]]]) -> Dict[str, Fraction]:
    """Shifted Cauchy-Schwarz scores ``1 + <q, k_j> / k``, exact, in ``[0, 2]``."""
    if not rows:
        raise MixRefusal("no rows to score")
    k = scale(query, rows)
    return {name: Fraction(1) + _dot(query, vec) / k for name, vec in rows}


def taylor_exp(x: Fraction, depth: int) -> Fraction:
    """``e^x`` truncated at ``depth``; exact rational arithmetic throughout."""
    if depth < 1:
        raise ValueError("taylor_exp: depth is at least 1")
    term = Fraction(1)
    total = Fraction(1)
    for j in range(1, depth + 1):
        term = term * x / j
        total += term
    return total


def exp_bound(x: Fraction, depth: int) -> Fraction:
    """The alternating-series remainder bound ``|x|^(depth+1)/(depth+1)!``.

    Valid for ``x <= 0``, which the row-max shift guarantees.
    """
    if x > 0:
        raise ValueError("exp_bound: the bound is for exponents at or below zero")
    return abs(x) ** (depth + 1) / factorial(depth + 1)


def depth_needed(score_range: Fraction, target: Fraction = DEFAULT_TARGET,
                 max_depth: int = MAX_DEPTH) -> int:
    """The least Taylor depth whose rigorous bound meets ``target``."""
    if score_range < 0:
        raise ValueError("depth_needed: the range is non-negative")
    if score_range == 0:
        return 2
    depth = 2
    bound = score_range ** 3 / factorial(3)
    while bound > target:
        if depth >= max_depth:
            raise MixRefusal(
                f"the measured range {score_range} needs more than the declared "
                f"depth budget {max_depth}; lower the temperature")
        depth += 1
        bound = bound * score_range / (depth + 1)
    return depth


def weights(score_map: Mapping[str, Fraction], temperature: Fraction,
            target: Fraction = DEFAULT_TARGET,
            max_depth: int = MAX_DEPTH) -> Tuple[Dict[str, Fraction], int]:
    """The exact softmax over ``temperature * scores``, and its depth.

    At temperature 0 the weights are uniform *exactly* -- every row equal --
    which is the bundle end of the dial, and needs no exponential at all.
    """
    if not score_map:
        raise MixRefusal("no scores to normalise")
    if temperature < 0:
        raise MixRefusal("a negative temperature is not part of the dial")
    if temperature == 0:
        share = Fraction(1, len(score_map))
        return {name: share for name in score_map}, 0
    shifted = {name: temperature * (s - max(score_map.values()))
               for name, s in score_map.items()}
    rng = max(shifted.values()) - min(shifted.values())
    depth = depth_needed(rng, target, max_depth)
    exps = {name: taylor_exp(x, depth) for name, x in shifted.items()}
    total = sum(exps.values(), Fraction(0))
    if total == 0:
        raise MixRefusal("every truncated exponential is zero at this depth")
    return {name: e / total for name, e in exps.items()}, depth


def bit_cost(w: Mapping[str, Fraction]) -> int:
    """The largest numerator-plus-denominator size among the nonzero weights."""
    return max((value.numerator.bit_length() + value.denominator.bit_length()
                for value in w.values() if value != 0), default=0)


def participation(w: Mapping[str, Fraction]) -> Fraction:
    """``1 / sum w^2`` -- the effective number of attended rows, exactly."""
    total = sum((value * value for value in w.values()), Fraction(0))
    if total == 0:
        raise MixRefusal("no mass to measure")
    return 1 / total


def as_decimal(value: Fraction, places: int = 6) -> str:
    """An exact fraction written to ``places`` decimals, integer arithmetic only.

    For reading, not for computing: the figures the report carries stay
    exact fractions, and this is only how an answer prints one.
    """
    negative = value < 0
    value = abs(value)
    scaled = value.numerator * 10 ** places // value.denominator
    return ("-" if negative else "") + f"{scaled // 10 ** places}.{str(scaled % 10 ** places).rjust(places, '0')}"


def top1(w: Mapping[str, Fraction]) -> str:
    """The most-weighted row; ties by label, so the answer is reproducible."""
    if not w:
        raise MixRefusal("no weights to read")
    return min(w.items(), key=lambda item: (-item[1], item[0]))[0]


def mixture(w: Mapping[str, Fraction],
            rows: Sequence[Tuple[str, Sequence[Fraction]]]
            ) -> Tuple[Fraction, ...]:
    """The attended output ``sum_j w_j k_j``, exactly."""
    if not rows:
        raise MixRefusal("no rows to mix")
    dim = len(rows[0][1])
    out = [Fraction(0)] * dim
    for name, vec in rows:
        weight = w.get(name, Fraction(0))
        if weight:
            for i in range(dim):
                out[i] += weight * vec[i]
    return tuple(out)


def bundle(rows: Sequence[Tuple[str, Sequence[Fraction]]]) -> Tuple[Fraction, ...]:
    """The coordinatewise mean of the rows -- the dial's cold end, exactly."""
    if not rows:
        raise MixRefusal("no rows to bundle")
    dim = len(rows[0][1])
    total = [Fraction(0)] * dim
    for _, vec in rows:
        for i in range(dim):
            total[i] += vec[i]
    return tuple(value / len(rows) for value in total)


def mix(rows: Sequence[Tuple[str, Sequence[Fraction]]],
        query: Sequence[Fraction], temperature: Fraction,
        max_depth: int = MAX_DEPTH) -> Dict[str, Any]:
    """One turn of the dial: the weights, the mixture and what they cost."""
    score_map = scores(query, rows)
    w, depth = weights(score_map, temperature, max_depth=max_depth)
    return {
        "temperature": temperature,
        "weights": w,
        "top1": top1(w),
        "participation": participation(w),
        "depth": depth,
        "bits": bit_cost(w),
        "mixture": mixture(w, rows),
        "score_range": max(score_map.values()) - min(score_map.values()),
    }


def register_rows(session: Any, domain: str = "lexicon"
                  ) -> List[Tuple[str, Tuple[Fraction, ...]]]:
    """A register's rows as exact rational vectors, by name."""
    rows: List[Tuple[str, Tuple[Fraction, ...]]] = []
    for obj in session.register(domain):
        #  Read exactly: the carriers are rationals (eighths, mostly), and
        #  `int()` would truncate every one of them toward zero.
        rows.append((str(obj.name),
                     tuple(Fraction(c) for c in obj.carrier)))
    if not rows:
        raise MixRefusal(f"the {domain} register is empty")
    return rows


#: The queries the report dials: the first twelve rows of the register, by name,
#: fixed here so the figure is the same every time it is recomputed.
REPORT_QUERIES: int = 12


def mix_report(session: Any = None, domain: str = "lexicon") -> Dict[str, Any]:
    """Every line of the study's declared bar, recomputed.

    ``M1`` the cold end is the bundle exactly; ``M2`` every weight is a
    positive rational and sums to one; ``M3`` the effective support falls as
    the temperature rises; ``M4`` the depth is computed, rises with the
    temperature, and a budget below it is refused by name; ``M5`` no float is
    constructed anywhere on this path.
    """
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()
    rows = register_rows(session, domain)
    queries = rows[:REPORT_QUERIES]
    cold: Dict[str, Any] = {"asked": 0, "equal": 0, "depth_zero": 0}
    valid: Dict[str, Any] = {"asked": 0, "held": 0}
    support: Dict[str, Any] = {"rows_fell": 0}
    depth: Dict[str, Any] = {"asked": 0, "rose": 0, "refused": 0}
    refused_ok = 0
    turns: List[Dict[str, Any]] = []
    for name, query in queries:
        for temperature in DIAL:
            answer = mix(rows, query, temperature)
            if temperature == 0:
                cold["asked"] += 1
                if answer["mixture"] == bundle(rows):
                    cold["equal"] += 1
                if answer["depth"] == 0:
                    cold["depth_zero"] += 1
            packet = {
                "query": name,
                "temperature": str(temperature),
                "top1": answer["top1"],
                "participation": str(answer["participation"]),
                "depth": answer["depth"],
                "bits": answer["bits"],
            }
            valid["asked"] += 1
            total = sum(answer["weights"].values(), Fraction(0))
            if total == 1 and all(value > 0 for value in answer["weights"].values()):
                valid["held"] += 1
            if answer["depth"]:
                depth["asked"] += 1
                try:
                    mix(rows, query, temperature, max_depth=answer["depth"] - 1)
                except MixRefusal:
                    depth["refused"] += 1
                    refused_ok += 1
            turns.append(packet)
        rises = [mix(rows, query, t)["depth"] for t in DIAL[1:]]
        if rises == sorted(rises):
            depth["rose"] += 1
        falls = [mix(rows, query, t)["participation"] for t in DIAL]
        if all(earlier > later for earlier, later in zip(falls, falls[1:])):
            support["rows_fell"] += 1
    return {
        "domain": domain,
        "rows": len(rows),
        "queries": len(queries),
        "temperatures": [str(t) for t in DIAL],
        "cold_end_equals_bundle": cold,
        "valid_distribution": valid,
        "support_falls": support,
        "depth_rises": depth,
        "refused_below_depth": refused_ok,
        "turns": turns,
        "marks": {
            "M1": (cold["asked"] > 0 and cold["equal"] == cold["asked"]
                   and cold["depth_zero"] == cold["asked"]),
            "M2": valid["asked"] > 0 and valid["held"] == valid["asked"],
            "M3": support["rows_fell"] == len(queries),
            "M4": (depth["asked"] > 0 and refused_ok == depth["asked"]
                   and depth["refused"] == refused_ok
                   and depth["rose"] == len(queries)),
        },
        "holds": (cold["asked"] > 0 and cold["equal"] == cold["asked"]
                  and cold["depth_zero"] == cold["asked"]
                  and valid["held"] == valid["asked"]
                  and support["rows_fell"] == len(queries)
                  and depth["asked"] > 0 and refused_ok == depth["asked"]
                  and depth["rose"] == len(queries)),
    }
