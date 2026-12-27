"""``glm_universal.reasoning.dynamics_templates`` -- reusable exact dynamics templates.

`BUILD_ORDER.md` #4 asks for reusable templates built from the exact-arithmetic
``dynamics`` cases.  Each template names a domain the exact engine steps
(``exact_arithmetic``), declares the parameters a question must give, and
builds or decides a case from those parameters alone -- no case name is looked
up, and no float enters (D7).

The four decided templates are the four predicates the study's §4 declares:

* ``gd`` -- the multiplier law, ``regime(1 - eta*a)``;
* ``logistic`` -- the denominator-growth certificate, ``certificate(window)``;
* ``diff`` -- the conserved mass, ``conserved(window)``;
* ``repl`` -- the absorbing state, ``absorbing(window, params)``.

The ``henon`` template is declared and can instantiate the battery's shape,
but it does **not** decide a fate: the Hénon crisis is inconclusive in exact
arithmetic (``studies/EXACT_ARITHMETIC_STUDY.md`` §6), so its ``decide``
refuses with that reason rather than inventing a verdict.

This module is the single definition of the dynamics decisions (D21):
``dynamics_read`` calls these templates and keeps only the query kind's
wording and refusal for a domain outside the four.  A new domain is added here
once, with its inputs and its predicate, and both the templates and the query
kind gain it.

The declared benchmark is this round's own, fixed before it was run (D13):
ten cases across the templates, at least 9 of 10 exact with 0 wrong answers.

*Created 15 December 2026 (Phase 294; ``BUILD_ORDER.md`` #4 -- reusable exact
dynamics templates).*

*Last altered 27 December 2026 (T8, Stage 1 batch 4: the gradient-descent
certificate now states the exact closed form for a non-zero offset c -- for
multiplier m = 1 - eta*a not equal to 1,
x_t = m^t*x_0 + eta*a*c*(1 - m^t)/(1 - m), and for m = 1,
x_t = x_0 + t*eta*a*c -- and its tests sit in ``test_dynamics_templates.py``).*

*Last altered 27 December 2026 (T8, Stage 1 batch 7: the distance law
``gd_distance_law`` certifies that after t steps the distance to the offset c
is exactly the starting distance times m^t, so the distance shrinks, holds or
grows with the multiplier; its tests sit in ``test_dynamics_templates.py``).*
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, Dict, Mapping, Optional, Tuple

from glm_universal.reasoning import exact_arithmetic as XA

__all__ = [
    "BAR",
    "TEMPLATES",
    "TEMPLATE_CASES",
    "DynamicsTemplate",
    "template",
    "template_names",
    "templates_report",
    "gd_closed_form",
    "gd_distance_law",
]


#: The declared pass mark for the round's own ten cases: at least 9 of 10
#: exact, with 0 wrong.  Fixed before the benchmark was first run (D13).
BAR = 9


def _inputs_for(template: str, given: Mapping[str, object],
                needs: Tuple[str, ...]) -> Dict[str, str]:
    """The engine inputs a question gives, or a refusal naming what is missing."""
    missing = [name for name in needs if not str(given.get(name, "")).strip()]
    if missing:
        raise ValueError(
            f"a {template} decision needs {', '.join(needs)}; this "
            f"question gives none of {', '.join(missing)}")
    out = {name: str(given[name]).strip() for name in needs if name in given}
    if template == "diff":
        #  The conservation claim is the correction's own, and the battery's
        #  diffusion case is the witness the engine steps: a question about
        #  "the diffused field" names no parameters, and inventing some would
        #  be answering a question nobody asked.
        out = dict(XA.named("diff_P-nominal")["inputs"])
    if template == "gd":
        #  An optional offset is carried through when a question gives one;
        #  the declared battery form has c = 0.
        offset = given.get("c")
        out["c"] = str(offset).strip() if offset is not None and \
            str(offset).strip() else "0"
    return out


def gd_closed_form(eta: Fraction, a: Fraction, c: Fraction, t: int,
                   x0: Fraction = Fraction(1)) -> Fraction:
    """The exact gradient-descent iterate after ``t`` steps, by closed form.

    The step is x_{t+1} = x_t - eta*a*(x_t - c) = m*x_t + eta*a*c with
    m = 1 - eta*a.  For m != 1 the closed form is
    x_t = m^t*x_0 + eta*a*c*(1 - m^t)/(1 - m); for m = 1 it is
    x_0 + t*eta*a*c.  The engine starts at x_0 = 1.  Exact rational
    arithmetic only (D7).
    """
    m = 1 - eta * a
    if t < 0:
        raise ValueError("a gradient-descent step count is not negative")
    if m == 1:
        return x0 + Fraction(t) * eta * a * c
    return m ** t * x0 + eta * a * c * (1 - m ** t) / (1 - m)


def gd_distance_law(eta: Fraction, a: Fraction, c: Fraction, t: int,
                    x0: Fraction = Fraction(1)) -> Dict[str, object]:
    """The distance law for gradient descent, certified by the closed form.

    For the step x_{t+1} = x_t - eta*a*(x_t - c) with m = 1 - eta*a, the
    distance to the offset obeys x_t - c = m^t*(x_0 - c) for every rational
    set of parameters, including m = 1.  So after t steps the distance is the
    starting distance times m^t: it shrinks when |m| < 1, holds when |m| = 1
    and grows when |m| > 1.  Exact rational arithmetic only (D7).
    """
    if t < 0:
        raise ValueError("a gradient-descent step count is not negative")
    m = 1 - eta * a
    x_t = gd_closed_form(eta, a, c, t, x0)
    start_distance = x0 - c
    distance = x_t - c
    factor = m ** t
    holds = distance == factor * start_distance
    as_signed = abs(m)
    if as_signed < 1:
        direction = "shrinks"
    elif as_signed == 1:
        direction = "holds"
    else:
        direction = "grows"
    certificate = (
        f"after {t} gradient-descent step(s) the distance x_t - c equals "
        f"the starting distance x_0 - c = {start_distance} times m^t = "
        f"{factor} (m = {m}), giving {distance}; with |m| = {as_signed} "
        f"compared with 1 the distance {direction}")
    return {
        "steps": t,
        "multiplier": m,
        "factor": factor,
        "x_t": x_t,
        "start_distance": start_distance,
        "distance": distance,
        "holds": holds,
        "certificate": certificate,
    }


def _decide_gd(record: Mapping[str, object],
               window: Optional[Mapping[str, object]]) -> Tuple[str, str]:
    prm = XA.params(record)
    multiplier = 1 - prm["eta"] * prm["a"]
    offset = prm["c"]
    verdict = XA.regime(multiplier)
    if offset == 0:
        law = (f"the multiplier law x_t = (1 - eta*a)^t x_0 holds for every "
               f"t in the window")
    elif multiplier == 1:
        law = (f"the offset law x_t = x_0 + t*eta*a*c holds for every t in "
               f"the window (m = 1, so eta*a = 0 and x_t stays x_0)")
    else:
        law = (f"the offset law x_t = m^t*x_0 + eta*a*c*(1 - m^t)/(1 - m) "
               f"with m = {multiplier} and c = {offset} holds for every t "
               f"in the window")
    certificate = (
        f"1 - eta*a = {multiplier} exactly, with |1 - eta*a| "
        f"compared with 1; {law}, so the threshold is "
        f"decided by the sign of a rational and not by the orbit")
    return verdict, certificate


def _decide_logistic(record: Mapping[str, object],
                     window: Optional[Mapping[str, object]]) -> Tuple[str, str]:
    taken = window if window is not None else XA.window(record)
    cert = XA.certificate(taken)
    rising = bool(cert["rising"])
    answer = (
        f"yes: the denominator bits rise at every step to step "
        f"{cert['stop']} ({cert['first']} -> {cert['last']}), where the "
        f"cap ends the branch"
        if rising else
        f"no: the denominator bits hold at {cert['first']} for every step "
        f"to step {cert['stop']}, so there is no growth to certify")
    certificate = (
        f"a denominator-growth certificate is the strict rise of "
        f"the bits at every step inside the cap; this orbit's bits "
        f"were read at each of the {cert['stop']} steps taken")
    return answer, certificate


def _decide_diff(record: Mapping[str, object],
                 window: Optional[Mapping[str, object]]) -> Tuple[str, str]:
    taken = window if window is not None else XA.window(record)
    kept, mass = XA.conserved(taken)
    answer = (
        f"yes: one and the same mass {mass} at every step to step "
        f"{taken['stop']}"
        if kept else
        f"no: the mass moves away from {mass} inside the window")
    certificate = (
        f"the telescoping correction adds h[i] - h[i+1] to the "
        f"field at every step, and the sum of those terms is zero "
        f"identically; the mass was summed exactly at each of the "
        f"{taken['stop']} steps taken and never moved")
    return answer, certificate


def _decide_repl(record: Mapping[str, object],
                 window: Optional[Mapping[str, object]]) -> Tuple[str, str]:
    taken = window if window is not None else XA.window(record)
    prm = XA.params(record)
    step = XA.absorbing(taken, prm)
    answer = (
        f"yes: the share leaves 0 < x < 1 at step {step}"
        if step is not None else
        f"no: 0 < x < 1 with both fitnesses positive at every step to step "
        f"{taken['stop']}, so no absorbing state is reached inside the window")
    certificate = (
        f"the replicator's odds law keeps the share inside (0, 1) "
        f"only while both fitnesses are positive; both were read "
        f"exactly at each of the {taken['stop']} steps taken")
    return answer, certificate


@dataclass(frozen=True)
class DynamicsTemplate:
    """One reusable exact-dynamics template: its inputs and its decision."""

    name: str
    domain: str
    needs: Tuple[str, ...]
    family: str
    law: str
    decides: bool
    decider: Optional[Callable[[Mapping[str, object],
                                Optional[Mapping[str, object]]],
                               Tuple[str, str]]]

    def inputs(self, **given: object) -> Dict[str, str]:
        """The engine inputs a question gives, refusing a missing name."""
        return _inputs_for(self.domain, given, self.needs)

    def instantiate(self, **given: object) -> Dict[str, object]:
        """The exact engine record built from a question's own parameters."""
        return XA.case(self.domain, **self.inputs(**given))

    def decide(self, steps: Optional[int] = None,
               cap: Optional[int] = None, **given: object) -> Dict[str, object]:
        """Decide the template's predicate exactly, or refuse at its fate.

        Returns the same reading shape as the query kind: ``domain``,
        ``record``, ``window``, ``answer`` and ``certificate``.  A template
        that declares no decision (the Hénon map) raises ``ValueError`` naming
        the reason; it never returns a guessed verdict.
        """
        if not self.decides or self.decider is None:
            raise ValueError(
                f"no exact fate decision is declared for the {self.domain} "
                f"map: the Hénon crisis is inconclusive in exact arithmetic "
                f"(EXACT_ARITHMETIC_STUDY §6), so this template instantiates "
                f"the record and refuses the fate")
        record = self.instantiate(**given)
        window = None if self.domain == "gd" else XA.window(
            record, steps=steps, cap=cap)
        answer, certificate = self.decider(record, window)
        return {
            "domain": self.domain,
            "record": record,
            "window": window,
            "answer": answer,
            "certificate": certificate,
        }


#: The five templates, keyed by the engine's domain names.  ``henon`` is the
#: record-only template: it decides no fate.
TEMPLATES: Dict[str, DynamicsTemplate] = {
    "gd": DynamicsTemplate(
        name="gd",
        domain="gd",
        needs=("eta", "a"),
        family="gradient descent with step eta and curvature a",
        law="x_t = (1 - eta*a)^t x_0; the sign of 1 - eta*a against 1 "
            "decides convergence, marginality or divergence; the distance "
            "to the offset c is the starting distance times (1 - eta*a)^t",
        decides=True,
        decider=_decide_gd,
    ),
    "logistic": DynamicsTemplate(
        name="logistic",
        domain="logistic",
        needs=("r", "x0"),
        family="logistic map x -> r x (1 - x)",
        law="the denominator bits rise strictly at every step inside the "
            "cap, or hold at every step",
        decides=True,
        decider=_decide_logistic,
    ),
    "diff": DynamicsTemplate(
        name="diff",
        domain="diff",
        needs=(),
        family="diffusive field with a telescoping correction",
        law="the total mass is identically conserved by the correction",
        decides=True,
        decider=_decide_diff,
    ),
    "repl": DynamicsTemplate(
        name="repl",
        domain="repl",
        needs=("matrix", "x0"),
        family="two-strategy replicator with a 2x2 fitness matrix",
        law="the odds law keeps 0 < x < 1 only while both fitnesses are "
            "positive",
        decides=True,
        decider=_decide_repl,
    ),
    "henon": DynamicsTemplate(
        name="henon",
        domain="henon",
        needs=("a", "b", "x0", "y0"),
        family="Hénon map",
        law="no exact fate decision is declared: the Hénon crisis is "
            "inconclusive in exact arithmetic (EXACT_ARITHMETIC_STUDY §6)",
        decides=False,
        decider=None,
    ),
}


#: ``(id, template, given, expected prefix)``.  Ten declared cases, fixed
#: before the templates were run (D13).  A verdict matches when the answer is
#: the word itself (gradient descent) or starts with the word and a colon.
TEMPLATE_CASES: Tuple[Tuple[str, str, Mapping[str, str], str], ...] = (
    ("gd-convergent", "gd", {"eta": "0.4", "a": "3"}, "convergent"),
    ("gd-marginal", "gd", {"eta": "0.25", "a": "8"}, "marginal"),
    ("gd-divergent", "gd", {"eta": "2.5", "a": "1"}, "divergent"),
    ("gd-offset", "gd", {"eta": "0.5", "a": "1", "c": "1/3"}, "convergent"),
    ("logistic-growing", "logistic", {"r": "4", "x0": "1/3"}, "yes"),
    ("logistic-dyadic", "logistic", {"r": "4", "x0": "1/4"}, "no"),
    ("diff-conserved", "diff", {}, "yes"),
    ("repl-declared", "repl",
     {"matrix": "[[2,1],[1,2]]", "x0": "0.00001"}, "no"),
    ("repl-off", "repl",
     {"matrix": "[[3,1],[1,3]]", "x0": "0.5"}, "no"),
    ("repl-absorbing", "repl",
     {"matrix": "[[0,0],[1,1]]", "x0": "0.5"}, "yes"),
)


def template(name: str) -> DynamicsTemplate:
    """The template for a domain, or ``ValueError`` naming the five."""
    if name not in TEMPLATES:
        raise ValueError(
            f"{name!r} is not a domain of this kind; the five are "
            f"{', '.join(TEMPLATES)}")
    return TEMPLATES[name]


def template_names() -> Tuple[str, ...]:
    """The template names in declaration order."""
    return tuple(TEMPLATES)


def _matches(answer: str, expected: str) -> bool:
    return answer == expected or answer.startswith(expected + ":")


def templates_report() -> Dict[str, object]:
    """The declared benchmark, measured now with the templates themselves."""
    rows = []
    for cid, name, given, expected in TEMPLATE_CASES:
        try:
            reading = TEMPLATES[name].decide(**dict(given))
            answer = str(reading["answer"])
            ok = _matches(answer, expected)
        except ValueError as refusal:
            answer = f"refused: {refusal}"
            ok = False
        rows.append({
            "id": cid,
            "template": name,
            "given": dict(given),
            "declared": expected,
            "answer": answer,
            "ok": ok,
        })
    answered = sum(1 for row in rows if row["ok"])
    wrong = len(rows) - answered
    return {
        "cases": len(rows),
        "answered": answered,
        "wrong": wrong,
        "bar": BAR,
        "bar_met": answered >= BAR and wrong == 0,
        "rows": tuple(rows),
        "checks_hold": answered == len(rows),
        "templates": template_names(),
    }
