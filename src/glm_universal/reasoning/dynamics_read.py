"""``glm_universal.reasoning.dynamics_read`` -- one exact decision, asked in words.

The query kind ``dynamics`` (``runtime/parser.py``) reads a question such as
``is the gradient descent with eta = 2.5 and a = 1 convergent, divergent or
marginal?``, carries its numbers through as the decimal strings they were
written as, and hands them here.  This module keeps the query kind's wording
and its refusal for a domain outside the four; the inputs, the engine record
and the decision itself are the reusable templates of
:mod:`glm_universal.reasoning.dynamics_templates` (D21), so the kind and the
templates cannot answer the same question twice.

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

*Last altered 15 December 2026 (Phase 294, ``BUILD_ORDER.md`` #4: the
decisions are read from :mod:`glm_universal.reasoning.dynamics_templates` --
one definition per domain, with the query kind keeping only the four-domain
boundary and the battery rows the report re-reads).*
"""
from __future__ import annotations

from typing import Dict, Mapping, Tuple

from glm_universal.reasoning import dynamics_templates as DT
from glm_universal.reasoning import exact_arithmetic as XA

__all__ = ["NEEDS", "DECLARED", "OFF_BATTERY", "read", "report"]

#: The parameters each decided template's question must give.  A domain whose
#: question needs none is listed with an empty tuple rather than left out: the
#: list is the whole boundary, and its keys are the four domains the kind
#: answers.
NEEDS: Mapping[str, tuple] = {
    name: t.needs for name, t in DT.TEMPLATES.items() if t.decides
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
    return DT.TEMPLATES[domain].decide(**given)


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
