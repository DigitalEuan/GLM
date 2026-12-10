"""``glm_universal.reasoning.exact_arithmetic`` -- the supplied battery's exact engine.

The exact branch of the Exact-Arithmetic Visibility Study's 250-step battery
(``source_material/ToDo/exact_arithmetic_study``, taken through the intake,
D22): fifteen cases over five domains -- the logistic map, the Henon map,
gradient descent on a quadratic, the two-strategy replicator and a 1-D
conservative diffusion -- stepped in :class:`fractions.Fraction` arithmetic
under a denominator-bit cap.  Every value is a rational and every comparison
is exact (D7); the cap is the window inside which the study's certificates are
claimed, and passing it ends the exact branch at a recorded step rather than
silently rounding.

This module is the **engine only**: the cases, their parameters, one exact
step per domain, the denominator book and the run.  The nine decisions of
``studies/EXACT_ARITHMETIC_STUDY.md`` §4 are read from those runs by the round
that measures §8, and the query kind that serves them is that round's work;
both take the engine from here, so the test and the query kind share one copy
of it rather than each carrying its own.

The cases are the supplied runner's ``CASES`` table, transcribed.  They are
not the item: ``tests/test_exact_arithmetic.py`` checks this table against the
battery's stored ``results_250/summary.json`` case for case -- domain, case
name and every input -- so a transcription that drifts from the supplied run
fails a test rather than quietly changing the window.

*Last altered 6 December 2026 (the four decision predicates -- ``regime``,
``certificate``, ``conserved``, ``absorbing`` -- and ``case``, which builds a
case from a question's own words: the §8 measurement and the ``dynamics``
query kind ask the same four questions of this engine, so the predicates moved
in here rather than being written twice).*

*Created 6 December 2026 (the intake of ``exact_arithmetic_study``: the engine
moved out of ``tests/test_exact_arithmetic.py``, which had carried it, so that
the §8 measurement and the query kind can use it.  Every operation is
``int``/``Fraction``: no float enters a decision, and ``constants.py`` holds
the window -- ``EXACT_ARITHMETIC_CASES``, ``EXACT_ARITHMETIC_STEPS`` and
``EXACT_ARITHMETIC_CAP_BITS`` -- rather than a second copy here, D21).*
"""
from __future__ import annotations

import json
from fractions import Fraction
from typing import Dict, List, Mapping, Optional, Tuple

from glm_universal import constants as C

__all__ = [
    "CASES",
    "named",
    "case",
    "params",
    "initial",
    "step",
    "bits",
    "run",
    "window",
    "regime",
    "certificate",
    "conserved",
    "absorbing",
]

#: The fifteen cases, as the supplied runner declares them.  ``inputs`` is kept
#: as the battery writes it (decimal strings, a matrix as JSON, the diffusion
#: case's eight cells comma-separated) so that the stored summary compares
#: directly and a reader can see the case the study's §4 table names.
CASES: Tuple[Mapping[str, object], ...] = (
    # --- logistic -----------------------------------------------------------
    {"domain": "logistic", "case": "logistic_L-nominal",
     "inputs": {"r": "4", "x0": "0.1"}},
    {"domain": "logistic", "case": "logistic_L-dyadic",
     "inputs": {"r": "4", "x0": "0.25"}},
    {"domain": "logistic", "case": "logistic_L-r39",
     "inputs": {"r": "3.9", "x0": "0.142857142857142857142857142857"}},
    # --- Henon --------------------------------------------------------------
    {"domain": "henon", "case": "henon_H-crisis",
     "inputs": {"a": "1.427", "b": "0.3", "x0": "0.25", "y0": "-0.25"}},
    {"domain": "henon", "case": "henon_H-classic",
     "inputs": {"a": "1.4", "b": "0.3", "x0": "0", "y0": "0"}},
    # --- gradient descent ---------------------------------------------------
    {"domain": "gd", "case": "gd_G-thresh-plus",
     "inputs": {"a": "1", "eta": "2.00000000000000000001", "c": "0"}},
    {"domain": "gd", "case": "gd_G-thresh-minus",
     "inputs": {"a": "1", "eta": "1.99999999999999999999", "c": "0"}},
    {"domain": "gd", "case": "gd_G-thresh-a3",
     "inputs": {"a": "3", "eta": "0.666666666666666666666666666667", "c": "0"}},
    {"domain": "gd", "case": "gd_G-thresh-1e40",
     "inputs": {"a": "1",
                "eta": "2.00000000000000000000000000000000000000001", "c": "0"}},
    {"domain": "gd", "case": "gd_G-stagnation",
     "inputs": {"a": "1", "eta": "0.5",
                "c": "0.333333333333333333333333333333"}},
    {"domain": "gd", "case": "gd_G-clean",
     "inputs": {"a": "1", "eta": "0.5", "c": "0"}},
    # --- replicator ---------------------------------------------------------
    {"domain": "repl", "case": "repl_R-absorb",
     "inputs": {"matrix": "[[2,1],[1,2]]", "x0": "0.00001"}},
    {"domain": "repl", "case": "repl_R-odds",
     "inputs": {"matrix": "[[1.5,1.5],[1,1]]", "x0": "0.1"}},
    {"domain": "repl", "case": "repl_R-stagnate",
     "inputs": {"matrix": "[[2,1],[1,2]]", "x0": "0.999"}},
    # --- diffusion ----------------------------------------------------------
    {"domain": "diff", "case": "diff_P-nominal",
     "inputs": {"kappa": "0.2", "corr": "0.05", "theta": "0.3",
                "u0": "0.5,0.333333333333333333333333333333,0.25,0.2,"
                      "0.166666666666666666666666666667,"
                      "0.142857142857142857142857142857,0.125,"
                      "0.111111111111111111111111111111"}},
)


def named(name: str) -> Mapping[str, object]:
    """The case the battery calls ``name``."""
    for record in CASES:
        if record["case"] == name:
            return record
    raise KeyError(name)


def params(record: Mapping[str, object]) -> Dict[str, object]:
    """The case's parameters, read exactly.  Decimal strings are rationals."""
    domain, given = record["domain"], record["inputs"]  # type: ignore[assignment]
    if domain == "logistic":
        return {"r": Fraction(given["r"])}
    if domain == "henon":
        return {"a": Fraction(given["a"]), "b": Fraction(given["b"])}
    if domain == "gd":
        return {"a": Fraction(given["a"]), "eta": Fraction(given["eta"]),
                "c": Fraction(given["c"])}
    if domain == "repl":
        m = json.loads(given["matrix"])
        return {"m11": Fraction(str(m[0][0])), "m12": Fraction(str(m[0][1])),
                "m21": Fraction(str(m[1][0])), "m22": Fraction(str(m[1][1]))}
    if domain == "diff":
        return {"kappa": Fraction(given["kappa"]),
                "corr": Fraction(given["corr"]),
                "theta": Fraction(given["theta"])}
    raise ValueError(domain)


def initial(record: Mapping[str, object]) -> Dict[str, object]:
    """The case's initial state, read exactly."""
    domain, given = record["domain"], record["inputs"]  # type: ignore[assignment]
    if domain == "logistic":
        return {"x": Fraction(given["x0"])}
    if domain == "henon":
        return {"x": Fraction(given["x0"]), "y": Fraction(given["y0"])}
    if domain == "repl":
        return {"x": Fraction(given["x0"])}
    if domain == "gd":
        return {"x": Fraction(1)}
    if domain == "diff":
        return {"u": [Fraction(s) for s in given["u0"].split(",")]}
    raise ValueError(domain)


def _relu(value: Fraction, theta: Fraction) -> Fraction:
    gap = value - theta
    return gap if gap > 0 else Fraction(0)


def step(domain: str, state: Mapping[str, object],
         prm: Mapping[str, object]) -> Dict[str, object]:
    """One step of a domain, in the supplied runner's arithmetic and order."""
    if domain == "logistic":
        x = state["x"]
        return {"x": (prm["r"] * x) * (1 - x)}
    if domain == "henon":
        x, y = state["x"], state["y"]
        return {"x": (1 - (prm["a"] * x) * x) + y, "y": prm["b"] * x}
    if domain == "gd":
        x, c = state["x"], prm["c"]
        return {"x": x - prm["eta"] * (prm["a"] * (x - c))}
    if domain == "repl":
        x = state["x"]
        f1 = prm["m11"] * x + prm["m12"] * (1 - x)
        f2 = prm["m21"] * x + prm["m22"] * (1 - x)
        num = x * f1
        return {"x": num / (num + (1 - x) * f2)}
    if domain == "diff":
        u = state["u"]
        n = len(u)
        h = [_relu(value, prm["theta"]) for value in u]
        out: List[Fraction] = []
        for i in range(n):
            left = u[i - 1] if i > 0 else u[0]
            right = u[i + 1] if i < n - 1 else u[n - 1]
            lap = left - 2 * u[i] + right
            corr = prm["corr"] * (h[i] - h[(i + 1) % n])
            out.append(u[i] + prm["kappa"] * lap + corr)
        return {"u": out}
    raise ValueError(domain)


def bits(state: Mapping[str, object]) -> int:
    """The denominator's bit length, taken over the state's widest component."""
    values = state["u"] if "u" in state else list(state.values())
    return max([value.denominator.bit_length() for value in values] + [0])


def run(record: Mapping[str, object], steps: Optional[int] = None,
        cap: Optional[int] = None) -> Dict[str, object]:
    """The exact branch: the whole orbit, its death step and its denominator book.

    ``orbit`` holds the initial state first.  Once the denominator cap is
    passed the state is frozen -- as the supplied runner freezes it -- and the
    step that passed it is ``death_step``; ``denominator_bits_strictly_increasing``
    records whether the bits rose, never fell, at every step taken before it.
    """
    steps = C.EXACT_ARITHMETIC_STEPS if steps is None else steps
    cap = C.EXACT_ARITHMETIC_CAP_BITS if cap is None else cap
    domain = record["domain"]
    state = initial(record)
    prm = params(record)
    orbit: List[Dict[str, object]] = [state]
    death: Optional[int] = None
    monotone = True
    previous = 0
    for t in range(1, steps + 1):
        if death is not None:
            orbit.append(state)
            continue
        state = step(domain, state, prm)
        orbit.append(state)
        reached = bits(state)
        if reached > cap:
            death = t
        else:
            if reached < previous:
                monotone = False
            previous = reached
    return {"orbit": orbit, "death_step": death,
            "denominator_bits_strictly_increasing": monotone}


def window(record: Mapping[str, object], steps: Optional[int] = None,
           cap: Optional[int] = None) -> Dict[str, object]:
    """The run, plus the last step at which its exact branch actually moved.

    ``stop`` is the death step when the cap ended the branch, and the last
    step otherwise; a claim may be checked on ``orbit[0..stop]`` and on no
    later entry, because every later entry is the frozen death state again.
    """
    taken = run(record, steps=steps, cap=cap)
    death = taken["death_step"]
    taken["stop"] = death if death is not None else len(taken["orbit"]) - 1
    return taken


# ---------------------------------------------------------------------------
# The decisions
# ---------------------------------------------------------------------------
#
# The nine decisions of the study's §4 are four predicates over a run: the
# multiplier against 1, the denominator's bits rising, the total mass kept, and
# the replicator's share staying inside its open interval.  They live here
# rather than in the measurement or the query kind, because both ask the same
# four questions of the same engine -- the measurement of §4's table, and the
# `dynamics` kind of a question in words -- and neither may answer them its own
# way.

def case(domain: str, **inputs: object) -> Dict[str, object]:
    """A case built from a question's own words, in the battery's record shape.

    The battery's ``CASES`` rows are ``{"domain", "case", "inputs"}``; a
    question gives the same three, with the numbers as the decimal strings it
    was written with, so :func:`params` and :func:`initial` read it exactly as
    they read the battery and no second path exists for an asked case.
    """
    return {"domain": domain, "case": f"asked:{domain}",
            "inputs": dict(inputs)}


def regime(multiplier: Fraction) -> str:
    """``"convergent"``, ``"divergent"`` or ``"marginal"`` -- exactly.

    The comparison is with 1 and with -1, in rationals: the boundary is a
    verdict, not an error bar, and ``multiplier == 1`` is marginal rather than
    either side.
    """
    if abs(multiplier) < 1:
        return "convergent"
    if abs(multiplier) > 1:
        return "divergent"
    return "marginal"


def certificate(taken: Mapping[str, object]) -> Dict[str, object]:
    """Whether the denominator's bits rise at every step of a window.

    ``rising`` is the strict reading: a step that holds the bits at the same
    length is not a step of a growth certificate, which is why the dyadic
    orbit's fixed point is refused a certificate rather than granted a weak
    one.  Every step taken before ``stop`` is compared, and the frozen entries
    after it -- the death state repeated -- are not.
    """
    values = [bits(state) for state in taken["orbit"]]  # type: ignore[union-attr]
    stop = taken["stop"]
    return {"rising": all(values[t + 1] > values[t] for t in range(stop)),
            "first": values[0], "last": values[stop], "stop": stop}


def conserved(taken: Mapping[str, object]) -> Tuple[bool, Fraction]:
    """Whether the diffused field's total mass is one and the same rational.

    The second value is the mass at the starting state; ``kept`` is whether
    every step of the window holds it.  A single value read off one step is
    not the claim -- the claim is that no step moves it.
    """
    masses = {sum(state["u"]) for state in taken["orbit"]}  # type: ignore[index]
    first = sum(taken["orbit"][0]["u"])  # type: ignore[index]
    return (len(masses) == 1, first)


def absorbing(taken: Mapping[str, object],
              prm: Mapping[str, Fraction]) -> Optional[int]:
    """The first step the replicator leaves its open interval, or ``None``.

    ``0 < x < 1`` is preserved by the replicator update only while both
    fitnesses are positive; a step where the share reaches 0 or 1, or where a
    fitness is not positive, is an absorbing state.  The whole window is
    checked, so ``None`` is a statement about every step taken and not about
    the last one.
    """
    for step_index, state in enumerate(taken["orbit"][:taken["stop"] + 1]):  # type: ignore[index]
        x = state["x"]
        f1 = prm["m11"] * x + prm["m12"] * (1 - x)
        f2 = prm["m21"] * x + prm["m22"] * (1 - x)
        if not (0 < x < 1 and 0 < f1 and 0 < f2):
            return step_index
    return None
