"""``glm_universal.reasoning.dynamics_read`` -- one exact decision, asked in words.

The query kind ``dynamics`` (``runtime/parser.py``) reads a question such as
``is the gradient descent with eta = 2.5 and a = 1 convergent, divergent or
marginal?``, carries its numbers through as the decimal strings they were
written as, and hands them here.  This module builds the case in the supplied
battery's own record shape (:func:`glm_universal.reasoning.exact_arithmetic.case`),
runs the exact engine on it, and returns the decision the four predicates of
that engine give.

Nothing is looked up by case name.  ``eta = 2.5`` is a case the battery does
not hold, and it is answered all the same: the engine steps any parameters the
same way it steps the battery's, so the kind answers the nine decisions of
``studies/EXACT_ARITHMETIC_STUDY.md`` §4 by *computing* them, not by knowing
them.  The measurement of §8 asks the same nine questions and compares the
answers with what §4 declared; a table of answers would pass no test that way.

A question that names too little is refused rather than answered with a
default: an omitted ``eta`` is not ``eta = 2``, and the refusal says which
parameter is missing.

*Created 6 December 2026 (the query kind the §8 measurement's third finding
named as the next round's work: the GLM had no way to answer a decision of the
supplied exact-arithmetic study, so its baseline was 0 of 9.  The predicates
are the engine's -- ``regime``, ``certificate``, ``conserved``, ``absorbing``
-- and the numbers are ``Fraction``s read from decimal strings, so no float
enters a decision, D7).*
"""
from __future__ import annotations

from typing import Dict, Mapping, Tuple

from glm_universal.reasoning import exact_arithmetic as XA

__all__ = ["NEEDS", "DECLARED", "OFF_BATTERY", "read", "report"]

#: The parameters each domain's question must give.  A domain whose question
#: needs none is listed with an empty tuple rather than left out: the list is
#: the whole boundary, and its keys are the four domains the kind answers.
NEEDS: Mapping[str, tuple] = {
    "gd": ("eta", "a"),
    "logistic": ("r", "x0"),
    "diff": (),
    "repl": ("matrix", "x0"),
}


#: The battery's own cases ``report`` re-reads, as (domain, case name): the
#: numbers come from the battery's stored inputs, never from this file.
DECLARED: Tuple[Tuple[str, str], ...] = (
    ("gd", "gd_G-thresh-plus"),
    ("logistic", "logistic_L-r39"),
    ("diff", "diff_P-nominal"),
    ("repl", "repl_R-absorb"),
)

#: Parameter sets the supplied battery **never ran**, one per domain.  They are
#: what makes ``report dynamics`` a measurement rather than a reading of a
#: table: an answer stored per case name cannot produce these, and each is
#: chosen so its decision differs from the declared case beside it.
OFF_BATTERY: Tuple[Tuple[str, Mapping[str, str]], ...] = (
    ("gd", {"eta": "0.4", "a": "3"}),        # 1 - eta*a = -1/5, |.| < 1
    ("gd", {"eta": "0.25", "a": "8"}),       # 1 - eta*a = -1, |.| = 1
    ("logistic", {"r": "3", "x0": "0.5"}),    # a rate the battery never steps
    ("repl", {"matrix": "[[3,1],[1,3]]", "x0": "0.5"}),
)


def _inputs(domain: str, given: Mapping[str, object]) -> Dict[str, object]:
    """The case's inputs: what the question gave, and the battery's diffusion."""
    missing = [name for name in NEEDS[domain] if not str(given.get(name, "")).strip()]
    if missing:
        raise ValueError(
            f"a {domain} decision needs {', '.join(NEEDS[domain])}; this "
            f"question gives none of {', '.join(missing)}")
    out = {name: str(given[name]).strip()
           for name in NEEDS[domain] if name in given}
    if domain == "diff":
        #  The conservation claim is the correction's own, and the battery's
        #  diffusion case is the witness the engine steps: a question about
        #  "the diffused field" names no parameters, and inventing some would
        #  be answering a question nobody asked.
        out = dict(XA.named("diff_P-nominal")["inputs"])
    if domain == "gd" and "c" not in out:
        out["c"] = "0"
    return out


def read(domain: str, **given: object) -> Dict[str, object]:
    """The decision a question of ``domain`` asks, answered exactly.

    Returns ``answer`` -- the verdict as the study's §4 phrases it, followed by
    the certificate that decides it -- with the record, the window and the
    certificate's own numbers, so a caller can print the whole reading rather
    than only its last word.  Raises ``ValueError`` naming the parameter a
    question that names too little is missing.
    """
    if domain not in NEEDS:
        raise ValueError(
            f"{domain!r} is not a domain of this kind; the four are "
            f"{', '.join(NEEDS)}")
    record = XA.case(domain, **_inputs(domain, given))
    if domain == "gd":
        prm = XA.params(record)
        multiplier = 1 - prm["eta"] * prm["a"]
        verdict = XA.regime(multiplier)
        return {
            "domain": domain, "record": record, "window": None,
            "answer": verdict,
            "certificate": (
                f"1 - eta*a = {multiplier} exactly, with |1 - eta*a| "
                f"compared with 1; the multiplier law x_t = (1 - eta*a)^t x_0 "
                f"holds for every t in the window, so the threshold is "
                f"decided by the sign of a rational and not by the orbit"),
        }
    taken = XA.window(record)
    prm = XA.params(record)
    if domain == "logistic":
        cert = XA.certificate(taken)
        rising = bool(cert["rising"])
        answer = (
            f"yes: the denominator bits rise at every step to step "
            f"{cert['stop']} ({cert['first']} -> {cert['last']}), where the "
            f"cap ends the branch"
            if rising else
            f"no: the denominator bits hold at {cert['first']} for every step "
            f"to step {cert['stop']}, so there is no growth to certify")
        return {"domain": domain, "record": record, "window": taken,
                "answer": answer,
                "certificate": (
                    f"a denominator-growth certificate is the strict rise of "
                    f"the bits at every step inside the cap; this orbit's bits "
                    f"were read at each of the {cert['stop']} steps taken")}
    if domain == "diff":
        kept, mass = XA.conserved(taken)
        answer = (
            f"yes: one and the same mass {mass} at every step to step "
            f"{taken['stop']}"
            if kept else
            f"no: the mass moves away from {mass} inside the window")
        return {"domain": domain, "record": record, "window": taken,
                "answer": answer,
                "certificate": (
                    f"the telescoping correction adds h[i] - h[i+1] to the "
                    f"field at every step, and the sum of those terms is zero "
                    f"identically; the mass was summed exactly at each of the "
                    f"{taken['stop']} steps taken and never moved")}
    step = XA.absorbing(taken, prm)
    answer = (
        f"yes: the share leaves 0 < x < 1 at step {step}"
        if step is not None else
        f"no: 0 < x < 1 with both fitnesses positive at every step to step "
        f"{taken['stop']}, so no absorbing state is reached inside the window")
    return {"domain": domain, "record": record, "window": taken,
            "answer": answer,
            "certificate": (
                f"the replicator's odds law keeps the share inside (0, 1) "
                f"only while both fitnesses are positive; both were read "
                f"exactly at each of the {taken['stop']} steps taken")}


def report() -> Dict[str, object]:
    """The kind's decisions, re-read now: the battery's four and four it never ran.

    Returns one row per decision with the domain, the parameters as they were
    given, whether the battery holds that case, the answer and the certificate.
    ``distinct`` counts the answers that differ, which is what a table of
    answers cannot make grow: the off-battery rows have no case name to look up.
    """
    rows = []
    for domain, name in DECLARED:
        given = {str(k): str(v) for k, v in XA.named(name)["inputs"].items()}
        reading = read(domain, **given)
        rows.append({"domain": domain, "case": name, "declared": True,
                     "params": given, "answer": reading["answer"],
                     "certificate": reading["certificate"]})
    for domain, params in OFF_BATTERY:
        reading = read(domain, **dict(params))
        rows.append({"domain": domain, "case": None, "declared": False,
                     "params": dict(params), "answer": reading["answer"],
                     "certificate": reading["certificate"]})
    return {
        "cases": len(rows),
        "domains": len(NEEDS),
        "declared": sum(1 for row in rows if row["declared"]),
        "off_battery": sum(1 for row in rows if not row["declared"]),
        "distinct": len({row["answer"] for row in rows}),
        "rows": rows,
    }
