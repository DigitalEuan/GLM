"""``glm_universal.reasoning.rule_induction_demos`` -- read an exact rule from demonstrations.

Created 30 December 2026 (Phase 513).

*Last altered 1 January 2027 (Phase 575: :func:`parse_answer` returns one
rational answer in the reader's own rendered form, or ``None``; the
conversation question layer reads a reply through it
(``studies/RULE_DEMO_CONVERSATION_STUDY.md``).*

*Last altered 30 December 2026 (Phase 536): when no declared rule fits every
demonstration, the `law` refusal ranks the declared operations of the family by
agreement count: each record gives the operation, its words, how many
demonstrations it agrees with, the total, and the demonstrations it disagrees
with; the rank is ordered by agreement count (ties in declared order), a single
closest operation is named in `near_miss` when the top rank is not tied, and
`rank_near_misses` exposes the ranking directly for binary and unary
demonstrations.*

*Last altered 30 December 2026 (Phase 535): a unary operation family joins the
reader: `UNARY_OPERATIONS` declares eight one-input operations (double, halve,
square, cube, negate, reciprocal, add one, subtract one), demonstrations are
written `a -> answer` with one input, and `induce_unary`, `work_out_unary`,
`apply_unary` and `fits_unary` read, apply and check them exactly (a zero
divisor, such as `reciprocal` on `0`, is undefined); the same contradiction,
`law` and `ambiguity` refusals hold, an ambiguous unary read asks for a
separating input, `ask_until_unique` closes the unary ask loop, and
`test_hypothesis` accepts a unary name on one-input demonstrations.*

*Last altered 30 December 2026 (Phase 534): `test_hypothesis` tests one named
rule hypothesis -- a declared operation, a compound rule or an affine rule
`affine(p, q)` -- against the demonstrations and answers whether it holds,
with the first demonstration it fails in `failure` (the line, its stated
answer, the rule's exact answer or that the rule is undefined, and the
relation), plus `checked`, `held` and `failed` counts; it refuses `data` for
no demonstration, a bad demonstration or an unknown rule name.*

*Last altered 30 December 2026 (Phase 533): direct contradiction detection
joins the reader: when two complete demonstrations give the same input pair
with different stated answers, the read is a `contradiction` refusal before
any rule is tried.  `contradiction` holds the first such input with its exact
answers and demonstration lines, `contradictions` lists every such input, and
the text names the contradiction plainly; repeated inputs with the same answer
are not contradictions.*

*Last altered 30 December 2026 (Phase 532): a rational-parameter affine rule
family `p * a + q * b` joins the reader, tried only when no single declared
operation and no compound rule fits every demonstration.  Two demonstrations
with input pairs that are not proportional fix one exact rational pair
`(p, q)`; a system that is inconsistent or leaves `p` and `q` undetermined
(one demonstration, or proportional input pairs) stays a `law` refusal.  An
affine rule is named `affine(p, q)`, applied, described, checked, solved for
either operand and given separating demonstrations like a declared operation,
and `fit_affine` reads the parameters directly.*

*Last altered 30 December 2026 (Phase 531): compound rules of two declared
operations (`"multiply then add"` and the other 63 ordered pairs) join the
reader: the first operation combines the two inputs and the second combines
that result (first operand) with the second input.  Compounds are tried only
when no single declared operation fits every demonstration; they are applied,
described, checked and given separating demonstrations like the single
operations, and solve for the first operand by composing the two inverse
steps (the second operand is not solved; it is a `data` refusal).*

*Last altered 30 December 2026 (Phase 530): `decision_tree` builds the minimal
decision tree of separating demonstrations for any tie of declared operations --
shortest worst-case depth, then fewest total questions -- and every ambiguous
read carries it in `tree` with `tree_depth` and `tree_questions`; the tree root
is the best first demonstration (for example `1, 2` for the tie left by
`0, 0 -> 0`, where the first separating probe `1, 1` would leave a tie).*

*Last altered 30 December 2026 (Phase 529): the ask loop is closed by
`ask_until_unique`: the reader takes the separating demonstration it asks for on
an ambiguous read, calls the caller's oracle for the answer on that input, feeds
the worked demonstration back in, and reads again until the rule is unique or a
budget of asks runs out (or the oracle declines).  The result records `asked`,
`rounds`, `budget`, `stopped` and `budget_exhausted`; a fed answer that fits no
tied rule stays a `law` refusal rather than a guess.*

*Last altered 30 December 2026 (Phase 528): an eighth declared operation,
`harmonic mean` (`2 * a * b / (a + b)`, undefined when `a + b` is zero), joins
`OPERATIONS`; it is applied exactly, solved for either missing operand when a
unique rational gives the stated answer, checked in a proposed answer and
named with its relation and separating demonstration like every other declared
operation.*

*Last altered 30 December 2026 (Phase 527): when a false proposed answer fits
another declared operation, the reader also asks for the missing
demonstration that separates the unique rule from that operation:
`separating` names an input pair and the exact answer the unique rule and
that operation each give on it, or is empty when no other operation fits or
the answer holds.*

*Last altered 30 December 2026 (Phase 526): when a proposed answer does not
hold under the unique rule, every other declared operation that gives the
stated answer on those inputs is named in `other_rules` with its exact
`relation`, or `other_rules` is empty and the text says no other declared
operation gives the stated answer; a held answer reports no other operation.*

*Last altered 30 December 2026 (Phase 525): a new request may list several
proposed worked answers separated by `;` (`3, 5 -> 15 ; 3, 6 -> 17`); each is
checked against the same unique rule and returned in `checks`, with `checked`,
`held`, `failed` and top-level `holds` true only when every proposal holds; a
malformed, incomplete or dividing proposal refuses.*

*Last altered 30 December 2026 (Phase 524): a new pair with two rational
operands and a stated answer (`3, 5 -> 15`) is checked against the unique
rule: `holds` is true when the stated answer matches and false when it
disagrees, `stated` holds the stated answer, and `answer`/`value` always give
the exact rule answer; `check_answer` exposes the same check for one proposed
worked demonstration.*

*Last altered 30 December 2026 (Phase 523): when a `law` refusal names one
conflicting demonstration and the rule of the rest, the pending holed
demonstrations (a missing worked answer or a missing input operand) are filled
from that remaining rule and returned in `filled`; the read stays a `law`
refusal with no answer to the new pair, several or no conflicts fill nothing,
and a pending hole unfillable under that rule is a `data` refusal that keeps
the conflict.*

*Last altered 30 December 2026 (Phase 522): a demonstration with one missing
input operand and a rational worked answer (`?, 5 -> 15` or `3, ? -> 15`) is
set aside while the unique rule is read from the complete demonstrations, then
filled from that rule through `solve_for` and returned in `filled` with
`missing` and `solved`; an unfillable input hole stays a `data` refusal.*

*Last altered 30 December 2026 (Phase 521): when no declared operation fits every
demonstration, a single demonstration whose removal leaves a unique declared
operation is named in `outlier` with that remaining rule; when two or more
removals each leave a unique rule, they are listed in `outlier_candidates` and
none is named.  The refusal stays `law` and no rule is guessed.

*Last altered 30 December 2026 (Phase 520): a new pair may state a missing
input operand and a worked answer (`?, 5 -> 15` or `3, ? -> 15`); the unique
rule is solved for the exact rational operand that gives that answer
(`solve_for`), and a pair with no unique rational operand is a `data` refusal.

*Last altered 30 December 2026 (Phase 518): an ambiguous read now asks for the
missing demonstration that settles the tie -- `ask_for` names a separating input
pair and exactly what each tied rule gives on it, so the caller can supply one
more worked demonstration instead of guessing.*

*Last altered 30 December 2026 (Phase 519): a demonstration whose worked answer
is a hole (`2, 3 -> ?` or `2, 3 -> hole`) is filled from the unique rule that
the complete demonstrations determine; the filled lines are returned in
`filled`, and a hole in an input is still a `data` refusal.*

What it does
------------
It reads one rule from several worked demonstrations of a binary operation on
exact rational numbers.  When no single declared operation fits every
demonstration, the reader tries the 64 compound rules of two declared
operations (for example `multiply then add`: `a * b + b`); a compound is read,
applied, described and checked like a single operation, and solves for the
first operand by composing the two inverse steps.  When neither a single
operation nor a compound fits, the reader tries the rational-parameter affine
family `p * a + q * b`: two demonstrations with input pairs that are not
proportional fix one exact rational pair `(p, q)`, the rule is named
`affine(p, q)`, applies and solves for either operand exactly, and is checked
and separated like a declared operation.  `fit_affine` reads `p` and `q`
directly.  A one-input demonstration (``2 -> 4``) takes the unary path:
`UNARY_OPERATIONS` declares eight one-input operations (double, halve,
square, cube, negate, reciprocal, add one, subtract one), and
`induce_unary`/`work_out_unary` read, apply and check them exactly with the
same refusals and ask loop.  Each binary demonstration gives two inputs and the worked
answer (``2, 3 -> 6``).  The module tries each declared operation on the
demonstration inputs and keeps the operations that reproduce every worked
answer.  When exactly one operation fits, it applies that operation to a new
pair of inputs and returns the exact answer, solves one missing input operand
for a stated answer, or checks a proposed worked answer (`3, 5 -> 15`) and reports whether it holds
with the exact rule answer; several proposed answers may be listed with `;`
and are checked against the same rule in `checks`.  When a proposed answer does
not hold, any other declared operation that would give the stated answer on
those inputs is named with its exact relation, or the text says none does;
when an alternative is named, `separating` asks for the missing demonstration
that separates the unique rule from it (an input pair and the exact answer
each gives on it).  `check_answer` is the public entry point for one proposed
worked demonstration.

`ask_until_unique` closes the ask loop: on an ambiguous read it takes the
separating demonstration the reader asks for, calls the caller's oracle for
the answer on that input, feeds the worked demonstration back in and reads
again, until the rule is unique or the budget of asks runs out.

`decision_tree` gives the minimal decision tree of separating demonstrations
for any tie: the shortest worst-case depth, then the fewest total questions.
Every ambiguous read carries it in `tree` with `tree_depth` and
`tree_questions`, and its root is the best first demonstration to ask for.

When no declared rule fits every demonstration, the `law` refusal ranks the
declared operations of the family by agreement count: it lists how many
demonstrations each operation agrees with, the total and the demonstrations it
disagrees with, names the single closest operation in `near_miss` when the top
rank is not tied, and `rank_near_misses` exposes the ranking directly.

It refuses rather than guesses:

* no demonstration is given, or a value is not a rational or an unfillable
  hole (data);
* two complete demonstrations give the same input pair with different stated
  answers (contradiction), named in `contradiction` and `contradictions`
  before any rule is tried;
* no declared operation fits every demonstration (law); when removing one
  demonstration leaves a unique declared operation, that demonstration is
  named as the conflict, and when two or more removals could do so, none is
  named;
* more than one declared operation fits every demonstration: the read is
  ambiguous and every tied operation is named (ambiguity);
* the new input is not two rationals (data), or the chosen operation divides
  by zero (data);
* a new pair asks for a missing input operand and states an answer, but no
  unique rational operand gives that answer under the rule (data).

Every value is an exact :class:`fractions.Fraction` (D7); no float is used.
This is a reusable rule-induction mechanism on the ``rule-induction`` row: it
reads a rule from demonstrations and refuses when unsure, with no ARC grid or
score in it.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Callable, Dict, List, Optional, Sequence, Tuple

__all__ = ["OPERATIONS", "COMPOUNDS", "AFFINE_FAMILY", "fit_affine",
           "UNARY_OPERATIONS", "parse_demonstration", "parse_inputs",
           "parse_unary_demonstration", "parse_unary_input",
           "parse_answer", "fits", "apply_rule", "solve_for", "check_answer",
           "test_hypothesis", "induce_rule",
           "work_out", "fits_unary", "apply_unary", "induce_unary",
           "work_out_unary",
           "ask_until_unique", "decision_tree", "rank_near_misses"]

#: The default number of separating demonstrations the ask loop asks for.
_ASK_BUDGET = 8

#: The declared operations, each as ``(name, says, described)``.
OPERATIONS: Tuple[Tuple[str, str, str], ...] = (
    ("add", "a + b", "{a} + {b}"),
    ("subtract", "a - b", "{a} - {b}"),
    ("reverse subtract", "b - a", "{b} - {a}"),
    ("multiply", "a * b", "{a} * {b}"),
    ("divide", "a / b", "{a} / {b}"),
    ("reverse divide", "b / a", "{b} / {a}"),
    ("average", "(a + b) / 2", "({a} + {b}) / 2"),
    ("harmonic mean", "2ab / (a + b)", "2 * {a} * {b} / ({a} + {b})"),
)

_NAMES: Tuple[str, ...] = tuple(name for name, _says, _text in OPERATIONS)

_SAYS: Dict[str, str] = {name: says for name, says, _text in OPERATIONS}

_DESCRIBED: Dict[str, str] = {name: text for name, _says, text in OPERATIONS}

#: Ordered pairs of declared operations, ``(name, first, second)``, where the
#: name is ``"<first> then <second>"``.  The first operation combines the two
#: inputs; the second combines that result (first operand) with the second
#: input.
COMPOUNDS: Tuple[Tuple[str, str, str], ...] = tuple(
    (f"{first} then {second}", first, second)
    for first in _NAMES for second in _NAMES)

_COMPOUND_PARTS: Dict[str, Tuple[str, str]] = {
    name: (first, second) for name, first, second in COMPOUNDS}

COMPOUND_NAMES: Tuple[str, ...] = tuple(name for name, _f, _s in COMPOUNDS)

for _compound, _first, _second in COMPOUNDS:
    _inner = _DESCRIBED[_first]
    _outer = _DESCRIBED[_second]
    _SAYS[_compound] = _outer.format(a="(" + _SAYS[_first] + ")", b="b")
    _DESCRIBED[_compound] = _outer.format(a="(" + _inner + ")", b="{b}")

_ALL_NAMES: Tuple[str, ...] = _NAMES + COMPOUND_NAMES

#: The declared affine rule family: a rational parameter ``p`` times the first
#: input plus a rational parameter ``q`` times the second input.
AFFINE_FAMILY = "p * a + q * b"

#: The declared unary operations, each as ``(name, says, described)``: one
#: input ``a`` and one answer.
UNARY_OPERATIONS: Tuple[Tuple[str, str, str], ...] = (
    ("double", "2 * a", "2 * {a}"),
    ("halve", "a / 2", "{a} / 2"),
    ("square", "a * a", "{a} * {a}"),
    ("cube", "a * a * a", "{a} * {a} * {a}"),
    ("negate", "-a", "-({a})"),
    ("reciprocal", "1 / a", "1 / {a}"),
    ("add one", "a + 1", "{a} + 1"),
    ("subtract one", "a - 1", "{a} - 1"),
)

_UNARY_NAMES: Tuple[str, ...] = tuple(name for name, _s, _t
                                      in UNARY_OPERATIONS)

_UNARY_SAYS: Dict[str, str] = {name: says
                               for name, says, _t in UNARY_OPERATIONS}

_UNARY_DESCRIBED: Dict[str, str] = {name: text
                                    for name, _s, text in UNARY_OPERATIONS}


def _affine_name(p: Fraction, q: Fraction) -> str:
    """The rule name of one affine rule: ``affine(p, q)``."""
    return f"affine({render(p)}, {render(q)})"


def _affine_parts(name: str) -> Optional[Tuple[Fraction, Fraction]]:
    """The exact ``(p, q)`` of an affine rule name, or ``None``."""
    if not (name.startswith("affine(") and name.endswith(")")):
        return None
    pieces = name[len("affine("):-1].split(",")
    if len(pieces) != 2:
        return None
    p, q = _number(pieces[0]), _number(pieces[1])
    if p is None or q is None:
        return None
    return p, q


def _affine_says(p: Fraction, q: Fraction) -> str:
    """The symbolic words of one affine rule: ``p * a + q * b``."""
    if q >= 0:
        return f"{render(p)} * a + {render(q)} * b"
    return f"{render(p)} * a - {render(-q)} * b"


def _says_of(name: str) -> str:
    """The symbolic words of one rule name, declared or affine."""
    if name in _SAYS:
        return _SAYS[name]
    parts = _affine_parts(name)
    if parts is not None:
        return _affine_says(*parts)
    return ""


def _described_of(name: str, a: str, b: str) -> str:
    """The described template of one rule name with both inputs rendered."""
    if name in _DESCRIBED:
        return _DESCRIBED[name].format(a=a, b=b)
    parts = _affine_parts(name)
    if parts is not None:
        p, q = parts
        if q >= 0:
            return f"{render(p)} * {a} + {render(q)} * {b}"
        return f"{render(p)} * {a} - {render(-q)} * {b}"
    raise ValueError(f"unknown rule {name!r}")


def _refusal(precondition: str, text: str, witness: str = "",
             rule: str = "") -> Dict[str, object]:
    return {"ok": False, "answer": "", "value": "", "rule": rule,
            "says": _says_of(rule), "tied": [], "precondition": precondition,
            "witness": witness, "ask_for": {}, "text": text}


def _probe(tied: Sequence[str]) -> Dict[str, object]:
    """A demonstration input that separates every tied rule, with each answer.

    Scans positive integer pairs in a fixed order and takes the first input on
    which the tied operations are all defined and do not all agree.  Exact
    throughout; the answer map names each tied rule's value as a rational.
    """
    for a in range(1, 10):
        for b in range(1, 10):
            values = {name: apply_rule(name, Fraction(a), Fraction(b))
                      for name in tied}
            if any(v is None for v in values.values()):
                continue
            if len({str(v) for v in values.values()}) > 1:
                return {
                    "input": f"{a}, {b}",
                    "answers": {name: render(v) for name, v in values.items()},
                }
    return {}


def _single_near_miss(ranked: Sequence[Dict[str, object]]
                      ) -> Dict[str, object]:
    """The top-ranked operation when it is strictly ahead, else empty."""
    if not ranked:
        return {}
    if (len(ranked) > 1
            and int(ranked[1]["agrees"]) == int(ranked[0]["agrees"])):
        return {}
    return dict(ranked[0])


def _binary_near_misses(demonstrations: Sequence[str],
                        parsed: Sequence[Tuple[Fraction, Fraction, Fraction]]
                        ) -> List[Dict[str, object]]:
    """Declared binary operations ranked by how many demonstrations they fit."""
    total = len(parsed)
    order = {name: index for index, name in enumerate(_NAMES)}
    ranked: List[Dict[str, object]] = []
    for name in _NAMES:
        agrees = 0
        disagrees: List[str] = []
        for line, (a, b, answer) in zip(demonstrations, parsed):
            value = apply_rule(name, a, b)
            if value is not None and value == answer:
                agrees += 1
            else:
                disagrees.append(line)
        if agrees:
            ranked.append({"rule": name, "says": _SAYS[name],
                           "agrees": agrees, "total": total,
                           "disagrees": disagrees})
    ranked.sort(key=lambda item: (-int(item["agrees"]),
                                  order[str(item["rule"])]))
    return ranked


def _unary_near_misses(demonstrations: Sequence[str],
                       parsed: Sequence[Tuple[Fraction, Fraction]]
                       ) -> List[Dict[str, object]]:
    """Declared unary operations ranked by how many demonstrations they fit."""
    total = len(parsed)
    order = {name: index for index, name in enumerate(_UNARY_NAMES)}
    ranked: List[Dict[str, object]] = []
    for name in _UNARY_NAMES:
        agrees = 0
        disagrees: List[str] = []
        for line, (a, answer) in zip(demonstrations, parsed):
            value = apply_unary(name, a)
            if value is not None and value == answer:
                agrees += 1
            else:
                disagrees.append(line)
        if agrees:
            ranked.append({"rule": name, "says": _UNARY_SAYS[name],
                           "agrees": agrees, "total": total,
                           "disagrees": disagrees})
    ranked.sort(key=lambda item: (-int(item["agrees"]),
                                  order[str(item["rule"])]))
    return ranked


def _near_miss_phrase(ranked: Sequence[Dict[str, object]],
                      unary: bool = False) -> str:
    """The words of a near-miss ranking, from the best operation down."""
    kind = "declared unary operation" if unary else "declared operation"
    if not ranked:
        return f"; no {kind} agrees with any demonstration"
    best = int(ranked[0]["agrees"])
    total = int(ranked[0]["total"])
    top = [item for item in ranked if int(item["agrees"]) == best]
    if len(top) == 1:
        item = top[0]
        failed_obj = item.get("disagrees") or []
        failed = [str(line) for line in failed_obj]
        if not failed:
            return (f"; the closest {kind} is {item['rule']}: it agrees "
                    f"with all {total} demonstrations")
        listed = ", ".join(repr(line) for line in failed)
        return (f"; the closest {kind} is {item['rule']}: it agrees with "
                f"{best} of {total} demonstrations and disagrees on {listed}")
    names = ", ".join(str(item["rule"]) for item in top)
    if best == total:
        return (f"; the closest {kind}s agree with all {total} "
                f"demonstrations: {names}")
    return (f"; the closest {kind}s agree with {best} of {total} "
            f"demonstrations: {names}")


def rank_near_misses(demonstrations: Sequence[str]) -> Dict[str, object]:
    """Rank the declared operations by agreement count on the demonstrations.

    One-input demonstrations rank the declared unary operations and two-input
    demonstrations rank the declared binary operations.  Returns ``ok: True``
    with ``total`` (the number of demonstrations), ``near_misses`` (one record
    per operation that agrees with at least one demonstration, ordered by
    agreement count down and then declared order, each with ``rule``, ``says``,
    ``agrees``, ``total`` and ``disagrees``) and ``near_miss`` (the top record
    when it is strictly ahead of the next, else empty).  No demonstration or a
    bad demonstration is a ``data`` refusal; two demonstrations that contradict
    each other are a ``contradiction`` refusal.  Exact throughout.
    """
    if not demonstrations:
        return {**_refusal("data", "refused: no demonstration is given, so no "
                           "near-miss ranking can be made",
                           "no demonstration"),
                "total": 0, "near_misses": [], "near_miss": {}}
    if _all_unary(demonstrations):
        parsed_u: List[Tuple[Fraction, Fraction]] = []
        for line in demonstrations:
            got_u = parse_unary_demonstration(line)
            if got_u is None:
                return {**_unary_refusal(
                    "data", f"refused: the demonstration {line!r} is not one "
                    "rational and a worked rational answer", line),
                    "total": len(demonstrations), "near_misses": [],
                    "near_miss": {}}
            parsed_u.append(got_u)
        contradicted_u = _unary_contradictions(demonstrations, parsed_u)
        if contradicted_u:
            return {**_contradiction_refusal(contradicted_u),
                    "family": "unary", "total": len(demonstrations),
                    "near_misses": [], "near_miss": {}}
        ranked_u = _unary_near_misses(demonstrations, parsed_u)
        words_u = (f"near-miss ranking over {len(demonstrations)} unary "
                   f"demonstrations"
                   + _near_miss_phrase(ranked_u, unary=True))
        return {"ok": True, "answer": "", "value": "", "rule": "",
                "says": "", "tied": [], "precondition": "",
                "witness": "", "ask_for": {}, "family": "unary",
                "total": len(demonstrations), "near_misses": ranked_u,
                "near_miss": _single_near_miss(ranked_u), "text": words_u}
    parsed_b: List[Tuple[Fraction, Fraction, Fraction]] = []
    for line in demonstrations:
        got_b = parse_demonstration(line)
        if got_b is None:
            return {**_refusal(
                "data", f"refused: the demonstration {line!r} is not two "
                "rationals and a worked rational answer", line),
                "total": len(demonstrations), "near_misses": [],
                "near_miss": {}}
        parsed_b.append(got_b)
    contradicted_b = _contradictions(demonstrations, parsed_b)
    if contradicted_b:
        return {**_contradiction_refusal(contradicted_b),
                "total": len(demonstrations), "near_misses": [],
                "near_miss": {}}
    ranked_b = _binary_near_misses(demonstrations, parsed_b)
    words_b = (f"near-miss ranking over {len(demonstrations)} demonstrations"
               + _near_miss_phrase(ranked_b))
    return {"ok": True, "answer": "", "value": "", "rule": "",
            "says": "", "tied": [], "precondition": "", "witness": "",
            "ask_for": {}, "total": len(demonstrations),
            "near_misses": ranked_b,
            "near_miss": _single_near_miss(ranked_b), "text": words_b}


def _tree_leaf(name: str) -> Dict[str, object]:
    """One leaf of a decision tree: a single remaining rule."""
    return {"rule": name, "rules": [name]}


def _tree_probe(tied: Sequence[str], limit: int,
                memo: Dict[Tuple[str, ...], Optional[
                    Tuple[int, int, Dict[str, object]]]]
                ) -> Optional[Tuple[int, int, Dict[str, object]]]:
    """The minimal tree for one tied set: (depth, questions, node), or None.

    Dynamic programming over subsets.  A probe is an input pair ``a, b`` with
    ``1 <= a, b <= limit`` on which every rule of the set is defined and the
    answers fall into at least two groups; branches group rules with the same
    rendered answer.  Cost is the worst-case depth first, then the total number
    of questions, scanning input pairs in a fixed order so ties keep the
    earliest pair.  ``None`` means no probe within the limit separates the set.
    """
    key = tuple(tied)
    if key in memo:
        return memo[key]
    if len(tied) == 1:
        result: Optional[Tuple[int, int, Dict[str, object]]] = (
            0, 0, _tree_leaf(tied[0]))
        memo[key] = result
        return result
    best: Optional[Tuple[int, int, Dict[str, object]]] = None
    for a in range(1, limit + 1):
        for b in range(1, limit + 1):
            values: Dict[str, Optional[Fraction]] = {
                name: apply_rule(name, Fraction(a), Fraction(b))
                for name in tied}
            if any(v is None for v in values.values()):
                continue
            groups: Dict[str, List[str]] = {}
            rendered_values: Dict[str, str] = {}
            for name in tied:
                value = values[name]
                assert value is not None
                rendered_values[name] = render(value)
                groups.setdefault(rendered_values[name], []).append(name)
            if len(groups) < 2:
                continue
            branches: Dict[str, object] = {}
            worst = 0
            questions = 0
            solvable = True
            for rendered, members in groups.items():
                found = _tree_probe(members, limit, memo)
                if found is None:
                    solvable = False
                    break
                depth, count, subtree = found
                branches[rendered] = subtree
                if depth > worst:
                    worst = depth
                questions += count
            if not solvable:
                continue
            cost = (1 + worst, 1 + questions)
            if best is None or cost < (best[0], best[1]):
                best = (cost[0], cost[1], {
                    "input": f"{a}, {b}",
                    "answers": {name: rendered_values[name]
                                for name in tied},
                    "branches": branches,
                    "rules": list(tied),
                })
    memo[key] = best
    return best


def decision_tree(tied: Sequence[str], limit: int = 9) -> Dict[str, object]:
    """The minimal decision tree of separating demonstrations for one tie.

    ``tied`` is one or more distinct declared operation names.  Returns ``ok:
    True`` with ``tree`` (a leaf ``{"rule", "rules"}`` or a probe
    ``{"input", "answers", "branches", "rules"}``), ``depth`` (the fewest
    demonstrations needed in the worst case), ``questions`` (all probe nodes in
    the tree) and ``leaves``.  Probes are input pairs with operands from 1 to
    ``limit``; a tie whose rules no such input separates, an empty or repeated
    tie, an unknown rule name or a limit that is not a positive whole number
    is a ``data`` refusal.
    """
    if (not isinstance(limit, int) or isinstance(limit, bool)
            or limit < 1):
        return _refusal("data", "refused: the probe limit "
                        f"{limit!r} is not a positive whole number",
                        "bad limit")
    names: List[str] = []
    for raw in tied:
        name = str(raw)
        if name not in _SAYS:
            return _refusal("data", f"refused: {name!r} is not a declared "
                            "operation", name)
        if name in names:
            return _refusal("data", f"refused: {name!r} is tied more than "
                            "once", name)
        names.append(name)
    if not names:
        return _refusal("data", "refused: no tied rule is given, so no "
                        "demonstration is needed", "no tied rule")
    ordered = [name for name in _ALL_NAMES if name in names]
    if len(ordered) == 1:
        name = ordered[0]
        return {"ok": True, "depth": 0, "questions": 0, "leaves": 1,
                "tree": _tree_leaf(name),
                "text": f"the rule {name} is already unique, so no "
                        "separating demonstration is needed"}
    found = _tree_probe(ordered, limit, {})
    if found is None:
        return _refusal("data", "refused: no demonstration with operands "
                        f"from 1 to {limit} separates " + ", ".join(ordered),
                        ", ".join(ordered))
    depth, questions, tree = found
    plural = "demonstration" if depth == 1 else "demonstrations"
    root_answers = tree.get("answers") or {}
    shown = ", ".join(f"{rule} gives {value}"
                       for rule, value in root_answers.items())
    return {"ok": True, "depth": depth, "questions": questions,
            "leaves": len(ordered), "tree": tree,
            "text": (f"a minimal decision tree for {', '.join(ordered)} "
                     f"settles the tie in at most {depth} {plural} "
                     f"({questions} in all): the first asks input "
                     f"{tree.get('input', '')} ({shown})")}


def _number(text: str) -> Optional[Fraction]:
    """One exact rational, or ``None`` for a hole or a value not rational."""
    cleaned = text.strip()
    if not cleaned or cleaned.lower() in ("hole", "?", "x"):
        return None
    try:
        return Fraction(cleaned)
    except (ValueError, ZeroDivisionError):
        return None


def parse_demonstration(line: str) -> Optional[Tuple[Fraction, Fraction, Fraction]]:
    """Read ``a, b -> answer`` as three exact rationals; ``None`` if malformed."""
    parts = line.split("->")
    if len(parts) != 2:
        return None
    left = parts[0].split(",")
    if len(left) != 2:
        return None
    a, b, answer = (_number(left[0]), _number(left[1]), _number(parts[1]))
    if a is None or b is None or answer is None:
        return None
    return a, b, answer


def parse_inputs(line: str) -> Optional[Tuple[Fraction, Fraction]]:
    """Read ``a, b`` as two exact rationals; ``None`` if malformed."""
    parts = line.split(",")
    if len(parts) != 2:
        return None
    a, b = _number(parts[0]), _number(parts[1])
    if a is None or b is None:
        return None
    return a, b


def apply_rule(name: str, a: Fraction, b: Fraction) -> Optional[Fraction]:
    """Apply one declared operation exactly; ``None`` when a divisor is zero."""
    if name == "add":
        return a + b
    if name == "subtract":
        return a - b
    if name == "reverse subtract":
        return b - a
    if name == "multiply":
        return a * b
    if name == "divide":
        if b == 0:
            return None
        return a / b
    if name == "reverse divide":
        if a == 0:
            return None
        return b / a
    if name == "average":
        return (a + b) / 2
    if name == "harmonic mean":
        if a + b == 0:
            return None
        return 2 * a * b / (a + b)
    affine = _affine_parts(name)
    if affine is not None:
        p, q = affine
        return p * a + q * b
    parts = _COMPOUND_PARTS.get(name)
    if parts is not None:
        first, second = parts
        middle = apply_rule(first, a, b)
        if middle is None:
            return None
        return apply_rule(second, middle, b)
    raise ValueError(f"unknown operation {name!r}")


def solve_for(name: str, a: Optional[Fraction], b: Optional[Fraction],
              target: Fraction) -> Optional[Fraction]:
    """Solve one missing operand of one declared operation for a target.

    Exactly one of ``a`` and ``b`` is ``None`` (the missing operand).  Returns
    the unique exact rational value of that operand that makes the operation
    give ``target``, or ``None`` when no such rational exists or the value is
    not unique (for example ``? * 0 = 0``).
    """
    if (a is None) == (b is None):
        return None
    affine = _affine_parts(name)
    if affine is not None:
        p, q = affine
        if a is None:
            if p == 0:
                return None
            solved = (target - q * b) / p
        else:
            if q == 0:
                return None
            solved = (target - p * a) / q
        check_a = solved if a is None else a
        check_b = solved if b is None else b
        if apply_rule(name, check_a, check_b) != target:
            return None
        return solved
    parts = _COMPOUND_PARTS.get(name)
    if parts is not None:
        if b is None:
            return None
        first, second = parts
        middle = solve_for(second, None, b, target)
        if middle is None:
            return None
        solved = solve_for(first, None, b, middle)
        if solved is None or apply_rule(name, solved, b) != target:
            return None
        return solved
    known = b if a is None else a
    if name == "add":
        solved = target - known
    elif name == "subtract":
        solved = target + b if a is None else a - target
    elif name == "reverse subtract":
        solved = b - target if a is None else target + a
    elif name == "multiply":
        if known == 0:
            return None
        solved = target / known
    elif name == "divide":
        if a is None:
            if b == 0:
                return None
            solved = target * b
        else:
            if a == 0 or target == 0:
                return None
            solved = a / target
    elif name == "reverse divide":
        if a is None:
            if b == 0 or target == 0:
                return None
            solved = b / target
        else:
            if a == 0:
                return None
            solved = target * a
    elif name == "average":
        solved = 2 * target - known
    elif name == "harmonic mean":
        denominator = 2 * known - target
        if denominator == 0:
            return None
        solved = target * known / denominator
    else:
        raise ValueError(f"unknown operation {name!r}")
    check_a = solved if a is None else a
    check_b = solved if b is None else b
    if apply_rule(name, check_a, check_b) != target:
        return None
    return solved


def _affine_status(parsed: Sequence[Tuple[Fraction, Fraction, Fraction]]
                   ) -> Tuple[str, Optional[Tuple[Fraction, Fraction]]]:
    """Whether the demonstrations fix one affine rule ``p * a + q * b``.

    Returns ``("unique", (p, q))`` when exactly one rational pair satisfies
    every demonstration, ``("underdetermined", None)`` when the system is
    consistent but the input pairs do not pin ``p`` and ``q`` (fewer than two
    non-proportional inputs), and ``("none", None)`` when no pair satisfies
    every demonstration.  Exact throughout.
    """
    rows = list(parsed)
    for i in range(len(rows)):
        a1, b1, c1 = rows[i]
        for j in range(i + 1, len(rows)):
            a2, b2, c2 = rows[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            p = (c1 * b2 - c2 * b1) / det
            q = (a1 * c2 - a2 * c1) / det
            if all(p * a + q * b == answer for a, b, answer in rows):
                return "unique", (p, q)
            return "none", None
    anchor: Optional[Tuple[Fraction, Fraction, Fraction]] = None
    for a, b, answer in rows:
        if a != 0 or b != 0:
            anchor = (a, b, answer)
            break
    if anchor is None:
        if all(answer == 0 for _a, _b, answer in rows):
            return "underdetermined", None
        return "none", None
    a0, b0, c0 = anchor
    for a, b, answer in rows:
        scale = a / a0 if a0 != 0 else b / b0
        if a != scale * a0 or b != scale * b0 or answer != scale * c0:
            return "none", None
    return "underdetermined", None


def _contradictions(lines: Sequence[str],
                    parsed: Sequence[Tuple[Fraction, Fraction, Fraction]]
                    ) -> List[Dict[str, object]]:
    """Input pairs given different stated answers by the demonstrations.

    Returns one record per input pair (in first-seen order) that has two or
    more distinct stated answers: ``input`` (both operands rendered),
    ``answers`` (each distinct answer rendered, in first-seen order) and
    ``demonstrations`` (the first line that stated each answer).  Repeated
    demonstrations with the same answer are not contradictions.  Exact
    throughout.
    """
    order: List[Tuple[Fraction, Fraction]] = []
    seen: Dict[Tuple[Fraction, Fraction], List[Tuple[Fraction, str]]] = {}
    for line, (a, b, answer) in zip(lines, parsed):
        key = (a, b)
        if key not in seen:
            seen[key] = []
            order.append(key)
        if all(value != answer for value, _line in seen[key]):
            seen[key].append((answer, line))
    found: List[Dict[str, object]] = []
    for key in order:
        entries = seen[key]
        if len(entries) > 1:
            found.append({
                "input": f"{render(key[0])}, {render(key[1])}",
                "answers": [render(value) for value, _line in entries],
                "demonstrations": [line for _value, line in entries],
            })
    return found


def _contradiction_refusal(found: Sequence[Dict[str, object]]) -> Dict[str, object]:
    """The ``contradiction`` refusal for one or more contradicted inputs."""
    def one(item: Dict[str, object]) -> str:
        answers = [str(value) for value in item["answers"]]  # type: ignore[union-attr]
        lines = [str(line) for line in item["demonstrations"]]  # type: ignore[union-attr]
        shown = ", ".join(answers)
        listed = " and ".join(repr(line) for line in lines)
        return (f"input {item['input']} has {len(answers)} different stated "
                f"answers, {shown} ({listed})")
    if len(found) == 1:
        text = ("refused: the demonstrations contradict each other: "
                + one(found[0]) + ", so no rule is read")
    else:
        text = ("refused: the demonstrations contradict each other at "
                f"{len(found)} inputs: "
                + "; ".join(one(item) for item in found)
                + ", so no rule is read")
    witness = ", ".join(str(item["input"]) for item in found)
    return {**_refusal("contradiction", text, witness),
            "contradiction": found[0], "contradictions": list(found)}


def fit_affine(demonstrations: Sequence[str]) -> Dict[str, object]:
    """Read the rational parameters ``p`` and ``q`` of ``p * a + q * b``.

    Returns ``ok: True`` with ``p``, ``q`` (rendered rationals), ``rule``
    (``affine(p, q)``) and ``says`` when two demonstrations with
    non-proportional input pairs fix one exact rational pair; every other
    demonstration must then agree with that pair.  No demonstration or a bad
    line is a ``data`` refusal; the same input with different stated answers is
    a ``contradiction`` refusal; an inconsistent system, or one where ``p`` and
    ``q`` are not unique (one demonstration, or proportional input pairs), is
    a ``law`` refusal.
    """
    if not demonstrations:
        return {**_refusal("data", "refused: no demonstration is given, so "
                           "no affine rule can be read", "no demonstration"),
                "p": "", "q": ""}
    parsed: List[Tuple[Fraction, Fraction, Fraction]] = []
    for line in demonstrations:
        got = parse_demonstration(line)
        if got is None:
            return {**_refusal("data", f"refused: the demonstration "
                               f"{line!r} is not two rationals and a worked "
                               "rational answer", line),
                    "p": "", "q": ""}
        parsed.append(got)
    contradicted = _contradictions(demonstrations, parsed)
    if contradicted:
        return {**_contradiction_refusal(contradicted), "p": "", "q": ""}
    status, pair = _affine_status(parsed)
    if status == "unique" and pair is not None:
        p, q = pair
        name = _affine_name(p, q)
        says = _affine_says(p, q)
        return {"ok": True, "answer": "", "value": "", "rule": name,
                "says": says, "tied": [name], "precondition": "",
                "witness": "", "ask_for": {}, "p": render(p),
                "q": render(q),
                "text": f"the affine rule is {name}: {says}"}
    if status == "underdetermined":
        return {**_refusal("law", "refused: the demonstrations do not "
                           f"determine a unique affine rule {AFFINE_FAMILY}: "
                           "p and q have more than one solution, so none is "
                           "named", ", ".join(demonstrations)),
                "p": "", "q": ""}
    return {**_refusal("law", f"refused: no affine rule {AFFINE_FAMILY} "
                       "fits every demonstration",
                       ", ".join(demonstrations)),
            "p": "", "q": ""}


def fits(name: str, demonstrations: Sequence[Tuple[Fraction, Fraction, Fraction]]) -> bool:
    """Whether one operation reproduces every worked answer exactly."""
    for a, b, answer in demonstrations:
        got = apply_rule(name, a, b)
        if got is None or got != answer:
            return False
    return True

def _all_unary(lines: Sequence[str]) -> bool:
    """Whether every demonstration line has one input, not two."""
    if not lines:
        return False
    for line in lines:
        if not isinstance(line, str) or "->" not in line:
            return False
        if "," in line.split("->", 1)[0]:
            return False
    return True


def parse_unary_demonstration(line: str) -> Optional[Tuple[Fraction, Fraction]]:
    """Read ``a -> answer`` as two exact rationals; ``None`` if malformed."""
    parts = line.split("->")
    if len(parts) != 2 or "," in parts[0]:
        return None
    a, answer = _number(parts[0]), _number(parts[1])
    if a is None or answer is None:
        return None
    return a, answer


def parse_unary_input(line: str) -> Optional[Fraction]:
    """Read ``a`` as one exact rational; ``None`` if malformed."""
    if "," in line or "->" in line:
        return None
    return _number(line)


def apply_unary(name: str, a: Fraction) -> Optional[Fraction]:
    """Apply one declared unary operation exactly; ``None`` on a zero divisor."""
    if name == "double":
        return 2 * a
    if name == "halve":
        return a / 2
    if name == "square":
        return a * a
    if name == "cube":
        return a * a * a
    if name == "negate":
        return -a
    if name == "reciprocal":
        if a == 0:
            return None
        return 1 / a
    if name == "add one":
        return a + 1
    if name == "subtract one":
        return a - 1
    raise ValueError(f"unknown unary operation {name!r}")


def fits_unary(name: str, demonstrations: Sequence[Tuple[Fraction, Fraction]]) -> bool:
    """Whether one unary operation reproduces every worked answer exactly."""
    for a, answer in demonstrations:
        got = apply_unary(name, a)
        if got is None or got != answer:
            return False
    return True


def _unary_refusal(precondition: str, text: str, witness: str = "",
                   rule: str = "") -> Dict[str, object]:
    return {"ok": False, "answer": "", "value": "", "rule": rule,
            "says": _UNARY_SAYS.get(rule, ""), "tied": [],
            "precondition": precondition, "witness": witness, "ask_for": {},
            "family": "unary", "text": text}


def _probe_unary(tied: Sequence[str]) -> Dict[str, object]:
    """A unary demonstration input that separates the tied unary rules."""
    for step in range(1, 10):
        a = Fraction(step)
        values = {name: apply_unary(name, a) for name in tied}
        if any(v is None for v in values.values()):
            continue
        if len({str(v) for v in values.values()}) > 1:
            return {"input": render(a),
                    "answers": {name: render(v) for name, v in values.items()}}
    return {}


def _unary_contradictions(lines: Sequence[str],
                          parsed: Sequence[Tuple[Fraction, Fraction]]
                          ) -> List[Dict[str, object]]:
    """Unary inputs given different stated answers by the demonstrations."""
    order: List[Fraction] = []
    seen: Dict[Fraction, List[Tuple[Fraction, str]]] = {}
    for line, (a, answer) in zip(lines, parsed):
        if a not in seen:
            seen[a] = []
            order.append(a)
        if all(value != answer for value, _line in seen[a]):
            seen[a].append((answer, line))
    found: List[Dict[str, object]] = []
    for a in order:
        entries = seen[a]
        if len(entries) > 1:
            found.append({
                "input": render(a),
                "answers": [render(value) for value, _line in entries],
                "demonstrations": [line for _value, line in entries],
            })
    return found


def induce_unary(demonstrations: Sequence[str]) -> Dict[str, object]:
    """Read the unique declared unary rule that fits every demonstration.

    Each demonstration gives one input and its worked answer (``2 -> 4``).
    Returns ``ok: True`` with the rule name, its words and ``family``
    ``unary``, or a refusal naming the precondition that failed: ``data`` for
    no demonstration or a value that is not a rational, ``contradiction`` when
    the same input has different stated answers, ``law`` when no declared
    unary operation fits every demonstration, and ``ambiguity`` when more than
    one fits (with every tied rule and a separating input in ``ask_for``).
    """
    if not demonstrations:
        return _unary_refusal(
            "data", "refused: no demonstration is given, so no unary rule "
            "can be read", "no demonstration")
    parsed: List[Tuple[Fraction, Fraction]] = []
    for line in demonstrations:
        got = parse_unary_demonstration(line)
        if got is None:
            return _unary_refusal(
                "data", f"refused: the demonstration {line!r} is not one "
                "rational and a worked rational answer", line)
        parsed.append(got)
    contradicted = _unary_contradictions(demonstrations, parsed)
    if contradicted:
        return {**_contradiction_refusal(contradicted),
                "family": "unary"}
    tied = [name for name in _UNARY_NAMES if fits_unary(name, parsed)]
    if not tied:
        ranked_u = _unary_near_misses(demonstrations, parsed)
        return {**_unary_refusal(
            "law",
            "refused: no declared unary operation fits every demonstration, "
            "so no unary rule is read"
            + _near_miss_phrase(ranked_u, unary=True),
            "none of the declared unary operations"),
            "near_misses": ranked_u,
            "near_miss": _single_near_miss(ranked_u)}
    if len(tied) > 1:
        probe = _probe_unary(tied)
        ask = ""
        if probe:
            answers = ", ".join(f"{name} gives {value}"
                                 for name, value in probe["answers"].items())
            ask = (f"; ask for a demonstration with input {probe['input']} "
                   f"({answers}) to settle the tie")
        return {**_unary_refusal(
            "ambiguity",
            "refused: more than one declared unary operation fits every "
            "demonstration: " + ", ".join(tied) + ask,
            ", ".join(tied)),
            "tied": tied, "ask_for": probe}
    name = tied[0]
    says = _UNARY_SAYS[name]
    return {"ok": True, "answer": "", "value": "", "rule": name,
            "says": says, "tied": [name], "precondition": "",
            "witness": "", "ask_for": {}, "family": "unary",
            "text": f"the unary rule is {name}: {says}"}


def work_out_unary(demonstrations: Sequence[str],
                   new_input: str) -> Dict[str, object]:
    """Read the unary rule and apply it to one new input or check an answer.

    A new input is one rational (``5``), which asks for the answer, or one
    rational and a stated answer (``4 -> 17``), which checks whether that
    answer holds under the unique unary rule (``holds``, ``stated``, the
    exact rule answer in ``answer``/``value``, ``described`` and
    ``relation``).  A zero divisor is a ``data`` refusal.
    """
    read = induce_unary(demonstrations)
    if not read["ok"]:
        return read
    name = str(read["rule"])
    says = _UNARY_SAYS[name]
    text_input = str(new_input).strip()
    if "->" in text_input:
        parts = text_input.split("->")
        if len(parts) != 2 or "," in parts[0]:
            return _unary_refusal(
                "data", f"refused: the proposed unary answer "
                f"{new_input!r} is not 'a -> answer'", new_input, name)
        a = parse_unary_input(parts[0])
        target = _number(parts[1])
        if a is None or target is None:
            return _unary_refusal(
                "data", f"refused: the proposed unary answer "
                f"{new_input!r} is not one rational and a stated rational "
                "answer", new_input, name)
        value = apply_unary(name, a)
        if value is None:
            return _unary_refusal(
                "data", "refused: the chosen unary operation divides by "
                "zero on the proposed answer, so no answer is defined",
                new_input, name)
        rendered = render(value)
        stated = render(target)
        described = _UNARY_DESCRIBED[name].format(a=render(a))
        relation = f"{described} = {rendered}"
        holds = value == target
        if holds:
            words = (f"{relation} holds under {name}: the stated worked "
                     f"answer {stated} is correct")
        else:
            words = (f"{relation} under {name}: the stated worked answer "
                     f"{stated} does not hold; the rule gives {rendered}")
        return {"ok": True, "answer": rendered, "value": rendered,
                "rule": name, "says": says, "tied": [name],
                "precondition": "", "witness": "", "ask_for": {},
                "family": "unary", "described": described,
                "relation": relation, "holds": holds, "stated": stated,
                "text": words}
    a = parse_unary_input(text_input)
    if a is None:
        return _unary_refusal(
            "data", f"refused: the new input {new_input!r} is not one "
            "rational", new_input, name)
    value = apply_unary(name, a)
    if value is None:
        return _unary_refusal(
            "data", "refused: the chosen unary operation divides by zero "
            "on the new input, so no answer is defined", new_input, name)
    rendered = render(value)
    described = _UNARY_DESCRIBED[name].format(a=render(a))
    return {"ok": True, "answer": rendered, "value": rendered,
            "rule": name, "says": says, "tied": [name],
            "precondition": "", "witness": "", "ask_for": {},
            "family": "unary", "described": described,
            "text": f"{described} = {rendered}"}


def _conflicts(lines: Sequence[str],
               parsed: Sequence[Tuple[Fraction, Fraction, Fraction]]) -> List[Dict[str, str]]:
    """Demonstrations whose removal leaves exactly one fitting operation."""
    found: List[Dict[str, str]] = []
    for index, line in enumerate(lines):
        rest = list(parsed[:index]) + list(parsed[index + 1:])
        if not rest:
            continue
        tied = [name for name in _NAMES if fits(name, rest)]
        if len(tied) == 1:
            found.append({"demonstration": line, "rule": tied[0],
                          "says": _SAYS[tied[0]]})
    return found


def induce_rule(demonstrations: Sequence[str]) -> Dict[str, object]:
    """Read the unique declared rule that fits every demonstration.

    A single declared operation is tried first, then the 64 compound rules,
    then the rational-parameter affine family ``p * a + q * b`` (named
    ``affine(p, q)``, with ``p`` and ``q`` in the result).  Returns ``ok:
    True`` with the rule name and its words, or a refusal naming the
    precondition that failed: ``data`` for no demonstration or a value that is
    not a rational, ``contradiction`` when two demonstrations give the same
    input with different stated answers (before any rule is tried, with
    ``contradiction`` and ``contradictions``), ``law`` when no declared rule
    fits (naming a single conflicting demonstration in ``outlier`` when
    removing it leaves a unique rule, and listing ``outlier_candidates`` when
    several removals could; an affine system left undetermined by proportional
    inputs is a ``law`` refusal and says so), and ``ambiguity`` when more than
    one fits (with every tied rule named).
    """
    if not demonstrations:
        return _refusal("data", "refused: no demonstration is given, so no "
                        "rule can be read", "no demonstration")
    parsed: List[Tuple[Fraction, Fraction, Fraction]] = []
    for line in demonstrations:
        got = parse_demonstration(line)
        if got is None:
            return _refusal("data", f"refused: the demonstration {line!r} is "
                            "not two rationals and a worked rational answer",
                            line)
        parsed.append(got)
    contradicted = _contradictions(demonstrations, parsed)
    if contradicted:
        return _contradiction_refusal(contradicted)
    tied = [name for name in _NAMES if fits(name, parsed)]
    if not tied:
        tied = [name for name in COMPOUND_NAMES if fits(name, parsed)]
    if not tied:
        affine_state, affine_pair = _affine_status(parsed)
        if affine_state == "unique" and affine_pair is not None:
            p, q = affine_pair
            name = _affine_name(p, q)
            says = _affine_says(p, q)
            return {"ok": True, "answer": "", "value": "", "rule": name,
                    "says": says, "tied": [name], "precondition": "",
                    "witness": "", "ask_for": {}, "p": render(p),
                    "q": render(q),
                    "text": f"the rule is {name}: {says}"}
    if not tied:
        conflicts = _conflicts(demonstrations, parsed)
        text = ("refused: no declared operation fits every demonstration, "
                "so no rule is read")
        if affine_state == "underdetermined":
            text += (f"; an affine rule {AFFINE_FAMILY} is not determined "
                     "uniquely by these demonstrations, so none is named")
        if len(conflicts) == 1:
            one = conflicts[0]
            text += (f"; removing the demonstration "
                     f"{one['demonstration']!r} leaves {one['rule']} "
                     f"({one['says']}), so that demonstration is the one "
                     "conflict")
        elif len(conflicts) > 1:
            listed = ", ".join(
                f"{item['demonstration']!r} leaves {item['rule']}"
                for item in conflicts)
            text += (f"; more than one demonstration could be the conflict "
                     f"({listed}), so none is named")
        outlier = conflicts[0] if len(conflicts) == 1 else {}
        ranked = _binary_near_misses(demonstrations, parsed)
        text += _near_miss_phrase(ranked)
        return {**_refusal("law", text, "none of the declared operations"),
                "outlier": outlier, "outlier_candidates": conflicts,
                "near_misses": ranked,
                "near_miss": _single_near_miss(ranked)}
    if len(tied) > 1:
        probe = _probe(tied)
        kind = ("rule" if any(name in _COMPOUND_PARTS for name in tied)
                else "operation")
        ask = ""
        if probe:
            answers = ", ".join(f"{name} gives {value}"
                                 for name, value in probe["answers"].items())
            ask = (f"; ask for a demonstration with input {probe['input']} "
                   f"({answers}) to settle the tie")
        tree_result = decision_tree(tied)
        tree_fields: Dict[str, object] = {}
        tree_phrase = ""
        if tree_result.get("ok"):
            depth = int(tree_result["depth"])
            questions = int(tree_result["questions"])
            tree_fields = {"tree": tree_result["tree"],
                           "tree_depth": depth,
                           "tree_questions": questions}
            plural = "demonstration" if depth == 1 else "demonstrations"
            tree_phrase = ("; a minimal decision tree settles the tie in at "
                           f"most {depth} {plural} ({questions} in all)")
        return {**_refusal("ambiguity",
                           f"refused: more than one declared {kind} fits "
                           "every demonstration: " + ", ".join(tied) + ask
                           + tree_phrase,
                           ", ".join(tied)),
                "tied": tied, "ask_for": probe, **tree_fields}
    name = tied[0]
    return {"ok": True, "answer": "", "value": "", "rule": name,
            "says": _says_of(name), "tied": [name], "precondition": "",
            "witness": "", "ask_for": {},
            "text": f"the rule is {name}: {_says_of(name)}"}


def _is_hole(text: str) -> bool:
    """Whether a slot is a hole (empty, ``?``, ``hole`` or ``x``)."""
    return text.strip().lower() in ("", "hole", "?", "x")


def _read_new_pair(line: str) -> Tuple[str, str, Optional[Fraction],
                                        Optional[Fraction], Optional[Fraction]]:
    """Read ``a, b -> answer`` and classify it as a solve or a check.

    Returns ``(error, mode, a, b, target)``; ``error`` is empty on success and
    ``mode`` is ``solve`` when exactly one operand is a hole (the missing
    operand) or ``check`` when both operands are rationals (a proposed answer
    to check).
    """
    parts = line.split("->")
    if len(parts) != 2:
        return (f"the new pair {line!r} is not 'a, b -> answer'", "",
                None, None, None)
    left = parts[0].split(",")
    if len(left) != 2:
        return (f"the new pair {line!r} is not two operands and a stated answer",
                "", None, None, None)
    holes = 0
    values: List[Optional[Fraction]] = []
    for slot in left:
        if _is_hole(slot):
            holes += 1
            values.append(None)
        else:
            value = _number(slot)
            if value is None:
                return (f"the new pair {line!r} has an operand that is not a "
                        "rational", "", None, None, None)
            values.append(value)
    if _is_hole(parts[1]):
        return (f"the new pair {line!r} has no stated rational answer", "",
                None, None, None)
    target = _number(parts[1])
    if target is None:
        return (f"the new pair {line!r} has a stated answer that is not a "
                "rational", "", None, None, None)
    if holes > 1:
        return (f"the new pair {line!r} must have one missing input operand "
                f"or none for a check, not {holes}", "", None, None, None)
    mode = "solve" if holes == 1 else "check"
    return "", mode, values[0], values[1], target


_Pending = Tuple[str, Optional[Fraction], Optional[Fraction],
                 Optional[Fraction], str]


def _fill_pending(name: str, pending: Sequence[_Pending]
                  ) -> Tuple[List[Dict[str, str]],
                             Optional[Dict[str, object]]]:
    """Fill set-aside demonstrations under one rule, or return a refusal."""
    filled: List[Dict[str, str]] = []
    for kind, a, b, target, line in pending:
        if kind == "answer":
            assert a is not None and b is not None
            value = apply_rule(name, a, b)
            if value is None:
                return [], _refusal(
                    "data", "refused: the chosen operation divides by zero on "
                    f"the missing worked answer {line!r}, so no answer is "
                    "defined", line, name)
            rendered = render(value)
            described_line = _described_of(name, render(a), render(b))
            filled.append({"demonstration": line,
                           "line": f"{render(a)}, {render(b)} -> {rendered}",
                           "described": described_line, "answer": rendered,
                           "rule": name})
        else:
            assert target is not None
            solved = solve_for(name, a, b, target)
            if solved is None:
                if name in _COMPOUND_PARTS and b is None:
                    return [], _refusal(
                        "data", "refused: a compound rule does not fill a "
                        f"missing second input operand in demonstration "
                        f"{line!r}", line, name)
                return [], _refusal(
                    "data", "refused: no unique rational operand exists on the "
                    f"missing input of demonstration {line!r}, so it cannot be "
                    "filled", line, name)
            first = a if a is not None else solved
            second = b if b is not None else solved
            missing = "a" if a is None else "b"
            rendered_answer = render(target)
            described_line = _described_of(name, render(first),
                                           render(second))
            filled.append({"demonstration": line,
                           "line": f"{render(first)}, {render(second)} -> "
                                   f"{rendered_answer}",
                           "described": described_line,
                           "answer": rendered_answer, "rule": name,
                           "missing": missing, "solved": render(solved)})
    return filled, None


def _filled_extra(filled: Sequence[Dict[str, str]]) -> str:
    """The ``; filled ...`` words for a list of filled demonstrations."""
    if not filled:
        return ""
    return "; filled " + "; ".join(
        f"{f['demonstration']} as {f['line']} ({f['described']} = "
        f"{f['answer']})" for f in filled)


def _other_fits(name: str, first: Fraction, second: Fraction,
                target: Fraction) -> List[Dict[str, str]]:
    """Other declared operations that give the stated answer on these inputs."""
    found: List[Dict[str, str]] = []
    for other, says, _text in OPERATIONS:
        if other == name:
            continue
        value = apply_rule(other, first, second)
        if value is None or value != target:
            continue
        described = _described_of(other, render(first), render(second))
        found.append({"rule": other, "says": says,
                      "relation": f"{described} = {render(value)}"})
    return found


def _other_phrase(other_rules: Sequence[Dict[str, str]]) -> str:
    """Name other operations that give the stated answer, or say none does."""
    if not other_rules:
        return ("no other declared operation gives the stated answer for "
                "those inputs")
    listed = "; ".join(f"{item['rule']} gives {item['relation']}"
                       for item in other_rules)
    if len(other_rules) == 1:
        return f"another declared operation gives the stated answer: {listed}"
    return f"other declared operations give the stated answer: {listed}"


def _separating(name: str,
                other_rules: Sequence[Dict[str, str]]) -> List[Dict[str, object]]:
    """A separating demonstration input for the rule against each alternative."""
    found: List[Dict[str, object]] = []
    for item in other_rules:
        other = str(item["rule"])
        probe = _probe([name, other])
        if not probe:
            continue
        found.append({"rule": other, "input": str(probe["input"]),
                      "answers": dict(probe["answers"])})
    return found


def _separating_phrase(name: str,
                       separating: Sequence[Dict[str, object]]) -> str:
    """Ask for a demonstration that separates the rule from each alternative."""
    parts: List[str] = []
    for item in separating:
        answers_obj = item.get("answers") or {}
        answers = ", ".join(f"{rule} gives {value}"
                            for rule, value in answers_obj.items())
        parts.append(f"ask for a demonstration with input {item['input']} "
                     f"({answers}) to separate {name} from {item['rule']}")
    return "; ".join(parts)


def _checked(name: str, line: str
             ) -> Tuple[Optional[Dict[str, object]],
                        Optional[Dict[str, object]]]:
    """Check one proposed worked answer under one rule, or refuse it."""
    error, mode, first, second, target = _read_new_pair(line)
    if error:
        return None, _refusal(
            "data", f"refused: the proposed worked answer {line!r} is "
            f"invalid: {error}", line, name)
    if (mode != "check" or first is None or second is None
            or target is None):
        return None, _refusal(
            "data", "refused: a proposed worked answer "
            f"{line!r} must give two rational operands and a stated rational "
            "answer", line, name)
    got = apply_rule(name, first, second)
    if got is None:
        return None, _refusal(
            "data", "refused: the chosen operation divides by zero on the "
            f"proposed answer {line!r}, so no answer is defined", line, name)
    rendered = render(got)
    stated = render(target)
    described = _described_of(name, render(first), render(second))
    holds = got == target
    others = [] if holds else _other_fits(name, first, second, target)
    separating = [] if holds else _separating(name, others)
    return {
        "proposed": line,
        "holds": holds,
        "stated": stated,
        "answer": rendered,
        "value": rendered,
        "described": described,
        "relation": f"{described} = {rendered}",
        "other_rules": others,
        "separating": separating,
    }, None


def work_out(demonstrations: Sequence[str],
             new_input: str) -> Dict[str, object]:
    """Read the rule from the demonstrations and apply it to one new pair.

    A demonstration with one hole -- a missing worked answer (``2, 3 -> ?``)
    or one missing input operand with a rational answer (``?, 5 -> 15``) -- is
    set aside while the unique rule is read from the complete demonstrations,
    then filled from that rule and returned in ``filled``.  An unfillable hole
    (two holes, no complete demonstration, or no unique rational operand) is a
    ``data`` refusal.

    The new pair is two rationals (``3, 5``), which asks for the answer; two
    slots with exactly one hole and a stated answer (``?, 5 -> 15`` or
    ``3, ? -> 15``), which solves for the missing input operand; or two
    rational operands and a stated answer (``3, 5 -> 15``), which checks
    whether that answer holds under the unique rule and reports ``holds``,
    ``stated`` and the exact rule answer.  Several proposed answers separated
    by ``;`` (``3, 5 -> 15 ; 3, 6 -> 17``) are checked against the same rule
    and returned in ``checks``.  A proposed answer that does not hold carries
    ``other_rules``: every other declared operation that gives the stated
    answer on those inputs, with its exact relation, or an empty list when
    none does, and ``separating`` asks for the missing demonstration that
    separates the unique rule from each such operation (an input pair and the
    exact answer each rule gives on it).  A pair with no unique rational
    operand or a check that divides by zero is a ``data`` refusal.  When two
    complete demonstrations give the same input with different stated answers,
    the read is a ``contradiction`` refusal carrying the input, answers and
    demonstration lines in ``contradiction`` and ``contradictions``, and
    nothing is filled.
    """
    if _all_unary(demonstrations):
        return work_out_unary(demonstrations, new_input)
    complete: List[str] = []
    pending: List[Tuple[str, Optional[Fraction], Optional[Fraction],
                        Optional[Fraction], str]] = []
    for line in demonstrations:
        parts = line.split("->")
        if len(parts) == 2:
            left = parts[0].split(",")
            if len(left) == 2:
                a_text, b_text = left
                answer_text = parts[1]
                a_hole = _is_hole(a_text)
                b_hole = _is_hole(b_text)
                answer_hole = _is_hole(answer_text)
                if answer_hole and (a_hole or b_hole):
                    return _refusal("data", f"refused: the demonstration "
                                    f"{line!r} has a hole in a worked answer "
                                    "and in an input, so it cannot be filled",
                                    line)
                if answer_hole:
                    a, b = _number(a_text), _number(b_text)
                    if a is None or b is None:
                        return _refusal("data", f"refused: the demonstration "
                                        f"{line!r} is not two rationals and a "
                                        "missing worked answer", line)
                    pending.append(("answer", a, b, None, line))
                    continue
                if a_hole or b_hole:
                    if a_hole and b_hole:
                        return _refusal("data", f"refused: the demonstration "
                                        f"{line!r} has two missing input "
                                        "operands, so it cannot be filled", line)
                    known = _number(b_text) if a_hole else _number(a_text)
                    answer = _number(answer_text)
                    if known is None or answer is None:
                        return _refusal("data", f"refused: the demonstration "
                                        f"{line!r} is not one rational input, "
                                        "one missing input and a rational "
                                        "answer", line)
                    pending.append(("input",
                                    None if a_hole else known,
                                    None if b_hole else known,
                                    answer, line))
                    continue
        complete.append(line)
    if pending and not complete:
        return _refusal("data", "refused: no complete demonstration is given, "
                        "so no rule can be read", "no complete demonstration")
    read = induce_rule(complete)
    if not read["ok"]:
        if str(read.get("precondition")) == "law" and pending:
            outlier_obj = read.get("outlier")
            outlier = outlier_obj if isinstance(outlier_obj, dict) else {}
            candidate = str(outlier.get("rule", ""))
            if candidate:
                filled, refusal = _fill_pending(candidate, pending)
                if refusal is not None:
                    return {**refusal, "outlier": outlier,
                            "outlier_candidates":
                                read.get("outlier_candidates") or [],
                            "text": (
                                f"{refusal['text']}; the law refusal named "
                                f"{outlier.get('demonstration', '')!r} as the "
                                f"one conflict, leaving {candidate}")}
                return {**read, "filled": filled,
                        "text": (f"{read['text']}; under {candidate}"
                                 f"{_filled_extra(filled)}")}
        return read
    name = str(read["rule"])
    affine_p = str(read.get("p", ""))
    affine_q = str(read.get("q", ""))
    filled, refusal = _fill_pending(name, pending)
    if refusal is not None:
        return refusal
    extra = _filled_extra(filled)
    if "->" in new_input:
        if ";" in new_input:
            pieces = [part.strip() for part in new_input.split(";")
                      if part.strip()]
            if not pieces:
                return _refusal("data", f"refused: the new input "
                                f"{new_input!r} has no proposed worked answer",
                                new_input, name)
            checks: List[Dict[str, object]] = []
            for piece in pieces:
                checked, refusal = _checked(name, piece)
                if refusal is not None:
                    return refusal
                assert checked is not None
                checks.append(checked)
            held = sum(1 for item in checks if item["holds"])
            failed = len(checks) - held
            details = []
            for item in checks:
                relation = str(item["relation"])
                if item["holds"]:
                    details.append(f"{item['proposed']} holds ({relation})")
                else:
                    others_obj = item.get("other_rules")
                    others = (others_obj if isinstance(others_obj, list)
                              else [])
                    sep_obj = item.get("separating")
                    sep_list = (sep_obj if isinstance(sep_obj, list)
                                else [])
                    sep = _separating_phrase(name, sep_list)
                    sep_phrase = f"; {sep}" if sep else ""
                    details.append(
                        f"{item['proposed']} does not hold ({relation}, the "
                        f"rule gives {item['answer']}; stated "
                        f"{item['stated']}; {_other_phrase(others)}"
                        f"{sep_phrase})")
            words = (f"under {name}, {held} of {len(checks)} proposed answers "
                     f"hold: " + "; ".join(details))
            return {"ok": True, "answer": "", "value": "", "rule": name,
                    "says": _says_of(name), "p": affine_p, "q": affine_q,
                    "tied": [name], "precondition": "",
                    "witness": "", "ask_for": {}, "described": "",
                    "relation": "", "holds": held == len(checks),
                    "stated": "", "checks": checks, "checked": len(checks),
                    "held": held, "failed": failed, "filled": filled,
                    "other_rules": [], "separating": [],
                    "text": f"{words}{extra}"}
        error, mode, first, second, target = _read_new_pair(new_input)
        if error:
            return _refusal("data", f"refused: {error}", new_input, name)
        assert target is not None
        if mode == "solve":
            solved = solve_for(name, first, second, target)
            if solved is None:
                if name in _COMPOUND_PARTS and second is None:
                    return _refusal(
                        "data", "refused: a compound rule does not solve for "
                        f"the second operand on the new pair {new_input!r}; "
                        "give both operands", new_input, name)
                return _refusal("data", "refused: no unique rational operand "
                                f"exists on the new pair {new_input!r} that "
                                f"gives {render(target)} under {name}",
                                new_input, name)
            first_value = first if first is not None else solved
            second_value = second if second is not None else solved
            missing = "a" if first is None else "b"
            label = "first" if missing == "a" else "second"
            described = _described_of(name, render(first_value),
                                      render(second_value))
            relation = f"{described} = {render(target)}"
            rendered = render(solved)
            return {"ok": True, "answer": rendered, "value": rendered,
                    "rule": name, "says": _says_of(name), "p": affine_p,
                    "q": affine_q, "tied": [name],
                    "precondition": "", "witness": "", "ask_for": {},
                    "described": described, "missing": missing,
                    "relation": relation, "filled": filled,
                    "text": f"the missing {label} operand {missing} is "
                            f"{rendered}: {relation}{extra}"}
        checked, refusal = _checked(name, new_input)
        if refusal is not None:
            return refusal
        assert checked is not None
        holds = bool(checked["holds"])
        rendered = str(checked["answer"])
        stated = str(checked["stated"])
        described = str(checked["described"])
        relation = str(checked["relation"])
        others_obj = checked.get("other_rules")
        others = others_obj if isinstance(others_obj, list) else []
        sep_obj = checked.get("separating")
        separating = sep_obj if isinstance(sep_obj, list) else []
        if holds:
            words = (f"{relation} holds under {name}: the stated worked "
                     f"answer {stated} is correct")
        else:
            sep = _separating_phrase(name, separating)
            sep_phrase = f"; {sep}" if sep else ""
            words = (f"{relation} under {name}: the stated worked answer "
                     f"{stated} does not hold; the rule gives {rendered}; "
                     f"{_other_phrase(others)}{sep_phrase}")
        return {"ok": True, "answer": rendered, "value": rendered,
                "rule": name, "says": _says_of(name), "p": affine_p,
                "q": affine_q, "tied": [name],
                "precondition": "", "witness": "", "ask_for": {},
                "described": described, "relation": relation,
                "holds": holds, "stated": stated, "filled": filled,
                "other_rules": others, "separating": separating,
                "text": f"{words}{extra}"}
    pair = parse_inputs(new_input)
    if pair is None:
        return _refusal("data", f"refused: the new input {new_input!r} is "
                        "not two rationals", new_input, name)
    a, b = pair
    got = apply_rule(name, a, b)
    if got is None:
        return _refusal("data", "refused: the chosen operation divides by "
                        "zero on the new input, so no answer is defined",
                        new_input, name)
    rendered = render(got)
    described = _described_of(name, render(a), render(b))
    return {"ok": True, "answer": rendered, "value": rendered, "rule": name,
            "says": _says_of(name), "p": affine_p, "q": affine_q,
            "tied": [name], "precondition": "",
            "witness": "", "ask_for": {}, "described": described,
            "filled": filled, "text": f"{described} = {rendered}{extra}"}


def _loop_fields(asked: Sequence[Dict[str, object]], budget: int,
                 stopped: str, budget_exhausted: bool) -> Dict[str, object]:
    """The ask-loop record carried by every result of ``ask_until_unique``."""
    return {"rounds": len(asked), "asked": list(asked), "budget": budget,
            "stopped": stopped, "budget_exhausted": budget_exhausted,
            "fed": [str(item["demonstration"]) for item in asked]}


def _asked_phrase(asked: Sequence[Dict[str, object]]) -> str:
    """The words naming the separating demonstrations that were asked for."""
    if not asked:
        return "no separating demonstration was asked"
    return "asked " + "; ".join(
        f"{item['input']} -> {item['answer']}" for item in asked)


def ask_until_unique(demonstrations: Sequence[str], new_input: str,
                     oracle: Callable[[Dict[str, object]], Optional[str]],
                     budget: int = _ASK_BUDGET) -> Dict[str, object]:
    """Close the ask loop: feed separating demonstrations back until unique.

    Reads the rule from the demonstrations and the new pair through
    ``work_out``.  When the read is ambiguous and asks for a separating
    demonstration (``ask_for``), the caller's ``oracle`` is called with that
    probe (``{"input": ..., "answers": {rule: value, ...}}``) and returns the
    answer on that input; the demonstration ``input -> answer`` is fed back in
    and the rule is read again.  The loop stops when the rule is unique, when
    the oracle declines (returns ``None``), when the read is a refusal other
    than ambiguity (for example a ``law`` refusal after an off-list answer), or
    when the budget of asks runs out with the rule still not unique.

    Every result carries ``asked`` (each asked input, the tied rules before the
    ask, the rendered answer and the fed demonstration), ``rounds``, ``budget``,
    ``stopped`` (``unique``, ``budget``, ``declined`` or ``refused``),
    ``budget_exhausted`` and ``fed`` (the fed demonstration lines).  A budget
    that is not a non-negative whole number, a non-callable oracle or an
    oracle answer that is not a rational is a ``data`` refusal.
    """
    if (not isinstance(budget, int) or isinstance(budget, bool)
            or budget < 0):
        safe = budget if isinstance(budget, int) and not isinstance(
            budget, bool) else 0
        return {**_refusal("data", "refused: the ask budget "
                            f"{budget!r} is not a non-negative whole number",
                            "bad budget"),
                **_loop_fields([], safe, "refused", False)}
    if not callable(oracle):
        return {**_refusal("data", "refused: the ask oracle is not "
                            "callable", getattr(oracle, "__name__", "oracle")),
                **_loop_fields([], budget, "refused", False)}
    demos = list(demonstrations)
    asked: List[Dict[str, object]] = []
    while True:
        read = work_out(demos, new_input)
        if read["ok"]:
            if asked:
                read = {**read, "text": (
                    f"{read['text']}; {_asked_phrase(asked)} and read the "
                    f"unique rule {read['rule']}")}
            return {**read, **_loop_fields(asked, budget, "unique", False)}
        if str(read.get("precondition")) != "ambiguity":
            if asked:
                read = {**read, "text": (
                    f"{read['text']}; {_asked_phrase(asked)}")}
            return {**read, **_loop_fields(asked, budget, "refused", False)}
        probe_obj = read.get("ask_for")
        probe = probe_obj if isinstance(probe_obj, dict) else {}
        if not probe:
            if asked:
                read = {**read, "text": (
                    f"{read['text']}; {_asked_phrase(asked)}")}
            return {**read, **_loop_fields(asked, budget, "refused", False)}
        if len(asked) >= budget:
            read = {**read, "text": (
                f"{read['text']}; {_asked_phrase(asked)}, and the budget of "
                f"{budget} runs out with the rule still not unique")}
            return {**read, **_loop_fields(asked, budget, "budget", True)}
        answer = oracle(probe)
        if answer is None:
            read = {**read, "text": (
                f"{read['text']}; {_asked_phrase(asked)}, and the oracle "
                "gives no answer")}
            return {**read, **_loop_fields(asked, budget, "declined", False)}
        value = _number(str(answer))
        probe_input = str(probe.get("input", ""))
        if value is None:
            refusal = _refusal(
                "data", "refused: the oracle answer "
                f"{answer!r} to the asked demonstration with input "
                f"{probe_input} is not a rational", str(answer))
            refusal["tied"] = list(read.get("tied") or [])
            return {**refusal, **_loop_fields(asked, budget, "refused", False)}
        rendered = render(value)
        fed = f"{probe_input} -> {rendered}"
        asked.append({"input": probe_input,
                      "tied": list(read.get("tied") or []),
                      "answer": rendered, "demonstration": fed})
        demos.append(fed)


def check_answer(demonstrations: Sequence[str],
                 proposed: str) -> Dict[str, object]:
    """Read the unique rule and check one proposed worked demonstration.

    ``proposed`` is one complete worked demonstration (``3, 5 -> 15``).  The
    result carries ``holds`` (whether the stated answer matches the unique
    rule), ``stated`` (the stated answer), and ``answer``/``value`` (the exact
    answer the rule gives), ``other_rules`` (for a false answer, every other
    declared operation that gives the stated answer on those inputs, or an
    empty list when none does) and ``separating`` (for each such other
    operation, an input pair and the exact answer the unique rule and that
    operation each give on it, or an empty list), together with the rule and
    the refusal when
    the demonstrations or the proposal cannot be read.  This is the public entry
    point for callers that check one answer; ``work_out`` accepts the same
    proposal as its new pair.
    """
    if _all_unary(demonstrations):
        if parse_unary_demonstration(proposed) is None:
            return _unary_refusal(
                "data", f"refused: the proposed unary answer {proposed!r} "
                "is not one rational and a worked rational answer", proposed)
        return work_out_unary(demonstrations, proposed)
    if parse_demonstration(proposed) is None:
        return _refusal("data", "refused: the proposed worked answer "
                        f"{proposed!r} is not two rationals and a worked "
                        "rational answer", proposed)
    return work_out(demonstrations, proposed)


def _hypothesis_refusal(precondition: str, text: str, witness: str,
                        hypothesis: str = "") -> Dict[str, object]:
    """The refusal shape of ``test_hypothesis``: no rule was tested."""
    return {**_refusal(precondition, text, witness),
            "hypothesis": hypothesis, "holds": None, "checked": 0,
            "held": 0, "failed": 0, "failure": {}, "p": "", "q": ""}


def _test_unary_hypothesis(demonstrations: Sequence[str], lowered: str,
                           clean: str) -> Dict[str, object]:
    """Test one named unary hypothesis against one-input demonstrations."""
    if lowered in _UNARY_SAYS:
        name: Optional[str] = lowered
    elif lowered in _SAYS:
        return _hypothesis_refusal(
            "data", f"refused: {clean!r} is a binary rule, but these "
            "demonstrations each have one input; give a unary operation",
            clean, clean)
    elif _affine_parts(lowered) is not None:
        return _hypothesis_refusal(
            "data", f"refused: {clean!r} is an affine binary rule, but these "
            "demonstrations each have one input; give a unary operation",
            clean, clean)
    else:
        return _hypothesis_refusal(
            "data", f"refused: {clean!r} is not a declared operation, a "
            "compound rule, an affine rule or a unary operation, so it "
            "cannot be tested", clean, clean)
    parsed: List[Tuple[Fraction, Fraction]] = []
    for line in demonstrations:
        got = parse_unary_demonstration(line)
        if got is None:
            return _hypothesis_refusal(
                "data", f"refused: the demonstration {line!r} is not one "
                "rational and a worked rational answer", line, name)
        parsed.append(got)
    held = 0
    failure: Dict[str, str] = {}
    for line, (a, answer) in zip(demonstrations, parsed):
        value = apply_unary(name, a)
        described = _UNARY_DESCRIBED[name].format(a=render(a))
        if value is not None and value == answer:
            held += 1
            continue
        if not failure:
            if value is None:
                failure = {"demonstration": line, "stated": render(answer),
                           "answer": "", "described": described,
                           "relation": f"{described} is undefined"}
            else:
                failure = {"demonstration": line,
                           "stated": render(answer),
                           "answer": render(value),
                           "described": described,
                           "relation": f"{described} = {render(value)}"}
    failed = len(parsed) - held
    holds = failed == 0
    says = _UNARY_SAYS[name]
    plural = "demonstration" if len(parsed) == 1 else "demonstrations"
    if holds:
        words = (f"the hypothesis {name} ({says}) holds on every one of "
                 f"the {len(parsed)} {plural}")
    else:
        words = (f"the hypothesis {name} ({says}) does not hold: it first "
                 f"fails on {failure['demonstration']!r} "
                 f"({failure['relation']}, stated {failure['stated']}); it "
                 f"fails on {failed} of {len(parsed)} {plural}")
    return {"ok": True, "answer": "", "value": "",
            "rule": name if holds else "", "says": says,
            "hypothesis": name, "holds": holds, "checked": len(parsed),
            "held": held, "failed": failed, "failure": failure,
            "precondition": "", "witness": "", "tied": [], "ask_for": {},
            "p": "", "q": "", "family": "unary", "text": words}


def test_hypothesis(demonstrations: Sequence[str],
                    hypothesis: str) -> Dict[str, object]:
    """Test one named rule hypothesis against the demonstrations.

    ``hypothesis`` is one declared operation name (``multiply``), one compound
    rule name (``multiply then add``) or one affine rule name
    (``affine(2, 1)``), in any letter case and with surrounding space ignored.
    Returns ``ok: True`` with ``hypothesis`` (the canonical name), ``holds``
    (true only when the rule reproduces every stated answer), ``checked``,
    ``held`` and ``failed`` counts, and ``failure``: the first demonstration
    the rule fails, with ``demonstration``, ``stated``, ``answer``,
    ``described`` and ``relation`` (empty when the rule holds).  ``rule`` is
    the hypothesis name when it holds and empty when it fails; ``says`` is
    always the hypothesis words, and ``p`` and ``q`` are given for an affine
    hypothesis.  No demonstration, a malformed demonstration or a name that
    is not a declared, compound or affine rule is a ``data`` refusal.  A
    demonstration the rule cannot evaluate (a zero divisor) fails with an
    empty ``answer`` and a relation that says it is undefined.  Contradicting
    demonstrations do not block the test: the hypothesis fails on the first
    demonstration that disagrees with it.
    """
    if not demonstrations:
        return _hypothesis_refusal(
            "data", "refused: no demonstration is given, so no hypothesis "
            "can be tested", "no demonstration")
    clean = str(hypothesis)
    lowered = clean.strip().lower()
    if _all_unary(demonstrations):
        return _test_unary_hypothesis(demonstrations, lowered, clean)
    if lowered in _UNARY_SAYS:
        return _hypothesis_refusal(
            "data", f"refused: {clean!r} is a unary operation, but these "
            "demonstrations each have two inputs; give one input per "
            "demonstration", clean, lowered)
    affine = _affine_parts(lowered)
    if lowered in _SAYS:
        name: Optional[str] = lowered
    elif affine is not None:
        name = _affine_name(*affine)
    else:
        return _hypothesis_refusal(
            "data", f"refused: {clean!r} is not a declared operation, a "
            "compound rule, an affine rule or a unary operation, so it "
            "cannot be tested", clean, clean)
    parsed: List[Tuple[Fraction, Fraction, Fraction]] = []
    for line in demonstrations:
        got = parse_demonstration(line)
        if got is None:
            return _hypothesis_refusal(
                "data", f"refused: the demonstration {line!r} is not two "
                "rationals and a worked rational answer", line, name)
        parsed.append(got)
    held = 0
    failure: Dict[str, str] = {}
    for line, (a, b, answer) in zip(demonstrations, parsed):
        value = apply_rule(name, a, b)
        described = _described_of(name, render(a), render(b))
        if value is not None and value == answer:
            held += 1
            continue
        if not failure:
            if value is None:
                failure = {"demonstration": line, "stated": render(answer),
                           "answer": "", "described": described,
                           "relation": f"{described} is undefined"}
            else:
                failure = {"demonstration": line,
                           "stated": render(answer),
                           "answer": render(value),
                           "described": described,
                           "relation": f"{described} = {render(value)}"}
    failed = len(parsed) - held
    holds = failed == 0
    says = _says_of(name)
    p_text = render(affine[0]) if affine is not None else ""
    q_text = render(affine[1]) if affine is not None else ""
    plural = "demonstration" if len(parsed) == 1 else "demonstrations"
    if holds:
        words = (f"the hypothesis {name} ({says}) holds on every one of "
                 f"the {len(parsed)} {plural}")
    else:
        words = (f"the hypothesis {name} ({says}) does not hold: it first "
                 f"fails on {failure['demonstration']!r} "
                 f"({failure['relation']}, stated {failure['stated']}); it "
                 f"fails on {failed} of {len(parsed)} {plural}")
    return {"ok": True, "answer": "", "value": "",
            "rule": name if holds else "", "says": says,
            "hypothesis": name, "holds": holds, "checked": len(parsed),
            "held": held, "failed": failed, "failure": failure,
            "precondition": "", "witness": "", "tied": [], "ask_for": {},
            "p": p_text, "q": q_text, "text": words}


def render(value: Fraction) -> str:
    """A rational as the working shows it: an integer or ``p/q``."""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def parse_answer(text: str) -> Optional[str]:
    """One rational answer as :func:`render` shows it, or ``None``.

    Whitespace, trailing ``?.!`` and one pair of surrounding quotes are
    stripped before the reader's own number function reads it.
    """
    said = str(text).strip().rstrip("?.!").strip()
    if len(said) >= 2 and said[0] == said[-1] and said[0] in "'\"":
        said = said[1:-1]
    value = _number(said)
    return None if value is None else render(value)
