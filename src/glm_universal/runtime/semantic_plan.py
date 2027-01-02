"""``glm_universal.runtime.semantic_plan`` -- typed question plans.

*Last altered 2 January 2027 (Phase 619, GROUP_BLOCK_DERIVATION_STUDY: the `group-block` frame derives an element's `group_block` category from its declared atomic number `z` through `periodic_table.position_of` and the exact lanthanide/actinide and staircase rule, placed before `field` so its licensed `derive` plan is chosen while the existing `group_block` field plan still agrees; rows without an atomic number and wrong fields are refused with the row or field named).*

*Last altered 2 January 2027 (Phase 618, RETURNS_DERIVATION_STUDY: the `returns-derive` frame derives the field names returned by a declared function surface directly from the return mapping written in that function's source, placed before `returns` so its licensed `derive` plan is chosen while the existing `returns` field plan still agrees; undeclared rows and non-literal returns are refused with the row named).*

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY: the `rung-count` frame derives the number of the norm family's rungs from the generated `norm_family.family_rungs()` keys through the declared bases and scaling rule, placed before `field` so its licensed `derive` plan is chosen while the existing `count`/`rungs` field plan still agrees; rows or fields outside the norm family's rungs get no plan).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: the `dimension-derive` frame derives the SI7 dimension of a named physical quantity from its declared `unit` string through the declared base-unit definitions and the exact unit parser, placed before `dimension` so its licensed `derive` plan is chosen while the field plan still agrees; an unreadable unit is refused with the unit named, and rows without a declared unit field keep no plan).*

*Last altered 2 January 2027 (Phase 615, TYPED_PLANNER_ORDINARY_STUDY: the `prime-limit` frame derives the largest prime dividing the numerator and denominator from the positive rational or a named interval's declared ratio, through the exact factorisation certificate, and is placed before `field` so its licensed `derive` plan is chosen while the field plan still agrees; the `law-derivation` frame gives the seven answered derivation-law operations a typed plan through the same question-frame reading and column-3 gate, with only answered readings routed to the planner).*

*Last altered 30 December 2026 (T12(a) continued: the module phrasings
``which module defines X``, ``in which module is X defined`` and ``where does
X live`` are left to the program register too, so a Python name reaches
``tool source`` and its files match the register's answer).*

*Last altered 30 December 2026 (T12(a): ``where is X written|declared|proved|
stated`` is read by the field reader only when X is a Lean declaration, so a
Python name reaches the program register (``tool source``) and its files, or
the register's refusal when the name is ambiguous).*

*Last altered 27 December 2026 (T10, the batched hot edit: the field reader
no longer claims ``where is NAME defined``, so that question reaches ``tool
source`` and the program register's files, not one module field of a table
row).*

*Last altered 23 December 2026 (Phase 480, CARRIED_READ_STUDY §7.48: the
named frame `source-refusal` refuses a why-shaped question which no declared
source table row names, with a message naming the four source tables and
their 184 rows; `ask_planned` returns it as a named refusal and the refusing
outcome has faculty "").*

*Last altered 22 December 2026 (Phase 471, COMPARISON_REFERENCE_STUDY: the
ordering sentence names the quantity and unit of a declared scale, the
measure comparison names the quantity of its declared unit table, and a
comparison with a missing side or a bare number refuses by name).*

*Last altered 22 December 2026 (Phase 467, REACH_VOCAB_STUDY: the gcd-lcm
reader accepts a bare function word followed by space-separated integers
(``gcd 12 18``), the field reader accepts ``what is the FIELD for ROW``, and
the field synonym table reads ``relative molecular mass``, ``relative formula
mass`` and ``formula mass`` as the derived ``molar_mass_u`` -- through the
existing exact rules and register rows).*

*Last altered 22 December 2026 (Phase 466, REACH_CUES_STUDY: the
compound-feet reader accepts ``turn``, ``put`` and the verb-less ``how many
feet and inches in N unit`` wording, the certificate reader accepts
``factor``, ``break ... into prime factors`` and ``what is N as a product of
prime factors`` for factorisation, and the median and mean readers accept
``value`` after the word -- through the existing exact rules).*

*Last altered 22 December 2026 (Phase 465, REACH_PATTERNS_STUDY: the
temperature reader accepts the ``what is``/``what's`` prefix before a bare
``N scale to scale`` form, the gcd-lcm reader accepts a bare function word
before the numbers (``gcd 12 and 18``), and the arithmetic reader accepts
comparison wordings (``N less than M``, ``N more than M``, ``N added to M``,
``N decreased by M``) -- through the existing exact rules).*

*Last altered 22 December 2026 (Phase 462, REACH_FORMS_STUDY: the
compound-feet reader accepts express, change, write, bare and "are there in"
wordings, the measure-compare reader accepts a colon after the comparative,
and the square-root reader accepts call syntax such as ``sqrt(144)`` -- through
the existing exact rules).*

*Last altered 22 December 2026 (Phase 461, REACH_SYNTAX_STUDY: the prime
reader accepts ``prime or composite`` wordings, the isotope reader accepts
compact nuclide names (``14C``, ``carbon 14``) for atomic mass, half-life and
stability, and the gcd-lcm reader accepts call syntax such as ``gcd(12, 18)``
-- through the existing exact rules).*

*Last altered 22 December 2026 (Phase 460, REACH_WORDINGS_STUDY: the
verify, temperature and convert readers accept three more common wordings --
``do X and Y have the same dimensions?``, ``are the dimensions of X and Y the
same?``, ``is the dimension of X the same as the dimension of Y?``, a bare
``N degrees C in F`` temperature form with ``express ... in/to``, and a bare
``N unit in unit`` conversion form -- through the existing exact rules).*

*Last altered 22 December 2026 (Phase 459, BEZOUT_REACH_STUDY: the
``frame_certificate`` Bezout branch reads the question wrappers (what is,
what are, find, give, state, write, express, show) and the
``extended euclid(?:ean)? coefficients/identity`` wording through the same
exact ``bezout`` certificate engine).*

*Last altered 21 December 2026 (Phase 441, REACH_WIDEN_STUDY: the ``widen``
frame adds seven new question classes -- temperature conversion, compound
feet-and-inches, measured-quantity comparison, median, rational square root,
isotope atomic mass and nuclide half-life -- and the named reach fixes for the
inverse-integral wording, the ``ladder`` count word and a molecule asked for
``atomic weight``; all exact and float-free).*

*Last altered 20 December 2026 (Phase 393: :func:`ask_planned` gates the
plan search's licence rule from :func:`glm_universal.reasoning.typed_ladder.
search_check` for an answered plan whose kind has no chain, an ambiguous
verdict and a refused verdict; studies/CARRIED_READ_STUDY.md §7.37).*

*Last altered 18 December 2026 (Phase 348 review: the :func:`ask_planned`
docstring names the early hand-off of an across-domains question to the
engineering frame).*

*Last altered 18 December 2026 (Phase 347: :func:`ask_planned` hands an
across-domains question to the engineering frame, so the declared contexts
and the tie offer are reached from the typed planner too).*

*Last altered 16 December 2026 (the indefinite-integral school form is read
by the same ``school`` frame; the form count is 22).*

*Last altered 15 December 2026 (the seven new school forms are read by the
same frame, and a grammar parse failure no longer blocks a plan the typed
planner has already answered -- the photon question writes two ``=`` signs in
its prose).*

*Last altered 14 December 2026 (a school form is handed the words its slots
were read from, so a mean speed says ``6 m/s`` for ``150 m in 25 s`` and not
the fixed ``6 km/h``).*

*Last altered 31 October 2026 (repository check: the typed planner's
machine gate of Phase 153 restored in :func:`ask_planned`
(:mod:`glm_universal.reasoning.typed_ladder`); it was lost in the October
2026 reorganisation).*

Why this module exists
----------------------
The pre-registered language probe (:data:`glm_universal.reasoning.blockers.
PROBE`) asked through :meth:`GeometricSession.ask` scores two correct of
twenty, while the probe oracle and the field-surface, ordering and extremum
rounds showed that the system *holds* the answer to most of the other
eighteen behind its formal grammar: ``field atomic_weight_u of carbon``
answers where *what is the atomic weight of carbon?* is refused.  Widening the
vocabulary was measured and moved nothing.  What is missing is a typed bridge
from a phrasing to an operation the machine already has.

This module is that bridge, and it is deliberately *not* a parser that
answers.  It turns a question into zero or more **typed plans** and lets the
existing operations decide which of them hold:

1. **Frames.**  A fixed, ordered table of templates (:data:`FRAMES`), each of
   which recognises one *shape* of question and emits a :class:`Plan`: an
   intent, typed slots (a row, a field, a table, a number, a unit), and for
   every slot the words that licensed it and the grounding rule that turned
   them into a name.  A frame never guesses a slot it cannot ground.
2. **Grounding.**  A row slot is grounded against the field surface's own
   aliases, a field slot against the fields *that row actually answers to*
   (by the register's own field names read as words, and a small declared
   synonym table :data:`FIELD_SYNONYMS`), a unit against the declared exact
   unit table :data:`UNITS`.  A slot that grounds to nothing produces no plan.
3. **Licensing.**  Every plan is executed -- a formal query through the
   session, or an exact computation here -- and a plan is *licensed* when it
   solves.  The answer is given only when the licensed plans agree on one
   value; when two licensed plans disagree the question is refused as
   ambiguous with both readings named (:func:`accept`).  When no plan is
   licensed, the question falls through to the grammar exactly as
   :meth:`GeometricSession.ask` would have answered it, so the planned path
   never refuses what the bare path answered unless two readings disagree.

What it adds that is not a translation
--------------------------------------
Two frames compute rather than route, and they are the derivation half of the
round: exact integer arithmetic (sums, products, quotients as exact
rationals, primality with a factor as witness, gcd, lcm) and conversion
between units whose relation is an exact *definition* -- the 1959
international yard and pound, the SI prefixes -- declared with its source in
:data:`UNITS`.  A conversion between two dimensions, a division by zero, a
primality question about a non-integer, is refused with the precondition that
failed rather than answered.

Exactness
---------
No float is constructed.  Every number is an ``int`` or a
:class:`~fractions.Fraction`; a non-terminating quotient is rendered as
``n/d`` beside a decimal *rounded half-even to a stated number of places*, and
the rounding is said, never hidden.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from fractions import Fraction
from math import isqrt
from typing import (Callable, Dict, List, Mapping, Optional, Sequence, Tuple)

from ..reasoning import certificates as _cert
from .fields import FieldError, exact_decimal
from .parser import Query, QueryError, normalise, parse_query
from .solution import Solution, Step

__all__ = [
    "Slot", "Plan", "Outcome", "Planned", "FIELD_SYNONYMS", "UNITS",
    "COMPARATIVES", "FRAMES", "clean", "decimal_places", "prime_witness",
    "accept", "candidate_plans", "plan_question", "ask_planned",
]


# ===========================================================================
# 1.  THE TYPED REPRESENTATION
# ===========================================================================

@dataclass(frozen=True)
class Slot:
    """One typed slot of a plan, and what licensed it.

    ``role`` is the slot's type (``row``, ``field``, ``table``, ``number``,
    ``unit``, ``end``, ``comparative``); ``value`` the grounded name;
    ``words`` the words of the question it was read from; ``rule`` the
    grounding rule that turned the words into the name.
    """

    role: str
    value: str
    words: str
    rule: str

    def as_dict(self) -> Dict[str, str]:
        return {"role": self.role, "value": self.value, "words": self.words,
                "rule": self.rule}


@dataclass(frozen=True)
class Plan:
    """One reading of a question as an operation the machine has.

    ``query`` is the formal query the plan compiles to when the operation is
    one of the session's own; ``compute`` names the exact computation of
    this module otherwise.  Exactly one of the two is set.
    """

    frame: str
    intent: str
    slots: Tuple[Slot, ...]
    query: Optional[str] = None
    compute: Optional[str] = None
    args: Tuple[object, ...] = ()
    render: str = ""

    def slot(self, role: str) -> Optional[Slot]:
        for s in self.slots:
            if s.role == role:
                return s
        return None

    def as_dict(self) -> Dict[str, object]:
        return {"frame": self.frame, "intent": self.intent,
                "slots": [s.as_dict() for s in self.slots],
                "query": self.query, "compute": self.compute}


@dataclass(frozen=True)
class Outcome:
    """What running one plan gave: licensed with a value, or refused."""

    plan: Plan
    licensed: bool
    value: str
    answer: str
    reason: str = ""
    kind: str = ""
    expected: Mapping[str, str] = field(default_factory=dict)
    faculty: str = "table"


@dataclass(frozen=True)
class Planned:
    """The planner's verdict on one question."""

    text: str
    verdict: str            # answered | ambiguous | refused | fallthrough
    outcomes: Tuple[Outcome, ...]
    chosen: Optional[Outcome]
    reason: str = ""


# ===========================================================================
# 2.  CLEANING, NUMBERS, AND THE EXACT RENDERING OF A RATIONAL
# ===========================================================================

_UNITS_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
}
_TENS_WORDS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90,
}


def _number_words(text: str) -> str:
    """Spelled-out integers below one hundred, rewritten as digits."""
    def tens(match: "re.Match[str]") -> str:
        value = _TENS_WORDS[match.group(1)]
        if match.group(2):
            value += _UNITS_WORDS[match.group(2)]
        return str(value)
    units = "|".join(sorted((k for k in _UNITS_WORDS if k != "zero"
                             and _UNITS_WORDS[k] < 10), key=len,
                            reverse=True))
    text = re.sub(r"\b(" + "|".join(_TENS_WORDS) + r")(?:[- ](" + units +
                  r"))?\b", tens, text)
    text = re.sub(r"\b(" + "|".join(sorted(_UNITS_WORDS, key=len,
                                           reverse=True)) + r")\b",
                  lambda m: str(_UNITS_WORDS[m.group(1)]), text)
    return text


def clean(text: str) -> str:
    """The question as the frames read it.

    Lowercase except for the words a frame must see as written (nothing is
    case-sensitive downstream: the field surface's aliases are normalised),
    trailing punctuation removed, whitespace collapsed, spelled-out integers
    rewritten as digits, the American spelling of the metre folded into the
    British one, and the typographic apostrophe into the plain one.
    """
    t = text.strip().replace("\u2019", "'").replace("\u00d7", " * ")
    t = re.sub(r"[?!.]+$", "", t).strip()
    t = re.sub(r"^(please|so|and)\s+", "", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).lower()
    t = re.sub(r"\bmeters?\b", lambda m: m.group(0).replace("meter",
                                                            "metre"), t)
    t = re.sub(r"\bcentimeters?\b", lambda m: m.group(0).replace(
        "centimeter", "centimetre"), t)
    t = re.sub(r"\bkilometers?\b", lambda m: m.group(0).replace(
        "kilometer", "kilometre"), t)
    t = re.sub(r"\bmillimeters?\b", lambda m: m.group(0).replace(
        "millimeter", "millimetre"), t)
    return _number_words(t)


_NUMBER = r"-?\d+(?:/\d+)?(?:\.\d+)?"


def parse_number(text: str) -> Optional[Fraction]:
    """An exact rational from ``12``, ``-3``, ``3/2`` or ``2.5``; else None."""
    text = text.strip()
    if not re.fullmatch(_NUMBER, text):
        return None
    if "/" in text:
        num, den = text.split("/")
        if int(den) == 0:
            return None
        return Fraction(int(num), int(den))
    if "." in text:
        whole, frac = text.split(".")
        sign = -1 if whole.startswith("-") else 1
        return sign * (abs(int(whole or "0")) + Fraction(int(frac),
                                                          10 ** len(frac)))
    return Fraction(int(text))


def decimal_places(value: Fraction, places: int) -> str:
    """``value`` rounded half-even to ``places`` decimals, by integer work."""
    scaled = value * 10 ** places
    q, r = divmod(scaled.numerator, scaled.denominator)
    twice = 2 * r
    if twice > scaled.denominator or (twice == scaled.denominator
                                      and q % 2 == 1):
        q += 1
    sign = "-" if q < 0 else ""
    digits = str(abs(q)).rjust(places + 1, "0")
    if places == 0:
        return sign + digits
    return f"{sign}{digits[:-places]}.{digits[-places:]}"


def render_exact(value: Fraction, places: int = 4) -> str:
    """``n`` for an integer, the exact decimal when one exists, and
    ``n/d`` with a stated rounding otherwise."""
    if value.denominator == 1:
        return str(value.numerator)
    decimal = exact_decimal(value)
    if decimal is not None:
        return decimal
    return (f"{value.numerator}/{value.denominator} "
            f"(= {decimal_places(value, places)} rounded to {places} places)")


# ===========================================================================
# 3.  THE EXACT COMPUTATIONS -- the derivation half of the round
# ===========================================================================

#: The largest integer primality is decided for, by trial division.  Above it
#: the frame refuses rather than running unboundedly.
PRIME_LIMIT = 10 ** 12


def prime_witness(n: int) -> Optional[int]:
    """The least prime factor of ``n`` when ``n >= 2`` is composite, else
    ``None`` (``n`` prime).  Trial division, exact."""
    if n < 4:
        return None
    if n % 2 == 0:
        return 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return None


def _gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


class Refusal(ValueError):
    """A typed plan that ran and found a precondition unmet."""


def _compute_primality(n: Fraction) -> Tuple[str, str]:
    if n.denominator != 1:
        raise Refusal(f"primality is a property of integers, and {n} is not "
                      f"an integer")
    k = n.numerator
    if abs(k) > PRIME_LIMIT:
        raise Refusal(f"{k} is above the declared trial-division limit "
                      f"{PRIME_LIMIT}")
    if k < 2:
        return ("not prime",
                f"{k} is not prime: a prime is an integer above 1 whose only "
                f"divisors are 1 and itself")
    witness = prime_witness(k)
    if witness is None:
        return ("prime", f"yes, {k} is prime: no integer from 2 to its "
                         f"square root divides it")
    return ("not prime", f"no, {k} is not prime: {k} = {witness} x "
                         f"{k // witness}")


def _compute_gcd(*values: Fraction) -> Tuple[str, str]:
    if any(v.denominator != 1 for v in values):
        raise Refusal("a greatest common divisor is taken of integers")
    if all(v == 0 for v in values):
        raise Refusal("every integer divides 0, so a list of zeros has no "
                      "greatest common divisor")
    g = 0
    for v in values:
        g = _gcd(g, v.numerator)
    args = ", ".join(str(v) for v in values)
    return (str(g), f"gcd({args}) = {g}")


def _compute_lcm(*values: Fraction) -> Tuple[str, str]:
    if any(v.denominator != 1 for v in values):
        raise Refusal("a least common multiple is taken of integers")
    args = ", ".join(str(v) for v in values)
    if any(v == 0 for v in values):
        #  The usual convention: 0 is a common multiple of every integer and
        #  the least nonnegative one, so lcm(0, n) = 0.  (Phase 440, Task 2:
        #  the answer carries the relation `lcm(0, 5) = 0`; the stepwise chain
        #  already gave the bare 0.)
        return ("0", f"lcm({args}) = 0")
    lcm = 1
    for v in values:
        x = abs(v.numerator)
        lcm = lcm * x // _gcd(lcm, x)
    return (str(lcm), f"lcm({args}) = {lcm}")


_OPERATORS = {"+": "+", "plus": "+", "-": "-", "minus": "-", "*": "*",
              "x": "*", "times": "*", "multiplied by": "*", "/": "/",
              "divided by": "/", "over": "/"}


def _integer_args(where: str, *values: Fraction) -> Tuple[int, ...]:
    for v in values:
        if v.denominator != 1:
            raise Refusal(f"{where} is a question about integers, and {v} is "
                          f"not one")
    return tuple(v.numerator for v in values)


def _compute_linear(a: Fraction, b: Fraction, c: Fraction) -> Tuple[str, str]:
    """``a x + b y = c`` over the integers, with its certificate."""
    ia, ib, ic = _integer_args("a linear Diophantine equation", a, b, c)
    sol = _cert.solve_linear(ia, ib, ic)
    if sol.kind == "family":
        value = f"x={sol.x0}+{sol.sx}k,y={sol.y0}+{sol.sy}k"
    else:
        value = sol.kind
    return value, _cert.render_linear(sol)


def _compute_bezout(a: Fraction, b: Fraction) -> Tuple[str, str]:
    ia, ib = _integer_args("Bezout's identity", a, b)
    got = _cert.bezout(ia, ib)
    return f"{got.g}={got.x},{got.y}", _cert.render_bezout(got)


def _compute_factorise(n: Fraction) -> Tuple[str, str]:
    (k,) = _integer_args("a factorisation", n)
    try:
        got = _cert.factorise(k)
    except _cert.CertificateRefusal as why:
        raise Refusal(str(why)) from None
    return (",".join(f"{p}^{e}" for p, e in got.factors) or "1",
            _cert.render_factorisation(got))


def _compute_dimension_derivation(row: str, unit_text: str) -> Tuple[str, str]:
    """Derive SI7 from a row's declared unit string (Phase 616).

    ``reasoning.units`` parses a unit string into exact EXT10 exponents from
    the ten stored base units and the declared derived-unit definitions.  SI7
    is the first seven EXT10 axes; nothing here reads the stored dimension
    field, so the field plan is an independent check through licensing.
    """
    from ..data_objects import physics as do_physics
    from ..reasoning import units
    try:
        exps = units.parse_unit(unit_text)
    except units.UnitError as why:
        raise Refusal(f"the declared unit {unit_text!r} of {row} cannot be "
                      f"read: {why}") from None
    ext = do_physics.dimension_string(exps, "EXT10")
    value = do_physics.dimension_string(exps[:len(do_physics.AXES_SI7)],
                                        "SI7")
    dropped = [(axis, exp) for axis, exp
               in zip(do_physics.AXES_EXT10[len(do_physics.AXES_SI7):],
                      exps[len(do_physics.AXES_SI7):]) if exp != 0]
    answer = (
        f"dimension_si7 of {row} = {value} -- derived from its declared unit "
        f"{unit_text!r}: parsing the declared unit definitions gives EXT10 "
        f"{ext}; the SI7 projection takes the first seven EXT10 axes "
        f"(L M T I H N J) and gives {value}")
    if dropped:
        kept = ", ".join(f"{axis}^{exp}" for axis, exp in dropped)
        answer += f"; EXT10 also carries {kept}, which SI7 drops"
    else:
        answer += "; EXT10 carries no A, S or B exponent here"
    return value, answer


def _compute_rung_count(session, row: str, field_name: str) -> Tuple[str, str]:
    """Derive the norm family's rung count from the generated family (Phase 617).

    ``substrate.norm_family.family_rungs()`` generates the keys from the
    declared bases and scaling rule rather than reading a stored table.  The
    field surface's ``rungs`` value of the declared completeness row is an
    independent check through licensing; the two must agree.
    """
    from ..substrate import norm_family as nf
    expected = {ref.name
                for ref in _grounder(session).function_row("completeness")}
    if row not in expected or field_name != "rungs":
        raise Refusal(f"{field_name} of {row} is not the rung count of the "
                      f"norm family")
    try:
        held = session.field_surface.field(field_name, row)
    except FieldError as error:
        raise Refusal(str(error)) from None
    keys = nf.family_rungs()
    count = len(keys)
    if not isinstance(held.value, int) or isinstance(held.value, bool) \
            or held.value != count:
        raise Refusal(f"the generated family has {count} rungs but the "
                      f"field table holds {held.rendered}; the two disagree")
    bases = ", ".join(nf.FAMILY_BASES)
    answer = (
        f"the norm family has {count} rungs -- derived by counting the "
        f"generated family_rungs() keys of glm_universal.substrate.norm_family: "
        f"bases {bases} scaled to max_log2 {nf.MAX_LOG2}; the function table "
        f"agrees (rungs of {row} = {held.rendered})")
    return str(count), answer


def _compute_prime_limit(ratio: Fraction, label: str = "") -> Tuple[str, str]:
    """The largest prime dividing the numerator and denominator of a ratio.

    Phase 615 (TYPED_PLANNER_ORDINARY_STUDY): the harmonic register declares
    ``prime_limit`` as the largest prime dividing ``n*d`` and says every
    coordinate is computed from ``n`` and ``d``.  This plan works it out from
    the positive rational itself, through the exact factorisation certificate.
    """
    if ratio <= 0:
        raise Refusal(f"the prime limit is defined for a positive rational, "
                      f"and {ratio} is not positive")
    n, d = ratio.numerator, ratio.denominator
    try:
        fn = _cert.factorise(n)
        fd = _cert.factorise(d)
    except _cert.CertificateRefusal as why:
        raise Refusal(str(why)) from None
    primes = [p for p, _e in fn.factors] + [p for p, _e in fd.factors]
    limit = max(primes) if primes else 1
    ratio_text = f"{n}/{d}" if d != 1 else str(n)
    where = (f" from {label}'s declared ratio {ratio_text}" if label
             else f" from {ratio_text}")
    detail = (f"{_cert.render_factorisation(fn)}; "
              f"{_cert.render_factorisation(fd)}")
    if primes:
        tail = f"the largest prime dividing {n}*{d} is {limit}"
    else:
        tail = "no prime divides 1, and the prime limit is 1"
    answer = (f"prime_limit({ratio_text}) = {limit} -- derived{where}: "
              f"{detail}; {tail}")
    return str(limit), answer


def _compute_recognise(text: str) -> Tuple[str, str]:
    """The simplest fraction that rounds to a quoted decimal (round two, Y2)."""
    try:
        got = _cert.recognise_decimal(text)
    except _cert.CertificateRefusal as why:
        raise Refusal(str(why)) from None
    if not got.significant:
        raise Refusal(_cert.refusal_recognition(got))
    frac = f"{got.fraction.numerator}/{got.fraction.denominator}"
    return frac, _cert.render_recognition(got)


def _quantity(session, words: str) -> Tuple[str, Tuple[Fraction, ...]]:
    """A physical quantity's register key and its EXT10 exponents."""
    from ..data_objects import physics as _physics
    try:
        held = session.field_surface.field("dimension_ext10", words)
    except FieldError:
        raise Refusal(f"{words!r} is not a quantity of the physics "
                      f"register") from None
    try:
        q = _physics.quantity_by_name(held.row)
    except KeyError:
        raise Refusal(f"{words!r} is not a quantity of the physics "
                      f"register") from None
    return q.name, tuple(q.exps_ext10)


def _compute_monomial(session, basis: str, target: str,
                      given: Tuple[str, ...]) -> Tuple[str, str]:
    """``target = k * prod given^e`` on one basis (round two, Y3)."""
    from ..data_objects import physics as _physics
    axes = _physics.AXES_EXT10 if basis == "ext10" else _physics.AXES_SI7
    width = len(axes)
    tname, tvec = _quantity(session, target)
    cols = []
    for words in given:
        name, vec = _quantity(session, words)
        cols.append((name, vec[:width]))
    if len({n for n, _v in cols}) != len(cols):
        raise Refusal("a quantity is named twice")
    got = _cert.derive_monomial(tname, tvec[:width], cols, axes)
    text = _cert.render_monomial(got)
    if got.kind == "undetermined":
        raise Refusal(text)
    if got.kind == "impossible":
        return "impossible", text
    law = "*".join(f"{n}^{e}" for n, e in zip(got.given, got.exponents))
    return f"{tname}={law}", text


def _held_interval(value: object):
    """A held register value read at its stated precision, or ``None``."""
    from ..reasoning.intervals import Interval
    if isinstance(value, int) and not isinstance(value, bool):
        value = Fraction(value)
    if not isinstance(value, Fraction):
        return None
    return Interval.as_held(value, "register")


def _compute_consistent(session, field_name: str, row: str,
                        quoted: str) -> Tuple[str, str]:
    """Is a held value consistent with a quoted decimal (round two, Y1), or
    with the declared outside source (round 6 of the order, Phase 93)?"""
    from ..reasoning import intervals as _iv
    if quoted == "standard":
        return _compute_world(session, field_name, row)
    try:
        held = session.field_surface.field(field_name, row)
    except FieldError as error:
        raise Refusal(str(error)) from None
    mine = _held_interval(held.value)
    if mine is None:
        raise Refusal(f"{field_name} of {row} is not a held number")
    try:
        _v, lo, hi = _cert._decimal_interval(quoted)
    except _cert.CertificateRefusal as why:
        raise Refusal(str(why)) from None
    other = _iv.Interval(lo, hi, "quoted")
    what = (f"{quoted} as written, [{_cert._dec(lo)}, "
            f"{_cert._dec(hi)}]")
    held_text = (f"{field_name} of {held.row} is held as {held.rendered}, "
                 f"read at its stated precision as [{_cert._dec(mine.lo)}, "
                 f"{_cert._dec(mine.hi)}]")
    if mine.overlaps(other):
        inside = mine.lo == mine.hi and other.contains(mine.lo)
        how = "exactly" if inside else "at the register's stated precision"
        return "True", (f"yes, consistent {how} -- {held_text}, and it meets "
                        f"{what}")
    side = "below" if mine.hi < other.lo else "above"
    return "False", (f"no, inconsistent -- {held_text}, which lies wholly "
                     f"{side} {what}; no value both allow exists")


def _world_symbol(row: str) -> Optional[str]:
    """The element symbol a row reference names, or ``None``."""
    from ..data_objects import elements as _el
    for element in _el.load_element_register():
        if row in (element.symbol, element.name) or \
                row.lower() == element.name.lower():
            return element.symbol
    return None


def _compute_world(session, field_name: str, row: str) -> Tuple[str, str]:
    """Is a register cell consistent with the declared outside source?

    Round 6 of the order (Phase 93): the frozen CIAAW and NIST tables of
    :mod:`glm_universal.runtime.register_world`, for every element, in the
    three fields they hold, and a molecule's molar mass through the standard
    weights of its elements.  A side that holds nothing is refused by name
    (``WORLD_SILENT``, ``REGISTER_SILENT``), and a field no source is
    declared for is refused ``STANDARD_UNDECLARED``.  The register is read,
    never written.
    """
    from . import register_world as _rw
    if field_name == "molar_mass_u":
        try:
            held = session.field_surface.field(field_name, row)
        except FieldError as error:
            raise Refusal(str(error)) from None
        try:
            got = _rw.molecule_cell(str(held.row))
        except (KeyError, ValueError) as error:
            raise Refusal(f"STANDARD_UNDECLARED: {held.row} is not a "
                          f"molecule of the register ({error})") from None
        verdict = str(got["verdict"])
        if verdict == "world_silent":
            raise Refusal(f"WORLD_SILENT: CIAAW gives no standard atomic "
                          f"weight for {', '.join(got['silent_elements'])}")
        if verdict == "register_silent":
            raise Refusal(f"REGISTER_SILENT: the register holds no atomic "
                          f"weight for an element of {held.row}")
        lo, hi = got["held"]                  # type: ignore[misc]
        wlo, whi = got["world"]               # type: ignore[misc]
        held_text = (f"molar_mass_u of {held.row} ({got['formula']}) is "
                     f"{_cert._dec(got['point'])} from the register's "
                     f"weights, [{_cert._dec(lo)}, {_cert._dec(hi)}] at "
                     f"their stated precision")
        what = (f"[{_cert._dec(wlo)}, {_cert._dec(whi)}] from the CIAAW "
                f"standard atomic weights of its elements")
    else:
        if field_name not in _rw.WORLD_FIELDS:
            raise Refusal(f"STANDARD_UNDECLARED: no outside source is "
                          f"declared for {field_name}; the declared ones "
                          f"are {', '.join(_rw.WORLD_FIELDS)}")
        symbol = _world_symbol(row)
        if symbol is None:
            try:
                symbol = str(session.field_surface.field(field_name,
                                                         row).row)
            except FieldError as error:
                raise Refusal(str(error)) from None
        got_cell = _rw.cell(symbol, field_name)
        verdict = got_cell.verdict
        source = _rw.WORLD_FIELDS[field_name]
        if verdict in ("world_silent", "both_silent"):
            raise Refusal(f"WORLD_SILENT: the declared source ({source}) "
                          f"holds no value for {symbol}")
        if verdict == "register_silent":
            raise Refusal(f"REGISTER_SILENT: the register holds no "
                          f"{field_name} for {symbol}, so there is nothing "
                          f"to compare with {got_cell.world} ({source})")
        held_text = f"{field_name} of {symbol} is held as {got_cell.register}"
        what = f"{got_cell.world} ({source})"
    if verdict == "agrees" and field_name == "electron_configuration":
        return "True", (f"yes, consistent exactly -- {held_text}, the same "
                        f"occupation as {what}")
    if verdict == "agrees":
        return "True", (f"yes, consistent exactly -- {held_text}, inside "
                        f"{what}")
    if verdict == "agrees_at_stated_precision":
        return "True", (f"yes, consistent at the register's stated precision "
                        f"-- {held_text}, and it meets {what}")
    if field_name == "electron_configuration":
        return "False", (f"no, inconsistent -- {held_text}, and {what} "
                         f"differs: {got_cell.detail.split(': ', 1)[-1]}")
    return "False", (f"no, inconsistent -- {held_text}, which meets no "
                     f"value of {what}; no value both allow exists")


def _compute_world_list(field_name: str) -> Tuple[str, str]:
    """*Which elements have an X inconsistent with the standard value?*"""
    from . import register_world as _rw
    try:
        rows = _rw.discrepant_rows(field_name)
    except _rw.WorldRefusal as why:
        raise Refusal(str(why)) from None
    source = _rw.WORLD_FIELDS.get(field_name, "the CIAAW standard weights")
    if not rows:
        return "none", (f"none -- no row of the register holds a value of "
                        f"{field_name} inconsistent with {source}")
    return ", ".join(rows), (f"{len(rows)}: {', '.join(rows)} -- each holds "
                             f"a value of {field_name} inconsistent with "
                             f"{source}")


def _compute_arith(op: str, a: Fraction, b: Fraction) -> Tuple[str, str]:
    if op == "+":
        value = a + b
    elif op == "-":
        value = a - b
    elif op == "*":
        value = a * b
    else:
        if b == 0:
            raise Refusal(f"{a} / 0 has no value: division by zero is "
                          f"undefined")
        value = a / b
    text = render_exact(value)
    return (f"{value.numerator}/{value.denominator}",
            f"{a} {op} {b} = {text}")


# -- the declared exact unit table -------------------------------------------

@dataclass(frozen=True)
class Unit:
    """One unit, exactly, in its quantity's canonical unit."""

    name: str
    plural: str
    quantity: str
    factor: Fraction
    source: str
    aliases: Tuple[str, ...] = ()


_YP = "exact by the 1959 international yard and pound agreement"
_SI = "exact by the SI prefix definitions"

#: Every unit the conversion frame knows, with the definition that makes its
#: factor exact.  Nothing here is a measurement: each row is a definition,
#: so a conversion is a computation over a stated fact, not a lookup of a
#: rounded one.  A unit outside this table is not converted.
UNITS: Tuple[Unit, ...] = (
    Unit("metre", "metres", "length", Fraction(1), "the SI base unit",
         ("m",)),
    Unit("kilometre", "kilometres", "length", Fraction(1000), _SI, ("km",)),
    Unit("centimetre", "centimetres", "length", Fraction(1, 100), _SI,
         ("cm",)),
    Unit("millimetre", "millimetres", "length", Fraction(1, 1000), _SI,
         ("mm",)),
    Unit("inch", "inches", "length", Fraction(254, 10000), _YP, ()),
    Unit("foot", "feet", "length", Fraction(3048, 10000), _YP, ("ft",)),
    Unit("yard", "yards", "length", Fraction(9144, 10000), _YP, ("yd",)),
    Unit("mile", "miles", "length", Fraction(1609344, 1000), _YP, ("mi",)),
    Unit("kilogram", "kilograms", "mass", Fraction(1), "the SI base unit",
         ("kg",)),
    Unit("gram", "grams", "mass", Fraction(1, 1000), _SI, ("g",)),
    Unit("tonne", "tonnes", "mass", Fraction(1000), _SI, ()),
    Unit("pound", "pounds", "mass", Fraction(45359237, 100000000), _YP,
         ("lb", "lbs")),
    Unit("ounce", "ounces", "mass", Fraction(45359237, 1600000000), _YP,
         ("oz",)),
    Unit("second", "seconds", "time", Fraction(1), "the SI base unit",
         ("s",)),
    Unit("minute", "minutes", "time", Fraction(60), "exact by definition",
         ("min",)),
    Unit("hour", "hours", "time", Fraction(3600), "exact by definition",
         ("h",)),
    Unit("day", "days", "time", Fraction(86400), "exact by definition", ()),
)


def unit_named(word: str) -> Optional[Unit]:
    w = word.strip().lower()
    for unit in UNITS:
        if w in (unit.name, unit.plural) + unit.aliases:
            return unit
    return None


def _compute_convert(amount: Fraction, source: Unit,
                     target: Unit) -> Tuple[str, str]:
    if source.quantity != target.quantity:
        raise Refusal(f"a {source.name} measures {source.quantity} and a "
                      f"{target.name} measures {target.quantity}; no "
                      f"conversion relates two different quantities")
    value = amount * source.factor / target.factor
    unit_word = target.name if value == 1 else target.plural
    src_word = source.name if amount == 1 else source.plural
    return (f"{value.numerator}/{value.denominator}",
            f"{render_exact(amount)} {src_word} = {render_exact(value)} "
            f"{unit_word} -- 1 {source.name} = {render_exact(source.factor)} "
            f"{_canonical(source.quantity)} ({source.source}) and 1 "
            f"{target.name} = {render_exact(target.factor)} "
            f"{_canonical(target.quantity)} ({target.source})")


def _canonical(quantity: str) -> str:
    return {"length": "metre", "mass": "kilogram", "time": "second"
            }[quantity]


# -- the Phase 441 widen computations -----------------------------------------

#: 1 u c^2 in keV, exact as declared by CODATA 2018: 931.49410242 MeV.
#: A declared constant, not a computed float; the isotope mass is derived
#: from the register's mass excess and this factor with exact Fractions.
U_ENERGY_KEV: Fraction = Fraction(93149410242, 100000)
U_ENERGY_SOURCE = "CODATA 2018: 1 u c^2 = 931.49410242 MeV = 931494.10242 keV"

#: The declared Celsius zero in kelvins, read once from scale_conversion.
_CELSIUS_ZERO = Fraction(27315, 100)


def _compute_temperature(amount: Fraction, source: str, target: str
                         ) -> Tuple[str, str]:
    if source == "C":
        celsius = amount
    elif source == "F":
        celsius = (amount - 32) * Fraction(5, 9)
    else:
        celsius = amount - _CELSIUS_ZERO
    if target == "C":
        out = celsius
    elif target == "F":
        out = celsius * Fraction(9, 5) + 32
    else:
        out = celsius + _CELSIUS_ZERO
    names = {"C": "Celsius", "F": "Fahrenheit", "K": "Kelvin"}
    answer = (
        f"{render_exact(amount)} degrees {names[source]} = "
        f"{render_exact(out)} degrees {names[target]} -- exact from "
        f"F = 9/5 C + 32 and K = C + 273.15 (by definition)")
    return f"{out.numerator}/{out.denominator}", answer


def _compute_compound_feet(amount: Fraction, source: Unit
                          ) -> Tuple[str, str]:
    if source.quantity != "length":
        raise Refusal(
            f"a {source.name} measures {source.quantity} and feet and inches "
            f"measure length; no conversion relates two different quantities")
    inch = unit_named("inch")
    assert inch is not None
    total_inches = amount * source.factor / inch.factor
    feet = int(total_inches // 12)
    remainder = total_inches - 12 * feet

    def _show(value: Fraction) -> str:
        if value.denominator == 1:
            return str(value.numerator)
        return decimal_places(value, 2)

    feet_word = "foot" if feet == 1 else "feet"
    inch_text = _show(remainder)
    inch_word = "inch" if remainder == 1 else "inches"
    total_feet = decimal_places(total_inches / 12, 4)
    value = f"{feet} {feet_word} {inch_text} {inch_word}"
    source_word = source.name if amount == 1 else source.plural
    answer = (
        f"{render_exact(amount)} {source_word} = {value} "
        f"({total_feet} feet total) -- exact by the 1959 international yard "
        f"and pound definitions: 1 foot = 0.3048 metre and 1 inch = 0.0254 "
        f"metre")
    return value, answer


def _compute_median(*values: Fraction) -> Tuple[str, str]:
    if not values:
        raise Refusal("the median needs at least one number")
    ordered = sorted(values)
    n = len(ordered)
    if n % 2:
        result = ordered[n // 2]
        why = "the middle value"
    else:
        result = (ordered[n // 2 - 1] + ordered[n // 2]) / 2
        why = "the mean of the two middle values"
    shown = ", ".join(render_exact(v) for v in values)
    sorted_text = ", ".join(render_exact(v) for v in ordered)
    answer = (f"median of {shown} = {render_exact(result)} -- exact from "
              f"the sorted values {sorted_text}: {why}")
    return f"{result.numerator}/{result.denominator}", answer


def _compute_mean(*values: Fraction) -> Tuple[str, str]:
    if not values:
        raise Refusal("the mean needs at least one number")
    total = sum(values, Fraction(0))
    result = total / Fraction(len(values))
    shown = ", ".join(render_exact(v) for v in values)
    if result.denominator == 1:
        shown_result = str(result.numerator)
    else:
        shown_result = (f"{result.numerator}/{result.denominator} "
                        f"(= {render_exact(result)})")
    answer = (f"mean of {shown} = {shown_result} -- exact: the sum "
              f"{render_exact(total)} divided by the count {len(values)}")
    return f"{result.numerator}/{result.denominator}", answer


def _compute_sqrt(value: Fraction) -> Tuple[str, str]:
    if value < 0:
        raise Refusal(
            f"no rational square root exists for {render_exact(value)}: "
            f"{render_exact(value)} is negative, so it is not in the domain "
            f"of a rational square root (wrong-domain)")
    root_num, root_den = isqrt(value.numerator), isqrt(value.denominator)
    if (root_num * root_num != value.numerator
            or root_den * root_den != value.denominator):
        raise Refusal(
            f"no rational square root exists for {render_exact(value)}: "
            f"it is not a perfect square of a rational number (wrong-domain)")
    root = Fraction(root_num, root_den)
    root_text = (str(root.numerator) if root.denominator == 1
                 else f"{root.numerator}/{root.denominator}")
    extra = "" if root.denominator == 1 else f" (= {render_exact(root)})"
    answer = (f"the square root of {render_exact(value)} is "
              f"{root_text}{extra} -- exact: {root_text} squared equals "
              f"{render_exact(value)}")
    return root_text, answer


def _parse_measure(words: str) -> Optional[Tuple[Fraction, Unit, str]]:
    m = re.fullmatch(rf"(a|an|one|{_NUMBER})\s+([a-z]+)(?:\s+of\s+.+)?", words)
    if not m:
        return None
    token, unit_word = m.group(1), m.group(2)
    amount = Fraction(1) if token in ("a", "an", "one") \
        else parse_number(token)
    unit = unit_named(unit_word)
    if amount is None or unit is None:
        return None
    return amount, unit, words


def _compute_measure_compare(a_amount: Fraction, a_unit: Unit, a_text: str,
                             b_amount: Fraction, b_unit: Unit, b_text: str,
                             adjective: str, polar: bool) -> Tuple[str, str]:
    wanted = {"heavier": "mass", "lighter": "mass",
              "longer": "length", "shorter": "length"}[adjective]
    if a_unit.quantity != b_unit.quantity:
        raise Refusal(
            f"{a_text} measures {a_unit.quantity} and {b_text} measures "
            f"{b_unit.quantity}; no conversion relates two different quantities")
    if a_unit.quantity != wanted:
        raise Refusal(
            f"'{adjective}' compares {wanted}, while {a_text} measures "
            f"{a_unit.quantity}; a {adjective} comparison needs two "
            f"{wanted} quantities")
    av, bv = a_amount * a_unit.factor, b_amount * b_unit.factor
    canonical = _canonical(a_unit.quantity)
    a_label = canonical if av == 1 else canonical + "s"
    b_label = canonical if bv == 1 else canonical + "s"
    a_shown = f"{a_text} = {render_exact(av)} {a_label}"
    b_shown = f"{b_text} = {render_exact(bv)} {b_label}"
    if av == bv:
        word = {"mass": "weight", "length": "length", "time": "time"
                }[a_unit.quantity]
        answer = (f"the same {word}: {a_text} and {b_text} are equal -- "
                  f"{a_shown} and {b_shown} (exact by the declared unit "
                  f"table); compared on the {a_unit.quantity} scale")
        return "same", answer
    want_high = adjective in ("heavier", "longer")
    a_wins = (av > bv) if want_high else (av < bv)
    winner, loser = ((a_text, b_text) if a_wins else (b_text, a_text))
    lead = f"{'yes' if a_wins else 'no'}, " if polar else ""
    answer = (f"{lead}{winner} is {adjective} than {loser} -- {a_shown} "
              f"and {b_shown} (exact by the declared unit table); "
              f"compared on the {a_unit.quantity} scale")
    return winner, answer


def _compute_isotope_mass(z: int, a: int) -> Tuple[str, str]:
    from ..data_objects import nuclides as N
    try:
        nu = N.nuclide(z, a)
    except KeyError:
        raise Refusal(
            f"AME2020/NUBASE2020 hold no ground state for Z={z}, A={a}") from None
    if nu.mass_excess is None:
        raise Refusal(
            f"AME2020 holds no mass excess for {nu.name}; its atomic mass "
            f"cannot be derived")
    if nu.estimated:
        raise Refusal(
            f"AME2020 marks the mass excess of {nu.name} as estimated (#), "
            f"not measured; no measured atomic mass is derived")
    mass = Fraction(a) + nu.mass_excess / U_ENERGY_KEV
    shown = decimal_places(mass, 6)
    answer = (
        f"atomic mass of {nu.name} = {shown} u -- derived from the AME2020 "
        f"mass excess {nu.mass_excess_text} keV and {U_ENERGY_SOURCE}: "
        f"{a} + ({nu.mass_excess_text})/931494.10242; neutral atom")
    return f"{mass.numerator}/{mass.denominator}", answer


def _nuclide_or_refuse(z: int, a: int):
    from ..data_objects import nuclides as N
    try:
        return N.nuclide(z, a)
    except KeyError:
        raise Refusal(
            f"NUBASE2020 holds no ground state for Z={z}, A={a}") from None


def _compute_nuclide_half_life(z: int, a: int) -> Tuple[str, str]:
    nu = _nuclide_or_refuse(z, a)
    if nu.half_life == "stbl":
        return "stable", (f"{nu.name} is stable -- NUBASE2020 prints stbl for "
                          f"its ground state (source-bound recall)")
    if not nu.half_life or nu.half_life == "p-unst":
        raise Refusal(
            f"NUBASE2020 records no half-life value for {nu.name} "
            f"({nu.half_life or 'empty'}); no number is guessed")
    value = f"{nu.half_life} {nu.unit}"
    answer = (f"half-life of {nu.name} is {nu.half_life} {nu.unit} -- read "
              f"from NUBASE2020 (source-bound recall)")
    return value, answer


def _compute_nuclide_stability(z: int, a: int) -> Tuple[str, str]:
    nu = _nuclide_or_refuse(z, a)
    stable = nu.half_life == "stbl"
    value = "stable" if stable else "unstable"
    answer = (f"{nu.name} is {'stable' if stable else 'not stable'} -- "
              f"NUBASE2020 prints {nu.half_life or 'no value'}"
              f"{' for its ground state' if stable else ''} "
              f"(source-bound recall)")
    return value, answer


def _compute_molecule_mass(session, row: str) -> Tuple[str, str]:
    try:
        got = session.field_surface.field("molar_mass_u", row)
    except FieldError as error:
        raise Refusal(str(error)) from None
    value = f"{got.value.numerator}/{got.value.denominator}" \
        if isinstance(got.value, Fraction) else str(got.value)
    answer = (
        f"{row} is a molecule, not an atom; atomic weight applies to atoms. "
        f"Its derived molar mass is {got.rendered} u (molar_mass_u of {row}) "
        f"-- from the molecule table, summed from the element register")
    return value, answer


# ===========================================================================
# 4.  GROUNDING -- words to names, or nothing
# ===========================================================================

#: Words a field slot may carry that the register's field names do not spell
#: out.  Each maps to an *ordered* list of field names; the first one the
#: grounded row actually answers to is taken, so ``weight`` is the atomic
#: weight of an element and the molar mass of a molecule, and is nothing for
#: a row that holds neither.
FIELD_SYNONYMS: Dict[str, Tuple[str, ...]] = {
    "atomic weight": ("atomic_weight_u",),
    "atomic mass": ("atomic_weight_u",),
    "standard atomic weight": ("atomic_weight_u",),
    "relative atomic mass": ("atomic_weight_u",),
    "weight": ("atomic_weight_u", "molar_mass_u"),
    "mass": ("atomic_weight_u", "molar_mass_u"),
    "molar mass": ("molar_mass_u",),
    "molecular weight": ("molar_mass_u",),
    "molecular mass": ("molar_mass_u",),
    "relative molecular mass": ("molar_mass_u",),
    "relative formula mass": ("molar_mass_u",),
    "formula mass": ("molar_mass_u",),
    "block": ("group_block",),
    "group": ("group_block",),
    "family": ("group_block",),
    "kind of element": ("group_block",),
    "atomic number": ("z",),
    "proton number": ("z",),
    "name": ("name",),
    "element": ("name",),
    "dimension": ("dimension_si7",),
    "dimensions": ("dimension_si7",),
    "dimensional formula": ("dimension_si7",),
    "file": ("file",),
    "module": ("module", "file"),
    "number of rungs": ("rungs",),
    "melting point": ("melting_point_K",),
    "boiling point": ("boiling_point_K",),
    "temperature": ("temperature_C",),
    "celsius temperature": ("temperature_C",),
    "formula": ("formula",),
    "unit": ("unit",),
    "symbol": ("symbol",),
}

#: Trailing tokens of a register field name that are its unit or its
#: encoding, not its meaning: ``atomic_weight_u`` is read as *atomic weight*.
_FIELD_SUFFIXES = frozenset({
    "u", "k", "pm", "ev", "g", "per", "cm3", "kj", "mol", "si7", "ext10",
    "pauling", "code",
})


def field_words(name: str) -> Tuple[str, ...]:
    """The phrasings the register's own field name licenses."""
    tokens = name.lower().split("_")
    out = [" ".join(tokens)]
    while len(tokens) > 1 and tokens[-1] in _FIELD_SUFFIXES:
        tokens = tokens[:-1]
        out.append(" ".join(tokens))
    # 'density_g_per_cm3' -> 'density'
    for i, token in enumerate(tokens):
        if token in _FIELD_SUFFIXES and i > 0:
            out.append(" ".join(tokens[:i]))
            break
    return tuple(dict.fromkeys(out))


def _singular(word: str) -> str:
    return word[:-1] if len(word) > 3 and word.endswith("s") \
        and not word.endswith("ss") else word


#: Leading words of a row slot that name its *class*, not the row:
#: *the element C*, *the ratio 3/2*, *the function rung_audit*.
_CLASS_WORDS = (
    "the", "a", "an", "element", "chemical element", "ratio", "interval",
    "function", "declaration", "theorem", "lemma", "definition", "number",
    "word", "term", "molecule", "compound", "quantity", "constant",
    "musical interval", "one mole of", "1 mole of", "a mole of", "mole of",
)


def _strip_class(words: str) -> List[str]:
    """``words`` with leading class words removed, one at a time, and with
    a trailing ``atom`` or possessive removed -- every stage kept, longest
    first, so the grounding tries the words as written before it tries
    less."""
    out = [words.strip()]
    w = words.strip()
    changed = True
    while changed:
        changed = False
        for lead in sorted(_CLASS_WORDS, key=len, reverse=True):
            if w.startswith(lead + " "):
                w = w[len(lead) + 1:].strip()
                out.append(w)
                changed = True
                break
    for tail in (" atom", " atoms", "'s"):
        if w.endswith(tail):
            out.append(w[: -len(tail)].strip())
    return [x for x in dict.fromkeys(out) if x]


@dataclass(frozen=True)
class RowRef:
    """A grounded row: the surface form to ask with, and how it was found."""

    name: str
    rule: str


class Grounder:
    """Row, field and table grounding against one session's field surface."""

    def __init__(self, session) -> None:
        self.session = session
        self.surface = session.field_surface
        self._function_rows: Optional[Tuple[str, ...]] = None
        self._ratio_index: Optional[Dict[Fraction, List[str]]] = None
        self._relations: Optional[frozenset] = None

    # -- rows ------------------------------------------------------------

    def function_rows(self) -> Tuple[str, ...]:
        if self._function_rows is None:
            self._function_rows = tuple(
                self.surface.table_by_name("function").rows())
        return self._function_rows

    def ratio_index(self) -> Dict[Fraction, List[str]]:
        """Rows by the value of a declared ``ratio`` field."""
        if self._ratio_index is None:
            index: Dict[Fraction, List[str]] = {}
            for table in self.surface.tables():
                if table.kind != "carrier":
                    continue
                for key, fields in table.rows().items():
                    value = fields.get("ratio")
                    if isinstance(value, Fraction):
                        index.setdefault(value, []).append(key)
            self._ratio_index = index
        return self._ratio_index

    def rows(self, words: str) -> Tuple[RowRef, ...]:
        """Every row the words can name, each with its rule.

        Tried in order, and the first stage that grounds anything wins:
        the words as written (then with class words stripped), the words
        joined with underscores, a rational literal read against the
        declared ``ratio`` fields, and a module component of a declared
        function surface.
        """
        for form in _strip_class(words):
            if not form or len(form) > 120:
                continue
            if self.surface.matches(form):
                return (RowRef(form, "alias"),)
            joined = re.sub(r"\s+", "_", form)
            if joined != form and self.surface.matches(joined):
                return (RowRef(joined, "underscore-join"),)
            number = parse_number(form)
            if number is not None and "/" in form:
                hits = self.ratio_index().get(number, [])
                if hits:
                    return tuple(RowRef(h, f"ratio-value {form}")
                                 for h in hits)
            parts = joined.split("_")
            component = "_".join(parts)
            hits = [row for row in self.function_rows()
                    if component in row.split(".")]
            if hits:
                return tuple(RowRef(h, f"module-component {component}")
                             for h in hits)
        return ()

    def function_row(self, words: str) -> Tuple[RowRef, ...]:
        """A declared function surface named by its dotted name or by its
        last component."""
        for form in _strip_class(words):
            if form in self.function_rows():
                return (RowRef(form, "dotted-name"),)
            hits = [row for row in self.function_rows()
                    if row.split(".")[-1] == form]
            if hits:
                return tuple(RowRef(h, "last-component") for h in hits)
        return ()

    def relation_fields(self) -> frozenset:
        """Every ``<relation>_of`` field some carrier table holds."""
        if self._relations is None:
            names = set()
            for table in self.surface.tables():
                if table.kind != "carrier":
                    continue
                for fields in table.rows().values():
                    names.update(n for n in fields if n.endswith("_of"))
            self._relations = frozenset(names)
        return self._relations

    # -- fields ----------------------------------------------------------

    def row_fields(self, row: str) -> Tuple[str, ...]:
        try:
            return self.surface.fields(row).names
        except FieldError:
            return ()

    def field(self, words: str, row: str) -> Optional[Slot]:
        """The one field of ``row`` the words name, or ``None``."""
        held = self.row_fields(row)
        if not held:
            return None
        w = re.sub(r"^(the|its|a|an)\s+", "", words.strip())
        forms = list(dict.fromkeys([w, _singular(w),
                                    " ".join(_singular(t)
                                             for t in w.split())]))
        for form in forms:
            if form in FIELD_SYNONYMS:
                for name in FIELD_SYNONYMS[form]:
                    if name in held:
                        return Slot("field", name, words, "synonym")
        for form in forms:
            for name in held:
                if form in field_words(name) or form.replace(" ", "_") \
                        == name.lower():
                    return Slot("field", name, words, "field-name")
        return None


# ===========================================================================
# 5.  THE FRAMES
# ===========================================================================

Frame = Callable[[str, Grounder], List[Plan]]


def _row_slots(g: Grounder, words: str) -> List[Tuple[RowRef, Slot]]:
    return [(ref, Slot("row", ref.name, words, ref.rule))
            for ref in g.rows(words)]


def _field_plans(frame: str, g: Grounder, field_words_: str,
                 row_words: str) -> List[Plan]:
    plans: List[Plan] = []
    for ref, row_slot in _row_slots(g, row_words):
        fslot = g.field(field_words_, ref.name)
        if fslot is None:
            continue
        plans.append(Plan(frame, "field", (fslot, row_slot),
                          query=f"field {fslot.value} of {ref.name}"))
    return plans


def frame_arithmetic(t: str, g: Grounder) -> List[Plan]:
    body = re.sub(r"^(what is|what's|compute|calculate|evaluate|work out|"
                  r"what do you get if you|what do you get when you)\s+",
                  "", t)
    n = _NUMBER
    ops = r"(\+|-|\*|x|/|plus|minus|times|multiplied by|divided by|over)"
    a = op = b = None
    m = re.fullmatch(rf"({n})\s*{ops}\s*({n})", body)
    if m:
        a, op, b = m.group(1), _OPERATORS[m.group(2)], m.group(3)
    else:
        m = re.fullmatch(rf"(?:add|sum)\s+({n})\s+(?:and|to)\s+({n})", body) \
            or re.fullmatch(rf"(?:the )?(?:sum|total) (?:of|for) ({n}) "
                            rf"and ({n})", body)
        if m:
            a, op, b = m.group(1), "+", m.group(2)
        else:
            m = re.fullmatch(rf"(?:multiply\s+|(?:the )?product "
                             rf"(?:of|for)\s+)({n})\s+"
                             rf"(?:and|by)\s+({n})", body)
            if m:
                a, op, b = m.group(1), "*", m.group(2)
            else:
                m = re.fullmatch(rf"subtract ({n}) from ({n})", body)
                if m:
                    a, op, b = m.group(2), "-", m.group(1)
                else:
                    m = re.fullmatch(
                        rf"(?:the )?difference (?:of|for) ({n}) and ({n})",
                        body)
                    if m:
                        a, op, b = m.group(1), "-", m.group(2)
                    else:
                        m = re.fullmatch(
                            rf"(?:the )?quotient (?:of|for) ({n}) (?:and|by) "
                            rf"({n})", body)
                        if m:
                            a, op, b = m.group(1), "/", m.group(2)
                        else:
                            m = re.fullmatch(
                                rf"({n}) (less|more|fewer) than ({n})", body)
                            if m:
                                a = m.group(3)
                                op = ("-" if m.group(2) in ("less", "fewer")
                                      else "+")
                                b = m.group(1)
                            else:
                                m = re.fullmatch(
                                    rf"({n}) (added to|decreased by) ({n})",
                                    body)
                                if m:
                                    if m.group(2) == "added to":
                                        a, op, b = m.group(3), "+", m.group(1)
                                    else:
                                        a, op, b = m.group(1), "-", m.group(3)
                                else:
                                    m = re.fullmatch(
                                        rf"({n}) take away ({n})", body)
                                    if m:
                                        a, op, b = (m.group(1), "-",
                                                    m.group(2))
                                    else:
                                        m = re.fullmatch(
                                            rf"(?:increase )({n}) by ({n})",
                                            body)
                                        if m:
                                            a, op, b = (m.group(1), "+",
                                                        m.group(2))
                                        else:
                                            m = re.fullmatch(
                                                rf"({n}) increased by ({n})",
                                                body)
                                            if m:
                                                a, op, b = (m.group(1), "+",
                                                            m.group(2))
    if a is None or op is None or b is None:
        return []
    x, y = parse_number(a), parse_number(b)
    if x is None or y is None:
        return []
    return [Plan("arithmetic", "compute",
                 (Slot("number", str(x), a, "literal"),
                  Slot("operator", op, body, "operator-word"),
                  Slot("number", str(y), b, "literal")),
                 compute="arith", args=(op, x, y))]


def frame_school(t: str, g: Grounder) -> List[Plan]:
    """A school question form (11 December 2026; seven more 15 December 2026).

    Twenty-two shapes the school questions needed -- a percent of a number, a
    third angle, a mean speed, a force, a kinetic energy, a wave's speed,
    Ohm's law, two resistors in parallel, a slope, a base-2 logarithm, a
    multiset permutation, a modulus, a circle's area, a right triangle's sine,
    and the eight operations (like terms, quadratic roots, a derivative, an
    indefinite integral, a definite integral, a sine limit, a projectile's
    height and a photon's energy).  The forms and their exact computations are declared in
    :mod:`glm_universal.reasoning.school_forms`; a form reads only when its own
    words are present and its own slots are grounded, so a question that names
    a force but gives no mass falls through unchanged.
    """
    from ..reasoning import school_forms as sf
    got = sf.read(t)
    if got is None:
        #  A half match: a form's own words and slots are here and other words
        #  of the question are not read by it.  It plans a refusal that names
        #  the words it cannot read, so a half-read question is never answered
        #  (11 December 2026).
        half = sf.read_half(t)
        if half is None:
            return []
        form_id, left = half
        return [Plan("school", "compute", (), compute="school-half",
                     args=(form_id, ", ".join(left)))]
    form_id, values, words = got
    return [Plan("school", "compute",
                 tuple(Slot("number", str(value), word, f"form:{form_id}")
                       for value, word in zip(values, words)),
                 compute="school",
                 args=(form_id,) + tuple(values))]


def frame_science_fact(t: str, g: Grounder) -> List[Plan]:
    """A declared register fact (11 December 2026).

    The four shapes of :mod:`glm_universal.reasoning.science_facts` -- a
    substance's chemical symbol, a solution's pH, a quantity's SI unit, and
    the particle that sets an element's atomic number.  Each shape is anchored
    to the whole question, so a question that adds a word the shape does not
    account for is not read here; a shape that matches a subject no row holds
    plans a refusal that names the subject.
    """
    from ..reasoning import science_facts as facts
    try:
        got = facts.read(t)
    except facts.FactRefusal as refusal:
        return [Plan("science-fact", "compute", (),
                     compute="science-fact-refusal", args=(str(refusal),))]
    if got is None:
        return []
    fact_id, subject, condition = got
    return [Plan("science-fact", "compute",
                 (Slot("fact", fact_id, t, "fact-sheet"),),
                 compute="science-fact", args=(fact_id, subject, condition))]


def frame_elf(t: str, g: Grounder) -> List[Plan]:
    """One supplied elf program, or the census of the hundred (11 December 2026).

    The elf calculator supplies 1,000 puzzles and 1,000 programs; the tree's
    own integer interpreter decides a program -- every target reached, inside
    the value limit, every division exact.  The shape is anchored to the whole
    question, so a sentence that only says the word `elf` is not read here.
    """
    m = re.fullmatch(r"(?:run|read|check|score)\s+(?:the\s+)?elf\s+"
                     r"(?:program|puzzle)\s+(scored_\d{4})", t)
    if m:
        return [Plan("elf", "compute",
                     (Slot("program", m.group(1), m.group(1), "puzzle-id"),),
                     compute="elf", args=(m.group(1),))]
    if re.fullmatch(r"(?:run|read|check|score)\s+(?:the\s+)?elf\s+"
                    r"(?:programs|puzzles|census)", t):
        return [Plan("elf", "compute", (), compute="elf", args=("",))]
    return []


def frame_squares(t: str, g: Grounder) -> List[Plan]:
    """The supplied square table's score, or one row (11 December 2026).

    The table is the owner's Squares in Squares project: 1,000 rows, the side a
    39-place decimal, the score the sum of ``L/sqrt(n) - 1``.  The score is
    asked for as a rational interval, and one row is asked for by number.
    """
    m = re.fullmatch(r"(?:score|read|check)\s+(?:the\s+)?square\s+table\s+"
                     r"(?:(?:at\s+)?row\s+)?(\d{1,4})", t)
    if m:
        return [Plan("squares", "compute",
                     (Slot("row", m.group(1), m.group(1), "row-number"),),
                     compute="squares", args=(m.group(1),))]
    if re.fullmatch(r"(?:score|read|check)\s+(?:the\s+)?square\s+table", t):
        return [Plan("squares", "compute", (), compute="squares", args=("",))]
    return []


def frame_reach(t: str, g: Grounder) -> List[Plan]:
    """A costed derivation: a target priced from the given (11 December 2026).

    The elf method's other half: from the declared given the machine writes
    the shortest exact instruction program it can find for a target and
    states its cost, or refuses by name.  A question that names other given
    values is read too, so the cost is shown to be relative to the given.
    """
    m = re.fullmatch(r"(?:reach|price|cost)\s+(?:the\s+)?(?:number\s+)?"
                     r"(\d{1,6})(?:\s+from\s+([\d\s,]+))?", t)
    if m:
        seeds = (" ".join(m.group(2).replace(",", " ").split())
                 if m.group(2) else "")
        return [Plan("reach", "compute",
                     (Slot("target", m.group(1), m.group(1), "number"),),
                     compute="reach", args=(m.group(1), seeds))]
    if re.fullmatch(r"(?:price|reach|cost)\s+(?:the\s+)?landmarks?", t):
        return [Plan("reach", "compute", (), compute="reach", args=("", ""))]
    return []


def frame_place(t: str, g: Grounder) -> List[Plan]:
    """The packing method as a certificate (11 December 2026).

    The supplied squares item's method: a placement is certified by exact
    containment and separation, with the worst pair's slack and the density.
    The question shapes are the method's census, the declared pair and one
    supplied row's density.
    """
    if re.fullmatch(r"(?:the\s+)?packing method", t):
        return [Plan("place", "compute", (), compute="place", args=("", ""))]
    if re.fullmatch(r"(?:place|pack)\s+(?:the\s+)?pair", t):
        return [Plan("place", "compute", (), compute="place",
                     args=("pair", ""))]
    m = re.fullmatch(r"(?:packing )?density of (?:the )?row (\d{1,4})", t)
    if m:
        return [Plan("place", "compute",
                     (Slot("row", m.group(1), m.group(1), "row-number"),),
                     compute="place", args=("row", m.group(1)))]
    m = re.fullmatch(r"place (.+ at .+)", t)
    if m:
        return [Plan("place", "compute", (), compute="place",
                     args=("declared", m.group(1)))]
    return []


def frame_prime(t: str, g: Grounder) -> List[Plan]:
    m = re.fullmatch(rf"(?:is|tell me whether|tell me if|check whether|"
                     rf"check if|whether)\s+(?:the number\s+)?({_NUMBER})\s+"
                     rf"(?:is\s+)?(?:a\s+)?(?:prime(?:\s+number)?|"
                     rf"prime\s+or\s+composite(?:\s+number)?)", t)
    if not m:
        return []
    x = parse_number(m.group(1))
    if x is None:
        return []
    return [Plan("prime", "compute",
                 (Slot("number", str(x), m.group(1), "literal"),),
                 compute="prime", args=(x,))]


def frame_gcd_lcm(t: str, g: Grounder) -> List[Plan]:
    names = {"gcd": "gcd", "greatest common divisor": "gcd",
             "highest common factor": "gcd", "hcf": "gcd",
             "greatest common factor": "gcd", "lcm": "lcm",
             "least common multiple": "lcm", "lowest common multiple": "lcm"}
    alternation = "|".join(sorted(names, key=len, reverse=True))
    call = re.fullmatch(
        rf"(?:(?:what is|what's|compute|calculate|find)\s+)?(?:the\s+)?"
        rf"({alternation})\s*\(\s*((?:{_NUMBER})(?:\s*,\s*{_NUMBER})+)\s*\)",
        t)
    if call:
        words = re.findall(_NUMBER, call.group(2))
        values = [parse_number(w) for w in words]
        if any(v is None for v in values):
            return []
        fn = names[call.group(1)]
        return [Plan("gcd-lcm", "compute",
                     (Slot("function", fn, call.group(1), "function-word"),) +
                     tuple(Slot("number", str(v), w, "literal")
                           for v, w in zip(values, words)),
                     compute=fn, args=tuple(values))]
    bare = re.fullmatch(
        rf"(?:(?:what is|what's|compute|calculate|find)\s+)?(?:the\s+)?"
        rf"({alternation})\s+((?:{_NUMBER})(?:(?:,| and|, and)\s*"
        rf"(?:{_NUMBER}))+)$", t)
    if not bare:
        bare = re.fullmatch(
            rf"({alternation})\s+((?:{_NUMBER})(?:\s+(?:{_NUMBER}))+)$", t)
    if bare:
        m = bare
    else:
        m = re.search(rf"\b({alternation}) (?:of|for) "
                      rf"((?:{_NUMBER})(?:(?:,| and|, and) "
                      rf"(?:{_NUMBER}))+)$", t)
    if not m:
        return []
    words = re.findall(_NUMBER, m.group(2))
    values = [parse_number(w) for w in words]
    if any(v is None for v in values) or len(values) < 2:
        return []
    fn = names[m.group(1)]
    return [Plan("gcd-lcm", "compute",
                 (Slot("function", fn, m.group(1), "function-word"),) +
                 tuple(Slot("number", str(v), w, "literal")
                       for v, w in zip(values, words)),
                 compute=fn, args=tuple(values))]


_LINEAR_TERM = r"(-?\s*(?:\d+(?:/\d+)?(?:\.\d+)?)?)"


def _coefficient(text: str) -> Optional[Fraction]:
    text = text.replace(" ", "")
    if text in ("", "+"):
        return Fraction(1)
    if text == "-":
        return Fraction(-1)
    return parse_number(text)


def frame_certificate(t: str, g: Grounder) -> List[Plan]:
    """Derivations that carry a certificate (experiment X7).

    ``solve <a>x + <b>y = <c> in integers``, ``can ... be solved in
    integers``, ``bezout coefficients of <a> and <b>`` and ``factorise <n>``.
    An equation asked "in integers" that is not linear in ``x`` and ``y``
    reads as a plan that refuses, so it is declined rather than handed on.
    """
    m = re.fullmatch(r"(?:solve|can)\s+(.+?)\s+(?:be solved\s+)?"
                     r"(?:in|over) (?:the )?integers", t)
    if m:
        eq = m.group(1)
        lin = re.fullmatch(rf"{_LINEAR_TERM}\s*x\s*([+-])\s*"
                           rf"((?:\d+(?:/\d+)?(?:\.\d+)?)?)\s*y\s*=\s*"
                           rf"({_NUMBER})", eq)
        if lin:
            a = _coefficient(lin.group(1))
            b = _coefficient(lin.group(3))
            c = parse_number(lin.group(4))
            if a is not None and b is not None and c is not None:
                if lin.group(2) == "-":
                    b = -b
                return [Plan("certificate", "compute",
                             (Slot("equation", eq, eq, "linear-two-unknowns"),),
                             compute="linear", args=(a, b, c))]
        return [Plan("certificate", "compute",
                     (Slot("equation", eq, eq, "not-linear"),),
                     compute="not-linear", args=(eq,))]
    m = re.fullmatch(
        rf"(?:what is |what's |what are |find |give |state |write |express |"
        rf"show )?(?:the )?bezout (?:coefficients|identity) (?:of|for) "
        rf"({_NUMBER}) and ({_NUMBER})", t)
    if not m:
        m = re.fullmatch(
            rf"(?:what is |what's |what are |find |give |state |write |"
            rf"express |show )?(?:the )?extended euclid(?:ean)? "
            rf"(?:coefficients|identity) (?:of|for) "
            rf"({_NUMBER}) and ({_NUMBER})", t)
    if m:
        a, b = parse_number(m.group(1)), parse_number(m.group(2))
        if a is None or b is None:
            return []
        return [Plan("certificate", "compute",
                     (Slot("number", str(a), m.group(1), "literal"),
                      Slot("number", str(b), m.group(2), "literal")),
                     compute="bezout", args=(a, b))]
    m = re.fullmatch(
        rf"(?:what is |what's |find |give |state )?(?:the )?"
        rf"(?:prime )?factori[sz]ation (?:of|for) ({_NUMBER})", t)
    if not m:
        m = re.fullmatch(
            rf"(?:what are |find |list |give |state )?(?:the )?"
            rf"prime factors of ({_NUMBER})", t)
    if not m:
        m = re.fullmatch(
            rf"(?:write|express) ({_NUMBER}) as a product of "
            rf"(?:its )?prime factors", t)
    if not m:
        m = re.fullmatch(rf"(?:factori[sz]e|(?:the )?prime factori[sz]ation of)"
                         rf" ({_NUMBER})", t)
    if not m:
        m = re.fullmatch(rf"(?:what is |what's )?({_NUMBER}) as a product of "
                         rf"(?:its )?prime factors", t)
    if not m:
        m = re.fullmatch(rf"(?:factori[sz]e|break) ({_NUMBER}) into "
                         rf"(?:its )?primes?(?: factors)?", t)
    if not m:
        m = re.fullmatch(rf"factor ({_NUMBER})", t)
    if m:
        n = parse_number(m.group(1))
        if n is None:
            return []
        return [Plan("certificate", "compute",
                     (Slot("number", str(n), m.group(1), "literal"),),
                     compute="factorise", args=(n,))]
    return []


def frame_recognise(t: str, g: Grounder) -> List[Plan]:
    """*What fraction rounds to 0.142857?* -- rational recognition (Y2)."""
    m = re.fullmatch(r"(?:what|which) (?:simple )?fraction (?:rounds to|is "
                     r"rounded to|gives) (-?\d+(?:\.\d+)?)", t)
    if not m:
        m = re.fullmatch(r"recogni[sz]e (-?\d+(?:\.\d+)?) as a fraction", t)
    if not m:
        return []
    return [Plan("recognise", "compute",
                 (Slot("number", m.group(1), m.group(1), "decimal-as-written"),),
                 compute="recognise", args=(m.group(1),))]


def _quantity_list(words: str) -> List[str]:
    parts = re.split(r",\s*(?:and\s+)?|\s+and\s+", words.strip())
    return [re.sub(r"^(?:the|a|an)\s+", "", p.strip()) for p in parts
            if p.strip()]


def frame_dimensional(t: str, g: Grounder) -> List[Plan]:
    """*How does period depend on length and acceleration?* (Y3).

    Read on two bases, the extended ten-axis vector and the SI seven-axis
    projection, as :func:`_verify_two_terms` reads a dimension check: where
    the two disagree the licensing rule refuses.
    """
    patterns = (
        r"how does (?:the )?(.+?) depend on (.+)",
        r"express (?:the )?(.+?) in terms of (.+)",
        r"derive (?:a formula for )?(?:the )?(.+?) from (.+)",
        r"what formula (?:gives|relates) (?:the )?(.+?) (?:from|to) (.+)",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        target, given = m.group(1).strip(), tuple(_quantity_list(m.group(2)))
        if not given:
            return []
        slots = (Slot("quantity", target, target, "target"),) + tuple(
            Slot("quantity", w, w, "given") for w in given)
        return [Plan(f"dimensional-{basis}", "compute",
                     slots + (Slot("basis", basis, basis, "declared basis"),),
                     compute=f"monomial-{basis}", args=(basis, target, given))
                for basis in ("ext10", "si7")]
    return []


def frame_consistent(t: str, g: Grounder) -> List[Plan]:
    """*Is the atomic weight of iron consistent with 55.845?* (Y1)."""
    target = (r"(?:the )?(?:standard (?:value|atomic weight)|iupac value|"
              r"declared standard)|-?\d+(?:\.\d+)?")
    patterns = (
        (rf"is (?:the )?(.+?) of (.+?) (?:consistent|compatible) with "
         rf"({target})", 1, 2),
        (rf"is (.+?)'s (.+?) (?:consistent|compatible) with ({target})", 2, 1),
        (rf"does (?:the )?(.+?) of (.+?) agree with ({target})", 1, 2),
    )
    for pattern, ifield, irow in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        quoted = m.group(3)
        if not re.fullmatch(r"-?\d+(?:\.\d+)?", quoted):
            quoted = "standard"
        plans = []
        for ref, row_slot in _row_slots(g, m.group(irow)):
            fslot = g.field(m.group(ifield), ref.name)
            if fslot is None:
                continue
            plans.append(Plan("consistent", "compute",
                              (fslot, row_slot,
                               Slot("number", quoted, m.group(3),
                                    "decimal-as-written")),
                              compute="consistent",
                              args=(fslot.value, ref.name, quoted)))
        return plans
    return []


def frame_world_list(t: str, g: Grounder) -> List[Plan]:
    """*Which elements have an ionization energy inconsistent with the
    standard value?* (round 6 of the order, Phase 93): the discrepant rows of
    the register-against-the-world report, for one field."""
    m = re.fullmatch(r"which elements (?:have|hold) (?:an? |the )?(.+?) "
                     r"(?:inconsistent with|that disagrees? with) (?:the )?"
                     r"(?:standard (?:value|atomic weight)|iupac value|"
                     r"declared standard)", t)
    if not m:
        return []
    fslot = g.field(m.group(1), "Fe")
    if fslot is None:
        return []
    return [Plan("world-list", "compute",
                 (fslot, Slot("set", "element", "elements", "register")),
                 compute="world-list", args=(fslot.value,))]


def frame_convert(t: str, g: Grounder) -> List[Plan]:
    n = _NUMBER
    u = r"([a-z]+)"
    patterns = (
        (rf"convert ({n}) {u} (?:to|into|in) {u}", (1, 2, 3)),
        (rf"how many {u} (?:are |is )?(?:there )?in ({n}) {u}", (2, 3, 1)),
        (rf"how many {u} (?:is|are|make) ({n}) {u}", (2, 3, 1)),
        (rf"(?:what is|what's|express) ({n}) {u} (?:in|as) {u}", (1, 2, 3)),
        (rf"(?:change|turn) ({n}) {u} (?:to|into) {u}", (1, 2, 3)),
        (rf"write ({n}) {u} as {u}", (1, 2, 3)),
        (rf"put ({n}) {u} (?:in|into|to) {u}", (1, 2, 3)),
        (rf"({n}) {u} (?:in|to|as) {u}", (1, 2, 3)),
    )
    for pattern, (ia, isrc, idst) in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        amount = parse_number(m.group(ia))
        src, dst = unit_named(m.group(isrc)), unit_named(m.group(idst))
        if amount is None or src is None or dst is None:
            return []
        return [Plan("convert", "compute",
                     (Slot("number", str(amount), m.group(ia), "literal"),
                      Slot("unit", src.name, m.group(isrc), "unit-table"),
                      Slot("unit", dst.name, m.group(idst), "unit-table")),
                     compute="convert", args=(amount, src, dst))]
    return []


def frame_meaning(t: str, g: Grounder) -> List[Plan]:
    patterns = (
        r"what (?:does|do) (?:the (?:word|term) )?(.+?) mean",
        r"(?:what is |what's |explain |give |tell me )?the meaning of "
        r"(?:the (?:word|term) )?(.+)",
        r"define (?:the (?:word|term) )?(.+)",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if m:
            words = m.group(1)
            refs = g.rows(words)
            if not refs:
                return []
            return [Plan("meaning", "meaning",
                         (Slot("row", refs[0].name, words, refs[0].rule),),
                         query=f"meaning of {refs[0].name}")]
    return []


def frame_verify(t: str, g: Grounder) -> List[Plan]:
    rel = (r"(?:dimensionally )?(?:equal to|equals?|have the same "
           r"dimensions? as|has the same dimensions? as|have the dimensions? "
           r"of|has the dimensions? of|the same as)")
    ops = r"(times|multiplied by|divided by|over|per)"
    m = re.fullmatch(rf"(?:is|does|check (?:whether|that|if)|verify that) "
                     rf"(.+?) {rel} (.+?) {ops} (.+?)(?: dimensionally)?", t)
    if not m:
        return _verify_two_terms(t, g, rel)
    names: List[Tuple[str, str]] = []
    for words in (m.group(1), m.group(2), m.group(4)):
        refs = g.rows(words)
        if not refs:
            return []
        names.append((refs[0].name, words))
    op = "*" if m.group(3) in ("times", "multiplied by") else "/"
    (a, aw), (b, bw), (c, cw) = names
    return [Plan("verify", "verify",
                 (Slot("row", a, aw, "alias"), Slot("row", b, bw, "alias"),
                  Slot("operator", op, m.group(3), "operator-word"),
                  Slot("row", c, cw, "alias")),
                 query=f"{a} = {b} {op} {c}")]


def _verify_two_terms(t: str, g: Grounder, rel: str) -> List[Plan]:
    """*Does A have the same dimensions as B?* -- one declared rule.

    Phase 456 (``studies/REACH_GAPS_STUDY.md`` §2.2): the word *dimensions*
    names the SI projection, ``dimension_si7``, which is the declared default
    for this question.  One plan compares that layer for the two rows and
    states the extended-layer difference (plane angle) in words when it is
    there, so the answer is one value and no reader is misled that the two
    quantities are the same kind.
    """
    a_words = b_words = ""
    m = re.fullmatch(r"do (.+?) and (.+?) have the same dimensions?", t)
    if m:
        a_words, b_words = m.group(1), m.group(2)
    else:
        m = re.fullmatch(r"are the dimensions of (.+?) and (.+?) the same",
                         t)
        if m:
            a_words, b_words = m.group(1), m.group(2)
        else:
            m = re.fullmatch(r"is the dimension of (.+?) the same as the "
                             r"dimension of (.+?)", t)
            if m:
                a_words, b_words = m.group(1), m.group(2)
            else:
                m = re.fullmatch(
                    rf"(?:is|does|check (?:whether|that|if)|verify that) "
                    rf"(.+?) {rel} (.+?)(?: dimensionally)?", t)
                if not m:
                    return []
                a_words, b_words = m.group(1), m.group(2)
    a_refs, b_refs = g.rows(a_words), g.rows(b_words)
    if len(a_refs) != 1 or len(b_refs) != 1:
        return []
    a, b = a_refs[0].name, b_refs[0].name
    slots = (Slot("row", a, a_words, a_refs[0].rule),
             Slot("row", b, b_words, b_refs[0].rule))
    return [
        Plan("verify-si7", "same-dimensions", slots + (
            Slot("field", "dimension_si7", "dimensions", "layer SI7"),),
            compute="same-dimensions", args=(a, b)),
    ]


def frame_inverse_relation(t: str, g: Grounder) -> List[Plan]:
    """*The derivative of position* -- the row whose relation points here.

    The lexicon holds ``velocity derivative_of position``; *what is the
    derivative of position?* asks for the row at the other end.  The answer
    is addressed by value: every carrier row whose ``<relation>_of`` field
    names the grounded row.  One such row is an answer; several are a set,
    and are refused as such.
    """
    m = re.fullmatch(r"(?:what is |what's |give |find )?(?:the )?(.+?)"
                     r" the integral of", t)
    if m:
        refs = g.rows(m.group(1))
        if len(refs) == 1:
            return [Plan("inverse-relation", "inverse-integral",
                         (Slot("field", "derivative_of", "integral",
                               "relation-inverse"),
                          Slot("row", refs[0].name, m.group(1), refs[0].rule)),
                         compute="inverse", args=("derivative_of", refs[0].name))]
    m = re.fullmatch(r"(?:what is |what's |give |find )?the ([a-z ]+?) of "
                     r"(.+)", t)
    if not m:
        return []
    rel = m.group(1).strip().replace(" ", "_") + "_of"
    if rel not in g.relation_fields():
        return []
    refs = g.rows(m.group(2))
    if len(refs) != 1:
        return []
    return [Plan("inverse-relation", "inverse",
                 (Slot("field", rel, m.group(1), "relation-inverse"),
                  Slot("row", refs[0].name, m.group(2), refs[0].rule)),
                 compute="inverse", args=(rel, refs[0].name))]


def frame_relation(t: str, g: Grounder) -> List[Plan]:
    patterns = (
        (r"what is (.+?) the ([a-z ]+?) of", 1, 2),
        (r"(.+?) is the ([a-z ]+?) of (?:what|which [a-z]+)", 1, 2),
        (r"of what is (.+?) the ([a-z ]+)", 1, 2),
        (r"which [a-z]+ has (.+?) as its ([a-z ]+)", 1, 2),
    )
    for pattern, irow, irel in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        rel = m.group(irel).strip().replace(" ", "_") + "_of"
        plans = _field_plans("relation", g, rel, m.group(irow))
        if plans:
            return plans
    return []


def frame_dimension_derive(t: str, g: Grounder) -> List[Plan]:
    """*What are the dimensions of force?* -- derived from the unit (Phase 616)."""
    patterns = (
        r"(?:what (?:is|are) |give (?:me )?|state )?the (?:dimensions?|"
        r"dimensional formula) of (.+)",
        r"what dimensions? does (.+?) have",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        plans: List[Plan] = []
        for ref, row_slot in _row_slots(g, m.group(1)):
            fields = g.row_fields(ref.name)
            if "unit" not in fields or "dimension_si7" not in fields:
                continue
            try:
                held = g.surface.field("unit", ref.name)
            except FieldError:
                continue
            unit = held.value
            if not isinstance(unit, str) or not unit.strip():
                continue
            plans.append(Plan(
                "dimension-derive", "compute",
                (row_slot, Slot("unit", unit, unit, "declared-unit")),
                compute="dimension-derive", args=(ref.name, unit)))
        if plans:
            return plans
    return []


def frame_dimension(t: str, g: Grounder) -> List[Plan]:
    patterns = (
        r"(?:what (?:is|are) |give (?:me )?|state )?the (?:dimensions?|"
        r"dimensional formula) of (.+)",
        r"what dimensions? does (.+?) have",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if m:
            return _field_plans("dimension", g, "dimension", m.group(1))
    return []


def _compute_returned_fields(row: str) -> Tuple[str, str]:
    """Derive the fields a declared function returns from its source (Phase 618).

    Only a declared function surface is read.  The function's source is parsed
    without executing it, every return statement must return a literal mapping
    with string keys, and the sorted keys are the derived returned fields.  The
    existing ``returns`` field plan is an independent check through licensing.
    """
    import ast
    import importlib
    import inspect
    import textwrap
    from .fields import FUNCTION_SURFACES

    if row not in FUNCTION_SURFACES:
        raise Refusal(f"{row} is not a declared function surface, so its "
                      f"returned fields are not derived here")
    module_name, _, func_name = row.rpartition(".")
    if not module_name or not func_name:
        raise Refusal(f"{row} is not a dotted module function name")
    try:
        module = importlib.import_module(module_name)
        fn = getattr(module, func_name)
    except (ImportError, AttributeError) as why:
        raise Refusal(f"the declared function {row} cannot be read from its "
                      f"module: {why}") from None
    if not callable(fn):
        raise Refusal(f"{row} is not a callable function")
    try:
        source = inspect.getsource(fn)
        tree = ast.parse(textwrap.dedent(source))
    except (OSError, TypeError, SyntaxError) as why:
        raise Refusal(f"the source of {row} cannot be read: {why}") from None
    functions = [node for node in tree.body
                 if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                 and node.name == func_name]
    if not functions:
        raise Refusal(f"the function {func_name} is not defined in the "
                      f"source of {row}")

    def returns_in(node):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef,
                                  ast.Lambda)):
                continue
            if isinstance(child, ast.Return):
                yield child
            else:
                yield from returns_in(child)

    returns = list(returns_in(functions[0]))
    if not returns:
        raise Refusal(f"{row} has no return statement in its source")
    names: List[str] = []
    for ret in returns:
        if not isinstance(ret.value, ast.Dict):
            raise Refusal(f"{row} does not return a literal mapping in its "
                          f"source, so its returned fields are not derived "
                          f"here")
        for key_node in ret.value.keys:
            if not (isinstance(key_node, ast.Constant)
                    and isinstance(key_node.value, str)):
                raise Refusal(f"{row} returns a mapping with a non-string "
                              f"key, so its returned fields are not derived "
                              f"here")
            if key_node.value not in names:
                names.append(key_node.value)
    if not names:
        raise Refusal(f"{row} returns an empty mapping, so it has no "
                      f"returned fields to list")
    ordered = sorted(names)
    value = ", ".join(ordered)
    return (value,
            f"{row} returns {len(ordered)} fields, derived from the return "
            f"mapping keys written in its source: {value}")


def _group_block_category(z: int) -> str:
    """The element's group-block category from Z and its periodic position (Phase 619)."""
    from ..reasoning import periodic_table as pt
    if 57 <= z <= 71:
        return "Lanthanide"
    if 89 <= z <= 103:
        return "Actinide"
    try:
        pos = pt.position_of(z)
    except pt.PositionError as why:
        raise Refusal(f"Z = {z} has no periodic position: {why}") from None
    period, group, block = pos.period, pos.group, pos.block
    if block == "s":
        if z == 1:
            return "Nonmetal"
        if group == 18:
            return "Noble gas"
        if group == 1:
            return "Alkali metal"
        if group == 2:
            return "Alkaline earth metal"
    elif block == "d":
        return "Transition metal"
    elif block == "f":
        return "Lanthanide" if period == 6 else "Actinide"
    elif block == "p":
        if group == 18:
            return "Noble gas"
        if group == 17:
            return "Halogen"
        if group == 13:
            return "Metalloid" if period == 2 else "Post-transition metal"
        if group == 14:
            if period == 2:
                return "Nonmetal"
            return "Metalloid" if period in (3, 4) else "Post-transition metal"
        if group == 15:
            if period in (2, 3):
                return "Nonmetal"
            return "Metalloid" if period in (4, 5) else "Post-transition metal"
        if group == 16:
            if period in (2, 3, 4):
                return "Nonmetal"
            return "Metalloid" if period in (5, 6) else "Post-transition metal"
    raise Refusal(f"Z = {z} at period {period}, group {group}, block {block} "
                  f"is outside the group-block rule")


def _compute_group_block(session, row: str,
                         field_name: str) -> Tuple[str, str]:
    """Derive an element's group-block category from Z (Phase 619).

    ``reasoning.periodic_table.position_of`` derives the period, group and
    block from ``z`` and the declared period bounds; the lanthanide and
    actinide ranges and the p-block staircase complete the category.  The
    stored ``group_block`` field is an independent check through licensing;
    the two must agree.
    """
    from ..reasoning import periodic_table as pt
    if field_name != "group_block":
        raise Refusal(f"{row} field {field_name} is not group_block, so its "
                      f"group block is not derived here")
    try:
        z_held = session.field_surface.field("z", row)
    except FieldError as why:
        raise Refusal(f"{row} has no declared atomic number z, so its group "
                      f"block is not derived here: {why}") from None
    raw = z_held.value
    if isinstance(raw, bool) or not isinstance(raw, int):
        raise Refusal(f"the declared atomic number of {row} is {raw!r}, not "
                      f"an integer, so its group block is not derived here")
    z = raw
    category = _group_block_category(z)
    try:
        held = session.field_surface.field(field_name, row)
    except FieldError as why:
        raise Refusal(f"{row} has no stored {field_name} value to check "
                      f"against: {why}") from None
    if held.value != category:
        raise Refusal(f"the periodic position rule gives {category} for z = {z} "
                      f"but the element table holds {held.rendered} for {row}; "
                      f"the two disagree")
    pos = pt.position_of(z)
    answer = (
        f"{row} is {category} -- derived from its declared atomic number "
        f"z = {z} at period {pos.period}, group {pos.group}, block "
        f"{pos.block} by the periodic staircase rule; the element table "
        f"agrees (group_block of {row} = {held.rendered})")
    return category, answer


def frame_group_block(t: str, g: Grounder) -> List[Plan]:
    """An element's group-block category, derived from Z (Phase 619)."""
    cases = (
        (r"(?:which|what) (?:block|group)(?: of the periodic table)? "
         r"(?:is|does) (.+?) (?:in|belong to)", None, "block", 1),
        (r"what kind of element is (.+)", None, "kind of element", 1),
        (r"(?:what is |what's |give(?: me)? |find |state )?(?:the )?"
         r"(block|group|family|kind of element) of (.+)", 1, None, 2),
        (r"(?:what is |what's |give(?: me)? |find |state )?(?:the )?"
         r"(block|group|family|kind of element) for (.+)", 1, None, 2),
        (r"(.+?)'s (block|group|family|kind of element)", 2, None, 1),
        (r"what (block|group|family|kind of element) does (.+?) have",
         1, None, 2),
    )
    for pattern, ifield, fixed_field, irow in cases:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        field_words_ = fixed_field if ifield is None else m.group(ifield)
        row_words = m.group(irow)
        plans: List[Plan] = []
        for ref, row_slot in _row_slots(g, row_words):
            fslot = g.field(field_words_, ref.name)
            if fslot is None or fslot.value != "group_block":
                continue
            plans.append(Plan(
                "group-block", "field", (fslot, row_slot),
                compute="group-block", args=(ref.name, fslot.value)))
        if plans:
            return plans
    return []


def frame_returns_derive(t: str, g: Grounder) -> List[Plan]:
    """What a declared function returns, derived from its source (Phase 618)."""
    patterns = (
        r"what (?:fields |keys )?does (.+?) return",
        r"what is returned by (.+)",
        r"describe what (.+?) returns",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if m:
            refs = g.function_row(m.group(1))
            return [Plan("returns-derive", "fields",
                         (Slot("row", ref.name, m.group(1), ref.rule),),
                         compute="returns-derive", args=(ref.name,))
                    for ref in refs]
    return []


def frame_returns(t: str, g: Grounder) -> List[Plan]:
    patterns = (
        r"what (?:fields |keys )?does (.+?) return",
        r"what is returned by (.+)",
        r"describe what (.+?) returns",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if m:
            refs = g.function_row(m.group(1))
            return [Plan("returns", "fields",
                         (Slot("row", ref.name, m.group(1), ref.rule),),
                         query=f"fields of {ref.name}") for ref in refs]
    return []


def frame_prime_limit(t: str, g: Grounder) -> List[Plan]:
    """*What is the prime limit of 3/2?* -- derived from the ratio (Phase 615)."""
    subject: Optional[str] = None
    m = re.fullmatch(
        r"(?:(?:what is|what's|give(?: me)?|find|state)\s+)?(?:the\s+)?"
        r"prime limit (?:of|for) (.+)", t)
    if m:
        subject = m.group(1)
    else:
        m = re.fullmatch(r"what prime limit does (.+?) have", t)
        if m:
            subject = m.group(1)
    if subject is None:
        return []
    subject = re.sub(r"^(?:the\s+)?(?:ratio|interval)\s+", "", subject.strip())
    number = parse_number(subject)
    if number is not None:
        return [Plan("prime-limit", "compute",
                     (Slot("ratio", str(number), subject, "literal"),),
                     compute="prime-limit", args=(number, ""))]
    refs = g.rows(subject)
    if len(refs) != 1:
        return []
    if "ratio" not in g.row_fields(refs[0].name):
        return []
    try:
        held = g.surface.field("ratio", refs[0].name)
    except FieldError:
        return []
    if not isinstance(held.value, Fraction):
        return []
    return [Plan("prime-limit", "compute",
                 (Slot("row", refs[0].name, subject, refs[0].rule),
                  Slot("ratio", str(held.value), str(held.value),
                       "declared-ratio")),
                 compute="prime-limit", args=(held.value, refs[0].name))]


def frame_law_derivation(t: str, g: Grounder) -> List[Plan]:
    """The seven answered derivation-law operations as a typed plan (Phase 615)."""
    from . import derivation_two_frames as d2
    if d2.match_raw(t) is None:
        return []
    return [Plan("law-derivation", "law",
                 (Slot("operation", "derivation-law", t, "law-phrase"),),
                 compute="law-derivation", args=(t,))]


def law_question_answered(text: str) -> bool:
    """Whether a derivation-law reading of ``text`` is answered and gated."""
    from . import derivation_two_frames as d2
    if d2.match_raw(text) is None:
        return False
    from . import question_frames as qf
    reading = qf.read(text)
    return bool(reading is not None and reading.answered)


def dimension_derivation_answered(session, text: str) -> bool:
    """Whether ``text`` has an answered licensed ``dimension-derive`` plan."""
    low = clean(text)
    if "dimension" not in low and "dimensional formula" not in low:
        return False
    planned = plan_question(session, text)
    if planned.verdict != "answered" or planned.chosen is None:
        return False
    chosen = planned.chosen
    return (chosen.plan.frame == "dimension-derive"
            and chosen.faculty == "derive")


def frame_rung_count(t: str, g: Grounder) -> List[Plan]:
    """The norm family's rung count, derived from the generated family (Phase 617)."""
    patterns = (
        (r"how many (rungs?) (?:are in|are there in|does|do) "
         r"(.+?)(?: have)?", 1, 2),
        (r"(?:what is )?the number of (rungs?) (?:of|in) (.+)", 1, 2),
        (r"(.+?) has how many (rungs?)", 2, 1),
        (r"count the (rungs?) of (.+)", 1, 2),
    )
    expected = {ref.name
                for ref in g.function_row("completeness")}
    if not expected:
        return []
    for pattern, ifield, irow in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        field_words_ = m.group(ifield).strip()
        row_words = m.group(irow).strip()
        changed = True
        while changed:
            changed = False
            for tail in (" have", " ladder"):
                if row_words.endswith(tail):
                    row_words = row_words[:-len(tail)].strip()
                    changed = True
        plans: List[Plan] = []
        for ref, row_slot in _row_slots(g, row_words):
            if ref.name not in expected:
                continue
            fslot = g.field(field_words_, ref.name)
            if fslot is None or fslot.value != "rungs":
                continue
            plans.append(Plan(
                "rung-count", "count", (fslot, row_slot),
                compute="rung-count", args=(ref.name, fslot.value)))
        if plans:
            return plans
    return []


def frame_field(t: str, g: Grounder) -> List[Plan]:
    """The field of a row, in the shapes English asks it."""
    out: List[Plan] = []
    possessive = (r"(?:what is|what's|give|give me|find|state)\s+"
                  r"(?:the\s+)?(.+?)'s ([a-z_ ]+)")
    m = re.fullmatch(possessive, t)
    if m:
        out.extend(_field_plans("field", g, m.group(2), m.group(1)))
        if out:
            return out
    #  T12(a), 30 December 2026: only a Lean declaration is read from the
    #  Lean address table here.  A Python name is left to the program register
    #  (``tool source``), which names every file that writes it and refuses an
    #  ambiguous name instead of answering with one file.
    m = re.fullmatch(
        r"where is (.+?) (?:declared|written|proved|stated)", t)
    if m:
        for ref, row_slot in _row_slots(g, m.group(1)):
            if not any(table.name == "lean"
                       for table, _key in g.surface.matches(ref.name)):
                continue
            fslot = g.field("file", ref.name)
            if fslot is not None:
                out.append(Plan("field", "field", (fslot, row_slot),
                                query=f"field {fslot.value} of {ref.name}"))
        if out:
            return out
    specific = (
        # (pattern, field words, row group)
        (r"how heavy is (.+)", "weight", 1),
        (r"how much does (?:a|one|1) mole of (.+?) weigh", "molar mass", 1),
        (r"what does (?:a|one|1) mole of (.+?) weigh", "molar mass", 1),
        (r"(?:which|what) (?:block|group)(?: of the periodic table)? "
         r"(?:is|does) (.+?) (?:in|belong to)", "block", 1),
        (r"what kind of element is (.+)", "block", 1),
        (r"(?:which|what) element (?:has the symbol|is) (.+)", "name", 1),
        (r"(?:which|what) file (?:is )?(.+?)(?: in| declared| written| "
         r"proved)?", "file", 1),
        (r"in (?:which|what) file is (.+?)(?: declared| written| proved)?",
         "file", 1),
        (r"(?:which|what) file is (.+?) (?:declared|written|proved|stated) "
         r"in", "file", 1),
        (r"what file (?:declares|contains|holds) (.+)", "file", 1),
    )
    for pattern, fwords, irow in specific:
        m = re.fullmatch(pattern, t)
        if m:
            out.extend(_field_plans("field", g, fwords, m.group(irow)))
            if out:
                return out
    counting = (
        (r"how many ([a-z_ ]+?) (?:are in|are there in|does|do) (.+?)"
         r"(?: have)?", 1, 2),
        (r"(?:what is )?the number of ([a-z_ ]+?) (?:of|in) (.+)", 1, 2),
        (r"(.+?) has how many ([a-z_ ]+)", 2, 1),
        (r"count the ([a-z_ ]+?) of (.+)", 1, 2),
    )
    for pattern, ifield, irow in counting:
        m = re.fullmatch(pattern, t)
        if m:
            row_words = m.group(irow)
            changed = True
            while changed:
                changed = False
                for tail in (" have", " ladder"):
                    if row_words.endswith(tail):
                        row_words = row_words[:-len(tail)].strip()
                        changed = True
            out.extend(_field_plans("count", g, m.group(ifield), row_words))
            if out:
                return out
    general = (
        (r"(?:what is|what's|what are|give|give me|tell me|find|state)?\s*"
         r"(?:the )?([a-z_ ]+?) of (.+)", 1, 2),
        (r"(.+?)'s ([a-z_ ]+)", 2, 1),
        (r"what ([a-z_ ]+?) does (.+?) have", 1, 2),
        (r"(?:what is|what's|what are|give|give me|tell me|find|state)?\s*"
         r"(?:the )?([a-z_ ]+?) for (.+)", 1, 2),
    )
    for pattern, ifield, irow in general:
        m = re.fullmatch(pattern, t)
        if m:
            out.extend(_field_plans("field", g, m.group(ifield),
                                    m.group(irow)))
            if out:
                return out
    return out


# -- comparison: two rows, one declared comparative ---------------------------

@dataclass(frozen=True)
class Comparative:
    """A comparative word: the fields it reads and which end it wants."""

    word: str
    fields: Tuple[str, ...]
    wants: str          # "high" or "low"


#: The comparatives the ordering frame understands.  ``more <pole>`` and
#: ``less <pole>`` are read generically against any ``<a>_<b>`` coordinate
#: with its declared poles (0 is the first pole), so they are not listed.
COMPARATIVES: Tuple[Comparative, ...] = (
    Comparative("heavier", ("atomic_weight_u", "molar_mass_u"), "high"),
    Comparative("lighter", ("atomic_weight_u", "molar_mass_u"), "low"),
    Comparative("more massive", ("atomic_weight_u", "molar_mass_u"), "high"),
    Comparative("less massive", ("atomic_weight_u", "molar_mass_u"), "low"),
)


def _comparative_field(g: Grounder, word: str, row: str
                       ) -> Optional[Tuple[str, str, str]]:
    """``(field, wants, rule)`` for a comparative word on one row."""
    held = g.row_fields(row)
    for comp in COMPARATIVES:
        if comp.word == word:
            for name in comp.fields:
                if name in held:
                    return name, comp.wants, "comparative-table"
            return None
    m = re.fullmatch(r"(more|less) ([a-z ]+)", word)
    if not m:
        return None
    from ..reasoning.coordinate_order import POLES
    pole = m.group(2).strip()
    for name in sorted(POLES):
        low, high = POLES[name]
        if pole not in (low, high):
            continue
        more = m.group(1) == "more"
        wants = "low" if (pole == low) == more else "high"
        return name, wants, f"declared poles {low}=0, {high}=1"
    return None


def frame_compare(t: str, g: Grounder) -> List[Plan]:
    adj = r"(heavier|lighter|more massive|less massive|more [a-z]+|less [a-z]+)"
    patterns = (
        (rf"is (.+?) {adj} than (.+)", 1, 2, 3, True),
        (rf"(?:which|what)(?: [a-z]+)? is (?:the )?{adj}[,:]? (.+?) or (.+)",
         2, 1, 3, False),
        (rf"what's (?:the )?{adj}[,:]? (.+?) or (.+)", 2, 1, 3, False),
        (rf"which of (.+?) and (.+?) is (?:the )?{adj}", 1, 3, 2, False),
        (rf"between (.+?) and (.+?),? which is (?:the )?{adj}", 1, 3, 2,
         False),
        (rf"which is {adj}: (.+?) or (.+)", 2, 1, 3, False),
    )
    for pattern, ia, iadj, ib, polar in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        a_words, word, b_words = m.group(ia), m.group(iadj), m.group(ib)
        a_refs, b_refs = g.rows(a_words), g.rows(b_words)
        if len(a_refs) != 1 or len(b_refs) != 1:
            return []
        a, b = a_refs[0].name, b_refs[0].name
        fa = _comparative_field(g, word, a)
        fb = _comparative_field(g, word, b)
        if fa is None or fb is None or fa[1] != fb[1]:
            return []
        if fa[0] == fb[0]:
            query = f"order {fa[0]} of {a} and {b}"
        else:
            query = f"order {fa[0]} of {a} and {fb[0]} of {b}"
        return [Plan("compare", "ordering",
                     (Slot("row", a, a_words, a_refs[0].rule),
                      Slot("comparative", word, word, fa[2]),
                      Slot("field", fa[0], word, fa[2]),
                      Slot("row", b, b_words, b_refs[0].rule)),
                     query=query,
                     args=(fa[1], polar, a_words, b_words, word, a, fa[0],
                           b, fb[0]))]
    return []


def frame_missing_reference(t: str, g: Grounder) -> List[Plan]:
    """A comparison whose side, or unit, is missing: refuse by name.

    ``which is heavier, gold or this box`` names one readable side and one
    that has no mass reading; ``is 1 kg heavier than 900`` names one measure
    and one bare number.  Both refuse with the missing side or unit named,
    instead of falling through to a generic planner refusal.
    """
    adj = r"(heavier|lighter|longer|shorter|more massive|less massive)"
    wanted = {"heavier": "mass", "lighter": "mass",
              "more massive": "mass", "less massive": "mass",
              "longer": "length", "shorter": "length"}
    patterns = (
        (rf"(?:which|what) is (?:the )?{adj}[,:]? (.+?) or (.+)",
         2, 1, 3),
        (rf"what's (?:the )?{adj}[,:]? (.+?) or (.+)", 2, 1, 3),
        (rf"which of (.+?) and (.+?) is (?:the )?{adj}", 1, 3, 2),
        (rf"between (.+?) and (.+?),? which is (?:the )?{adj}", 1, 3, 2),
        (rf"is (.+?) {adj} than (.+)", 1, 2, 3),
    )
    def row_quantity(words: str, quantity: str) -> bool:
        refs = g.rows(words)
        if len(refs) != 1:
            return False
        held = g.row_fields(refs[0].name)
        names = {"mass": ("atomic_weight_u", "molar_mass_u"),
                 "length": ("atomic_radius_pm", "covalent_radius_pm")}
        return any(name in held for name in names.get(quantity, ()))
    for pattern, ia, iadj, ib in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        a_words, word, b_words = m.group(ia), m.group(iadj), m.group(ib)
        quantity = wanted[word]
        a_measure, b_measure = _parse_measure(a_words), _parse_measure(b_words)
        a_ok = (a_measure is not None and a_measure[1].quantity == quantity) \
            or row_quantity(a_words, quantity)
        b_ok = (b_measure is not None and b_measure[1].quantity == quantity) \
            or row_quantity(b_words, quantity)
        if a_ok == b_ok:
            return []
        good, bad, bad_measure = ((a_words, b_words, b_measure) if a_ok
                                  else (b_words, a_words, a_measure))
        if bad_measure is None and _bare_number(bad):
            message = (f"'{bad}' carries no unit, so it cannot be read on "
                       f"the {quantity} scale and compared with '{good}'")
        else:
            message = (f"'{bad}' has no {quantity} reading on a declared "
                       f"scale, so it cannot be compared with '{good}'")
        return [Plan("compare", "missing-reference",
                     (Slot("comparative", word, word, "comparative-word"),
                      Slot("row", good, good, "resolved-side"),
                      Slot("row", bad, bad, "missing-side")),
                     compute="missing-reference", args=(message,))]
    return []


def _bare_number(words: str) -> bool:
    """Whether ``words`` is a number with nothing else beside it."""
    return parse_number(clean(words)) is not None


_TABLE_NOUNS = {"element": "element", "elements": "element",
                "molecule": "molecule", "molecules": "molecule",
                "compound": "molecule", "compounds": "molecule"}
_SUPERLATIVES = {"largest": "largest", "highest": "largest",
                 "greatest": "largest", "biggest": "largest",
                 "maximum": "largest", "smallest": "smallest",
                 "lowest": "smallest", "least": "smallest",
                 "minimum": "smallest"}


def frame_extremum(t: str, g: Grounder) -> List[Plan]:
    sup = "|".join(_SUPERLATIVES)
    nouns = "|".join(_TABLE_NOUNS)
    m = re.fullmatch(rf"(?:which|what) ({nouns}) has the ({sup}) ([a-z ]+)",
                     t)
    if m:
        table, end, fwords = _TABLE_NOUNS[m.group(1)], \
            _SUPERLATIVES[m.group(2)], m.group(3)
    else:
        m = re.fullmatch(rf"(?:which|what) is the (heaviest|lightest) "
                         rf"({nouns})", t)
        if m:
            table = _TABLE_NOUNS[m.group(2)]
            end = "largest" if m.group(1) == "heaviest" else "smallest"
            fwords = "weight"
        else:
            m = re.fullmatch(rf"(?:what is )?the ({sup}) ([a-z ]+?) "
                             rf"(?:of|among) (?:any |all )?(?:the )?"
                             rf"({nouns})", t)
            if not m:
                return []
            table, end, fwords = _TABLE_NOUNS[m.group(3)], \
                _SUPERLATIVES[m.group(1)], m.group(2)
    rows = g.surface.table_by_name(table).rows()
    sample = next(iter(rows))
    fslot = g.field(fwords, sample)
    if fslot is None:
        return []
    return [Plan("extremum", "extremum",
                 (Slot("end", end, end, "superlative-word"), fslot,
                  Slot("table", table, table, "table-noun")),
                 query=f"{end} {fslot.value} in {table}")]


def frame_describe(t: str, g: Grounder) -> List[Plan]:
    m = re.fullmatch(r"(?:describe|tell me about|what is|what's|who is|"
                     r"profile)\s+(.+)", t)
    if not m:
        return []
    words = m.group(1)
    if re.search(r"\b(of|than|in|to)\b", words):
        return []
    refs = g.rows(words)
    if len(refs) != 1:
        return []
    return [Plan("describe", "describe",
                 (Slot("row", refs[0].name, words, refs[0].rule),),
                 query=f"describe {refs[0].name}")]


def frame_temperature(t: str, g: Grounder) -> List[Plan]:
    n = _NUMBER
    sc = r"(?:degrees?\s+)?(celsius|centigrade|fahrenheit|kelvin|c|f|k)"
    names = {"c": "C", "celsius": "C", "centigrade": "C",
             "f": "F", "fahrenheit": "F", "k": "K", "kelvin": "K"}
    amount = None
    src = dst = ""
    m = re.fullmatch(rf"convert ({n}) {sc} (?:to|into) {sc}", t)
    if m:
        amount, src, dst = parse_number(m.group(1)), m.group(2), m.group(3)
    else:
        m = re.fullmatch(rf"(?:what is )?({n}) {sc} (?:in|as) {sc}", t)
        if m:
            amount, src, dst = parse_number(m.group(1)), m.group(2), m.group(3)
        else:
            m = re.fullmatch(rf"how many {sc} (?:is|are) ({n}) {sc}", t)
            if m:
                amount = parse_number(m.group(2))
                src, dst = m.group(3), m.group(1)
            else:
                m = re.fullmatch(rf"express ({n}) {sc} (?:as|in|to) {sc}", t)
                if m:
                    amount = parse_number(m.group(1))
                    src, dst = m.group(2), m.group(3)
                else:
                    m = re.fullmatch(
                        rf"(?:change|turn) ({n}) {sc} (?:to|into) {sc}", t)
                    if m:
                        amount = parse_number(m.group(1))
                        src, dst = m.group(2), m.group(3)
                    else:
                        m = re.fullmatch(rf"write ({n}) {sc} as {sc}", t)
                        if m:
                            amount = parse_number(m.group(1))
                            src, dst = m.group(2), m.group(3)
                        else:
                            m = re.fullmatch(
                                rf"(?:what is |what's )?({n}) {sc} to {sc}",
                                t)
                            if m:
                                amount = parse_number(m.group(1))
                                src, dst = m.group(2), m.group(3)
    if amount is None:
        return []
    src_key, dst_key = names[src.lower()], names[dst.lower()]
    return [Plan("widen", "temperature",
                 (Slot("number", str(amount), str(amount), "literal"),
                  Slot("unit", src_key, src, "temperature-scale"),
                  Slot("unit", dst_key, dst, "temperature-scale")),
                 compute="temperature", args=(amount, src_key, dst_key))]


def frame_compound_feet(t: str, g: Grounder) -> List[Plan]:
    n = _NUMBER
    patterns = (
        rf"(?:convert|change) ({n}) ([a-z]+) (?:to|into|as) feet and inches",
        rf"(?:what is|what's) ({n}) ([a-z]+) (?:in|as) feet and inches",
        rf"(?:express|write) ({n}) ([a-z]+) (?:as|in|to) feet and inches",
        rf"how many feet and inches (?:is|are)(?: there)? in ({n}) ([a-z]+)",
        rf"how many feet and inches (?:is|are) ({n}) ([a-z]+)",
        rf"how many feet and inches in ({n}) ([a-z]+)",
        rf"(?:turn|put) ({n}) ([a-z]+) (?:to|into) feet and inches",
        rf"({n}) ([a-z]+) (?:in|to|as) feet and inches",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        amount = parse_number(m.group(1))
        unit = unit_named(m.group(2))
        if amount is None or unit is None:
            return []
        return [Plan("widen", "compound-feet",
                     (Slot("number", str(amount), m.group(1), "literal"),
                      Slot("unit", unit.name, m.group(2), "unit-table")),
                     compute="compound-feet", args=(amount, unit))]
    return []


def frame_measure_compare(t: str, g: Grounder) -> List[Plan]:
    adjective = ""
    a_text = b_text = ""
    polar = False
    m = re.fullmatch(
        r"(?:which|what) is (heavier|lighter|longer|shorter)(?:,|:)?\s+"
        r"(.+?) or (.+)", t)
    if m:
        adjective, a_text, b_text = m.group(1), m.group(2), m.group(3)
    else:
        m = re.fullmatch(r"which weighs (more|less)(?:,|:)?\s+(.+?) or (.+)", t)
        if m:
            adjective = "heavier" if m.group(1) == "more" else "lighter"
            a_text, b_text = m.group(2), m.group(3)
        else:
            m = re.fullmatch(
                r"is (.+?) (heavier|lighter|longer|shorter) than (.+)", t)
            if m:
                a_text, adjective, b_text = m.group(1), m.group(2), m.group(3)
                polar = True
    if not adjective:
        return []
    a = _parse_measure(a_text)
    b = _parse_measure(b_text)
    if a is None or b is None:
        return []
    (a_amount, a_unit, _), (b_amount, b_unit, _) = a, b
    return [Plan(
        "widen", "measure-compare",
        (Slot("number", str(a_amount), a_text, "literal"),
         Slot("unit", a_unit.name, a_text, "unit-table"),
         Slot("number", str(b_amount), b_text, "literal"),
         Slot("unit", b_unit.name, b_text, "unit-table"),
         Slot("comparative", adjective, adjective, "comparative-word")),
        compute="measure-compare",
        args=(a_amount, a_unit, a_text, b_amount, b_unit, b_text, adjective,
              polar))]


def frame_median(t: str, g: Grounder) -> List[Plan]:
    numbers = rf"({_NUMBER}(?:(?:,| and|, and)\s*{_NUMBER})*)"
    m = re.fullmatch(
        rf"(?:what is |what's |find |compute |calculate )?(?:the )?"
        rf"median(?:\s+value)? (?:of|for) "
        rf"{numbers}", t)
    if not m:
        m = re.fullmatch(
            rf"(?:what is |what's |find |compute |calculate )?(?:the )?"
            rf"median\s*\(\s*{numbers}\s*\)", t)
    if not m:
        return []
    words = re.findall(_NUMBER, m.group(1))
    values = [parse_number(w) for w in words]
    if not values or any(v is None for v in values):
        return []
    exact = tuple(v for v in values if v is not None)
    return [Plan("widen", "median",
                 tuple(Slot("number", str(v), w, "literal")
                       for v, w in zip(exact, words)),
                 compute="median", args=exact)]


def frame_mean(t: str, g: Grounder) -> List[Plan]:
    numbers = rf"({_NUMBER}(?:(?:,| and|, and)\s*{_NUMBER})*)"
    m = re.fullmatch(
        rf"(?:what is |what's |find |compute |calculate )?(?:the )?"
        rf"(?:mean|average)(?:\s+value)? (?:of|for) "
        rf"{numbers}", t)
    if not m:
        m = re.fullmatch(
            rf"(?:what is |what's |find |compute |calculate )?(?:the )?"
            rf"(?:mean|average)\s*\(\s*{numbers}\s*\)", t)
    if not m:
        return []
    words = re.findall(_NUMBER, m.group(1))
    values = [parse_number(w) for w in words]
    if not values or any(v is None for v in values):
        return []
    exact = tuple(v for v in values if v is not None)
    return [Plan("widen", "mean",
                 tuple(Slot("number", str(v), w, "literal")
                       for v, w in zip(exact, words)),
                 compute="mean", args=exact)]


def frame_square_root(t: str, g: Grounder) -> List[Plan]:
    m = re.fullmatch(
        rf"(?:what is |what's |find |compute |calculate |give )?(?:the )?"
        rf"sqrt\s*\(\s*({_NUMBER})\s*\)(?: as a rational number)?", t)
    if not m:
        m = re.fullmatch(
            rf"(?:what is |what's |find |compute |calculate |give )?(?:the )?"
            rf"(?:square root|sqrt) (?:of|for) ({_NUMBER})"
            rf"(?: as a rational number)?", t)
    if not m:
        m = re.fullmatch(
            rf"(?:what is |what's |find |compute |calculate |give )?(?:the )?"
            rf"(?:square root|sqrt)\s+({_NUMBER})(?: as a rational number)?",
            t)
    if not m:
        return []
    value = parse_number(m.group(1))
    if value is None:
        return []
    return [Plan("widen", "sqrt",
                 (Slot("number", str(value), m.group(1), "literal"),),
                 compute="sqrt", args=(value,))]


def _isotope_parts(g: Grounder, element_words: str, a_text: str
                   ) -> Optional[Tuple[RowRef, int, int]]:
    refs = g.rows(element_words)
    if len(refs) != 1:
        return None
    if "z" not in g.row_fields(refs[0].name):
        return None
    try:
        z = int(g.surface.field("z", refs[0].name).value)
    except (FieldError, TypeError, ValueError):
        return None
    return refs[0], z, int(a_text)


def _nuclide_name(text: str) -> Optional[Tuple[str, str]]:
    """Split a nuclide name into element words and mass number."""
    m = re.fullmatch(r"([a-z]+)[- ](\d+)", text)
    if m:
        return m.group(1), m.group(2)
    m = re.fullmatch(r"(\d+)\s*([a-z]+)", text)
    if m:
        return m.group(2), m.group(1)
    return None


def frame_isotope(t: str, g: Grounder) -> List[Plan]:
    nuc = r"(\d+\s*[a-z]+|[a-z]+(?:[- ]\d+))"
    m = re.fullmatch(
        r"(?:(?:what is|what's|give|find|state|tell me)\s+)?(?:the\s+)?"
        rf"(atomic weight|atomic mass|relative atomic mass)\s+(?:of|for)\s+"
        rf"{nuc}", t)
    if m:
        parsed = _nuclide_name(m.group(2))
        parts = _isotope_parts(g, parsed[0], parsed[1]) \
            if parsed is not None else None
        if parts is None:
            return []
        ref, z, a = parts
        return [Plan("widen", "isotope-mass",
                     (Slot("row", ref.name, parsed[0], ref.rule),
                      Slot("number", str(a), parsed[1], "mass-number")),
                     compute="isotope-mass", args=(z, a))]
    m = re.fullmatch(
        r"(?:(?:what is|what's|give|find|state|tell me)\s+)?(?:the\s+)?"
        rf"half[- ]life\s+(?:of|for)\s+{nuc}", t)
    if m:
        parsed = _nuclide_name(m.group(1))
        parts = _isotope_parts(g, parsed[0], parsed[1]) \
            if parsed is not None else None
        if parts is None:
            return []
        ref, z, a = parts
        return [Plan("widen", "nuclide-halflife",
                     (Slot("row", ref.name, parsed[0], ref.rule),
                      Slot("number", str(a), parsed[1], "mass-number")),
                     compute="nuclide-halflife", args=(z, a))]
    m = re.fullmatch(rf"is\s+{nuc}\s+stable", t)
    if m:
        parsed = _nuclide_name(m.group(1))
        parts = _isotope_parts(g, parsed[0], parsed[1]) \
            if parsed is not None else None
        if parts is None:
            return []
        ref, z, a = parts
        return [Plan("widen", "nuclide-stability",
                     (Slot("row", ref.name, parsed[0], ref.rule),
                      Slot("number", str(a), parsed[1], "mass-number")),
                     compute="nuclide-stability", args=(z, a))]
    return []


def frame_molecule_mass(t: str, g: Grounder) -> List[Plan]:
    m = re.fullmatch(
        r"(?:what is|what's|give|find|state|tell me)\s+(?:the\s+)?"
        r"(atomic weight|atomic mass)\s+of\s+(.+)", t)
    if not m:
        return []
    refs = g.rows(m.group(2))
    if len(refs) != 1:
        return []
    fields = g.row_fields(refs[0].name)
    if "molar_mass_u" not in fields or "atomic_weight_u" in fields:
        return []
    return [Plan("widen", "molecule-mass",
                 (Slot("row", refs[0].name, m.group(2), refs[0].rule),),
                 compute="molecule-mass", args=(refs[0].name,))]


def frame_widen(t: str, g: Grounder) -> List[Plan]:
    """The Phase 441 widen classes and named reach fixes."""
    for reader in (frame_temperature, frame_compound_feet,
                   frame_measure_compare, frame_median, frame_mean,
                   frame_square_root, frame_isotope, frame_molecule_mass):
        plans = reader(t, g)
        if plans:
            return plans
    return []


def frame_substrate(t: str, g: Grounder) -> List[Plan]:
    """The absorbed UBP laws: a question about the substrate itself.

    Read only when the text names the substrate (``golay``, ``leech``,
    ``codeword``, ``octad``, ``dodecad``) *and* has one of the declared shapes
    of :mod:`glm_universal.reasoning.law_absorption`; the answer is computed
    from the running code when the plan is run (Phase 75).
    """
    from ..reasoning import law_absorption as la
    read = la.read_question(t)
    if read is None:
        return []
    key, args = read
    fact = la.FACTS[key]
    return [Plan("substrate", "compute",
                 (Slot("fact", key, t, "substrate-shape"),
                  Slot("law", ", ".join(fact.laws), fact.says,
                       "absorbed-law"))
                 + tuple(Slot("number", str(a), str(a), "literal")
                         for a in args),
                 compute="substrate", args=(key,) + tuple(args))]


_WHY_SHAPE = re.compile(r"^(?:explain\s+)?(?:why|what causes|what makes)\b")

_WHY_STOP = frozenset((
    "why", "what", "how", "causes", "makes", "explain", "look", "appear",
    "during", "is", "the", "of", "to", "a", "an", "and", "do", "does",
    "it", "this", "that", "so", "as", "by", "with", "from", "in", "on",
    "at", "for", "or", "but", "if", "then", "than", "these", "those",
    "its", "while", "be", "are", "was", "were", "been", "being", "am",
    "make", "looks", "appears", "seems", "which", "when", "where", "who",
))


def frame_source_refusal(t: str, g: Grounder) -> List[Plan]:
    """A why-shaped question that no declared source row names (Phase 480).

    The frame reads one cleaned why / what-causes / what-makes question (with
    an optional leading ``explain``) and stops the words that carry no
    subject.  It searches every row key and alias of every table of the
    field surface whose kind is ``source`` (the element, molecule and fixed
    point tables).  When no source row names any subject word, the frame
    plans a named refusal that states what was searched -- the number of
    source tables, their rows and their names -- and that none names the
    words.  A question whose subject a source row names gets no plan from
    this frame, so every grounded question keeps the reading it had.
    """
    if not _WHY_SHAPE.match(t):
        return []
    words = [w for w in re.findall(r"[a-z]+", t) if w not in _WHY_STOP]
    if not words:
        return []
    sources = [table for table in g.surface.tables()
               if table.kind == "source"]
    names = [table.name for table in sources]
    rows = sum(len(table.rows()) for table in sources)
    tokens = set()
    for table in sources:
        for key in table.rows():
            tokens.update(re.findall(r"[a-z]+", str(key).lower()))
        for alias in table.aliases():
            tokens.update(re.findall(r"[a-z]+", str(alias).lower()))
    if any(word in tokens for word in words):
        return []
    message = (
        f"no register source explains the question: the {len(sources)} "
        f"declared source tables ({rows} rows: {', '.join(names)}) were "
        f"searched and no row key or alias names any of the words "
        f"{', '.join(dict.fromkeys(words))}")
    return [Plan("source-refusal", "refuse",
                 (Slot("subject", " ".join(words), t, "why-shape"),),
                 compute="source-refusal", args=(message,))]


#: The frames, in the order they are tried.  Every frame is tried; the order
#: only fixes the order candidates are listed in, never which one wins --
#: :func:`accept` is independent of it.
FRAMES: Tuple[Tuple[str, Frame], ...] = (
    ("arithmetic", frame_arithmetic),
    ("school", frame_school),
    ("widen", frame_widen),
    ("science-fact", frame_science_fact),
    ("elf", frame_elf),
    ("squares", frame_squares),
    ("reach", frame_reach),
    ("place", frame_place),
    ("prime", frame_prime),
    ("gcd-lcm", frame_gcd_lcm),
    ("certificate", frame_certificate),
    ("recognise", frame_recognise),
    ("dimensional", frame_dimensional),
    ("consistent", frame_consistent),
    ("world-list", frame_world_list),
    ("convert", frame_convert),
    ("meaning", frame_meaning),
    ("verify", frame_verify),
    ("relation", frame_relation),
    ("inverse-relation", frame_inverse_relation),
    ("dimension-derive", frame_dimension_derive),
    ("dimension", frame_dimension),
    ("returns-derive", frame_returns_derive),
    ("returns", frame_returns),
    ("group-block", frame_group_block),
    ("compare", frame_compare),
    ("missing-reference", frame_missing_reference),
    ("extremum", frame_extremum),
    ("prime-limit", frame_prime_limit),
    ("law-derivation", frame_law_derivation),
    ("rung-count", frame_rung_count),
    ("field", frame_field),
    ("describe", frame_describe),
    ("substrate", frame_substrate),
    ("source-refusal", frame_source_refusal),
)


def candidate_plans(text: str, grounder: Grounder) -> Tuple[Plan, ...]:
    """Every plan any frame reads the question as, deduplicated."""
    t = clean(text)
    seen: Dict[Tuple[Optional[str], Optional[str], Tuple[object, ...]],
               Plan] = {}
    for _name, frame in FRAMES:
        #  The law phrases keep their case: their readings are the same
        #  readings the frames surface asks for (Phase 615).
        source = text if frame is frame_law_derivation else t
        for plan in frame(source, grounder):
            key = (plan.query, plan.compute, tuple(map(str, plan.args)))
            seen.setdefault(key, plan)
    return tuple(seen.values())


# ===========================================================================
# 6.  EXECUTION AND LICENSING
# ===========================================================================

def _identity(session, row: str) -> str:
    """The row's own name or gloss, when it holds one that says more."""
    for label in ("name", "gloss"):
        try:
            value = session.field_surface.field(label, row)
        except FieldError:
            continue
        if isinstance(value.value, str) and value.value \
                and value.value.lower() != row.lower():
            return f"{label} = {value.value} (from the {value.table} table)"
    return ""


def _run_surface_compute(session, plan: Plan) -> Outcome:
    """The two computations that read the field surface themselves."""
    surface = session.field_surface
    if plan.compute == "same-dimensions":
        a, b = plan.args                                # type: ignore[misc]
        try:
            sa = surface.field("dimension_si7", a)
            sb = surface.field("dimension_si7", b)
            ea = surface.field("dimension_ext10", a)
            eb = surface.field("dimension_ext10", b)
        except FieldError as error:
            return Outcome(plan, False, "", "", reason=str(error),
                           kind="compute:same-dimensions", faculty="derive")
        same = sa.value == sb.value
        note = ""
        if ea.value != eb.value:
            note = (f"; the extended layer keeps plane angle and separates "
                    f"them: {a} = {ea.rendered}, {b} = {eb.rendered}")
        answer = (f"{'True' if same else 'False'} in SI dimensions: "
                  f"{sa.rendered} for {a} and {sb.rendered} for {b} "
                  f"(dimension_si7){note}")
        return Outcome(
            plan, True, "True" if same else "False", answer,
            kind="compute:same-dimensions",
            expected={"holds": "True" if same else "False",
                      "layer": "dimension_si7"}, faculty="derive")
    if plan.compute == "same-field":
        name, a, b = plan.args                          # type: ignore[misc]
        try:
            va, vb = surface.field(name, a), surface.field(name, b)
        except FieldError as error:
            return Outcome(plan, False, "", "", reason=str(error),
                           kind="compute:same-field", faculty="derive")
        same = va.value == vb.value
        return Outcome(
            plan, True, "True" if same else "False",
            f"{name}: {a} = {va.rendered} and {b} = {vb.rendered}; "
            f"{'the same' if same else 'different'} at this layer",
            kind="compute:same-field",
            expected={"holds": "True" if same else "False",
                      "layer": name}, faculty="derive")
    rel, target = plan.args                              # type: ignore[misc]
    wanted = {normalise(target)}
    for _table, key in surface.matches(target):
        wanted.add(normalise(key))
    hits: List[Tuple[str, str]] = []
    for table in surface.tables():
        if table.kind != "carrier":
            continue
        for key, fields in table.rows().items():
            value = fields.get(rel)
            items = value if isinstance(value, (tuple, list)) else (value,)
            if any(isinstance(v, str) and normalise(v) in wanted
                   for v in items):
                hits.append((table.name, key))
    names = sorted(dict.fromkeys(k for _t, k in hits))
    if not names:
        return Outcome(plan, False, "", "",
                       reason=f"no row holds {rel} = {target}",
                       kind="compute:inverse", faculty="address")
    if len(names) > 1:
        return Outcome(plan, False, "", "",
                       reason=f"{len(names)} rows hold {rel} = {target} "
                              f"({', '.join(names)}); a set is not one "
                              f"answer", kind="compute:inverse",
                       faculty="address")
    table_name = hits[0][0]
    if plan.intent == "inverse-integral":
        answer = (f"{names[0]} -- the {table_name} table holds "
                  f"({names[0]}, {rel}, {target}); {target} is an integral "
                  f"of {names[0]}, so {names[0]} is the quantity {target} is "
                  f"the integral of")
    else:
        answer = (f"{names[0]} -- the {table_name} table holds "
                  f"({names[0]}, {rel}, {target}), so {names[0]} is the "
                  f"{rel[:-3].replace('_', ' ')} of {target}")
    return Outcome(plan, True, names[0], answer,
                   kind="compute:inverse",
                   expected={"value": names[0], "relation": rel},
                   faculty="address")


def _held_overlap(session, *refs: str) -> str:
    """Why an ordering must be refused: the two held values overlap.

    ``refs`` is ``(row_a, field_a, row_b, field_b)``.  Each held value is
    read at its stated precision (round two, Y1c); overlapping intervals
    admit both orders (``GLM.SubstrateCognition.interval_overlap_undecided``),
    so an ordering between them is refused.  Returns ``""`` when there is
    nothing to refuse.
    """
    if len(refs) != 4:
        return ""
    a, fa, b, fb = refs
    try:
        va = session.field_surface.field(fa, a)
        vb = session.field_surface.field(fb, b)
    except FieldError:
        return ""
    ia, ib = _held_interval(va.value), _held_interval(vb.value)
    if ia is None or ib is None or not ia.overlaps(ib):
        return ""
    return (f"{fa} of {va.row} ({va.rendered}) and {fb} of {vb.row} "
            f"({vb.rendered}) overlap at their stated precision, so either "
            f"order is possible")


def run_plan(session, plan: Plan) -> Outcome:
    """Execute one plan and say whether it is licensed."""
    if plan.compute in ("same-field", "inverse", "same-dimensions"):
        return _run_surface_compute(session, plan)
    if plan.compute is not None:
        try:
            if plan.compute == "arith":
                value, answer = _compute_arith(*plan.args)       # type: ignore[arg-type]
            elif plan.compute == "prime":
                value, answer = _compute_primality(*plan.args)   # type: ignore[arg-type]
            elif plan.compute == "gcd":
                value, answer = _compute_gcd(*plan.args)         # type: ignore[arg-type]
            elif plan.compute == "lcm":
                value, answer = _compute_lcm(*plan.args)         # type: ignore[arg-type]
            elif plan.compute == "convert":
                value, answer = _compute_convert(*plan.args)     # type: ignore[arg-type]
            elif plan.compute == "temperature":
                value, answer = _compute_temperature(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "compound-feet":
                value, answer = _compute_compound_feet(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "median":
                value, answer = _compute_median(*plan.args)      # type: ignore[arg-type]
            elif plan.compute == "mean":
                value, answer = _compute_mean(*plan.args)        # type: ignore[arg-type]
            elif plan.compute == "sqrt":
                value, answer = _compute_sqrt(*plan.args)        # type: ignore[arg-type]
            elif plan.compute == "measure-compare":
                value, answer = _compute_measure_compare(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "missing-reference":
                raise Refusal(str(plan.args[0]))
            elif plan.compute == "source-refusal":
                raise Refusal(str(plan.args[0]))
            elif plan.compute == "isotope-mass":
                value, answer = _compute_isotope_mass(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "nuclide-halflife":
                value, answer = _compute_nuclide_half_life(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "nuclide-stability":
                value, answer = _compute_nuclide_stability(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "molecule-mass":
                value, answer = _compute_molecule_mass(session, *plan.args)  # type: ignore[arg-type]
            elif plan.compute == "prime-limit":
                value, answer = _compute_prime_limit(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "dimension-derive":
                value, answer = _compute_dimension_derivation(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "returns-derive":
                value, answer = _compute_returned_fields(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "group-block":
                value, answer = _compute_group_block(session, *plan.args)  # type: ignore[arg-type]
            elif plan.compute == "rung-count":
                value, answer = _compute_rung_count(session, *plan.args)  # type: ignore[arg-type]
            elif plan.compute == "law-derivation":
                from . import question_frames as qf
                reading = qf.read(str(plan.args[0]))
                if reading is None or not reading.answered:
                    raise Refusal("the derivation-law reading is not answered")
                value, answer = str(reading.value), reading.body()
            elif plan.compute == "linear":
                value, answer = _compute_linear(*plan.args)      # type: ignore[arg-type]
            elif plan.compute == "bezout":
                value, answer = _compute_bezout(*plan.args)      # type: ignore[arg-type]
            elif plan.compute == "factorise":
                value, answer = _compute_factorise(*plan.args)   # type: ignore[arg-type]
            elif plan.compute == "recognise":
                value, answer = _compute_recognise(*plan.args)   # type: ignore[arg-type]
            elif plan.compute.startswith("monomial-"):
                value, answer = _compute_monomial(session, *plan.args)  # type: ignore[arg-type]
            elif plan.compute == "consistent":
                value, answer = _compute_consistent(session, *plan.args)  # type: ignore[arg-type]
            elif plan.compute == "world-list":
                value, answer = _compute_world_list(*plan.args)  # type: ignore[arg-type]
            elif plan.compute == "substrate":
                from ..reasoning import law_absorption as la
                try:
                    value, answer = la.fact_value(*plan.args)   # type: ignore[arg-type]
                except la.FactRefusal as refusal:
                    raise Refusal(str(refusal)) from None
                laws = ", ".join(la.FACTS[str(plan.args[0])].laws)
                answer = f"{answer} [absorbed from {laws}]"
            elif plan.compute == "school":
                from ..reasoning import school_forms as sf
                try:
                    value, answer = sf.solve(          # type: ignore[arg-type]
                        str(plan.args[0]), *plan.args[1:],  # type: ignore[arg-type]
                        words=tuple(s.words for s in plan.slots))
                except sf.FormRefusal as refusal:
                    raise Refusal(str(refusal)) from None
            elif plan.compute == "science-fact":
                from ..reasoning import science_facts as facts
                try:
                    value, answer = facts.answer(*plan.args)  # type: ignore[arg-type]
                except facts.FactRefusal as refusal:
                    raise Refusal(str(refusal)) from None
            elif plan.compute == "science-fact-refusal":
                raise Refusal(str(plan.args[0]))
            elif plan.compute == "elf":
                from ..reasoning import elf_program as ep
                target = str(plan.args[0])
                if target:
                    puzzles = ep.load_puzzles()
                    if target not in puzzles:
                        raise Refusal(
                            f"the elf puzzle {target!r} is not in the supplied "
                            f"set of 1,000")
                    verdict = ep.check_program(puzzles[target],
                                               ep.load_programs()[target])
                    if not verdict["ok"]:
                        raise Refusal(
                            f"the elf program {target} is refused, "
                            f"{verdict['cause']}: {verdict['detail']}")
                    value = str(verdict["instructions"])
                    answer = ep.answer_text(target)
                else:
                    report = ep.elf_report()
                    declared = report["files"][ep.DECLARED_FILE]
                    second = report["files"][ep.SECOND_FILE]
                    value = str(declared["total_instructions"])
                    answer = (
                        f"the elf calculator: {declared['valid']} of "
                        f"{declared['rows']} programs in {ep.DECLARED_FILE} "
                        f"reach every target, for "
                        f"{declared['total_instructions']} instructions, which "
                        f"is the item's own figure; {ep.SECOND_FILE} holds "
                        f"{second['valid']} valid programs at "
                        f"{second['total_instructions']} instructions. "
                        f"{report['held']} of {report['of']} declared marks "
                        f"hold.")
            elif plan.compute == "squares":
                from ..reasoning import square_table as st
                from ..reasoning.exact_forms import decimal
                target = str(plan.args[0])
                if target:
                    rows = st.read_table()
                    n = int(target)
                    if n not in rows:
                        raise Refusal(
                            f"the supplied square table holds no row {n}; its "
                            f"rows run from 1 to 1000")
                    row = rows[n]
                    verdict = st.verify_row(n, row.side, row.squares)
                    if verdict["refused"]:
                        raise Refusal(
                            f"row {n} is refused, {verdict['refused']}: a "
                            f"stored angle is rational and its cosine is "
                            f"transcendental, so no exact half-extent exists "
                            f"in the item's own vocabulary")
                    value = decimal(row.side, 12)
                    answer = (
                        f"row {n}: the side is {value} against a grid side "
                        f"of {st.grid_side(n)}, so it "
                        f"{'beats' if st.beats_grid(n, row.side) else 'does not beat'} "
                        f"the grid; {verdict['squares']} squares decided "
                        f"{verdict['pairs']} pairs with {verdict['overlaps']} "
                        f"overlaps.")
                else:
                    report = st.square_report()
                    by_mark = {m["mark"]: m for m in report["marks"]}
                    s2 = by_mark["S2"]["measured"]
                    s3 = by_mark["S3"]["measured"]
                    s4 = by_mark["S4"]["measured"]
                    value = s3["low"]
                    nests = ("nests inside it" if s3["deeper_nested"]
                             else "does not nest")
                    contains = ("matches" if s3["contains"]
                                else "does not match")
                    answer = (
                        f"the supplied square table: {report['table_rows']} "
                        f"rows, {s2['verified']} verified exactly, "
                        f"{s2['refused_rotated']} refused as rotated, "
                        f"{s4['beating_grid']} beating the grid. The exact "
                        f"score at {s3['depth']} bits lies in [{s3['low']}, "
                        f"{s3['high']}], bounded by {s3['bound']}, and a run "
                        f"at twice the depth {nests}. The stale metadata "
                        f"score_true {s3['score_true']} {contains} the "
                        f"interval and is noted separately. {report['held']} "
                        f"of {report['of']} declared marks hold.")
            elif plan.compute == "reach":
                from ..reasoning import reach_program as rp
                target, given = str(plan.args[0]), str(plan.args[1])
                if not target:
                    report = rp.wide_reach_report()
                    parts = []
                    for row in report["census"]:
                        if row["steps"] is None:
                            parts.append(f"{row['value']} refused "
                                         f"({row['cause']})")
                        else:
                            parts.append(f"{row['value']} in {row['steps']} "
                                         f"({row['program']})")
                    value = str(sum(1 for r in report["census"]
                                    if r["steps"] is not None))
                    answer = (
                        f"the GLM's landmark counts priced by the elf method "
                        f"from the given "
                        f"{', '.join(str(s) for s in rp.SEEDS)}: "
                        + "; ".join(parts) +
                        f". {report['held']} of {report['of']} declared "
                        f"marks hold.")
                else:
                    seeds = (tuple(int(part) for part in given.split())
                             if given else rp.SEEDS)
                    try:
                        priced = rp.wide_price(int(target), seeds)
                    except rp.ReachRefusal as refusal:
                        raise Refusal(
                            f"{target} is not priced: {refusal.cause}: "
                            f"{refusal.detail}") from None
                    value = str(priced["steps"])
                    answer = rp.wide_answer_text(int(target), seeds)
            elif plan.compute == "place":
                from ..reasoning import placement as pl
                from ..reasoning import square_table as st
                from ..reasoning.exact_forms import decimal
                kind, which = str(plan.args[0]), str(plan.args[1])
                if kind == "declared":
                    items, side = pl.parse_placement(which)
                    verdict = pl.certify(items, side)
                    value = pl.density_text(verdict["density"], 9)
                    answer = (
                        f"the declared placement: {verdict['squares']} "
                        f"squares in a box of side "
                        f"{pl.density_text(pl.Surd(side), 12)}. The "
                        f"certificate: {'inside' if verdict['ok'] else 'not certified'}, "
                        f"{verdict['pairs']} pairs, clearance "
                        f"{pl.density_text(verdict['clearance'], 12)}, "
                        f"{len(verdict['contacts'])} exact contacts, "
                        f"{len(verdict['violations'])} violations. The density "
                        f"is {value}.")
                elif kind == "pair":
                    verdict = pl.demo_pair()
                    value = pl.density_text(verdict["density"], 6)
                    answer = (
                        f"the declared pair: one axis square and one at 45 "
                        f"degrees, in a box of side 1+sqrt(2). The "
                        f"certificate: {verdict['pairs']} pair apart, "
                        f"clearance {verdict['clearance']}, "
                        f"{len(verdict['violations'])} violations; the "
                        f"density is 6-4*sqrt(2) = {value}.")
                elif kind == "row":
                    rows = st.read_table()
                    n = int(which)
                    if n not in rows:
                        raise Refusal(
                            f"the supplied square table holds no row {n}; "
                            f"its rows run from 1 to 1000")
                    row = rows[n]
                    density = decimal(Fraction(n) / (row.side * row.side), 9)
                    value = density
                    answer = (
                        f"row {n}: the side is {decimal(row.side, 12)}, the "
                        f"grid side is {st.grid_side(n)}, and {n} unit "
                        f"squares in that box use a density of {density}.")
                    if any(angle != 0 for _x, _y, angle in row.squares):
                        bracket = pl.certify_bracket(row.squares, row.side)
                        low, high = bracket["clearance"]
                        answer += (
                            f" The stored angle is not a word, and the "
                            f"bracket track decides the row: "
                            f"{bracket['verdict']}, {bracket['violations']} "
                            f"overlaps, {bracket['ambiguous']} undecided, "
                            f"clearance [{decimal(low, 12)}, "
                            f"{decimal(high, 12)}].")
                else:
                    report = pl.packing_report()
                    law = report["law"]
                    value = str(law["beats"])
                    answer = (
                        f"the packing method: {law['beats']} of the "
                        f"{law['rows']} supplied rows beat the grid and every "
                        f"one carries a tilted square; the {law['ties']} that "
                        f"tie carry none. The ties' excess over the grid is "
                        f"{decimal(law['tie_price'][0], 15)} of score, the "
                        f"tilts' gain is {decimal(law['tilt_gain'][0], 9)}. "
                        f"{report['held']} of {report['of']} declared marks "
                        f"hold.")
            elif plan.compute == "school-half":
                form_id, left = plan.args          # type: ignore[misc]
                raise Refusal(
                    f"refused: the school form {form_id} reads part of this "
                    f"question and does not read '{left}', so the question is "
                    f"half read and is not answered")
            elif plan.compute == "not-linear":
                raise Refusal(f"{plan.args[0]} is not a linear equation in "
                              f"x and y, and only those are solved here")
            else:                                   # pragma: no cover
                raise Refusal(f"no computation {plan.compute!r}")
        except Refusal as refusal:
            faculty = ("table" if plan.compute in (
                "nuclide-halflife", "nuclide-stability")
                else "" if plan.compute == "source-refusal" else "derive")
            return Outcome(plan, False, "", "", reason=str(refusal),
                           kind=f"compute:{plan.compute}", faculty=faculty)
        recall = plan.compute in ("nuclide-halflife", "nuclide-stability")
        return Outcome(plan, True, value, answer,
                       kind=f"compute:{plan.compute}",
                       expected={"value": value, "computation":
                                 plan.compute},
                       faculty="table" if recall else "derive")
    assert plan.query is not None
    solution = session.ask(plan.query)
    expected = {str(k): str(v) for k, v in solution.expected.items()}
    if not solution.ok:
        return Outcome(plan, False, "", "", reason=solution.error or "",
                       kind=solution.kind, expected=expected)
    answer = solution.answer
    value = expected.get("value", answer)
    faculty = "table"
    if plan.intent == "ordering":
        verdict = expected.get("verdict", "")
        wants, polar, a_words, b_words, word = plan.args[:5]  # type: ignore[misc]
        overlap = _held_overlap(session, *plan.args[5:])
        if verdict in ("lt", "gt") and overlap:
            return Outcome(plan, False, "", "", reason=overlap,
                           kind=solution.kind, expected=expected,
                           faculty="derive")
        if verdict == "eq":
            value = "equal"
            lead = f"neither: {a_words} and {b_words} read the same"
        elif verdict in ("lt", "gt"):
            a_high = verdict == "gt"
            a_wins = a_high if wants == "high" else not a_high
            winner, loser = (a_words, b_words) if a_wins \
                else (b_words, a_words)
            value = f"winner={winner}"
            lead = (f"{'yes' if a_wins else 'no'}, " if polar else "") + \
                f"{winner} is {word} than {loser}"
        else:
            return Outcome(plan, False, "", "",
                           reason=f"the ordering gave no verdict: {answer}",
                           kind=solution.kind, expected=expected)
        answer = f"{lead} -- {answer}"
        faculty = "derive"
    elif plan.intent == "describe":
        row = plan.slots[0].value
        extra = _identity(session, row)
        if extra:
            answer = f"{answer}; {extra}"
        value = f"describe={row}"
    elif plan.intent == "extremum":
        value = expected.get("winners", answer)
        faculty = "derive"
    elif plan.intent == "verify":
        value = expected.get("holds", answer)
        faculty = "derive"
    elif plan.intent == "fields":
        value = expected.get("fields", answer)
    elif plan.intent == "meaning":
        value = answer
    elif expected.get("derived") == "yes":
        faculty = "derive"
    return Outcome(plan, True, value, answer, kind=solution.kind,
                   expected=expected, faculty=faculty)


def accept(outcomes: Sequence[Outcome]) -> Tuple[str, Optional[Outcome], str]:
    """The licensing rule: answer only on one agreed value.

    Returns ``(verdict, chosen, reason)``.  ``answered`` when every licensed
    outcome carries the same value (the chosen one is the first of them in
    frame order, and any of them would give the same value); ``ambiguous``
    when two licensed outcomes disagree; ``refused`` when plans ran and none
    was licensed; ``fallthrough`` when there was no plan at all.  The verdict
    and the value do not depend on the order of ``outcomes``;
    ``RequestProject/GLM/SemanticPlan.lean`` proves it.
    """
    if not outcomes:
        return "fallthrough", None, "no frame read the question"
    licensed = [o for o in outcomes if o.licensed]
    if not licensed:
        reasons = "; ".join(dict.fromkeys(o.reason for o in outcomes
                                          if o.reason))
        return "refused", None, reasons
    values = list(dict.fromkeys(o.value for o in licensed))
    if len(values) > 1:
        readings = "; ".join(f"{o.plan.query or o.plan.compute} -> "
                             f"{o.value}" for o in licensed)
        return "ambiguous", None, (f"{len(values)} licensed readings "
                                   f"disagree: {readings}")
    return "answered", licensed[0], ""


def plan_question(session, text: str,
                  grounder: Optional[Grounder] = None) -> Planned:
    """Every candidate plan for ``text``, run, and the licensing verdict."""
    g = grounder if grounder is not None else _grounder(session)
    plans = candidate_plans(text, g)
    outcomes = tuple(run_plan(session, plan) for plan in plans)
    verdict, chosen, reason = accept(outcomes)
    return Planned(text, verdict, outcomes, chosen, reason)


def _grounder(session) -> Grounder:
    cached = getattr(session, "_semantic_grounder", None)
    if cached is None:
        cached = Grounder(session)
        try:
            session._semantic_grounder = cached
        except AttributeError:                       # pragma: no cover
            pass
    return cached


def _trace(planned: Planned) -> Tuple[Dict[str, object], ...]:
    return tuple({**o.plan.as_dict(), "licensed": o.licensed,
                  "value": o.value, "reason": o.reason,
                  "faculty": o.faculty} for o in planned.outcomes)


def _machine_summary(machine) -> Dict[str, object]:
    """What the payload carries of the machine's verdict (Phase 153)."""
    return {k: machine.get(k) for k in (
        "admitted", "status", "exit", "lines", "machine_steps", "drift",
        "promoted", "computed", "read_register", "read_question",
        "carried")}


def ask_planned(session, text: str) -> Solution:
    """Answer ``text`` through the typed planner, or through the grammar.

    A question that :func:`engineering.domains.read_question` reads is handed
    to :meth:`GeometricSession.ask_engineering` first, so its declared
    contexts and tie offer are reached here as on the engineering surface.

    * a unique licensed value -- that plan's answer, with the plan, its
      slots and their provenance in the payload;
    * two licensed values -- a refusal naming both readings;
    * no licensed plan -- the grammar's own answer to ``text``, exactly as
      :meth:`GeometricSession.ask` gives it, with the refused plans'
      reasons added to the payload (and to the error, when the grammar also
      refuses).
    """
    from ..engineering import domains as dmn
    if dmn.read_question(text) is not None:
        return session.ask_engineering(text)
    planned = plan_question(session, text)
    trace = _trace(planned)
    try:
        query = parse_query(text, session.index)
    except QueryError:
        if planned.verdict != "answered" or planned.chosen is None:
            raise
        #  A plan that answered is its own reading of the question; a prose
        #  ``=`` the grammar sees as a chained equality does not hide it.
        query = Query(raw=text, normalised=normalise(text) or text.strip(),
                      kind="plan", domain=None,
                      operands=(planned.chosen.value,),
                      rule="typed_planner",
                      trace=("the typed planner answered this question; "
                             "the grammar did not parse it",))
    if planned.verdict == "answered" and planned.chosen is not None:
        o = planned.chosen
        steps = (
            Step("plan", f"Read as the {o.plan.frame} frame: intent "
                         f"{o.plan.intent}, slots " +
                 ", ".join(f"{s.role}={s.value!r} from {s.words!r} "
                           f"({s.rule})" for s in o.plan.slots),
                 f"plan: {o.plan.query or o.plan.compute}"),
            Step("license", f"{sum(1 for x in planned.outcomes if x.licensed)}"
                            f" of {len(planned.outcomes)} candidate plans "
                            f"solved, and every one that solved agrees",
                 f"value = {o.value}"),
        )
        expected = dict(o.expected)
        expected.setdefault("value", o.value)
        expected["plan"] = str(o.plan.query or o.plan.compute)
        expected["plan_kind"] = "query" if o.plan.query is not None \
            else "compute"
        expected["faculty"] = o.faculty
        # Phase 153 and Phase 360 (studies/CARRIED_READ_STUDY.md,
        # studies/FOLD_MACHINE_STUDY.md §7.7): an answered arith, convert,
        # gcd, lcm or prime plan, and an answered ordering or extremum
        # query plan, is said as a chain and run by the batch machine in its
        # reading mode (typed_ladder.plan_check); a plan the machine
        # disagrees with is refused as MACHINE_DRIFT.  The program goes to
        # the payload, never to the answer text.
        from ..reasoning import typed_ladder as tl
        machine = tl.plan_check(planned, session=session) if tl.ON else None
        if machine is None and tl.ON:
            machine = tl.search_check(planned)
        if machine is not None and not machine["admitted"]:
            kind_name = o.plan.compute or o.plan.intent
            who = (f"the {kind_name} plan"
                   if o.plan.compute in tl.KINDS or
                   o.plan.intent in tl.INTENTS else "the plan search")
            reason = (f"{tl.REFUSAL}: the batch machine disagrees with the "
                      f"{who} (GLM.CarriedRead."
                      f"first_lie_drifts); nothing was promoted")
            return Solution(query=query, kind="plan",
                            answer=f"refused: {reason}", ok=False,
                            error=reason,
                            payload={"plan": trace, "verdict": "refused",
                                     "machine": _machine_summary(machine)},
                            steps=(Step("machine", reason,
                                        f"drift = {machine['drift']}"),))
        payload = {"plan": trace, "verdict": "answered"}
        if machine is not None:
            payload["machine"] = _machine_summary(machine)
        return Solution(query=query, kind=o.kind or o.plan.intent,
                        answer=o.answer, steps=steps, expected=expected,
                        payload=payload, ok=True)
    if planned.verdict == "ambiguous":
        from ..reasoning import typed_ladder as tl
        machine = tl.search_check(planned) if tl.ON else None
        if machine is not None and not machine["admitted"]:
            reason = (f"{tl.REFUSAL}: the batch machine disagrees with the "
                      f"plan search (GLM.CarriedRead."
                      f"first_lie_drifts); nothing was promoted")
            return Solution(query=query, kind="plan",
                            answer=f"refused: {reason}", ok=False,
                            error=reason,
                            payload={"plan": trace, "verdict": "refused",
                                     "machine": _machine_summary(machine)},
                            steps=(Step("machine", reason,
                                        f"drift = {machine['drift']}"),))
        payload = {"plan": trace, "verdict": "ambiguous"}
        if machine is not None:
            payload["machine"] = _machine_summary(machine)
        return Solution(query=query, kind="plan", answer=f"refused: "
                        f"{planned.reason}", ok=False,
                        error=f"ambiguous: {planned.reason}",
                        payload=payload,
                        steps=(Step("ambiguous", planned.reason,
                                    "|values| > 1"),))
    solution = session.ask(text)
    if planned.verdict == "refused":
        named = [o.plan.compute for o in planned.outcomes
                 if o.plan.compute in ("missing-reference",
                                       "source-refusal")]
        if named:
            reason = planned.reason
            return Solution(query=query, kind="plan",
                            answer=f"refused: {reason}", ok=False,
                            error=reason,
                            payload={"plan": trace,
                                     "verdict": "refused",
                                     "named_refusal": True},
                            steps=(Step("plan", reason,
                                        "source-grounded refusal"
                                        if "source-refusal" in named
                                        else "missing reference"),))
        from ..reasoning import typed_ladder as tl
        machine = tl.search_check(planned) if tl.ON else None
        if machine is not None and not machine["admitted"]:
            reason = (f"{tl.REFUSAL}: the batch machine disagrees with the "
                      f"plan search (GLM.CarriedRead."
                      f"first_lie_drifts); nothing was promoted")
            return Solution(query=query, kind="plan",
                            answer=f"refused: {reason}", ok=False,
                            error=reason,
                            payload={"plan": trace, "verdict": "refused",
                                     "machine": _machine_summary(machine)},
                            steps=(Step("machine", reason,
                                        f"drift = {machine['drift']}"),))
        payload = dict(solution.payload)
        payload["plan"] = trace
        payload["verdict"] = "refused"
        if machine is not None:
            payload["machine"] = _machine_summary(machine)
        error = solution.error
        if not solution.ok:
            error = f"{planned.reason} (and the grammar: {solution.error})"
        return Solution(query=solution.query, kind=solution.kind,
                        answer=solution.answer if solution.ok
                        else f"unsolved: {error}", steps=solution.steps,
                        expected=solution.expected,
                        script_spec=solution.script_spec, payload=payload,
                        ok=solution.ok, error=error)
    return solution
