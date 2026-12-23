"""``glm_universal.reasoning.carried_read`` -- the machine reads what it
carries (Phase 153): the reading mode of :func:`planner_ladder.check_chain`.

*Created 31 October 2026.*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from studies/CARRIED_READ_STUDY.md,
MASTER_PLAN.md (Phase 153), RequestProject/GLM/CarriedRead.lean and the
callers in reasoning/tool_machine.py.*

What changes in the reading mode
--------------------------------
Phase 151 carried every value that came from outside the machine.  Here:

* a ``lookup`` step's file is written only when
  ``FIND "@row.field=value;" < reg/<table>.txt`` succeeds (the register
  files of :mod:`register_files`); otherwise the run stops with exit code 2;
* a ``given``, ``measured`` or ``literal`` step's file only when
  ``@number=value;`` is a line of :data:`QUESTION_FILE`, the question's own
  numbers (:func:`question_numbers`) -- **membership**, so a lie that is
  another number of the same question is not seen (``find_iff_mem``);
* ``gcd``, ``lcm``, ``parity``, ``prime`` (up to :data:`PRIME_LIMIT`, by
  trial division in a loop), ``larger``, ``comparative``, a ``certificate``
  step (Phase 361: the offered linear or Bezout witness is checked and the
  answer text written from the checked numbers; Phase 362: the offered
  factorisation is checked by trial division and product; Phase 364: a
  declared slice of the substrate facts is computed from the Golay census
  and plain arithmetic; Phase 365: every codeword weight 0..24 is counted;
  Phase 367: ``corrects`` is computed from the least nonzero codeword weight
  and a weight-4 tie witness; Phase 368: ``always-right`` is computed from the
  rate and the census -- no flips at 0, a weight-4 tie between 0 and 1, and
  the weight-24 codeword at 1; Phase 369: ``outcome`` for 0..3 errors;
  Phase 370: ``probability`` at rates 0 and 1; Phase 371: ``outcome`` at
  weights 21..24; Phase 372: ``closure`` for AND and OR; Phase 373:
  ``outcome`` for the odd weights 5..19; Phase 374: ``confidence`` at rate
  1/2 for distances 0..3; Phase 375: ``unique-fraction``; Phase 376:
  ``descent``; Phase 377: ``outcome`` for the even weights 6..18; Phase
  378: ``confidence`` at rate 1/4 for distances 0..3; Phase 379:
  ``probability`` at rate 1/4 for right, wrong and refused; Phase 380:
  ``probability`` at rate 1/2 for right, wrong and refused; Phase 381:
  ``probability`` at rate 1/10 for right, wrong and refused; Phase 382:
  ``confidence`` at rate 1/10 for distances 0..3; Phase 383:
  ``probability`` at rate 1/100 for right, wrong and refused; Phase 384:
  ``confidence`` at rate 1/100 for distances 0..3; Phase 385:
  ``probability`` at rate 1/1000 for right, wrong and refused; Phase 386:
  ``confidence`` at rate 1/1000 for distances 0..3; Phase 387:
  ``probability`` at rate 1/10000 for right, wrong and refused; Phase 388:
  ``confidence`` at rate 1/10000 for distances 0..3; Phase 389:
  ``covering-radius`` (4) from the coset counts; Phase 390: ``outcome``
  at the even weights 4 and 20 (refused) from the weight-4 coset counts;
  Phase 391: ``closure`` for XOR (always) from the generator rows and the
  census; Phase 392: ``factorise`` inputs up to 10^12, with a prime factor
  above 10^9 checked by a Pratt certificate; Phase 393: the plan search's
  licence rule over the offered search record: every licensed reading agrees
  for an answered verdict, two licensed readings differ for an ambiguous
  verdict and no reading is licensed for a refused verdict; Phase 394:
  ``probability`` at rate 1/5; Phase 395: ``confidence`` at rate 1/5 for
  distances 0..3; Phase 396: ``probability`` at rate 1/3; Phase 397:
  ``confidence`` at rate 1/3; Phase 398: ``probability`` at rate 3/10;
  Phase 399: ``confidence`` at rate 3/10;   Phase 400: ``probability`` at
  rate 2/5; Phase 401: ``confidence`` at rate 2/5; Phase 402:
  ``probability`` at rate 3/5; Phase 403: ``confidence`` at rate 3/5;
  Phase 480: ``probability`` and ``confidence`` at rate 1/6) and
  the exact folds ``even``,
  ``odd``, ``max``, ``min`` are computed (:func:`compute`).

The found line goes to the output stream, which becomes the run's read log,
never to a file: column 3's reader does not read a line with two
redirections (``studies/CARRIED_READ_STUDY.md`` §0).

**Number words as junctions.**  The question is read as the planner reads it
(``semantic_plan.clean``: spelled-out integers as digits), and the words of
:data:`NUMBER_JUNCTIONS` are identified with their numbers -- the stepwise
grammar's own (*twice*, *double*, *half*, *halve*, *negate*) and a declared
list beyond them.  Widening it is adding a row.

Exactness
---------
Integers, :class:`fractions.Fraction` and strings only.

*Last altered 23 December 2026 (Phase 480: ``probability`` and
``confidence`` at bit-flip rate 1/6 for right, wrong, refused and distances
0..3 from the Golay census and the confidence coset counters;
studies/CARRIED_READ_STUDY.md §7.48).*

*Last altered 20 December 2026 (Phase 403: ``confidence`` at rate 3/5
for distances 0..3 from the confidence coset counters;
studies/CARRIED_READ_STUDY.md §7.47).*

*Last altered 20 December 2026 (Phase 402: ``probability`` at rate 3/5
for right, wrong and refused from the Golay census and the weight-4 coset
counters; studies/CARRIED_READ_STUDY.md §7.46).*

*Last altered 20 December 2026 (Phase 401: ``confidence`` at rate 2/5
for distances 0..3 from the confidence coset counters;
studies/CARRIED_READ_STUDY.md §7.45).*

*Last altered 20 December 2026 (Phase 400: ``probability`` at rate 2/5
for right, wrong and refused from the Golay census and the weight-4 coset
counters; studies/CARRIED_READ_STUDY.md §7.44).*

*Last altered 20 December 2026 (Phase 399: ``confidence`` at rate 3/10
for distances 0..3 from the confidence coset counters;
studies/CARRIED_READ_STUDY.md §7.43).*

*Last altered 20 December 2026 (Phase 398: ``probability`` at rate 3/10
for right, wrong and refused from the Golay census and the weight-4 coset
counters; studies/CARRIED_READ_STUDY.md §7.42).*

*Last altered 20 December 2026 (Phase 397: ``confidence`` at rate 1/3 for
distances 0..3 from the confidence coset counters;
studies/CARRIED_READ_STUDY.md §7.41).*

*Last altered 20 December 2026 (Phase 396: ``probability`` at rate 1/3 for
right, wrong and refused from the Golay census and the weight-4 coset
counters; studies/CARRIED_READ_STUDY.md §7.40).*

*Last altered 20 December 2026 (Phase 395: ``confidence`` at rate 1/5 for
distances 0..3 from the confidence coset counters;
studies/CARRIED_READ_STUDY.md §7.39).*

*Last altered 20 December 2026 (Phase 394: ``probability`` at rate 1/5 for
right, wrong and refused from the Golay census and the weight-4 coset
counters; studies/CARRIED_READ_STUDY.md §7.38).*

*Last altered 20 December 2026 (Phase 393: the plan search's licence rule
is checked from the offered search record (kind ``search``);
studies/CARRIED_READ_STUDY.md §7.37).*

*Last altered 20 December 2026 (Phase 392, review: the redundant
``SET /A XQ={q}`` line is removed from the Pratt chain check; the
``factorise`` bound rises to 10^12 and a prime factor above 10^9 is
checked by a Pratt certificate; studies/CARRIED_READ_STUDY.md §7.36).*

*Last altered 19 December 2026 (Phase 391: the ``closure`` substrate fact
for XOR (always) is computed from the generator rows and the Golay census;
studies/CARRIED_READ_STUDY.md §7.35).*

*Last altered 19 December 2026 (Phase 390: the ``outcome`` substrate fact
at the even weights 4 and 20 (refused) is computed from the Golay census
and the weight-4 coset counts; studies/CARRIED_READ_STUDY.md §7.34).*

*Last altered 19 December 2026 (Phase 389, review: the ``covering-radius``
substrate fact (4) is computed from the Golay census and the weight-4
coset counts only; the near-count request and check are removed because
YND4 and YF4W4 count the same six codewords; studies/CARRIED_READ_STUDY.md
§7.33).*

*Last altered 19 December 2026 (Phase 388: the ``confidence`` substrate
fact at bit-flip rate 1/10000 for distances 0..3 is computed from the Golay
census and the coset weight counts; studies/CARRIED_READ_STUDY.md
§7.32).*

*Last altered 19 December 2026 (Phase 387: the ``probability`` substrate
fact at bit-flip rate 1/10000 for the outcomes right, wrong and refused is
computed from the Golay census and the weight-4 coset counts;
studies/CARRIED_READ_STUDY.md §7.31).*

*Last altered 19 December 2026 (Phase 386: the ``confidence`` substrate
fact at bit-flip rate 1/1000 for distances 0..3 is computed from the Golay
census and the coset weight counts; studies/CARRIED_READ_STUDY.md
§7.30).*

*Last altered 19 December 2026 (Phase 385: the ``probability`` substrate
fact at bit-flip rate 1/1000 for the outcomes right, wrong and refused is
computed from the Golay census and the weight-4 coset counts;
studies/CARRIED_READ_STUDY.md §7.29).*

*Last altered 19 December 2026 (Phase 384: the ``confidence`` substrate
fact at bit-flip rate 1/100 for distances 0..3 is computed from the Golay
census and the coset weight counts; studies/CARRIED_READ_STUDY.md
§7.28).*

*Last altered 19 December 2026 (Phase 383: the ``probability`` substrate
fact at bit-flip rate 1/100 for the outcomes right, wrong and refused is
computed from the Golay census and the weight-4 coset counts;
studies/CARRIED_READ_STUDY.md §7.27).*

*Last altered 19 December 2026 (Phase 382: the ``confidence`` substrate
fact at bit-flip rate 1/10 for distances 0..3 is computed from the Golay
census and the coset weight counts; studies/CARRIED_READ_STUDY.md
§7.26).*

*Last altered 19 December 2026 (Phase 381: the ``probability`` substrate
fact at bit-flip rate 1/10 for the outcomes right, wrong and refused is
computed from the Golay census and the weight-4 coset counts;
studies/CARRIED_READ_STUDY.md §7.25).*

*Last altered 19 December 2026 (Phase 380: the ``probability`` substrate
fact at bit-flip rate 1/2 for the outcomes right, wrong and refused is
computed from the Golay census and the weight-4 coset counts;
studies/CARRIED_READ_STUDY.md §7.24).*

*Last altered 19 December 2026 (Phase 379: the ``probability`` substrate
fact at bit-flip rate 1/4 for the outcomes right, wrong and refused is
computed from the Golay census and the weight-4 coset counts;
studies/CARRIED_READ_STUDY.md §7.23).*

*Last altered 19 December 2026 (Phase 378: the ``confidence`` substrate
fact at bit-flip rate 1/4 for distances 0..3 is computed from the Golay
census and the coset weight counts; studies/CARRIED_READ_STUDY.md §7.22).*

*Last altered 19 December 2026 (Phase 377, review: the ``outcome``
substrate fact for the even weights 6..18 is computed from the Golay census
and the e2/e4 coset counts; the shared coset distance and the counters have
no dead or repeated line; studies/CARRIED_READ_STUDY.md §7.21).*

*Last altered 19 December 2026 (Phase 377: the ``outcome`` substrate fact
for the even weights 6..18 is computed from the Golay census and the e2/e4
coset counts; studies/CARRIED_READ_STUDY.md §7.21).*

*Last altered 19 December 2026 (Phase 376, review: the ``descent``
substrate fact is computed from the parity block ``B`` and the syndrome of
the weight-2 error on coordinates 0 and 1; the program uses the exact
flip-weight formula over the 12 parity columns and skips the unit columns;
studies/CARRIED_READ_STUDY.md §7.20).*

*Last altered 19 December 2026 (Phase 376: the ``descent`` substrate fact
is computed from the parity block ``B`` and the syndrome of the weight-2
error on coordinates 0 and 1; studies/CARRIED_READ_STUDY.md §7.20).*

*Last altered 19 December 2026 (Phase 375, review: the ``unique-fraction``
substrate fact is computed from the Golay census and the binomial counts;
the redundant positive-remainder program line is removed;
studies/CARRIED_READ_STUDY.md §7.19).*

*Last altered 19 December 2026 (Phase 375: the ``unique-fraction``
substrate fact is computed from the Golay census and the binomial counts;
studies/CARRIED_READ_STUDY.md §7.19).*

*Last altered 19 December 2026 (Phase 374, review: the ``confidence``
substrate fact is computed at rate 1/2 for distances 0..3 from the Golay
census; the redundant lower-bound program line is removed;
studies/CARRIED_READ_STUDY.md §7.18).*

*Last altered 19 December 2026 (Phase 374: the ``confidence`` substrate
fact is computed at rate 1/2 for distances 0..3 from the Golay census;
studies/CARRIED_READ_STUDY.md §7.18).*

*Last altered 19 December 2026 (Phase 373, review: the ``outcome``
substrate fact for the odd error weights 5..19 is computed from the weight
counts and the odd words in a radius-3 ball; the module summary now names
Phases 369 to 373; studies/CARRIED_READ_STUDY.md §7.17).*

*Last altered 19 December 2026 (Phase 373: the ``outcome`` substrate fact
is computed for the odd error weights 5..19 from the weight counts and the
odd words in a radius-3 ball; studies/CARRIED_READ_STUDY.md §7.17).*

*Last altered 19 December 2026 (Phase 372, review: the ``closure``
substrate fact for AND and OR is computed from generator rows 0 and 1 and
the Golay census; the module summary now names Phases 369 to 372;
studies/CARRIED_READ_STUDY.md §7.16).*

*Last altered 19 December 2026 (Phase 371, review: the ``outcome`` substrate
fact is computed for error weights 21..24 from the all-ones codeword and the
minimum weight, and the redundant complement-weight and radius lines are
removed from the generated program; studies/CARRIED_READ_STUDY.md §7.15).*

*Last altered 19 December 2026 (Phase 370, review: the ``probability``
substrate fact is computed at bit-flip rates 0 and 1 from the rate and the
weight-24 census, and the two rate checks are one check that accepts only 0
and 1; studies/CARRIED_READ_STUDY.md §7.14).*

*Last altered 19 December 2026 (Phase 369, review: the ``outcome`` substrate
fact is computed for error weights 0..3 from the minimum weight, and the
redundant lower-bound line is removed from the generated program;
studies/CARRIED_READ_STUDY.md §7.13).*

*Last altered 19 December 2026 (Phase 368, review: the ``always-right``
substrate fact is computed from the rate and the Golay census, and the
redundant rate-bound lines are removed from the generated program;
studies/CARRIED_READ_STUDY.md §7.12).*

*Last altered 19 December 2026 (Phase 367: the ``corrects`` substrate fact is
computed from the Golay census -- the least nonzero weight and the weight-4
tie witness; studies/CARRIED_READ_STUDY.md §7.11).*
"""

from __future__ import annotations

import re
from fractions import Fraction
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from . import register_files as rf

__all__ = [
    "QUESTION_FILE", "NUMBER_JUNCTIONS", "PRIME_LIMIT", "FACTOR_LIMIT",
    "question_numbers", "question_file", "seed_files", "read_lines",
    "compute", "needle",
]

#: The machine's copy of the question's numbers.
QUESTION_FILE: str = "q.txt"

#: Number words identified with numbers (the junction rule: two names are
#: one only where a declared junction identifies them).  The first five are
#: the stepwise grammar's own (``negate`` is ``0 - x``, so its number is 0).
NUMBER_JUNCTIONS: Tuple[Tuple[str, Fraction], ...] = (
    ("twice", Fraction(2)), ("double", Fraction(2)), ("half", Fraction(2)),
    ("halve", Fraction(2)), ("negate", Fraction(0)),
    ("triple", Fraction(3)), ("thrice", Fraction(3)),
    ("a dozen", Fraction(12)), ("a score", Fraction(20)),
    ("a quarter", Fraction(4)), ("a third", Fraction(3)),
    ("square", Fraction(2)), ("cube", Fraction(3)),
)

#: ``prime`` is computed up to here (trial division in a loop); above it the
#: step stays carried.  Phase 366 raised it from 10^8 to 10^9, where the
#: trial division still fits the 200,000-step stage budget.  A factorise
#: factor at most this is also checked by trial division (Phase 392).
PRIME_LIMIT: int = 10 ** 9

#: ``factorise`` is said up to here; above it the plan stays unsaid.  The
#: planner's factorise certificate splits every integer at most 10^12 (its
#: trial-division bound 10^6 is the square root), and a prime factor above
#: :data:`PRIME_LIMIT` is checked by a Pratt certificate (Phase 392).
FACTOR_LIMIT: int = 10 ** 12

_NUMBER = re.compile(r"(?<![\w.])-?\d+(?:/\d+)?(?:\.\d+)?")


def question_numbers(text: str) -> List[Fraction]:
    """The numbers of a question, as the planner reads it, in order and
    without repetition."""
    from ..runtime.semantic_plan import clean, parse_number
    out: List[Fraction] = []
    for part in str(text).split(" ; "):
        t = clean(part)
        for m in _NUMBER.finditer(t):
            v = parse_number(m.group(0))
            if v is not None and v not in out:
                out.append(v)
            if v is not None and v < 0 and -v not in out:
                out.append(-v)
        for word, v in NUMBER_JUNCTIONS:
            if re.search(r"\b" + re.escape(word) + r"\b", t) and v not in out:
                out.append(v)
    return out


def _text(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else \
        f"{v.numerator}/{v.denominator}"


def needle(v: Fraction) -> str:
    return f"@number={_text(Fraction(v))};"


def question_file(text: str) -> Tuple[str, ...]:
    """The lines of :data:`QUESTION_FILE`."""
    return tuple(needle(v) for v in question_numbers(text))


def seed_files(chain, session=None) -> Dict[str, Tuple[str, ...]]:
    """The seed files of a chain: the register files of the tables its
    lookups read, and the question's numbers."""
    files: Dict[str, Tuple[str, ...]] = {QUESTION_FILE:
                                         question_file(chain.question)}
    want = {rf.table_path(str(s.detail.get("table")))
            for s in chain.steps if s.op == "lookup"}
    want |= {rf.table_path(str(s.detail.get("table")))
             for s in chain.steps if s.op == "fold" and s.detail.get("table")}
    if want:
        allf = rf.register_files(session)["files"]
        for p in sorted(want):
            if p in allf:
                files[p] = allf[p]
    return files


def read_lines(b, s, seed: Mapping[str, Sequence[str]]) -> Optional[str]:
    """The read of a step whose value comes from outside the machine:
    ``"read:register"``, ``"read:question"``, or ``None`` when the step is
    not read (it is then computed or carried).  The lines stop the run with
    exit code 2 when the machine does not find the value."""
    v = s.value
    if s.op == "lookup":
        d = s.detail
        path = rf.table_path(str(d.get("table")))
        line = rf.entry_line(str(d.get("row")), str(d.get("field")), v)
        if line is None or path not in seed:
            return None
        b.lines.append(f"REM step {s.index}: read from the register")
        b.lines.append(f'FIND "{line}" < {path} || EXIT /B 2')
        return "read:register"
    if s.op in ("given", "measured", "literal"):
        if not isinstance(v, Fraction) or QUESTION_FILE not in seed:
            return None
        b.lines.append(f"REM step {s.index}: read from the question")
        b.lines.append(f'FIND "{needle(v)}" < {QUESTION_FILE} || EXIT /B 2')
        return "read:question"
    return None


# ---------------------------------------------------------------------------
# the steps the reading mode computes
# ---------------------------------------------------------------------------

def _int(b, t: str) -> None:
    b.lines.append(f"IF %{t}D% NEQ 1 EXIT /B 2")


def _euclid(b, a: str, c: str, out: str) -> None:
    """``out`` = gcd(|aN|, |cN|) by a loop."""
    top = b.label("GCD")
    b.lines += [f"SET /A EA={a}N", "IF %EA% LSS 0 SET /A EA=0-EA",
                f"SET /A EB={c}N", "IF %EB% LSS 0 SET /A EB=0-EB",
                f":{top}", f"IF %EB% EQU 0 GOTO {top}D",
                "SET /A ET=EA-(EA/EB)*EB", "SET /A EA=EB", "SET /A EB=ET",
                f"GOTO {top}", f":{top}D", f"SET /A {out}=EA"]


def _powmod_lines(b, base: int, exp, mod: int) -> None:
    """Lines setting ``MR`` to ``base**exp mod mod`` by repeated squaring,
    for the Pratt certificate check (Phase 392)."""
    top, even, done = b.label("MP"), b.label("MPS"), b.label("MPD")
    b.lines += [
        "SET /A MR=1",
        f"SET /A MB={base}-({base}/{mod})*{mod}",
        f"SET /A ME={exp}",
        f":{top}", f"IF %ME% EQU 0 GOTO {done}",
        "SET /A MT=ME-(ME/2)*2",
        f"IF %MT% EQU 0 GOTO {even}",
        "SET /A MT=MR*MB",
        f"SET /A MR=MT-(MT/{mod})*{mod}",
        f":{even}", "SET /A MT=MB*MB",
        f"SET /A MB=MT-(MT/{mod})*{mod}",
        "SET /A ME=ME/2", f"GOTO {top}", f":{done}"]


def _pratt_lines(b, p: int, chain) -> None:
    """Lines checking a Pratt certificate chain for the prime ``p``; the
    machine mirrors ``primality_certificate._check_entry`` (Phase 392)."""
    if not chain:
        b.lines.append("EXIT /B 2")
        return
    known: List[int] = []
    for entry in chain:
        ip, base, fs = int(entry[0]), int(entry[1]), entry[2]
        b.lines.append(f"IF {ip} LSS 2 EXIT /B 2")
        b.lines.append("SET /A XF=1")
        for q, ex in fs:
            q, ex = int(q), int(ex)
            loop, done = b.label("PQ"), b.label("PQD")
            b.lines += ["SET /A XJ=0", f":{loop}",
                        f"IF %XJ% GEQ {ex} GOTO {done}",
                        f"SET /A XF=XF*{q}", "SET /A XJ=XJ+1",
                        f"GOTO {loop}", f":{done}"]
        b.lines.append(f"IF %XF% NEQ {ip - 1} EXIT /B 2")
        for q, _ex in fs:
            q = int(q)
            b.lines.append("SET /A XOK=0")
            b.lines += [f"IF {q} EQU {prior} SET /A XOK=1"
                        for prior in known]
            b.lines.append("IF %XOK% EQU 0 EXIT /B 2")
        _powmod_lines(b, base, ip - 1, ip)
        b.lines.append("IF %MR% NEQ 1 EXIT /B 2")
        for q, _ex in fs:
            q = int(q)
            _powmod_lines(b, base, f"({ip}-1)/{q}", ip)
            b.lines.append("IF %MR% EQU 1 EXIT /B 2")
        known.append(ip)
    b.lines.append(f"IF {known[-1]} NEQ {p} EXIT /B 2")


def _sayable(text: str) -> bool:
    return bool(text.strip()) and text == text.strip() and \
        not (set(text) & set('<>|&%"^'))


def _literal(x):
    import ast
    if isinstance(x, str):
        try:
            return ast.literal_eval(x)
        except (ValueError, SyntaxError):
            return x
    return x


def _certificate(b, s, steps, pairs: Mapping[int, str]) -> str:
    """Lines checking a certificate witness and writing the answer text from
    the checked numbers (Phase 361).  The machine does not search for the
    witness; a wrong witness stops the run with exit 2."""
    from .tool_machine import Unsaid
    k = s.index
    d = s.detail
    kind = str(d.get("kind", ""))
    ins = tuple(int(j) for j in s.inputs)

    def pair(j: int) -> str:
        if j not in pairs:
            raise Unsaid("an input the machine does not hold as a number")
        return pairs[j]

    if kind == "factorise":
        pn = pair(ins[0])
        _int(b, pn)
        b.lines.append(f"IF %{pn}N% LSS 1 EXIT /B 2")
        factors = tuple((int(str(p)), int(str(e)))
                        for p, e in d.get("factors") or ())
        proofs = dict(d.get("proofs") or ())
        b.lines.append("SET /A XPROD=1")
        prev = None
        for p, e in factors:
            if prev is not None:
                b.lines.append(f"IF {p} LEQ {prev} EXIT /B 2")
            b.lines += [f"IF {e} LSS 1 EXIT /B 2", f"IF {p} LSS 2 EXIT /B 2"]
            loop, done = b.label("FACM"), b.label("FACMD")
            b.lines += ["SET /A XJ=0", f":{loop}",
                        f"IF %XJ% GEQ {e} GOTO {done}",
                        f"SET /A XPROD=XPROD*({p})",
                        "SET /A XJ=XJ+1", f"GOTO {loop}", f":{done}"]
            if p <= PRIME_LIMIT:
                top, prime = b.label("FACP"), b.label("FACPD")
                b.lines += ["SET /A XD=2", f":{top}", "SET /A XQ=XD*XD",
                            f"IF %XQ% GTR {p} GOTO {prime}",
                            f"SET /A XR={p}-({p}/XD)*XD",
                            "IF %XR% EQU 0 EXIT /B 2",
                            "SET /A XD=XD+1",
                            f"GOTO {top}", f":{prime}"]
            else:
                _pratt_lines(b, p, proofs.get(p))
            prev = p
        b.lines.append(f"IF %XPROD% NEQ %{pn}N% EXIT /B 2")
        text = ",".join(f"{p}^{e}" for p, e in factors) or "1"
        b.lines.append(f"SET S{k}={text}")
        return "verdict"

    if kind == "search":
        verdict = str(d.get("verdict", ""))
        vals = tuple(str(v) for v in d.get("licensed") or ())
        if verdict == "answered":
            b.lines.append(f"IF {len(vals)} LSS 1 EXIT /B 2")
            b.lines.append(f"SET S{k}={vals[0]}")
            for v in vals[1:]:
                b.lines.append(f'IF NOT "%S{k}%"=="{v}" EXIT /B 2')
            return "verdict"
        if verdict == "ambiguous":
            b.lines.append(f"IF {len(vals)} LSS 2 EXIT /B 2")
            b.lines.append("SET /A XD=0")
            for i in range(len(vals)):
                for j in range(i + 1, len(vals)):
                    b.lines.append(f'IF NOT "{vals[i]}"=="{vals[j]}" '
                                   "SET /A XD=1")
            b.lines += ["IF %XD% NEQ 1 EXIT /B 2", f"SET S{k}=ambiguous"]
            return "verdict"
        if verdict == "refused":
            b.lines += [f"IF {len(vals)} NEQ 0 EXIT /B 2",
                        f"SET S{k}=refused"]
            return "verdict"
        b.lines += ["EXIT /B 2"]
        return "verdict"

    if kind == "bezout":
        pa, pb = pair(ins[0]), pair(ins[1])
        _int(b, pa)
        _int(b, pb)
        g, x, y = (int(str(d[key])) for key in ("g", "x", "y"))
        b.lines += [f"SET /A XC={pa}N*({x})+{pb}N*({y})",
                    f"SET /A XG={g}",
                    "IF %XC% NEQ %XG% EXIT /B 2",
                    "IF %XG% LSS 0 EXIT /B 2"]
        gone = b.label("BEZG")
        b.lines += [f"IF %XG% NEQ 0 GOTO {gone}",
                    f"IF %{pa}N% NEQ 0 EXIT /B 2",
                    f"IF %{pb}N% NEQ 0 EXIT /B 2",
                    f"GOTO {gone}D", f":{gone}"]
        for p in (pa, pb):
            b.lines += [f"SET /A XC={p}N-({p}N/{g})*{g}",
                        "IF %XC% NEQ 0 EXIT /B 2"]
        b.lines += [f":{gone}D", f"SET S{k}={g}={x},{y}"]
        return "verdict"

    if kind in ("family", "none", "everything"):
        pa, pb, pc = pair(ins[0]), pair(ins[1]), pair(ins[2])
        _int(b, pa)
        _int(b, pb)
        _int(b, pc)
        if kind == "everything":
            b.lines += [f"IF %{pa}N% NEQ 0 EXIT /B 2",
                        f"IF %{pb}N% NEQ 0 EXIT /B 2",
                        f"IF %{pc}N% NEQ 0 EXIT /B 2",
                        f"SET S{k}=everything"]
            return "verdict"
        _euclid(b, pa, pb, "EG")
        if kind == "none":
            l0, ld = b.label("LINZ"), b.label("LINND")
            b.lines += [f"IF %EG% NEQ 0 GOTO {l0}",
                        f"IF %{pc}N% EQU 0 EXIT /B 2",
                        f"GOTO {ld}", f":{l0}",
                        f"SET /A XC={pc}N-({pc}N/EG)*EG",
                        "IF %XC% EQU 0 EXIT /B 2",
                        f":{ld}", f"SET S{k}=none"]
            return "verdict"
        x0, y0, sx, sy = (int(str(d[key])) for key in
                          ("x0", "y0", "sx", "sy"))
        b.lines += [f"SET /A XC={pa}N*({x0})+{pb}N*({y0})",
                    f"IF %XC% NEQ %{pc}N% EXIT /B 2",
                    f"SET /A XC={pa}N*({sx})+{pb}N*({sy})",
                    "IF %XC% NEQ 0 EXIT /B 2",
                    "IF %EG% LSS 1 EXIT /B 2"]
        for p in (pa, pb):
            b.lines += [f"SET /A XC={p}N-({p}N/EG)*EG",
                        "IF %XC% NEQ 0 EXIT /B 2"]
        b.lines += [f"SET /A XB={pb}N/EG", f"SET /A XA={pa}N/EG",
                    "SET /A XNB=0-XB", "SET /A XNA=0-XA",
                    f"SET /A XF={sx}", f"SET /A XS={sy}",
                    "SET /A XK=0",
                    "IF %XF% EQU %XB% IF %XS% EQU %XNA% SET /A XK=1",
                    "IF %XF% EQU %XNB% IF %XS% EQU %XA% SET /A XK=1",
                    "IF %XK% NEQ 1 EXIT /B 2",
                    f"SET S{k}=x={x0}+{sx}k,y={y0}+{sy}k"]
        return "verdict"

    if kind == "substrate":
        from . import tool_machine as tm
        fact = str(d.get("fact", ""))
        args = tuple(d.get("args") or ())
        if fact == "codewords":
            b.lines += [
                "REM the Golay code's codewords: the machine walks the "
                "generator rows and counts them",
                tm.census_lines_for(b),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                f"SET S{k}=%YNALL%"]
            return "verdict"
        if fact == "rate":
            top, done = b.label("RATEP"), b.label("RATED")
            gtop, gdone = b.label("RATEG"), b.label("RATEGD")
            b.lines += [
                "REM the information rate: twelve information bits of "
                "twenty-four, from the codeword count",
                tm.census_lines_for(b),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "SET /A XN=YNALL", "SET /A XK=0",
                f":{top}", f"IF %XN% LEQ 1 GOTO {done}",
                "SET /A XQ=XN-(XN/2)*2", "IF %XQ% NEQ 0 EXIT /B 2",
                "SET /A XN=XN/2", "SET /A XK=XK+1", f"GOTO {top}",
                f":{done}", "IF %XK% NEQ 12 EXIT /B 2",
                "SET /A XN=XK", "SET /A XD=24",
                "SET /A XA=XN", "SET /A XB=XD",
                f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                "SET /A XT=XA-(XA/XB)*XB", "SET /A XA=XB",
                "SET /A XB=XT", f"GOTO {gtop}", f":{gdone}",
                "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                f"SET S{k}=%XN%/%XD%"]
            return "verdict"
        if fact == "weight-count":
            if len(args) != 1:
                raise Unsaid("a substrate weight without one argument")
            try:
                weight = int(str(args[0]))
            except ValueError:
                raise Unsaid("a substrate weight that is not a number") from None
            if weight == 0:
                b.lines += [
                    "REM a codeword of weight 0 is the all-zero word: the "
                    "only one, and it is in the code",
                    f"SET S{k}=1"]
                return "verdict"
            if weight < 0 or weight > 24:
                raise Unsaid("a substrate weight outside 0..24")
            known = {8: ("YN8", 759), 12: ("YN12", 2576),
                     16: ("YN16", 759)}
            if weight in known:
                var, count = known[weight]
                twelve, sixteen = weight == 12, weight == 16
                checks = ["IF %YNALL% NEQ 4096 EXIT /B 2",
                          "IF %YN8% NEQ 759 EXIT /B 2"]
                if weight != 8:
                    checks.append(f"IF %{var}% NEQ {count} EXIT /B 2")
                b.lines += [
                    "REM the Golay words of the declared weight, counted "
                    "over the generator rows",
                    tm.census_lines_for(b, twelve=twelve,
                                        sixteen=sixteen)] + \
                    checks + [f"SET S{k}=%{var}%"]
                return "verdict"
            b.lines += [
                f"REM the Golay words of weight {weight}, counted over the "
                "generator rows",
                tm.census_lines_for(b, weight=weight),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                f"SET S{k}=%YNW{weight}%"]
            return "verdict"
        if fact == "min-distance":
            b.lines += [
                "REM the minimum nonzero codeword weight, tracked while "
                "the codewords are counted",
                tm.census_lines_for(b, minimum=True),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNMIN% NEQ 8 EXIT /B 2",
                f"SET S{k}=%YNMIN%"]
            return "verdict"
        if fact == "covering-radius":
            weights = tm.refusal_weights()
            b.lines += [
                "REM the covering radius: the heaviest coset leader is 4, "
                "from the weight-4 coset counts",
                tm.census_lines_for(b, minimum=True, refuse=True),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNMIN% NEQ 8 EXIT /B 2",
                "IF %YF4W4% NEQ 6 EXIT /B 2",
                "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                "IF %XS% NEQ %YNALL% EXIT /B 2",
                "SET /A XW=1", "SET /A XI=0"]
            ptop, pdone = b.label("CRP"), b.label("CRPD")
            b.lines += [
                f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                "SET /A XW=XW*2", "SET /A XI=XI+1", f"GOTO {ptop}",
                f":{pdone}",
                "SET /A XC=XW/YNALL",
                "SET /A XT=XC*YNALL",
                "IF %XT% NEQ %XW% EXIT /B 2",
                "SET /A XR=0", "SET /A XT=1", "SET /A XI=0"]
            ctop, cdone = b.label("CRC"), b.label("CRCD")
            b.lines += [
                f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                "SET /A XR=XR+XT",
                "SET /A XT=XT*(24-XI)/(XI+1)",
                "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                "SET /A XOF=XT",
                "SET /A XF=XT/YF4W4",
                "SET /A XT=XF*YF4W4",
                "IF %XT% NEQ %XOF% EXIT /B 2",
                "SET /A XT=XR+XF",
                "IF %XT% NEQ %XC% EXIT /B 2",
                f"SET S{k}=4"]
            return "verdict"
        if fact == "perfect":
            if len(args) != 1:
                raise Unsaid("a perfect-code check without one length")
            try:
                length = int(str(args[0]))
            except ValueError:
                raise Unsaid("a perfect-code length that is not a number") from None
            if length not in (23, 24):
                raise Unsaid("a perfect-code length outside 23 and 24")
            itop, idone = b.label("PERMI"), b.label("PERMID")
            jtop, jdone = b.label("PERMJ"), b.label("PERMJD")
            ptop, pdone = b.label("PERMP"), b.label("PERMPD")
            b.lines += [
                "REM perfect code check: codeword count times the radius-3 "
                "ball equals 2^length",
                tm.census_lines_for(b),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                f"SET /A XN={length}", "SET /A XB=1", "SET /A XI=1",
                f":{itop}", f"IF %XI% GTR 3 GOTO {idone}",
                "SET /A XT=1", "SET /A XJ=0",
                f":{jtop}", f"IF %XJ% GEQ %XI% GOTO {jdone}",
                "SET /A XT=XT*(XN-XJ)/(XJ+1)",
                "SET /A XJ=XJ+1", f"GOTO {jtop}", f":{jdone}",
                "SET /A XB=XB+XT", "SET /A XI=XI+1", f"GOTO {itop}",
                f":{idone}",
                "SET /A XL=YNALL*XB", "SET /A XR=1", "SET /A XI=0",
                f":{ptop}", f"IF %XI% GEQ %XN% GOTO {pdone}",
                "SET /A XR=XR*2", "SET /A XI=XI+1", f"GOTO {ptop}",
                f":{pdone}",
                f"SET S{k}=False",
                f"IF %XL% EQU %XR% SET S{k}=True"]
            return "verdict"
        if fact == "kissing":
            b.lines += [
                "REM the minimal Leech vectors: two sign patterns on each "
                "octad, four on each coordinate pair, and the odd shape on "
                "each codeword",
                tm.census_lines_for(b),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YN8% NEQ 759 EXIT /B 2",
                "SET /A XK=128*YN8+4*(24*23/2)+24*YNALL",
                f"SET S{k}=%XK%"]
            return "verdict"
        if fact == "corrects":
            b.lines += [
                "REM the errors always corrected: minimum weight 8 gives "
                "radius 3, and the weight-4 word 15 ties six ways",
                tm.census_lines_for(b, minimum=True, near4=True),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNMIN% NEQ 8 EXIT /B 2",
                "IF %YND4% NEQ 6 EXIT /B 2",
                "SET /A XT=(YNMIN-1)/2",
                f"SET S{k}=%XT%"]
            return "verdict"
        if fact == "outcome":
            if len(args) != 1:
                raise Unsaid("an outcome without one error weight")
            try:
                weight = int(str(args[0]))
            except ValueError:
                raise Unsaid("an outcome weight that is not a number") from None
            if 0 <= weight <= 3:
                b.lines += [
                    "REM the outcome on every error of at most three flips: "
                    "minimum weight 8 gives radius 3",
                    tm.census_lines_for(b, minimum=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={weight}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    f"SET S{k}=right"]
                return "verdict"
            if weight in (4, 20):
                weights = tm.refusal_weights()
                b.lines += [
                    "REM weight 4 or 20 errors lie in a weight-4 coset: six "
                    "weight-4 words, so complete decoding refuses the "
                    "six-way tie",
                    tm.census_lines_for(b, minimum=True, refuse=True,
                                        weight=24 if weight == 20 else None),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2"]
                if weight == 20:
                    b.lines += [
                        "IF %YNW24% NEQ 1 EXIT /B 2",
                        f"SET /A XK=24-{weight}",
                        "IF %XK% NEQ 4 EXIT /B 2"]
                b.lines += [
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XW=1", "SET /A XI=0"]
                ltop, ldone = b.label("OUP"), b.label("OUPD")
                b.lines += [
                    f":{ltop}", f"IF %XI% GEQ 24 GOTO {ldone}",
                    "SET /A XW=XW*2", "SET /A XI=XI+1", f"GOTO {ltop}",
                    f":{ldone}",
                    "SET /A XC=XW/YNALL",
                    "SET /A XT=XC*YNALL",
                    "IF %XT% NEQ %XW% EXIT /B 2",
                    "SET /A XR=0", "SET /A XT=1", "SET /A XI=0"]
                btop, bdone = b.label("OUC"), b.label("OUCD")
                b.lines += [
                    f":{btop}", f"IF %XI% GTR 3 GOTO {bdone}",
                    "SET /A XR=XR+XT",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XI=XI+1", f"GOTO {btop}", f":{bdone}",
                    "SET /A XOF=XT",
                    "SET /A XF=XT/6",
                    "SET /A XT=XF*6",
                    "IF %XT% NEQ %XOF% EXIT /B 2",
                    "SET /A XT=XF+XR",
                    "IF %XT% NEQ %XC% EXIT /B 2",
                    f"SET S{k}=refused"]
                return "verdict"
            if 21 <= weight <= 24:
                b.lines += [
                    "REM weight 21..24 errors are the all-ones codeword "
                    "plus at most three flips: decoding returns the "
                    "flipped codeword",
                    tm.census_lines_for(b, minimum=True, weight=24),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "IF %YNW24% NEQ 1 EXIT /B 2",
                    f"SET S{k}=wrong"]
                return "verdict"
            if 5 <= weight <= 19 and weight % 2 == 1:
                itop, idone = b.label("ODDI"), b.label("ODDID")
                jtop, jdone = b.label("ODDJ"), b.label("ODDJD")
                ptop, pdone = b.label("ODDP"), b.label("ODDPD")
                b.lines += [
                    "REM odd errors: the 4096 even codewords have disjoint "
                    "radius-3 balls holding 2^23 odd words",
                    tm.census_lines_for(b, minimum=True, twelve=True,
                                        sixteen=True, weight=24),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "IF %YN8% NEQ 759 EXIT /B 2",
                    "IF %YN12% NEQ 2576 EXIT /B 2",
                    "IF %YN16% NEQ 759 EXIT /B 2",
                    "IF %YNW24% NEQ 1 EXIT /B 2",
                    "SET /A XC=1+YN8+YN12+YN16+YNW24",
                    "IF %XC% NEQ %YNALL% EXIT /B 2",
                    "SET /A XN=24", "SET /A XO=0", "SET /A XI=1",
                    f":{itop}", f"IF %XI% GTR 3 GOTO {idone}",
                    "SET /A XT=1", "SET /A XJ=0",
                    f":{jtop}", f"IF %XJ% GEQ %XI% GOTO {jdone}",
                    "SET /A XT=XT*(XN-XJ)/(XJ+1)",
                    "SET /A XJ=XJ+1", f"GOTO {jtop}", f":{jdone}",
                    "SET /A XQ=XI-(XI/2)*2",
                    "IF %XQ% EQU 1 SET /A XO=XO+XT",
                    "SET /A XI=XI+1", f"GOTO {itop}", f":{idone}",
                    "SET /A XL=YNALL*XO", "SET /A XR=1",
                    "SET /A XD=XN-1", "SET /A XI=0",
                    f":{ptop}", f"IF %XI% GEQ %XD% GOTO {pdone}",
                    "SET /A XR=XR*2", "SET /A XI=XI+1", f"GOTO {ptop}",
                    f":{pdone}", "IF %XL% NEQ %XR% EXIT /B 2",
                    f"SET S{k}=wrong"]
                return "verdict"
            if 6 <= weight <= 18 and weight % 2 == 0:
                b.lines += [
                    "REM even errors at weights 6..18: the weight-2 coset "
                    "gives a miscorrected word and the weight-4 coset gives "
                    "a six-way tie",
                    tm.census_lines_for(b, minimum=True, near4=True,
                                        outcome=weight),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "IF %YND4% NEQ 6 EXIT /B 2",
                    f"IF %YOM{weight}% LSS 1 EXIT /B 2",
                    f"IF %YOT{weight}% LSS 1 EXIT /B 2",
                    f"SET S{k}=mixed"]
                return "verdict"
            raise Unsaid("an outcome weight outside 0..24")
        if fact == "closure":
            if len(args) != 1 or str(args[0]) not in ("and", "or", "xor"):
                raise Unsaid("a closure fact the machine does not compute")
            op = str(args[0])
            from ..substrate.mog import GolayCode
            row0, row1 = GolayCode.B[0], GolayCode.B[1]
            if op == "xor":
                bits = [j for j in range(12) if row0[j] != row1[j]]
                b.lines += [
                    "REM the XOR of generator rows 0 and 1: two identity "
                    "bits and the parity bits where the rows differ",
                    "SET /A XA=2"] + [
                    "SET /A XA=XA+1" for _ in bits] + [
                    tm.census_lines_for(b, minimum=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "IF %XA% NEQ 8 EXIT /B 2",
                    "SET /A XB=1", "SET /A XI=0"]
                itop, idone = b.label("XORP"), b.label("XORPD")
                b.lines += [
                    f":{itop}", f"IF %XI% GEQ 12 GOTO {idone}",
                    "SET /A XB=XB*2", "SET /A XI=XI+1", f"GOTO {itop}",
                    f":{idone}",
                    "IF %XB% NEQ %YNALL% EXIT /B 2",
                    f"SET S{k}=always"]
                return "verdict"
            if op == "and":
                bits = [j for j in range(12) if row0[j] and row1[j]]
                b.lines += [
                    "REM the AND of generator rows 0 and 1: only the parity "
                    "bits both rows have",
                    "SET /A XA=0"] + [
                    "SET /A XA=XA+1" for _ in bits] + [
                    tm.census_lines_for(b, minimum=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "IF %XA% GEQ %YNMIN% EXIT /B 2",
                    f"SET S{k}=not always"]
                return "verdict"
            bits = [j for j in range(12) if row0[j] or row1[j]]
            weight = 2 + len(bits)
            b.lines += [
                "REM the OR of generator rows 0 and 1: the two identity "
                "bits and the parity bits either row has",
                "SET /A XA=2"] + [
                "SET /A XA=XA+1" for _ in bits] + [
                tm.census_lines_for(b, weight=weight),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                f"IF %XA% NEQ {weight} EXIT /B 2",
                f"IF %YNW{weight}% NEQ 0 EXIT /B 2",
                f"SET S{k}=not always"]
            return "verdict"
        if fact == "probability":
            if len(args) != 3:
                raise Unsaid("a probability without an outcome and a rate")
            which = str(args[0])
            if which not in ("right", "wrong", "refused"):
                raise Unsaid("a probability outcome the machine does not know")
            try:
                num, den = int(str(args[1])), int(str(args[2]))
            except ValueError:
                raise Unsaid("a probability rate that is not a pair of "
                             "numbers") from None
            if den <= 0 or (num not in (0, den) and 4 * num != den
                            and 6 * num != den
                            and 3 * num != den and 10 * num != 3 * den
                            and 5 * num != 2 * den
                            and 5 * num != 3 * den
                            and 5 * num != den and 2 * num != den
                            and 10 * num != den and 100 * num != den
                            and 1000 * num != den and 10000 * num != den):
                raise Unsaid("a probability rate the machine does not "
                             "compute")
            if num == 0:
                b.lines += [
                    "REM no bit flips: the error is the zero word and "
                    "decoding is right",
                    f"SET S{k}={'1' if which == 'right' else '0'}"]
                return "verdict"
            if 2 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/2 every error word weighs 1/2^24: right "
                    "is the words of weight at most 3, refused is the "
                    "weight-4 cosets",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XD=1", "SET /A XI=0"]
                ptop, pdone = b.label("PHP"), b.label("PHPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XD=XD*2",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XT=1", "SET /A XI=0"]
                ctop, cdone = b.label("PHC"), b.label("PHCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XR=XR+XT",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XR",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=XC*YNALL"]
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XD-XR-XF")
                gtop, gdone = b.label("PHG"), b.label("PHGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 10 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/10 the common denominator is 10^24 and a "
                    "word of weight w weighs 9^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PDP"), b.label("PDPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*10", "SET /A XP=XP*9",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PDC"), b.label("PDCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/9",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*9")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PDG"), b.label("PDGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 100 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/100 the common denominator is 100^24 and "
                    "a word of weight w weighs 99^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PCP"), b.label("PCPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*100", "SET /A XP=XP*99",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PCC"), b.label("PCCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/99",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*99")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PCG"), b.label("PCGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 1000 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/1000 the common denominator is 1000^24 and "
                    "a word of weight w weighs 999^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PMP"), b.label("PMPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*1000", "SET /A XP=XP*999",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PMC"), b.label("PMCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/999",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*999")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PMG"), b.label("PMGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 10000 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/10000 the common denominator is 10000^24 "
                    "and a word of weight w weighs 9999^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PNP"), b.label("PNPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*10000", "SET /A XP=XP*9999",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PNC"), b.label("PNCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/9999",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*9999")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PNG"), b.label("PNGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 5 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/5 the common denominator is 5^24 and a "
                    "word of weight w weighs 4^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PQP"), b.label("PQPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*5", "SET /A XP=XP*4",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PQC"), b.label("PQCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/4",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*4")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PQG"), b.label("PQGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 5 * num == 2 * den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 2/5 the common denominator is 5^24 and a "
                    "word of weight w weighs 2^w 3^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PUP"), b.label("PUPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*5", "SET /A XP=XP*3",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PUC"), b.label("PUCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/3*2",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1", "SET /A XI=0"]
                qtop, qdone = b.label("PUQ"), b.label("PUQD")
                b.lines += [
                    f":{qtop}", f"IF %XI% GEQ 24 GOTO {qdone}",
                    "SET /A XP=XP*2",
                    "SET /A XI=XI+1", f"GOTO {qtop}", f":{qdone}"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP/2*3")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PUG"), b.label("PUGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 5 * num == 3 * den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 3/5 the common denominator is 5^24 and a "
                    "word of weight w weighs 3^w 2^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PVP"), b.label("PVPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*5", "SET /A XP=XP*2",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PVC"), b.label("PVCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/2*3",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1", "SET /A XI=0"]
                qtop, qdone = b.label("PVQ"), b.label("PVQD")
                b.lines += [
                    f":{qtop}", f"IF %XI% GEQ 24 GOTO {qdone}",
                    "SET /A XP=XP*3",
                    "SET /A XI=XI+1", f"GOTO {qtop}", f":{qdone}"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP/3*2")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PVG"), b.label("PVGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 10 * num == 3 * den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 3/10 the common denominator is 10^24 and "
                    "a word of weight w weighs 3^w 7^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PTP"), b.label("PTPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*10", "SET /A XP=XP*7",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PTC"), b.label("PTCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/7*3",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1", "SET /A XI=0"]
                qtop, qdone = b.label("PTQ"), b.label("PTQD")
                b.lines += [
                    f":{qtop}", f"IF %XI% GEQ 24 GOTO {qdone}",
                    "SET /A XP=XP*3",
                    "SET /A XI=XI+1", f"GOTO {qtop}", f":{qdone}"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP/3*7")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PTG"), b.label("PTGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 3 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/3 the common denominator is 3^24 and a "
                    "word of weight w weighs 2^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PSP"), b.label("PSPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*3", "SET /A XP=XP*2",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PSC"), b.label("PSCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/2",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*2")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PSG"), b.label("PSGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 6 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/6 the common denominator is 6^24 and a "
                    "word of weight w weighs 5^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PVP"), b.label("PVPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*6", "SET /A XP=XP*5",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PVC"), b.label("PVCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/5",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*5")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PVG"), b.label("PVGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 4 * num == den:
                weights = tm.refusal_weights()
                b.lines += [
                    "REM at rate 1/4 the common denominator is 4^24 and a "
                    "word of weight w weighs 3^(24-w)",
                    tm.census_lines_for(b, minimum=True, refuse=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    "SET /A XW=1", "SET /A XP=1", "SET /A XI=0"]
                ptop, pdone = b.label("PRP"), b.label("PRPD")
                b.lines += [
                    f":{ptop}", f"IF %XI% GEQ 24 GOTO {pdone}",
                    "SET /A XW=XW*4", "SET /A XP=XP*3",
                    "SET /A XI=XI+1", f"GOTO {ptop}", f":{pdone}",
                    "SET /A XR=0", "SET /A XU=0", "SET /A XT=1",
                    "SET /A XI=0"]
                ctop, cdone = b.label("PRC"), b.label("PRCD")
                b.lines += [
                    f":{ctop}", f"IF %XI% GTR 3 GOTO {cdone}",
                    "SET /A XU=XU+XT",
                    "SET /A XR=XR+XT*XP",
                    "SET /A XT=XT*(24-XI)/(XI+1)",
                    "SET /A XP=XP/3",
                    "SET /A XI=XI+1", f"GOTO {ctop}", f":{cdone}",
                    "SET /A XC=XT/6",
                    "SET /A XT=YNALL-XU",
                    "IF %XC% NEQ %XT% EXIT /B 2",
                    "IF %YF4W4% NEQ 6 EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YF4W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XF=0", "SET /A XP=1"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XF=XF+YF4W{w}*XP")
                    if w:
                        b.lines.append("SET /A XP=XP*3")
                b.lines.append("SET /A XF=XF*XC")
                if which == "right":
                    b.lines.append("SET /A XN=XR")
                elif which == "refused":
                    b.lines.append("SET /A XN=XF")
                else:
                    b.lines.append("SET /A XN=XW-XR-XF")
                gtop, gdone = b.label("PRG"), b.label("PRGD")
                b.lines += [
                    "SET /A XD=XW", "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            b.lines += [
                "REM at rate 1 every bit flips: the all-ones error is a "
                "codeword, so decoding is wrong",
                tm.census_lines_for(b, weight=24),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNW24% NEQ 1 EXIT /B 2",
                f"SET S{k}={'1' if which == 'wrong' else '0'}"]
            return "verdict"
        if fact == "confidence":
            if len(args) != 3:
                raise Unsaid("a confidence fact without one distance and "
                             "a rate")
            try:
                dist, num, den = (int(str(a)) for a in args)
            except ValueError:
                raise Unsaid("a confidence argument that is not a "
                             "number") from None
            if den <= 0 or (2 * num != den and 3 * num != den
                            and 6 * num != den
                            and 10 * num != 3 * den
                            and 4 * num != den and 5 * num != 2 * den
                            and 5 * num != 3 * den
                            and 5 * num != den
                            and 10 * num != den and 100 * num != den
                            and 1000 * num != den and 10000 * num != den):
                raise Unsaid("a confidence rate the machine does not "
                             "compute")
            if not 0 <= dist <= 3:
                raise Unsaid("a confidence distance the machine does not "
                             "compute")
            if 2 * num == den:
                b.lines += [
                    "REM at rate 1/2 every codeword is equally likely, so "
                    "one of the 4096 codewords is right with probability "
                    "1/4096",
                    tm.census_lines_for(b, minimum=True),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    f"SET S{k}=1/%YNALL%"]
                return "verdict"
            if 10 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/10 the posterior is 9^(24-d) over the "
                    "coset weight sum of 9^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*9")
                gtop, gdone = b.label("CTG"), b.label("CTGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 100 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/100 the posterior is 99^(24-d) over the "
                    "coset weight sum of 99^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*99")
                gtop, gdone = b.label("CHG"), b.label("CHGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 1000 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/1000 the posterior is 999^(24-d) over the "
                    "coset weight sum of 999^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*999")
                gtop, gdone = b.label("CMG"), b.label("CMGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 10000 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/10000 the posterior is 9999^(24-d) over "
                    "the coset weight sum of 9999^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*9999")
                gtop, gdone = b.label("CNG"), b.label("CNGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {gtop}", f":{gdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 5 * num == 2 * den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 2/5 the posterior is 2^d 3^(24-d) over the "
                    "coset weight sum of 2^w 3^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0",
                    "SET /A XI=0"]
                itop, idone = b.label("CUP"), b.label("CUPD")
                b.lines += [
                    f":{itop}", f"IF %XI% GEQ 24 GOTO {idone}",
                    "SET /A XP=XP*2",
                    "SET /A XI=XI+1", f"GOTO {itop}", f":{idone}"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP/2*3")
                cutop, cudone = b.label("CUG"), b.label("CUGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{cutop}", f"IF %XB% EQU 0 GOTO {cudone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {cutop}", f":{cudone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 5 * num == 3 * den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 3/5 the posterior is 3^d 2^(24-d) over the "
                    "coset weight sum of 3^w 2^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0",
                    "SET /A XI=0"]
                itop, idone = b.label("CWP"), b.label("CWPD")
                b.lines += [
                    f":{itop}", f"IF %XI% GEQ 24 GOTO {idone}",
                    "SET /A XP=XP*3",
                    "SET /A XI=XI+1", f"GOTO {itop}", f":{idone}"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP/3*2")
                cutop, cudone = b.label("CWG"), b.label("CWGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{cutop}", f"IF %XB% EQU 0 GOTO {cudone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {cutop}", f":{cudone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 5 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/5 the posterior is 4^(24-d) over the "
                    "coset weight sum of 4^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*4")
                ptop, pdone = b.label("CPG"), b.label("CPGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{ptop}", f"IF %XB% EQU 0 GOTO {pdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {ptop}", f":{pdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 10 * num == 3 * den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 3/10 the posterior is 3^d 7^(24-d) over "
                    "the coset weight sum of 3^w 7^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0",
                    "SET /A XI=0"]
                itop, idone = b.label("CVP"), b.label("CVPD")
                b.lines += [
                    f":{itop}", f"IF %XI% GEQ 24 GOTO {idone}",
                    "SET /A XP=XP*3",
                    "SET /A XI=XI+1", f"GOTO {itop}", f":{idone}"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP/3*7")
                cvtop, cvdone = b.label("CVG"), b.label("CVGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{cvtop}", f"IF %XB% EQU 0 GOTO {cvdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {cvtop}", f":{cvdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 3 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/3 the posterior is 2^(24-d) over the "
                    "coset weight sum of 2^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*2")
                ctop, cdone = b.label("CQG"), b.label("CQGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{ctop}", f"IF %XB% EQU 0 GOTO {cdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {ctop}", f":{cdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            if 6 * num == den:
                weights = tm.confidence_weights(dist)
                b.lines += [
                    "REM at rate 1/6 the posterior is 5^(24-d) over the "
                    "coset weight sum of 5^(24-w)",
                    tm.census_lines_for(b, minimum=True, confidence=dist),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNMIN% NEQ 8 EXIT /B 2",
                    f"SET /A XK={dist}",
                    "SET /A XT=(YNMIN-1)/2",
                    "IF %XK% GTR %XT% EXIT /B 2",
                    "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                    "IF %XS% NEQ %YNALL% EXIT /B 2",
                    "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
                for w in range(24, -1, -1):
                    if w in weights:
                        b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                    if w == dist:
                        b.lines.append("SET /A XN=XP")
                    if w:
                        b.lines.append("SET /A XP=XP*5")
                ctop, cdone = b.label("CVG"), b.label("CVGD")
                b.lines += [
                    "SET /A XA=XN", "SET /A XB=XD",
                    f":{ctop}", f"IF %XB% EQU 0 GOTO {cdone}",
                    "SET /A XT=XA-(XA/XB)*XB",
                    "SET /A XA=XB", "SET /A XB=XT",
                    f"GOTO {ctop}", f":{cdone}",
                    "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                    f"SET S{k}=%XN%/%XD%"]
                return "verdict"
            weights = tm.confidence_weights(dist)
            b.lines += [
                "REM at rate 1/4 the posterior is 3^(24-d) over the coset "
                "weight sum of 3^(24-w)",
                tm.census_lines_for(b, minimum=True, confidence=dist),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNMIN% NEQ 8 EXIT /B 2",
                f"SET /A XK={dist}",
                "SET /A XT=(YNMIN-1)/2",
                "IF %XK% GTR %XT% EXIT /B 2",
                "SET /A XS=" + "+".join(f"YC{dist}W{w}" for w in weights),
                "IF %XS% NEQ %YNALL% EXIT /B 2",
                "SET /A XD=0", "SET /A XP=1", "SET /A XN=0"]
            for w in range(24, -1, -1):
                if w in weights:
                    b.lines.append(f"SET /A XD=XD+YC{dist}W{w}*XP")
                if w == dist:
                    b.lines.append("SET /A XN=XP")
                if w:
                    b.lines.append("SET /A XP=XP*3")
            gtop, gdone = b.label("CFG"), b.label("CFGD")
            b.lines += ["SET /A XA=XN", "SET /A XB=XD",
                        f":{gtop}", f"IF %XB% EQU 0 GOTO {gdone}",
                        "SET /A XT=XA-(XA/XB)*XB",
                        "SET /A XA=XB", "SET /A XB=XT",
                        f"GOTO {gtop}", f":{gdone}",
                        "SET /A XN=XN/XA", "SET /A XD=XD/XA",
                        f"SET S{k}=%XN%/%XD%"]
            return "verdict"
        if fact == "unique-fraction":
            if args:
                raise Unsaid("a unique-fraction fact with an argument")
            itop, idone = b.label("UFI"), b.label("UFID")
            jtop, jdone = b.label("UFJ"), b.label("UFJD")
            b.lines += [
                "REM unique leaders: minimum weight 8 makes every word of "
                "weight at most 3 a unique leader; weight-4 words fill the "
                "rest six apiece",
                tm.census_lines_for(b, minimum=True),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNMIN% NEQ 8 EXIT /B 2",
                "SET /A XN=24", "SET /A XU=0", "SET /A XW=0",
                "SET /A XI=0",
                f":{itop}", f"IF %XI% GTR 4 GOTO {idone}",
                "SET /A XT=1", "SET /A XJ=0",
                f":{jtop}", f"IF %XJ% GEQ %XI% GOTO {jdone}",
                "SET /A XT=XT*(XN-XJ)/(XJ+1)",
                "SET /A XJ=XJ+1", f"GOTO {jtop}", f":{jdone}",
                "IF %XI% LEQ 3 SET /A XU=XU+XT",
                "IF %XI% EQU 4 SET /A XW=XT",
                "SET /A XI=XI+1", f"GOTO {itop}", f":{idone}",
                "SET /A XR=YNALL-XU",
                "SET /A XT=6*XR",
                "IF %XW% NEQ %XT% EXIT /B 2",
                f"SET S{k}=%XU%/%YNALL%"]
            return "verdict"
        if fact == "descent":
            if args:
                raise Unsaid("a descent fact with an argument")
            from ..substrate.mog import GolayCode
            B = GolayCode.B
            lines = [
                "REM the syndrome of the weight-2 error on coordinates 0 and "
                "1 from H=[B|I]: the XOR of columns 0 and 1 of B",
            ]
            lines += [f"SET /A XS{j}={B[j][0]}" for j in range(12)]
            lines += [f"SET /A XS{j}=1-XS{j}" for j in range(12)
                      if B[j][1]]
            lines += ["SET /A XW=" + "+".join(f"XS{j}" for j in range(12)),
                      "IF %XW% NEQ 6 EXIT /B 2",
                      "REM flipping parity column a: new weight = XW + column "
                      "weight - 2 * overlap; unit columns give 5 or 7"]
            for a in range(12):
                bits = [B[j][a] for j in range(12)]
                overlap = "+".join(f"XS{j}" for j in range(12) if bits[j])
                lines += [f"SET /A XZ=XW+{sum(bits)}-2*({overlap})",
                          "IF %XZ% EQU 0 EXIT /B 2",
                          "IF %XZ% EQU 1 EXIT /B 2"]
            lines.append(f"SET S{k}=False")
            b.lines += lines
            return "verdict"
        if fact == "always-right":
            if len(args) != 2:
                raise Unsaid("an always-right rate without a numerator and "
                             "denominator")
            try:
                num, den = int(str(args[0])), int(str(args[1]))
            except ValueError:
                raise Unsaid("an always-right rate that is not a pair of "
                             "numbers") from None
            if den <= 0 or num < 0 or num > den:
                raise Unsaid("an always-right rate outside [0, 1]")
            if num == 0:
                b.lines += [
                    "REM no bit flips: the error is the zero word and "
                    "decoding is right",
                    f"SET S{k}=True"]
                return "verdict"
            if num == den:
                b.lines += [
                    "REM at rate 1 every bit flips: the all-ones error is a "
                    "codeword, so decoding returns the wrong codeword",
                    tm.census_lines_for(b, weight=24),
                    "IF %YNALL% NEQ 4096 EXIT /B 2",
                    "IF %YNW24% NEQ 1 EXIT /B 2",
                    f"SET S{k}=False"]
                return "verdict"
            b.lines += [
                "REM a weight-4 error has positive probability and ties six "
                "ways",
                tm.census_lines_for(b, minimum=True, near4=True),
                "IF %YNALL% NEQ 4096 EXIT /B 2",
                "IF %YNMIN% NEQ 8 EXIT /B 2",
                "IF %YND4% NEQ 6 EXIT /B 2",
                f"SET S{k}=False"]
            return "verdict"
        raise Unsaid("a substrate fact the machine does not compute")
    raise Unsaid("a certificate the machine does not check")


def compute(b, s, steps, pairs: Mapping[int, str],
            verdicts: Mapping[int, bool]) -> Optional[str]:
    """Lines computing a step of the reading mode; ``"number"`` (left in
    ``V<k>``, not yet reduced), ``"verdict"`` (in ``S<k>``), or ``None`` when
    the step is not one of them.  Raises :class:`tool_machine.Unsaid` when
    it is one of them but its inputs are not held."""
    from .tool_machine import Unsaid
    k = s.index
    op = s.op
    ins = tuple(int(j) for j in s.inputs)

    def num(j: int) -> str:
        if j not in pairs:
            raise Unsaid("an input the machine does not hold as a number")
        return pairs[j]

    if op in ("gcd", "lcm"):
        a, c = num(ins[0]), num(ins[1])
        _int(b, a)
        _int(b, c)
        _euclid(b, a, c, "EG")
        if op == "gcd":
            b.set_pair(f"V{k}", "EG", "1")
        else:
            b.lines += [f"SET /A EL={a}N*{c}N", "IF %EL% LSS 0 SET /A EL=0-EL",
                        "SET /A EM=EG", "IF %EM% EQU 0 SET /A EM=1",
                        "SET /A EL=EL/EM"]
            b.set_pair(f"V{k}", "EL", "1")
        return "number"
    if op == "parity":
        a = num(ins[0])
        _int(b, a)
        odd = s.detail.get("asked") == "odd"
        b.lines += [f"SET /A XP={a}N-({a}N/2)*2",
                    f"SET S{k}={'False' if odd else 'True'}",
                    f"IF %XP% NEQ 0 SET S{k}={'True' if odd else 'False'}"]
        return "verdict"
    if op == "certificate":
        return _certificate(b, s, steps, pairs)
    if op == "prime":
        n = steps[ins[0] - 1].value
        if not isinstance(n, Fraction) or n.denominator != 1 or \
                n > PRIME_LIMIT or "certificate" in s.detail:
            raise Unsaid("past the trial-division bound")
        a = num(ins[0])
        _int(b, a)
        top = b.label("PRIME")
        b.lines += [f"SET /A PN={a}N", f"SET S{k}=not prime",
                    f"IF %PN% LSS 2 GOTO {top}D", "SET /A PF=2",
                    f":{top}", "SET /A PQ=PF*PF",
                    f"IF %PQ% GTR %PN% GOTO {top}Y",
                    "SET /A PR=PN-(PN/PF)*PF", f"IF %PR% EQU 0 GOTO {top}D",
                    "SET /A PF=PF+1", f"GOTO {top}", f":{top}Y",
                    f"SET S{k}=prime", f":{top}D"]
        return "verdict"
    if op in ("larger", "comparative"):
        a, c = num(ins[0]), num(ins[1])
        if op == "larger":
            la, lb = steps[ins[0] - 1].label, steps[ins[1] - 1].label
            first_if_greater = s.detail.get("relation") == "larger"
        else:
            rows = _literal(s.detail.get("rows"))
            la, lb = str(rows[0]), str(rows[1])
            first_if_greater = s.detail.get("symbol") == ">"
        prefix = str(s.detail.get("prefix", "")) if op == "comparative" else ""
        if not (_sayable(la) and _sayable(lb)) or \
                (prefix and not (_sayable(prefix + la) and
                                  _sayable(prefix + lb))):
            raise Unsaid("a label GLM-BAT cannot carry")
        hi, lo = (la, lb) if first_if_greater else (lb, la)
        if prefix:
            hi, lo = prefix + hi, prefix + lo
        b.lines += [f"SET /A XL={a}N*{c}D-{c}N*{a}D", f"SET S{k}=equal",
                    f"IF %XL% GTR 0 SET S{k}={hi}",
                    f"IF %XL% LSS 0 SET S{k}={lo}"]
        return "verdict"
    if op == "fold":
        d = s.detail
        fn = d.get("fn")
        exact = not d.get("bounds") and str(d.get("bounded")) != "True" \
            and str(d.get("present")) != "True"
        if not exact or fn not in ("even", "odd", "max", "min"):
            return None
        if fn in ("even", "odd"):
            want = 1 if fn == "odd" else 0
            b.lines.append("SET /A XN=0")
            for j in ins:
                t = num(j)
                _int(b, t)
                b.lines += [f"SET /A XP={t}N-({t}N/2)*2",
                            "IF %XP% LSS 0 SET /A XP=0-XP",
                            f"IF %XP% EQU {want} SET /A XN=XN+1"]
            b.set_pair(f"V{k}", "XN", "1")
            return "number"
        first = num(ins[0])
        b.set_pair("XM", f"{first}N", f"{first}D")
        test = "GTR" if fn == "max" else "LSS"
        for j in ins[1:]:
            t = num(j)
            b.lines += [f"SET /A XS={t}N*XMD-XMN*{t}D",
                        f"IF %XS% {test} 0 SET /A XMN={t}N",
                        f"IF %XS% {test} 0 SET /A XMD={t}D"]
        b.set_pair(f"V{k}", "XMN", "XMD")
        return "number"
    return None
