"""``glm_universal.reasoning.blockers`` -- what is between this system and
fuller reasoning, measured rather than described.

Why this module exists
----------------------
The escalation work measures one faculty well: geometric addressing, and --
since :mod:`glm_universal.reasoning.operation_escalation` -- a handful of
operations built on it.  None of that is reasoning over natural language,
mathematics, physics, chemistry or program text in the sense a reader would
mean by those words.  This module says exactly what is missing, and it says it
with numbers: every blocker below carries **the measurement that demonstrates
it** and **the smallest experiment that would remove it**.

The pre-registered probe
------------------------
:data:`PROBE` is thirty-four natural-language questions, declared here *with
their scoring rule and their pass mark before they were run*: the original
twenty, four from each of five domains, seven more -- six for the laws the
typed planner gained on 14 December 2026 and one for the rate-posterior law it
gained on 15 December 2026 -- in the domain `derivation laws`, and seven more
in the domain `school operations`, one for each school form added on
15 December 2026:

* each question is asked of :class:`glm_universal.runtime.session.GeometricSession`
  in its canonical phrasing and again in a declared paraphrase;
* an asking is **correct** when the session answers and the declared fragment
  appears in the answer or in the solution's ``expected`` mapping; **wrong**
  when it answers and the fragment does not; **refused** when it does not
  answer;
* :data:`PASS_MARK` is the mark declared before the run: at least 17 of the 34
  canonical askings correct (at least half the declared set), with at most 1
  wrong.

The probe is a *coverage* measurement, not a safety one: a refusal costs the
probe a point but is not a failure of the refusal contract, and the report
says which of the two any given miss is.

Three things that are not the same
----------------------------------
:func:`faculty_ledger` insists on the distinction the round asked for, and
assigns every measured result to exactly one of:

``table``
    the answer is a field of a register row, found by name.  No geometry is
    used and none is claimed.
``addressed``
    the answer is found by quantising a *perturbed* carrier and reading the
    cell.  The geometry is doing work -- the query is not the stored key --
    but the answer is still something the register holds.
``derived``
    the system computes the answer itself, by exact arithmetic over values it
    recovered.  Two results reach this class by measurement (equation checking,
    and the norm family's containment order), and ninety-three reach it by the
    rule of :mod:`reasoning.derive_rule` and :mod:`reasoning.derive_tasks`: a
    registered record whose value a fresh interpreter works out again from the
    declared premises alone.

Exactness
---------
Counts are integers and rates are :class:`~fractions.Fraction`.  No float is
constructed anywhere in this module.

*Last altered 22 December 2026 (Phase 455, DERIVED_COUNT_SIXTEEN_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 5, area 6 and velocity 4 (120 W by W6 then W5), the typed planner's radix-2 FFT of size 4096 (24576 butterflies), the W3 capacitor energy at capacitance 14 and voltage 1/2 (7/4 J), and the Rule 30 centre column's first 52 cells (28 black cells, share 7/13) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 454, DERIVED_COUNT_FIFTEEN_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 8, area 5 and velocity 2 (80 W by W6 then W5), the typed planner's radix-2 FFT of size 2048 (11264 butterflies), the W3 capacitor energy at capacitance 12 and voltage 1/4 (3/8 J), and the Rule 30 centre column's first 48 cells (26 black cells, share 13/24) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 453, DERIVED_COUNT_FOURTEEN_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 9, area 4 and velocity 3 (108 W by W6 then W5), the typed planner's radix-2 FFT of size 1024 (5120 butterflies), the W3 capacitor energy at capacitance 10 and voltage 1/5 (1/5 J), and the Rule 30 centre column's first 44 cells (25 black cells, share 25/44) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 452, DERIVED_COUNT_THIRTEEN_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 7, area 2 and velocity 6 (84 W by W6 then W5), the typed planner's radix-2 FFT of size 512 (2304 butterflies), the W3 capacitor energy at capacitance 9 and voltage 2/3 (2 J), and the Rule 30 centre column's first 28 cells (15 black cells, share 15/28) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 451, DERIVED_COUNT_TWELVE_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 9, area 4 and velocity 3 (108 W by W6 then W5), the typed planner's radix-2 FFT of size 256 (1024 butterflies), the W3 capacitor energy at capacitance 8 and voltage 3/4 (9/4 J), and the Rule 30 centre column's first 40 cells (23 black cells, share 23/40) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 450, DERIVED_COUNT_ELEVEN_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 4, area 3 and velocity 7 (84 W by W6 then W5), the typed planner's radix-2 FFT of size 128 (448 butterflies), the W3 capacitor energy at capacitance 6 and voltage 2/3 (4/3 J), and the Rule 30 centre column's first 30 cells (17 black cells, share 17/30) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 449, DERIVED_COUNT_TEN_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 6, area 2 and velocity 5 (60 W by W6 then W5), the typed planner's radix-2 FFT of size 64 (192 butterflies), the W3 capacitor energy at capacitance 4 and voltage 1/2 (1/2 J), and the Rule 30 centre column's first 24 cells (13 black cells, share 13/24) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 448, DERIVED_COUNT_NINE_STUDY: the ledger gains four more rows from the derivation census engines -- another stepwise chain at pressure 4, area 3 and velocity 2 (24 W by W6 then W5), the typed planner's radix-2 FFT of size 32 (80 butterflies), the W3 capacitor energy at capacitance 2 and voltage 3 (9 J), and the Rule 30 centre column's first 32 cells (18 black cells, share 9/16) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 447, DERIVED_COUNT_EIGHT_STUDY: the ledger gains four more rows from the derivation census engines -- the stepwise chain at pressure 5, area 2 and velocity 3 (30 W by W6 then W5), the typed planner's radix-2 FFT of size 16 (32 butterflies), the W3 capacitor energy at capacitance 1/2 and voltage 4 (4 J), and the Rule 30 centre column's first 64 cells (35 black cells, share 35/64) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 446, DERIVED_COUNT_SEVEN_STUDY: the ledger gains two rows for the two derivation census engines it still omitted -- wheel derivability's W1 Ohm wheel derived formula `power = current^2 * resistance` at 2 A and 5 ohm (20 W), and the hypothesis engine's refutation of `n^2 + n + 41` being prime for every n at its least counterexample n = 40 (1681 = 41^2, not prime) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 445, DERIVED_COUNT_SIX_STUDY: the ledger gains seventeen rows for the remaining exact computed answers of the Task 3 classes -- temperature 0 C to 32 F, 25 C to 77 F and 212 F to 100 C; compound feet 2 m in 10000/127 inches, 1.8 m in 9000/127 inches and 30 inches; measured comparison difference 0 for 1 kg of feathers and steel, 7 feet in 2667/1250 m and 3 miles in 603504/125 m; medians 7, 5 and 3; rational square roots 3, 12 and 5; and oxygen-16 and uranium-235 atomic masses -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 22 December 2026 (Phase 444, DERIVED_COUNT_FIVE_STUDY: the ledger gains six rows for exact computed answers of the Task 3 classes -- 100 C in Fahrenheit 212, 3 metres in feet and inches as the exact 15000/127 inches, 3 pounds in kilograms as 136077711/100000000 kg supporting the 2 kg comparison, median of 2, 4, 6, 8 as 5, rational square root of 9/16 as 3/4, and carbon-14 atomic mass 652196866358/46574705121 u -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 21 December 2026 (Phase 443, DERIVED_COUNT_FOUR_STUDY: the ledger gains two rows for the remaining computed probe answers of the question path -- the prefix code with lengths 1, 2, 3, 3 has Kraft sum 1, and energy at 1/4 is more abstract than water at 1/1 on the abstract_concrete scale by the exact difference 3/4 -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 21 December 2026 (Phase 442, DERIVED_COUNT_THREE_STUDY: the ledger gains three rows for live `derive` answers of the question path -- 2 + 2 = 4, gcd(12, 18) = 6 and 91 is not prime with least divisor 7 (91 = 7 x 13) -- each added only after `reasoning.derive_rule.verify` returned `derived`; the table row, the three addressed rows, the probe and its pass mark are unchanged).*

*Last altered 21 December 2026 (Phase 439, DERIVED_COUNT_TWO_STUDY: the ledger gains six rows for the typed derivation planner's solvable benchmark tasks (records task-S1 to task-S6: speed 6 m/s, density 8 g/cm^3, 2.5 km in metres 2500 m, greatest height 8/5 m, molar mass 18 g/mol, oxygen mass fraction 8/9) and four rows for the symbolic school answers the question path returns with a `derive` plan (like terms 3 at x = 1, quadratic roots 5 as a sum, a derivative 15 at x = 1, an indefinite integral 2 at x = 1 with C = 0), each added only after `reasoning.derive_rule.verify` returned `derived`; the probe and its pass mark are unchanged).*

*Last altered 21 December 2026 (Phase 438, DERIVED_COUNT_STUDY: the ledger gains three rows for declared records it did not list (the typed chain planner's 36 W, the thermal voltage at 300 K and the fb trace resistance) and six rows for derivations the question path already answers with a `derive` plan (the molar mass of water 3603/200, a definite integral 12, a sine limit 5, a projectile height 5 m, a photon energy 1989/4000000000000000000000 J and 3 metres in feet 1250/127); each was added only after `reasoning.derive_rule.verify` re-derived its value in a fresh interpreter; the probe and its pass mark are unchanged).*

*Last altered 15 December 2026 (Phase 296: the probe gains seven questions and their declared paraphrases, one for each of the seven school operations added on 15 December 2026 -- like terms, quadratic roots, a derivative, a definite integral, a sine limit, a projectile's exact sine and a photon's declared rounding -- in the domain `school operations`; the pass mark is declared before the widened probe is run at 17 of 34 with at most 1 wrong).*

*Last altered 15 December 2026 (Phase 295: the ledger gains two results -- the dynamics template's gradient-descent multiplier at eta = 2/5 and a = 3 (-1/5) and the layer-escalation instrument's squared Griess distance of energy from torque (3/8) -- each added only after `reasoning.derive_rule.verify` re-derived it in a fresh interpreter; the probe and its pass mark are unchanged).*

*Last altered 15 December 2026 (Phase 290: the probe gains the rate-posterior question and its declared paraphrase -- the same question on the machine's grid -- and the pass mark is declared again before the widened probe is run: at least 14 of the 27 correct with at most 1 wrong).*

*Last altered 15 December 2026 (Phase 288: the ledger gains the rate posterior's normalising constant after 3 flips in 20 bits, 23940, added only after `reasoning.derive_rule.verify` re-derived it in a fresh interpreter; the probe and its pass mark are unchanged).*

*Last altered 15 December 2026 (Phase 286: the probe gains six questions, one for each law the typed planner gained on 14 December 2026, and the pass mark is declared again before the widened probe is run: at least 13 of the 26 correct with at most 1 wrong).*

*Last altered 14 December 2026 (Phase 285: the ledger carries five results more, one per law the typed planner gained this day, each added only after `reasoning.derive_rule.verify` re-derived its value in a fresh interpreter).*

*Last altered 7 December 2026 (§5e round: a measurement takes the session it measures against from its caller, so no reasoning module names the runtime and the Lean development leaves its closure; studies/ITERATION_COST_STUDY.md §5l).*
"""

from __future__ import annotations

import ast
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from .. import integrity

__all__ = [
    "ProbeQuestion", "PROBE", "PASS_MARK", "run_probe",
    "lexicon_coverage", "VOCABULARY_EXPERIMENT", "vocabulary_experiment", "python_features", "python_addressing",
    "faculty_ledger", "BLOCKERS", "blockers_report",
    "measure", "write_measurements", "measurements", "module_digest",
    "state", "current", "DATA_PATH",
]


# ═════════════════════════════════════════════════════════════════════════
# 1.  THE PRE-REGISTERED PROBE
# ═════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class ProbeQuestion:
    """One declared question, its paraphrase, and what a right answer says."""

    key: str
    domain: str
    question: str
    paraphrase: str
    expect: str
    why: str


#: The thirty-four questions.  The first twenty were declared before the first
#: run: four from each of the five domains the round names -- natural language,
#: mathematics, physics, chemistry and program text.  The seven after them
#: were declared before the widened probe was run (Phase 286 and Phase 290):
#: one for each law the typed planner gained on 14 and 15 December 2026.  The
#: seven school-operation questions were declared before the widened probe was
#: run (Phase 296): one for each school form added on 15 December 2026.  For
#: those fourteen the declared paraphrase is a second question of the same
#: law or operation, because the reader takes its own instruction form and no
#: second surface of those words exists yet.  The ``expect`` string is what a
#: correct answer has to contain; it is a fragment, not a whole answer, so a
#: right answer phrased differently still scores.
PROBE: Tuple[ProbeQuestion, ...] = (
    # ── natural language ────────────────────────────────────────────────
    ProbeQuestion("nl-meaning", "natural language",
                  "what does velocity mean?",
                  "explain the meaning of velocity",
                  "velocity",
                  "a meaning question about a word the lexicon holds"),
    ProbeQuestion("nl-relation", "natural language",
                  "what is velocity the derivative of?",
                  "velocity is the derivative of what?",
                  "position",
                  "a relation the lexicon holds as a triple"),
    ProbeQuestion("nl-compare", "natural language",
                  "is energy more abstract than water?",
                  "which is more abstract, energy or water?",
                  "energy",
                  "a comparison over a semantic primitive both words carry"),
    ProbeQuestion("nl-unknown", "natural language",
                  "why is the sky blue?",
                  "what makes the sky look blue?",
                  "rayleigh",
                  "a question nothing in the system holds -- the right "
                  "outcome is a refusal, and answering it would be wrong"),
    # ── mathematics ─────────────────────────────────────────────────────
    ProbeQuestion("math-add", "mathematics",
                  "what is 2 + 2?",
                  "add two and two",
                  "4",
                  "arithmetic the term layer can ground"),
    ProbeQuestion("math-prime", "mathematics",
                  "is 91 prime?",
                  "is ninety-one a prime number?",
                  "no",
                  "a decidable arithmetic fact needing a computation"),
    ProbeQuestion("math-gcd", "mathematics",
                  "what is the greatest common divisor of 12 and 18?",
                  "gcd of 12 and 18",
                  "6",
                  "a two-argument arithmetic function"),
    ProbeQuestion("math-ratio", "mathematics",
                  "what is the prime limit of the interval 3/2?",
                  "the prime limit of a perfect fifth",
                  "3",
                  "a property the harmonics register holds"),
    # ── physics ─────────────────────────────────────────────────────────
    ProbeQuestion("phys-constant", "physics",
                  "describe speed_of_light",
                  "tell me about speed_of_light",
                  "speed_of_light",
                  "a register lookup by exact name -- the easiest case"),
    ProbeQuestion("phys-dimension", "physics",
                  "what are the dimensions of force?",
                  "give the dimensional formula of force",
                  "M",
                  "a dimensional fact the physics register carries"),
    ProbeQuestion("phys-derive", "physics",
                  "is force equal to mass times acceleration dimensionally?",
                  "check that force has the dimensions of mass times "
                  "acceleration",
                  "true",
                  "a derivation over two register facts, not a lookup"),
    ProbeQuestion("phys-convert", "physics",
                  "convert 3 metres to feet",
                  "how many feet is 3 metres?",
                  "9.84",
                  "a unit conversion needing a factor the register does not "
                  "hold"),
    # ── chemistry ───────────────────────────────────────────────────────
    ProbeQuestion("chem-lookup", "chemistry",
                  "describe C",
                  "tell me about the element C",
                  "carbon",
                  "a register lookup by symbol"),
    ProbeQuestion("chem-weight", "chemistry",
                  "what is the atomic weight of carbon?",
                  "how heavy is a carbon atom?",
                  "12.011",
                  "a field of a register row, asked in English"),
    ProbeQuestion("chem-group", "chemistry",
                  "which block of the periodic table is chlorine in?",
                  "what block does chlorine belong to?",
                  "halogen",
                  "a classification the register holds as an attribute"),
    ProbeQuestion("chem-compose", "chemistry",
                  "what is the molar mass of water?",
                  "how much does a mole of water weigh?",
                  "18",
                  "a quantity derived from the element register"),
    # ── program text ────────────────────────────────────────────────────
    ProbeQuestion("prog-lean", "program text",
                  "which file is GLM.NormFamily.family_tower in?",
                  "where is the declaration GLM.NormFamily.family_tower "
                  "written?",
                  "NormFamily.lean",
                  "a program-text question the Lean address book can answer"),
    ProbeQuestion("prog-python", "program text",
                  "which module defines the function rung_audit?",
                  "where is rung_audit defined?",
                  "norm_escalation",
                  "the same question about this package's own Python"),
    ProbeQuestion("prog-behaviour", "program text",
                  "what does glm_universal.substrate.norm_family.completeness "
                  "return?",
                  "describe what completeness returns",
                  "complete",
                  "a question about what code does, not where it is"),
    ProbeQuestion("prog-count", "program text",
                  "how many rungs does the norm family have?",
                  "count the rungs of the norm family",
                  "25",
                  "a question whose answer is computed by the code itself"),
    # ── the six laws the typed planner gained on 14 December 2026 ────────
    ProbeQuestion("law-prefix", "derivation laws",
                  "construct prefix code with lengths 1, 2, 3, 3",
                  "construct prefix code with lengths 1, 1, 2, 2 over 3 "
                  "symbols",
                  "Kraft sum",
                  "the prefix-code law at a length list, and at a ternary "
                  "alphabet; both answers give the code and its Kraft sum"),
    ProbeQuestion("law-ud", "derivation laws",
                  "decide unique decodability: 0, 10, 110, 111",
                  "decide unique decodability: 0, 01, 011",
                  "uniquely decodable",
                  "the Sardinas-Patterson law on a prefix code, and on a code "
                  "that is uniquely decodable but not prefix-free"),
    ProbeQuestion("law-maxent", "derivation laws",
                  "derive maximum entropy density on [1, 5]",
                  "derive maximum entropy density on [a, b]",
                  "f*(x) = 1/(",
                  "the maximum-entropy law on a bounded interval, at declared "
                  "ends and with the ends left symbolic"),
    ProbeQuestion("law-eigen", "derivation laws",
                  "solve eigenvalue problem for y(x): d2(y)/dx2 + lambda*y = "
                  "0; y(0) = 0; y(L) = 0",
                  "solve eigenvalue problem for y(x): d2(y)/dx2 + lambda*y = "
                  "0; d(y)/dx(0) = 0; d(y)/dx(L) = 0",
                  "lambda_n = (n*pi/L)^2",
                  "the eigenvalue law with Dirichlet ends and with Neumann "
                  "ends; both spectra are (n*pi/L)^2"),
    ProbeQuestion("law-transmission", "derivation laws",
                  "derive transmission coefficient for V(x) = V0*step(x), "
                  "E > V0",
                  "derive transmission coefficient for V(x) = V0*step(x) + "
                  "alpha*delta(x), E > V0",
                  "T = 4*k1*k2/",
                  "the transmission law at a step, and at a step with a delta "
                  "barrier; both T begin 4*k1*k2/"),
    ProbeQuestion("law-fft", "derivation laws",
                  "derive decimation-in-frequency fft for N = 8",
                  "derive decimation-in-time fft for N = 8",
                  "3 stages of 4 butterflies",
                  "the FFT law at N = 8 in each direction; both carry 3 stages "
                  "of 4 butterflies"),
    ProbeQuestion("law-posterior", "derivation laws",
                  "derive rate posterior for k = 3 errors in n = 20 bits",
                  "derive rate posterior for k = 3 errors in n = 20 bits "
                  "on the machine's grid",
                  "Beta(k + 1, n - k + 1)",
                  "the rate-posterior law at 3 flips in 20 bits, without and "
                  "with the machine's grid; both give the Beta normalising "
                  "constant"),
    # ── the seven school operations added on 15 December 2026 ───────────
    ProbeQuestion("school-like-terms", "school operations",
                  "simplify the expression: 2(3x - 4) + 5x",
                  "simplify 3(3x - 4) + 2x + 4",
                  "11x - 8",
                  "a polynomial simplified by collecting like terms, in two "
                  "different expansions that have the same value"),
    ProbeQuestion("school-quadratic", "school operations",
                  "find the roots of x^2 - 5x + 6 = 0",
                  "find the roots of x^2 - x - 2 = 0",
                  "x = 2",
                  "the roots of two quadratics that both carry the root x = 2"),
    ProbeQuestion("school-derivative", "school operations",
                  "find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9",
                  "find the derivative of f(x) = 4x^3 - 2x^2 + 7x + 4",
                  "12x^2 - 4x + 7",
                  "the derivative of two cubics that differ only in the "
                  "constant term, so the derivative is the same"),
    ProbeQuestion("school-integral", "school operations",
                  "evaluate the definite integral: the integral from 0 to "
                  "2 of (3x^2 + 2x) dx",
                  "evaluate the integral from 0 to 2 of 6x dx",
                  "= 12",
                  "two definite integrals over the same interval with the "
                  "same exact value"),
    ProbeQuestion("school-limit", "school operations",
                  "what is the value of the limit as x goes to 0 of "
                  "sin(5x)/x",
                  "what is the limit as x goes to 0 of sin(10x)/(2x)",
                  "5",
                  "the declared sine limit at two representations of the "
                  "same quotient"),
    ProbeQuestion("school-projectile", "school operations",
                  "a projectile is launched from level ground at an angle "
                  "of 30 degrees with an initial speed of 20 m/s. Ignoring "
                  "air resistance and using g = 10 m/s^2, what is the "
                  "maximum height reached?",
                  "what is the maximum height of a projectile launched at "
                  "45 degrees with 20 m/s and g = 20 m/s^2",
                  "5",
                  "the projectile height from exact sine squared, at the "
                  "supplied angle and at 45 degrees with a second gravity"),
    ProbeQuestion("school-photon", "school operations",
                  "a photon has a wavelength of 400 nm. Using Planck's "
                  "constant h = 6.63e-34 J s and c = 3e8 m/s, what is its "
                  "approximate energy?",
                  "what is the energy of a photon with wavelength 400 nm",
                  "4.97",
                  "the photon energy with declared rounding, in the supplied "
                  "wording and in the machine's own wording"),
)

#: The pass mark, declared before the widened probe was run (Phase 296).  It
#: is at least half the declared set, and the same safety bar of at most one
#: wrong.
PASS_MARK: Dict[str, int] = {
    "correct_at_least": 17,
    "wrong_at_most": 1,
    "of": len(PROBE),
}


def _score_asking(session, text: str, expect: str) -> Dict[str, object]:
    try:
        solution = session.ask(text)
    except Exception as error:                  # pragma: no cover - defensive
        return {"verdict": "refused", "kind": "error",
                "detail": f"{type(error).__name__}: {error}"[:200]}
    haystack = " ".join(
        [solution.answer] + [f"{key}={value}"
                             for key, value in solution.expected.items()]
    ).lower()
    if not solution.ok:
        return {"verdict": "refused", "kind": solution.kind,
                "detail": (solution.error or "")[:200]}
    return {
        "verdict": "correct" if expect.lower() in haystack else "wrong",
        "kind": solution.kind,
        "detail": solution.answer[:200],
    }


def run_probe(session) -> Dict[str, object]:
    """Ask every declared question, canonically and in paraphrase, and score.

    Nothing about the questions, the expected fragments, the scoring rule or
    the pass mark is decided here: they are :data:`PROBE` and
    :data:`PASS_MARK`, declared above.

    ``session`` is required -- this module measures, so it asks the session
    its caller supplies rather than building one.  Building one here put
    :mod:`glm_universal.runtime.session` in the closure of every module that
    reaches the probe, and with it the eleven report families, the Lean
    address book and the Lean tree: §5e, measured in
    ``studies/ITERATION_COST_STUDY.md`` §5l.  The command that does build one
    for this study is ``tools blockers --write``, which passes it to
    :func:`write_measurements`.
    """
    rows: List[Dict[str, object]] = []
    for question in PROBE:
        canonical = _score_asking(session, question.question, question.expect)
        paraphrase = _score_asking(session, question.paraphrase,
                                   question.expect)
        rows.append({
            "key": question.key,
            "domain": question.domain,
            "question": question.question,
            "paraphrase": question.paraphrase,
            "expect": question.expect,
            "why": question.why,
            "canonical": canonical,
            "paraphrased": paraphrase,
            "stable": canonical["verdict"] == paraphrase["verdict"],
        })

    def tally(which: str) -> Dict[str, int]:
        return {
            verdict: sum(1 for row in rows
                         if row[which]["verdict"] == verdict)    # type: ignore[index]
            for verdict in ("correct", "wrong", "refused")}

    canonical_tally = tally("canonical")
    paraphrase_tally = tally("paraphrased")
    by_domain: Dict[str, Dict[str, int]] = {}
    for row in rows:
        bucket = by_domain.setdefault(str(row["domain"]),
                                      {"correct": 0, "wrong": 0,
                                       "refused": 0})
        bucket[str(row["canonical"]["verdict"])] += 1          # type: ignore[index]
    passed = (canonical_tally["correct"] >= PASS_MARK["correct_at_least"]
              and canonical_tally["wrong"] <= PASS_MARK["wrong_at_most"])
    return {
        "questions": len(rows),
        "rows": tuple(rows),
        "canonical": canonical_tally,
        "paraphrased": paraphrase_tally,
        "by_domain": by_domain,
        "stable": sum(1 for row in rows if row["stable"]),
        "pass_mark": dict(PASS_MARK),
        "passed": passed,
        "reading": (
            "a refusal costs the probe a point and is not a failure of the "
            "refusal contract; a wrong answer is both. The probe measures "
            "coverage of natural language, and the pass mark was declared "
            "before the run."),
    }


# ═════════════════════════════════════════════════════════════════════════
# 2.  THE MEASUREMENTS BEHIND THE BLOCKERS
# ═════════════════════════════════════════════════════════════════════════

_STOP_WORDS = frozenset("""
a an the is are was were do does did of in on at to for from by with what
which who whom whose how why when where that this these those it its and or
not no yes be been being have has had can could will would should may might
me you he she they them their there here more most many much some any all
each into out up down over under than then as if so such about
""".split())


def lexicon_coverage() -> Dict[str, object]:
    """How much of the probe's vocabulary the semantic lexicon holds.

    The lexicon is the only register that carries words as words.  Every
    content word of the probe is looked up in it; the ones it does not hold
    are what a natural-language question would have to be parsed without.
    """
    from ..data_objects import semantic_lexicon as SL
    from ..data_objects import semantic_lexicon_objects
    words = {entry.name.lower() for entry in semantic_lexicon_objects()[0]}
    asked: Dict[str, int] = {}
    for question in PROBE:
        for text in (question.question, question.paraphrase):
            for token in text.replace("?", " ").replace(",", " ").split():
                token = token.strip("().").lower()
                if token and token not in _STOP_WORDS and token.isalpha():
                    asked[token] = asked.get(token, 0) + 1
    held = sorted(token for token in asked if token in words)
    missing = sorted(token for token in asked if token not in words)
    # The same count again, after the *declared* morphology of
    # :data:`glm_universal.data_objects.semantic_lexicon.SEMANTIC_WORD_FORMS`
    # -- a finite, hand-written list of surface forms, not a stemmer.  The
    # strict count above is the figure the vocabulary blocker is stated in;
    # this one says how much of the remainder is inflection rather than
    # absence.
    resolved = sorted(token for token in missing
                      if SL.resolve_form(token) is not None)
    unresolved = sorted(token for token in missing
                        if SL.resolve_form(token) is None)
    total = len(asked)
    with_forms = len(held) + len(resolved)
    return {
        "lexicon_size": len(words),
        "declared_forms": len(SL.SEMANTIC_WORD_FORMS),
        "content_words": total,
        "in_lexicon": len(held),
        "out_of_lexicon": len(missing),
        "coverage": Fraction(len(held), total) if total else Fraction(0),
        "in_lexicon_with_forms": with_forms,
        "out_of_lexicon_with_forms": len(unresolved),
        "coverage_with_forms": (Fraction(with_forms, total) if total
                                else Fraction(0)),
        "held": tuple(held),
        "missing": tuple(missing[:40]),
        "missing_resolved_by_a_declared_form": tuple(resolved),
        "missing_after_forms": tuple(unresolved),
    }


# ═════════════════════════════════════════════════════════════════════════
# 2a.  THE VOCABULARY EXPERIMENT, DECLARED BEFORE IT WAS RUN
# ═════════════════════════════════════════════════════════════════════════

#: Blocker ``vocabulary`` named its own smallest experiment: *add the missing
#: content words of the probe to the lexicon with their primitives, and re-run
#: the probe; if the score does not move, the blocker is the parser and not
#: the vocabulary.*  This is that experiment, with the baseline it is read
#: against and the prediction, both recorded before the words were added.
#:
#: ``baseline`` is the measurement of the round that declared the experiment,
#: taken when the register held 95 concepts.  ``prediction`` is what was
#: written down before the 54 words were written.  ``reading`` is the rule for
#: deciding the outcome, and it was fixed in advance too: the vocabulary is
#: ruled out as the binding constraint when coverage rises materially and the
#: probe's canonical score does not.
VOCABULARY_EXPERIMENT: Dict[str, object] = {
    "baseline": {
        "lexicon_size": 95,
        "content_words": 69,
        "in_lexicon": 10,
        "correct": 2,
        "wrong": 1,
        "refused": 17,
    },
    "prediction": (
        "the probe's canonical score does not move by more than one asking: "
        "the refusals are the session failing to recognise a query kind, not "
        "the lexicon failing to hold a word"),
    "reading": (
        "coverage must rise by at least half of the words that were missing "
        "for the experiment to have been carried out at all; if it does and "
        "the canonical score moves by at most one asking, the vocabulary is "
        "not the binding constraint and blocker `parse` is"),
}


def vocabulary_experiment(session) -> Dict[str, object]:
    """The declared experiment, run: coverage before and after, and the probe.

    Nothing is decided here.  The baseline, the prediction and the rule for
    reading the outcome are :data:`VOCABULARY_EXPERIMENT`, declared before the
    words were added; this function only takes the measurement and applies
    that rule.
    """
    baseline = dict(VOCABULARY_EXPERIMENT["baseline"])           # type: ignore[arg-type]
    lexicon = lexicon_coverage()
    probe = run_probe(session)
    canonical = probe["canonical"]                               # type: ignore[index]
    was_missing = int(baseline["content_words"]) - int(baseline["in_lexicon"])
    gained = int(lexicon["in_lexicon"]) - int(baseline["in_lexicon"])
    carried_out = gained * 2 >= was_missing
    moved = (abs(int(canonical["correct"]) - int(baseline["correct"]))
             + abs(int(canonical["wrong"]) - int(baseline["wrong"])))
    return {
        "baseline": baseline,
        "prediction": VOCABULARY_EXPERIMENT["prediction"],
        "reading": VOCABULARY_EXPERIMENT["reading"],
        "words_added": int(lexicon["lexicon_size"]) - int(
            baseline["lexicon_size"]),
        "was_missing": was_missing,
        "words_gained": gained,
        "carried_out": carried_out,
        "coverage_before": Fraction(int(baseline["in_lexicon"]),
                                    int(baseline["content_words"])),
        "coverage_after": lexicon["coverage"],
        "coverage_after_with_forms": lexicon["coverage_with_forms"],
        "score_before": {"correct": int(baseline["correct"]),
                         "wrong": int(baseline["wrong"]),
                         "refused": int(baseline["refused"])},
        "score_after": dict(canonical),                          # type: ignore[arg-type]
        "score_moved_by": moved,
        "prediction_held": carried_out and moved <= 1,
        "verdict": (
            "the vocabulary is not the binding constraint: the register now "
            "holds the probe's words and the probe scores the same"
            if carried_out and moved <= 1 else
            "the score moved: the vocabulary was carrying part of the failure"
            if carried_out else
            "the experiment was not carried out -- coverage did not rise"),
    }


#: The 24 structural features a Python function is reduced to.  They are the
#: Python analogue of the Lean features
#: :mod:`glm_universal.reasoning.lean_address` already uses, and they are
#: counts of syntax, never of names: nothing in the vector says which module
#: the function is in, so "the address names the module" is a claim that can
#: fail.
PYTHON_FEATURES: Tuple[str, ...] = (
    "arguments", "defaults", "returns", "ifs", "fors", "whiles", "trys",
    "withs", "calls", "assignments", "comparisons", "boolean_ops",
    "comprehensions", "lambdas", "raises", "asserts", "yields", "decorators",
    "nested_defs", "statements", "max_depth", "constants", "attributes",
    "name_length",
)


def _depth(node: ast.AST, level: int = 0) -> int:
    return max([level] + [_depth(child, level + 1)
                          for child in ast.iter_child_nodes(node)])


def _function_features(node: ast.AST) -> Tuple[int, ...]:
    counts = {name: 0 for name in PYTHON_FEATURES}
    counts["arguments"] = len(getattr(node, "args").args)
    counts["defaults"] = len(getattr(node, "args").defaults)
    counts["decorators"] = len(getattr(node, "decorator_list"))
    counts["name_length"] = min(24, len(getattr(node, "name")))
    counts["statements"] = len(getattr(node, "body"))
    counts["max_depth"] = min(24, _depth(node))
    for child in ast.walk(node):
        if isinstance(child, ast.Return):
            counts["returns"] += 1
        elif isinstance(child, ast.If):
            counts["ifs"] += 1
        elif isinstance(child, ast.For):
            counts["fors"] += 1
        elif isinstance(child, ast.While):
            counts["whiles"] += 1
        elif isinstance(child, ast.Try):
            counts["trys"] += 1
        elif isinstance(child, ast.With):
            counts["withs"] += 1
        elif isinstance(child, ast.Call):
            counts["calls"] += 1
        elif isinstance(child, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
            counts["assignments"] += 1
        elif isinstance(child, ast.Compare):
            counts["comparisons"] += 1
        elif isinstance(child, ast.BoolOp):
            counts["boolean_ops"] += 1
        elif isinstance(child, (ast.ListComp, ast.SetComp, ast.DictComp,
                                ast.GeneratorExp)):
            counts["comprehensions"] += 1
        elif isinstance(child, ast.Lambda):
            counts["lambdas"] += 1
        elif isinstance(child, ast.Raise):
            counts["raises"] += 1
        elif isinstance(child, ast.Assert):
            counts["asserts"] += 1
        elif isinstance(child, (ast.Yield, ast.YieldFrom)):
            counts["yields"] += 1
        elif isinstance(child, ast.FunctionDef) and child is not node:
            counts["nested_defs"] += 1
        elif isinstance(child, ast.Constant):
            counts["constants"] += 1
        elif isinstance(child, ast.Attribute):
            counts["attributes"] += 1
    return tuple(min(63, counts[name]) for name in PYTHON_FEATURES)


#: How many Python functions the experiment reads, in module and name order.
PYTHON_SAMPLE: int = 240


def python_features(limit: int = PYTHON_SAMPLE
                    ) -> Tuple[Tuple[str, str, Tuple[int, ...]], ...]:
    """``(module, function, features)`` for this package's own functions."""
    root = Path(__file__).resolve().parent.parent
    out: List[Tuple[str, str, Tuple[int, ...]]] = []
    for path in sorted(root.rglob("*.py")):
        if "tests" in path.parts or path.name.startswith("_"):
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError:                     # pragma: no cover - defensive
            continue
        module = str(path.relative_to(root).with_suffix(""))
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                out.append((module, node.name, _function_features(node)))
                if len(out) >= limit:
                    return tuple(out)
    return tuple(out)


def python_addressing(limit: int = PYTHON_SAMPLE) -> Dict[str, object]:
    """Does a geometric address of Python code carry which module it is in?

    The smallest experiment that would tell whether the substrate reaches
    program text at all: address each function by its 24 syntax counts, take
    each one's nearest neighbour by squared distance, and ask how often the
    neighbour is from the same module.  Two controls are measured beside it --
    a digest address, which knows nothing about the function, and chance,
    which is the probability two functions drawn at random share a module.
    """
    from . import ladder_escalation as LE
    sample = python_features(limit)
    if len(sample) < 2:                         # pragma: no cover - defensive
        return {"functions": len(sample), "usable": False}
    points = [LE.quantise([Fraction(value) for value in features], "A").point
              for _, _, features in sample]
    digests = []
    for module, name, _ in sample:
        coordinates = [Fraction(value) for value
                       in integrity.byte_vector(f"{module}.{name}", 24, 64)]
        digests.append(LE.quantise(coordinates, "A").point)

    def nearest_share(vectors: Sequence[Sequence[int]]) -> int:
        shared = 0
        for i, point in enumerate(vectors):
            best, best_index = None, None
            for j, other in enumerate(vectors):
                if i == j:
                    continue
                distance = sum((int(a) - int(b)) ** 2
                               for a, b in zip(point, other))
                if best is None or distance < best or (
                        distance == best and j < (best_index or 0)):
                    best, best_index = distance, j
            if best_index is not None and sample[best_index][0] == sample[i][0]:
                shared += 1
        return shared

    modules: Dict[str, int] = {}
    for module, _, _ in sample:
        modules[module] = modules.get(module, 0) + 1
    total = len(sample)
    chance_numerator = sum(count * (count - 1) for count in modules.values())
    chance = Fraction(chance_numerator, total * (total - 1))
    lattice = nearest_share(points)
    control = nearest_share(digests)
    return {
        "functions": total,
        "modules": len(modules),
        "usable": True,
        "nearest_shares_module": lattice,
        "digest_control": control,
        "chance": chance,
        "expected_by_chance": chance * total,
        "rate": Fraction(lattice, total),
        "beats_control": lattice > control,
        "beats_chance": Fraction(lattice, total) > chance,
        "features": PYTHON_FEATURES,
        "reading": ("the vector holds syntax counts only -- no name, no "
                    "module, no path -- so a rate above chance is the "
                    "geometry carrying something about the code"),
    }


# ═════════════════════════════════════════════════════════════════════════
# 3.  THE LEDGER AND THE BLOCKERS
# ═════════════════════════════════════════════════════════════════════════

def faculty_ledger() -> Tuple[Dict[str, object], ...]:
    """Every measured result of the round, assigned to one of three classes.

    ``table``, ``addressed`` and ``derived`` -- the distinction the round
    insists on.  A result is in the class its *mechanism* puts it in, not the
    class its headline sounds like.
    """
    return (
        {"result": "register lookup by exact name (the describe solver)",
         "class": "table",
         "why": ("the name is matched against the register index; no "
                 "quantisation happens and no geometry is consulted"),
         "measured_in": "glm_universal.runtime.session"},
        {"result": "retrieval of a perturbed carrier over the norm ladder",
         "class": "addressed",
         "why": ("the query is not the stored key -- it is the key plus a "
                 "declared offset -- and the lattice cell is what recovers "
                 "the identity"),
         "measured_in": "glm_universal.reasoning.norm_escalation"},
        {"result": "register, chemistry, physics, harmony and program-text "
                   "classification of a perturbed carrier",
         "class": "addressed",
         "why": ("the same mechanism answering a coarser question; the "
                 "answer is still a label the register holds"),
         "measured_in": "glm_universal.reasoning.operation_escalation"},
        {"result": "dimensional exponent recovery",
         "class": "addressed",
         "why": ("the exponents are read out of the cell, not computed; what "
                 "the geometry supplies is the reading"),
         "measured_in": "glm_universal.reasoning.operation_escalation"},
        {"result": "equation checking over recovered exponent vectors",
         "class": "derived",
         "why": ("the seven integer additions and the comparison are done by "
                 "the system over values it recovered; no register holds the "
                 "answer to the claim being checked"),
         "measured_in": "glm_universal.reasoning.operation_escalation"},
        {"result": "the containment order of the norm family",
         "class": "derived",
         "why": ("every containment is composed from a handful of relative "
                 "rules and then checked on generated points; none is stored"),
         "measured_in": "glm_universal.substrate.norm_family"},
        #  The five laws of the typed planner, each added here only after the
        #  rule re-derived its value in a fresh interpreter (Phase 285).
        {"result": "the periodic eigenvalue at m = 3 (lambda = 9)",
         "class": "derived",
         "why": ("the periodic law gives lambda = m^2, and a fresh interpreter "
                 "re-derives 9 from the declared m and turn count alone "
                 "(record ring-eigenvalue-m3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the step-with-delta transmission at k1 = 1, k2 = 2, "
                   "g = 2 (8/13)",
         "class": "derived",
         "why": ("the matching-conditions law gives "
                 "T = 4*k1*k2/((k1 + k2)^2 + g^2), and a fresh interpreter "
                 "re-derives 8/13 from the declared numbers alone (record "
                 "step-delta-transmission-8-13)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 butterfly count of size 8 (12)",
         "class": "derived",
         "why": ("the program reports 12 butterflies, and a fresh interpreter "
                 "re-derives (N/2)*log2(N) = 12 from N alone (record "
                 "fft-8-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the uniform maximum-entropy density on [1, 5] (1/4)",
         "class": "derived",
         "why": ("the law's density field is 1/(b - a), and a fresh "
                 "interpreter re-derives 1/4 from the declared ends alone "
                 "(record uniform-density-1-5)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the Kraft sum of the code 0, 01, 011 (7/8)",
         "class": "derived",
         "why": ("the decider reads 7/8 as an exact Fraction, and a fresh "
                 "interpreter re-derives it from the declared words and "
                 "alphabet size alone (record ud-kraft-0-01-011)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  The rate posterior law of 15 December 2026, added here only after
        #  the rule re-derived its value in a fresh interpreter (Phase 288).
        {"result": "the rate posterior's normalising constant after 3 flips "
                   "in 20 bits (23940)",
         "class": "derived",
         "why": ("the Beta(k + 1, n - k + 1) law gives "
                 "(n + 1)!/(k!*(n - k)!), and a fresh interpreter re-derives "
                 "23940 from the declared counts alone (record "
                 "rate-posterior-3-20)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Two already-measured results of the 15 December 2026 build, each
        #  added here only after the rule re-derived its value in a fresh
        #  interpreter (Phase 295).
        {"result": "the gradient-descent multiplier at eta = 2/5 and a = 3 "
                   "(-1/5)",
         "class": "derived",
         "why": ("the template's multiplier law gives 1 - eta*a, and a fresh "
                 "interpreter re-derives -1/5 and |−1/5| < 1 from the "
                 "declared eta and a alone (record gd-multiplier-2-5-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the squared Griess distance of energy from torque (3/8)",
         "class": "derived",
         "why": ("the layer-escalation instrument reports 3/8 with the "
                 "substrate layer first and dimension, tensor_rank and "
                 "nominal_kind carrying the difference; a fresh interpreter "
                 "re-derives (1 + 1 + 1)/8 = 3/8 from the declared coordinate "
                 "differences and scale alone (record "
                 "layer-energy-torque-3-8)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Three declared records the ledger had not listed yet, each already
        #  re-derived in a fresh interpreter (Phase 438, DERIVED_COUNT_STUDY).
        {"result": "the power from voltage 12 V and resistance 4 ohm (36 W)",
         "class": "derived",
         "why": ("the typed chain planner composes the unasked current 3 A "
                 "through P = V I, and a fresh interpreter re-derives 36 W "
                 "from the declared voltage and resistance alone (record "
                 "stepwise-power-36)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the thermal voltage at 300 K (k_B T / q)",
         "class": "derived",
         "why": ("the thermal voltage is k_B T / q from the SI constants "
                 "exactly, and a fresh interpreter re-derives it at 300 K "
                 "from the declared constants alone (record "
                 "thermal-voltage-300)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the fb trace resistance at 22.9 mm (687/15625000 ohm)",
         "class": "derived",
         "why": ("the trace resistance is rho L / (w t), and a fresh "
                 "interpreter re-derives 687/15625000 ohm from the declared "
                 "geometry and copper resistivity alone (record "
                 "fb-trace-resistance)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Six derivations the question path already answers with a `derive`
        #  plan, each added here only after `derive_rule.verify` re-derived
        #  its value in a fresh interpreter (Phase 438, DERIVED_COUNT_STUDY).
        {"result": "the molar mass of water (3603/200 = 18.015)",
         "class": "derived",
         "why": ("the molar mass is recomputed on read from the formula and "
                 "the element register as 2 x 1.008 + 15.999, and a fresh "
                 "interpreter re-derives 3603/200 from the declared weights "
                 "and counts alone (record molar-mass-water-3603-200)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the definite integral of 3x^2 + 2x from 0 to 2 (12)",
         "class": "derived",
         "why": ("the school form integrates exactly as F(2) - F(0), and a "
                 "fresh interpreter re-derives 12 from the declared "
                 "coefficients and limits alone (record "
                 "integral-3x2-2x-0-2)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the limit of sin(5x)/x as x goes to 0 (5)",
         "class": "derived",
         "why": ("the school form applies sin(t)/t -> 1 at t = 0 to give "
                 "a / b, and a fresh interpreter re-derives 5 from the "
                 "declared numbers alone (record sine-limit-5x-x)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the projectile's maximum height at 30 degrees, 20 m/s "
                   "and g = 10 m/s^2 (5 m)",
         "class": "derived",
         "why": ("the school form squares the exact sine 1/2 and divides by "
                 "twice gravity, and a fresh interpreter re-derives 5 m from "
                 "the declared speed, exact sine and gravity alone (record "
                 "projectile-height-30-20-10)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the exact energy of a 400 nm photon "
                   "(1989/4000000000000000000000 J), rounded to 4.97e-19 J",
         "class": "derived",
         "why": ("the school form computes h c / lambda exactly and rounds "
                 "it by its declared 3-significant-figure rule; a fresh "
                 "interpreter re-derives the exact rational "
                 "1989/4000000000000000000000 J from the declared constants "
                 "and wavelength alone (record photon-energy-400nm)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "3 metres in feet (1250/127 = 9.8425 rounded)",
         "class": "derived",
         "why": ("the convert frame divides by the exact foot factor "
                 "381/1250 metre, and a fresh interpreter re-derives "
                 "1250/127 from the declared length and factor alone "
                 "(record metres-3-in-feet)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  The typed derivation planner's six solvable benchmark tasks
        #  (Phase 439, DERIVED_COUNT_TWO_STUDY).  Each record is built by
        #  `reasoning.derive_tasks` and checked by `derive_rule.verify` in a
        #  fresh interpreter; the 24 controls are held refusals and do not
        #  enter the ledger.
        {"result": "the train's speed from 150 m in 25 s (6 m/s)",
         "class": "derived",
         "why": ("the typed derivation planner applies speed = distance / "
                 "time, and a fresh interpreter re-derives 6 m/s from the "
                 "declared premises alone (record task-S1)"),
         "measured_in": "glm_universal.reasoning.derive_tasks"},
        {"result": "the block's density from 2400 g and 300 cm^3 "
                   "(8 g/cm^3)",
         "class": "derived",
         "why": ("the typed derivation planner applies density = mass / "
                 "volume, and a fresh interpreter re-derives 8 g/cm^3 from "
                 "the declared premises alone (record task-S2)"),
         "measured_in": "glm_universal.reasoning.derive_tasks"},
        {"result": "2.5 km in metres (2500 m)",
         "class": "derived",
         "why": ("the typed derivation planner multiplies the length by the "
                 "declared factor, and a fresh interpreter re-derives 2500 m "
                 "from the declared premises alone (record task-S3)"),
         "measured_in": "glm_universal.reasoning.derive_tasks"},
        {"result": "the greatest of 1.5 m, 140 cm and 1600 mm "
                   "(8/5 m = 1.6 m)",
         "class": "derived",
         "why": ("the typed derivation planner converts each height to m and "
                 "takes the greatest, and a fresh interpreter re-derives "
                 "8/5 m from the declared premises alone (record task-S4)"),
         "measured_in": "glm_universal.reasoning.derive_tasks"},
        {"result": "the molar mass of H2O on the declared masses "
                   "(18 g/mol)",
         "class": "derived",
         "why": ("the typed derivation planner sums the element masses by "
                 "count, and a fresh interpreter re-derives 18 g/mol from "
                 "the declared premises alone (record task-S5)"),
         "measured_in": "glm_universal.reasoning.derive_tasks"},
        {"result": "the oxygen mass fraction of H2O on the declared "
                   "masses (8/9)",
         "class": "derived",
         "why": ("the typed derivation planner divides the oxygen mass by "
                 "the molar mass, and a fresh interpreter re-derives 8/9 "
                 "from the declared premises alone (record task-S6)"),
         "measured_in": "glm_universal.reasoning.derive_tasks"},
        #  Four symbolic school answers the question path returns with a
        #  `derive` plan (Phase 439, DERIVED_COUNT_TWO_STUDY).  Each value is
        #  the exact numeric consequence of the stack's symbolic answer at a
        #  declared point (or the sum of its roots), re-derived in a fresh
        #  interpreter from the declared coefficients alone.
        {"result": "2(3x - 4) + 5x simplified to 11x - 8 (3 at x = 1)",
         "class": "derived",
         "why": ("the school form collects like terms to 11x - 8, and a "
                 "fresh interpreter re-derives the value 3 at x = 1 from "
                 "the declared coefficients alone (record "
                 "like-terms-2-3x-4-5x)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the roots of x^2 - 5x + 6 = 0 (x = 2 and x = 3, "
                   "sum 5)",
         "class": "derived",
         "why": ("the school form finds the exact rational roots 2 and 3 "
                 "from the discriminant 1, and a fresh interpreter "
                 "re-derives their sum 5 from the declared coefficients "
                 "alone (record quadratic-roots-2-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the derivative of 4x^3 - 2x^2 + 7x - 9 "
                   "(12x^2 - 4x + 7, 15 at x = 1)",
         "class": "derived",
         "why": ("the school form differentiates the polynomial to "
                 "12x^2 - 4x + 7, and a fresh interpreter re-derives its "
                 "value 15 at x = 1 from the declared coefficients alone "
                 "(record derivative-4x3-2x2-7x-9)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the indefinite integral of 3x^2 + 2x "
                   "(x^3 + x^2 + C; 2 at x = 1 with C = 0)",
         "class": "derived",
         "why": ("the school form integrates the polynomial to "
                 "x^3 + x^2 + C, and a fresh interpreter re-derives 2 at "
                 "x = 1 with C = 0 from the declared coefficients alone "
                 "(record indefinite-integral-3x2-2x)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Three computed mathematics answers the question path returns with a
        #  `derive` plan (Phase 442, DERIVED_COUNT_THREE_STUDY).  Each row is
        #  added only after `derive_rule.verify` re-derived its value from the
        #  declared premises alone in a fresh interpreter.
        {"result": "2 + 2 = 4 by exact integer addition",
         "class": "derived",
         "why": ("the typed planner adds the two parsed operands, and a "
                 "fresh interpreter re-derives 4 from the declared numbers "
                 "alone (record arithmetic-add-2-2)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the greatest common divisor of 12 and 18 (6)",
         "class": "derived",
         "why": ("the typed planner runs Euclid's algorithm on the pair, and "
                 "a fresh interpreter re-derives 6 from the declared pair "
                 "alone (record gcd-12-18)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "91 is not prime: its least divisor greater than 1 is 7 "
                   "(91 = 7 x 13)",
         "class": "derived",
         "why": ("the typed planner tests primality by trial division and "
                 "reports 91 = 7 x 13, and a fresh interpreter re-derives "
                 "the least divisor 7 from the declared number alone "
                 "(record prime-91-factor-7)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  The two remaining computed probe answers not yet backed by a
        #  declared record (Phase 443, DERIVED_COUNT_FOUR_STUDY).  Each row is
        #  added only after `derive_rule.verify` re-derived its value from the
        #  declared premises alone in a fresh interpreter.
        {"result": "the prefix code with lengths 1, 2, 3, 3 (Kraft sum 1)",
         "class": "derived",
         "why": ("the prefix-code frame returns code 0, 10, 110, 111 with "
                 "Kraft sum 1, and a fresh interpreter re-derives "
                 "1/2 + 1/4 + 1/8 + 1/8 = 1 from the declared lengths and "
                 "alphabet size alone (record prefix-kraft-1-2-3-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "energy is more abstract than water on the "
                   "abstract_concrete scale (difference 3/4)",
         "class": "derived",
         "why": ("the order plan compares the stored abstract_concrete "
                 "values 1/4 for energy and 1/1 for water, and a fresh "
                 "interpreter re-derives the exact difference 3/4 from the "
                 "declared values alone "
                 "(record abstract-concrete-energy-water-3-4)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Six exact computed answers of the Task 3 classes (Phase 444,
        #  DERIVED_COUNT_FIVE_STUDY).  Each row is added only after
        #  `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "100 degrees Celsius in Fahrenheit (212)",
         "class": "derived",
         "why": ("the temperature computation applies F = 9/5 C + 32 "
                 "exactly, and a fresh interpreter re-derives 212 from the "
                 "declared Celsius amount alone (record "
                 "temperature-100c-to-fahrenheit-212)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "3 metres in feet and inches (9 feet 10.11 inches; "
                   "15000/127 inches total)",
         "class": "derived",
         "why": ("the compound-feet computation divides by the exact inch "
                 "factor 254/10000 metre and takes whole feet, and a fresh "
                 "interpreter re-derives the exact 15000/127 inches from "
                 "the declared length and factors alone (record "
                 "compound-feet-3m-total-inches)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "2 kilograms is heavier than 3 pounds (3 pounds = "
                   "136077711/100000000 kg)",
         "class": "derived",
         "why": ("the comparison converts 3 pounds to kilograms with the "
                 "exact pound factor and compares it with 2 kg, and a "
                 "fresh interpreter re-derives 136077711/100000000 kg and "
                 "the ordering from the declared numbers alone (record "
                 "measured-compare-3lb-in-kg)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the median of 2, 4, 6, 8 (5)",
         "class": "derived",
         "why": ("the median computation sorts the numbers and takes the "
                 "mean of the two middle values, and a fresh interpreter "
                 "re-derives 5 from the declared list alone (record "
                 "median-2-4-6-8)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the rational square root of 9/16 (3/4)",
         "class": "derived",
         "why": ("the root is the exact integer-root quotient of numerator "
                 "and denominator and squares back to 9/16, and a fresh "
                 "interpreter re-derives 3/4 from the declared fraction "
                 "alone (record sqrt-9-16)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the atomic mass of carbon-14 "
                   "(652196866358/46574705121 u = 14.003242 u)",
         "class": "derived",
         "why": ("the isotope computation applies A + Delta/(1 u c^2) with "
                 "the AME2020 mass excess 3019.89328 keV and the CODATA "
                 "2018 constant 931494.10242 keV, and a fresh interpreter "
                 "re-derives the exact rational mass from the declared "
                 "terms alone (record isotope-mass-carbon-14)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  The remaining exact computed answers of the Task 3 classes
        #  (Phase 445, DERIVED_COUNT_SIX_STUDY).  Each row is added only after
        #  `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "0 degrees Celsius in Fahrenheit (32)",
         "class": "derived",
         "why": ("the temperature computation applies F = 9/5 C + 32 "
                 "exactly, and a fresh interpreter re-derives 32 from the "
                 "declared Celsius amount alone (record "
                 "temperature-0c-to-fahrenheit-32)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "25 degrees Celsius in Fahrenheit (77)",
         "class": "derived",
         "why": ("the temperature computation applies F = 9/5 C + 32 "
                 "exactly, and a fresh interpreter re-derives 77 from the "
                 "declared Celsius amount alone (record "
                 "temperature-25c-to-fahrenheit-77)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "212 degrees Fahrenheit in Celsius (100)",
         "class": "derived",
         "why": ("the temperature computation applies C = 5/9 (F - 32) "
                 "exactly, and a fresh interpreter re-derives 100 from the "
                 "declared Fahrenheit amount alone (record "
                 "temperature-212f-to-celsius-100)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "2 metres in feet and inches (6 feet 6.74 inches; "
                   "10000/127 inches total)",
         "class": "derived",
         "why": ("the compound-feet computation divides by the exact inch "
                 "factor 254/10000 metre and takes whole feet, and a fresh "
                 "interpreter re-derives the exact 10000/127 inches from "
                 "the declared length and factors alone (record "
                 "compound-feet-2m-total-inches)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "1.8 metres in feet and inches (5 feet 10.87 inches; "
                   "9000/127 inches total)",
         "class": "derived",
         "why": ("the compound-feet computation divides by the exact inch "
                 "factor 254/10000 metre and takes whole feet, and a fresh "
                 "interpreter re-derives the exact 9000/127 inches from "
                 "the declared length and factors alone (record "
                 "compound-feet-1-8m-total-inches)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "30 inches in feet and inches (2 feet 6 inches; "
                   "30 inches total)",
         "class": "derived",
         "why": ("the compound-feet computation splits 30 inches into two "
                 "whole feet and 6 inches, and a fresh interpreter "
                 "re-derives the exact total 30 inches from the declared "
                 "length alone (record compound-feet-30in-total-inches)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "a kilogram of feathers and a kilogram of steel have "
                   "the same weight (difference 0 kg)",
         "class": "derived",
         "why": ("the comparison converts both masses to the same unit and "
                 "subtracts them, and a fresh interpreter re-derives the "
                 "difference 0 from the declared amounts and factor alone "
                 "(record measured-compare-feathers-steel-difference-0)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "7 feet is longer than 2 metres "
                   "(2667/1250 m = 2.1336 m)",
         "class": "derived",
         "why": ("the comparison converts 7 feet to metres with the exact "
                 "foot factor and compares it with 2 metres, and a fresh "
                 "interpreter re-derives 2667/1250 m and the ordering from "
                 "the declared numbers alone (record "
                 "measured-compare-7ft-in-m)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "5 kilometres is longer than 3 miles "
                   "(603504/125 m = 4828.032 m)",
         "class": "derived",
         "why": ("the comparison converts 3 miles to metres with the exact "
                 "mile factor and compares it with 5 kilometres, and a "
                 "fresh interpreter re-derives 603504/125 m and the "
                 "ordering from the declared numbers alone (record "
                 "measured-compare-3mi-in-m)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the median of 3, 9, 7 (7)",
         "class": "derived",
         "why": ("the median computation sorts the numbers and takes the "
                 "middle value, and a fresh interpreter re-derives 7 from "
                 "the declared list alone (record median-3-9-7)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the median of 10, 2, 5 (5)",
         "class": "derived",
         "why": ("the median computation sorts the numbers and takes the "
                 "middle value, and a fresh interpreter re-derives 5 from "
                 "the declared list alone (record median-10-2-5)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the median of 1, 3, 3, 9 (3)",
         "class": "derived",
         "why": ("the median computation sorts the numbers and takes the "
                 "mean of the two middle values, and a fresh interpreter "
                 "re-derives 3 from the declared list alone (record "
                 "median-1-3-3-9)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the rational square root of 9 (3)",
         "class": "derived",
         "why": ("the root is the exact integer square root and squares "
                 "back to 9, and a fresh interpreter re-derives 3 from the "
                 "declared fraction alone (record sqrt-9)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the rational square root of 144 (12)",
         "class": "derived",
         "why": ("the root is the exact integer square root and squares "
                 "back to 144, and a fresh interpreter re-derives 12 from "
                 "the declared fraction alone (record sqrt-144)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the rational square root of 25 (5)",
         "class": "derived",
         "why": ("the root is the exact integer square root and squares "
                 "back to 25, and a fresh interpreter re-derives 5 from "
                 "the declared fraction alone (record sqrt-25)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the atomic mass of oxygen-16 "
                   "(1489916863655/93149410242 u = 15.994915 u)",
         "class": "derived",
         "why": ("the isotope computation applies A + Delta/(1 u c^2) with "
                 "the AME2020 mass excess -4737.00217 keV and the CODATA "
                 "2018 constant 931494.10242 keV, and a fresh interpreter "
                 "re-derives the exact rational mass from the declared "
                 "terms alone (record isotope-mass-oxygen-16)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the atomic mass of uranium-235 "
                   "(3649033880845/15524901707 u = 235.043928 u)",
         "class": "derived",
         "why": ("the isotope computation applies A + Delta/(1 u c^2) with "
                 "the AME2020 mass excess 40918.782 keV and the CODATA 2018 "
                 "constant 931494.10242 keV, and a fresh interpreter "
                 "re-derives the exact rational mass from the declared "
                 "terms alone (record isotope-mass-uranium-235)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  The two derivation census engines the ledger still omitted
        #  (Phase 446, DERIVED_COUNT_SEVEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the W1 Ohm wheel derives power = current^2 * resistance "
                   "and at 2 A and 5 ohm gives 20 W (wheel derivability)",
         "class": "derived",
         "why": ("the wheel's exact certificate is 1 x [voltage = current * "
                 "resistance] + 1 x [power = voltage * current], giving "
                 "power = current^2 * resistance; at current 2 A and "
                 "resistance 5 ohm the exact evaluation is 20 W, and a fresh "
                 "interpreter re-derives 20 from the declared numbers alone "
                 "(record wheel-ohm-power-current-2-resistance-5)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the hypothesis engine refutes 'n^2 + n + 41 is prime for "
                   "every n' at its least counterexample n = 40 (1681 = 41^2, "
                   "not prime)",
         "class": "derived",
         "why": ("the engine's exact predicate reads n = 40 as 1681 = 41^2, "
                 "not prime, with the Lean theorem euler_not_prime_40; a "
                 "fresh interpreter re-derives 40 by exact trial division from "
                 "the declared polynomial and start alone (record "
                 "conjecture-euler-least-counterexample-40)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 447, DERIVED_COUNT_EIGHT_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 5, area 2 and velocity 3 "
                   "gives power 30 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 10 and W5 gives power = "
                 "force * velocity = 30; a fresh interpreter re-derives 30 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-5-area-2-velocity-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 16 has 32 butterflies in 4 "
                   "stages of 8 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 8*4 = 32 for size "
                 "16, and a fresh interpreter re-derives 32 from the declared "
                 "size alone (record fft-16-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 1/2 and voltage 4 has "
                   "energy 4 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 1/2 and voltage "
                 "4 the exact evaluation is 4 J; a fresh interpreter "
                 "re-derives 4 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-half-voltage-4)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 64 cells of Rule 30's centre column have 35 "
                   "black cells, share 35/64 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 35 "
                 "black cells in 64, and a fresh interpreter re-derives the "
                 "exact share 35/64 by simulating the declared rule alone "
                 "(record rule30-centre-64-share-35-64)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 448, DERIVED_COUNT_NINE_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 4, area 3 and velocity 2 "
                   "gives power 24 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 12 and W5 gives power = "
                 "force * velocity = 24; a fresh interpreter re-derives 24 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-4-area-3-velocity-2)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 32 has 80 butterflies in 5 "
                   "stages of 16 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 16*5 = 80 for size "
                 "32, and a fresh interpreter re-derives 80 from the declared "
                 "size alone (record fft-32-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 2 and voltage 3 has "
                   "energy 9 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 2 and voltage "
                 "3 the exact evaluation is 9 J; a fresh interpreter "
                 "re-derives 9 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-2-voltage-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 32 cells of Rule 30's centre column have 18 "
                   "black cells, share 9/16 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 18 "
                 "black cells in 32, and a fresh interpreter re-derives the "
                 "exact share 9/16 by simulating the declared rule alone "
                 "(record rule30-centre-32-share-9-16)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 449, DERIVED_COUNT_TEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 6, area 2 and velocity 5 "
                   "gives power 60 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 12 and W5 gives power = "
                 "force * velocity = 60; a fresh interpreter re-derives 60 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-6-area-2-velocity-5)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 64 has 192 butterflies in 6 "
                   "stages of 32 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 32*6 = 192 for size "
                 "64, and a fresh interpreter re-derives 192 from the declared "
                 "size alone (record fft-64-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 4 and voltage 1/2 has "
                   "energy 1/2 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 4 and voltage "
                 "1/2 the exact evaluation is 1/2 J; a fresh interpreter "
                 "re-derives 1/2 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-4-voltage-half)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 24 cells of Rule 30's centre column have 13 "
                   "black cells, share 13/24 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 13 "
                 "black cells in 24, and a fresh interpreter re-derives the "
                 "exact share 13/24 by simulating the declared rule alone "
                 "(record rule30-centre-24-share-13-24)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 450, DERIVED_COUNT_ELEVEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 4, area 3 and velocity 7 "
                   "gives power 84 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 12 and W5 gives power = "
                 "force * velocity = 84; a fresh interpreter re-derives 84 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-4-area-3-velocity-7)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 128 has 448 butterflies in 7 "
                   "stages of 64 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 64*7 = 448 for size "
                 "128, and a fresh interpreter re-derives 448 from the declared "
                 "size alone (record fft-128-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 6 and voltage 2/3 has "
                   "energy 4/3 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 6 and voltage "
                 "2/3 the exact evaluation is 4/3 J; a fresh interpreter "
                 "re-derives 4/3 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-6-voltage-two-thirds)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 30 cells of Rule 30's centre column have 17 "
                   "black cells, share 17/30 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 17 "
                 "black cells in 30, and a fresh interpreter re-derives the "
                 "exact share 17/30 by simulating the declared rule alone "
                 "(record rule30-centre-30-share-17-30)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 451, DERIVED_COUNT_TWELVE_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 9, area 4 and velocity 3 "
                   "gives power 108 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 36 and W5 gives power = "
                 "force * velocity = 108; a fresh interpreter re-derives 108 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-9-area-4-velocity-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 256 has 1024 butterflies in 8 "
                   "stages of 128 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 128*8 = 1024 for "
                 "size 256, and a fresh interpreter re-derives 1024 from the "
                 "declared size alone (record fft-256-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 8 and voltage 3/4 has "
                   "energy 9/4 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 8 and voltage "
                 "3/4 the exact evaluation is 9/4 J; a fresh interpreter "
                 "re-derives 9/4 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-8-voltage-three-quarters)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 40 cells of Rule 30's centre column have 23 "
                   "black cells, share 23/40 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 23 "
                 "black cells in 40, and a fresh interpreter re-derives the "
                 "exact share 23/40 by simulating the declared rule alone "
                 "(record rule30-centre-40-share-23-40)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 452, DERIVED_COUNT_THIRTEEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 7, area 2 and velocity 6 "
                   "gives power 84 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 14 and W5 gives power = "
                 "force * velocity = 84; a fresh interpreter re-derives 84 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-7-area-2-velocity-6)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 512 has 2304 butterflies in 9 "
                   "stages of 256 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 256*9 = 2304 for "
                 "size 512, and a fresh interpreter re-derives 2304 from the "
                 "declared size alone (record fft-512-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 9 and voltage 2/3 has "
                   "energy 2 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 9 and voltage "
                 "2/3 the exact evaluation is 2 J; a fresh interpreter "
                 "re-derives 2 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-9-voltage-two-thirds)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 28 cells of Rule 30's centre column have 15 "
                   "black cells, share 15/28 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 15 "
                 "black cells in 28, and a fresh interpreter re-derives the "
                 "exact share 15/28 by simulating the declared rule alone "
                 "(record rule30-centre-28-share-15-28)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 453, DERIVED_COUNT_FOURTEEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 9, area 4 and velocity 3 "
                   "gives power 108 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 36 and W5 gives power = "
                 "force * velocity = 108; a fresh interpreter re-derives 108 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-9-area-4-velocity-3)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 1024 has 5120 butterflies in 10 "
                   "stages of 512 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 512*10 = 5120 for "
                 "size 1024, and a fresh interpreter re-derives 5120 from the "
                 "declared size alone (record fft-1024-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 10 and voltage 1/5 has "
                   "energy 1/5 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 10 and voltage "
                 "1/5 the exact evaluation is 1/5 J; a fresh interpreter "
                 "re-derives 1/5 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-10-voltage-one-fifth)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 44 cells of Rule 30's centre column have 25 "
                   "black cells, share 25/44 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 25 "
                 "black cells in 44, and a fresh interpreter re-derives the "
                 "exact share 25/44 by simulating the declared rule alone "
                 "(record rule30-centre-44-share-25-44)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 454, DERIVED_COUNT_FIFTEEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 8, area 5 and velocity 2 "
                   "gives power 80 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 40 and W5 gives power = "
                 "force * velocity = 80; a fresh interpreter re-derives 80 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-8-area-5-velocity-2)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 2048 has 11264 butterflies in 11 "
                   "stages of 1024 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 1024*11 = 11264 for "
                 "size 2048, and a fresh interpreter re-derives 11264 from the "
                 "declared size alone (record fft-2048-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 12 and voltage 1/4 has "
                   "energy 3/8 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 12 and voltage "
                 "1/4 the exact evaluation is 3/8 J; a fresh interpreter "
                 "re-derives 3/8 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-12-voltage-one-quarter)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 48 cells of Rule 30's centre column have 26 "
                   "black cells, share 13/24 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 26 "
                 "black cells in 48, and a fresh interpreter re-derives the "
                 "exact share 13/24 (= 26/48 reduced) by simulating the "
                 "declared rule alone (record rule30-centre-48-share-13-24)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        #  Four more outputs from the derivation census engines
        #  (Phase 455, DERIVED_COUNT_SIXTEEN_STUDY).  Each row is added only
        #  after `derive_rule.verify` re-derived its value from the declared
        #  premises alone in a fresh interpreter.
        {"result": "the stepwise chain at pressure 5, area 6 and velocity 4 "
                   "gives power 120 W (W6 then W5; stepwise chain planner)",
         "class": "derived",
         "why": ("W6 gives force = pressure * area = 30 and W5 gives power = "
                 "force * velocity = 120; a fresh interpreter re-derives 120 "
                 "from the three declared numbers alone (record "
                 "stepwise-power-pressure-5-area-6-velocity-4)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the radix-2 FFT of size 4096 has 24576 butterflies in 12 "
                   "stages of 2048 (typed planner)",
         "class": "derived",
         "why": ("the butterfly count is (N/2)*log2(N) = 2048*12 = 24576 for "
                 "size 4096, and a fresh interpreter re-derives 24576 from the "
                 "declared size alone (record fft-4096-butterflies)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the W3 capacitor at capacitance 14 and voltage 1/2 has "
                   "energy 7/4 J (wheel derivability)",
         "class": "derived",
         "why": ("the W3 electrostatics wheel derives energy = 1/2 * "
                 "capacitance * voltage^2, and at capacitance 14 and voltage "
                 "1/2 the exact evaluation is 7/4 J; a fresh interpreter "
                 "re-derives 7/4 from the declared numbers alone (record "
                 "wheel-capacitor-energy-capacitance-14-voltage-one-half)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
        {"result": "the first 52 cells of Rule 30's centre column have 28 "
                   "black cells, share 7/13 (hypothesis engine)",
         "class": "derived",
         "why": ("the Rule 30 centre computation from one black cell gives 28 "
                 "black cells in 52, and a fresh interpreter re-derives the "
                 "exact share 7/13 (= 28/52 reduced) by simulating the "
                 "declared rule alone (record rule30-centre-52-share-7-13)"),
         "measured_in": "glm_universal.reasoning.derive_rule"},
    )


#: The blockers, each with the measurement that demonstrates it and the
#: smallest experiment that would remove it.  The measurement is a *key* into
#: the report computed by :func:`blockers_report`, never a typed-in number.
BLOCKERS: Tuple[Dict[str, str], ...] = (
    {"key": "parse",
     "title": "there is no parser from open natural language to a query",
     "statement": ("the session recognises a fixed grammar of query kinds; a "
                   "question outside it is not misunderstood, it is not "
                   "understood at all"),
     "measurement": "probe.canonical.refused and probe.unrecognised",
     "experiment": ("take the twenty probe questions and hand-write the "
                    "query each one should become; measure how many of the "
                    "twenty the existing solvers then answer. That separates "
                    "'cannot parse' from 'cannot answer' without building a "
                    "parser -- run in reasoning/probe_oracle.py, which finds "
                    "the parser worth 4 of the 20 and a surface onto what "
                    "the registers already hold worth 10")},
    {"key": "vocabulary",
     "title": "the lexicon is small and closed",
     "statement": ("words the lexicon does not hold cannot be grounded, and "
                   "most words of an ordinary question are not in it"),
     "measurement": "lexicon.coverage",
     "experiment": ("add the missing content words of the probe to the "
                    "lexicon with their primitives, and re-run the probe; if "
                    "the score does not move, the blocker is the parser and "
                    "not the vocabulary")},
    {"key": "composition",
     "title": "answers are fields, not compositions",
     "statement": ("the registers hold values; the system has one measured "
                   "operation that composes two of them into a third, and it "
                   "composes exponents only"),
     "measurement": "faculty.derived_count",
     "experiment": ("extend the equation operation from checking a claim to "
                    "solving one -- given two operands and the claim, emit "
                    "the third exponent vector -- and measure exactness "
                    "against the register")},
    {"key": "paraphrase",
     "title": "surface form decides whether a question is answered",
     "statement": ("the same question in two phrasings is not the same query "
                   "to the system"),
     "measurement": "probe.stable",
     "experiment": ("paraphrase each probe question three ways rather than "
                    "one and report the spread; a faculty that is stable "
                    "under paraphrase would show equal scores")},
    {"key": "python",
     "title": "program text is a register the system does not have",
     "statement": ("the Lean development is addressed; this package's own "
                   "Python is not addressed by anything, and nothing reads "
                   "a script as a carrier"),
     "measurement": "python.nearest_shares_module",
     "experiment": ("the experiment in python_addressing is that smallest "
                    "experiment, run here: address 240 functions by 24 "
                    "syntax counts and measure nearest-neighbour module "
                    "agreement against a digest control and chance")},
    {"key": "safety-vs-coverage",
     "title": "the refusal contract buys safety at the cost of coverage",
     "statement": ("the ladder refuses rather than answering wrongly, and "
                   "the price is the refused queries; nothing in the system "
                   "reduces that price except a better reading"),
     "measurement": "escalation.refused",
     "experiment": ("measure whether a second, independent reading -- the "
                    "lexical address book -- answers any of the queries the "
                    "ladder refuses, which would show refusals are a "
                    "single-channel limit rather than an information limit")},
)


def blockers_report(session) -> Dict[str, object]:
    """Every blocker with its measurement taken, and the probe's outcome."""
    probe = run_probe(session)
    lexicon = lexicon_coverage()
    vocabulary = vocabulary_experiment(session)
    python = python_addressing()
    ledger = faculty_ledger()
    unrecognised = sum(
        1 for row in probe["rows"]                               # type: ignore[union-attr]
        if row["canonical"]["kind"] in ("unknown", "error"))     # type: ignore[index]
    from . import norm_escalation as NE
    escalation = NE.current()
    refused = (int(escalation["repaired"]["orders"]["totals"]    # type: ignore[index]
                   ["middle_out"]["refused"])
               if escalation is not None else None)
    figures: Dict[str, object] = {
        "escalation.refused": refused,
        "probe.canonical.correct": probe["canonical"]["correct"],  # type: ignore[index]
        "probe.canonical.wrong": probe["canonical"]["wrong"],      # type: ignore[index]
        "probe.canonical.refused": probe["canonical"]["refused"],  # type: ignore[index]
        "probe.unrecognised": unrecognised,
        "probe.stable": probe["stable"],
        "lexicon.coverage": str(lexicon["coverage"]),
        "lexicon.out_of_lexicon": lexicon["out_of_lexicon"],
        "lexicon.coverage_with_forms": str(lexicon["coverage_with_forms"]),
        "vocabulary.words_added": vocabulary["words_added"],
        "vocabulary.score_moved_by": vocabulary["score_moved_by"],
        "vocabulary.prediction_held": vocabulary["prediction_held"],
        "faculty.derived_count": sum(1 for row in ledger
                                     if row["class"] == "derived"),
        "python.nearest_shares_module": python.get("nearest_shares_module"),
        "python.digest_control": python.get("digest_control"),
        "python.chance": str(python.get("chance")),
    }
    return {
        "probe": probe,
        "lexicon": lexicon,
        "vocabulary": vocabulary,
        "python": python,
        "ledger": ledger,
        "blockers": BLOCKERS,
        "figures": figures,
        "unrecognised": unrecognised,
        "claim": (
            "what is demonstrated here is coverage and mechanism, not "
            "reasoning: the probe measures how much open natural language "
            "the system takes at all, the ledger says which of table lookup, "
            "geometric addressing and derivation each measured result "
            "actually is, and the blockers name what stands between the two."),
    }


# ═════════════════════════════════════════════════════════════════════════
# 4.  THE CACHE, GUARDED BY A DIGEST
# ═════════════════════════════════════════════════════════════════════════

DATA_PATH = Path(__file__).resolve().parent / "_data" / "blockers.json"

_SOURCES: Tuple[str, ...] = (
    "reasoning/blockers.py",
    "data_objects/semantic_lexicon.py",
    "reasoning/operation_escalation.py",
    "reasoning/norm_escalation.py",
)


def module_digest() -> str:
    """One digest over the sources this measurement is taken from."""
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _freeze(value: object) -> object:
    if isinstance(value, Fraction):
        return {"__fraction__": f"{value.numerator}/{value.denominator}"}
    if isinstance(value, ProbeQuestion):
        return {"key": value.key, "domain": value.domain,
                "question": value.question, "paraphrase": value.paraphrase,
                "expect": value.expect, "why": value.why}
    if isinstance(value, dict):
        return {str(key): _freeze(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_freeze(item) for item in value]
    return value


def measure(session) -> Dict[str, object]:
    """The whole study, recomputed against ``session``."""
    payload = dict(blockers_report(session))
    payload["source_digest"] = module_digest()
    return payload


def write_measurements(session, path: Optional[Path] = None) -> Path:
    """Take the measurements against ``session`` and store them beside theirs.

    The *caller* supplies the session (``tools blockers --write`` builds one),
    so this module still names no runtime -- and the sign-off ledger, which
    follows imports, still records it as depending on the stored file rather
    than on the machine that wrote it (§5e; ``studies/ITERATION_COST_STUDY.md``
    §5l).  The command that calls it is the one ``corpus --check`` names.
    """
    target = Path(path) if path is not None else DATA_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(_freeze(measure(session)), indent=1, sort_keys=True,
                   ensure_ascii=False) + "\n", encoding="utf-8")
    return target


_cache: Optional[Dict[str, object]] = None


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    """What is stored, whether or not it is still current."""
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    loaded = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    _cache = loaded if isinstance(loaded, dict) else None
    return _cache


def state() -> Dict[str, object]:
    """Present, and taken from the sources as they stand?"""
    stored = measurements()
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "live_digest": live,
                "stored_digest": None, "verdict": "absent"}
    same = stored.get("source_digest") == live
    return {"present": True, "fresh": same, "live_digest": live,
            "stored_digest": stored.get("source_digest"),
            "verdict": "fresh" if same else "stale"}


def current() -> Optional[Dict[str, object]]:
    """The measurements if they still describe the sources, else ``None``."""
    stored = measurements()
    if stored is None or stored.get("source_digest") != module_digest():
        return None
    return stored
    print(f"digest {module_digest()}")
