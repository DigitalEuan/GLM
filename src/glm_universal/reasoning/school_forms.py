"""``glm_universal.reasoning.school_forms`` -- the school question forms.

Why this exists
---------------
The forty school questions of ``studies/SCHOOL_FORTY_STUDY.md`` were refused
almost one and all, and the reading back found why: not one of the machine's
operations was reached, although most of the questions are one exact step the
tree already holds -- a percent of a number, a mean speed, a force, a kinetic
energy, a wave's speed, Ohm's law, two resistors in parallel, a slope, a base-2
logarithm, a multiset permutation, a modulus.

The fault was in the **wiring and the presentation**.  The typed planner
(:mod:`glm_universal.runtime.semantic_plan`) holds the bridge from a phrasing to
an operation, and its frames read a question only in the shapes it declares.
The school forms are new shapes, so every one of them fell through.

This module declares the forms: for each one, the words that name the
operation, the slots it reads, and the exact computation.  A form is tried only
when its own words are present and its own slots are read, so no form guesses.
A form that runs and finds a precondition unmet refuses with the reason: a
triangle whose angles already exceed 180 degrees, two equal abscissas, a
logarithm that is not an exact power, a modulus that is not a perfect square.

The reading is exact: every number is an ``int`` or a
:class:`~fractions.Fraction`, no float is built (D7), and a value that is not
exact is refused rather than rounded.

A form answers only when it **consumes the whole question** (added 11 December
2026): its numbers, the words it declares reading, and the words that carry
nothing (:data:`_FILLER`).  A question with a word left over is a *half match*:
:func:`read` returns nothing for it and :func:`read_half` names the word, so the
planner refuses it and says which word it could not read.  Two of the forms are
laws the tree already states (:mod:`glm_universal.reasoning.physics_laws`), so a
speed and a force are computed in one place and not two.

*Created 11 December 2026 (the school fortnight: the forms the forty questions
needed, so the same forty presented the way the machine reads them are
answered).*

*Last altered 16 December 2026 (Phase 310: the indefinite-integral form --
 an integral of a polynomial in x without limits -- takes the exact
 antiderivative already used by the definite-integral form and states the
 constant of integration C; the form count moves from 21 to 22).*

*Last altered 16 December 2026 (Phase 309: spoken power phrases -- squared,
 cubed, to the fourth power and to the power N -- are normalised to caret
 powers by the shared expression reader, so the existing polynomial forms
 read them without a new form; the earlier behaviour and the forty supplied
 questions are unchanged).*

*Last altered 15 December 2026 (the seven open operation cases: like terms,
quadratic roots, a derivative, a definite integral, a sine limit, a
projectile's exact sine and a photon's declared rounding are declared as school
forms, so the same forty answer 25 as supplied and 26 as read).*

*Last altered 14 December 2026 (a mean speed says the units it was read in:
``150 m in 25 s`` is ``6 m/s``, where the form used to print ``6 km/h``).*
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, List, Optional, Tuple

from .physics_laws import LAWS as PHYSICS_LAWS, LawRefusal

__all__ = ["Form", "FORMS", "FORMS_BY_ID", "FormRefusal", "read", "read_half",
           "residue", "solve", "form_census", "render_value"]


class FormRefusal(ValueError):
    """A form that ran and found a precondition unmet."""


@dataclass(frozen=True)
class Form:
    """One school question form: its words, its slots and its computation.

    ``consumes`` is the second half of the declaration: the words the form
    reads besides the numbers.  A form answers only when every word of the
    question is either read (a number, one of these words, or the word a slot
    was read from) or one of :data:`_FILLER`'s.  A word left over refuses the
    question rather than being ignored (11 December 2026), so a half match is
    never an answer.
    """

    id: str
    says: str
    takes: Tuple[str, ...]
    answers: str
    consumes: Tuple[str, ...] = ()


FORMS: Tuple[Form, ...] = (
    Form("percent-of", "a percent of a number: p percent of n", ("a rate", "a number"),
         "n * p / 100",
         ("percent", "per", "cent", "percentage")),
    Form("third-angle", "the third angle of a triangle from two of them",
         ("two angles in degrees",), "180 - a - b",
         ("third", "angle", "angles", "triangle", "triangles", "degrees",
          "degree", "deg", "measure", "measures", "measuring", "measurement",
          "sum", "interior")),
    #  The speed law is declared once, in ``physics_laws``; this form is the
    #  same law read from a question rather than from named premises.
    Form("average-speed", PHYSICS_LAWS["speed"].says,
         PHYSICS_LAWS["speed"].takes, PHYSICS_LAWS["speed"].answers,
         ("average", "speed", "speeds", "fast", "car", "cars", "train",
          "trains", "bus", "cyclist", "runner", "object", "travels",
          "travel", "travelled", "traveled", "travelling", "traveling",
          "covers", "cover", "km", "kilometre", "kilometres", "kilometer",
          "kilometers", "m", "metre", "metres", "meter", "meters", "hour",
          "hours", "h", "minute", "minutes", "min", "second", "seconds",
          "s", "takes", "take", "journey")),
    Form("force", PHYSICS_LAWS["force"].says, PHYSICS_LAWS["force"].takes,
         PHYSICS_LAWS["force"].answers,
         ("net", "force", "forces", "newton", "newtons", "n", "mass",
          "masses", "kg", "kilogram", "kilograms", "object", "body",
          "particle", "accelerates", "accelerate", "accelerating", "acting",
          "acceleration", "m", "s")),
    Form("kinetic-energy", "a kinetic energy from a mass and a speed",
         ("a mass", "a speed"), "mass x speed^2 / 2",
         ("kinetic", "energy", "joule", "joules", "j", "mass", "kg",
          "kilogram", "kilograms", "object", "ball", "car", "body", "moving",
          "moves", "move", "speed", "m", "s")),
    Form("wave-speed", "a wave's speed from its frequency and wavelength",
         ("a frequency", "a wavelength"), "frequency x wavelength",
         ("wave", "waves", "speed", "frequency", "frequencies", "hz", "hertz",
          "wavelength", "wavelengths", "m", "metre", "metres", "meter",
          "meters")),
    Form("ohm-current", "a current from a voltage and a resistance",
         ("a voltage", "a resistance"), "voltage / resistance",
         ("ohm's", "ohms", "ohm", "law", "current", "flowing", "flows", "flow",
          "through", "resistor", "resistors", "connected", "across", "v",
          "volt", "volts", "battery", "supply", "source", "according",
          "ampere", "amperes")),
    Form("parallel-resistors", "two resistors in parallel",
         ("two resistances",), "r1 x r2 / (r1 + r2)",
         ("two", "three", "resistor", "resistors", "resistance", "resistances",
          "ohm", "ohms", "connected", "parallel", "equivalent", "total")),
    Form("slope", "the slope between two points",
         ("two abscissas", "two ordinates"), "(y2 - y1) / (x2 - x1)",
         ("slope", "gradient", "line", "lines", "passing", "passes",
          "through", "point", "points", "straight")),
    Form("log2", "a base-2 logarithm", ("a number",), "the k with 2^k = n",
         ("log", "log2", "base", "binary", "exponent")),
    Form("permutations", "a multiset permutation count",
         ("a word",), "n! / (each letter's count!)",
         ("permutation", "permutations", "distinct", "different", "arrangement",
          "arrangements", "letters", "letter", "word", "words", "made", "make",
          "using", "use", "all")),
    Form("modulus", "the modulus of a complex number a + bi",
         ("a real part", "an imaginary part"), "the square root of a^2 + b^2",
         ("modulus", "absolute", "z", "i", "complex", "number", "numbers")),
    Form("circle-area", "the area of a circle from its radius",
         ("a radius",), "pi x r^2, with pi kept exact",
         ("area", "circle", "radius", "cm", "centimetre", "centimetres",
          "centimeter", "centimeters", "m", "metre", "metres", "meter",
          "meters", "units", "square")),
    Form("right-triangle-sine", "the sine of an angle from the opposite and "
         "adjacent sides", ("two sides",), "opposite / the square root of "
         "a^2 + b^2",
         ("sin", "sine", "theta", "right", "angled", "angle", "triangle",
          "opposite", "adjacent", "side", "sides", "hypotenuse")),
    #  The seven operations the forty still needed (15 December 2026).
    Form("like-terms", "a polynomial expression simplified by collecting like "
         "terms", ("an expression in x",), "the polynomial in x, descending",
         ("simplify", "simplifying", "expand", "collect", "like", "terms",
          "expression", "expressions")),
    Form("quadratic-roots", "the roots of a quadratic expression in x equal "
         "to zero", ("a quadratic expression",), "the exact rational roots",
         ("find", "solve", "root", "roots", "x")),
    Form("derivative", "the derivative of a polynomial in x",
         ("a polynomial expression",), "the derivative polynomial in x",
         ("derivative", "derivatives", "differentiate", "f", "x")),
    Form("indefinite-integral", "an indefinite integral of a polynomial in x",
         ("a polynomial expression",),
         "the antiderivative polynomial in x plus the constant of integration C",
         ("integral", "integrals", "indefinite", "dx", "x")),
    Form("definite-integral", "a definite integral of a polynomial in x",
         ("two limits", "a polynomial expression"),
         "the antiderivative evaluated at the upper limit less the lower",
         ("integral", "integrals", "definite", "dx", "x")),
    Form("sine-limit", "the limit of sin(a*x)/(b*x) as x goes to zero",
         ("two coefficients", "a limit point"),
         "a / b by the declared identity sin(t)/t -> 1 at t = 0",
         ("limit", "limits", "value", "goes", "sin", "x")),
    Form("projectile-height", "the maximum height of a projectile from its "
         "speed, angle and gravity", ("a speed", "an angle", "a gravity"),
         "(speed * sin(angle))^2 / (2 * gravity), with the exact sine squared",
         ("projectile", "launched", "level", "ground", "angle", "angles",
          "degree", "degrees", "initial", "speed", "ignoring", "air",
          "resistance", "using", "g", "maximum", "height", "reached",
          "m", "s")),
    Form("photon-energy", "a photon's energy from its wavelength",
         ("a wavelength", "a Planck constant", "a speed of light"),
         "h*c/lambda, rounded to 3 significant figures by declared rounding",
         ("photon", "photons", "energy", "energies", "wavelength",
          "wavelengths", "nm", "nanometre", "nanometres", "nanometer",
          "nanometers", "micrometre", "micrometres", "micrometer",
          "micrometers", "m", "using", "planck's", "planck", "constant",
          "constants", "h", "j", "s", "c", "approximate", "approximately")),
)

#: The exact squared sines of the school angles whose value is rational, so a
#: projectile height stays an exact rational without a float (D7).  Declared
#: once, for angles in degrees (0 to 90); a question whose angle is not here
#: is refused by the form, not rounded.
SINE_SQUARED_DEGREES: dict = {
    Fraction(0): Fraction(0),
    Fraction(30): Fraction(1, 4),
    Fraction(45): Fraction(1, 2),
    Fraction(60): Fraction(3, 4),
    Fraction(90): Fraction(1),
}

#: The school constants the supplied photon question states, declared once
#: for the reading presentation that gives a wavelength and no constants.
_SCHOOL_CONSTANT_TEXTS: dict = {"h": "6.63e-34", "c": "3e8"}
SCHOOL_CONSTANTS: dict = {name: Fraction(text)
                         for name, text in _SCHOOL_CONSTANT_TEXTS.items()}

#: The photon's declared rounding: three significant figures, half away from
#: zero, by exact integer arithmetic.
PHOTON_SIGNIFICANT_DIGITS: int = 3

FORMS_BY_ID = {form.id: form for form in FORMS}

#: The words a form may leave unread: they carry nothing its computation uses.
#: A word not here, not in a form's own ``consumes``, not a number and not a
#: word a slot was read from is **left over**, and a form that leaves a word
#: over does not answer.
_FILLER = frozenset("""
    a an the this that these those it its their there here other
    what which whose who how many much when where why
    can could would should may might must will shall
    is are was were be been being has have had do does did
    of in on at to from by for with and or if as than then so
    find calculate work out give tell me show compute evaluate
    value answer result total entire
""".split())

_TOKEN = re.compile(r"[a-z][a-z'\u2019]*|\d[\d/.]*(?:e[+-]?\d+)?%?")


def _tokens(text: str) -> Tuple[str, ...]:
    """The words and numbers a question is made of, lower-cased."""
    return tuple(_TOKEN.findall(text.lower()))


def residue(form_id: str, text: str,
            words: Tuple[str, ...] = ()) -> Tuple[str, ...]:
    """The words a form would leave unread, in the order the question says them."""
    form = FORMS_BY_ID[form_id]
    read = set(form.consumes) | _FILLER | {"the", "a", "an"}
    for word in words:
        read.update(_tokens(str(word)))
    left: List[str] = []
    for token in _tokens(text):
        if token in read or token[:1].isdigit():
            continue
        left.append(token)
    return tuple(left)

_NUM_BARE = r"-?\d+(?:/\d+)?(?:\.\d+)?"
_NUM = rf"({_NUM_BARE})"


def render_value(value: Fraction) -> str:
    """A rational as the answer key writes it: an integer, else a round decimal."""
    if value.denominator == 1:
        return str(value.numerator)
    denominator, twos, fives = value.denominator, 0, 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator != 1:
        return f"{value.numerator}/{value.denominator}"
    places = max(twos, fives)
    scaled = abs(value) * 10 ** places
    whole, part = divmod(scaled.numerator // scaled.denominator, 10 ** places)
    sign = "-" if value < 0 else ""
    text = f"{whole}.{part:0{places}d}".rstrip("0").rstrip(".")
    return sign + text


def _number(text: str) -> Fraction:
    """An exact rational from the digits written, or a refusal."""
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        raise FormRefusal(f"{text!r} is not a number this reading takes") from None


def _unit_symbol(word: str) -> Optional[str]:
    """The symbol of the unit a slot word carries, or ``None``.

    The units are the declared exact table of
    :data:`glm_universal.runtime.semantic_plan.UNITS` -- one definition per
    unit (D21) -- and the symbol is that unit's first alias.
    """
    from ..runtime.semantic_plan import unit_named
    for token in reversed(_tokens(str(word))):
        unit = unit_named(token)
        if unit is not None:
            return unit.aliases[0] if unit.aliases else unit.name
    return None


def _rate_unit(words: Tuple[str, ...]) -> str:
    """A mean speed's unit from the two slots it was read from, or ``""``.

    ``("150 m", "25 s")`` gives ``"m/s"``.  A slot with no unit word read
    gives no unit word back, so the answer never states a unit the question
    did not give.
    """
    if len(words) < 2:
        return ""
    distance, time = _unit_symbol(words[0]), _unit_symbol(words[1])
    if distance is None or time is None:
        return ""
    return f"{distance}/{time}"


# -- the readers -------------------------------------------------------------
# Each returns ``(args, words)`` or ``None``.  ``words`` is the text each slot
# was read from, kept so an answer can say where its numbers came from.

def _read_percent(t: str):
    m = re.search(rf"{_NUM}\s*(?:%|percent)\s*of\s*{_NUM}", t)
    if not m:
        return None
    return ((_number(m.group(1)), _number(m.group(2))),
            (m.group(1), m.group(2)))


def _read_third_angle(t: str):
    if "third angle" not in t and "angle left" not in t:
        return None
    found = re.findall(rf"{_NUM}\s*(?:degrees|degree|deg)\b", t)
    if len(found) < 2:
        return None
    a, b = _number(found[0]), _number(found[1])
    return ((a, b), (found[0], found[1]))


def _read_average_speed(t: str):
    if "speed" not in t and "how fast" not in t:
        return None
    m = re.search(rf"{_NUM}\s*(km|kilometres|kilometers|m|metres|meters)\s*in\s*"
                  rf"{_NUM}\s*(hours?|h|minutes?|min|seconds?|s)\b", t)
    if not m:
        return None
    distance, time = _number(m.group(1)), _number(m.group(3))
    #  Each slot keeps the unit word it was read with, so the answer says the
    #  units the question gave and never a unit of its own choosing.
    return ((distance, time),
            (f"{m.group(1)} {m.group(2)}", f"{m.group(3)} {m.group(4)}"))


def _read_force(t: str):
    if "force" not in t:
        return None
    m = re.search(rf"{_NUM}\s*(?:kg|kilograms?)\b.*?accelerat\w*\s*(?:at\s*)?"
                  rf"{_NUM}", t)
    if not m:
        return None
    return ((_number(m.group(1)), _number(m.group(2))), (m.group(1), m.group(2)))


def _read_kinetic_energy(t: str):
    if "kinetic energy" not in t:
        return None
    m = re.search(rf"{_NUM}\s*(?:kg|kilograms?)\b.*?(?:at|moving at|speed)\s*"
                  rf"{_NUM}\s*m/s", t)
    if not m:
        return None
    return ((_number(m.group(1)), _number(m.group(2))), (m.group(1), m.group(2)))


def _read_wave_speed(t: str):
    if "frequency" not in t or "wavelength" not in t:
        return None
    m = re.search(rf"frequency\s*(?:of|is|=)?\s*{_NUM}\s*(?:hz|hertz)\b", t)
    n = re.search(rf"wavelength\s*(?:of|is|=)?\s*{_NUM}\s*m\b", t)
    if not m or not n:
        return None
    return ((_number(m.group(1)), _number(n.group(1))),
            (m.group(1), n.group(1)))


def _read_ohm_current(t: str):
    if "current" not in t:
        return None
    m = re.search(rf"{_NUM}\s*(?:ohms?|Ω)\b.*?{_NUM}\s*(?:v|volts?)\b", t)
    if not m:
        return None
    return ((_number(m.group(2)), _number(m.group(1))), (m.group(2), m.group(1)))


def _read_parallel_resistors(t: str):
    if "parallel" not in t:
        return None
    m = re.search(rf"{_NUM}\s*(?:ohms?|Ω)\b.*?{_NUM}\s*(?:ohms?|Ω)\b", t)
    if not m:
        return None
    return ((_number(m.group(1)), _number(m.group(2))), (m.group(1), m.group(2)))


def _read_slope(t: str):
    if "slope" not in t:
        return None
    m = re.search(rf"\(\s*{_NUM}\s*,\s*{_NUM}\s*\)\s*and\s*"
                  rf"\(\s*{_NUM}\s*,\s*{_NUM}\s*\)", t)
    if not m:
        return None
    x1, y1, x2, y2 = (_number(m.group(i)) for i in range(1, 5))
    return ((x1, y1, x2, y2), tuple(m.group(i) for i in range(1, 5)))


def _read_log2(t: str):
    if "log" not in t:
        return None
    m = re.search(rf"log\s*(?:base\s*2|_?2|₂)\s*\(?\s*{_NUM}\s*\)?", t) \
        or re.search(rf"log\s*\(?\s*{_NUM}\s*\)?\s*(?:to the base|base)\s*2", t)
    if not m:
        return None
    return ((_number(m.group(1)),), (m.group(1),))


def _read_permutations(t: str):
    """The word whose letters are permuted.

    Read from ``letters of`` first and from ``the word`` second, because the
    earlier round's reader took the first ``of`` in *permutations of the
    letters of STATISTICS* -- the word ``the`` -- and answered ``3! = 6``.  A
    wrong answer is worse than a refusal, so the reading is the narrow one and
    a question that names no word reads as nothing.
    """
    if "permutation" not in t:
        return None
    m = re.search(r"letters\s+of\s+(?:the\s+word\s+)?[\"']?([a-z]{2,})[\"']?", t) \
        or re.search(r"(?:the\s+)?word\s+[\"']?([a-z]{2,})[\"']?", t)
    if not m:
        return None
    return ((m.group(1).upper(),), (m.group(1),))


def _read_circle_area(t: str):
    if "area" not in t or "circle" not in t:
        return None
    m = re.search(rf"radius\s*(?:of|=|is)?\s*{_NUM}", t)
    if not m:
        return None
    return ((_number(m.group(1)),), (m.group(1),))


def _read_right_triangle_sine(t: str):
    if "sin" not in t or "opposite" not in t or "adjacent" not in t:
        return None
    m = re.search(rf"opposite\s*(?:side\s*)?(?:is|of|=)?\s*{_NUM}", t)
    n = re.search(rf"adjacent\s*(?:side\s*)?(?:is|of|=)?\s*{_NUM}", t)
    if not m or not n:
        return None
    return ((_number(m.group(1)), _number(n.group(1))),
            (m.group(1), n.group(1)))


def _read_modulus(t: str):
    if "modulus" not in t and "absolute value" not in t:
        return None
    m = re.search(rf"{_NUM}\s*\+\s*{_NUM}\s*\*?\s*i\b", t)
    if not m:
        return None
    return ((_number(m.group(1)), _number(m.group(2))), (m.group(1), m.group(2)))


_ORDINAL_POWERS = {
    "first": "1", "second": "2", "third": "3", "fourth": "4",
    "fifth": "5", "sixth": "6", "seventh": "7", "eighth": "8",
    "ninth": "9", "tenth": "10",
}


def _clean_expression(text: str) -> str:
    """An expression as a question writes it, with spoken powers as carets."""
    expression = text.strip().strip("?. ").strip()
    expression = re.sub(r"\bto\s+the\s+power\s+(\d+)\b", r"^\1",
                        expression, flags=re.IGNORECASE)
    expression = re.sub(r"\bto\s+the\s+(\d+)(?:st|nd|rd|th)?\s+power\b",
                        r"^\1", expression, flags=re.IGNORECASE)
    expression = re.sub(
        r"\bto\s+the\s+(first|second|third|fourth|fifth|sixth|seventh|"
        r"eighth|ninth|tenth)\s+power\b",
        lambda match: "^" + _ORDINAL_POWERS[match.group(1).lower()],
        expression, flags=re.IGNORECASE)
    expression = re.sub(r"\bsquared\b", "^2", expression, flags=re.IGNORECASE)
    expression = re.sub(r"\bcubed\b", "^3", expression, flags=re.IGNORECASE)
    return re.sub(r"\s*\^\s*", "^", expression)


def _read_like_terms(t: str):
    if not any(word in t for word in ("simplify", "expand", "collect")):
        return None
    m = re.search(r"(?:simplify|expanding|expand|collect(?:ing)?(?:\s+like\s+"
                  r"terms)?)\s*(?:the\s+)?(?:expression\s*)?:?\s*(.+)$",
                  t)
    if not m:
        return None
    raw = m.group(1).strip()
    expression = _clean_expression(m.group(1))
    if not expression or not any(ch.isdigit() or ch == "x"
                                  for ch in expression):
        return None
    return ((expression,), (raw,))


def _read_quadratic_roots(t: str):
    if "root" not in t and "solve" not in t:
        return None
    #  The optional phrases let the supplied wording be read as a half match:
    #  the form reads the equation, and leaves 'quadratic' and 'equation' over,
    #  so the second presentation is still the one that answers it.
    m = re.search(r"(?:roots?\s+of|solve(?:\s+for\s+x)?\s*:?)\s+"
                  r"(?:the\s+)?(?:quadratic\s+)?(?:equation\s+)?"
                  r"(.+?)\s*=\s*0\b", t)
    if not m:
        return None
    expression = _clean_expression(m.group(1))
    if not expression:
        return None
    if "x^2" not in expression.replace(" ", "") and "quadratic" not in t:
        return None
    return ((expression,), (m.group(1).strip(),))


def _read_derivative(t: str):
    if "derivative" not in t and "differentiate" not in t:
        return None
    m = re.search(r"(?:the\s+)?derivative\s+(?:of\s+)?"
                  r"(?:[a-z]\s*\(\s*x\s*\)\s*=\s*)?(.+)$", t)
    if not m:
        return None
    raw = m.group(1).strip()
    expression = _clean_expression(m.group(1))
    if not expression or not any(ch.isdigit() or ch == "x"
                                  for ch in expression):
        return None
    return ((expression,), (raw,))


def _read_indefinite_integral(t: str):
    if "integral" not in t or re.search(r"\bdefinite\b", t):
        return None
    if re.search(r"\bintegral\s+from\b", t):
        return None
    t = t.strip().rstrip("?. ").strip()
    m = re.search(r"\bintegral\s+of\s+(.+?)(?:\s+dx)?$", t)
    if not m:
        return None
    raw = m.group(1).strip()
    expression = _strip_parens(_clean_expression(raw))
    if not expression:
        return None
    return ((expression,), (raw,))


def _read_definite_integral(t: str):
    if "integral" not in t:
        return None
    t = t.strip().rstrip("?. ").strip()
    m = re.search(rf"integral\s+from\s+({_NUM_BARE})\s+to\s+({_NUM_BARE})\s+"
                  rf"of\s+(.+?)(?:\s+dx)?$", t)
    if not m:
        return None
    expression = _clean_expression(m.group(3))
    expression = _strip_parens(expression)
    if not expression:
        return None
    lower, upper = _number(m.group(1)), _number(m.group(2))
    return ((lower, upper, expression),
            (m.group(1), m.group(2), m.group(3).strip()))


def _strip_parens(text: str) -> str:
    """Remove one balanced pair of outer parentheses, when there is one."""
    value = text.strip()
    while len(value) >= 2 and value.startswith("(") and value.endswith(")"):
        depth = 0
        balanced = True
        for index, char in enumerate(value):
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
            if depth == 0 and index < len(value) - 1:
                balanced = False
                break
        if not balanced:
            break
        value = value[1:-1].strip()
    return value


def _read_sine_limit(t: str):
    if "limit" not in t or "sin" not in t:
        return None
    sin_part = (r"sin\s*\(\s*(?:(?P<num>" + _NUM_BARE
                + r")\s*\*?\s*)?x\s*\)\s*/\s*")
    denominator = (r"(?:\(\s*)?(?:(?P<den>" + _NUM_BARE
                   + r")\s*\*?\s*)?x\s*\)?")
    m = re.search(rf"limit\s+as\s+x\s+goes\s+to\s+(?P<point>"
                  rf"{_NUM_BARE})\s+of\s+{sin_part}{denominator}", t)
    second = re.search(rf"limit\s+of\s+{sin_part}{denominator}\s+"
                       rf"as\s+x\s+goes\s+to\s+(?P<point>"
                       rf"{_NUM_BARE})", t)
    found = m or second
    if not found:
        return None
    numerator = found.group("num") or "1"
    ratio = found.group("den") or "1"
    point = found.group("point")
    return ((_number(numerator), _number(ratio), _number(point)),
            (numerator, ratio, point))


def _read_projectile_height(t: str):
    if "projectile" not in t or "height" not in t:
        return None
    angle = re.search(rf"({_NUM_BARE})\s*degrees?\b", t)
    speed = (re.search(rf"speed\s*(?:of|is|=)?\s*({_NUM_BARE})\s*m/s(?!\s*\^)", t)
             or re.search(rf"({_NUM_BARE})\s*m/s(?!\s*\^)", t))
    gravity = re.search(rf"\bg\s*(?:=|is)\s*({_NUM_BARE})\s*m/s\s*(?:\^2|2|²)",
                        t)
    if angle is None or speed is None or gravity is None:
        return None
    return ((_number(speed.group(1)), _number(angle.group(1)),
             _number(gravity.group(1))),
            (speed.group(1), angle.group(1), gravity.group(1)))


def _read_photon_energy(t: str):
    if "photon" not in t or "energy" not in t or "wavelength" not in t:
        return None
    exact_num = r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?"
    m = re.search(rf"wavelength\s*(?:of|is|=)?\s*({exact_num})\s*"
                  rf"(nm|nanometres?|nanometers?|micrometres?|micrometers?|um|m)\b",
                  t)
    if not m:
        return None
    h_match = re.search(rf"\bh\s*=\s*({exact_num})", t)
    c_match = re.search(rf"\bc\s*=\s*({exact_num})", t)
    h_text = h_match.group(1) if h_match else _SCHOOL_CONSTANT_TEXTS["h"]
    c_text = c_match.group(1) if c_match else _SCHOOL_CONSTANT_TEXTS["c"]
    if h_match is None:
        h_value = SCHOOL_CONSTANTS["h"]
    else:
        h_value = _number(h_text)
    if c_match is None:
        c_value = SCHOOL_CONSTANTS["c"]
    else:
        c_value = _number(c_text)
    unit = m.group(2)
    scale = {
        "nm": Fraction(1, 10 ** 9),
        "nanometre": Fraction(1, 10 ** 9),
        "nanometres": Fraction(1, 10 ** 9),
        "nanometer": Fraction(1, 10 ** 9),
        "nanometers": Fraction(1, 10 ** 9),
        "um": Fraction(1, 10 ** 6),
        "micrometre": Fraction(1, 10 ** 6),
        "micrometres": Fraction(1, 10 ** 6),
        "micrometer": Fraction(1, 10 ** 6),
        "micrometers": Fraction(1, 10 ** 6),
        "m": Fraction(1),
    }[unit]
    wavelength = _number(m.group(1)) * scale
    return ((h_value, c_value, wavelength), (h_text, c_text, m.group(1)))


_READERS: Tuple[Tuple[str, Callable[[str], Optional[Tuple[Tuple[object, ...], Tuple[str, ...]]]]], ...] = (
    ("percent-of", _read_percent),
    ("third-angle", _read_third_angle),
    ("average-speed", _read_average_speed),
    ("force", _read_force),
    ("kinetic-energy", _read_kinetic_energy),
    ("wave-speed", _read_wave_speed),
    ("ohm-current", _read_ohm_current),
    ("parallel-resistors", _read_parallel_resistors),
    ("slope", _read_slope),
    ("log2", _read_log2),
    ("permutations", _read_permutations),
    ("modulus", _read_modulus),
    ("circle-area", _read_circle_area),
    ("right-triangle-sine", _read_right_triangle_sine),
    ("like-terms", _read_like_terms),
    ("quadratic-roots", _read_quadratic_roots),
    ("derivative", _read_derivative),
    ("indefinite-integral", _read_indefinite_integral),
    ("definite-integral", _read_definite_integral),
    ("sine-limit", _read_sine_limit),
    ("projectile-height", _read_projectile_height),
    ("photon-energy", _read_photon_energy),
)


def _match(text: str) -> Tuple[Optional[Tuple[str, Tuple[Fraction, ...], Tuple[str, ...]]],
                              Optional[Tuple[str, Tuple[str, ...]]]]:
    """``(the full match, the first half match)`` -- at most one of them set.

    A full match consumes the whole question.  A **half match** is a form whose
    own words and own slots are there while other words of the question are
    not read by it (11 December 2026); it is reported, never answered, because
    answering it would answer a question nobody asked.
    """
    low = " ".join((text or "").lower().split())
    half: Optional[Tuple[str, Tuple[str, ...]]] = None
    for form_id, reader in _READERS:
        got = reader(low)
        if got is None:
            continue
        values, words = got
        left = residue(form_id, low, tuple(words))
        if not left:
            return (form_id, tuple(values), tuple(words)), None
        if half is None:
            half = (form_id, left)
    return None, half


def read(text: str) -> Optional[Tuple[str, Tuple[Fraction, ...], Tuple[str, ...]]]:
    """``(form id, values, the words each was read from)``, or ``None``.

    A form is read only when its own words are present, its own slots are
    grounded, **and every other word of the question is one it reads**.  A
    question that names a force but gives no mass reads as nothing and falls
    through to the rest of the planner; a question whose half is read and half
    is not is a half match (:func:`read_half`) and is refused, not answered.
    """
    return _match(text)[0]


def read_half(text: str) -> Optional[Tuple[str, Tuple[str, ...]]]:
    """``(form id, the words it would leave unread)``, or ``None``."""
    return _match(text)[1]


# -- the computations --------------------------------------------------------

def _log2(value: Fraction) -> Fraction:
    if value <= 0:
        raise FormRefusal(f"a base-2 logarithm is defined for positive numbers, "
                          f"and {value} is not one")
    if value.denominator != 1:
        raise FormRefusal(f"{render_value(value)} is not an exact power of 2, so "
                          f"its base-2 logarithm is not an integer this form "
                          f"answers")
    n, k = value.numerator, 0
    while n % 2 == 0:
        n //= 2
        k += 1
    if n != 1:
        raise FormRefusal(f"{value.numerator} is not a power of 2, so its base-2 "
                          f"logarithm is not an integer")
    return Fraction(k)


def _modulus(a: Fraction, b: Fraction) -> Fraction:
    square = a * a + b * b
    root = _integer_root(square)
    if root is None:
        raise FormRefusal(f"a^2 + b^2 = {render_value(square)}, whose square root "
                          f"is not exact, so the modulus is not a rational this "
                          f"form answers")
    return root


def _integer_root(value: Fraction) -> Optional[Fraction]:
    """The exact square root of a non-negative rational, or ``None``."""
    if value < 0:
        return None
    top, bottom = value.numerator, value.denominator
    rtop, rbottom = _isqrt_exact(top), _isqrt_exact(bottom)
    if rtop is None or rbottom is None:
        return None
    return Fraction(rtop, rbottom)


def _isqrt_exact(n: int) -> Optional[int]:
    """The exact integer square root, or ``None``.  Integer arithmetic only."""
    if n < 0:
        return None
    import math
    root = math.isqrt(n)
    return root if root * root == n else None


def _factorial(n: int) -> int:
    total = 1
    for k in range(2, n + 1):
        total *= k
    return total


def _permutations(word: str) -> int:
    counts: dict = {}
    for letter in word:
        counts[letter] = counts.get(letter, 0) + 1
    total = _factorial(len(word))
    for count in counts.values():
        total //= _factorial(count)
    return total


def _law_value(law_id: str, *values: Fraction) -> Fraction:
    """One law's exact value, its refusal turned into a form refusal."""
    try:
        return PHYSICS_LAWS[law_id].value(*values)
    except LawRefusal as refusal:
        raise FormRefusal(str(refusal)) from None


def _polynomial(expression: str, var: str = "x") -> dict:
    """The exact coefficients ``{power: Fraction}`` of a polynomial in ``x``.

    The symbolic layer's own reader parses the expression (D21); a denominator
    that names a variable, or an atom or variable other than ``x``, refuses.
    """
    from . import symbolic as symbolic_reader
    text = str(expression).strip()
    try:
        rf = symbolic_reader.parse(text)
    except symbolic_reader.SymbolicError as error:
        raise FormRefusal(
            f"{text!r} is not a polynomial in {var}: {error}") from None
    if not rf.den.is_const():
        raise FormRefusal(
            f"{text!r} is not a polynomial in {var}: its denominator depends "
            f"on a variable")
    denominator = rf.den.const_value()
    if denominator is None or denominator == 0:   # pragma: no cover
        raise FormRefusal(f"{text!r} has a zero denominator")
    terms = rf.num.t
    if any(name != var for monomial in terms for name, _power in monomial):
        names = ", ".join(sorted({name for monomial in terms
                                  for name, _power in monomial
                                  if name != var}))
        raise FormRefusal(
            f"{text!r} is not a polynomial in {var} alone; it names {names}")
    coeffs: dict = {}
    for monomial, coefficient in terms.items():
        power = dict(monomial).get(var, 0)
        coeffs[power] = coeffs.get(power, Fraction(0)) + coefficient / denominator
    coeffs = {power: value for power, value in coeffs.items() if value != 0}
    return coeffs or {0: Fraction(0)}


def _poly_text(coeffs: dict, var: str = "x") -> str:
    """A polynomial as the school answer key writes it: ``11x - 8``."""
    items = [(power, value) for power, value in sorted(coeffs.items(),
                                                       reverse=True)
             if value != 0]
    if not items:
        return "0"
    out: List[str] = []
    for index, (power, value) in enumerate(items):
        negative = value < 0
        size = abs(value)
        if power == 0:
            body = render_value(size)
        else:
            if size == 1:
                coefficient = ""
            else:
                text = render_value(size)
                coefficient = f"({text})" if "/" in text else text
            body = f"{coefficient}{var}" + (f"^{power}" if power != 1 else "")
        if index == 0:
            out.append(("-" if negative else "") + body)
        else:
            out.append((" - " if negative else " + ") + body)
    return "".join(out)


def _poly_derivative(coeffs: dict) -> dict:
    out = {power - 1: value * power for power, value in coeffs.items()
           if power > 0}
    return out or {0: Fraction(0)}


def _poly_integral(coeffs: dict) -> dict:
    return {power + 1: value / (power + 1)
            for power, value in coeffs.items()}


def _poly_eval(coeffs: dict, point: Fraction) -> Fraction:
    if not coeffs:
        return Fraction(0)
    top = max(coeffs)
    value = Fraction(0)
    for power in range(top, -1, -1):
        value = value * point + coeffs.get(power, Fraction(0))
    return value


def _round_significant(value: Fraction, digits: int = 3) -> str:
    """``value`` rounded to ``digits`` significant figures, half away from zero.

    Exact integer arithmetic only (D7): the mantissa is scaled by a power of
    ten and rounded by an integer comparison with one half.
    """
    if value == 0:
        return "0"
    negative = value < 0
    magnitude = abs(value)
    exponent = 0
    mantissa = magnitude
    ten = Fraction(10)
    while mantissa >= ten:
        mantissa /= ten
        exponent += 1
    while mantissa < 1:
        mantissa *= ten
        exponent -= 1
    scaled = mantissa * (10 ** (digits - 1))
    whole = scaled.numerator // scaled.denominator
    fraction = scaled - whole
    rounded = whole + 1 if fraction >= Fraction(1, 2) else whole
    if rounded >= 10 ** digits:
        rounded //= 10
        exponent += 1
    text = str(rounded).zfill(digits)
    body = text[0] + "." + text[1:] if len(text) > 1 else text
    if exponent:
        body = f"{body}e{exponent}"
    return ("-" if negative else "") + body


def solve(form_id: str, *values: Fraction,
          words: Tuple[str, ...] = ()) -> Tuple[str, str]:
    """The exact value and the answer text of one form, or :class:`FormRefusal`.

    ``words`` are the words each slot was read from, when the caller has them;
    a form whose answer carries a unit (a mean speed) takes the unit from
    there instead of stating one of its own.
    """
    form = FORMS_BY_ID.get(form_id)
    if form is None:                                   # pragma: no cover
        raise FormRefusal(f"no school form named {form_id!r}")
    if form_id == "percent-of":
        rate, number = values
        answer = rate * number / 100
        said = f"{render_value(rate)}% of {render_value(number)} = {render_value(answer)}"
    elif form_id == "third-angle":
        a, b = values
        answer = 180 - a - b
        if answer <= 0:
            raise FormRefusal(f"{render_value(a)} and {render_value(b)} degrees "
                              f"already leave {render_value(answer)} degrees, so no "
                              f"triangle has that third angle")
        said = (f"180 - {render_value(a)} - {render_value(b)} = "
                f"{render_value(answer)} degrees")
    elif form_id == "average-speed":
        distance, time = values
        answer = _law_value("speed", distance, time)
        unit = _rate_unit(words)
        said = (f"{render_value(distance)} / {render_value(time)} = "
                f"{render_value(answer)}" + (f" {unit}" if unit else ""))
    elif form_id == "force":
        mass, acceleration = values
        answer = _law_value("force", mass, acceleration)
        said = (f"{render_value(mass)} kg x {render_value(acceleration)} m/s^2 = "
                f"{render_value(answer)} N")
    elif form_id == "kinetic-energy":
        mass, speed = values
        answer = mass * speed * speed / 2
        said = (f"{render_value(mass)} x {render_value(speed)}^2 / 2 = "
                f"{render_value(answer)} J")
    elif form_id == "wave-speed":
        frequency, wavelength = values
        answer = frequency * wavelength
        said = (f"{render_value(frequency)} Hz x {render_value(wavelength)} m = "
                f"{render_value(answer)} m/s")
    elif form_id == "ohm-current":
        voltage, resistance = values
        if resistance == 0:
            raise FormRefusal("a current through 0 ohms is not defined")
        answer = voltage / resistance
        said = (f"{render_value(voltage)} V / {render_value(resistance)} ohm = "
                f"{render_value(answer)} A")
    elif form_id == "parallel-resistors":
        first, second = values
        if first + second == 0:
            raise FormRefusal("two resistances summing to 0 have no parallel value")
        answer = first * second / (first + second)
        said = (f"{render_value(first)} x {render_value(second)} / "
                f"({render_value(first)} + {render_value(second)}) = "
                f"{render_value(answer)} ohm")
    elif form_id == "slope":
        x1, y1, x2, y2 = values
        if x2 == x1:
            raise FormRefusal("the two abscissas are equal, so the line is vertical "
                              "and its slope is not defined")
        answer = (y2 - y1) / (x2 - x1)
        said = (f"({render_value(y2)} - {render_value(y1)}) / "
                f"({render_value(x2)} - {render_value(x1)}) = {render_value(answer)}")
    elif form_id == "log2":
        answer = _log2(values[0])
        said = f"2^{render_value(answer)} = {render_value(values[0])}"
    elif form_id == "permutations":
        word = str(values[0])
        count = _permutations(word)
        answer = Fraction(count)
        counts: dict = {}
        for letter in word:
            counts[letter] = counts.get(letter, 0) + 1
        parts = " x ".join(f"{c}!" for _letter, c in sorted(counts.items())
                           if c > 1)
        said = (f"{len(word)}! / ({parts}) = {count}" if parts
                else f"{len(word)}! = {count}")
    elif form_id == "circle-area":
        radius = values[0]
        square = radius * radius
        exact = f"{render_value(square)}*pi"
        said = (f"pi x {render_value(radius)}^2 = {exact} square units, with pi "
                f"kept exact and not expanded")
        return exact, f"{said} [exact, by the school form {form.id}: " \
                      f"{form.answers}]"
    elif form_id == "right-triangle-sine":
        opposite, adjacent = values
        hypotenuse = _modulus(opposite, adjacent)
        if hypotenuse == 0:
            raise FormRefusal("a triangle with two sides 0 has no angle")
        ratio = opposite / hypotenuse
        answer = (f"{ratio.numerator}/{ratio.denominator}"
                  if ratio.denominator != 1 else str(ratio.numerator))
        decimal = render_value(ratio)
        said = (f"sin(theta) = {render_value(opposite)} / {render_value(hypotenuse)} "
                f"= {answer}"
                + (f", which is {decimal}" if decimal != answer else ""))
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "modulus":
        a, b = values
        answer = _modulus(a, b)
        said = (f"|{render_value(a)} + {render_value(b)}i| = "
                f"{render_value(answer)}")
    elif form_id == "like-terms":
        coeffs = _polynomial(str(values[0]))
        answer = _poly_text(coeffs)
        said = f"{values[0]} = {answer}"
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "quadratic-roots":
        coeffs = _polynomial(str(values[0]))
        a = coeffs.get(2, Fraction(0))
        b = coeffs.get(1, Fraction(0))
        c = coeffs.get(0, Fraction(0))
        if a == 0:
            raise FormRefusal(f"{values[0]} = 0 is not quadratic: the "
                              f"coefficient of x^2 is 0")
        discriminant = b * b - 4 * a * c
        root = _integer_root(discriminant)
        if root is None:
            raise FormRefusal(
                f"the discriminant {render_value(discriminant)} is not the "
                f"square of a rational, so the roots are not rational this "
                f"form answers")
        roots = sorted({(-b - root) / (2 * a), (-b + root) / (2 * a)})
        answer = ", ".join(f"x = {render_value(item)}" for item in roots)
        said = (f"b^2 - 4ac = {render_value(discriminant)}; the roots are "
                f"{answer}")
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "derivative":
        coeffs = _polynomial(str(values[0]))
        answer = _poly_text(_poly_derivative(coeffs))
        said = f"d/dx ({values[0]}) = {answer}"
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "indefinite-integral":
        coeffs = _polynomial(str(values[0]))
        antiderivative = _poly_integral(coeffs)
        poly = _poly_text(antiderivative)
        answer = "C" if poly == "0" else f"{poly} + C"
        said = f"integral of ({values[0]}) dx = {answer}"
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "definite-integral":
        lower, upper, expression = values
        coeffs = _polynomial(str(expression))
        antiderivative = _poly_integral(coeffs)
        at_upper = _poly_eval(antiderivative, Fraction(upper))
        at_lower = _poly_eval(antiderivative, Fraction(lower))
        answer_value = at_upper - at_lower
        answer = render_value(answer_value)
        said = (f"F({render_value(Fraction(upper))}) - "
                f"F({render_value(Fraction(lower))}) = {answer}")
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "sine-limit":
        numerator, denominator, point = values
        if Fraction(point) != 0:
            raise FormRefusal(
                f"the declared identity sin(t)/t -> 1 holds at t = 0, and "
                f"this limit is at {render_value(Fraction(point))}")
        if denominator == 0:
            raise FormRefusal("sin(a*x)/(b*x) has b = 0, so the quotient is "
                              "not defined")
        answer_value = Fraction(numerator) / Fraction(denominator)
        answer = render_value(answer_value)
        top = ("sin(x)" if Fraction(numerator) == 1 else
               f"sin({render_value(Fraction(numerator))}x)")
        bottom = ("x" if Fraction(denominator) == 1 else
                  f"({render_value(Fraction(denominator))}x)")
        said = (f"{top}/{bottom} -> {answer} as "
                f"x -> 0, by the declared identity sin(t)/t -> 1 at t = 0")
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "projectile-height":
        speed, angle, gravity = values
        sine_squared = SINE_SQUARED_DEGREES.get(Fraction(angle))
        if sine_squared is None:
            raise FormRefusal(
                f"sin^2({render_value(Fraction(angle))} degrees) is not "
                f"declared exact, so the height would not be exact")
        if gravity == 0:
            raise FormRefusal("a projectile with g = 0 has no finite maximum "
                              "height under this law")
        answer_value = Fraction(speed) ** 2 * sine_squared / (2 * Fraction(gravity))
        answer = render_value(answer_value)
        said = (f"({render_value(Fraction(speed))} * sin({render_value(Fraction(angle))} "
                f"degrees))^2 / (2 * {render_value(Fraction(gravity))}) = "
                f"{answer} m")
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    elif form_id == "photon-energy":
        h_value, c_value, wavelength = values
        if wavelength == 0:
            raise FormRefusal("a photon with wavelength 0 has no finite energy")
        energy = Fraction(h_value) * Fraction(c_value) / Fraction(wavelength)
        answer = _round_significant(energy, PHOTON_SIGNIFICANT_DIGITS)
        said = (f"E = h*c/lambda = {answer} J, rounded from the exact "
                f"rational energy to {PHOTON_SIGNIFICANT_DIGITS} significant "
                f"figures by the declared school rounding")
        return answer, f"{said} [exact, by the school form {form.id}: " \
                       f"{form.answers}]"
    else:                                              # pragma: no cover
        raise FormRefusal(f"no computation for {form_id!r}")
    return render_value(answer), f"{said} [exact, by the school form {form.id}: " \
                                 f"{form.answers}]"


def form_census() -> List[dict]:
    """Every form, what it reads and what it computes."""
    return [{"id": f.id, "says": f.says, "takes": list(f.takes),
             "answers": f.answers} for f in FORMS]
