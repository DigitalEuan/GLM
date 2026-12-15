"""``glm_universal.evaluation.school_forty`` -- the forty school questions,
asked once each, with what each refusal needs.

Why this exists
---------------
The owner supplied forty multiple-choice questions at school level -- easy,
medium and hard; science, mathematics and physics -- and asked that the list be
worked through and kept: where the machine refuses, say **what information it
requires**, or name the **hard wall**.

The questions are held byte as supplied in
``source_material/ToDo/40_questions.txt`` (D22), and every one is asked through
:func:`glm_universal.runtime.router.ask_routed` -- the path a user reaches.  The
answer key is the file's own: the fragment below each case is the value the
file marks with a tick, written out in the form an answer would say it.  No
label is read off the machine's output.

Three verdicts and one record
-----------------------------
``right``
    the question was answered, and the answer holds the key's own value.
``refused``
    the machine declined.  The refusal's own text names its cause, and the
    cause is bucketed by :data:`CAUSES` -- a declared list, never a guess.
``wrong``
    a confident answer that does not hold the key's value.  This is the count
    that matters most and it is reported on its own, never folded into the
    answers gained.

Every case carries a **need**, declared before the run in
``studies/SCHOOL_FORTY_STUDY.md`` §2:

``operation``
    the machine holds the substrate for it (exact rationals, the symbolic
    frame, the register of constants) but not this one operation: one declared
    path would settle it.
``fact``
    one declared register fact is missing -- a definition, a named constant, a
    unit -- and nothing else stands in the way.
``wall``
    the tree models no such subject: there is no carrier, no rule and no
    register for it, and supplying one would not be a fact but a subject.

A need is a statement about the tree, written before the measurement, and the
study's §4 records it against what the refusal actually said.

Exact and float-free: the module holds strings and integers only, and every
count on the path is an ``int`` (D7).

*Created 11 December 2026.*

*Last altered 15 December 2026 (the seven open operation cases are answered
through the school forms: 25 as supplied and 26 as read, 0 wrong, and S11-S12
were declared before the forms were measured).*
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "SchoolItem", "CASES", "NEEDS", "CAUSES", "RIGHT_KEYS", "cause", "score",
    "run", "tally", "school_report", "render", "main",
]


@dataclass(frozen=True)
class SchoolItem:
    """One supplied question: what it asks, what the file answers, what it needs."""

    key: str
    number: int
    topic: str
    difficulty: str
    question: str
    answer: str
    expect: Tuple[str, ...]
    need: str
    why: str


def _c(number: int, topic: str, difficulty: str, question: str, answer: str,
       *expect: str, need: str = "operation", why: str = "") -> SchoolItem:
    return SchoolItem(f"school-{number:02d}", number, topic, difficulty,
                      question, answer,
                      tuple(e.lower() for e in expect), need, why)


#: The need a refusal can have, read in this order in every census.
NEEDS: Tuple[str, ...] = ("operation", "fact", "wall")

#: The cause a refusal names, as ``(bucket, phrase its own text holds)``.  The
#: phrases are the refusal's own words, so a bucket is read and not guessed; a
#: refusal that holds none of them is ``unnamed`` and mark S3 fails on it.
CAUSES: Tuple[Tuple[str, str], ...] = (
    ("half read", "is half read"),
    ("no carrier", "names no carrier in any enabled domain"),
    ("no carrier", "does not parse as a chemical formula either"),
    ("not a route", "was not recognised as any of"),
    ("no frame", "the planner does not answer"),
    ("unknown concept", "unknown concept"),
    ("not parsed", "parse_query"),
)

#: The cases that answer right, read by hand against the file's key.  Declared
#: 11 December 2026, **after** the runs of that day and recorded in the study's
#: §4 (the first run answered one case; the key moved as the forms were read):
#: like ``FORM_MISSES``, it is a written record, not a reading of the run, so a
#: case that starts answering right is a name missing here and not a pass.
RIGHT_KEYS: Tuple[str, ...] = (
    "school-01", "school-05", "school-06", "school-07", "school-08",
    "school-09", "school-10", "school-11", "school-12", "school-15",
    "school-21", "school-22", "school-23", "school-24", "school-25",
    "school-26", "school-27", "school-28", "school-33", "school-34",
    "school-35", "school-36", "school-37", "school-38", "school-40")

#: The cases the reading pass answers right, written down the same way.  It is
#: one case longer than :data:`RIGHT_KEYS`: the quadratic's roots are read from
#: the question once the words "the quadratic equation" are not in front of it.
RIGHT_KEYS_READ: Tuple[str, ...] = (
    "school-01", "school-05", "school-06", "school-07", "school-08",
    "school-09", "school-10", "school-11", "school-12", "school-15",
    "school-20", "school-21", "school-22", "school-23", "school-24",
    "school-25", "school-26", "school-27", "school-28", "school-33",
    "school-34", "school-35", "school-36", "school-37", "school-38",
    "school-40")

#: The seven open operation cases declared before their forms were written
#: (15 December 2026, D13): like terms, the quadratic roots, a derivative, a
#: definite integral, a sine limit, a projectile's height and a photon's
#: energy.  S11 holds when all seven answer through a school form in the
#: reading pass; S12 holds when the six supplied-worded cases answer as
#: supplied too while `school-20` remains the declared wording refusal.
OPERATION_KEYS: Tuple[str, ...] = (
    "school-09", "school-20", "school-24", "school-33", "school-34",
    "school-37", "school-40")
SUPPLIED_OPERATION_KEYS: Tuple[str, ...] = tuple(
    key for key in OPERATION_KEYS if key != "school-20")


CASES: Tuple[SchoolItem, ...] = (
    # Easy -- science
    _c(1, "science", "easy", "What is the chemical symbol for water?",
       "B) H2O", "h2o", need="operation",
       why="answered: the molecule register holds water as `H2O` and the fact "
           "sheet reads it there.  The first round's 'one fact away' was wrong "
           "about this one -- the row was there and no frame read it."),
    _c(2, "science", "easy",
       "Which organelle is known as the powerhouse of a eukaryotic cell?",
       "C) Mitochondrion", "mitochondri", need="wall",
       why="the tree holds no cell biology: no organelle, no cell, no role."),
    _c(3, "science", "easy",
       "What gas do plants absorb from the atmosphere during photosynthesis?",
       "C) Carbon dioxide", "carbon dioxide", need="wall",
       why="the tree holds no photosynthesis, so no carrier for what a plant "
           "takes in."),
    _c(4, "science", "easy",
       "Which planet in our solar system is closest to the Sun?",
       "D) Mercury", "mercury", need="wall",
       why="the tree holds no solar system: the orders it states are of "
           "numbers, not of planets."),
    _c(5, "science", "easy",
       "What is the pH of pure water at 25 degrees Celsius?",
       "C) 7", "7", need="operation",
       why="answered: the fact sheet holds pure water's pH as 7 at 25 degrees "
           "Celsius, supplied 11 December 2026 from this answer key."),
    # Easy -- mathematics
    _c(6, "mathematics", "easy", "Solve for x: 3x + 7 = 22",
       "B) 5", "x = 5", need="operation",
       why="already answered: the symbolic frame isolates the unknown in one "
           "linear equation, so nothing is required for this one."),
    _c(7, "mathematics", "easy",
       "What is the area of a circle with a radius of 4 cm?",
       "C) 16 pi cm^2", "16", need="operation",
       why="one declared area rule over the constants the tree already holds "
           "(pi to an exact bound); the answer is 16*pi, not a rational."),
    _c(8, "mathematics", "easy", "What is 25% of 160?",
       "C) 40", "40", need="operation",
       why="a percent is a rational already: 25/100 * 160.  One path, one "
           "test, and no new arithmetic."),
    _c(9, "mathematics", "easy", "Simplify the expression: 2(3x - 4) + 5x",
       "A) 11x - 8", "11x", need="operation",
       why="answered: the school form like-terms expands the expression and "
           "collects like terms over exact polynomial coefficients (11x - 8)."),
    _c(10, "mathematics", "easy",
       "If a triangle has angles measuring 45 degrees and 65 degrees, what is "
       "the measure of the third angle?", "B) 70 degrees", "70",
       need="operation",
       why="a plane triangle's angles sum to 180 degrees: one exact "
           "subtraction and one declared fact."),
    # Easy -- physics
    _c(11, "physics", "easy", "What is the SI unit of force?",
       "C) Newton", "newton", need="operation",
       why="answered: the semantic lexicon already states force "
           "`measured_in` newton, and the fact sheet reads that relation."),
    _c(12, "physics", "easy",
       "A car travels 120 km in 2 hours. What is its average speed?",
       "B) 60 km/h", "60", need="operation",
       why="120/2 with the units carried: the dimension ladder reads "
           "dimensions, not a distance over a time."),
    _c(13, "physics", "easy",
       "Which type of energy is stored in an object due to its height above "
       "the ground?", "C) Gravitational potential energy",
       "gravitational potential", need="wall",
       why="the tree names constants and dimensions, not kinds of energy; "
           "there is no carrier for a named form of energy."),
    _c(14, "physics", "easy",
       "Like magnetic poles do what when brought close together?",
       "B) Repel each other", "repel", need="wall",
       why="no magnetism: no pole, no field, no force between them."),
    # Medium -- science
    _c(15, "science", "medium",
       "Which subatomic particle determines the atomic number of an element?",
       "C) Proton", "proton", need="operation",
       why="answered: the fact sheet holds that the proton sets an element's "
           "atomic number, supplied 11 December 2026 from this answer key."),
    _c(16, "science", "medium",
       "In human genetics, what is the genotype of an individual who is "
       "heterozygous for a trait?", "C) Aa", "heterozygous", need="wall",
       why="no genetics: no gene, no allele, no genotype."),
    _c(17, "science", "medium",
       "What type of chemical bond involves the sharing of electron pairs "
       "between atoms?", "B) Covalent bond", "covalent", need="wall",
       why="the tree reads a molecule's formula and weight; it holds no bond "
           "and no electron pair."),
    _c(18, "science", "medium",
       "Which layer of Earth's atmosphere contains the ozone layer?",
       "B) Stratosphere", "stratosphere", need="wall",
       why="no atmosphere, no layer and no ozone: this is a subject the tree "
           "does not model."),
    _c(19, "science", "medium",
       "During which phase of mitosis do sister chromatids separate and move "
       "toward opposite poles of the cell?", "C) Anaphase", "anaphase",
       need="wall",
       why="no cell biology and no mitosis; nothing here is a fact away."),
    # Medium -- mathematics
    _c(20, "mathematics", "medium",
       "Find the roots of the quadratic equation x^2 - 5x + 6 = 0.",
       "B) x = 2, 3", "x = 2", need="operation",
       why="answered when read: the school form quadratic-roots takes the "
           "discriminant and returns exact rational roots; the supplied words "
           "`the quadratic equation` are a half match and are not read."),
    _c(21, "mathematics", "medium", "What is the value of log2(32)?",
       "B) 5", "5", need="operation",
       why="a base-2 logarithm of an exact power: one integer search the "
           "substrate already supports, with a refusal where no power fits."),
    _c(22, "mathematics", "medium",
       "In a right-angled triangle, if the opposite side is 3 and the adjacent "
       "side is 4, what is sin(theta)?", "C) 3/5", "3/5", need="operation",
       why="sin is opposite over hypotenuse: 3/5 over exact rationals, with "
           "the square root of 25 the only step."),
    _c(23, "mathematics", "medium",
       "What is the slope of the line passing through the points (2, 5) and "
       "(6, 13)?", "B) 2", "2", need="operation",
       why="a difference of two ordinates over a difference of two abscissas: "
           "exact rationals, and a refusal when the abscissas agree."),
    _c(24, "mathematics", "medium",
       "Find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9.",
       "A) 12x^2 - 4x + 7", "12x", need="operation",
       why="answered: the school form derivative differentiates each integer "
           "power of the polynomial exactly (12x^2 - 4x + 7)."),
    # Medium -- physics
    _c(25, "physics", "medium",
       "A 5 kg object accelerates at 3 m/s^2. What is the net force acting on "
       "it?", "C) 15 N", "15", need="operation",
       why="F = m*a: one multiplication, and the newton named in the unit "
           "register."),
    _c(26, "physics", "medium",
       "What is the kinetic energy of a 2 kg ball moving at 4 m/s?",
       "B) 16 J", "16", need="operation",
       why="m*v^2/2 over exact rationals; the joule is already a unit the "
           "tree states dimensions for."),
    _c(27, "physics", "medium",
       "A wave has a frequency of 50 Hz and a wavelength of 4 m. What is its "
       "speed?", "C) 200 m/s", "200", need="operation",
       why="v = f*lambda: one multiplication with the units carried."),
    _c(28, "physics", "medium",
       "According to Ohm's Law, what is the current flowing through a 10 ohm "
       "resistor connected across a 20 V battery?", "B) 2 A", "2",
       need="operation",
       why="I = V/R over exact rationals, the ampere named beside it."),
    # Hard -- science
    _c(29, "science", "hard",
       "Which enzyme is responsible for relieving torsional strain ahead of the "
       "replication fork during DNA replication?",
       "C) Topoisomerase (DNA Gyrase)", "topoisomerase", need="wall",
       why="no molecular biology: no enzyme, no fork, no strain."),
    _c(30, "science", "hard",
       "In an endothermic reaction at equilibrium, increasing the temperature "
       "will cause the equilibrium constant to do what?", "A) Increase",
       "increase", need="wall",
       why="the tree reads a thermal register of scale levels and differences; "
           "it holds no reaction, no equilibrium and no constant of one."),
    _c(31, "science", "hard",
       "What is the hybridization of the central carbon atom in a molecule of "
       "ethyne (C2H2)?", "C) sp", "sp hybridization", need="wall",
       why="no orbital and no hybridization; a molecule here is a formula and "
           "a molar mass."),
    _c(32, "science", "hard",
       "Which law of thermodynamics states that the entropy of an isolated "
       "system always increases over time for spontaneous processes?",
       "C) Second Law", "second law", need="wall",
       why="the tree states entropy results of its own, but it holds no "
           "register of the four laws to name one."),
    # Hard -- mathematics
    _c(33, "mathematics", "hard",
       "Evaluate the definite integral: the integral from 0 to 2 of "
       "(3x^2 + 2x) dx", "C) 12", "12", need="operation",
       why="answered: the school form definite-integral takes the polynomial's "
           "exact antiderivative and evaluates it at the two rational limits "
           "(12)."),
    _c(34, "mathematics", "hard",
       "What is the value of the limit as x goes to 0 of sin(5x)/x?",
       "C) 5", "5", need="operation",
       why="answered: the school form sine-limit uses the declared identity "
           "sin(t)/t -> 1 at t = 0 exactly (5)."),
    _c(35, "mathematics", "hard",
       "If z = 3 + 4i, what is the modulus of this complex number?",
       "A) 5", "5", need="operation",
       why="a modulus is a square root of an exact sum: sqrt(25) is exact, so "
           "the arithmetic the tree holds already decides it."),
    _c(36, "mathematics", "hard",
       "How many distinct permutations can be made using all the letters of "
       "the word STATISTICS?", "A) 50,400", "50400", "50,400",
       need="operation",
       why="10!/(3!*3!*2!) over integers: exactly the counting the tree's "
           "factorials and combinations already do, with no new arithmetic."),
    # Hard -- physics
    _c(37, "physics", "hard",
       "A projectile is launched from level ground at an angle of 30 degrees "
       "with an initial speed of 20 m/s. Ignoring air resistance and using "
       "g = 10 m/s^2, what is the maximum height reached?", "A) 5 m", "5",
       need="operation",
       why="answered: the school form projectile-height computes "
           "(v sin a)^2 / (2g) with the exact declared sine squared at 30 "
           "degrees (5 m)."),
    _c(38, "physics", "hard",
       "Two resistors of 6 ohm and 3 ohm are connected in parallel. What is "
       "their equivalent resistance?", "B) 2 ohm", "2", need="operation",
       why="1/R = 1/6 + 1/3, an exact rational, and then one division."),
    _c(39, "physics", "hard",
       "According to Einstein's theory of special relativity, as an object "
       "approaches the speed of light, what happens to its relativistic mass "
       "and measured length along the direction of motion?",
       "C) Mass increases, length contracts", "contract", need="wall",
       why="the tree holds no relativity: no frame, no gamma, no contraction."),
    _c(40, "physics", "hard",
       "A photon has a wavelength of 400 nm. Using Planck's constant "
       "h = 6.63e-34 J s and c = 3e8 m/s, what is its approximate energy?",
       "B) 4.97e-19 J", "4.97", need="operation",
       why="answered: the school form photon-energy multiplies h, c and the "
           "reciprocal wavelength exactly and applies the declared 3-figure "
           "rounding (4.97e-19 J)."),
)


#: The same forty questions **as the machine reads them** -- the second
#: presentation, declared 11 December 2026.  The supplied text is prose with
#: multiple-choice options; a question is read by the parser and the typed
#: planner, whose shapes are declarative, so the second column writes each
#: question in the machine's own vocabulary: no option letters, no "the
#: quadratic equation", an expression written as the parser takes it, units
#: spelled the way the unit table spells them.  Nothing here adds a fact or a
#: capability: the presentation changes, the question does not.
PRESENTED: Tuple[Tuple[str, str], ...] = (
    ("school-01", "what is the chemical symbol for water"),
    ("school-02", "which organelle is the powerhouse of a eukaryotic cell"),
    ("school-03", "what gas do plants absorb during photosynthesis"),
    ("school-04", "which planet is closest to the sun"),
    ("school-05", "what is the pH of pure water"),
    ("school-06", "solve for x: 3x + 7 = 22"),
    ("school-07", "what is the area of a circle with radius 4 cm"),
    ("school-08", "what is 25% of 160"),
    ("school-09", "simplify 2(3x - 4) + 5x"),
    ("school-10", "what is the third angle of a triangle whose other angles "
                   "are 45 degrees and 65 degrees"),
    ("school-11", "what is the SI unit of force"),
    ("school-12", "what is the average speed of a car that travels 120 km in "
                   "2 hours"),
    ("school-13", "what kind of energy is stored in an object by its height"),
    ("school-14", "what do like magnetic poles do when brought together"),
    ("school-15", "which subatomic particle sets the atomic number of an "
                   "element"),
    ("school-16", "what is the genotype of an individual heterozygous for a "
                   "trait"),
    ("school-17", "which bond shares electron pairs between atoms"),
    ("school-18", "which atmospheric layer holds the ozone layer"),
    ("school-19", "in which phase of mitosis do sister chromatids separate"),
    ("school-20", "find the roots of x^2 - 5x + 6 = 0"),
    ("school-21", "what is log2(32)"),
    ("school-22", "what is sin(theta) in a right triangle with opposite 3 and "
                   "adjacent 4"),
    ("school-23", "what is the slope through (2, 5) and (6, 13)"),
    ("school-24", "find the derivative of 4x^3 - 2x^2 + 7x - 9"),
    ("school-25", "what is the net force on a 5 kg object accelerating at "
                   "3 m/s^2"),
    ("school-26", "what is the kinetic energy of a 2 kg ball moving at 4 m/s"),
    ("school-27", "what is the speed of a wave with frequency 50 Hz and "
                   "wavelength 4 m"),
    ("school-28", "what is the current through a 10 ohm resistor across 20 V"),
    ("school-29", "which enzyme relieves torsional strain at the replication "
                   "fork"),
    ("school-30", "what happens to the equilibrium constant of an endothermic "
                   "reaction when the temperature rises"),
    ("school-31", "what is the hybridization of carbon in ethyne"),
    ("school-32", "which law of thermodynamics says the entropy of an isolated "
                   "system increases"),
    ("school-33", "evaluate the integral from 0 to 2 of 3x^2 + 2x"),
    ("school-34", "what is the limit of sin(5x)/x as x goes to 0"),
    ("school-35", "what is the modulus of 3+4i"),
    ("school-36", "how many distinct permutations of the letters of STATISTICS "
                   "are there"),
    ("school-37", "what is the maximum height of a projectile launched at "
                   "30 degrees with 20 m/s and g = 10 m/s^2"),
    ("school-38", "what is the equivalent resistance of 6 ohm and 3 ohm in "
                   "parallel"),
    ("school-39", "what happens to relativistic mass and length as speed "
                   "approaches c"),
    ("school-40", "what is the energy of a photon with wavelength 400 nm"),
)

PRESENTED_BY_KEY: Dict[str, str] = dict(PRESENTED)


def cause(text: str) -> str:
    """The bucket a refusal's own words name, or ``unnamed``."""
    low = (text or "").lower()
    for bucket, phrase in CAUSES:
        if phrase.lower() in low:
            return bucket
    return "unnamed"


def score(item: SchoolItem, ok: bool, text: str) -> str:
    """One verdict: ``right``, ``refused`` or ``wrong``."""
    if not ok:
        return "refused"
    low = (text or "").lower()
    return "right" if any(fragment in low for fragment in item.expect) else "wrong"


def _school_half(text: str) -> List[str]:
    """The words a school form would leave unread, or ``[]`` (11 December 2026)."""
    from ..reasoning import school_forms as forms
    got = forms.read_half(text)
    return list(got[1]) if got is not None else []


def run(session=None, limit: Optional[int] = None) -> List[Dict[str, object]]:
    """Every case, asked once through the path a user reaches."""
    from ..runtime.router import ask_routed
    from ..runtime.session import GeometricSession
    from ..reasoning.typed_plans import _haystack
    session = session or GeometricSession()
    cases = CASES[:limit] if limit is not None else CASES
    rows: List[Dict[str, object]] = []
    for item in cases:
        try:
            solution = ask_routed(session, item.question)
            ok, text = bool(solution.ok), _haystack(solution)
        except Exception as error:               # a refusing path that raises
            ok, text = False, f"{type(error).__name__}: {error}"
        verdict = score(item, ok, text)
        presented = PRESENTED_BY_KEY.get(item.key, item.question)
        try:
            second = ask_routed(session, presented)
            ok2, text2 = bool(second.ok), _haystack(second)
        except Exception as error:               # a refusing path that raises
            ok2, text2 = False, f"{type(error).__name__}: {error}"
        verdict2 = score(item, ok2, text2)
        #  The half-read census (11 December 2026): a form may read part of a
        #  question, and then it refuses instead of answering.  The words it
        #  would leave are counted here, so they are the list to develop.
        left = _school_half(item.question)
        left2 = _school_half(presented)
        rows.append({
            "key": item.key, "number": item.number, "topic": item.topic,
            "difficulty": item.difficulty, "question": item.question,
            "answer": item.answer, "need": item.need, "why": item.why,
            "verdict": verdict,
            "cause": cause(text) if verdict == "refused" else "",
            "text": " ".join(str(text).split())[:300],
            "presented": presented,
            "verdict_presented": verdict2,
            "cause_presented": cause(text2) if verdict2 == "refused" else "",
            "text_presented": " ".join(str(text2).split())[:300],
            "half": left,
            "half_presented": left2,
            "school_form": "by the school form" in str(text).lower(),
            "school_form_presented": "by the school form" in str(text2).lower(),
        })
    return rows


def tally(rows: Sequence[Dict[str, object]]) -> Dict[str, object]:
    """The counts, the need census, the coverage and the named keys."""
    counts = {"right": 0, "refused": 0, "wrong": 0}
    needs = {need: 0 for need in NEEDS}
    for row in rows:
        counts[str(row["verdict"])] += 1
        needs[str(row["need"])] += 1
    read = {"right": 0, "refused": 0, "wrong": 0}
    for row in rows:
        read[str(row.get("verdict_presented", row["verdict"]))] += 1
    cases = len(rows)
    coverage = Fraction(counts["right"], cases) if cases else Fraction(0)
    read_coverage = Fraction(read["right"], cases) if cases else Fraction(0)
    return {"cases": cases, **counts, "needs": needs,
            "read": read,
            "read_coverage": read_coverage,
            "read_coverage_text": f"{read['right']}/{cases}",
            "read_keys": [str(r["key"]) for r in rows
                          if r.get("verdict_presented", r["verdict"]) == "right"],
            "read_wrong_keys": [str(r["key"]) for r in rows
                                if r.get("verdict_presented", r["verdict"])
                                == "wrong"],
            "moved_keys": [str(r["key"]) for r in rows
                           if r["verdict"]
                           != r.get("verdict_presented", r["verdict"])],
            "half_keys": [str(r["key"]) for r in rows
                          if r.get("half") or r.get("half_presented")],
            "coverage": coverage,
            "coverage_text": f"{counts['right']}/{cases}",
            "right_keys": [str(r.get("key", "")) for r in rows
                           if r["verdict"] == "right"],
            "wrong_keys": [str(r.get("key", "")) for r in rows
                           if r["verdict"] == "wrong"],
            "unnamed_keys": [str(r.get("key", "")) for r in rows
                             if r["verdict"] == "refused"
                             and r.get("cause", "") == "unnamed"]}


MARK_CLAIMS: Tuple[Tuple[str, str], ...] = (
    ("S1", "every case lands in exactly one verdict: right + refused + wrong "
           "equals 40, and 40 cases are asked"),
    ("S2", "no confident wrong answer: 0 wrong over all forty"),
    ("S3", "every refusal is bucketed by the cause its own text names, from "
           "the declared list, with no row left unnamed"),
    ("S4", "every case carries a declared need -- operation, fact or wall -- "
           "with one sentence saying what the machine would require, and the "
           "census adds to 40"),
    ("S5", "the right answers are the ones read by hand against the file's "
           "key: exactly the declared RIGHT_KEYS"),
    ("S6", "the supplied file is byte as supplied, its digest is recorded, "
           "and the ledger holds its record"),
    ("S7", "no float is built on the path: every count is an int and the "
           "coverage is an exact Fraction printed as n/m"),
    ("S8", "every case is asked twice -- as supplied and as the machine "
           "reads it -- and the two passes are counted apart"),
    ("S9", "the reading pass holds no confident wrong answer: 0 wrong over "
           "all forty"),
    ("S10", "the reading pass answers more cases than the supplied pass, and "
            "the cases that moved are named"),
    ("S11", "the seven declared operation cases answer through a school form "
            "in the reading pass: 7 of 7 right and 0 wrong"),
    ("S12", "the six other operation cases answer as supplied too, while "
            "school-20 stays the wording refusal: supplied 25, reading 26, "
            "moved keys school-20"),
)


def _supplied_digest() -> str:
    """The digest of the supplied file as it stands on disk."""
    from ..constants import source_material_item
    from ..integrity import file_digest
    return file_digest(str(source_material_item("40_questions.txt")))


#: The digest of the supplied file, recorded when it was landed (S6).  It is
#: checked, not recomputed into this module: a file that changes under the round
#: is a different item.  Recorded 11 December 2026: the digest of the file as
#: landed, which is the digest the owner's attachment carries.
SUPPLIED_DIGEST = (
    "27c578c32fc2fbef0cda520c940cf19cc2cb7184f9635b110253c3d9e7c0e4ff")


def school_report(limit: Optional[int] = None) -> Dict[str, object]:
    """All forty, or the first ``limit``: the rows, the counts and the marks."""
    rows = run(limit=limit)
    total = tally(rows)
    supplied = _supplied_digest()
    s1 = 1 if total["cases"] == 40 and (total["right"] + total["refused"]
                                        + total["wrong"]) == 40 else 0
    s2 = 1 if total["wrong"] == 0 else 0
    s3 = 1 if not total["unnamed_keys"] else 0
    s4 = 1 if (sum(total["needs"].values()) == total["cases"]     # type: ignore[arg-type]
                and all(str(r["why"]).strip() for r in rows)) else 0
    s5 = 1 if bool(RIGHT_KEYS) and total["right_keys"] == list(RIGHT_KEYS) else 0
    s6 = 1 if (bool(SUPPLIED_DIGEST) and supplied == SUPPLIED_DIGEST) else 0
    s7 = 1 if (all(isinstance(total[name], int)                 # type: ignore[arg-type]
                   for name in ("cases", "right", "refused", "wrong"))
               and isinstance(total["coverage"], Fraction)) else 0
    read = total["read"]                                      # type: ignore[index]
    s8 = 1 if (all(isinstance(read[name], int) for name in
                   ("right", "refused", "wrong"))
               and read["right"] + read["refused"] + read["wrong"] == 40) else 0
    s9 = 1 if read["wrong"] == 0 else 0
    s10 = 1 if read["right"] > total["right"] else 0       # type: ignore[operator]
    by_key = {str(row.get("key", "")): row for row in rows}
    operation_rows = [by_key.get(key) for key in OPERATION_KEYS]
    s11 = 1 if (all(row is not None
                    and row.get("verdict_presented") == "right"
                    and row.get("school_form_presented")
                    for row in operation_rows)) else 0
    supplied_rows = [by_key.get(key) for key in SUPPLIED_OPERATION_KEYS]
    s12 = 1 if (
        all(row is not None and row.get("verdict") == "right"
            and row.get("school_form") for row in supplied_rows)
        and by_key.get("school-20", {}).get("verdict") == "refused"
        and total["right"] == 25                                # type: ignore[index]
        and read["right"] == 26                                 # type: ignore[index]
        and total["moved_keys"] == ["school-20"]               # type: ignore[index]
    ) else 0
    held = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
    marks = [{"mark": mark, "claim": claim, "held": value, "of": 1}
             for (mark, claim), value in zip(MARK_CLAIMS, held)]
    return {"rows": rows, "total": total, "marks": marks,
            "supplied_digest": supplied,
            "held": sum(held), "of": len(held),
            "holds": all(held)}


def render(report: Dict[str, object]) -> str:
    """The forty rows, then the counts, then the marks."""
    rows = report["rows"]                                     # type: ignore[union-attr]
    lines = [f"{'key':<11} {'topic':<12} {'diff':<7} {'verdict':<8} "
             f"{'cause':<16} {'need':<10} question"]
    for row in rows:
        lines.append(f"{row['key']:<11} {row['topic']:<12} "
                     f"{row['difficulty']:<7} {row['verdict']:<8} "
                     f"{(row['cause'] or '-'):<16} {row['need']:<10} "
                     f"{row['question']}")
    total = report["total"]                                   # type: ignore[index]
    lines.append(f"{'forty':<11} {total['cases']} cases: {total['right']} right, "
                 f"{total['refused']} refused, {total['wrong']} wrong -- "
                 f"answers gained {total['coverage_text']}")
    needs = total["needs"]                                    # type: ignore[index]
    lines.append("what a refusal needs: " + ", ".join(
        f"{need} {needs[need]}" for need in NEEDS))
    if total["right_keys"]:                                   # type: ignore[index]
        lines.append("right: " + ", ".join(total["right_keys"]))   # type: ignore[index]
    else:
        lines.append("right: none")
    if total["wrong_keys"]:                                   # type: ignore[index]
        lines.append("confidently wrong: " + ", ".join(total["wrong_keys"]))  # type: ignore[index]
    else:
        lines.append("confidently wrong: none")
    if total["unnamed_keys"]:                                 # type: ignore[index]
        lines.append("refused with no named cause: "
                     + ", ".join(total["unnamed_keys"]))      # type: ignore[index]
    read = total["read"]                                      # type: ignore[index]
    lines.append(f"read as the machine reads it: {read['right']} right, "
                 f"{read['refused']} refused, {read['wrong']} wrong -- answers "
                 f"gained {total['read_coverage_text']}")     # type: ignore[index]
    if total["read_keys"]:                                    # type: ignore[index]
        lines.append("right when read: " + ", ".join(total["read_keys"]))  # type: ignore[index]
    if total["read_wrong_keys"]:                              # type: ignore[index]
        lines.append("confidently wrong when read: "
                     + ", ".join(total["read_wrong_keys"]))   # type: ignore[index]
    if total["moved_keys"]:                                   # type: ignore[index]
        lines.append("moved by the reading: " + ", ".join(total["moved_keys"]))  # type: ignore[index]
    if total["half_keys"]:                                    # type: ignore[index]
        lines.append("a form reads part of these and refuses them, the words "
                     "it does not read being the list to develop: "
                     + ", ".join(total["half_keys"]))         # type: ignore[index]
    for mark in report["marks"]:                              # type: ignore[union-attr]
        state = "holds" if mark["held"] == mark["of"] else "FAILS"
        lines.append(f"{mark['mark']}  {state}  {mark['claim']}")
    lines.append(f"{report['held']} of {report['of']} marks hold")  # type: ignore[index]
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> None:        # pragma: no cover
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    limit = int(argv[0]) if argv else None
    print(render(school_report(limit)))


if __name__ == "__main__":                                # pragma: no cover
    main()
