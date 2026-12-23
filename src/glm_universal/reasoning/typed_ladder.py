"""``glm_universal.reasoning.typed_ladder`` -- the typed planner and the
session's field answers through the batch machine (Phase 153).

*Created 31 October 2026.*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from studies/CARRIED_READ_STUDY.md
(§0, marks T1, T2, S1, S2) and MASTER_PLAN.md (Phase 153).*

*Last altered 23 December 2026 (Phase 480: the ``probability`` and
``confidence`` substrate facts at rate 1/6 are said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.48).*

*Last altered 20 December 2026 (Phase 403: the ``confidence`` substrate
fact at rate 3/5 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.47).*

*Last altered 20 December 2026 (Phase 402: the ``probability`` substrate
fact at rate 3/5 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.46).*

*Last altered 20 December 2026 (Phase 401: the ``confidence`` substrate
fact at rate 2/5 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.45).*

*Last altered 20 December 2026 (Phase 400: the ``probability`` substrate
fact at rate 2/5 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.44).*

*Last altered 20 December 2026 (Phase 399: the ``confidence`` substrate
fact at rate 3/10 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.43).*

*Last altered 20 December 2026 (Phase 398: the ``probability`` substrate
fact at rate 3/10 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.42).*

*Last altered 20 December 2026 (Phase 397: the ``confidence`` substrate
fact at rate 1/3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.41).*

*Last altered 20 December 2026 (Phase 396: the ``probability`` substrate
fact at rate 1/3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.40).*

*Last altered 20 December 2026 (Phase 395: the ``confidence`` substrate
fact at rate 1/5 is said as a certificate chain, and the module docstring
rate lists name 1/5 for ``probability`` and ``confidence``;
studies/CARRIED_READ_STUDY.md §7.39).*

*Last altered 20 December 2026 (Phase 394: the ``probability`` substrate
fact at rate 1/5 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.38).*

*Last altered 20 December 2026 (Phase 393: the plan search's licence rule
is said as a certificate chain (:func:`search_chain`, :func:`search_check`);
studies/CARRIED_READ_STUDY.md §7.37).*

*Last altered 20 December 2026 (Phase 392: the ``factorise`` bound rises to
10^12, with a Pratt certificate for a prime factor above 10^9;
studies/CARRIED_READ_STUDY.md §7.36).*

*Last altered 19 December 2026 (Phase 391: the ``closure`` substrate fact
for XOR is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.35).*

*Last altered 19 December 2026 (Phase 390: the ``outcome`` substrate fact
for the even weights 4 and 20 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.34).*

*Last altered 19 December 2026 (Phase 389: the ``covering-radius``
substrate fact is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.33).*

*Last altered 19 December 2026 (Phase 388: the ``confidence`` substrate
fact at rate 1/10000 for distances 0..3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.32).*

*Last altered 19 December 2026 (Phase 387: the ``probability`` substrate
fact at rate 1/10000 for right, wrong and refused is said as a certificate
chain; studies/CARRIED_READ_STUDY.md §7.31).*

*Last altered 19 December 2026 (Phase 386: the ``confidence`` substrate
fact at rate 1/1000 for distances 0..3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.30).*

*Last altered 19 December 2026 (Phase 385: the ``probability`` substrate
fact at rate 1/1000 for the outcomes right, wrong and refused is said as a
certificate chain; studies/CARRIED_READ_STUDY.md §7.29).*

*Last altered 19 December 2026 (Phase 384: the ``confidence`` substrate
fact at rate 1/100 for distances 0..3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.28).*

*Last altered 19 December 2026 (Phase 383: the ``probability`` substrate
fact at rate 1/100 for the outcomes right, wrong and refused is said as a
certificate chain; studies/CARRIED_READ_STUDY.md §7.27).*

*Last altered 19 December 2026 (Phase 382: the ``confidence`` substrate
fact at rate 1/10 for distances 0..3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.26).*

*Last altered 19 December 2026 (Phase 381: the ``probability`` substrate
fact at rate 1/10 for the outcomes right, wrong and refused is said as a
certificate chain; studies/CARRIED_READ_STUDY.md §7.25).*

*Last altered 19 December 2026 (Phase 380: the ``probability`` substrate
fact at rate 1/2 for the outcomes right, wrong and refused is said as a
certificate chain; studies/CARRIED_READ_STUDY.md §7.24).*

*Last altered 19 December 2026 (Phase 379: the ``probability`` substrate
fact at rate 1/4 for the outcomes right, wrong and refused is said as a
certificate chain; studies/CARRIED_READ_STUDY.md §7.23).*

*Last altered 19 December 2026 (Phase 378: the ``confidence`` substrate
fact at rate 1/4 for distances 0..3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.22).*

*Last altered 19 December 2026 (Phase 377: the ``outcome`` substrate fact
for the even weights 6..18 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.21).*

*Last altered 19 December 2026 (Phase 376: the ``descent`` substrate fact
is said as a certificate chain; studies/CARRIED_READ_STUDY.md §7.20).*

*Last altered 19 December 2026 (Phase 375: the ``unique-fraction``
substrate fact is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.19).*

*Last altered 19 December 2026 (Phase 374: the ``confidence`` substrate
fact at rate 1/2 for distances 0..3 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.18).*

*Last altered 19 December 2026 (Phase 373: the ``outcome`` substrate fact
for the odd weights 5..19 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.17).*

*Last altered 19 December 2026 (Phase 372: the ``closure`` substrate fact
for AND and OR is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.16).*

*Last altered 19 December 2026 (Phase 371, review: the ``outcome`` substrate
fact at weights 21..24 is said as a certificate chain, and the said-facts
list names ``outcome`` and ``probability``; studies/CARRIED_READ_STUDY.md
§7.15).*

*Last altered 19 December 2026 (Phase 370: the ``probability`` substrate fact
at bit-flip rates 0 and 1 is said as a certificate chain;
studies/CARRIED_READ_STUDY.md §7.14).*

*Last altered 19 December 2026 (Phase 369: the ``outcome`` substrate fact
for 0..3 errors is said as a certificate chain from the minimum weight;
studies/CARRIED_READ_STUDY.md §7.13).*

*Last altered 19 December 2026 (Phase 368: the ``always-right`` substrate
fact is said as a certificate chain from the rate and the Golay census;
studies/CARRIED_READ_STUDY.md §7.12).*

*Last altered 19 December 2026 (Phase 367: the ``corrects`` substrate fact is
said as a certificate chain -- the least nonzero weight and a weight-4 tie
witness; studies/CARRIED_READ_STUDY.md §7.11).*

*Last altered 18 December 2026 (Phase 366: the ``prime`` and ``factorise``
trial-division bound is raised from 10^8 to 10^9, where the loop fits the
stage budget; studies/CARRIED_READ_STUDY.md §7.10).*

*Last altered 18 December 2026 (Phase 365: every substrate weight count
0..24 as a certificate chain -- weights 8, 12 and 16 keep their counters
and the rest are counted by the census;
studies/CARRIED_READ_STUDY.md §7.9).*

*Last altered 18 December 2026 (Phase 364: a declared slice of the
substrate facts as certificate chains -- codewords, rate, weight counts at
0, 8, 12 and 16, min-distance, perfect at 23 and 24, and kissing;
studies/CARRIED_READ_STUDY.md §7.8).*

*Last altered 18 December 2026 (Phase 362: factorise certificate plans as
chains -- the input read from the question and a certificate step whose
offered factors the machine checks; studies/CARRIED_READ_STUDY.md §7.7).*

*Last altered 18 December 2026 (Phase 361: linear and Bezout certificate
plans as chains -- the inputs read from the question and a certificate step
whose offered witness the machine checks; studies/CARRIED_READ_STUDY.md §7.6).*

*Last altered 18 December 2026 (Phase 360: ordering and extremum plans as
chains -- register lookups and the exact comparative, and one lookup per row
with the top fold; studies/FOLD_MACHINE_STUDY.md §7.7).*

* **A typed plan as a chain.**  An answered ``arith``, ``gcd``, ``lcm``,
  ``prime`` or ``convert`` plan of the typed planner
  (:mod:`glm_universal.runtime.semantic_plan`) is said as a stepwise chain
  -- the numbers read from the question, the operation computed -- and run
  through :func:`planner_ladder.check_chain` in its reading mode
  (:func:`plan_check`).  An answered ``ordering`` or ``extremum`` query plan
  is said too: the two register readings (with any declared scale
  conversion) and the exact ``comparative`` writing ``winner=<word>`` or
  ``equal``; or one register lookup per row in sorted order and the ``top``
  fold of the column by counting.  An answered ``linear`` or ``bezout``
  certificate plan is said too: its inputs are read from the question and
  one ``certificate`` step offers the witness, which the machine checks
  independently before it writes the answer text.  An answered ``factorise``
  certificate plan is said the same way when its input is at most 10^12:
  the machine checks the offered prime factors by trial division up to
  10^9, by a Pratt certificate above 10^9, and by product.
  A declared slice of the ``substrate`` facts is said as one ``certificate``
  step whose machine rule computes the value from the Golay census or plain
  arithmetic: ``codewords``, ``rate``, ``weight-count`` at any weight
  0..24, ``min-distance``, ``covering-radius``, ``corrects``, ``outcome``
  at every weight 0..24, ``probability`` at rates 0, 1, 2/5, 3/5, 3/10,
  1/3, 1/4, 1/5, 1/2, 1/10, 1/100, 1/1000 and 1/10000,
  ``always-right`` at a rate in [0, 1], ``closure`` for XOR, AND and OR,
  ``perfect`` at 23 and 24, ``confidence`` at rates 1/2, 2/5, 3/5, 3/10,
  1/3, 1/4, 1/5, 1/10, 1/100, 1/1000 and 1/10000 for distances 0..3,
  ``unique-fraction``,
  ``descent``,
  and ``kissing``.  The
  other substrate facts stay unsaid.  A plan the machine disagrees with is to be
  refused as ``MACHINE_DRIFT``.
* **A field answer as one read.**  A ``field`` answer whose value is a
  scalar of a register table is one register read (:func:`field_check`);
  the machine must find it in its own copy of the register.

The gates themselves belong to the answering path
(``runtime/semantic_plan.ask_planned`` and ``runtime/session._solve_field``);
this module is what they call, and what the measurement calls directly.

Exactness
---------
Integers, :class:`fractions.Fraction` and strings only.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Tuple

__all__ = ["KINDS", "INTENTS", "REFUSAL", "ON", "plan_chain",
           "plan_check", "field_chain", "field_check", "field_lie",
           "typed_lie"]

#: The switch of this round's two answering-path gates (the typed planner's
#: and the field answers').  The gates read it; the frozen-path baseline is
#: taken with it off.  (The gates themselves live in ``runtime/`` and were
#: lost in the October 2026 reorganisation; see the module docstring.)
ON: bool = True

#: The plan kinds said as chains.
KINDS: Tuple[str, ...] = ("arith", "convert", "gcd", "lcm", "prime",
                         "linear", "bezout", "factorise", "substrate")

#: The query intents said as chains (Phase 360).
INTENTS: Tuple[str, ...] = ("ordering", "extremum")

#: The refusal a gate gives when the machine disagrees.
REFUSAL: str = "MACHINE_DRIFT"

_ARITH = {"+": "add", "-": "sub", "*": "mul", "/": "div"}


def _parse(value: str) -> object:
    from .stepwise_script import parse_value
    return parse_value(str(value).strip())


def _lookup_step(steps: List[object], row: str, field: str, table: str,
                 value: Fraction) -> Optional[int]:
    """Append one register lookup step, or return ``None`` when the reading
    is not a register line GLM-BAT can find."""
    from . import register_files as rf
    from .stepwise_script import Step
    v = Fraction(value)
    if rf.entry_line(row, field, v) is None:
        return None
    steps.append(Step(len(steps) + 1, "lookup", (), v,
                      f"{field} of {row}",
                      {"table": table, "row": row, "field": field,
                       "question": f"field {field} of {row}"}, "asked"))
    return len(steps)


def _ordering_chain(planned, o, session, steps: List[object]):
    """Two register lookups (carried to one scale when the declared bridge
    relates them), then the exact comparative writing ``winner=<word>`` or
    ``equal``."""
    from . import coordinate_order as cord
    from . import scale_conversion as sc
    from .stepwise_script import Chain, Step
    args = tuple(o.plan.args)
    if session is None or len(args) < 9:
        return None
    wants, _polar, a_words, b_words, word, a, fa, b, fb = args[:9]
    try:
        left = cord.reading(session.field_surface, str(fa), str(a))
        right = cord.reading(session.field_surface, str(fb), str(b))
    except Exception:
        return None
    lval, rval = left.value, right.value
    lcarry = rcarry = None
    if left.scale != right.scale:
        try:
            lcarry, rcarry = sc.bridge(left.scale, right.scale)
        except sc.ConversionError:
            return None
        lval = sc.apply(lcarry, left.value)
        rval = sc.apply(rcarry, right.value)
    li = _lookup_step(steps, left.row, left.field, left.table, left.value)
    if li is None:
        return None
    ri = _lookup_step(steps, right.row, right.field, right.table, right.value)
    if ri is None:
        return None
    for carry, idx, val, side in ((lcarry, li, lval, left),
                                  (rcarry, ri, rval, right)):
        if carry is not None and (carry.factor != 1 or carry.offset != 0):
            steps.append(Step(len(steps) + 1, "si", (idx,), val,
                              f"{side.field} of {side.row} in {side.scale}",
                              {"factor": _text(Fraction(carry.factor)),
                               "offset": _text(Fraction(carry.offset)),
                               "kind": "unit", "from": side.scale},
                              "asked"))
            if side is left:
                li = len(steps)
            else:
                ri = len(steps)
    symbol = ">" if str(wants) == "high" else "<"
    steps.append(Step(
        len(steps) + 1, "comparative", (li, ri), str(o.value),
        f"{word} of {a_words} and {b_words}",
        {"word": str(word), "phrase": str(word), "symbol": symbol,
         "rows": (str(a_words), str(b_words)), "prefix": "winner="},
        "asked"))
    return Chain(planned.text, tuple(steps), "typed")


def _extremum_chain(planned, o, session, steps: List[object]):
    """One register lookup per row of the named table in sorted row order,
    then the ``top`` fold of the column; the number of rows at the extremum
    is offered as the witness and the machine checks it by counting."""
    from . import column_extremum as cx
    from .carried_read import _sayable
    from .stepwise_script import Chain, Step
    plan = o.plan
    end, field, tab = (plan.slot("end"), plan.slot("field"),
                       plan.slot("table"))
    if session is None or end is None or field is None or tab is None:
        return None
    end_s, field_s, table_s = str(end.value), str(field.value), str(tab.value)
    if end_s not in ("largest", "smallest"):
        return None
    try:
        table = session.field_surface.table_by_name(table_s)
    except Exception:
        return None
    readings = []
    for key in sorted(table.rows()):
        status, payload = cx._row_reading(table, key, field_s)
        if status != "read":
            return None
        readings.append(payload)
    if not readings:
        return None
    for r in readings:
        if _lookup_step(steps, r.row, r.field, r.table, r.value) is None:
            return None
    best = (max if end_s == "largest" else min)(r.value for r in readings)
    k = sum(1 for r in readings if r.value == best)
    names = {r.row: r.row for r in readings}
    if any(not _sayable(t) for t in names):
        return None
    detail = {"fn": "top", "k": k, "symbol": ">" if end_s == "largest"
              else "<", "names": names, "set": table_s, "field": field_s,
              "table": table_s}
    steps.append(Step(len(steps) + 1, "fold", tuple(range(1, len(steps) + 1)),
                      str(o.value), f"{end_s} {field_s} in {table_s}", detail,
                      "asked"))
    return Chain(planned.text, tuple(steps), "typed")


def _certificate_chain(planned, o, args) -> Optional[object]:
    """The inputs read from the question, then a certificate step whose
    offered witness the machine checks and writes the answer text from."""
    from . import certificates as cert
    from . import primality_certificate as pc
    from .carried_read import FACTOR_LIMIT, PRIME_LIMIT, question_numbers
    from .stepwise_script import Chain, Step
    vals = []
    for v in args:
        f = Fraction(v)
        if f.denominator != 1:
            return None
        vals.append(f.numerator)
    written = set(question_numbers(planned.text))
    if any(Fraction(v) not in written for v in vals):
        return None
    steps: List[object] = []

    def lit(v: int) -> int:
        f = Fraction(v)
        steps.append(Step(len(steps) + 1, "literal", (), f, _text(f), {},
                          "asked"))
        return len(steps)

    if o.plan.compute == "factorise":
        if len(vals) != 1:
            return None
        n = vals[0]
        if n < 1 or n > FACTOR_LIMIT:
            return None
        got = cert.factorise(n)
        claim = ",".join(f"{p}^{e}" for p, e in got.factors) or "1"
        if claim != str(o.value):
            return None
        proofs: List[Tuple[int, object]] = []
        for p, _e in got.factors:
            if p <= PRIME_LIMIT:
                continue
            try:
                proof = pc.certify(p)
            except pc.NoCertificate:
                return None
            if proof.get("kind") != "pratt":
                return None
            chain = tuple(
                (int(ip), int(a),
                 tuple((int(q), int(ex)) for q, ex in fs))
                for ip, a, fs in proof["chain"])
            proofs.append((p, chain))
        i = lit(n)
        detail = {"kind": "factorise", "factors": got.factors,
                  "proofs": tuple(proofs)}
        inputs = (i,)
    elif o.plan.compute == "bezout":
        if len(vals) != 2:
            return None
        a, b = vals
        got = cert.bezout(a, b)
        claim = f"{got.g}={got.x},{got.y}"
        if claim != str(o.value):
            return None
        i, j = lit(a), lit(b)
        detail = {"kind": "bezout", "g": got.g, "x": got.x,
                  "y": got.y}
        inputs = (i, j)
    else:
        if len(vals) != 3:
            return None
        a, b, c = vals
        sol = cert.solve_linear(a, b, c)
        if sol.kind == "family":
            claim = f"x={sol.x0}+{sol.sx}k,y={sol.y0}+{sol.sy}k"
            detail = {"kind": "family", "x0": sol.x0, "y0": sol.y0,
                      "sx": sol.sx, "sy": sol.sy}
        else:
            claim = sol.kind
            detail = {"kind": sol.kind}
        if claim != str(o.value):
            return None
        i, j, k = lit(a), lit(b), lit(c)
        inputs = (i, j, k)
    steps.append(Step(len(steps) + 1, "certificate", inputs, str(o.value),
                      f"{o.plan.compute} certificate", detail, "asked"))
    return Chain(planned.text, tuple(steps), "typed")


def _substrate_chain(planned, o) -> Optional[object]:
    """One certificate step for a substrate fact the machine can compute
    from the Golay census or plain arithmetic; ``None`` for a fact outside
    the said slice (Phases 364, 365, 367, 368, 369, 370, 371, 372, 373, 374,
    375, 376, 377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388,
    389, 390, 391, 394, 395, 396, 397, 398, 399, 400, 401, 402, 403
    and 480)."""
    from .carried_read import _sayable
    from .stepwise_script import Chain, Step
    args = tuple(o.plan.args)
    if not args:
        return None
    key, rest = str(args[0]), tuple(args[1:])
    if key in ("codewords", "rate", "min-distance", "covering-radius",
               "corrects", "kissing", "unique-fraction", "descent"):
        if rest:
            return None
        detail = {"kind": "substrate", "fact": key, "args": ()}
    elif key == "weight-count":
        if len(rest) != 1:
            return None
        try:
            weight = int(str(rest[0]))
        except ValueError:
            return None
        if not 0 <= weight <= 24:
            return None
        detail = {"kind": "substrate", "fact": key, "args": (weight,)}
    elif key == "perfect":
        if len(rest) != 1:
            return None
        try:
            length = int(str(rest[0]))
        except ValueError:
            return None
        if length not in (23, 24):
            return None
        detail = {"kind": "substrate", "fact": key, "args": (length,)}
    elif key == "outcome":
        if len(rest) != 1:
            return None
        try:
            weight = int(str(rest[0]))
        except ValueError:
            return None
        if not 0 <= weight <= 24:
            return None
        detail = {"kind": "substrate", "fact": key, "args": (weight,)}
    elif key == "closure":
        if len(rest) != 1:
            return None
        op = str(rest[0])
        if op not in ("xor", "and", "or"):
            return None
        detail = {"kind": "substrate", "fact": key, "args": (op,)}
    elif key == "probability":
        if len(rest) != 2:
            return None
        which, rate_arg = rest
        if str(which) not in ("right", "wrong", "refused"):
            return None
        try:
            rate = Fraction(rate_arg)
        except (TypeError, ValueError, ZeroDivisionError):
            return None
        if rate not in (0, 1, Fraction(2, 5), Fraction(3, 5),
                        Fraction(3, 10), Fraction(1, 3), Fraction(1, 6),
                        Fraction(1, 4), Fraction(1, 5),
                        Fraction(1, 2), Fraction(1, 10), Fraction(1, 100),
                        Fraction(1, 1000), Fraction(1, 10000)):
            return None
        detail = {"kind": "substrate", "fact": key,
                  "args": (str(which), rate.numerator, rate.denominator)}
    elif key == "confidence":
        if len(rest) != 2:
            return None
        try:
            dist = int(str(rest[0]))
            rate = Fraction(rest[1])
        except (TypeError, ValueError, ZeroDivisionError):
            return None
        if not 0 <= dist <= 3 or rate not in (Fraction(1, 2),
                                               Fraction(2, 5),
                                               Fraction(3, 5),
                                               Fraction(3, 10),
                                               Fraction(1, 3),
                                               Fraction(1, 6),
                                               Fraction(1, 4),
                                               Fraction(1, 5),
                                               Fraction(1, 10),
                                               Fraction(1, 100),
                                               Fraction(1, 1000),
                                               Fraction(1, 10000)):
            return None
        detail = {"kind": "substrate", "fact": key,
                  "args": (dist, rate.numerator, rate.denominator)}
    elif key == "always-right":
        if len(rest) != 1:
            return None
        try:
            rate = Fraction(rest[0])
        except (TypeError, ValueError, ZeroDivisionError):
            return None
        if not 0 <= rate <= 1:
            return None
        detail = {"kind": "substrate", "fact": key,
                  "args": (rate.numerator, rate.denominator)}
    else:
        return None
    value = str(o.value)
    if not _sayable(value):
        return None
    step = Step(1, "certificate", (), value, f"{key} substrate fact",
                detail, "asked")
    return Chain(planned.text, (step,), "typed")


def plan_chain(planned, session=None) -> Optional[object]:
    """The stepwise chain of an answered typed plan of :data:`KINDS` or of
    an answered query plan of :data:`INTENTS`, or ``None`` for any other
    plan."""
    from .stepwise_script import Chain, Step
    if planned is None or planned.verdict != "answered" or \
            planned.chosen is None:
        return None
    o = planned.chosen
    if o.plan.intent in INTENTS:
        steps: List[object] = []
        if o.plan.intent == "ordering":
            return _ordering_chain(planned, o, session, steps)
        return _extremum_chain(planned, o, session, steps)
    kind = o.plan.compute
    if kind not in KINDS:
        return None
    if kind in ("linear", "bezout", "factorise"):
        return _certificate_chain(planned, o, tuple(o.plan.args))
    if kind == "substrate":
        return _substrate_chain(planned, o)
    args = tuple(o.plan.args)
    steps = []

    def lit(v: Fraction) -> int:
        v = Fraction(v)
        s = Step(len(steps) + 1, "literal", (), v, _text(v), {}, "asked")
        steps.append(s)
        return s.index

    def add(op: str, ins: Tuple[int, ...], value: object,
            detail: Optional[Dict[str, object]] = None) -> int:
        s = Step(len(steps) + 1, op, ins, value, f"{op} of steps", 
                 dict(detail or {}), "asked")
        steps.append(s)
        return s.index

    claim = _parse(o.value)
    if kind == "arith":
        op, a, b = args
        i, j = lit(a), lit(b)
        add(_ARITH[str(op)], (i, j), claim)
    elif kind == "convert":
        amount, src, dst = args
        i = lit(amount)
        add("si", (i,), claim, {"factor": _text(Fraction(src.factor) /
                                                 Fraction(dst.factor)),
                                "kind": "unit", "from": src.name,
                                "quantity": src.quantity})
    elif kind in ("gcd", "lcm"):
        vals = [Fraction(v) for v in args]
        if len(vals) < 2:
            return None
        acc = lit(vals[0])
        run = vals[0]
        from math import gcd
        for v in vals[1:]:
            j = lit(v)
            a, b = int(run), int(v)
            g = gcd(a, b)
            run = Fraction(g if kind == "gcd" else
                           (abs(a * b) // g if g else 0))
            acc = add(kind, (acc, j), run)
        if run != claim:
            steps[-1] = Step(steps[-1].index, kind, steps[-1].inputs, claim,
                             steps[-1].label, {}, "asked")
    elif kind == "prime":
        (x,) = args
        i = lit(x)
        add("prime", (i,), claim)
    return Chain(planned.text, tuple(steps), "typed")


def _text(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else \
        f"{v.numerator}/{v.denominator}"


def plan_check(planned, say: bool = False, session=None
               ) -> Optional[Dict[str, object]]:
    """The machine's verdict on an answered typed plan of :data:`KINDS` or
    :data:`INTENTS` (``None`` for another plan):
    :func:`planner_ladder.check_chain` in the reading mode, with ``refusal``
    set to :data:`REFUSAL` when not admitted.  A plan is admitted only when
    every step is read or computed, no step is carried, and the last step is
    computed."""
    from . import carried_read as cr
    from . import planner_ladder as pl
    chain = plan_chain(planned, session=session)
    if chain is None:
        return None
    files = cr.seed_files(chain, session) if session is not None else None
    c = pl.check_chain(chain, say=say, read=True, files=files)
    c["chain"] = chain
    c["last_computed"] = bool(c["computed"]) and \
        c["computed"][-1] == len(chain.steps)
    clean = bool(c["admitted"]) and c["last_computed"] and \
        not c.get("carried")
    c["admitted"] = clean
    c["refusal"] = "" if clean else REFUSAL
    return c


def search_chain(planned) -> Optional[object]:
    """The one-step certificate chain of the plan search's licence rule
    (Phase 393): the planner offers the search record (the verdict and the
    licensed outcomes' values) and the machine checks the rule over it.
    ``None`` for a fallthrough, a record with no candidate outcome, or a
    licensed value GLM-BAT cannot say."""
    from .carried_read import _sayable
    from .stepwise_script import Chain, Step
    verdict = getattr(planned, "verdict", "")
    if verdict not in ("answered", "ambiguous", "refused"):
        return None
    outcomes = tuple(planned.outcomes)
    if not outcomes:
        return None
    values = tuple(str(o.value) for o in outcomes if o.licensed)
    if any(not _sayable(v) for v in values):
        return None
    if verdict == "answered":
        if planned.chosen is None or not values:
            return None
        claim = str(planned.chosen.value)
        if not _sayable(claim):
            return None
    else:
        claim = verdict
    detail = {"kind": "search", "verdict": verdict,
              "candidates": len(outcomes), "licensed": values}
    step = Step(1, "certificate", (), claim, "plan search licence",
                detail, "asked")
    return Chain(planned.text, (step,), "typed")


def search_check(planned, say: bool = False
                 ) -> Optional[Dict[str, object]]:
    """The machine's verdict on the plan search's licence rule (Phase
    393): :func:`planner_ladder.check_chain` in the reading mode, as in
    :func:`plan_check`; ``None`` when there is no chain."""
    from . import planner_ladder as pl
    chain = search_chain(planned)
    if chain is None:
        return None
    c = pl.check_chain(chain, say=say, read=True)
    c["chain"] = chain
    c["last_computed"] = bool(c["computed"]) and \
        c["computed"][-1] == len(chain.steps)
    clean = bool(c["admitted"]) and c["last_computed"] and \
        not c.get("carried")
    c["admitted"] = clean
    c["refusal"] = "" if clean else REFUSAL
    return c


def typed_lie(chain):
    """The chain with its claim (the last step) altered."""
    from . import planner_ladder as pl
    last = chain.steps[-1]
    lie = pl.value_lie(last)
    if lie is None and isinstance(last.value, str):
        lie = last.value + "x"
    return None if lie is None else pl.lie_chain(chain, last.index, lie)


# ---------------------------------------------------------------------------
# the field answers
# ---------------------------------------------------------------------------

def field_lie(value: object) -> object:
    """A field value altered: a number raised by one, a truth value flipped,
    any other text with ``x`` appended (still a sayable value, never the
    register's)."""
    if isinstance(value, bool):
        return str(not value)
    if isinstance(value, int):
        return Fraction(value + 1)
    if isinstance(value, Fraction):
        return value + 1
    text = str(value)
    if text in ("True", "False"):
        return "False" if text == "True" else "True"
    return text + "x"


def field_chain(held) -> Optional[object]:
    """One register read: the chain of a field answer (``FieldValue``) whose
    value is a scalar a register line can carry, else ``None``."""
    from . import register_files as rf
    from .stepwise_script import Chain, Step
    v = held.value
    if isinstance(v, bool):
        v = str(v)
    elif isinstance(v, int):
        v = Fraction(v)
    if rf.entry_line(held.row, held.field, v) is None:
        return None
    step = Step(1, "lookup", (), v, f"{held.field} of {held.row}",
                {"table": held.table, "row": held.row, "field": held.field,
                 "question": f"field {held.field} of {held.row}"}, "asked")
    return Chain(f"field {held.field} of {held.row}", (step,), "field")


def field_check(held, files=None, value: object = None
                ) -> Optional[Dict[str, object]]:
    """The machine's read of a field answer: admitted when ``FIND`` finds it
    in the register file.  ``value`` replaces the answered value (a lie);
    ``files`` are the register files (built when ``None``)."""
    from . import planner_ladder as pl
    from . import register_files as rf
    chain = field_chain(held)
    if chain is None:
        return None
    if value is not None:
        chain = pl.lie_chain(chain, 1, value)
    if files is None:
        files = rf.register_files()["files"]
    path = rf.table_path(held.table)
    seed = {path: files[path]} if path in files else {}
    c = pl.check_chain(chain, say=False, read=True, files=seed)
    c["refusal"] = "" if c["admitted"] else REFUSAL
    return c
