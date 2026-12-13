"""``glm_universal.engineering.speak`` -- asking the GLM in engineering terms.

*Last altered 13 December 2026 (Phase 237): the ``phasor`` frame -- exact AC
power from an impedance or from a stated phase, with ``PHASE_NOT_QUARTER_TURN``
and ``PHASE_NOT_EXACT`` carried by name, and :func:`answer` taking the frame
tuple it reads, so a measurement can ask the surface as it was without one
frame.  Phase 236: the ``line`` frame, its two refusals carried by the names
``smith`` declares, and its question set (:data:`LINE_QUESTIONS`) scored by
:func:`line_surface`.  Earlier: 31 October
2026 (repository check) restored the ``domains`` frame as the first of the
frames -- the frame of the domain wheels and of Phase 170's declared contexts
(*across domains where ...*), which the engineering surface read before the
reorganisation (``runtime/toolbox.py`` still describes "the ten engineering
frames"; the code is
:func:`glm_universal.engineering.domains.frame_domains`).  It reads only a
question that ends *across domains* or *across domains where ...*, which no
evaluation question does.*

The surface
-----------
Eleven frames read an engineering question into one of the exact operations
of this package, and each either answers with the working shown or refuses
with the reason.  A refusal a frame takes from a module's own named refusal
(such as ``smith.LINE_REFUSALS``) carries that name first in its reason, so a
caller can count it rather than read a sentence:

``domains``     *derive density from mass and volume across domains* -- the
                solve over the domain wheels, crossing only declared
                junctions; with *where ...* the declared contexts of Phase
                170 pin which energy, which oscillator and which body drives
                the wave (:mod:`glm_universal.engineering.domains`,
                :mod:`glm_universal.engineering.context_frames`);
``union``       *derive power from pressure and volume flow rate across
                wheels* -- the same solve over the union of the ten wheels,
                with a shared name one variable only across a declared
                junction (Phase 66, :mod:`glm_universal.engineering.union`);
``derive``      *derive power from voltage and resistance* -- a wheel spoke,
                solved from the declared axioms, with its certificate;
``wheel``       *complete the formula wheel for power* -- every spoke, per
                wheel, labelled;
``check``       *is torque = moment_of_inertia * angular_velocity
                dimensionally consistent?* -- read at SI7 and at EXT10 from
                the register, both layers named when they disagree;
``smith``       reflection coefficient, VSWR, reflected power, normalised
                impedance, the inverse map and passivity, after the load and
                the reference are checked to share a dimension;
``line``        *rotate this reflection coefficient by an eighth of a
                wavelength* -- the lossless line's reference-plane rotation,
                exact at a whole number of quarter turns and refused by name
                (``LINE_NOT_QUARTER_TURN``, ``LINE_NOT_EXACT``) otherwise;
``phasor``      *what is the active power of 10 volts rms across an
                impedance of 2 + 2j ohm* -- exact complex power, `P`, `Q` and
                `|S|`, with the phase stated in quarter turns of a cycle and
                refused by name (``PHASE_NOT_QUARTER_TURN``,
                ``PHASE_NOT_EXACT``) otherwise; the same operators answer for
                wheel W5's *10 newton force and 2 metre per second velocity*;
``analogy``     the counterpart of a quantity, or a whole formula translated,
                under a *named* analogy -- unnamed and disagreeing is refused;
``resonance``   resonant angular frequency, quality factor and damping ratio
                from component values, derived in the component's own wheel
                and again through the force-voltage analogy in the other
                wheel -- two routes, answered only when they agree;
``delta-sigma`` bits, averages and periods of the first-order loop, and
                whether an input's bitstream is periodic, by theorem.

A question no frame reads is not answered here: :func:`ask_engineering`
hands it to :meth:`GeometricSession.ask_planned` unchanged, so this surface
only ever adds to what the machine already answers.

Every answer carries the faculty it exercised (directive D15): ``derive``
for a computation no register holds, ``address`` for a counterpart read off
a declared dictionary.  Exact and float-free.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from fractions import Fraction
from math import isqrt
from typing import Dict, List, Mapping, Optional, Tuple

from . import analogy as an
from . import delta_sigma as ds
from . import phasors as ph
from . import smith as sm
from . import union as un
from . import wheels as wh

__all__ = ["EngAnswer", "Refusal", "FRAMES", "answer", "ask_engineering",
           "UNIT_QUANTITY", "FRACTION_WORDS", "LINE_QUESTIONS",
           "line_surface"]


class Refusal(ValueError):
    """A frame read the question and declines to answer it, with a reason.

    A refusal taken from a module's own named refusals (``smith.LINE_REFUSALS``)
    puts that name first in the message, so the text says which one it is and a
    caller can count it without a second field.
    """


@dataclass(frozen=True)
class EngAnswer:
    """What a frame gave."""

    frame: str
    text: str
    faculty: str
    working: Tuple[str, ...] = ()
    values: Mapping[str, str] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# shared reading helpers
# ---------------------------------------------------------------------------

_NUM = r"-?\d+(?:\.\d+)?(?:/\d+)?"


def _clean(text: str) -> str:
    t = text.strip().lower().rstrip("?.! ")
    return re.sub(r"\s+", " ", t)


def _name(words: str) -> str:
    w = re.sub(r"^(?:the|a|an)\s+", "", words.strip())
    return re.sub(r"\s+", "_", w)


def _frac(text: str) -> Fraction:
    return Fraction(text.replace(" ", ""))


def _root(value: Fraction, d: int) -> Tuple[Optional[Fraction], str]:
    """The exact ``d``-th root of ``value`` when rational, else a radical."""
    if d == 1:
        return value, f"{value}"
    if value >= 0:
        num, den = value.numerator, value.denominator
        a = _iroot(num, d)
        b = _iroot(den, d)
        if a is not None and b is not None:
            r = Fraction(a, b)
            return r, f"{r}"
    return None, f"({value})^(1/{d})"


def _iroot(n: int, d: int) -> Optional[int]:
    """The exact integer ``d``-th root of ``n >= 0``, or ``None``."""
    if d == 2:
        r = isqrt(n)
        return r if r * r == n else None
    lo, hi = 0, n + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** d < n:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo ** d == n else None


# ---------------------------------------------------------------------------
# frame: derive
# ---------------------------------------------------------------------------

_DERIVE = [
    re.compile(r"^derive (.+?) from (.+?) and (.+)$"),
    re.compile(r"^express (.+?) in terms of (.+?) and (.+)$"),
    re.compile(r"^how is (.+?) given by (.+?) and (.+)$"),
]


def frame_derive(t: str) -> Optional[EngAnswer]:
    for pat in _DERIVE:
        m = pat.match(t)
        if m:
            break
    else:
        return None
    target, y, z = (_name(g) for g in m.groups())
    found: Dict[str, List[wh.Spoke]] = {}
    for w in wh.WHEELS:
        qs = wh.wheel_quantities(w)
        if target in qs and y in qs and z in qs:
            s = wh.derive_from(target, (y, z), w.axioms, w.id)
            if s is not None:
                found.setdefault(s.formula, []).append(s)
    if not found:
        raise Refusal(f"no declared wheel derives {target} from {y} and {z} "
                      f"alone; the axioms leave another quantity in, or no "
                      f"wheel names all three")
    if len(found) > 1:
        raise Refusal("ambiguous: the wheels disagree -- " + "; ".join(
            f"{target} = {f} ({', '.join(s.wheel for s in ss)})"
            for f, ss in found.items()))
    formula, spokes = next(iter(found.items()))
    s = spokes[0]
    wheels = ", ".join(f"{x.wheel} {wh.wheel_named(x.wheel).title}"
                       for x in spokes)
    return EngAnswer(
        "derive", f"{target} = {formula}  [derived in {wheels}; "
                  f"certificate: {s.certificate.render()}]", "derive",
        (f"axioms of {s.wheel}: " + "; ".join(wh.wheel_named(
            s.wheel).axioms), f"combination: {s.certificate.render()}"),
        {"formula": formula})


# ---------------------------------------------------------------------------
# frame: union -- derive across a declared union of wheels (Phase 66)
# ---------------------------------------------------------------------------

_UNION = [
    re.compile(r"^derive (.+?) from (.+?) and (.+?) "
               r"(?:across|over) (?:the )?(?:union of )?(?:the )?wheels$"),
    re.compile(r"^express (.+?) in terms of (.+?) and (.+?) "
               r"(?:across|over) (?:the )?(?:union of )?(?:the )?wheels$"),
]


def frame_union(t: str) -> Optional[EngAnswer]:
    """*derive X from Y and Z across wheels*: the union mode of
    :mod:`glm_universal.engineering.union`, which names the wheels and the
    junctions it used, or refuses with the identification a naive union
    would have needed."""
    for pat in _UNION:
        m = pat.match(t)
        if m:
            break
    else:
        return None
    target, y, z = (_name(g) for g in m.groups())
    got = un.derive_across(target, y, z)
    if not got.answered:
        raise Refusal(got.reason)
    return EngAnswer(
        "union", got.text(target), "derive",
        (f"wheels used: {', '.join(got.wheels)}",
         "junctions crossed: " + (", ".join(got.junctions) or "none"),
         "combination: " + " + ".join(f"{wt} x [{ax}]"
                                      for _, ax, wt in got.certificate)),
        {"formula": got.formula or "", "wheels": "+".join(got.wheels)})


# ---------------------------------------------------------------------------
# frame: wheel
# ---------------------------------------------------------------------------

def frame_wheel(t: str) -> Optional[EngAnswer]:
    m = re.match(r"^(?:complete|generate|give) the (?:formula )?wheel for "
                 r"(.+)$", t)
    if not m:
        return None
    target = _name(m.group(1))
    parts = []
    for w in wh.WHEELS:
        if target in wh.wheel_quantities(w):
            spokes = wh.wheel_spokes(w, target)
            if spokes:
                parts.append(f"{w.id} ({w.title}): " + "; ".join(
                    s.text() for s in spokes))
    if not parts:
        raise Refusal(f"no declared wheel has {target} as a spoke")
    return EngAnswer("wheel", " | ".join(parts), "derive", tuple(parts))


# ---------------------------------------------------------------------------
# frame: dimensional check
# ---------------------------------------------------------------------------

def frame_check(t: str) -> Optional[EngAnswer]:
    m = re.match(r"^(?:is|does) (.+?=.+?) (?:dimensionally consistent|have "
                 r"consistent dimensions|dimensionally homogeneous)$", t)
    if not m:
        return None
    eq = m.group(1).strip()
    try:
        verdicts = {layer: wh.consistency(eq, layer)
                    for layer in ("si7", "ext10")}
    except ValueError as exc:
        raise Refusal(f"not an equation of named quantities: {exc}")
    if any(v is None for v in verdicts.values()):
        raise Refusal("some quantity in the equation is not in the "
                      "register, so no layer can read it")
    si, ext = verdicts["si7"], verdicts["ext10"]

    def say(v, layer):
        if v["consistent"]:
            return f"consistent at {layer.upper()}"
        res = ", ".join(f"{k}^{x}" for k, x in v["residual"].items())
        return f"inconsistent at {layer.upper()} (residual {res})"

    if si["consistent"] == ext["consistent"]:
        word = "consistent" if si["consistent"] else "inconsistent"
        detail = "" if si["consistent"] else " -- " + say(ext, "ext10")
        text = (f"{eq} is dimensionally {word} at both SI7 and "
                f"EXT10{detail}.  Consistency is necessary for a law, not "
                f"sufficient.")
    else:
        text = (f"{eq}: {say(si, 'si7')}, {say(ext, 'ext10')} -- the "
                f"verdict depends on the layer (SI treats plane angle as "
                f"dimensionless; EXT10 keeps it).")
    return EngAnswer("check", text, "derive")


# ---------------------------------------------------------------------------
# frame: Smith chart
# ---------------------------------------------------------------------------

#: Unit words the RF frames ground, and the quantity each measures.
UNIT_QUANTITY: Dict[str, str] = {
    "ohm": "resistance", "ohms": "resistance", "farad": "capacitance",
    "farads": "capacitance", "henry": "inductance", "henries": "inductance",
    "siemens": "conductance", "volt": "voltage", "volts": "voltage",
    "amp": "current", "amps": "current", "watt": "power", "watts": "power",
}

_CPLX = rf"({_NUM}(?:\s*[+-]\s*(?:\d+(?:\.\d+)?(?:/\d+)?)?\s*j)?|{_NUM}?j)"


def _parse_complex(text: str) -> sm.GaussQ:
    s = text.replace(" ", "")
    m = re.fullmatch(rf"({_NUM})?(?:([+-])(\d+(?:\.\d+)?(?:/\d+)?)?j)?", s)
    if m and s.endswith("j") and m.group(2) is None:
        m = None
    if m:
        re_part = _frac(m.group(1)) if m.group(1) else Fraction(0)
        im = Fraction(0)
        if m.group(2):
            mag = _frac(m.group(3)) if m.group(3) else Fraction(1)
            im = mag if m.group(2) == "+" else -mag
        return sm.GaussQ(re_part, im)
    m = re.fullmatch(rf"({_NUM})?j", s)
    if m:
        return sm.GaussQ(Fraction(0), _frac(m.group(1)) if m.group(1)
                         else Fraction(1))
    raise Refusal(f"cannot read {text!r} as a complex number")


def _same_dimension(q1: str, q2: str) -> bool:
    return wh.dimension(q1, "si7") == wh.dimension(q2, "si7")


def _reference(t: str) -> Optional[Fraction]:
    m = re.search(rf"(?:on|with) an? ({_NUM}) (\w+) (?:line|reference|"
                  rf"system)", t)
    if not m:
        return None
    _grounded_unit(m.group(2), "impedance")
    z0 = _frac(m.group(1))
    if z0 <= 0:
        raise Refusal("the reference impedance must be positive; a zero or "
                      "negative Z0 normalises nothing")
    return z0


def _load(t: str) -> Optional[sm.GaussQ]:
    if "short circuit" in t:
        return sm.GaussQ.of(0)
    m = re.search(rf"{_CPLX} (\w+) load", t)
    if not m:
        return None
    _grounded_unit(m.group(2), "impedance")
    return _parse_complex(m.group(1))


def frame_smith(t: str) -> Optional[EngAnswer]:
    m = re.match(rf"^is a load with reflection coefficient {_CPLX} passive$",
                 t)
    if m:
        g = _parse_complex(m.group(1))
        n2 = g.norm2()
        if n2 <= 1:
            edge = " (lossless: on the unit circle)" if n2 == 1 else ""
            text = f"passive{edge}: |Gamma|^2 = {n2} <= 1"
        else:
            text = (f"not passive (active): |Gamma|^2 = {n2} > 1, so the "
                    f"load returns more power than it receives")
        return EngAnswer("smith", text, "derive")
    m = re.match(rf"^what load impedance gives a reflection coefficient of "
                 rf"{_CPLX} (.+)$", t)
    if m:
        g = _parse_complex(m.group(1))
        z0 = _reference(m.group(2))
        if z0 is None:
            return None
        try:
            z = sm.z_of(g)
        except ZeroDivisionError as exc:
            raise Refusal(str(exc))
        big = sm.GaussQ(z.re * z0, z.im * z0)
        return EngAnswer("smith", f"Z = {big.render()} ohm (z = "
                                  f"{z.render()} = (1 + Gamma)/(1 - Gamma), "
                                  f"times Z0 = {z0})", "derive")
    asks = [("vswr", ("vswr", "standing wave ratio")),
            ("power", ("fraction of power", "reflected power")),
            ("z", ("normalized impedance", "normalised impedance")),
            ("gamma", ("reflection coefficient", "gamma"))]
    what = next((k for k, words in asks if any(w in t for w in words)),
                None)
    if what is None:
        return None
    load = _load(t)
    z0 = _reference(t)
    if load is None or z0 is None:
        return None
    z = sm.normalise(load, z0)
    if what == "z":
        return EngAnswer("smith", f"z = Z/Z0 = {z.render()}", "derive")
    try:
        g = sm.gamma_of(z)
    except ZeroDivisionError as exc:
        raise Refusal(f"{exc}: the load {load.render()} ohm on {z0} ohm has "
                      f"no finite reflection coefficient")
    base = f"z = {z.render()}, Gamma = (z - 1)/(z + 1) = {g.render()}"
    if what == "gamma":
        return EngAnswer("smith", f"Gamma = {g.render()}  ({base})",
                         "derive")
    if what == "power":
        return EngAnswer("smith", f"reflected fraction |Gamma|^2 = "
                                  f"{sm.reflected_power(g)}  ({base})",
                         "derive")
    try:
        _, shown = sm.vswr(g)
    except ValueError as exc:
        raise Refusal(str(exc))
    return EngAnswer("smith", f"vswr = {shown}  ({base}, VSWR = "
                              f"(1 + |Gamma|)/(1 - |Gamma|))", "derive")


# ---------------------------------------------------------------------------
# frame: the lossless line
# ---------------------------------------------------------------------------

#: The fraction words a length or a phase may be written in -- one table, so
#: the wavelength and the cycle read the same vocabulary.
FRACTION_WORDS: Mapping[str, Fraction] = {
    "eighth": Fraction(1, 8), "sixth": Fraction(1, 6),
    "quarter": Fraction(1, 4), "third": Fraction(1, 3),
    "half": Fraction(1, 2), "whole": Fraction(1),
    "wavelength": Fraction(1), "cycle": Fraction(1),
}

_FRACTION_WORD = re.compile(
    r"^(?:(?:an?|one|the)\s+)?"
    r"(?P<word>eighth|sixth|quarter|third|half|whole|wavelength|cycle)"
    r"(?:\s+(?:of\s+a\s+|a\s+)?(?:wavelengths?|cycles?))?$")

_LINE_GAMMA = re.compile(
    rf"^rotate (?:the )?(?:reflection coefficient|gamma) {_CPLX} "
    rf"by (?P<by>.+)$")

_LINE_LOAD = re.compile(
    rf"^rotate (?:the )?load {_CPLX} (?P<unit>\w+) by (?P<by>.+?) "
    rf"on an? (?P<z0>{_NUM}) (?P<z0unit>\w+) (?:line|reference|system)$")

_LINE_TURNS = re.compile(
    r"^how many quarter turns (?:are|is) (?:in|there in) (?P<by>.+)$")


def _fraction_of(text: str, noun: str, not_exact: str) -> Fraction:
    """An exact fraction of ``noun`` (a wavelength, a cycle), or a refusal.

    The words carry a fraction (``1/8``), an integer, or one of
    :data:`FRACTION_WORDS`.  A decimal is refused as ``not_exact`` before it is
    converted: a float-like figure is not one this tree states (D7).
    """
    piece = re.sub(r"\s+", " ", text.strip())
    if re.search(r"\d\.\d", piece):
        raise Refusal(
            f"{not_exact}: {piece!r} is a decimal, and the surface reads "
            f"exact values only -- write 1/8, or an eighth")
    m = _FRACTION_WORD.match(piece)
    if m:
        return FRACTION_WORDS[m.group("word")]
    plain = re.sub(rf"\s+(?:of\s+a\s+|a\s+)?(?:{noun}s?)$", "",
                   piece).strip()
    m = re.fullmatch(r"(\d+)/(\d+)", plain)
    if m and int(m.group(2)) != 0:
        return Fraction(int(m.group(1)), int(m.group(2)))
    if re.fullmatch(r"\d+", plain):
        return Fraction(int(plain))
    raise Refusal(f"cannot read {piece!r} as a fraction of a {noun}; give a "
                  f"fraction such as 1/8, or a name such as an eighth")


_LOSS_CLAUSE = re.compile(r" with a loss of (?P<lost>.+)$")


def _loss_clause(t: str) -> Tuple[str, Fraction]:
    """Split a trailing loss clause off; ``(the rest of the question, lost)``.

    The clause is *with a loss of <part> [of the reflected wave]*, where the
    part is the exact fraction the line takes out of ``|Gamma|``.  The range
    is checked by :func:`smith.line_loss_factor`, which names its refusal.
    """
    m = _LOSS_CLAUSE.search(t)
    if not m:
        return t, Fraction(0)
    phrase = re.sub(r"\s+of the (?:reflected wave|reflection coefficient)$", "",
                    m.group("lost"))
    return t[:m.start()].strip(), _fraction_of(phrase, "wave", "LINE_NOT_EXACT")


def _line_result(gamma: sm.GaussQ, turns: int, lost: Fraction
                 ) -> Tuple[sm.GaussQ, Fraction]:
    """The rotated ``Gamma`` and the factor it keeps, with the refusal named."""
    try:
        return sm.lossy_line(gamma, turns, lost), sm.line_loss_factor(lost)
    except sm.LineRefusal as exc:
        raise Refusal(f"{exc.reason}: {exc}") from exc


def _turns_phrase(turns: int) -> str:
    """``1 quarter turn`` or ``2 quarter turns``: the count with its noun."""
    return f"{turns} quarter turn{'s' if turns != 1 else ''}"


def _loss_note(factor: Fraction) -> str:
    """What the loss does, in words; a factor of one is a lossless line."""
    if factor == 1:
        return "lossless, so |Gamma| keeps its magnitude"
    return (f"a loss of {1 - factor} of the reflected wave, so |Gamma| is "
            f"scaled by {factor}")


def _line_step(turns: int, factor: Fraction) -> str:
    """The rotation as one written step, with the factor only when it is not 1."""
    if factor == 1:
        return f"Gamma -> Gamma * (-j)^{turns}"
    return f"Gamma -> Gamma * (-j)^{turns} * {factor}"


def _turns(phrase: str) -> int:
    """The quarter turns a length adds, with ``smith``'s name on a refusal."""
    try:
        return sm.quarter_turns_of_wavelengths(
            _fraction_of(phrase, "wavelength", "LINE_NOT_EXACT"))
    except sm.LineRefusal as exc:
        raise Refusal(f"{exc.reason}: {exc}") from exc


#: The one-letter unit words a question may use beside the full ones.
_UNIT_ALIASES = {"v": "volt", "a": "amp"}


def _grounded_unit(word: str, quantity: str) -> None:
    """Refuse ``word`` unless the register reads it as ``quantity``."""
    word = _UNIT_ALIASES.get(word, word)
    if word not in UNIT_QUANTITY:
        raise Refusal(f"the unit {word!r} is not one the RF frame grounds")
    if not _same_dimension(UNIT_QUANTITY[word], quantity):
        raise Refusal(f"a {word} measures {UNIT_QUANTITY[word]}, not "
                      f"{quantity}: the two must share a dimension before "
                      f"they can be put together")


def frame_line(t: str) -> Optional[EngAnswer]:
    """*rotate this reflection coefficient by an eighth of a wavelength*.

    The line of :func:`smith.line_rotation`, in words.  A length is read as a
    fraction of a wavelength (``1/8``, ``an eighth``, ``a quarter``) and
    converted to quarter turns -- one wavelength is eight.  A trailing *with a
    loss of <part> of the reflected wave* makes the line lossy: the rotation
    is followed by the real factor the line keeps, so *a loss of 1/4* leaves
    3/4 of ``|Gamma|``.

    Three refusals, by name: ``LINE_NOT_QUARTER_TURN`` for a length that is not
    a whole number of quarter turns (the text names the count it would need),
    ``LINE_NOT_EXACT`` for a decimal figure before any conversion, and
    ``LINE_LOSS_NOT_IN_RANGE`` for a loss that leaves a factor outside
    ``[0, 1]``.

    *Last altered 13 December 2026 (Phase 238: the loss).*
    """
    t, lost = _loss_clause(t)
    m = _LINE_TURNS.match(t)
    if m:
        turns = _turns(m.group("by"))
        return EngAnswer(
            "line", f"{_turns_phrase(turns)}  (one wavelength is "
                    f"{sm.QUARTER_TURNS_PER_WAVELENGTH} quarter turns)",
            "derive", (f"{m.group('by')} x "
                       f"{sm.QUARTER_TURNS_PER_WAVELENGTH} = {turns}",),
            {"quarter_turns": str(turns)})
    m = _LINE_LOAD.match(t)
    if m:
        _grounded_unit(m.group("unit"), "impedance")
        _grounded_unit(m.group("z0unit"), "impedance")
        load = _parse_complex(m.group(1))
        z0 = _frac(m.group("z0"))
        if z0 <= 0:
            raise Refusal("the reference impedance must be positive; a zero "
                          "or negative Z0 normalises nothing")
        z = sm.normalise(load, z0)
        try:
            g = sm.gamma_of(z)
        except ZeroDivisionError as exc:
            raise Refusal(f"{exc}: the load {load.render()} ohm on {z0} ohm "
                          f"has no finite reflection coefficient")
        turns = _turns(m.group("by"))
        g2, factor = _line_result(g, turns, lost)
        try:
            z2 = sm.z_of(g2)
        except ZeroDivisionError as exc:
            raise Refusal(f"{exc}: the line puts the load on the open "
                          f"circuit, which has no finite impedance")
        big = sm.GaussQ(z2.re * z0, z2.im * z0)
        return EngAnswer(
            "line",
            f"Z = {big.render()} ohm, z = {z2.render()}, Gamma = "
            f"{g2.render()}  (a line of {m.group('by')} turns the load by "
            f"{_turns_phrase(turns)}, {_loss_note(factor)}; |Gamma|^2 = "
            f"{g2.norm2()})",
            "derive",
            (f"z = Z/Z0 = {z.render()}",
             f"Gamma = (z - 1)/(z + 1) = {g.render()}",
             f"{_line_step(turns, factor)} = {g2.render()}",
             f"z = (1 + Gamma)/(1 - Gamma) = {z2.render()}"),
            {"impedance": big.render(), "z": z2.render(),
             "gamma": g2.render(), "quarter_turns": str(turns),
             "loss_factor": str(factor),
             "reflected_power": str(g2.norm2())})
    m = _LINE_GAMMA.match(t)
    if not m:
        return None
    gamma = _parse_complex(m.group(1))
    turns = _turns(m.group("by"))
    g2, factor = _line_result(gamma, turns, lost)
    return EngAnswer(
        "line",
        f"Gamma = {g2.render()}  (a line of {m.group('by')} turns it by "
        f"{_turns_phrase(turns)}, {_loss_note(factor)}; |Gamma|^2 = "
        f"{g2.norm2()})",
        "derive",
        (f"Gamma = {gamma.render()}",
         f"{_line_step(turns, factor)} = {g2.render()}"),
        {"gamma": g2.render(), "quarter_turns": str(turns),
         "loss_factor": str(factor),
         "reflected_power": str(g2.norm2())})


#: The line's questions and the values a right answer carries.  Written with the
#: frame, so this is a coverage set, not a held-out one: each expected figure is
#: the one ``smith.line_checks()`` states from the definitions.  A question whose
#: third field names a refusal must be refused by *that* name.
LINE_QUESTIONS: Tuple[Tuple[str, Mapping[str, str], str], ...] = (
    ("rotate reflection coefficient 1/3 by an eighth of a wavelength",
     {"gamma": "-1/3j", "quarter_turns": "1", "reflected_power": "1/9"},
     ""),
    ("rotate reflection coefficient 1/3 by 1/8 of a wavelength",
     {"gamma": "-1/3j", "quarter_turns": "1"}, ""),
    ("rotate reflection coefficient 1/3 by a quarter of a wavelength",
     {"gamma": "-1/3", "quarter_turns": "2"}, ""),
    ("rotate reflection coefficient 1/3 by a half of a wavelength",
     {"gamma": "1/3", "quarter_turns": "4"}, ""),
    ("rotate gamma 2/5 - 1/2j by an eighth of a wavelength",
     {"gamma": "-1/2 - 2/5j", "reflected_power": "41/100"}, ""),
    ("rotate gamma 2/5 - 1/2j by a half of a wavelength",
     {"gamma": "2/5 - 1/2j", "reflected_power": "41/100"}, ""),
    ("rotate the load 2 - 3j ohm by a quarter of a wavelength on a 50 ohm "
     "line",
     {"z": "100/13 + 150/13j", "impedance": "5000/13 + 7500/13j",
      "quarter_turns": "2"}, ""),
    ("rotate the load 2 - 3j ohm by a half of a wavelength on a 50 ohm line",
     {"z": "1/25 - 3/50j", "impedance": "2 - 3j", "quarter_turns": "4"},
     ""),
    ("how many quarter turns are in a quarter of a wavelength",
     {"quarter_turns": "2"}, ""),
    ("rotate reflection coefficient 1/3 by one third of a wavelength",
     {}, "LINE_NOT_QUARTER_TURN"),
    ("rotate reflection coefficient 1/3 by a sixth of a wavelength",
     {}, "LINE_NOT_QUARTER_TURN"),
    ("rotate reflection coefficient 1/3 by 0.125 of a wavelength",
     {}, "LINE_NOT_EXACT"),
)


def line_surface() -> Dict[str, object]:
    """The line asked in words: what it answers, what it refuses, and by name."""
    correct = refused = 0
    wrong: List[str] = []
    for question, expected, refusal in LINE_QUESTIONS:
        verdict, got, reason = answer(question)
        if refusal:
            ok = verdict == "refused" and reason.startswith(refusal)
            if ok:
                refused += 1
        else:
            ok = verdict == "answered" and all(
                got.values.get(k) == v for k, v in expected.items())
            if ok:
                correct += 1
        if not ok:
            wrong.append(question)
    return {"questions": len(LINE_QUESTIONS), "correct": correct,
            "refused_by_name": refused, "wrong": len(wrong),
            "wrong_questions": wrong}


# ---------------------------------------------------------------------------
# frame: AC power (phasors)
# ---------------------------------------------------------------------------

_PHASOR_LOAD = re.compile(
    rf"^what is the (?P<what>active|reactive|apparent|complex) power of "
    rf"(?P<v>{_NUM}) (?P<vunit>volts?|v) rms across an? impedance of "
    rf"(?P<z>{_CPLX}) (?P<zunit>ohms?)$")

_PHASOR_MAG = re.compile(
    rf"^what is the (?P<what>active|reactive|apparent|complex) power of "
    rf"(?P<v>{_NUM}) (?P<vunit>volts?|v) rms and (?P<i>{_NUM}) "
    rf"(?P<iunit>amps?|a) rms (?P<phase>.+)$")

_PHASOR_MECH = re.compile(
    rf"^what is the (?P<what>active|reactive|apparent|complex) power of "
    rf"a (?P<a>{_NUM}) (?P<aunit>newton|newton metres?) "
    rf"(?P<anoun>force|torque) and a (?P<b>{_NUM}) "
    rf"(?P<bunit>metres? per second|m/s|radians? per second|rad/s) "
    rf"(?P<bnoun>velocity|angular velocity) (?P<phase>.+)$")

#: The two mechanical pairs the arm reads, with the product it writes and the
#: licence the answer names.  W5's pair is carried by the force-voltage
#: dictionary; W4's by the wheel's own law, because no dictionary names a
#: torque.
_MECH_PAIRS: Mapping[Tuple[str, str], Tuple[str, str]] = {
    ("force", "velocity"):
        ("S = F v*", "under the force-voltage analogy"),
    ("torque", "angular velocity"):
        ("S = T omega*", "and W4 states power = torque * angular_velocity"),
}


def _pair_is_whole(pair: Tuple[str, str], aunit: str, bunit: str) -> bool:
    """Whether the unit words and the nouns name one of the declared pairs."""
    if pair == ("force", "velocity"):
        return aunit == "newton" and (bunit == "m/s"
                                      or bunit.startswith("metre"))
    return (aunit.startswith("newton metre")
            and (bunit == "rad/s" or bunit.startswith("radian")))


def _phase_of(phrase: str) -> int:
    """The quarter turns a phase phrase states: ``+`` lagging, ``-`` leading.

    A phase with no direction is refused as ambiguous, because the sign of the
    reactive power follows it and the surface will not choose.  A decimal is
    refused by name before it is converted (D7), and a fraction of a cycle
    that is not a quarter turn is refused by name by ``phasors``.
    """
    p = re.sub(r"\s+", " ", phrase.strip())
    p = re.sub(r"\s+out of phase$", "", p).strip()
    if p == "in phase":
        return 0
    direction = 0
    if p.endswith(" lagging"):
        direction, p = 1, p[:-len(" lagging")]
    elif p.endswith(" leading"):
        direction, p = -1, p[:-len(" leading")]
    p = re.sub(r"^(?:at|by) ", "", p).strip()
    cycles = _fraction_of(p, "cycle", "PHASE_NOT_EXACT")
    if direction == 0:
        raise Refusal("ambiguous: the phase has no direction -- say lagging, "
                      "leading or in phase, because the sign of the reactive "
                      "power follows it")
    try:
        return direction * ph.quarter_turns_of_cycles(cycles)
    except ph.PhaseRefusal as exc:
        raise Refusal(f"{exc.reason}: {exc}") from exc


def _power_answer(what: str, s: sm.GaussQ, basis: str) -> EngAnswer:
    """One power question answered, with every part of the triangle shown."""
    p, q = ph.components(s)
    _mag, shown = ph.apparent(s)
    parts = {"complex": f"S = {s.render()} VA", "active": f"P = {p} W",
             "reactive": f"Q = {q} var", "apparent": f"|S| = {shown} VA"}
    others = ", ".join(v for k, v in parts.items() if k != what)
    return EngAnswer(
        "phasor",
        f"{parts[what]}  ({basis}; {others}; S = V I* under e^(+j omega t), "
        f"rms magnitudes)",
        "derive",
        (basis, f"S = V I* = {s.render()} VA", f"P = {p} W, Q = {q} var",
         f"|S| = {shown} VA"),
        {"complex_power": s.render(), "active_power": f"{p}",
         "reactive_power": f"{q}", "apparent_power": shown})


def _mech_answer(what: str, s: sm.GaussQ, basis: str, law: str,
                 licence: str) -> EngAnswer:
    """A mechanical pair's power, in the words mechanics has for it.

    The components are the electrical ones -- the operators are the same -- but
    the quadrature part is named in watt and not in volt-ampere reactive,
    because mechanics holds no such quantity: a correspondence of laws is not a
    renaming of units.  ``law`` is the written product (``F v*`` or
    ``T omega*``) and ``licence`` says what carries the pair.
    """
    p, q = ph.components(s)
    _mag, shown = ph.apparent(s)
    parts = {"complex": f"S = {s.render()} W", "active": f"P = {p} W",
             "reactive": f"the quadrature part = {q} W",
             "apparent": f"the magnitude = {shown} W"}
    others = ", ".join(v for k, v in parts.items() if k != what)
    return EngAnswer(
        "phasor",
        f"{parts[what]}  ({basis}; {others}; the same operators as the "
        f"electrical pair, {licence})",
        "derive",
        (basis, f"{law} = {s.render()} W",
         f"P = {p} W, quadrature = {q} W", f"|S| = {shown} W"),
        {"complex_power": s.render(), "active_power": f"{p}",
         "reactive_power": f"{q}", "apparent_power": shown})


def frame_phasor(t: str) -> Optional[EngAnswer]:
    """*what is the active power of 10 volts rms across an impedance of 2 + 2j
    ohm* -- exact AC power, by an impedance or by a stated phase.

    Two exact routes: ``S = |V|^2 / Z*`` from an impedance, and ``S = V I*``
    from an rms current whose phase is a whole number of quarter turns of a
    cycle behind or ahead of the voltage.  ``P`` is the active power in watt,
    ``Q`` the reactive power in var, and ``|S|`` the apparent power in VA --
    exact where it is rational and a closed radical otherwise.

    Two mechanical pairs answer to the same operators: wheel W5's *a 10 newton
    force and a 2 metre per second velocity*, carried by the force-voltage
    analogy, and wheel W4's *a 10 newton metre torque and a 2 radian per second
    angular velocity*, carried by W4's own law.  Both are worded in watt.  A
    mixed pair -- a force with an angular velocity, a torque with a metre per
    second -- is refused.

    *Last altered 13 December 2026 (Phase 240: the rotational pair.)*
    """
    m = _PHASOR_LOAD.match(t)
    if m:
        _grounded_unit(m.group("vunit"), "voltage")
        _grounded_unit(m.group("zunit"), "impedance")
        v = _frac(m.group("v"))
        if v < 0:
            raise Refusal("an rms magnitude is not negative")
        z = _parse_complex(m.group("z"))
        try:
            s = ph.power_of_impedance(v, z)
        except ZeroDivisionError as exc:
            raise Refusal(f"{exc}: no power reaches a zero impedance")
        return _power_answer(m.group("what"), s,
                             f"V = {v} V rms across Z = {z.render()} ohm")
    m = _PHASOR_MECH.match(t)
    if m:
        pair = (m.group("anoun"), m.group("bnoun"))
        if (pair not in _MECH_PAIRS
                or not _pair_is_whole(pair, m.group("aunit"),
                                      m.group("bunit"))):
            raise Refusal(
                f"the pair is not one the surface reads: {pair[0]} with "
                f"{pair[1]} -- a force goes with a metre per second "
                f"velocity, and a torque with a radian per second angular "
                f"velocity")
        a, b = _frac(m.group("a")), _frac(m.group("b"))
        if a < 0 or b < 0:
            raise Refusal("a magnitude is not negative")
        turns = _phase_of(m.group("phase"))
        s = ph.complex_power(ph.phasor(a, 0), ph.phasor(b, -turns))
        law, licence = _MECH_PAIRS[pair]
        source = (f"F = {a} N, v = {b} m/s" if pair[0] == "force"
                  else f"T = {a} N m, omega = {b} rad/s")
        return _mech_answer(
            m.group("what"), s,
            f"{source}, {_turns_phrase(abs(turns))} "
            f"{'leading' if turns < 0 else 'lagging'}", law, licence)
    m = _PHASOR_MAG.match(t)
    if not m:
        return None
    _grounded_unit(m.group("vunit"), "voltage")
    _grounded_unit(m.group("iunit"), "current")
    v, i = _frac(m.group("v")), _frac(m.group("i"))
    if v < 0 or i < 0:
        raise Refusal("an rms magnitude is not negative")
    turns = _phase_of(m.group("phase"))
    s = ph.complex_power(ph.phasor(v, 0), ph.phasor(i, -turns))
    return _power_answer(
        m.group("what"), s,
        f"V = {v} V rms, I = {i} A rms {_turns_phrase(abs(turns))} "
        f"{'leading' if turns < 0 else 'lagging'} the voltage")


# ---------------------------------------------------------------------------
# frame: analogy
# ---------------------------------------------------------------------------

def _named_analogy(t: str) -> Optional[an.Analogy]:
    for a in an.ANALOGIES:
        if any(alias in t for alias in a.aliases):
            return a
    return None


def frame_analogy(t: str) -> Optional[EngAnswer]:
    m = re.match(r"^translate (.+?=.+?) into (mechanics|mechanical|"
                 r"electrical|circuits?)(?: terms)?(?: under the (.+))?$", t)
    if m:
        eq, dom, which = m.group(1), m.group(2), m.group(3) or ""
        a = _named_analogy(which)
        if a is None:
            raise Refusal("name the analogy (force-voltage or force-current): "
                          "the two translate differently")
        direction = ("to_mechanical" if dom.startswith("mechanic")
                     else "to_electrical")
        out = an.translate_equation(eq, a, direction)
        if out is None:
            raise Refusal(f"some quantity in {eq!r} has no counterpart in "
                          f"the {a.name} analogy")
        src, dst = ((an.ELECTRICAL_AXIOMS, an.MECHANICAL_AXIOMS)
                    if direction == "to_mechanical"
                    else (an.MECHANICAL_AXIOMS, an.ELECTRICAL_AXIOMS))
        note = ""
        try:
            if wh.is_derivable(eq, src):
                note = ("; the source follows from its wheel and the "
                        "translation follows from the target wheel: "
                        f"{wh.is_derivable(out, dst)}")
        except ValueError:
            pass
        return EngAnswer("analogy", f"{out}  (the {a.name} analogy{note})",
                         "derive")
    m = (re.match(r"^(?:in the (.+?) analogy, )?what is the (mechanical|"
                  r"electrical) analog(?:ue)? of (.+?)(?: in the (.+?) "
                  r"analogy)?$", t)
         or re.match(r"^which (mechanical|electrical) quantity corresponds to "
                     r"(.+?) in the (.+?) analogy$", t))
    if not m:
        return None
    g = m.groups()
    if len(g) == 4:
        which = (g[0] or "") + " " + (g[3] or "")
        side, name = g[1], _name(g[2])
    else:
        side, name, which = g[0], _name(g[1]), g[2]
    direction = "to_mechanical" if side == "mechanical" else "to_electrical"
    named = _named_analogy(which)
    pool = (named,) if named else an.ANALOGIES
    images = {a.name: an.counterpart(name, a, direction) for a in pool}
    if all(v is None for v in images.values()):
        raise Refusal(f"{name} is outside the declared correspondence of "
                      f"{'the ' + named.name if named else 'either'} analogy")
    if len(set(images.values())) > 1:
        raise Refusal("ambiguous: the analogies disagree -- " + "; ".join(
            f"{k}: {v}" for k, v in images.items()) + ".  Name one.")
    image = next(iter(images.values()))
    label = named.name if named else "both analogies"
    return EngAnswer("analogy", f"{image}  ({side} counterpart of {name} "
                                f"under {label})", "address")


# ---------------------------------------------------------------------------
# frame: resonance, quality factor, damping ratio
# ---------------------------------------------------------------------------

_COMPONENT_UNITS = [
    (r"n\s*s/m", "damping_coefficient"), (r"n/m", "spring_constant"),
    (r"kg", "mass"), (r"henry|henries|h\b", "inductance"),
    (r"farad|farads|f\b", "capacitance"), (r"ohms?", "resistance"),
]


def _components(t: str) -> Dict[str, Fraction]:
    out: Dict[str, Fraction] = {}
    for pattern, qty in _COMPONENT_UNITS:
        for m in re.finditer(rf"({_NUM})\s*(?:{pattern})", t):
            if qty in out:
                raise Refusal(f"two values given for {qty}")
            out[qty] = _frac(m.group(1))
            t = t[:m.start()] + " " * (m.end() - m.start()) + t[m.end():]
    return out


def frame_resonance(t: str) -> Optional[EngAnswer]:
    targets = [("angular_frequency", ("resonant angular frequency",
                                      "natural angular frequency",
                                      "resonant frequency")),
               ("quality_factor", ("quality factor",)),
               ("damping_ratio", ("damping ratio",))]
    target = next((q for q, words in targets if any(w in t for w in words)),
                  None)
    if target is None:
        return None
    vals = _components(t)
    if not vals:
        return None
    mech = {"mass", "spring_constant", "damping_coefficient"}
    elec = {"inductance", "capacitance", "resistance"}
    if set(vals) <= mech:
        home, away = an.MECHANICAL_AXIOMS, an.ELECTRICAL_AXIOMS
        direction = "to_electrical"
    elif set(vals) <= elec:
        home, away = an.ELECTRICAL_AXIOMS, an.MECHANICAL_AXIOMS
        direction = "to_mechanical"
    else:
        raise Refusal("mixed mechanical and electrical components: say which "
                      "system they belong to")
    if any(v <= 0 for v in vals.values()):
        raise Refusal("component values must be positive")
    inputs = tuple(sorted(vals))
    s1 = wh.derive_from(target, inputs, home)
    if s1 is None:
        raise Refusal(f"the given components do not determine {target}")
    v1, d1 = s1.evaluate(vals)
    # the second route: carry the components across the force-voltage
    # analogy, derive in the other wheel, evaluate there
    table = (an.FORCE_VOLTAGE.forward() if direction == "to_electrical"
             else an.FORCE_VOLTAGE.backward())
    moved: Dict[str, Fraction] = {}
    for q, v in vals.items():
        image, k = table[q]
        moved[image] = v if k == 1 else 1 / v
    s2 = wh.derive_from(target, tuple(sorted(moved)), away)
    if s2 is None:
        raise Refusal("the second route (through the force-voltage analogy) "
                      "does not determine the answer; not licensed")
    v2, d2 = s2.evaluate(moved)
    if (v1, d1) != (v2, d2):
        raise Refusal(f"the two routes disagree ({v1}^(1/{d1}) vs "
                      f"{v2}^(1/{d2})); not licensed")
    _, shown = _root(v1, d1)
    unit = {"angular_frequency": " rad/s"}.get(target, "")
    sym = {"angular_frequency": "omega0", "quality_factor": "q",
           "damping_ratio": "zeta"}[target]
    return EngAnswer(
        "resonance", f"{sym} = {shown}{unit}  [{s1.text()} in the home "
                     f"wheel; {s2.text()} after the force-voltage "
                     f"translation; both routes agree]", "derive",
        (s1.certificate.render(), s2.certificate.render()),
        {"value": shown})


# ---------------------------------------------------------------------------
# frame: delta-sigma
# ---------------------------------------------------------------------------

def _dc(text: str) -> Fraction:
    try:
        return _frac(text)
    except (ValueError, ZeroDivisionError):
        raise Refusal(f"cannot read {text!r} as an exact input")


def frame_delta_sigma(t: str) -> Optional[EngAnswer]:
    if "delta-sigma" not in t and "delta sigma" not in t:
        return None
    m = re.search(rf"(?:bits|bitstream) of (?:a first-order delta-sigma "
                  rf"modulator for )?({_NUM}),? (?:over )?(\d+) steps", t)
    if m:
        x, n = _dc(m.group(1)), int(m.group(2))
        if not 0 <= x < 1:
            raise Refusal("the one-bit loop is declared on [0, 1)")
        bits = "".join(str(b) for b in ds.first_order_bits(x, n))
        return EngAnswer("delta-sigma", f"bits = {bits}  (bit n = "
                                        f"floor((n+1)t) - floor(nt), t = {x})",
                         "derive")
    m = re.search(rf"period of dc input ({_NUM})", t)
    if m:
        x = _dc(m.group(1))
        try:
            p = ds.rational_period(x)
        except ValueError as exc:
            raise Refusal(str(exc))
        return EngAnswer("delta-sigma", f"period {p}  (t = {x} in lowest "
                                        f"terms has denominator {p}; the "
                                        f"state is n*t mod 1)", "derive")
    m = re.search(rf"average of ({_NUM}) after (\d+) steps", t)
    if m:
        x, n = _dc(m.group(1)), int(m.group(2))
        if not 0 <= x < 1 or n <= 0:
            raise Refusal("the one-bit loop is declared on [0, 1), N > 0")
        avg = ds.delta_sigma_average(x, n)
        return EngAnswer("delta-sigma", f"average = {avg}  (floor(N t)/N "
                                        f"with N = {n}; within 1/N of t)",
                         "derive")
    m = re.search(r"bitstream of (.+?) periodic", t)
    if m:
        expr = m.group(1).replace(" ", "")
        q = re.fullmatch(r"sqrt\((\d+)\)-(\d+)", expr)
        if q:
            n, k = int(q.group(1)), int(q.group(2))
            r = isqrt(n)
            if r * r == n:
                raise Refusal("that input is rational; ask for its period")
            if not (k * k < n < (k + 1) * (k + 1)):
                raise Refusal("the input is not in [0, 1)")
            return EngAnswer("delta-sigma", f"never periodic: sqrt({n}) - "
                                            f"{k} is irrational, and an "
                                            f"irrational input gives a "
                                            f"bitstream that is never "
                                            f"periodic (proved)", "derive")
        try:
            x = _frac(expr)
        except (ValueError, ZeroDivisionError):
            raise Refusal("only rational inputs and sqrt(n) - k are decided")
        if not 0 <= x < 1:
            raise Refusal("the one-bit loop is declared on [0, 1)")
        return EngAnswer("delta-sigma", f"periodic with period "
                                        f"{x.denominator}", "derive")
    return None


def frame_domains(t: str) -> Optional["EngAnswer"]:
    """*derive X from Y and Z across domains [where ...]*: the domain wheels
    and the declared contexts (restored 31 October 2026).  ``None`` for any
    other text; imported here lazily, because the domains module reads this
    one's :class:`EngAnswer` and :class:`Refusal`."""
    from . import domains as dmn
    return dmn.frame_domains(t)


FRAMES = (("domains", frame_domains),
          ("union", frame_union), ("derive", frame_derive),
          ("wheel", frame_wheel),
          ("check", frame_check), ("smith", frame_smith),
          ("line", frame_line), ("phasor", frame_phasor),
          ("analogy", frame_analogy), ("resonance", frame_resonance),
          ("delta-sigma", frame_delta_sigma))


def answer(text: str, frames=None) -> Tuple[str, Optional[EngAnswer], str]:
    """``(verdict, answer, reason)``: verdict is ``answered``, ``refused``
    (a frame read it and declined) or ``unread`` (no frame read it).

    ``frames`` defaults to :data:`FRAMES`; a caller may pass a shorter tuple,
    which is how a measurement asks the surface as it was before one frame
    existed.
    """
    t = _clean(text)
    for _, frame in (FRAMES if frames is None else frames):
        try:
            got = frame(t)
        except Refusal as exc:
            return "refused", None, str(exc)
        except (ValueError, ZeroDivisionError, KeyError) as exc:
            return "refused", None, f"could not be computed: {exc}"
        if got is not None:
            return "answered", got, ""
    return "unread", None, ""


def ask_engineering(session, text: str):
    """Answer ``text`` through the engineering frames, or hand it on.

    Returns a :class:`glm_universal.runtime.solution.Solution`.  An
    unread question is answered exactly as
    :meth:`GeometricSession.ask_planned` answers it.
    """
    from ..runtime.parser import Query
    from ..runtime.solution import Solution, Step
    verdict, got, reason = answer(text)
    if verdict == "unread":
        return session.ask_planned(text)
    # The grammar is not consulted for a question a frame has read: its
    # parser rejects some engineering phrasings ("derive X from Y and Z")
    # as malformed, and the frame has already decided what was asked.
    query = Query(raw=text, normalised=_clean(text), kind="unknown",
                  rule="engineering", trace=(f"engineering frame: "
                                             f"{got.frame if got else 'refused'}",))
    if verdict == "refused":
        return Solution(query=query, kind="engineering",
                        answer=f"refused: {reason}", ok=False, error=reason,
                        steps=(Step("refuse", reason, "refused"),),
                        payload={"engineering": "refused"})
    steps = tuple(Step(got.frame, w, w) for w in got.working) or (
        Step(got.frame, got.text, got.text),)
    return Solution(query=query, kind=f"engineering-{got.frame}",
                    answer=got.text, steps=steps,
                    expected={"faculty": got.faculty, **dict(got.values)},
                    payload={"engineering": got.frame,
                             "faculty": got.faculty}, ok=True)
