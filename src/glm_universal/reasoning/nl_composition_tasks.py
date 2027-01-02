"""``glm_universal.reasoning.nl_composition_tasks`` -- the declared questions,
paraphrases, refusal controls and marks of Phase 302.

This module is the pre-registration for ``studies/NL_COMPOSITION_STUDY.md``.
It was written before the definition-harvest and composition code it measures.

What this round tests
---------------------
1. Harvested deterministic meanings: a word is a record with its real facets
   (gloss, unit, dimension, domain, symbol, relations, inputs, condition,
   comparison class and source), never a bare word-to-value list.
2. Composition over those meanings: relation, unit, dimension and contextual
   readings composed across harvested sources, with every value derived.
3. A clear refusal when an answer cannot be derived: a missing context,
   condition, term, relation or unit is named, and no answer is guessed.

``DIALOGUES`` are single-question readings grouped by the meaning they ask
for.  ``COMPOSITION_DIALOGUES`` need more than one harvested facet or a
relative-measure reading.  ``PARAPHRASES`` ask the same meanings in other
words.  ``REFUSAL_CONTROLS`` must refuse with the declared reason and name the
missing meaning.  ``OLD_CONTROLS`` are answers already given before this
round and must stay as they were.

*Created 15 December 2026 (Phase 302; pre-registered before code).*

*Last altered 2 January 2027 (Phase 619, GROUP_BLOCK_DERIVATION_STUDY: the
YAML count rises from 581 to 582 with this round's new study manifest, so
TOTAL_RECORDS reads the live 1,917; the 45 prose records, the 87 derivations
and the other source counts are unchanged).*

*Last altered 2 January 2027 (Phase 618, RETURNS_DERIVATION_STUDY: the
YAML count rises from 580 to 581 with this round's new study manifest, so
TOTAL_RECORDS reads the live 1,916; the 45 prose records, the 87 derivations
and the other source counts are unchanged).*

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY: the
YAML count rises from 579 to 580 with this round's new study manifest, so
TOTAL_RECORDS reads the live 1,915; the 45 prose records, the 87 derivations
and the other source counts are unchanged).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: the\nYAML count rises from 570 to 579 with the study manifests added since Phase\n606, including this round's manifest, so TOTAL_RECORDS reads the live 1,914;\nthe 45 prose records, the 87 derivations and the other source counts are\nunchanged).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY:
the YAML count rises from 569 to 570 with this round's new study manifest,
so TOTAL_RECORDS reads the live 1,905; the 45 prose records, the 87
derivations and the other source counts are unchanged).*

*Last altered 1 January 2027 (Phase 605, HARVEST_COUNT_DRIFT_TWO_STUDY:
the YAML count rises from 542 to 569 with the study manifests added since
Phase 487, so TOTAL_RECORDS reads the live 1,904; the 45 prose records, the
87 derivations and the other source counts are unchanged).*

*Last altered 28 December 2026 (T12 bookkeeping: the YAML count rises from
541 to 542 with the new study manifest, so TOTAL_RECORDS reads the live
1,877; the 45 prose records, the 87 derivations and the other source counts
are unchanged).*

*Last altered 23 December 2026 (Phase 487,
COLOUR_CONVERSATION_FULL_STUDY: the YAML count rises from 535 to 541 with
the new study manifest; the 45 prose records, the 87 derivations and the other
12 source counts are unchanged).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY: the YAML
count rises from 534 to 535 with the new study manifest; the 45 prose
records, the 87 derivations and the other 12 source counts are unchanged).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY: the
YAML count rises from 533 to 534 with the new study manifest; the 45 prose
records, the 87 derivations and the other 12 source counts are unchanged).*

*Last altered 22 December 2026 (Phase 477: harvest count drift repair -- the
YAML count rises to 533 with the 354 study manifests, the 1 witness, 75 slice
scalars, 2 slice aliases, 61 scalar paths and 40 non-scalar nodes, and the
derivation count rises to 87 with `derive_rule.DECLARED`; the 45 prose records
and the other 12 source counts are unchanged).*

*Last altered 17 December 2026 (Phase 319: the YAML count rises to 445 with
this round's study manifest; the Phase 302 structured counts and the 45 prose
records are unchanged).*

*Last altered 16 December 2026 (Phase 312: the new ARC_AGI_STUDY manifest
raises the YAML count to 325; the 45 prose records and the form count of 22
are unchanged).*

*Last altered 16 December 2026 (Phase 310: the new INDEFINITE_INTEGRAL_STUDY
manifest raises the YAML count to 324, and the new indefinite-integral form
raises the form count to 22; the 45 prose records are unchanged).*

*Last altered 16 December 2026 (Phase 309: the new SCHOOL_PHRASES_STUDY
manifest joins the YAML set, so the YAML count rises to 323; the 45 prose
records and the structured counts are unchanged).*

*Last altered 17 December 2026 (Phase 318: the YAML count rises to 444 with
the 40 non-scalar node records and this round's study manifest; the Phase 302
structured counts and the 45 prose records are unchanged).*

*Last altered 17 December 2026 (Phase 316: the YAML count rises to 403 with
the 75 slice scalars, 2 slice aliases and this round's study manifest; the
Phase 302 structured counts and the 45 prose records are unchanged).*

*Last altered 16 December 2026 (Phase 308: the YAML count rises to 322 with
the 61 general scalar-path records and this round's study manifest; the
Phase 302 structured counts and the 45 prose records are unchanged).*

*Last altered 16 December 2026 (Phase 307: the prose count rises to 45 with
the later-paragraph quoted definitions, and the YAML count to 260 with this
round's study manifest; the Phase 302 structured counts are unchanged).*

*Last altered 16 December 2026 (Phase 306: the prose count rises to 38 with
the notation-line and fenced-equation shapes, and the YAML count to 259 with
this round's study manifest; the Phase 302 structured counts are unchanged).*

*Last altered 16 December 2026 (Phase 305: the prose count rises to 27 with
the definition-table and plain-term-bullet shapes, and the YAML count to 258
with this round's study manifest; the Phase 302 structured counts are
unchanged).*

*Last altered 16 December 2026 (Phase 304: the prose minimum rises to 12 with
the bullet-prose source, and a YAML minimum of 257 joins the harvest minima;
the Phase 302 structured counts are unchanged).*

*Last altered 16 December 2026 (Phase 303: the prose source minimum, 6, joins the harvest minima; the Phase 302 counts are otherwise unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "DIALOGUES", "COMPOSITION_DIALOGUES", "PARAPHRASES",
    "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS", "HARVEST_MINIMUMS",
]

PHASE: int = 302

#: Full-meaning dialogues: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("D1", "what is acceleration?",
     ("rate of change of velocity", "m/s^2", "L T^-2", "kinematics",
      "derivative_of velocity", "registers.physics:acceleration"),
     "a quantity's gloss, unit, dimension, domain and relation together"),
    ("D2", "what is energy?",
     ("J", "L^2 M T^-2", "mechanics", "converts_to power",
      "measured_in joule", "registers.lexicon:energy"),
     "the physics register and the lexicon compose one meaning"),
    ("D3", "what is temperature?",
     ("thermodynamic temperature", "K", "H", "base",
      "measured_in kelvin", "property_of matter"),
     "the physics register and the lexicon compose one meaning"),
    ("D4", "what is carbon?",
     ("Carbon", "6", "[He]2s2 2p2", "Nonmetal", "Solid", "period 2",
      "registers.chemistry:C"),
     "an element's full record, not its name alone"),
    ("D5", "what is water?",
     ("H2O", "H: 2", "O: 1", "charge 0", "molecules:water"),
     "a molecule's formula, composition and charge"),
    ("D6", "what is a foot?",
     ("0.3048", "metre", "1959 international yard and pound agreement",
      "length"),
     "a unit's exact factor and the definition that makes it exact"),
    ("D7", "what is the speed law?",
     ("speed = distance / time", "a distance", "a time",
      "physics_laws:speed"),
     "the operational definition and its inputs"),
    ("D8", "what is the kinetic energy formula?",
     ("energy of motion", "J", "L^2 M T^-2", "mass x speed^2 / 2",
      "a mass", "a speed"),
     "the register quantity and the school form compose one meaning"),
    ("D9", "what is hot?",
     ("property_of temperature", "opposite_of cold", "comparison class",
      "tea", "363 K", "stellar_surface", "44000 K"),
     "a judge word has a scale and needs a comparison class"),
    ("D10", "what is the pH of pure water?",
     ("7", "25 degrees celsius"),
     "a fact states the condition at which it holds"),
)

#: Composition dialogues: id, question, required fragments, note.
COMPOSITION_DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("C1", "what is energy measured in?", ("joule", "J", "measured_in"),
     "the lexicon relation and the register unit compose the answer"),
    ("C2", "what is the SI unit of energy?", ("joule", "J"),
     "a relation answer in the wording of the school question"),
    ("C3", "what is energy converted to?", ("power", "converts_to"),
     "a relation read in the direction the word gives"),
    ("C4", "what is energy related to?", ("force", "related_to"),
     "a direct relation lookup"),
    ("C5", "what is the unit of the quantity energy converts to?",
     ("watt", "energy", "converts_to", "power"),
     "two steps: energy converts_to power, power measured_in watt"),
    ("C6", "what is the SI unit of the quantity that energy converts to?",
     ("watt",),
     "the same two-step chain in the SI-unit wording"),
    ("C7", "what is the dimension of the quantity energy converts to?",
     ("L^2 M T^-3",),
     "the chain ends at power's dimension from the lexicon"),
    ("C8", "what is the dimension of the quantity that power is a derivative of?",
     ("L^2 M T^-2",),
     "the chain ends at energy's dimension from the lexicon"),
    ("C9", "what is the dimension of the quantity that voltage drives?",
     ("I",),
     "the lexicon relation composes with the physics register dimension"),
    ("C10", "what is the unit of the quantity that force causes?",
     ("meter_per_second_squared", "acceleration"),
     "the lexicon relation composes with the measured_in relation"),
    ("C11", "what is the unit of the quantity that work is a form of?",
     ("joule", "work", "form_of", "energy"),
     "the reverse of form_of composes with measured_in"),
    ("C12", "what is hot in tea?",
     ("363 K", "tea", "position 7/8"),
     "a judge word read in its named comparison class"),
    ("C13", "what does force cause?", ("acceleration", "causes"),
     "a question-shaped relation read"),
    ("C14", "is cold in stellar_surface hotter than hot in tea?",
     ("yes", "8000", "363"),
     "the relative-measure comparative already held by the repository"),
)

#: Paraphrase dialogues: id, question, required fragments, note.
PARAPHRASES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("P1", "what does acceleration mean?",
     ("rate of change of velocity", "m/s^2", "kinematics"),
     "meaning paraphrase of D1"),
    ("P2", "define acceleration",
     ("rate of change of velocity", "m/s^2", "L T^-2"),
     "define paraphrase of D1"),
    ("P3", "in what unit is energy measured?", ("joule", "J"),
     "unit question paraphrase of C1"),
    ("P4", "which unit measures energy?", ("joule", "J"),
     "another unit question paraphrase of C1"),
    ("P5", "what does energy convert to?", ("power",),
     "relation paraphrase of C3"),
    ("P6", "energy converts to what?", ("power",),
     "the object in focus paraphrase of C3"),
    ("P7", "what is the formula for speed?",
     ("speed = distance / time", "a distance"),
     "formula paraphrase of D7"),
    ("P8", "what is the law of force?",
     ("force = mass x acceleration", "a mass"),
     "law paraphrase of the force law"),
    ("P9", "define a foot", ("0.3048", "metre", "1959"),
     "define paraphrase of D6"),
    ("P10", "what does carbon mean?",
     ("Carbon", "6", "[He]2s2 2p2"),
     "meaning paraphrase of D4"),
    ("P11", "what unit is the quantity that power is a derivative of measured in?",
     ("joule",),
     "chain paraphrase of C5"),
    ("P12", "what does hot mean for tea?", ("363 K", "tea"),
     "context paraphrase of C12"),
    ("P13", "what is the dimension of the quantity that force causes?",
     ("L T^-2",),
     "dimension paraphrase of C9"),
    ("P14", "what does voltage drive?", ("current",),
     "relation paraphrase of the voltage chain"),
)

#: Refusal controls: id, question, reason marker, required fragments, note.
#: The reason marker is a phrase the refusal must contain; the fragments must
#: all be named.  No control may be answered.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...], str], ...] = (
    ("R1", "is 40 degrees Celsius hot?",
     "meaning incomplete", ("hot", "comparison class", "tea", "stellar_surface"),
     "a judge word without its comparison class is underivable"),
    ("R2", "is the water hot?",
     "meaning incomplete", ("hot", "comparison class", "tea"),
     "the object does not supply the missing comparison class"),
    ("R3", "is it hot?",
     "meaning incomplete", ("hot", "comparison class"),
     "a pronoun object still leaves the class missing"),
    ("R4", "what is hot in walking?",
     "class mismatch", ("hot", "temperature", "walking"),
     "a comparison class of the wrong quantity is refused"),
    ("R5", "what is the pH of pure water at 50 degrees Celsius?",
     "asks at", ("25 degrees celsius", "50 degrees celsius"),
     "the fact holds at one condition, not another"),
    ("R6", "what is the unit of the quantity temperature is related to?",
     "underivable", ("heat", "measured_in"),
     "the relation reaches a quantity with no harvested unit"),
    ("R7", "what is the unit of flarg?",
     "no harvested definition", ("flarg",),
     "an unknown term is refused by name"),
    ("R8", "what is the unit of the quantity energy consumes?",
     "underivable", ("energy", "consumes"),
     "an unknown relation is refused by name"),
)

#: Old answers/routes: id, question, required fragment, note.
OLD_CONTROLS: Tuple[Tuple[str, str, str, str], ...] = (
    ("O1", "what is the SI unit of force?", "newton",
     "the Phase 296 science fact"),
    ("O2", "what is the derivative of position?", "velocity",
     "the inverse relation of Phase 98"),
    ("O3", "what is the atomic weight of carbon?", "12.011",
     "the field surface read"),
    ("O4", "convert 3 metres to feet", "9.8425",
     "the exact unit conversion"),
    ("O5", "what is 2 + 2?", "4", "exact arithmetic"),
    ("O6", "what is velocity the derivative of?", "position",
     "the direct relation query"),
    ("O7", "what is the dimension of force?", "L M T^-2",
     "the dimension-field read"),
    ("O8", "describe energy", "energy", "the ordinary describe query"),
)

#: The eight marks declared before the first run.
MARKS: Tuple[str, ...] = ("H1", "H2", "M1", "M2", "M3", "R1", "R2", "O1")

#: Minimum harvested full-meaning records by source, declared before the run.
HARVEST_MINIMUMS = {
    "prose": 45,
    "yaml": 582,
    "physics": 726,
    "chemistry": 118,
    "molecules": 51,
    "mathematics": 22,
    "harmonics": 28,
    "lexicon": 149,
    "units": 17,
    "laws": 2,
    "forms": 22,
    "facts": 4,
    "measure_words": 64,
    "derivations": 87,
}
