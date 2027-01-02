"""``glm_universal.engineering.context_frames`` -- contextual domain frames:
the question says which energy, which oscillator, and which body drives the
wave.

Phase 170 (``studies/CONTEXT_FRAMES_STUDY.md`` §1).  A question may end
*across domains where* followed by one or more declared context phrases
(joined by *and* or a comma).  Ten contexts are declared (:data:`CONTEXTS`),
each with its phrasing and its reason.  The first six are Phase 170's; the
next two are Phase 338's ``CONTEXT_COUPLINGS_STUDY``; the last two are
Phase 548's ``CONTEXT_ENERGY_STUDY``:

=========================  =====================================  ==========================
context                    phrasing                               what it does
=========================  =====================================  ==========================
energy-delivered           the energy is delivered over a time    pins ``energy`` to W15
energy-stored-capacitor    the energy is stored in a capacitor    pins ``energy`` to W3
energy-stored-inductor     the energy is stored in an inductor    pins ``energy`` to W14
oscillator-spring          the oscillator is a mass on a spring   pins ``angular_frequency`` to W13
oscillator-lc              the oscillator is an lc circuit        pins ``angular_frequency`` to W14
rotating-drive             a rotating body drives the wave        joins ``angle`` across W9/W13
wave-drive                 a wave drives the oscillator           joins ``angle`` across W9/W13
generator-lc               a generator drives the lc circuit      joins ``angular_frequency`` across W13/W14
energy-kinetic             the energy is the kinetic energy of a moving body  pins ``energy`` to W5
energy-thermal             the energy is the thermal energy of a heated body  pins ``energy`` to W8
=========================  =====================================  ==========================

All ten declared contexts declare their readings in words (Phases 340, 548,
549, 550 and 607): ``STORED_ENERGY_READING`` for
``energy-stored-capacitor``, ``KINETIC_ENERGY_READING`` for
``energy-kinetic``, ``THERMAL_ENERGY_READING`` for ``energy-thermal``,
``DELIVERED_ENERGY_READING`` for ``energy-delivered``,
``INDUCTOR_ENERGY_READING`` for ``energy-stored-inductor``,
``OSCILLATOR_SPRING_READING`` for ``oscillator-spring``,
``OSCILLATOR_LC_READING`` for ``oscillator-lc``,
``ROTATING_DRIVE_READING`` for ``rotating-drive``, ``WAVE_DRIVE_READING``
for ``wave-drive`` and ``GENERATOR_LC_READING`` for ``generator-lc``;
:meth:`Context.says` includes each one.

A **pin** keeps only the copies of the named quantity whose junction class
holds the named wheel; a **join** adds one junction to the union for this
question only.  The fifteen-wheel union is never modified, and a question
without a ``where`` clause is answered by
:func:`glm_universal.engineering.domains.derive_domains` as before.  The rule
that decides is the domains frame's: every remaining copy is tried, and the
answer is given only when every derivation found agrees.

The declared refusals (§1): a phrase that is not declared is refused, never
guessed; a pin on a quantity the question does not ask about is refused; two
pins that say different things about one quantity are refused; a frame in
which no derivation remains is refused.

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from studies/CONTEXT_FRAMES_STUDY.md
(§§1, 4, 7), MASTER_PLAN.md Phase 170 and the domains frame of
engineering/domains.py (``derive_domains``'s ``pins`` and ``junctions``
parameters), which it reads and does not modify.*

*Last altered 2 January 2027 (Phase 607: `rotating-drive`, `wave-drive` and
`generator-lc` declare their readings in words, so all ten declared contexts
are read; the contexts, pins and joins are unchanged).*

*Last altered 31 December 2026 (Phase 550: `oscillator-spring` and
`oscillator-lc` declare their readings in words, so all seven pin contexts
are read; the contexts, pins and joins are unchanged).*

*Last altered 31 December 2026 (Phase 549: `energy-delivered` and
`energy-stored-inductor` declare their readings in words, so all five energy
pins are read; the contexts, pins and joins are unchanged).*

*Last altered 31 December 2026 (Phase 548: adds the two energy contexts
`energy-kinetic` and `energy-thermal` with their readings; the old eight
contexts, pins and joins are unchanged).*

*Last altered 18 December 2026 (Phase 344 review: :func:`tie_offer` offers
all declared pin and join contexts, and each choice is a full across-domains
follow-up question that answers to its formula).*

*Last altered 18 December 2026 (Phase 343: :func:`tie_offer` offers the declared
context phrases that resolve an ambiguous derivation tie).*

*Last altered 18 December 2026 (Phase 340: `energy-stored-capacitor` carries its
stored-energy reading in words and :meth:`Context.says` includes it; the other
seven contexts and all pins and joins are unchanged).*
"""
from __future__ import annotations

import dataclasses
import re
from dataclasses import dataclass
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from ..wheels import ALIASES
from . import domains as dmn

__all__ = ["Context", "CONTEXTS", "PHRASES", "STORED_ENERGY_READING",
           "KINETIC_ENERGY_READING", "THERMAL_ENERGY_READING",
           "DELIVERED_ENERGY_READING", "INDUCTOR_ENERGY_READING",
           "OSCILLATOR_SPRING_READING", "OSCILLATOR_LC_READING",
           "ROTATING_DRIVE_READING", "WAVE_DRIVE_READING",
           "GENERATOR_LC_READING",
           "ContextRefusal", "read_where", "frame_of", "derive_in_context",
           "tie_offer"]


@dataclass(frozen=True)
class Context:
    """One declared context: its phrasings, the pin or the join it makes,
    and why."""

    key: str
    phrases: Tuple[str, ...]
    reason: str
    pin: Optional[Tuple[str, str]] = None          # (quantity, wheel)
    join: Optional[Tuple[Tuple[str, str], Tuple[str, ...]]] = None
    reading: Optional[str] = None                  # words for a stored reading

    def says(self) -> str:
        if self.pin is not None:
            said = f"{self.pin[0]} pinned to {self.pin[1]}"
        else:
            (a, b), names = self.join
            said = f"{', '.join(names)} joined across {a}/{b} for this question"
        if self.reading is not None:
            said += f"; reading: {self.reading}"
        return said


#: The capacitor's stored-energy reading in words (Phase 340).
STORED_ENERGY_READING: str = (
    "the energy after a steady current has charged the capacitor, "
    "with power taken at the final voltage")

#: The moving body's kinetic-energy reading in words (Phase 548).
KINETIC_ENERGY_READING: str = (
    "the kinetic energy of a moving body, one half of mass times "
    "velocity squared")

#: The heated body's thermal-energy reading in words (Phase 548).
THERMAL_ENERGY_READING: str = (
    "the thermal energy of a heated body, mass times specific heat "
    "capacity times temperature")

#: The delivered-energy reading in words (Phase 549).
DELIVERED_ENERGY_READING: str = (
    "the energy delivered over a time, power times that time, or charge "
    "times voltage")

#: The inductor's stored-energy reading in words (Phase 549).
INDUCTOR_ENERGY_READING: str = (
    "the energy stored in an inductor, one half of inductance times "
    "current squared")

#: The mass-spring oscillator's angular-frequency reading in words (Phase 550).
OSCILLATOR_SPRING_READING: str = (
    "the angular frequency of a mass on a spring, the square root of "
    "spring constant over mass")

#: The LC circuit's angular-frequency reading in words (Phase 550).
OSCILLATOR_LC_READING: str = (
    "the angular frequency of an lc circuit, one over the square root of "
    "inductance times capacitance, or reactance over inductance")

#: The rotating-drive join's reading in words (Phase 607).
ROTATING_DRIVE_READING: str = (
    "the wave's angle is the rotating body's angle, so the wave's angular "
    "frequency is the body's angular velocity")

#: The wave-drive join's reading in words (Phase 607).
WAVE_DRIVE_READING: str = (
    "the oscillator's angle is the wave's angle, so the oscillator's angular "
    "frequency or angular velocity is the wave's")

#: The generator-lc join's reading in words (Phase 607).
GENERATOR_LC_READING: str = (
    "the lc circuit is driven at the mechanical oscillator's angular "
    "frequency, so the two angular frequencies and the spring constant "
    "relation are one")

#: The ten declared contexts, keyed by name (the first six are §1 of
#: CONTEXT_FRAMES_STUDY; the next two are §1 of CONTEXT_COUPLINGS_STUDY; the
#: last two are §1 of CONTEXT_ENERGY_STUDY).
CONTEXTS: Dict[str, Context] = {c.key: c for c in (
    Context("energy-delivered", ("the energy is delivered over a time",),
            "the energy meant is the energy delivered over a time (W15), "
            "not a stored energy", pin=("energy", "W15"),
            reading=DELIVERED_ENERGY_READING),
    Context("energy-stored-capacitor", ("the energy is stored in a capacitor",),
            "the energy meant is the capacitor's stored energy (W3)",
            pin=("energy", "W3"), reading=STORED_ENERGY_READING),
    Context("energy-stored-inductor", ("the energy is stored in an inductor",),
            "the energy meant is the inductor's stored energy (W14)",
            pin=("energy", "W14"), reading=INDUCTOR_ENERGY_READING),
    Context("oscillator-spring", ("the oscillator is a mass on a spring",),
            "the oscillator meant is the mass-spring oscillator (W13)",
            pin=("angular_frequency", "W13"),
            reading=OSCILLATOR_SPRING_READING),
    Context("oscillator-lc", ("the oscillator is an lc circuit",),
            "the oscillator meant is the LC circuit (W14)",
            pin=("angular_frequency", "W14"),
            reading=OSCILLATOR_LC_READING),
    Context("rotating-drive", ("a rotating body drives the wave",),
            "the wave's source is a rotating body, so the oscillator's turn is "
            "the wave's turn for this question",
            join=(("W9", "W13"), ("angle",)),
            reading=ROTATING_DRIVE_READING),
    Context("wave-drive", ("a wave drives the oscillator",),
            "the oscillator is driven by the wave, so the oscillator's turn "
            "and the wave's turn are one for this question (Phase 338)",
            join=(("W9", "W13"), ("angle",)),
            reading=WAVE_DRIVE_READING),
    Context("generator-lc", ("a generator drives the lc circuit",),
            "the LC circuit is driven at the mechanical oscillator's "
            "frequency, so the mechanical and electrical angular frequencies "
            "are one for this question (Phase 338)",
            join=(("W13", "W14"), ("angular_frequency",)),
            reading=GENERATOR_LC_READING),
    Context("energy-kinetic",
            ("the energy is the kinetic energy of a moving body",),
            "the energy meant is the kinetic energy of a moving body (W5), "
            "not a stored or thermal energy (Phase 548)",
            pin=("energy", "W5"), reading=KINETIC_ENERGY_READING),
    Context("energy-thermal",
            ("the energy is the thermal energy of a heated body",),
            "the energy meant is the thermal energy of a heated body (W8), "
            "not a kinetic or stored energy (Phase 548)",
            pin=("energy", "W8"), reading=THERMAL_ENERGY_READING),
)}

#: phrase -> context key.
PHRASES: Dict[str, str] = {p: c.key for c in CONTEXTS.values() for p in c.phrases}


class ContextRefusal(ValueError):
    """A ``where`` clause the frame declines, with the reason."""


def _norm(phrase: str) -> str:
    return re.sub(r"\s+", " ", phrase.strip().lower().rstrip("?.!; "))


def read_where(where: str) -> List[Context]:
    """The declared contexts a ``where`` clause names (phrases joined by
    *and* or a comma); :class:`ContextRefusal` on a phrase not declared."""
    parts = [p for p in re.split(r"\s*,\s*(?:and\s+)?|\s+and\s+", _norm(where))
             if p.strip()]
    if not parts:
        raise ContextRefusal("the where clause names no context")
    out: List[Context] = []
    for p in parts:
        key = PHRASES.get(_norm(p))
        if key is None:
            raise ContextRefusal(
                f"the context '{p}' is not declared (declared: "
                + "; ".join(sorted(PHRASES)) + ")")
        if CONTEXTS[key] not in out:
            out.append(CONTEXTS[key])
    return out


def frame_of(contexts: Sequence[Context], target: str, inputs: Sequence[str],
             junctions: Optional[Mapping[Tuple[str, str], Sequence[str]]] = None
             ) -> Tuple[Dict[str, str], Dict[Tuple[str, str], Tuple[str, ...]]]:
    """``(pins, junction table)`` of a frame for the asked names: the pins
    the contexts make and the union's table with the contexts' joins added.
    :class:`ContextRefusal` when a pin names a quantity not asked, or two
    pins disagree about one quantity."""
    asked = {ALIASES.get(n, n) for n in (target, *inputs)}
    pins: Dict[str, str] = {}
    for c in contexts:
        if c.pin is None:
            continue
        name, wheel = c.pin
        if name not in asked:
            raise ContextRefusal(
                f"the context '{c.phrases[0]}' is about {name}, which the "
                f"question does not ask about")
        if name in pins and pins[name] != wheel:
            other = next(o for o in contexts if o.pin == (name, pins[name]))
            raise ContextRefusal(
                f"the contexts '{other.phrases[0]}' and '{c.phrases[0]}' say "
                f"different things about {name}")
        pins[name] = wheel
    table = dict(dmn.union_junctions() if junctions is None else junctions)
    table = {k: tuple(v) for k, v in table.items()}
    for c in contexts:
        if c.join is None:
            continue
        pair, names = c.join
        table[pair] = tuple(dict.fromkeys(table.get(pair, ()) + tuple(names)))
    return pins, table


def _refused(target: str, inputs: Sequence[str], reason: str) -> dmn.DomainAnswer:
    return dmn.DomainAnswer(False, target=ALIASES.get(target, target),
                            inputs=tuple(ALIASES.get(y, y) for y in inputs),
                            formula=None, wheels=(), junctions=(),
                            reason=reason)


def derive_in_context(target: str, inputs: Sequence[str], where: str,
                      junctions: Optional[Mapping[Tuple[str, str], Sequence[str]]] = None
                      ) -> dmn.DomainAnswer:
    """Answer *derive target from inputs across domains where <context>*
    in the frame the context declares (``junctions``: the union's table to
    start from, default the shipped one), or refuse with the reason."""
    try:
        contexts = read_where(where)
        pins, table = frame_of(contexts, target, inputs, junctions)
    except ContextRefusal as exc:
        return _refused(target, inputs, str(exc))
    said = "; ".join(f"in the frame '{c.phrases[0]}' ({c.says()})"
                     for c in contexts)
    ans = dmn.derive_domains(target, inputs, table, pins=pins or None)
    if not ans.answered and pins and not ans.found \
            and not ans.reason.startswith("no declared wheel names") \
            and not ans.reason.startswith("a name is asked twice"):
        ans = dataclasses.replace(
            ans, naive=None,
            reason=f"no derivation remains in this frame: no union of the "
                   f"declared wheels derives {ans.target} from "
                   f"{' and '.join(ans.inputs)} with "
                   + ", ".join(f"{n} pinned to {w}" for n, w in pins.items()))
    return dataclasses.replace(ans, aliases=ans.aliases + (said,))


def tie_offer(target: str, inputs: Sequence[str],
              answer: Optional[dmn.DomainAnswer] = None
              ) -> Optional[Dict[str, object]]:
    """The declared context choices that resolve an ambiguous derivation.

    ``None`` when the answer is not an ambiguity tie (or no declared context
    resolves it to one of its formulas).  Otherwise the question to ask --
    ``which <quantity> is meant?`` when every choice pins one shared quantity
    -- and each choice's phrase, formula and full across-domains question."""
    ans = dmn.derive_domains(target, inputs) if answer is None else answer
    if ans.answered or len(ans.found) < 2:
        return None
    asked = {ans.target, *ans.inputs}
    wheels = {wheel for _, used in ans.found for wheel in used}
    formulas = {formula for formula, _ in ans.found}
    target_words = ans.target.replace('_', ' ')
    input_words = " and ".join(name.replace('_', ' ') for name in ans.inputs)
    options: List[Tuple[str, str, str, str]] = []
    for context in CONTEXTS.values():
        if context.pin is not None:
            quantity, wheel = context.pin
            if quantity not in asked or wheel not in wheels:
                continue
        elif context.join is None:
            continue
        phrase = context.phrases[0]
        got = derive_in_context(ans.target, ans.inputs, phrase)
        if got.answered and got.formula in formulas:
            follow_up = (f"derive {target_words} from {input_words} "
                         f"across domains where {phrase}")
            options.append((context.key, phrase, got.formula, follow_up))
    if not options:
        return None
    pinned = {CONTEXTS[key].pin[0] for key, _, _, _ in options
              if CONTEXTS[key].pin is not None}
    all_pinned = all(CONTEXTS[key].pin is not None
                     for key, _, _, _ in options)
    quantity_name = next(iter(pinned)) if len(pinned) == 1 and all_pinned else None
    question = (f"which {quantity_name.replace('_', ' ')} is meant?"
                if quantity_name is not None else "which context is meant?")
    text = (f"{ans.reason}; {question} "
            + "; ".join(f"ask '{follow_up}' for {ans.target} = {formula}"
                        for _, _, formula, follow_up in options))
    return {"question": question, "quantity": quantity_name,
            "options": tuple({"context": key, "phrase": phrase,
                              "formula": formula, "question": follow_up}
                             for key, phrase, formula, follow_up in options),
            "text": text}
