"""The typed derivation planner over the thirty pre-registered tasks.

Created 10 December 2026 (the roadmap round, P3).  The marks are those of
``studies/DERIVATION_PLANNER_STUDY.md`` §2, declared before the module was
written; the answer key is ``reasoning.derivation_tasks``, which was declared
on 9 December and is not touched here.

*Last altered 2 January 2027 (Phase 614, `WIDER_DERIVATION_STUDY` §9: two
tests cover a premise name repeated with a conflicting value, refused at the
data precondition with the name as witness, and an identical repeat, which is
not a conflict and leaves the answer unchanged).*

*Last altered 30 December 2026 (Phase 512, T8 Stage 1 batch 48: the potential
energy law ``potential energy = mass x gravity x height`` and the elastic
energy law ``elastic energy = 1/2 spring constant x extension^2`` are tested
under the same four preconditions, changed inputs moving the answer, and the
named laws read).*

*Last altered 30 December 2026 (Phase 511, T8 Stage 1 batch 47: the efficiency
ceiling law ``efficiency ceiling = 1 - cold temperature / hot temperature`` is
tested under the same four preconditions, a zero or negative hot temperature
refused, a cold temperature not below the hot temperature refused, changed
inputs moving the answer, and the named law read).*

*Last altered 30 December 2026 (T8, Stage 1 batch 43: the heat capacity law
``heat capacity = mass x specific heat`` and the specific heat law
``specific heat = heat / (mass x temperature change)`` are tested under the
same four preconditions, a zero mass times temperature change refused for
specific heat, changed inputs moving the answer, and the named laws read).*

*Last altered 30 December 2026 (T8, Stage 1 batch 41: the latent heat law
``latent heat = mass x specific latent heat`` is tested under the same four
preconditions, a changed mass or specific latent heat moving the answer, and
the named law read).*

*Last altered 30 December 2026 (T8, Stage 1 batch 42: the temperature change
law ``temperature change = heat / (mass x specific heat)`` is tested under the
same four preconditions, a zero heat capacity refused, a changed heat, mass or
specific heat moving the answer, and the named law read).*

*Last altered 30 December 2026 (T8, Stage 1 batch 40: the heat law
``heat = mass x specific heat x temperature change`` is tested under the same
four preconditions, a changed temperature moving the answer, and the named
law read).*

*Last altered 30 December 2026 (T8, Stage 1 batch 39: the flow rate law
``flow rate = volume / time`` is tested under the same four preconditions,
with a zero time refused and the named law read).*

*Last altered 29 December 2026 (T8, Stage 1 batch 38: the extension law
``extension = force / spring constant`` is tested under the same four
preconditions, with a zero spring constant refused and the named law read).*

*Last altered 29 December 2026 (T8, Stage 1 batch 37: the spring constant
law ``spring constant = force / extension`` is tested under the same four
preconditions, with a zero extension refused and the named law read).*

*Last altered 29 December 2026 (T8, Stage 1 batch 36: the interactive
surface routes through the same router as `-q`, so the analogy pilot
answers in the REPL; the recorded interactive refusal is replaced by that
answer, while `--plan` and `--grammar` keep their malformed refusal).*

*Last altered 29 December 2026 (T8, Stage 1 batch 35: the analogy pilot is
tested through the GLM's own command-line surfaces -- `-q`, `-a/--ask`,
`--converse` and `--result` -- and the plain paths' refusals are recorded:
`--plan` and `--grammar` refuse the sentence as malformed, the interactive
surface uses the grammar path and refuses the same way, and the declared
planner without "by analogy" refuses a new word at the law precondition).*

*Last altered 29 December 2026 (T8, Stage 1 batch 34: more tests for the
analogy pilot -- another worked task, an operation that is not a single
operation refused, premise order, extra and repeated premises -- and tests
that `tool plan analogy` and the English phrase "work out ... by analogy"
reach it).*

*Last altered 29 December 2026 (T8, Stage 1 batch 33: tests for
``reasoning/derivation_analogy``, the small analogy pilot -- one worked task
read for its operation and units, the same operation applied to a new question
exactly, and named refusals when the match is not clear).*

*Last altered 29 December 2026 (T8, Stage 1 batch 32: tests for the perimeter
law, ``perimeter = 2 x (width + height)``, added in the cold
``reasoning/derivation_planner`` module).*

*Last altered 29 December 2026 (T8, Stage 1 batch 31: tests for the
mechanical advantage law, ``mechanical advantage = load / effort``, added in
the cold ``reasoning/derivation_planner`` module, and tests that the English
``derive ...`` route through the toolbox works out a declared value instead of
recalling it).*

*Last altered 29 December 2026 (T8, Stage 1 batch 30: tests for the
efficiency law, ``efficiency = useful energy / total energy``, added in the
cold ``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for useful energy and
total energy, a zero total energy refused, a changed total energy moving the
answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 29: tests for the amount
law, ``amount = mass / molar mass``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for mass and molar mass,
a zero molar mass refused, a changed mass moving the answer, and the named
law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 28: tests for the wavelength
law, ``wavelength = speed / frequency``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for speed and frequency,
a zero frequency refused, a changed frequency moving the answer, and the named
law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 27: tests for the width
law, ``width = area / height``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for area and height, a
zero height refused, a changed height moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 26: tests for the height
law, ``height = area / width``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for area and width, a
zero width refused, a changed width moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 25: tests for the velocity
law, ``velocity = momentum / mass``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for momentum and mass, a
zero mass refused, a changed mass moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 24: tests for the time law,
``time = work / power``, added in the cold ``reasoning/derivation_planner``
module -- the exact answer, a fraction answer, the four preconditions in order,
wrong units for work and power, a zero power refused, a changed power moving
the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 23: tests for the distance
law, ``distance = work / force``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for work and force, a zero
force refused, a changed force moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 22: tests for the period
law, ``period = 1 / frequency``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, a wrong unit for frequency, a zero
frequency refused, a changed frequency moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 21: tests for the gravity
law, ``gravity = weight / mass``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for weight and mass, a
zero mass refused, a changed mass moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 20: tests for the volume
law, ``volume = mass / density``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for mass and density, a
zero density refused, a changed density moving the answer, and the named
law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 19: tests for the mass law,
``mass = density x volume``, added in the cold ``reasoning/derivation_planner``
module -- the exact answer, a fraction answer, the four preconditions in order,
wrong units for density and volume, a changed volume moving the answer, and the
named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 18: tests for the weight
law, ``weight = mass x gravity``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for mass and gravity, a
changed gravity moving the answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 17: tests for the current
law, ``current = voltage / resistance``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for voltage and
resistance, a zero resistance refused, a changed resistance moving the
answer, and the named law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 16: tests for the resistance
law, ``resistance = voltage / current``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for voltage and current,
a zero current refused, a changed current moving the answer, and the named
law).*

*Last altered 29 December 2026 (T8, Stage 1 batch 15: tests for the frequency
law, ``frequency = 1 / period``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong unit for period, a zero period
refused, a changed period moving the answer, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 14: tests for the energy
law, ``energy = power x time``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for power and time,
a changed time moving the answer, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 13: tests for the voltage
law, ``voltage = current x resistance``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for current and
resistance, a changed resistance moving the answer, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 12: tests for the charge
law, ``charge = current x time``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for current and time,
a changed time moving the answer, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 11: tests for the
acceleration law, ``acceleration = velocity / time``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for velocity and time,
a zero time refused, a changed time moving the answer, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 10: tests for the impulse
law, ``impulse = force x time``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, wrong units for both force and time,
a changed time moving the answer, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 9: tests for the kinetic
energy law, ``kinetic energy = 1/2 mass x velocity^2``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, a changed velocity moving the answer
by its square, and the named law).*

*Last altered 28 December 2026 (T8, Stage 1 batch 8: tests for the momentum
law, ``momentum = mass x velocity``, added in the cold
``reasoning/derivation_planner`` module -- the exact answer, a fraction
answer, the four preconditions in order, a changed premise moving the answer,
and the named law).*

*Last altered 27 December 2026 (T8, Stage 1 batch 3: tests for the power law,
``power = work / time``, added in the cold ``reasoning/derivation_planner``
module -- the exact answer, a fraction answer, the four preconditions in order,
a zero time refused, a changed premise moving the answer, and the named law).*

*Last altered 27 December 2026 (T8, Stage 1 batch 2: tests for the work law,
``work = force x distance``, added in the cold ``reasoning/derivation_planner``
module -- the exact answer, a fraction answer, the four preconditions in order,
a changed premise moving the answer, and the named law).*

*Last altered 27 December 2026 (T8, Stage 1: tests for the pressure law,
``pressure = force / area``, added in the cold ``reasoning/derivation_planner``
module -- the exact answer, a fraction answer, the four preconditions in order,
a zero area refused, and a changed premise moving the answer).*

*Last altered 15 December 2026 (Phase 293, `BUILD_ORDER.md` #4: the
information-inequality program of `runtime/derivation_two_frames` is a law of
the planner -- all 16 declared inequalities exact through it (16 of 16, 0
wrong), its own `UNREADABLE` and `TOO_MANY_VARIABLES` refusals, four controls
at their own precondition, and the frame's phrase read by
`ask_information_inequality`; the declared path accepts the claim as a
symbol in the unit `inequality`, including its semicolons).*

*Last altered 15 December 2026 (Phase 289, `BUILD_ORDER.md` #4: the
rate-distortion program of `runtime/derivation_two_frames` is a law of the
planner -- five declared sources exact through it, its own `UNSUPPORTED`
refusal, four controls at their own precondition, and the frame's phrase read
by `ask_rate_distortion`).*

*Last altered 15 December 2026 (Phase 287, `BUILD_ORDER.md` #4: the
rate-posterior program of `runtime/derivation_two_frames` is a law of the
planner -- four declared posteriors exact through it, its own `INCONSISTENT`
refusal, four controls at their own precondition, and the frame's phrase read
by `ask_rate_posterior`).*

*Last altered 14 December 2026 (Phase 282, `BUILD_ORDER.md` #4: the eigenvalue
program of `runtime/derivation_two_frames` is a law of the planner -- six
declared problems exact through it, its own four refusals, four controls at
their own precondition, and the frame's phrase read by
`ask_eigenvalue_problem`).*

*Last altered 14 December 2026 (Phase 281, `BUILD_ORDER.md` #4: the
maximum-entropy program of `runtime/derivation_two_frames` is a law of the
planner -- four declared problems exact through it, its own four refusals, four
controls at their own precondition, and the frame's phrase read by
`ask_maximum_entropy`).*

*Last altered 14 December 2026 (Phase 279, `BUILD_ORDER.md` #4: the frame's own
phrasing, `construct prefix code with lengths 1, 2, 3, 3`, is read by
`ask_prefix_code` and answered by the same law, so the frame and the declared
path share one reader and one refusal model).*

*Last altered 14 December 2026 (Phase 278, `BUILD_ORDER.md` #4: the router keeps
the law's own refusal for a text the geometry reading takes, so two points of
different lengths are told their dimension is wrong; and the prefix-code
program of `runtime/derivation_two_frames` is a law of this planner, with its
three constructions, its `KRAFT_VIOLATED` case and five controls).*

*Last altered 14 December 2026 (Phase 277, `BUILD_ORDER.md` #4: the geometry
law reached from an ordinary question through the router -- five questions
answer their exact squared distance, three texts the reading must not take are
named, and two points of different lengths are refused by the law, with the gate
written down before the reading was measured).*

*Last altered 14 December 2026 (Phase 276, `BUILD_ORDER.md` #4: ten
declared squared-distance derivations and five controls, with the gate
written down before the law was measured).*

*Last altered 11 December 2026 (I3's control: one test that
``control_report`` asks all thirty questions through the router and counts
what comes back).*
"""

from __future__ import annotations

import io
import json
from fractions import Fraction

import pytest

from glm_universal.reasoning import derivation_analogy as da
from glm_universal.reasoning import derivation_planner as dp
from glm_universal.reasoning import derivation_tasks as dt
from glm_universal.runtime.toolbox import phrase_tool, run_tool


def _task(task_id: str):
    return next(t for t in dt.TASKS if t.id == task_id)


def _run(task_id: str):
    task = _task(task_id)
    if task.kind == "solvable" and dp._asked_law(task.question) == "fraction":
        return dp._fraction_row(task)
    return dp.plan_task(task)


class TestTheAnswers:
    def test_the_six_solvable_answers_are_the_keys(self):
        for task_id, answer in (("S1", "6 m/s"), ("S2", "8 g/cm^3"),
                                ("S3", "2500 m"), ("S4", "1.6 m"),
                                ("S5", "18 g/mol"), ("S6", "8/9")):
            got = _run(task_id)
            assert got["ok"], task_id
            assert got["answer"] == answer, task_id

    def test_the_answer_carries_its_plan(self):
        got = _run("S1")
        assert got["plan"] == ["read distance", "read time", "divide distance by time"]
        assert got["law"] == "speed"

    def test_a_composed_answer_is_not_in_the_premises(self):
        #  S2's answer is not any premise's value; it is divided out.
        got = _run("S2")
        assert got["value"] == "8"
        assert "8" not in [value for _n, value, _u, _s in _task("S2").premises]


class TestTheRefusals:
    def test_every_control_is_refused_at_its_own_precondition(self):
        for task in dt.TASKS:
            if task.kind == "solvable":
                continue
            got = _run(task.id)
            assert not got["ok"], task.id
            assert got["precondition"] == dp.KIND_TO_PRECONDITION[task.kind], task.id
            assert dp._names(str(got["witness"]), task.first_unmet), task.id

    def test_a_hole_is_named_before_a_mixed_unit(self):
        #  M4 has a hole and three units; the hole is the first unmet.
        got = _run("M4")
        assert got["precondition"] == "data"
        assert got["witness"] == "height b"

    def test_a_wrong_law_is_quoted(self):
        got = _run("L1")
        assert got["precondition"] == "law"
        assert "speed = distance / time" in got["text"]

    def test_the_asked_quantity_is_read_before_the_named_law(self):
        #  L3 asks for metres and names the molar mass law; the law is wrong,
        #  and reading the tail as the asked quantity would have hidden that.
        got = _run("L3")
        assert got["precondition"] == "law"
        assert got["witness"] == "molar mass = sum of element masses"

    def test_a_law_without_its_subject_is_refused(self):
        got = _run("L6")
        assert got["precondition"] == "law"
        assert got["witness"] == "the mass fraction law"


class TestTheGeometryLaw:
    """`BUILD_ORDER.md` #4's first derivation class, declared before the code.

    A squared distance is not a row in any column: the exact substrate
    composes it from any number of rational coordinates.  The gate is at
    least 9 of these 10 derivations exact, 0 confident-wrong, and every
    control refused at its own precondition.
    """

    DERIVATIONS = (
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "25 m^2"),
        ("coordinate a1=5 m; coordinate b1=2 m at what is the squared "
         "distance from a to b?", "9 m^2"),
        ("coordinate a1=1 m; coordinate a2=2 m; coordinate a3=2 m; "
         "coordinate b1=0 m; coordinate b2=0 m; coordinate b3=0 m at what "
         "is the squared distance from a to b?", "9 m^2"),
        ("coordinate a1=0 m; coordinate a2=0 m; coordinate b1=1/2 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "0.25 m^2"),
        ("coordinate a1=1 m; coordinate a2=0 m; coordinate a3=0 m; "
         "coordinate a4=1 m; coordinate b1=0 m; coordinate b2=0 m; "
         "coordinate b3=0 m; coordinate b4=0 m at what is the squared "
         "distance from a to b?", "2 m^2"),
        ("coordinate a1=1 m; coordinate a2=1 m; coordinate a3=1 m; "
         "coordinate a4=1 m; coordinate a5=1 m; coordinate b1=0 m; "
         "coordinate b2=0 m; coordinate b3=0 m; coordinate b4=0 m; "
         "coordinate b5=0 m at what is the squared distance from a to b?",
         "5 m^2"),
        ("coordinate a1=7 m; coordinate a2=-2 m; coordinate b1=7 m; "
         "coordinate b2=-2 m at what is the squared distance from a to b?",
         "0 m^2"),
        ("coordinate a1=1/3 m; coordinate a2=0 m; coordinate b1=0 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "1/9 m^2"),
        ("coordinate a1=1 -; coordinate a2=2 -; coordinate b1=4 -; "
         "coordinate b2=6 - at what is the squared distance from a to b?",
         "25"),
        ("coordinate a1=1000 m; coordinate a2=2000 m; coordinate b1=0 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "5000000 m^2"),
    )

    CONTROLS = (
        ("coordinate a1=0 m; coordinate a2=hole m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "data"),
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=400 cm; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "unit"),
        ("coordinate a1=? m; coordinate a2=3 m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "unknowns"),
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=4 m at what "
         "is the squared distance from a to b?", "law"),
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b "
         "using the law speed = distance / time?", "law"),
    )

    def test_ten_declarations_are_exact_and_none_is_wrong(self):
        exact = wrong = 0
        for text, answer in self.DERIVATIONS:
            got = dp.plan_declared(text)
            if got["ok"] and got["answer"] == answer:
                exact += 1
            elif got["ok"]:
                wrong += 1
        assert exact == 10
        assert wrong == 0

    def test_every_control_is_refused_at_its_own_precondition(self):
        for text, precondition in self.CONTROLS:
            got = dp.plan_declared(text)
            assert not got["ok"], text
            assert got["precondition"] == precondition, text

    def test_the_answer_carries_the_law_and_the_declared_plan(self):
        got = dp.plan_declared(self.DERIVATIONS[0][0])
        assert got["law"] == "squared distance"
        assert got["value"] == "25"
        assert got["plan"] == list(dp.DECLARED_PLAN)


class TestTheOrdinaryQuestion:
    """`BUILD_ORDER.md` #4's second step: the law from an ordinary question.

    Declared before the reading was written: at least 4 of these 5 questions
    answer their exact squared distance through `ask_routed`, the answer is the
    law's and no lookup's, 0 is answered wrongly, and the three texts the
    reading must not take keep the refusal they had.
    """

    QUESTIONS = (
        ("What is the squared distance from (0, 3) to (4, 0)?", "25"),
        ("what is the squared distance between (1/2, 0) and (0, 0)?", "0.25"),
        ("What is the square of the distance from (1, 2, 2) to (0, 0, 0)?",
         "9"),
        ("what is the squared distance from (7, -2) to (7, -2)?", "0"),
        ("What is the squared distance from (0, 0, 0, 1) to (1, 0, 0, 0)?",
         "2"),
    )

    #: Texts the reading must not take, and why.
    NOT_TAKEN = (
        ("what is the distance from (0, 3) to (4, 0)?", "not squared"),
        ("what is the squared distance from (0, 3) to (4, 0) to (1, 1)?",
         "three points"),
        ("what is the squared distance from (near) to (far)?",
         "no exact coordinate"),
    )

    @staticmethod
    def _ask(text):
        from glm_universal.runtime.router import ask_routed
        from glm_universal.runtime.session import GeometricSession
        return ask_routed(GeometricSession(), text)

    def test_five_ordinary_questions_answer_their_exact_distance(self):
        exact = wrong = 0
        for question, answer in self.QUESTIONS:
            got = self._ask(question)
            if not got.ok:
                continue
            said = (got.answer or "").strip()
            if said == answer:
                exact += 1
            else:
                wrong += 1
        assert exact >= 4
        assert wrong == 0

    def test_the_answer_is_the_laws_and_not_a_lookup(self):
        got = self._ask(self.QUESTIONS[0][0])
        assert got.ok
        assert got.payload["surface"] == "planner"
        assert got.payload["faculty"] == "derive"

    def test_a_text_of_another_shape_is_not_read(self):
        for question, why in self.NOT_TAKEN:
            assert dp.ask_geometry(question) is None, why

    def test_two_points_of_different_lengths_are_refused_by_the_law(self):
        got = dp.ask_geometry("what is the squared distance from (0, 3) to "
                              "(4, 0, 0)?")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "same coordinates" in got["text"]

    def test_a_question_the_reading_does_not_take_answers_25_for_nothing(self):
        #  The control: a plain distance is not turned into a squared one.
        got = self._ask(self.NOT_TAKEN[0][0])
        assert not (got.ok and (got.answer or "").strip() == "25")

    def test_the_laws_own_refusal_is_the_verdict_for_two_lengths(self):
        """`BUILD_ORDER.md` #4, Phase 278: the dimension fault is named.

        The router keeps the law's refusal for a text the reading takes, so the
        answer says what is wrong instead of *names no carrier*.
        """
        got = self._ask("what is the squared distance from (0, 3) to "
                        "(4, 0, 0)?")
        assert not got.ok
        assert got.payload["surface"] == "planner"
        assert got.payload["faculty"] == "refusal"
        assert "same coordinates" in got.answer

    def test_a_text_the_reading_does_not_take_keeps_its_own_refusal(self):
        got = self._ask(self.NOT_TAKEN[0][0])
        assert not got.ok
        assert "same coordinates" not in got.answer


class TestThePrefixCodeLaw:
    """`BUILD_ORDER.md` #4's third step: a `runtime/derivation_*` program in
    the typed graph.

    The prefix-code program of `runtime/derivation_two_frames` is one law --
    Kraft's -- read from declared lengths and an alphabet size, under the same
    four preconditions in the same order as every other law of this planner.
    Declared before the law was measured: the program's own three constructions
    answer exactly, its own `KRAFT_VIOLATED` case is refused by the law, five
    controls are refused at their own precondition, and the code the planner
    builds is the program's own, not a copy.
    """

    DERIVATIONS = (
        ("length 1=1 -; length 2=2 -; length 3=3 -; length 4=3 -; "
         "alphabet=2 - at what is the prefix code for these lengths?",
         "prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1)", "1"),
        #  The Kraft sum is written as the exact ratio the program and its
        #  study compare with 1, never as a decimal.
        ("length 1=2 -; length 2=2 -; length 3=2 -; alphabet=2 - at what is "
         "the prefix code for these lengths?",
         "prefix code 00, 01, 10 (Kraft sum 3/4 <= 1)", "3/4"),
        ("length 1=1 -; length 2=1 -; length 3=2 -; length 4=2 -; "
         "alphabet=3 - at what is the prefix code for these lengths?",
         "prefix code 0, 1, 20, 21 (Kraft sum 8/9 <= 1)", "8/9"),
    )

    CONTROLS = (
        ("length 1=1 -; length 2=hole -; alphabet=2 - at what is the "
         "prefix code for these lengths?", "data", "length 2"),
        ("length 1=1 m; length 2=2 -; alphabet=2 - at what is the prefix "
         "code for these lengths?", "unit", "not a count"),
        ("length 1=? -; length 2=2 -; alphabet=2 - at what is the prefix "
         "code for these lengths?", "unknowns", "unknown"),
        ("length 1=1 -; length 2=2 - at what is the prefix code for these "
         "lengths?", "law", "alphabet"),
        ("length 1=3/2 -; length 2=2 -; alphabet=2 - at what is the prefix "
         "code for these lengths?", "law", "whole numbers"),
        ("alphabet=2 - at what is the prefix code for these lengths?",
         "law", "code length"),
    )

    def test_the_programs_three_constructions_answer(self):
        for text, answer, value in self.DERIVATIONS:
            got = dp.plan_declared(text)
            assert got["ok"], text
            assert got["answer"] == answer, text
            assert got["value"] == value, text
            assert got["law"] == "prefix code", text
            assert got["plan"] == list(dp.DECLARED_PLAN), text

    def test_the_programs_kraft_refusal_is_the_laws(self):
        got = dp.plan_declared("length 1=1 -; length 2=1 -; length 3=2 -; "
                               "alphabet=2 - at what is the prefix code for "
                               "these lengths?")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "Kraft sum is 5/4 > 1" in got["text"]

    def test_every_control_is_refused_at_its_own_precondition(self):
        for text, precondition, word in self.CONTROLS:
            got = dp.plan_declared(text)
            assert not got["ok"], text
            assert got["precondition"] == precondition, text
            assert word in got["text"], text

    def test_the_frames_phrasing_is_read_here(self):
        """Phase 279: the frame's instruction is this planner's reader.

        `construct prefix code with lengths 1, 2, 3, 3 [over 3 symbols]` gives
        the same answer the declared form gives, and comes back with the whole
        lengths and the alphabet size a column-3 script needs.
        """
        got = dp.ask_prefix_code("construct prefix code with lengths "
                                 "1, 2, 3, 3")
        assert got["ok"] and got["answer"] == self.DERIVATIONS[0][1]
        assert got["lengths"] == [1, 2, 3, 3] and got["alphabet"] == 2
        base3 = dp.ask_prefix_code("construct prefix code with lengths "
                                   "1, 1, 2, 2 over 3 symbols")
        assert base3["ok"] and base3["answer"] == self.DERIVATIONS[2][1]
        assert base3["alphabet"] == 3
        assert dp.ask_prefix_code("what is the weather in Lisbon") is None

    def test_the_frames_kraft_refusal_is_the_laws_and_carries_the_counts(self):
        got = dp.ask_prefix_code("construct prefix code with lengths 1, 1, 2")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["witness"] == "KRAFT_VIOLATED"
        assert got["lengths"] == [1, 1, 2] and got["alphabet"] == 2

    def test_the_code_is_the_programs_own(self):
        """One definition: the planner builds the code the frame builds."""
        from glm_universal.reasoning import coding_theory as ct
        code = ct.canonical_prefix_code([1, 1, 2, 2], 3)
        got = dp.plan_declared(self.DERIVATIONS[2][0])
        assert got["answer"].startswith("prefix code " + ", ".join(code))
        assert dp.render(ct.kraft_sum([1, 1, 2, 2], 3)) == got["value"]


class TestTheUniqueDecodabilityLaw:
    """`BUILD_ORDER.md` #4's fourth step: the code program's other half.

    The `decide unique decodability` program of `runtime/derivation_two_frames`
    is one law here -- Sardinas-Patterson for the verdict and Kraft's sum for
    the bound -- read from declared codewords, under the same four
    preconditions in the same order as every other law of this planner.

    Declared before the law was measured (D13): the program's own declared
    cases answer with its own verdict -- unique or not, prefix-free or not, the
    Kraft sum -- with 0 wrong; a code that is not uniquely decodable is an
    answer that names the string with two parsings; six controls are refused at
    their own precondition; and the verdict is the program's own function, not a
    copy.  The law answers a code of eight of the program's cases, held
    beside them in `tests/test_derivation_two.py`.
    """

    DERIVATIONS = (
        ("word 1=0 codeword; word 2=10 codeword; word 3=110 codeword; "
         "word 4=111 codeword at is this code uniquely decodable?",
         "uniquely decodable (a prefix code); Kraft sum over 2 symbols = 1 "
         "<= 1; a prefix code with the same lengths: 0, 10, 110, 111", "1"),
        #  The Kraft sum is written as the exact ratio: 7/8, never 0.875.
        ("word 1=0 codeword; word 2=01 codeword; word 3=011 codeword at is "
         "this code uniquely decodable?",
         "uniquely decodable (uniquely decodable but not prefix-free); Kraft "
         "sum over 2 symbols = 7/8 <= 1; a prefix code with the same "
         "lengths: 0, 10, 110", "7/8"),
        ("word 1=0 codeword; word 2=1 codeword; word 3=20 codeword; "
         "word 4=21 codeword; word 5=22 codeword; alphabet=3 - at is this "
         "code uniquely decodable?",
         "uniquely decodable (a prefix code); Kraft sum over 3 symbols = 1 "
         "<= 1; a prefix code with the same lengths: 0, 1, 20, 21, 22", "1"),
    )

    CONTROLS = (
        ("word 1=0 codeword; word 2=hole codeword at is this code uniquely "
         "decodable?", "data", "word 2"),
        ("word 1=0 m; word 2=10 codeword at is this code uniquely "
         "decodable?", "unit", "not one"),
        ("word 1=? codeword; word 2=10 codeword at is this code uniquely "
         "decodable?", "unknowns", "unknown"),
        ("alphabet=2 - at is this code uniquely decodable?", "law",
         "at least one codeword"),
        ("word 1=0 codeword; word 2=10 codeword; alphabet=1 - at is this "
         "code uniquely decodable?", "law", "1 declared"),
        ("word 1=0 codeword; word 2=10 codeword; alphabet=5/2 - at is this "
         "code uniquely decodable?", "law", "whole number"),
    )

    def test_the_programs_codes_answer_in_the_law(self):
        for text, answer, value in self.DERIVATIONS:
            got = dp.plan_declared(text)
            assert got["ok"], text
            assert got["answer"] == answer, text
            assert got["value"] == value, text
            assert got["law"] == "unique decodability", text
            assert got["plan"] == list(dp.DECLARED_PLAN), text

    def test_a_code_that_is_not_unique_is_an_answer_with_its_witness(self):
        got = dp.plan_declared("word 1=0 codeword; word 2=01 codeword; "
                               "word 3=10 codeword at is this code uniquely "
                               "decodable?")
        assert got["ok"]
        assert got["answer"].startswith("not uniquely decodable: 010 = 01.0 = ")

    def test_the_kraft_bound_is_named_when_it_is_broken(self):
        got = dp.plan_declared("word 1=00 codeword; word 2=01 codeword; "
                               "word 3=10 codeword; word 4=11 codeword; "
                               "word 5=0 codeword at is this code uniquely "
                               "decodable?")
        assert got["ok"]
        assert "Kraft sum 3/2 > 1" in got["answer"]

    def test_every_control_is_refused_at_its_own_precondition(self):
        for text, precondition, word in self.CONTROLS:
            got = dp.plan_declared(text)
            assert not got["ok"], text
            assert got["precondition"] == precondition, text
            assert word in got["text"], text

    def test_the_frames_phrasing_is_read_here(self):
        """Phase 280: the frame's instruction is this planner's reader.

        `decide unique decodability: 0, 10, 110, 111` gives the answer the
        declared form gives, and comes back with the program's verdict, so a
        column-3 script is rebuilt from the law and not parsed again.
        """
        got = dp.ask_unique_decodability("decide unique decodability: "
                                        "0, 10, 110, 111")
        assert got["ok"] and got["answer"] == self.DERIVATIONS[0][1]
        verdict = got["verdict"]
        assert verdict.unique and verdict.prefix_free and verdict.d == 2
        assert dp.render(verdict.kraft) == "1"
        assert dp.ask_unique_decodability("what is the weather in "
                                          "Lisbon") is None

    def test_the_kraft_sum_is_written_as_a_ratio(self):
        """D7 keeps the value exact; the text is the ratio the program uses."""
        got = dp.plan_declared("word 1=0 codeword; word 2=01 codeword; "
                               "word 3=011 codeword at is this code uniquely "
                               "decodable?")
        assert got["value"] == "7/8"
        assert "Kraft sum over 2 symbols = 7/8 <= 1" in got["answer"]
        assert dp.ratio(Fraction(7, 8)) == "7/8"
        assert dp.ratio(Fraction(4)) == "4"
        assert dp.ratio(Fraction(3, 2)) == "3/2"

    def test_the_verdict_is_the_programs_own(self):
        """One definition: the planner decides a code the program decides."""
        from glm_universal.reasoning import coding_theory as ct
        words = ["0", "01", "011"]
        own = ct.decide_words(words)
        got = dp.ask_unique_decodability("decide unique decodability: " +
                                         ", ".join(words))
        assert got["verdict"] == own
        assert got["verdict"].kraft == ct.kraft_sum([len(w) for w in words], 2)


class TestTheRendering:
    def test_an_integer(self):
        assert dp.render(Fraction(6)) == "6"

    def test_a_terminating_decimal_loses_its_trailing_zeros(self):
        assert dp.render(Fraction(8, 5)) == "1.6"
        assert dp.render(Fraction(5, 2)) == "2.5"

    def test_a_repeating_value_stays_a_fraction(self):
        assert dp.render(Fraction(8, 9)) == "8/9"

    def test_a_negative_terminating_value(self):
        assert dp.render(Fraction(-1, 4)) == "-0.25"


class TestTheDeclaredDerivation:
    """The marks of ``DERIVATION_PLANNER_STUDY.md`` §8, declared before the code."""

    def test_every_solvable_task_redeclared_answers_with_the_key(self):
        for task in dt.TASKS:
            if task.kind != "solvable":
                continue
            got = dp.plan_declared(dp._declaration_text(task))
            assert got["ok"], task.id
            assert got["answer"] == task.expected, task.id

    def test_every_control_redeclared_refuses_at_its_own_precondition(self):
        for task in dt.TASKS:
            if task.kind == "solvable":
                continue
            got = dp.plan_declared(dp._declaration_text(task))
            assert not got["ok"], task.id
            assert got["precondition"] == dp.KIND_TO_PRECONDITION[task.kind], task.id
            assert dp._names(str(got["witness"]), task.first_unmet), task.id

    def test_the_answer_follows_the_callers_number(self):
        #  S1's time is changed from 25 s to 30 s: the answer is 5 m/s, not 6.
        got = dp.plan_declared("distance=150 m; time=30 s at what is its speed")
        assert got["answer"] == "5 m/s"
        assert got["value"] == "5"

    def test_a_hole_and_an_unknown_are_written_as_themselves(self):
        hole = dp.plan_declared("mass=2400 g; volume=hole cm^3 at what is its density")
        assert hole["precondition"] == "data"
        assert hole["witness"] == "volume"
        unknown = dp.plan_declared("distance=? m; time=? s at what is its speed")
        assert unknown["precondition"] == "unknowns"

    def test_a_malformed_declaration_is_refused_by_name(self):
        for text, word in dp.MALFORMED:
            got = dp.plan_declared(text)
            assert not got["ok"], text
            assert got["precondition"] == "declaration", text
            assert word in got["text"], text

    def test_the_declared_report_holds_all_three(self):
        report = dp.declared_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 3
        assert report["of"] == 3

    def test_no_float_on_the_declared_path(self):
        got = dp.plan_declared("distance=150 m; time=25 s at what is its speed")
        assert isinstance(got["value"], str)
        assert "/" not in got["value"] or got["value"].count("/") == 1


class TestTheTool:
    def test_the_census_names_the_marks(self):
        got = run_tool("tool plan")
        assert got.ok
        assert "30 pre-registered" in got.text
        assert "3 of 3 marks" in got.text

    def test_one_task_answers_with_its_steps(self):
        got = run_tool("tool plan S3")
        assert got.ok
        assert "2500 m" in got.text
        assert "read length -> read factor -> multiply" in got.text

    def test_one_task_refuses_with_its_precondition(self):
        got = run_tool("tool plan W2")
        assert got.ok
        assert "Refused at the unit precondition" in got.text
        assert "kg" in got.text

    def test_an_unknown_task_is_refused(self):
        got = run_tool("tool plan ZZ")
        assert not got.ok
        assert "no task named" in got.text

    def test_the_sentence_routes_reach_the_tool(self):
        assert phrase_tool("run derivation task S1") == "tool plan S1"
        assert phrase_tool("derivation task M4") == "tool plan M4"
        assert phrase_tool("what does the derivation plan say for S4") == "tool plan S4"

    def test_a_declared_derivation_answers_through_the_tool(self):
        got = run_tool("tool plan declared distance=150 m; time=30 s at what is "
                       "its speed")
        assert got.ok
        assert "5 m/s" in got.text
        assert "speed law" in got.text

    def test_a_declared_derivation_refuses_through_the_tool(self):
        got = run_tool("tool plan declared distance=150 cm; time=25 s at what "
                       "is its speed")
        assert got.ok
        assert "Refused at the unit precondition" in got.text

    def test_a_text_that_is_not_a_declaration_is_refused(self):
        got = run_tool("tool plan declared distance 150 m at what is its speed")
        assert not got.ok
        assert "no '='" in got.text

    def test_the_sentence_route_reaches_a_declared_derivation(self):
        assert phrase_tool("derive distance=150 m; time=25 s at what is its speed") \
            == "tool plan declared distance=150 m; time=25 s at what is its speed"

    def test_the_analogy_route_reaches_the_plan_tool(self):
        text = "work out distance=240 m; time=30 s at what is its quickness by analogy"
        assert phrase_tool(text) == (
            "tool plan analogy distance=240 m; time=30 s at what is its quickness")
        got = run_tool(phrase_tool(text))
        assert got.ok
        assert "8 m/s" in got.text
        assert "worked task S1" in got.text
        assert "divide distance by time" in got.text

    def test_the_analogy_route_refusal_through_the_plan_tool(self):
        got = run_tool("tool plan analogy distance=240 km; time=30 s at what "
                       "is its quickness")
        assert got.ok
        assert "Refused at the unit precondition" in got.text
        bad = run_tool("tool plan analogy distance 240 m at what is its quickness")
        assert not bad.ok
        assert "no '='" in bad.text

    def test_the_plan_census_names_the_analogy(self):
        got = run_tool("tool plan")
        assert got.ok
        assert "tool plan analogy" in got.text
        census = run_tool("tool plan analogy")
        assert census.ok
        assert "worked task S1" in census.text
        assert "divide distance by time" in census.text

    def test_the_machine_works_out_a_new_law_from_its_premises(self):
        #  The answer is computed from the caller's numbers, not recalled:
        #  the same law answers two different values as the premises move.
        first_text = ("derive area=12 m^2; width=3 m at what is its height")
        second_text = ("derive area=12 m^2; width=4 m at what is its height")
        assert phrase_tool(first_text) == f"tool plan declared {first_text[7:]}"
        first = run_tool(phrase_tool(first_text))
        second = run_tool(phrase_tool(second_text))
        assert first.ok and "4 m" in first.text and "height law" in first.text
        assert second.ok and "3 m" in second.text and "height law" in second.text
        eff_text = ("derive useful energy=30 J; total energy=40 J at what is "
                    "its efficiency")
        eff = run_tool(phrase_tool(eff_text))
        assert eff.ok and "0.75" in eff.text and "efficiency law" in eff.text


class TestTheMaximumEntropyLaw:
    """`BUILD_ORDER.md` #4, Phase 281: the maximum-entropy program's law.

    The gate, declared before it was measured (D13): the program's own four
    declared problems answer through :func:`derivation_planner.plan_declared`
    with the density and entropy the study declares (4 of 4); its own three
    refusals are the law's, in the program's own words; four controls are
    refused at their own precondition; and the frame's phrasing reaches the
    same law with the same answer.
    """

    DERIVATIONS = (
        ("support=(-inf,inf) support; mean=mu constraint; variance=sigma^2 "
         "constraint at what is the maximum entropy density?",
         "exp(-(x - mu)^2/(2*sigma^2))/sqrt(2*pi*sigma^2)",
         "(1/2)*ln(2*pi*e*sigma^2)"),
        ("support=(-inf,inf) support; second moment=s constraint at what is "
         "the maximum entropy density?",
         "exp(-x^2/(2*s))/sqrt(2*pi*s)", "(1/2)*ln(2*pi*e*s)"),
        ("support=[0,inf) support; mean=mu constraint at what is the maximum "
         "entropy density?", "exp(-x/mu)/mu", "1 + ln(mu)"),
        ("support=[a,b] support at what is the maximum entropy density?",
         "1/(b - a)", "ln(b - a)"),
    )

    def test_the_programs_problems_answer_through_the_law(self):
        for text, density, entropy in self.DERIVATIONS:
            got = dp.plan_declared(text)
            assert got["ok"], got
            assert got["law"] == "maximum entropy"
            assert got["precondition"] is None
            assert got["plan"] == list(dp.DECLARED_PLAN)
            assert f"f*(x) = {density}" in got["answer"]
            assert f"h = {entropy} nats" in got["answer"]
            assert got["value"] == entropy

    def test_the_gibbs_bound_is_stated(self):
        got = dp.plan_declared(self.DERIVATIONS[0][0])
        assert "h(f) = h(f*) - D(f || f*) <= h(f*)" in got["answer"]
        assert "with equality only for f = f*" in got["answer"]

    def test_the_programs_refusals_are_the_laws(self):
        cases = (
            #  A mean alone on the real line: no integrable candidate.
            ("support=(-inf,inf) support; mean=mu constraint", "UNBOUNDED"),
            #  A mean on a bounded interval: no closed-form multiplier.
            ("support=[a,b] support; mean=mu constraint", "TRANSCENDENTAL"),
            #  A second moment on the half line: the partition needs erf.
            ("support=[0,inf) support; second moment=s constraint",
             "UNSUPPORTED"),
            #  A constraint the program's reader does not know.
            ("support=(-inf,inf) support; width=2 constraint", "UNREADABLE"),
        )
        for premises, code in cases:
            got = dp.plan_declared(premises + " at what is the maximum entropy "
                                   "density?")
            assert not got["ok"], premises
            assert got["precondition"] == "law", premises
            assert got["witness"] == code, premises

    def test_the_four_preconditions_are_checked_in_order(self):
        cases = (
            ("mass=2 g", "law"),                 # no support at all
            ("support=hole support", "data"),
            #  A support written as a length: `(-inf, inf) m` cannot even be
            #  declared, since a value in a unit that is no symbol unit must be
            #  a rational, so the unit control is a number with a unit.
            ("support=2 m", "unit"),
            ("support=? support", "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + " at what is the maximum entropy "
                                   "density?")
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_maximum_entropy(
            "derive maximum entropy density on [0, inf) with mean mu")
        assert got["ok"], got
        assert got["value"] == "1 + ln(mu)"
        assert got["record"].family == "exponential"
        assert got["record"].constraints == {"mean": "mu"}
        assert dp.ask_maximum_entropy(
            "derive maximum entropy density on") is None

    def test_a_constraint_is_read_by_the_program(self):
        from glm_universal.reasoning import maxent as ME
        assert ME.parse_constraints("mean mu and variance sigma^2") == \
            {"mean": "mu", "variance": "sigma^2"}
        with pytest.raises(ME.MaxEntError):
            ME.parse_constraints("mean")


class TestTheEigenvalueProblemLaw:
    """`BUILD_ORDER.md` #4, Phase 282: the eigenvalue program's law.

    The gate, declared before it was measured (D13): the program's own six
    declared problems answer through :func:`derivation_planner.plan_declared`
    with its own eigenvalue, index range and eigenfunction (6 of 6, 0 wrong);
    its own four refusals are the law's, in its own words; four controls are
    refused at their own precondition; and the frame's phrasing reaches the
    same law with the same answer.
    """

    ODE = "d2(y)/dx2+lambda*y=0"

    #: ``(conditions, eigenvalue, index range, eigenfunction)`` from the
    #: program's own declared cases (:data:`evaluation.derivation_two_cases`).
    DERIVATIONS = (
        (("y(0)=0", "y(L)=0"), "(n*pi/L)^2", "n = 1, 2, 3, ...",
         "sqrt(2/L)*sin(n*pi*x/L)"),
        (("d(y)/dx(0)=0", "d(y)/dx(L)=0"), "(n*pi/L)^2",
         "n = 0, 1, 2, ...",
         "1/sqrt(L) for n = 0; sqrt(2/L)*cos(n*pi*x/L)"),
        (("y(0)=0", "d(y)/dx(L)=0"), "((2*n - 1)*pi/(2*L))^2",
         "n = 1, 2, 3, ...", "sqrt(2/L)*sin((2*n - 1)*pi*x/(2*L))"),
        (("d(y)/dx(0)=0", "y(L)=0"), "((2*n - 1)*pi/(2*L))^2",
         "n = 1, 2, 3, ...", "sqrt(2/L)*cos((2*n - 1)*pi*x/(2*L))"),
        (("y(0)=y(2*pi)", "d(y)/dx(0)=d(y)/dx(2*pi)"), "m^2",
         "m = 0, +-1, +-2, ...", "exp(i*m*x)/sqrt(2*pi)"),
        (("y(0)=y(L)", "d(y)/dx(0)=d(y)/dx(L)"), "(2*pi*m/L)^2",
         "m = 0, +-1, +-2, ...", "exp(2*pi*i*m*x/L)/sqrt(L)"),
    )

    def _text(self, conditions):
        premises = [f"equation={self.ODE} equation"]
        premises += [f"condition {axis}={condition} condition"
                     for axis, condition in enumerate(conditions, start=1)]
        return "; ".join(premises) + \
            " at what are the eigenvalues and eigenfunctions?"

    def test_the_programs_problems_answer_through_the_law(self):
        for conditions, lam, index, function in self.DERIVATIONS:
            got = dp.plan_declared(self._text(conditions))
            assert got["ok"], got
            assert got["law"] == "eigenvalue problem"
            assert got["plan"] == list(dp.DECLARED_PLAN)
            assert got["value"] == lam, conditions
            assert got["eigen"].index == index, conditions
            assert got["eigen"].eigenfunction == function, conditions

    def test_the_value_is_the_programs_own_text(self):
        got = dp.plan_declared(self._text(("y(0)=0", "y(L)=0")))
        assert got["answer"] == ("lambda_n = (n*pi/L)^2, n = 1, 2, 3, ...; "
                                 "y = sqrt(2/L)*sin(n*pi*x/L)")

    def test_the_programs_refusals_are_the_laws(self):
        cases = (
            #  A second-order problem with one condition.
            (f"equation={self.ODE} equation; condition 1=y(0)=0 condition",
             "UNDERDETERMINED"),
            #  A condition mixing y and y' at one end: no closed form.
            (f"equation={self.ODE} equation; condition 1=y(0)+d(y)/dx(0)=0 "
             "condition; condition 2=y(L)=0 condition", "TRANSCENDENTAL"),
            #  A coefficient that varies with x.
            ("equation=d2(y)/dx2+lambda*y*x=0 equation; "
             "condition 1=y(0)=0 condition; "
             "condition 2=y(L)=0 condition", "UNSUPPORTED"),
            #  More than two conditions.
            (f"equation={self.ODE} equation; condition 1=y(0)=0 condition; "
             "condition 2=y(L)=0 condition; "
             "condition 3=d(y)/dx(0)=0 condition", "UNREADABLE"),
        )
        for premises, code in cases:
            got = dp.plan_declared(
                premises + " at what are the eigenvalues and eigenfunctions?")
            assert not got["ok"], premises
            assert got["precondition"] == "law", premises
            assert got["witness"] == code, premises

    def test_the_four_preconditions_are_checked_in_order(self):
        question = " at what are the eigenvalues and eigenfunctions?"
        cases = (
            ("condition 1=y(0)=0 condition", "law"),        # no equation
            (f"equation={self.ODE} equation; "
             "condition 1=hole condition", "data"),
            ("equation=2 m; condition 1=y(0)=0 condition", "unit"),
            (f"equation={self.ODE} equation; "
             "condition 2=? condition", "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + question)
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_condition_order_is_not_significant(self):
        """The program groups by end point, so 2 before 1 is the same problem."""
        forward = dp.plan_declared(self._text(("y(0)=y(L)",
                                               "d(y)/dx(0)=d(y)/dx(L)")))
        backward = dp.plan_declared(
            f"equation={self.ODE} equation; "
            "condition 2=d(y)/dx(0)=d(y)/dx(L) condition; "
            "condition 1=y(0)=y(L) condition at what are the eigenvalues "
            "and eigenfunctions?")
        assert forward["ok"] and backward["ok"]
        assert forward["value"] == backward["value"] == "(2*pi*m/L)^2"
        assert forward["eigen"].eigenfunction == \
            backward["eigen"].eigenfunction

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_eigenvalue_problem(
            "solve eigenvalue problem for y(x): d2(y)/dx2 + lambda*y = 0; "
            "y(0) = 0; y(L) = 0")
        assert got["ok"], got
        assert got["value"] == "(n*pi/L)^2"
        assert got["parts"] == ["d2(y)/dx2 + lambda*y = 0", "y(0) = 0",
                                "y(L) = 0"]
        assert dp.ask_eigenvalue_problem(
            "solve eigenvalue problem for y(x) d2(y)/dx2") is None


class TestTheTransmissionLaw:
    """`BUILD_ORDER.md` #4, Phase 283: the transmission program's law.

    The gate, declared before it was measured (D13): the program's own five
    declared potentials answer through :func:`derivation_planner.plan_declared`
    with its own coefficient (5 of 5, 0 wrong); its own four refusals are the
    law's, in its own words; four controls are refused at their own
    precondition; and the frame's phrasing reaches the same law.
    """

    #: ``(potential, relation, coefficient, below)`` from the program's own
    #: declared cases (:data:`evaluation.derivation_two_cases`).
    DERIVATIONS = (
        ("alpha*delta(x)", None, "1/(1 + m*alpha^2/(2*hbar^2*E))", False),
        ("-beta*delta(x)", None, "1/(1 + m*beta^2/(2*hbar^2*E))", False),
        ("V0*step(x)", "E>V0", "4*k1*k2/(k1 + k2)^2", False),
        ("V0*step(x)", "E<V0", "0", True),
        ("V0*step(x)+alpha*delta(x)", "E>V0",
         "4*k1*k2/((k1 + k2)^2 + (2*m*alpha/hbar^2)^2)", False),
    )

    def _text(self, potential, relation):
        premises = [f"potential={potential} potential"]
        if relation is not None:
            premises.append(f"relation={relation} relation")
        return "; ".join(premises) + \
            " at what is the transmission coefficient?"

    def test_the_programs_potentials_answer_through_the_law(self):
        for potential, relation, coefficient, below in self.DERIVATIONS:
            got = dp.plan_declared(self._text(potential, relation))
            assert got["ok"], got
            assert got["law"] == "transmission"
            assert got["plan"] == list(dp.DECLARED_PLAN)
            assert got["value"] == coefficient, potential
            assert got["scattering"].below is below, potential
            assert "R = 1 - T" in got["answer"] or below, potential

    def test_the_gibbs_style_definition_is_stated(self):
        got = dp.plan_declared(self._text("alpha*delta(x)", None))
        assert "T = 1/(1 + m*alpha^2/(2*hbar^2*E))" in got["answer"]
        assert "g = 2*m*alpha/hbar^2" in got["answer"]
        assert "k = sqrt(2*m*E)/hbar" in got["answer"]

    def test_the_programs_refusals_are_the_laws(self):
        cases = (
            #  Two deltas at the one point.
            ("potential=alpha*delta(x)+beta*delta(x) potential", "UNSUPPORTED"),
            #  A step with its energy side unsaid.
            ("potential=V0*step(x) potential", "UNREADABLE"),
            #  A potential at another point.
            ("potential=alpha*delta(x-1) potential", "UNSUPPORTED"),
            #  A term that is neither a delta nor a step.
            ("potential=3 potential", "UNREADABLE"),
        )
        for premises, code in cases:
            got = dp.plan_declared(
                premises + " at what is the transmission coefficient?")
            assert not got["ok"], premises
            assert got["precondition"] == "law", premises
            assert got["witness"] == code, premises

    def test_the_four_preconditions_are_checked_in_order(self):
        question = " at what is the transmission coefficient?"
        cases = (
            ("relation=E>V0 relation", "law"),           # no potential
            ("potential=hole potential", "data"),
            ("potential=2 m", "unit"),
            ("potential=alpha*delta(x) potential; relation=? relation",
             "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + question)
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_transmission(
            "derive transmission coefficient for V(x) = V0*step(x), E > V0")
        assert got["ok"], got
        assert got["value"] == "4*k1*k2/(k1 + k2)^2"
        assert got["scattering"].has_step and not got["scattering"].has_delta
        assert dp.ask_transmission("derive transmission coefficient for") is None


class TestTheFFTLaw:
    """`BUILD_ORDER.md` #4, Phase 284: the FFT program's law.

    The gate, declared before it was measured (D13): the program's own four
    declared transforms answer through :func:`derivation_planner.plan_declared`
    with its own stages, butterflies, twiddle count and orders (4 of 4, 0
    wrong); its own refusal is the law's, in its own words; four controls are
    refused at their own precondition; and the frame's phrasing reaches the
    same law.
    """

    #: ``(size, direction, stages, butterflies, twiddles, output order,
    #: input order)`` from the program's own declared cases.
    DERIVATIONS = (
        (8, "dif", 3, 12, 5, [0, 4, 2, 6, 1, 5, 3, 7], None),
        (8, "dit", 3, 12, 5, None, [0, 4, 2, 6, 1, 5, 3, 7]),
        (16, "dif", 4, 32, 17,
         [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15], None),
        (2, "dif", 1, 1, 0, [0, 1], None),
    )

    def _text(self, size, kind):
        return (f"size={size} -; direction={kind} direction at what is the "
                "fft?")

    def test_the_programs_transforms_answer_through_the_law(self):
        for size, kind, stages, flies, twiddles, out_order, in_order in \
                self.DERIVATIONS:
            got = dp.plan_declared(self._text(size, kind))
            assert got["ok"], got
            assert got["law"] == "fft"
            assert got["plan"] == list(dp.DECLARED_PLAN)
            f = got["fft"]
            assert (f.stages, len(f.butterflies), f.nontrivial_twiddles) == \
                (stages, flies, twiddles), (size, kind)
            assert f.output_order == (out_order or list(range(size)))
            assert f.input_order == (in_order or list(range(size)))

    def test_the_two_directions_are_written_differently(self):
        dif = dp.plan_declared(self._text(4, "dif"))["answer"]
        dit = dp.plan_declared(self._text(4, "dit"))["answer"]
        assert "outputs in bit-reversed order" in dif
        assert "inputs in bit-reversed order" in dit
        assert "W_N^e)" in dif and "a + W_N^e*b" in dit

    def test_the_programs_refusal_is_the_laws(self):
        got = dp.plan_declared(self._text(6, "dif"))
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert got["witness"] == "NOT_POWER_OF_TWO"

    def test_a_direction_that_is_neither_is_the_laws_refusal(self):
        got = dp.plan_declared(self._text(8, "dft"))
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "dif or dit" in got["text"]

    def test_the_four_preconditions_are_checked_in_order(self):
        question = " at what is the fft?"
        cases = (
            ("direction=dif direction", "law"),          # no size
            ("size=hole -", "data"),
            ("size=8 m", "unit"),
            ("size=? -", "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + question)
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_fft("derive decimation-in-frequency fft for N = 8")
        assert got["ok"], got
        assert got["fft"].stages == 3
        assert got["value"] == "3 stages, 12 butterflies"
        assert dp.ask_fft("derive decimation-in-frequency fft for N =") is None


class TestTheRateDistortionLaw:
    """`BUILD_ORDER.md` #4, Phase 289: the rate-distortion program's law.

    The gate, declared before it was measured (D13): the program's own five
    declared sources answer through :func:`derivation_planner.plan_declared`
    with its own function, tight end, zero point and gap flag (5 of 5, 0
    wrong); the program's Hamming-distortion refusal is the law's, in its own
    words; four controls are refused at their own precondition; and the
    frame's phrasing reaches the same law.
    """

    #: ``(source, function, tight_end, zero_from, gap)`` from the program's
    #: own declared cases.
    DERIVATIONS = (
        ("bernoulli(p)", "H(p) - H(D)", "p", "p", False),
        ("bernoulli(1/4)", "H(1/4) - H(D)", "1/4", "1/4", False),
        ("bernoulli(3/4)", "H(1/4) - H(D)", "1/4", "1/4", False),
        ("uniform(3)", "log2(3) - H(D) - D", "2/3", "2/3", False),
        ("[1/2,1/3,1/6]", "H(1/2, 1/3, 1/6) - H(D) - D", "1/3", "1/2", True),
    )

    @staticmethod
    def _text(source, distortion="hamming"):
        return (f"source={source} source; distortion={distortion} distortion "
                "at what is the rate distortion function?")

    def test_the_programs_sources_answer_through_the_law(self):
        for source, fn, tight, zero, gap in self.DERIVATIONS:
            got = dp.plan_declared(self._text(source))
            assert got["ok"], got
            assert got["law"] == "rate distortion"
            assert got["plan"] == list(dp.DECLARED_PLAN)
            assert got["value"] == fn
            r = got["rd"]
            assert (r.source_text, r.function, r.tight_end, r.zero_from,
                    r.gap) == (source, fn, tight, zero, gap)
            if gap:
                assert "NOT_TIGHT" in got["answer"]

    def test_the_programs_hamming_refusal_is_the_laws(self):
        got = dp.plan_declared(
            self._text("bernoulli(1/3)", "distortion[[0,1],[2,0]]"))
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert got["witness"] == "UNSUPPORTED"
        assert "Hamming" in got["text"]

    def test_a_source_it_cannot_read_is_the_laws_refusal(self):
        got = dp.plan_declared(self._text("tuesday"))
        assert not got["ok"] and got["precondition"] == "law"
        assert got["witness"] == "UNREADABLE"

    def test_the_four_preconditions_are_checked_in_order(self):
        question = " at what is the rate distortion function?"
        cases = (
            ("distortion=hamming distortion", "law"),
            ("source=hole source; distortion=hamming distortion", "data"),
            ("source=1/4 metres; distortion=hamming distortion", "unit"),
            ("source=? source; distortion=hamming distortion", "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + question)
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_rate_distortion(
            "derive rate distortion function for bernoulli(1/4) source "
            "with hamming distortion")
        assert got["ok"], got
        assert got["law"] == "rate distortion"
        assert got["rd"].function == "H(1/4) - H(D)"
        got = dp.ask_rate_distortion(
            "derive rate distortion function for [1/2, 1/3, 1/6] source "
            "with hamming distortion")
        assert got["ok"], got
        assert got["rd"].source_text == "[1/2,1/3,1/6]"
        assert got["rd"].gap
        got = dp.ask_rate_distortion(
            "derive rate distortion function for bernoulli(1/3) source "
            "with distortion [[0, 1], [2, 0]]")
        assert not got["ok"] and got["witness"] == "UNSUPPORTED"
        assert dp.ask_rate_distortion(
            "derive rate distortion function for bernoulli(1/4) source") \
            is None


class TestTheRatePosteriorLaw:
    """`BUILD_ORDER.md` #4, Phase 287: the rate-posterior program's law.

    The gate, declared before it was measured (D13): the program's own four
    declared posteriors answer through :func:`derivation_planner.plan_declared`
    with its own normalising constant or formula, mode, grid peak and guard
    flag (4 of 4, 0 wrong); its own refusal is the law's, in its own words;
    four controls are refused at their own precondition; and the frame's
    phrasing reaches the same law.
    """

    #: ``(k, n, constant, mode, peak, guard)`` from the program's own declared
    #: cases; ``None`` k and n is the general Beta(k + 1, n - k + 1) density.
    DERIVATIONS = (
        (None, None, "(n + 1)!/(k!*(n - k)!)", "k/n", None, False),
        (3, 20, "23940", "3/20", "1/5", True),
        (1, 100, "10100", "1/100", "1/100", False),
        (0, 10, "11", "0", "1/1000", False),
    )

    @staticmethod
    def _text(k, n, grid=False):
        if k is None:
            premises = ["k=k errors", "n=n bits"]
        else:
            premises = [f"k={k} errors", f"n={n} bits"]
        if grid:
            premises.append("grid=1 -")
        return "; ".join(premises) + " at what is the rate posterior?"

    def test_the_programs_posteriors_answer_through_the_law(self):
        for k, n, const, mode, peak, guard in self.DERIVATIONS:
            got = dp.plan_declared(self._text(k, n, grid=peak is not None))
            assert got["ok"], got
            assert got["law"] == "rate posterior"
            assert got["plan"] == list(dp.DECLARED_PLAN)
            assert got["value"] == const
            post = got["posterior"]
            assert (post.constant, post.mode) == (const, mode)
            if k is None:
                assert post.k is None and post.n is None and post.grid is None
            else:
                assert (post.k, post.n, str(post.peak)) == (k, n, peak)
                assert (post.peak == post.guard) == guard
            if peak is not None:
                assert "On the machine's grid" in got["answer"]

    def test_the_programs_refusal_is_the_laws(self):
        got = dp.plan_declared(self._text(5, 3))
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert got["witness"] == "INCONSISTENT"
        assert "5 flips cannot be observed in 3 bits" in got["text"]

    def test_a_count_that_is_not_whole_or_its_symbol_is_the_laws_refusal(self):
        got = dp.plan_declared(
            "k=3/2 errors; n=4 bits at what is the rate posterior?")
        assert not got["ok"] and got["precondition"] == "law"
        got = dp.plan_declared(
            "k=3 errors; n=x bits at what is the rate posterior?")
        assert not got["ok"] and got["precondition"] == "law"

    def test_the_grid_flag_is_a_flag(self):
        got = dp.plan_declared(
            "k=3 errors; n=20 bits; grid=2 - at what is the rate posterior?")
        assert not got["ok"] and got["precondition"] == "law"
        assert "grid flag is 1 or 0" in got["text"]

    def test_the_four_preconditions_are_checked_in_order(self):
        question = " at what is the rate posterior?"
        cases = (
            ("n=20 bits", "law"),                    # no k
            ("k=3 errors; n=hole bits", "data"),
            ("k=3 errors; n=20 metres", "unit"),
            ("k=? errors; n=20 bits", "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + question)
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_rate_posterior(
            "derive rate posterior for k = 3 errors in n = 20 bits "
            "on the machine's grid")
        assert got["ok"], got
        assert got["value"] == "23940"
        assert str(got["posterior"].peak) == "1/5"
        assert got["posterior"].peak == got["posterior"].guard
        symbolic = dp.ask_rate_posterior(
            "derive rate posterior for k errors in n bits")
        assert symbolic["ok"], symbolic
        assert symbolic["value"] == "(n + 1)!/(k!*(n - k)!)"
        malformed = dp.ask_rate_posterior("derive rate posterior for k = 3")
        assert malformed is not None and not malformed["ok"]
        assert malformed["precondition"] == "declaration"
        assert dp.ask_rate_posterior("what is the rate of a bit?") is None


class TestTheInformationInequalityLaw:
    """`BUILD_ORDER.md` #4, Phase 293: the information-inequality law.

    The gate, declared before it was measured (D13): all 16 declared
    inequalities of the program answer through
    :func:`derivation_planner.ask_information_inequality` and through the
    declared path with their declared verdict (16 of 16, 0 wrong); the
    program's `UNREADABLE` and `TOO_MANY_VARIABLES` refusals are the law's;
    four controls are refused at their own precondition; and the frame's
    phrasing reaches the same law.
    """

    def test_all_16_declared_inequalities_answer_with_their_verdict(self):
        from glm_universal.evaluation.derivation_two_cases import INEQUALITIES
        for cid, question, want in INEQUALITIES:
            got = dp.ask_information_inequality(question)
            assert got is not None and got["ok"], cid
            assert got["law"] == "information inequality", cid
            assert got["plan"] == list(dp.DECLARED_PLAN), cid
            assert got["value"] == want, cid
            assert got["verdict"].kind == want, cid
            body = question.split(":", 1)[1].strip()
            declared = dp.plan_declared(
                f"claim={body} inequality at is this information inequality "
                "true?")
            assert declared["ok"], cid
            assert declared["value"] == want, cid

    def test_the_programs_refusals_are_the_laws(self):
        from glm_universal.evaluation.derivation_two_cases import REFUSALS
        for cid, question, code in REFUSALS:
            if not cid.startswith("inequality-"):
                continue
            got = dp.ask_information_inequality(question)
            assert got is not None and not got["ok"], cid
            assert got["precondition"] == "law", cid
            assert got["witness"] == code, cid
            assert got["text"].startswith("refused: "), cid

    def test_four_controls_are_refused_at_their_own_precondition(self):
        question = " at is this information inequality true?"
        cases = (
            ("proved=1 -", "law"),
            ("claim=hole inequality", "data"),
            ("claim=|-I(X;Y)>=0 formula", "unit"),
            ("claim=? inequality", "unknowns"),
        )
        for premises, precondition in cases:
            got = dp.plan_declared(premises + question)
            assert not got["ok"], premises
            assert got["precondition"] == precondition, premises

    def test_the_frames_phrasing_is_read_here(self):
        got = dp.ask_information_inequality(
            "prove information inequality: |- H(X) + H(Y) >= H(X,Y)")
        assert got["ok"], got
        assert got["law"] == "information inequality"
        assert got["value"] == "proved"
        assert got["verdict"].kind == "proved"
        assert got["problem"].claim_text == "H(X) + H(Y) >= H(X,Y)"
        assert dp.ask_information_inequality("what is entropy?") is None

class TestThePressureLaw:
    def test_a_declared_pressure_answers_exactly(self):
        got = dp.plan_declared(
            "force=25 N; area=5 m^2 at what is its pressure")
        assert got["ok"]
        assert got["answer"] == "5 N/m^2"
        assert got["value"] == "5"
        assert got["law"] == "pressure"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "force=10 N; area=3 m^2 at what is its pressure")
        assert got["ok"]
        assert got["answer"] == "10/3 N/m^2"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("force=10 N at what is its pressure")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "force=hole N; area=2 m^2 at what is its pressure")
        assert not data["ok"] and data["precondition"] == "data"
        unit = dp.plan_declared(
            "force=10 N; area=2 cm^2 at what is its pressure")
        assert not unit["ok"] and unit["precondition"] == "unit"
        assert unit["witness"] == "cm^2"
        unknowns = dp.plan_declared(
            "force=? N; area=2 m^2 at what is its pressure")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_area_is_refused_not_divided(self):
        got = dp.plan_declared(
            "force=10 N; area=0 m^2 at what is its pressure")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "force=10 N; area=2 m^2 at what is its pressure")
        second = dp.plan_declared(
            "force=12 N; area=2 m^2 at what is its pressure")
        assert first["answer"] == "5 N/m^2"
        assert second["answer"] == "6 N/m^2"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "force=10 N; area=2 m^2 at what is its pressure using the law "
            "pressure = force / area")
        assert got["ok"] and got["law"] == "pressure"


class TestTheWorkLaw:
    def test_a_declared_work_answers_exactly(self):
        got = dp.plan_declared(
            "force=25 N; distance=4 m at what is its work")
        assert got["ok"]
        assert got["answer"] == "100 J"
        assert got["value"] == "100"
        assert got["law"] == "work"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "force=10 N; distance=1/3 m at what is its work")
        assert got["ok"]
        assert got["answer"] == "10/3 J"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("force=10 N at what is its work")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "force=hole N; distance=2 m at what is its work")
        assert not data["ok"] and data["precondition"] == "data"
        unit = dp.plan_declared(
            "force=10 N; distance=2 km at what is its work")
        assert not unit["ok"] and unit["precondition"] == "unit"
        assert unit["witness"] == "km"
        unknowns = dp.plan_declared(
            "force=? N; distance=2 m at what is its work")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "force=10 N; distance=2 m at what is its work")
        second = dp.plan_declared(
            "force=10 N; distance=3 m at what is its work")
        assert first["answer"] == "20 J"
        assert second["answer"] == "30 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "force=10 N; distance=2 m at what is its work using the law "
            "work = force x distance")
        assert got["ok"] and got["law"] == "work"


class TestThePowerLaw:
    def test_a_declared_power_answers_exactly(self):
        got = dp.plan_declared("work=200 J; time=4 s at what is its power")
        assert got["ok"]
        assert got["answer"] == "50 W"
        assert got["value"] == "50"
        assert got["law"] == "power"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("work=10 J; time=3 s at what is its power")
        assert got["ok"]
        assert got["answer"] == "10/3 W"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("work=10 J at what is its power")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "work=hole J; time=2 s at what is its power")
        assert not data["ok"] and data["precondition"] == "data"
        unit = dp.plan_declared(
            "work=10 J; time=2 min at what is its power")
        assert not unit["ok"] and unit["precondition"] == "unit"
        assert unit["witness"] == "min"
        unknowns = dp.plan_declared(
            "work=? J; time=2 s at what is its power")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_time_is_refused_not_divided(self):
        got = dp.plan_declared("work=10 J; time=0 s at what is its power")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "work=10 J; time=2 s at what is its power")
        second = dp.plan_declared(
            "work=10 J; time=5 s at what is its power")
        assert first["answer"] == "5 W"
        assert second["answer"] == "2 W"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "work=10 J; time=2 s at what is its power using the law "
            "power = work / time")
        assert got["ok"] and got["law"] == "power"


class TestTheMomentumLaw:
    def test_a_declared_momentum_answers_exactly(self):
        got = dp.plan_declared(
            "mass=25 kg; velocity=4 m/s at what is its momentum")
        assert got["ok"]
        assert got["answer"] == "100 kg*m/s"
        assert got["value"] == "100"
        assert got["law"] == "momentum"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=10 kg; velocity=1/3 m/s at what is its momentum")
        assert got["ok"]
        assert got["answer"] == "10/3 kg*m/s"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("mass=10 kg at what is its momentum")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; velocity=2 m/s at what is its momentum")
        assert not data["ok"] and data["precondition"] == "data"
        unit = dp.plan_declared(
            "mass=10 g; velocity=2 m/s at what is its momentum")
        assert not unit["ok"] and unit["precondition"] == "unit"
        assert unit["witness"] == "g"
        unknowns = dp.plan_declared(
            "mass=? kg; velocity=2 m/s at what is its momentum")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=10 kg; velocity=2 m/s at what is its momentum")
        second = dp.plan_declared(
            "mass=10 kg; velocity=3 m/s at what is its momentum")
        assert first["answer"] == "20 kg*m/s"
        assert second["answer"] == "30 kg*m/s"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=10 kg; velocity=2 m/s at what is its momentum using the "
            "law momentum = mass x velocity")
        assert got["ok"] and got["law"] == "momentum"


class TestTheKineticEnergyLaw:
    def test_a_declared_kinetic_energy_answers_exactly(self):
        got = dp.plan_declared(
            "mass=4 kg; velocity=3 m/s at what is its kinetic energy")
        assert got["ok"]
        assert got["answer"] == "18 J"
        assert got["value"] == "18"
        assert got["law"] == "kinetic energy"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=1 kg; velocity=1/3 m/s at what is its kinetic energy")
        assert got["ok"]
        assert got["answer"] == "1/18 J"
        assert got["value"] == "1/18"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("mass=4 kg at what is its kinetic energy")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; velocity=3 m/s at what is its kinetic energy")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=4 g; velocity=3 m/s at what is its kinetic energy")
        assert not unit_mass["ok"] and unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_velocity = dp.plan_declared(
            "mass=4 kg; velocity=3 km/h at what is its kinetic energy")
        assert not unit_velocity["ok"] and unit_velocity["precondition"] == "unit"
        assert unit_velocity["witness"] == "km/h"
        unknowns = dp.plan_declared(
            "mass=? kg; velocity=3 m/s at what is its kinetic energy")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_velocity_moves_the_answer_by_its_square(self):
        first = dp.plan_declared(
            "mass=2 kg; velocity=2 m/s at what is its kinetic energy")
        second = dp.plan_declared(
            "mass=2 kg; velocity=3 m/s at what is its kinetic energy")
        assert first["answer"] == "4 J"
        assert second["answer"] == "9 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=4 kg; velocity=3 m/s at what is its kinetic energy using "
            "the law kinetic energy = 1/2 mass x velocity^2")
        assert got["ok"] and got["law"] == "kinetic energy"


class TestTheImpulseLaw:
    def test_a_declared_impulse_answers_exactly(self):
        got = dp.plan_declared(
            "force=12 N; time=3 s at what is its impulse")
        assert got["ok"]
        assert got["answer"] == "36 N*s"
        assert got["value"] == "36"
        assert got["law"] == "impulse"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "force=5 N; time=1/3 s at what is its impulse")
        assert got["ok"]
        assert got["answer"] == "5/3 N*s"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("force=12 N at what is its impulse")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "force=hole N; time=3 s at what is its impulse")
        assert not data["ok"] and data["precondition"] == "data"
        unit_force = dp.plan_declared(
            "force=12 kg; time=3 s at what is its impulse")
        assert not unit_force["ok"] and unit_force["precondition"] == "unit"
        assert unit_force["witness"] == "kg"
        unit_time = dp.plan_declared(
            "force=12 N; time=3 min at what is its impulse")
        assert not unit_time["ok"] and unit_time["precondition"] == "unit"
        assert unit_time["witness"] == "min"
        unknowns = dp.plan_declared(
            "force=12 N; time=? s at what is its impulse")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_time_moves_the_answer(self):
        first = dp.plan_declared(
            "force=10 N; time=2 s at what is its impulse")
        second = dp.plan_declared(
            "force=10 N; time=3 s at what is its impulse")
        assert first["answer"] == "20 N*s"
        assert second["answer"] == "30 N*s"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "force=12 N; time=3 s at what is its impulse using the law "
            "impulse = force x time")
        assert got["ok"] and got["law"] == "impulse"


class TestTheAccelerationLaw:
    def test_a_declared_acceleration_answers_exactly(self):
        got = dp.plan_declared(
            "velocity=20 m/s; time=4 s at what is its acceleration")
        assert got["ok"]
        assert got["answer"] == "5 m/s^2"
        assert got["value"] == "5"
        assert got["law"] == "acceleration"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "velocity=1 m/s; time=3 s at what is its acceleration")
        assert got["ok"]
        assert got["answer"] == "1/3 m/s^2"
        assert got["value"] == "1/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("velocity=20 m/s at what is its acceleration")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "velocity=hole m/s; time=4 s at what is its acceleration")
        assert not data["ok"] and data["precondition"] == "data"
        unit_velocity = dp.plan_declared(
            "velocity=20 km/h; time=4 s at what is its acceleration")
        assert not unit_velocity["ok"]
        assert unit_velocity["precondition"] == "unit"
        assert unit_velocity["witness"] == "km/h"
        unit_time = dp.plan_declared(
            "velocity=20 m/s; time=4 min at what is its acceleration")
        assert not unit_time["ok"] and unit_time["precondition"] == "unit"
        assert unit_time["witness"] == "min"
        unknowns = dp.plan_declared(
            "velocity=20 m/s; time=? s at what is its acceleration")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_time_is_refused_not_divided(self):
        got = dp.plan_declared(
            "velocity=20 m/s; time=0 s at what is its acceleration")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_time_moves_the_answer(self):
        first = dp.plan_declared(
            "velocity=12 m/s; time=3 s at what is its acceleration")
        second = dp.plan_declared(
            "velocity=12 m/s; time=4 s at what is its acceleration")
        assert first["answer"] == "4 m/s^2"
        assert second["answer"] == "3 m/s^2"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "velocity=20 m/s; time=4 s at what is its acceleration using "
            "the law acceleration = velocity / time")
        assert got["ok"] and got["law"] == "acceleration"


class TestTheChargeLaw:
    def test_a_declared_charge_answers_exactly(self):
        got = dp.plan_declared(
            "current=3 A; time=4 s at what is its charge")
        assert got["ok"]
        assert got["answer"] == "12 C"
        assert got["value"] == "12"
        assert got["law"] == "charge"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "current=1/3 A; time=5 s at what is its charge")
        assert got["ok"]
        assert got["answer"] == "5/3 C"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("current=3 A at what is its charge")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "current=hole A; time=4 s at what is its charge")
        assert not data["ok"] and data["precondition"] == "data"
        unit_current = dp.plan_declared(
            "current=3 V; time=4 s at what is its charge")
        assert not unit_current["ok"] and unit_current["precondition"] == "unit"
        assert unit_current["witness"] == "V"
        unit_time = dp.plan_declared(
            "current=3 A; time=4 min at what is its charge")
        assert not unit_time["ok"] and unit_time["precondition"] == "unit"
        assert unit_time["witness"] == "min"
        unknowns = dp.plan_declared(
            "current=3 A; time=? s at what is its charge")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_time_moves_the_answer(self):
        first = dp.plan_declared(
            "current=2 A; time=3 s at what is its charge")
        second = dp.plan_declared(
            "current=2 A; time=5 s at what is its charge")
        assert first["answer"] == "6 C"
        assert second["answer"] == "10 C"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "current=3 A; time=4 s at what is its charge using the law "
            "charge = current x time")
        assert got["ok"] and got["law"] == "charge"


class TestTheVoltageLaw:
    def test_a_declared_voltage_answers_exactly(self):
        got = dp.plan_declared(
            "current=2 A; resistance=6 ohm at what is its voltage")
        assert got["ok"]
        assert got["answer"] == "12 V"
        assert got["value"] == "12"
        assert got["law"] == "voltage"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "current=1/3 A; resistance=5 ohm at what is its voltage")
        assert got["ok"]
        assert got["answer"] == "5/3 V"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("current=2 A at what is its voltage")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "current=hole A; resistance=6 ohm at what is its voltage")
        assert not data["ok"] and data["precondition"] == "data"
        unit_current = dp.plan_declared(
            "current=2 V; resistance=6 ohm at what is its voltage")
        assert not unit_current["ok"] and unit_current["precondition"] == "unit"
        assert unit_current["witness"] == "V"
        unit_resistance = dp.plan_declared(
            "current=2 A; resistance=6 kohm at what is its voltage")
        assert not unit_resistance["ok"]
        assert unit_resistance["precondition"] == "unit"
        assert unit_resistance["witness"] == "kohm"
        unknowns = dp.plan_declared(
            "current=2 A; resistance=? ohm at what is its voltage")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_resistance_moves_the_answer(self):
        first = dp.plan_declared(
            "current=2 A; resistance=3 ohm at what is its voltage")
        second = dp.plan_declared(
            "current=2 A; resistance=5 ohm at what is its voltage")
        assert first["answer"] == "6 V"
        assert second["answer"] == "10 V"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "current=2 A; resistance=6 ohm at what is its voltage using the "
            "law voltage = current x resistance")
        assert got["ok"] and got["law"] == "voltage"


class TestTheEnergyLaw:
    def test_a_declared_energy_answers_exactly(self):
        got = dp.plan_declared(
            "power=50 W; time=4 s at what is its energy")
        assert got["ok"]
        assert got["answer"] == "200 J"
        assert got["value"] == "200"
        assert got["law"] == "energy"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "power=1/3 W; time=5 s at what is its energy")
        assert got["ok"]
        assert got["answer"] == "5/3 J"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("power=50 W at what is its energy")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "power=hole W; time=4 s at what is its energy")
        assert not data["ok"] and data["precondition"] == "data"
        unit_power = dp.plan_declared(
            "power=50 J; time=4 s at what is its energy")
        assert not unit_power["ok"] and unit_power["precondition"] == "unit"
        assert unit_power["witness"] == "J"
        unit_time = dp.plan_declared(
            "power=50 W; time=4 min at what is its energy")
        assert not unit_time["ok"] and unit_time["precondition"] == "unit"
        assert unit_time["witness"] == "min"
        unknowns = dp.plan_declared(
            "power=50 W; time=? s at what is its energy")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_time_moves_the_answer(self):
        first = dp.plan_declared(
            "power=10 W; time=2 s at what is its energy")
        second = dp.plan_declared(
            "power=10 W; time=3 s at what is its energy")
        assert first["answer"] == "20 J"
        assert second["answer"] == "30 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "power=50 W; time=4 s at what is its energy using the law "
            "energy = power x time")
        assert got["ok"] and got["law"] == "energy"


class TestTheFrequencyLaw:
    def test_a_declared_frequency_answers_exactly(self):
        got = dp.plan_declared("period=1/2 s at what is its frequency")
        assert got["ok"]
        assert got["answer"] == "2 Hz"
        assert got["value"] == "2"
        assert got["law"] == "frequency"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("period=3 s at what is its frequency")
        assert got["ok"]
        assert got["answer"] == "1/3 Hz"
        assert got["value"] == "1/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("frequency=4 Hz at what is its frequency")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "period=hole s at what is its frequency")
        assert not data["ok"] and data["precondition"] == "data"
        unit = dp.plan_declared(
            "period=4 min at what is its frequency")
        assert not unit["ok"] and unit["precondition"] == "unit"
        assert unit["witness"] == "min"
        unknowns = dp.plan_declared(
            "period=? s at what is its frequency")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_period_is_refused_not_divided(self):
        got = dp.plan_declared("period=0 s at what is its frequency")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_period_moves_the_answer(self):
        first = dp.plan_declared("period=2 s at what is its frequency")
        second = dp.plan_declared("period=5 s at what is its frequency")
        assert first["answer"] == "0.5 Hz"
        assert second["answer"] == "0.2 Hz"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "period=1/4 s at what is its frequency using the law "
            "frequency = 1 / period")
        assert got["ok"] and got["law"] == "frequency"


class TestTheResistanceLaw:
    def test_a_declared_resistance_answers_exactly(self):
        got = dp.plan_declared("voltage=6 V; current=2 A at what is its resistance")
        assert got["ok"]
        assert got["answer"] == "3 ohm"
        assert got["value"] == "3"
        assert got["law"] == "resistance"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("voltage=5 V; current=3 A at what is its resistance")
        assert got["ok"]
        assert got["answer"] == "5/3 ohm"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("voltage=6 V at what is its resistance")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "voltage=hole V; current=2 A at what is its resistance")
        assert not data["ok"] and data["precondition"] == "data"
        unit_voltage = dp.plan_declared(
            "voltage=6 mV; current=2 A at what is its resistance")
        assert not unit_voltage["ok"]
        assert unit_voltage["precondition"] == "unit"
        assert unit_voltage["witness"] == "mV"
        unit_current = dp.plan_declared(
            "voltage=6 V; current=2 mA at what is its resistance")
        assert not unit_current["ok"]
        assert unit_current["precondition"] == "unit"
        assert unit_current["witness"] == "mA"
        unknowns = dp.plan_declared(
            "voltage=6 V; current=? A at what is its resistance")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_current_is_refused_not_divided(self):
        got = dp.plan_declared("voltage=6 V; current=0 A at what is its resistance")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "voltage=6 V; current=2 A at what is its resistance")
        second = dp.plan_declared(
            "voltage=6 V; current=3 A at what is its resistance")
        assert first["answer"] == "3 ohm"
        assert second["answer"] == "2 ohm"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "voltage=6 V; current=2 A at what is its resistance using the law "
            "resistance = voltage / current")
        assert got["ok"] and got["law"] == "resistance"


class TestTheCurrentLaw:
    def test_a_declared_current_answers_exactly(self):
        got = dp.plan_declared("voltage=6 V; resistance=3 ohm at what is its current")
        assert got["ok"]
        assert got["answer"] == "2 A"
        assert got["value"] == "2"
        assert got["law"] == "current"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("voltage=2 V; resistance=3 ohm at what is its current")
        assert got["ok"]
        assert got["answer"] == "2/3 A"
        assert got["value"] == "2/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("voltage=6 V at what is its current")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "voltage=hole V; resistance=3 ohm at what is its current")
        assert not data["ok"] and data["precondition"] == "data"
        unit_voltage = dp.plan_declared(
            "voltage=6 mV; resistance=3 ohm at what is its current")
        assert not unit_voltage["ok"]
        assert unit_voltage["precondition"] == "unit"
        assert unit_voltage["witness"] == "mV"
        unit_resistance = dp.plan_declared(
            "voltage=6 V; resistance=3 kohm at what is its current")
        assert not unit_resistance["ok"]
        assert unit_resistance["precondition"] == "unit"
        assert unit_resistance["witness"] == "kohm"
        unknowns = dp.plan_declared(
            "voltage=6 V; resistance=? ohm at what is its current")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_resistance_is_refused_not_divided(self):
        got = dp.plan_declared("voltage=6 V; resistance=0 ohm at what is its current")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "voltage=6 V; resistance=3 ohm at what is its current")
        second = dp.plan_declared(
            "voltage=6 V; resistance=6 ohm at what is its current")
        assert first["answer"] == "2 A"
        assert second["answer"] == "1 A"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "voltage=6 V; resistance=3 ohm at what is its current using the "
            "law current = voltage / resistance")
        assert got["ok"] and got["law"] == "current"


class TestTheWeightLaw:
    def test_a_declared_weight_answers_exactly(self):
        got = dp.plan_declared("mass=3 kg; gravity=10 m/s^2 at what is its weight")
        assert got["ok"]
        assert got["answer"] == "30 N"
        assert got["value"] == "30"
        assert got["law"] == "weight"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=1/3 kg; gravity=10 m/s^2 at what is its weight")
        assert got["ok"]
        assert got["answer"] == "10/3 N"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("mass=3 kg at what is its weight")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; gravity=10 m/s^2 at what is its weight")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=3 g; gravity=10 m/s^2 at what is its weight")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_gravity = dp.plan_declared(
            "mass=3 kg; gravity=10 m/s at what is its weight")
        assert not unit_gravity["ok"]
        assert unit_gravity["precondition"] == "unit"
        assert unit_gravity["witness"] == "m/s"
        unknowns = dp.plan_declared(
            "mass=3 kg; gravity=? m/s^2 at what is its weight")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=3 kg; gravity=10 m/s^2 at what is its weight")
        second = dp.plan_declared(
            "mass=3 kg; gravity=9 m/s^2 at what is its weight")
        assert first["answer"] == "30 N"
        assert second["answer"] == "27 N"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=3 kg; gravity=10 m/s^2 at what is its weight using the law "
            "weight = mass x gravity")
        assert got["ok"] and got["law"] == "weight"


class TestTheMassLaw:
    def test_a_declared_mass_answers_exactly(self):
        got = dp.plan_declared("density=2 g/cm^3; volume=3 cm^3 at what is its mass")
        assert got["ok"]
        assert got["answer"] == "6 g"
        assert got["value"] == "6"
        assert got["law"] == "mass"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "density=1/3 g/cm^3; volume=5 cm^3 at what is its mass")
        assert got["ok"]
        assert got["answer"] == "5/3 g"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("density=2 g/cm^3 at what is its mass")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "density=hole g/cm^3; volume=3 cm^3 at what is its mass")
        assert not data["ok"] and data["precondition"] == "data"
        unit_density = dp.plan_declared(
            "density=2 kg/m^3; volume=3 cm^3 at what is its mass")
        assert not unit_density["ok"]
        assert unit_density["precondition"] == "unit"
        assert unit_density["witness"] == "kg/m^3"
        unit_volume = dp.plan_declared(
            "density=2 g/cm^3; volume=3 m^3 at what is its mass")
        assert not unit_volume["ok"]
        assert unit_volume["precondition"] == "unit"
        assert unit_volume["witness"] == "m^3"
        unknowns = dp.plan_declared(
            "density=2 g/cm^3; volume=? cm^3 at what is its mass")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "density=2 g/cm^3; volume=3 cm^3 at what is its mass")
        second = dp.plan_declared(
            "density=2 g/cm^3; volume=5 cm^3 at what is its mass")
        assert first["answer"] == "6 g"
        assert second["answer"] == "10 g"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "density=2 g/cm^3; volume=3 cm^3 at what is its mass using the law "
            "mass = density x volume")
        assert got["ok"] and got["law"] == "mass"


class TestTheVolumeLaw:
    def test_a_declared_volume_answers_exactly(self):
        got = dp.plan_declared("mass=6 g; density=2 g/cm^3 at what is its volume")
        assert got["ok"]
        assert got["answer"] == "3 cm^3"
        assert got["value"] == "3"
        assert got["law"] == "volume"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=5 g; density=3 g/cm^3 at what is its volume")
        assert got["ok"]
        assert got["answer"] == "5/3 cm^3"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("mass=6 g at what is its volume")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole g; density=2 g/cm^3 at what is its volume")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=6 kg; density=2 g/cm^3 at what is its volume")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "kg"
        unit_density = dp.plan_declared(
            "mass=6 g; density=2 kg/m^3 at what is its volume")
        assert not unit_density["ok"]
        assert unit_density["precondition"] == "unit"
        assert unit_density["witness"] == "kg/m^3"
        unknowns = dp.plan_declared(
            "mass=6 g; density=? g/cm^3 at what is its volume")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_density_is_refused_not_divided(self):
        got = dp.plan_declared("mass=6 g; density=0 g/cm^3 at what is its volume")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=6 g; density=2 g/cm^3 at what is its volume")
        second = dp.plan_declared(
            "mass=6 g; density=3 g/cm^3 at what is its volume")
        assert first["answer"] == "3 cm^3"
        assert second["answer"] == "2 cm^3"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=6 g; density=2 g/cm^3 at what is its volume using the law "
            "volume = mass / density")
        assert got["ok"] and got["law"] == "volume"


class TestTheGravityLaw:
    def test_a_declared_gravity_answers_exactly(self):
        got = dp.plan_declared("weight=10 N; mass=2 kg at what is its gravity")
        assert got["ok"]
        assert got["answer"] == "5 m/s^2"
        assert got["value"] == "5"
        assert got["law"] == "gravity"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("weight=5 N; mass=3 kg at what is its gravity")
        assert got["ok"]
        assert got["answer"] == "5/3 m/s^2"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("weight=10 N at what is its gravity")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "weight=hole N; mass=2 kg at what is its gravity")
        assert not data["ok"] and data["precondition"] == "data"
        unit_weight = dp.plan_declared(
            "weight=10 kN; mass=2 kg at what is its gravity")
        assert not unit_weight["ok"]
        assert unit_weight["precondition"] == "unit"
        assert unit_weight["witness"] == "kN"
        unit_mass = dp.plan_declared(
            "weight=10 N; mass=2 g at what is its gravity")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unknowns = dp.plan_declared(
            "weight=10 N; mass=? kg at what is its gravity")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_mass_is_refused_not_divided(self):
        got = dp.plan_declared("weight=10 N; mass=0 kg at what is its gravity")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_premise_moves_the_answer(self):
        first = dp.plan_declared(
            "weight=10 N; mass=2 kg at what is its gravity")
        second = dp.plan_declared(
            "weight=10 N; mass=5 kg at what is its gravity")
        assert first["answer"] == "5 m/s^2"
        assert second["answer"] == "2 m/s^2"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "weight=10 N; mass=2 kg at what is its gravity using the law "
            "gravity = weight / mass")
        assert got["ok"] and got["law"] == "gravity"


class TestThePeriodLaw:
    def test_a_declared_period_answers_exactly(self):
        got = dp.plan_declared("frequency=4 Hz at what is its period")
        assert got["ok"]
        assert got["answer"] == "0.25 s"
        assert got["value"] == "0.25"
        assert got["law"] == "period"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("frequency=3 Hz at what is its period")
        assert got["ok"]
        assert got["answer"] == "1/3 s"
        assert got["value"] == "1/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("period=4 s at what is its period")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "frequency=hole Hz at what is its period")
        assert not data["ok"] and data["precondition"] == "data"
        unit = dp.plan_declared(
            "frequency=4 kHz at what is its period")
        assert not unit["ok"] and unit["precondition"] == "unit"
        assert unit["witness"] == "kHz"
        unknowns = dp.plan_declared(
            "frequency=? Hz at what is its period")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_frequency_is_refused_not_divided(self):
        got = dp.plan_declared("frequency=0 Hz at what is its period")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_frequency_moves_the_answer(self):
        first = dp.plan_declared("frequency=4 Hz at what is its period")
        second = dp.plan_declared("frequency=2 Hz at what is its period")
        assert first["answer"] == "0.25 s"
        assert second["answer"] == "0.5 s"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "frequency=4 Hz at what is its period using the law "
            "period = 1 / frequency")
        assert got["ok"] and got["law"] == "period"


class TestTheDistanceLaw:
    def test_a_declared_distance_answers_exactly(self):
        got = dp.plan_declared("work=10 J; force=2 N at what is its distance")
        assert got["ok"]
        assert got["answer"] == "5 m"
        assert got["value"] == "5"
        assert got["law"] == "distance"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("work=5 J; force=3 N at what is its distance")
        assert got["ok"]
        assert got["answer"] == "5/3 m"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("work=10 J at what is its distance")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "work=hole J; force=2 N at what is its distance")
        assert not data["ok"] and data["precondition"] == "data"
        unit_work = dp.plan_declared(
            "work=10 kJ; force=2 N at what is its distance")
        assert not unit_work["ok"]
        assert unit_work["precondition"] == "unit"
        assert unit_work["witness"] == "kJ"
        unit_force = dp.plan_declared(
            "work=10 J; force=2 kN at what is its distance")
        assert not unit_force["ok"]
        assert unit_force["precondition"] == "unit"
        assert unit_force["witness"] == "kN"
        unknowns = dp.plan_declared(
            "work=10 J; force=? N at what is its distance")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_force_is_refused_not_divided(self):
        got = dp.plan_declared("work=10 J; force=0 N at what is its distance")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_force_moves_the_answer(self):
        first = dp.plan_declared(
            "work=10 J; force=2 N at what is its distance")
        second = dp.plan_declared(
            "work=10 J; force=5 N at what is its distance")
        assert first["answer"] == "5 m"
        assert second["answer"] == "2 m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "work=10 J; force=2 N at what is its distance using the law "
            "distance = work / force")
        assert got["ok"] and got["law"] == "distance"


class TestTheTimeLaw:
    def test_a_declared_time_answers_exactly(self):
        got = dp.plan_declared("work=10 J; power=2 W at what is its time")
        assert got["ok"]
        assert got["answer"] == "5 s"
        assert got["value"] == "5"
        assert got["law"] == "time"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("work=5 J; power=3 W at what is its time")
        assert got["ok"]
        assert got["answer"] == "5/3 s"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("work=10 J at what is its time")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "work=hole J; power=2 W at what is its time")
        assert not data["ok"] and data["precondition"] == "data"
        unit_work = dp.plan_declared(
            "work=10 kJ; power=2 W at what is its time")
        assert not unit_work["ok"]
        assert unit_work["precondition"] == "unit"
        assert unit_work["witness"] == "kJ"
        unit_power = dp.plan_declared(
            "work=10 J; power=2 kW at what is its time")
        assert not unit_power["ok"]
        assert unit_power["precondition"] == "unit"
        assert unit_power["witness"] == "kW"
        unknowns = dp.plan_declared(
            "work=10 J; power=? W at what is its time")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_power_is_refused_not_divided(self):
        got = dp.plan_declared("work=10 J; power=0 W at what is its time")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_power_moves_the_answer(self):
        first = dp.plan_declared(
            "work=10 J; power=2 W at what is its time")
        second = dp.plan_declared(
            "work=10 J; power=5 W at what is its time")
        assert first["answer"] == "5 s"
        assert second["answer"] == "2 s"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "work=10 J; power=2 W at what is its time using the law "
            "time = work / power")
        assert got["ok"] and got["law"] == "time"


class TestTheVelocityLaw:
    def test_a_declared_velocity_answers_exactly(self):
        got = dp.plan_declared(
            "momentum=10 kg*m/s; mass=2 kg at what is its velocity")
        assert got["ok"]
        assert got["answer"] == "5 m/s"
        assert got["value"] == "5"
        assert got["law"] == "velocity"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "momentum=5 kg*m/s; mass=3 kg at what is its velocity")
        assert got["ok"]
        assert got["answer"] == "5/3 m/s"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("momentum=10 kg*m/s at what is its velocity")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "momentum=hole kg*m/s; mass=2 kg at what is its velocity")
        assert not data["ok"] and data["precondition"] == "data"
        unit_momentum = dp.plan_declared(
            "momentum=10 kg*m/s; mass=2 g at what is its velocity")
        assert not unit_momentum["ok"]
        assert unit_momentum["precondition"] == "unit"
        assert unit_momentum["witness"] == "g"
        unit_other = dp.plan_declared(
            "momentum=10 N*s; mass=2 kg at what is its velocity")
        assert not unit_other["ok"]
        assert unit_other["precondition"] == "unit"
        assert unit_other["witness"] == "N*s"
        unknowns = dp.plan_declared(
            "momentum=10 kg*m/s; mass=? kg at what is its velocity")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_mass_is_refused_not_divided(self):
        got = dp.plan_declared(
            "momentum=10 kg*m/s; mass=0 kg at what is its velocity")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_mass_moves_the_answer(self):
        first = dp.plan_declared(
            "momentum=10 kg*m/s; mass=2 kg at what is its velocity")
        second = dp.plan_declared(
            "momentum=10 kg*m/s; mass=5 kg at what is its velocity")
        assert first["answer"] == "5 m/s"
        assert second["answer"] == "2 m/s"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "momentum=10 kg*m/s; mass=2 kg at what is its velocity using "
            "the law velocity = momentum / mass")
        assert got["ok"] and got["law"] == "velocity"


class TestTheHeightLaw:
    def test_a_declared_height_answers_exactly(self):
        got = dp.plan_declared("area=12 m^2; width=3 m at what is its height")
        assert got["ok"]
        assert got["answer"] == "4 m"
        assert got["value"] == "4"
        assert got["law"] == "height"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("area=10 m^2; width=3 m at what is its height")
        assert got["ok"]
        assert got["answer"] == "10/3 m"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("area=12 m^2 at what is its height")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "area=hole m^2; width=3 m at what is its height")
        assert not data["ok"] and data["precondition"] == "data"
        unit_area = dp.plan_declared(
            "area=12 cm^2; width=3 m at what is its height")
        assert not unit_area["ok"]
        assert unit_area["precondition"] == "unit"
        assert unit_area["witness"] == "cm^2"
        unit_width = dp.plan_declared(
            "area=12 m^2; width=3 cm at what is its height")
        assert not unit_width["ok"]
        assert unit_width["precondition"] == "unit"
        assert unit_width["witness"] == "cm"
        unknowns = dp.plan_declared(
            "area=12 m^2; width=? m at what is its height")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_width_is_refused_not_divided(self):
        got = dp.plan_declared("area=12 m^2; width=0 m at what is its height")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_width_moves_the_answer(self):
        first = dp.plan_declared("area=12 m^2; width=3 m at what is its height")
        second = dp.plan_declared("area=12 m^2; width=4 m at what is its height")
        assert first["answer"] == "4 m"
        assert second["answer"] == "3 m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "area=12 m^2; width=3 m at what is its height using the law "
            "height = area / width")
        assert got["ok"] and got["law"] == "height"


class TestTheWidthLaw:
    def test_a_declared_width_answers_exactly(self):
        got = dp.plan_declared("area=12 m^2; height=3 m at what is its width")
        assert got["ok"]
        assert got["answer"] == "4 m"
        assert got["value"] == "4"
        assert got["law"] == "width"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("area=10 m^2; height=3 m at what is its width")
        assert got["ok"]
        assert got["answer"] == "10/3 m"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("area=12 m^2 at what is its width")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "area=hole m^2; height=3 m at what is its width")
        assert not data["ok"] and data["precondition"] == "data"
        unit_area = dp.plan_declared(
            "area=12 cm^2; height=3 m at what is its width")
        assert not unit_area["ok"]
        assert unit_area["precondition"] == "unit"
        assert unit_area["witness"] == "cm^2"
        unit_height = dp.plan_declared(
            "area=12 m^2; height=3 cm at what is its width")
        assert not unit_height["ok"]
        assert unit_height["precondition"] == "unit"
        assert unit_height["witness"] == "cm"
        unknowns = dp.plan_declared(
            "area=12 m^2; height=? m at what is its width")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_height_is_refused_not_divided(self):
        got = dp.plan_declared("area=12 m^2; height=0 m at what is its width")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_height_moves_the_answer(self):
        first = dp.plan_declared("area=12 m^2; height=3 m at what is its width")
        second = dp.plan_declared("area=12 m^2; height=4 m at what is its width")
        assert first["answer"] == "4 m"
        assert second["answer"] == "3 m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "area=12 m^2; height=3 m at what is its width using the law "
            "width = area / height")
        assert got["ok"] and got["law"] == "width"


class TestTheWavelengthLaw:
    def test_a_declared_wavelength_answers_exactly(self):
        got = dp.plan_declared("speed=12 m/s; frequency=3 Hz at what is its wavelength")
        assert got["ok"]
        assert got["answer"] == "4 m"
        assert got["value"] == "4"
        assert got["law"] == "wavelength"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("speed=10 m/s; frequency=3 Hz at what is its wavelength")
        assert got["ok"]
        assert got["answer"] == "10/3 m"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("speed=12 m/s at what is its wavelength")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "speed=hole m/s; frequency=3 Hz at what is its wavelength")
        assert not data["ok"] and data["precondition"] == "data"
        unit_speed = dp.plan_declared(
            "speed=12 km/h; frequency=3 Hz at what is its wavelength")
        assert not unit_speed["ok"]
        assert unit_speed["precondition"] == "unit"
        assert unit_speed["witness"] == "km/h"
        unit_freq = dp.plan_declared(
            "speed=12 m/s; frequency=3 kHz at what is its wavelength")
        assert not unit_freq["ok"]
        assert unit_freq["precondition"] == "unit"
        assert unit_freq["witness"] == "kHz"
        unknowns = dp.plan_declared(
            "speed=12 m/s; frequency=? Hz at what is its wavelength")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_frequency_is_refused_not_divided(self):
        got = dp.plan_declared("speed=12 m/s; frequency=0 Hz at what is its wavelength")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_frequency_moves_the_answer(self):
        first = dp.plan_declared("speed=12 m/s; frequency=3 Hz at what is its wavelength")
        second = dp.plan_declared("speed=12 m/s; frequency=4 Hz at what is its wavelength")
        assert first["answer"] == "4 m"
        assert second["answer"] == "3 m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "speed=12 m/s; frequency=3 Hz at what is its wavelength using the "
            "law wavelength = speed / frequency")
        assert got["ok"] and got["law"] == "wavelength"


class TestTheAmountLaw:
    def test_a_declared_amount_answers_exactly(self):
        got = dp.plan_declared("mass=36 g; molar mass=18 g/mol at what is its amount")
        assert got["ok"]
        assert got["answer"] == "2 mol"
        assert got["value"] == "2"
        assert got["law"] == "amount"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("mass=10 g; molar mass=3 g/mol at what is its amount")
        assert got["ok"]
        assert got["answer"] == "10/3 mol"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("mass=36 g at what is its amount")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole g; molar mass=18 g/mol at what is its amount")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=36 kg; molar mass=18 g/mol at what is its amount")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "kg"
        unit_molar = dp.plan_declared(
            "mass=36 g; molar mass=18 kg/mol at what is its amount")
        assert not unit_molar["ok"]
        assert unit_molar["precondition"] == "unit"
        assert unit_molar["witness"] == "kg/mol"
        unknowns = dp.plan_declared(
            "mass=? g; molar mass=18 g/mol at what is its amount")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_molar_mass_is_refused_not_divided(self):
        got = dp.plan_declared("mass=36 g; molar mass=0 g/mol at what is its amount")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_mass_moves_the_answer(self):
        first = dp.plan_declared("mass=36 g; molar mass=18 g/mol at what is its amount")
        second = dp.plan_declared("mass=18 g; molar mass=18 g/mol at what is its amount")
        assert first["answer"] == "2 mol"
        assert second["answer"] == "1 mol"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=36 g; molar mass=18 g/mol at what is its amount using the "
            "law amount = mass / molar mass")
        assert got["ok"] and got["law"] == "amount"


class TestTheEfficiencyLaw:
    def test_a_declared_efficiency_answers_exactly(self):
        got = dp.plan_declared(
            "useful energy=30 J; total energy=40 J at what is its efficiency")
        assert got["ok"]
        assert got["answer"] == "0.75"
        assert got["value"] == "0.75"
        assert got["law"] == "efficiency"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "useful energy=10 J; total energy=3 J at what is its efficiency")
        assert got["ok"]
        assert got["answer"] == "10/3"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("useful energy=30 J at what is its efficiency")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "useful energy=hole J; total energy=40 J at what is its efficiency")
        assert not data["ok"] and data["precondition"] == "data"
        unit_useful = dp.plan_declared(
            "useful energy=30 kJ; total energy=40 J at what is its efficiency")
        assert not unit_useful["ok"]
        assert unit_useful["precondition"] == "unit"
        assert unit_useful["witness"] == "kJ"
        unit_total = dp.plan_declared(
            "useful energy=30 J; total energy=40 kJ at what is its efficiency")
        assert not unit_total["ok"]
        assert unit_total["precondition"] == "unit"
        assert unit_total["witness"] == "kJ"
        unknowns = dp.plan_declared(
            "useful energy=? J; total energy=40 J at what is its efficiency")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_total_energy_is_refused_not_divided(self):
        got = dp.plan_declared(
            "useful energy=30 J; total energy=0 J at what is its efficiency")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_total_energy_moves_the_answer(self):
        first = dp.plan_declared(
            "useful energy=30 J; total energy=40 J at what is its efficiency")
        second = dp.plan_declared(
            "useful energy=30 J; total energy=50 J at what is its efficiency")
        assert first["answer"] == "0.75"
        assert second["answer"] == "0.6"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "useful energy=30 J; total energy=40 J at what is its efficiency "
            "using the law efficiency = useful energy / total energy")
        assert got["ok"] and got["law"] == "efficiency"


class TestTheMechanicalAdvantageLaw:
    def test_a_declared_advantage_answers_exactly(self):
        got = dp.plan_declared("load=60 N; effort=20 N at what is its mechanical advantage")
        assert got["ok"]
        assert got["answer"] == "3"
        assert got["value"] == "3"
        assert got["law"] == "mechanical advantage"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("load=10 N; effort=3 N at what is its mechanical advantage")
        assert got["ok"]
        assert got["answer"] == "10/3"
        assert got["value"] == "10/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("load=60 N at what is its mechanical advantage")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "load=hole N; effort=20 N at what is its mechanical advantage")
        assert not data["ok"] and data["precondition"] == "data"
        unit_load = dp.plan_declared(
            "load=60 kN; effort=20 N at what is its mechanical advantage")
        assert not unit_load["ok"]
        assert unit_load["precondition"] == "unit"
        assert unit_load["witness"] == "kN"
        unit_effort = dp.plan_declared(
            "load=60 N; effort=20 kN at what is its mechanical advantage")
        assert not unit_effort["ok"]
        assert unit_effort["precondition"] == "unit"
        assert unit_effort["witness"] == "kN"
        unknowns = dp.plan_declared(
            "load=60 N; effort=? N at what is its mechanical advantage")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_effort_is_refused_not_divided(self):
        got = dp.plan_declared("load=60 N; effort=0 N at what is its mechanical advantage")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_effort_moves_the_answer(self):
        first = dp.plan_declared("load=60 N; effort=20 N at what is its mechanical advantage")
        second = dp.plan_declared("load=60 N; effort=30 N at what is its mechanical advantage")
        assert first["answer"] == "3"
        assert second["answer"] == "2"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "load=60 N; effort=20 N at what is its mechanical advantage using "
            "the law mechanical advantage = load / effort")
        assert got["ok"] and got["law"] == "mechanical advantage"


class TestThePerimeterLaw:
    def test_a_declared_perimeter_answers_exactly(self):
        got = dp.plan_declared("width=3 m; height=4 m at what is its perimeter")
        assert got["ok"]
        assert got["answer"] == "14 m"
        assert got["value"] == "14"
        assert got["law"] == "perimeter"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("width=1/2 m; height=1/3 m at what is its perimeter")
        assert got["ok"]
        assert got["answer"] == "5/3 m"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("width=3 m at what is its perimeter")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "width=hole m; height=4 m at what is its perimeter")
        assert not data["ok"] and data["precondition"] == "data"
        unit_width = dp.plan_declared(
            "width=3 cm; height=4 m at what is its perimeter")
        assert not unit_width["ok"]
        assert unit_width["precondition"] == "unit"
        assert unit_width["witness"] == "cm"
        unit_height = dp.plan_declared(
            "width=3 m; height=4 cm at what is its perimeter")
        assert not unit_height["ok"]
        assert unit_height["precondition"] == "unit"
        assert unit_height["witness"] == "cm"
        unknowns = dp.plan_declared(
            "width=? m; height=4 m at what is its perimeter")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_width_is_allowed_because_there_is_no_division(self):
        got = dp.plan_declared("width=0 m; height=4 m at what is its perimeter")
        assert got["ok"]
        assert got["answer"] == "8 m"

    def test_a_changed_width_moves_the_answer(self):
        first = dp.plan_declared("width=3 m; height=4 m at what is its perimeter")
        second = dp.plan_declared("width=5 m; height=4 m at what is its perimeter")
        assert first["answer"] == "14 m"
        assert second["answer"] == "18 m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "width=3 m; height=4 m at what is its perimeter using the law "
            "perimeter = 2 x (width + height)")
        assert got["ok"] and got["law"] == "perimeter"


class TestTheSpringConstantLaw:
    def test_a_declared_spring_constant_answers_exactly(self):
        got = dp.plan_declared("force=12 N; extension=3 m at what is its spring constant")
        assert got["ok"]
        assert got["answer"] == "4 N/m"
        assert got["value"] == "4"
        assert got["law"] == "spring constant"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("force=1 N; extension=3 m at what is its spring constant")
        assert got["ok"]
        assert got["answer"] == "1/3 N/m"
        assert got["value"] == "1/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("force=12 N at what is its spring constant")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "force=hole N; extension=3 m at what is its spring constant")
        assert not data["ok"] and data["precondition"] == "data"
        unit_force = dp.plan_declared(
            "force=12 kN; extension=3 m at what is its spring constant")
        assert not unit_force["ok"]
        assert unit_force["precondition"] == "unit"
        assert unit_force["witness"] == "kN"
        unit_extension = dp.plan_declared(
            "force=12 N; extension=3 cm at what is its spring constant")
        assert not unit_extension["ok"]
        assert unit_extension["precondition"] == "unit"
        assert unit_extension["witness"] == "cm"
        unknowns = dp.plan_declared(
            "force=? N; extension=3 m at what is its spring constant")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_extension_is_refused_not_divided(self):
        got = dp.plan_declared("force=12 N; extension=0 m at what is its spring constant")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_extension_moves_the_answer(self):
        first = dp.plan_declared(
            "force=12 N; extension=3 m at what is its spring constant")
        second = dp.plan_declared(
            "force=12 N; extension=4 m at what is its spring constant")
        assert first["answer"] == "4 N/m"
        assert second["answer"] == "3 N/m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "force=12 N; extension=3 m at what is its spring constant using "
            "the law spring constant = force / extension")
        assert got["ok"] and got["law"] == "spring constant"


class TestTheExtensionLaw:
    def test_a_declared_extension_answers_exactly(self):
        got = dp.plan_declared(
            "force=12 N; spring constant=4 N/m at what is its extension")
        assert got["ok"]
        assert got["answer"] == "3 m"
        assert got["value"] == "3"
        assert got["law"] == "extension"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "force=1 N; spring constant=3 N/m at what is its extension")
        assert got["ok"]
        assert got["answer"] == "1/3 m"
        assert got["value"] == "1/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("force=12 N at what is its extension")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "force=hole N; spring constant=4 N/m at what is its extension")
        assert not data["ok"] and data["precondition"] == "data"
        unit_force = dp.plan_declared(
            "force=12 kN; spring constant=4 N/m at what is its extension")
        assert not unit_force["ok"]
        assert unit_force["precondition"] == "unit"
        assert unit_force["witness"] == "kN"
        unit_constant = dp.plan_declared(
            "force=12 N; spring constant=4 N/cm at what is its extension")
        assert not unit_constant["ok"]
        assert unit_constant["precondition"] == "unit"
        assert unit_constant["witness"] == "N/cm"
        unknowns = dp.plan_declared(
            "force=? N; spring constant=4 N/m at what is its extension")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_spring_constant_is_refused_not_divided(self):
        got = dp.plan_declared(
            "force=12 N; spring constant=0 N/m at what is its extension")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_spring_constant_moves_the_answer(self):
        first = dp.plan_declared(
            "force=12 N; spring constant=4 N/m at what is its extension")
        second = dp.plan_declared(
            "force=12 N; spring constant=6 N/m at what is its extension")
        assert first["answer"] == "3 m"
        assert second["answer"] == "2 m"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "force=12 N; spring constant=4 N/m at what is its extension "
            "using the law extension = force / spring constant")
        assert got["ok"] and got["law"] == "extension"


class TestTheFlowRateLaw:
    def test_a_declared_flow_rate_answers_exactly(self):
        got = dp.plan_declared("volume=12 m^3; time=3 s at what is its flow rate")
        assert got["ok"]
        assert got["answer"] == "4 m^3/s"
        assert got["value"] == "4"
        assert got["law"] == "flow rate"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared("volume=1 m^3; time=3 s at what is its flow rate")
        assert got["ok"]
        assert got["answer"] == "1/3 m^3/s"
        assert got["value"] == "1/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("volume=12 m^3 at what is its flow rate")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "volume=hole m^3; time=3 s at what is its flow rate")
        assert not data["ok"] and data["precondition"] == "data"
        unit_volume = dp.plan_declared(
            "volume=12 cm^3; time=3 s at what is its flow rate")
        assert not unit_volume["ok"]
        assert unit_volume["precondition"] == "unit"
        assert unit_volume["witness"] == "cm^3"
        unit_time = dp.plan_declared(
            "volume=12 m^3; time=3 min at what is its flow rate")
        assert not unit_time["ok"]
        assert unit_time["precondition"] == "unit"
        assert unit_time["witness"] == "min"
        unknowns = dp.plan_declared(
            "volume=? m^3; time=3 s at what is its flow rate")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_time_is_refused_not_divided(self):
        got = dp.plan_declared("volume=12 m^3; time=0 s at what is its flow rate")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_time_moves_the_answer(self):
        first = dp.plan_declared("volume=12 m^3; time=3 s at what is its flow rate")
        second = dp.plan_declared("volume=12 m^3; time=4 s at what is its flow rate")
        assert first["answer"] == "4 m^3/s"
        assert second["answer"] == "3 m^3/s"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "volume=12 m^3; time=3 s at what is its flow rate using the law "
            "flow rate = volume / time")
        assert got["ok"] and got["law"] == "flow rate"


class TestTheHeatLaw:
    def test_a_declared_heat_answers_exactly(self):
        got = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K; temperature change=5 K at "
            "what is its heat")
        assert got["ok"]
        assert got["answer"] == "100 J"
        assert got["value"] == "100"
        assert got["law"] == "heat"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=1/2 kg; specific heat=3 J/kg/K; temperature change=2 K at "
            "what is its heat")
        assert got["ok"]
        assert got["answer"] == "3 J"
        assert got["value"] == "3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K at what is its heat")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; specific heat=10 J/kg/K; temperature change=5 K at "
            "what is its heat")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=2 g; specific heat=10 J/kg/K; temperature change=5 K at "
            "what is its heat")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_specific = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg; temperature change=5 K at "
            "what is its heat")
        assert not unit_specific["ok"]
        assert unit_specific["precondition"] == "unit"
        assert unit_specific["witness"] == "J/kg"
        unit_change = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K; temperature change=5 C at "
            "what is its heat")
        assert not unit_change["ok"]
        assert unit_change["precondition"] == "unit"
        assert unit_change["witness"] == "C"
        unknowns = dp.plan_declared(
            "mass=? kg; specific heat=10 J/kg/K; temperature change=5 K at "
            "what is its heat")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_temperature_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K; temperature change=5 K at "
            "what is its heat")
        second = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K; temperature change=7 K at "
            "what is its heat")
        assert first["answer"] == "100 J"
        assert second["answer"] == "140 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K; temperature change=5 K at "
            "what is its heat using the law heat = mass x specific heat x "
            "temperature change")
        assert got["ok"] and got["law"] == "heat"


class TestTheLatentHeatLaw:
    def test_a_declared_latent_heat_answers_exactly(self):
        got = dp.plan_declared(
            "mass=2 kg; specific latent heat=100 J/kg at what is its "
            "latent heat")
        assert got["ok"]
        assert got["answer"] == "200 J"
        assert got["value"] == "200"
        assert got["law"] == "latent heat"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=1/2 kg; specific latent heat=6 J/kg at what is its "
            "latent heat")
        assert got["ok"]
        assert got["answer"] == "3 J"
        assert got["value"] == "3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared(
            "mass=2 kg at what is its latent heat")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; specific latent heat=100 J/kg at what is its "
            "latent heat")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=2 g; specific latent heat=100 J/kg at what is its "
            "latent heat")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_specific = dp.plan_declared(
            "mass=2 kg; specific latent heat=100 J/g at what is its "
            "latent heat")
        assert not unit_specific["ok"]
        assert unit_specific["precondition"] == "unit"
        assert unit_specific["witness"] == "J/g"
        unknowns = dp.plan_declared(
            "mass=? kg; specific latent heat=100 J/kg at what is its "
            "latent heat")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_mass_or_specific_latent_heat_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=2 kg; specific latent heat=100 J/kg at what is its "
            "latent heat")
        more_mass = dp.plan_declared(
            "mass=3 kg; specific latent heat=100 J/kg at what is its "
            "latent heat")
        more_specific = dp.plan_declared(
            "mass=2 kg; specific latent heat=150 J/kg at what is its "
            "latent heat")
        assert first["answer"] == "200 J"
        assert more_mass["answer"] == "300 J"
        assert more_specific["answer"] == "300 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=2 kg; specific latent heat=100 J/kg at what is its "
            "latent heat using the law latent heat = mass x specific "
            "latent heat")
        assert got["ok"] and got["law"] == "latent heat"


class TestTheTemperatureChangeLaw:
    def test_a_declared_temperature_change_answers_exactly(self):
        got = dp.plan_declared(
            "heat=300 J; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        assert got["ok"]
        assert got["answer"] == "15 K"
        assert got["value"] == "15"
        assert got["law"] == "temperature change"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "heat=1 J; mass=2 kg; specific heat=3 J/kg/K at what is its "
            "temperature change")
        assert got["ok"]
        assert got["answer"] == "1/6 K"
        assert got["value"] == "1/6"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("heat=300 J at what is its temperature change")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "heat=hole J; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        assert not data["ok"] and data["precondition"] == "data"
        unit_heat = dp.plan_declared(
            "heat=300 kJ; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        assert not unit_heat["ok"]
        assert unit_heat["precondition"] == "unit"
        assert unit_heat["witness"] == "kJ"
        unit_mass = dp.plan_declared(
            "heat=300 J; mass=2 g; specific heat=10 J/kg/K at what is its "
            "temperature change")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_specific = dp.plan_declared(
            "heat=300 J; mass=2 kg; specific heat=10 J/g/K at what is its "
            "temperature change")
        assert not unit_specific["ok"]
        assert unit_specific["precondition"] == "unit"
        assert unit_specific["witness"] == "J/g/K"
        unknowns = dp.plan_declared(
            "heat=? J; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_heat_capacity_is_refused_not_divided(self):
        got = dp.plan_declared(
            "heat=300 J; mass=0 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_heat_mass_or_specific_heat_moves_the_answer(self):
        first = dp.plan_declared(
            "heat=300 J; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        more_heat = dp.plan_declared(
            "heat=600 J; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        more_mass = dp.plan_declared(
            "heat=300 J; mass=3 kg; specific heat=10 J/kg/K at what is its "
            "temperature change")
        more_specific = dp.plan_declared(
            "heat=300 J; mass=2 kg; specific heat=15 J/kg/K at what is its "
            "temperature change")
        assert first["answer"] == "15 K"
        assert more_heat["answer"] == "30 K"
        assert more_mass["answer"] == "10 K"
        assert more_specific["answer"] == "10 K"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "heat=300 J; mass=2 kg; specific heat=10 J/kg/K at what is its "
            "temperature change using the law temperature change = heat / "
            "(mass x specific heat)")
        assert got["ok"] and got["law"] == "temperature change"


class TestTheHeatCapacityLaw:
    def test_a_declared_heat_capacity_answers_exactly(self):
        got = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K at what is its heat capacity")
        assert got["ok"]
        assert got["answer"] == "20 J/K"
        assert got["value"] == "20"
        assert got["law"] == "heat capacity"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=1/2 kg; specific heat=3 J/kg/K at what is its heat capacity")
        assert got["ok"]
        assert got["answer"] == "1.5 J/K"
        assert got["value"] == "1.5"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared(
            "mass=2 kg at what is its heat capacity")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; specific heat=10 J/kg/K at what is its heat "
            "capacity")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=2 g; specific heat=10 J/kg/K at what is its heat capacity")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_specific = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg at what is its heat capacity")
        assert not unit_specific["ok"]
        assert unit_specific["precondition"] == "unit"
        assert unit_specific["witness"] == "J/kg"
        unknowns = dp.plan_declared(
            "mass=? kg; specific heat=10 J/kg/K at what is its heat capacity")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_mass_or_specific_heat_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K at what is its heat capacity")
        more_mass = dp.plan_declared(
            "mass=3 kg; specific heat=10 J/kg/K at what is its heat capacity")
        more_specific = dp.plan_declared(
            "mass=2 kg; specific heat=15 J/kg/K at what is its heat capacity")
        assert first["answer"] == "20 J/K"
        assert more_mass["answer"] == "30 J/K"
        assert more_specific["answer"] == "30 J/K"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=2 kg; specific heat=10 J/kg/K at what is its heat capacity "
            "using the law heat capacity = mass x specific heat")
        assert got["ok"] and got["law"] == "heat capacity"


class TestTheSpecificHeatLaw:
    def test_a_declared_specific_heat_answers_exactly(self):
        got = dp.plan_declared(
            "heat=300 J; mass=2 kg; temperature change=5 K at what is its "
            "specific heat")
        assert got["ok"]
        assert got["answer"] == "30 J/kg/K"
        assert got["value"] == "30"
        assert got["law"] == "specific heat"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "heat=1 J; mass=2 kg; temperature change=3 K at what is its "
            "specific heat")
        assert got["ok"]
        assert got["answer"] == "1/6 J/kg/K"
        assert got["value"] == "1/6"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared("heat=300 J at what is its specific heat")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "heat=hole J; mass=2 kg; temperature change=5 K at what is its "
            "specific heat")
        assert not data["ok"] and data["precondition"] == "data"
        unit_heat = dp.plan_declared(
            "heat=300 kJ; mass=2 kg; temperature change=5 K at what is its "
            "specific heat")
        assert not unit_heat["ok"]
        assert unit_heat["precondition"] == "unit"
        assert unit_heat["witness"] == "kJ"
        unit_mass = dp.plan_declared(
            "heat=300 J; mass=2 g; temperature change=5 K at what is its "
            "specific heat")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_change = dp.plan_declared(
            "heat=300 J; mass=2 kg; temperature change=5 C at what is its "
            "specific heat")
        assert not unit_change["ok"]
        assert unit_change["precondition"] == "unit"
        assert unit_change["witness"] == "C"
        unknowns = dp.plan_declared(
            "heat=? J; mass=2 kg; temperature change=5 K at what is its "
            "specific heat")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_mass_times_change_is_refused_not_divided(self):
        got = dp.plan_declared(
            "heat=300 J; mass=0 kg; temperature change=5 K at what is its "
            "specific heat")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_changed_heat_mass_or_temperature_moves_the_answer(self):
        first = dp.plan_declared(
            "heat=300 J; mass=2 kg; temperature change=5 K at what is its "
            "specific heat")
        more_heat = dp.plan_declared(
            "heat=600 J; mass=2 kg; temperature change=5 K at what is its "
            "specific heat")
        more_mass = dp.plan_declared(
            "heat=300 J; mass=3 kg; temperature change=5 K at what is its "
            "specific heat")
        more_change = dp.plan_declared(
            "heat=300 J; mass=2 kg; temperature change=6 K at what is its "
            "specific heat")
        assert first["answer"] == "30 J/kg/K"
        assert more_heat["answer"] == "60 J/kg/K"
        assert more_mass["answer"] == "20 J/kg/K"
        assert more_change["answer"] == "25 J/kg/K"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "heat=300 J; mass=2 kg; temperature change=5 K at what is its "
            "specific heat using the law specific heat = heat / (mass x "
            "temperature change)")
        assert got["ok"] and got["law"] == "specific heat"


class TestTheAnalogyPilot:
    def test_the_worked_task_is_read_for_its_operation_and_units(self):
        got = da.read_operation()
        assert got["ok"]
        assert got["source"] == "S1"
        assert got["operation"] == "divide distance by time"
        assert got["inputs"] == ["distance", "time"]
        assert got["units"] == ["m", "s"]
        assert got["output_unit"] == "m/s"

    def test_a_new_question_uses_the_worked_operation_and_units(self):
        got = da.plan_analogy(
            "distance=240 m; time=30 s at what is its quickness")
        assert got["ok"]
        assert got["answer"] == "8 m/s"
        assert got["value"] == "8"
        assert got["operation"] == "divide distance by time"
        assert got["source"] == "S1"

    def test_the_new_answer_follows_the_new_numbers_exactly(self):
        first = da.plan_analogy(
            "distance=100 m; time=3 s at what is its quickness")
        second = da.plan_analogy(
            "distance=100 m; time=4 s at what is its quickness")
        assert first["ok"] and first["answer"] == "100/3 m/s"
        assert second["ok"] and second["answer"] == "25 m/s"

    def test_a_known_law_question_is_sent_to_the_planner_and_refused_here(self):
        got = da.plan_analogy("distance=150 m; time=25 s at what is its speed")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "already holds" in got["text"]

    def test_premise_names_that_do_not_match_are_refused(self):
        got = da.plan_analogy(
            "distance=240 m; duration=30 s at what is its quickness")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "do not match" in got["text"]
        assert "time" in got["text"] and "duration" in got["text"]

    def test_a_different_unit_is_refused_with_its_witness(self):
        got = da.plan_analogy(
            "distance=240 km; time=30 s at what is its quickness")
        assert not got["ok"]
        assert got["precondition"] == "unit"
        assert got["witness"] == "km"

    def test_a_hole_and_an_unknown_are_refused_at_their_own_precondition(self):
        hole = da.plan_analogy(
            "distance=hole m; time=30 s at what is its quickness")
        assert not hole["ok"] and hole["precondition"] == "data"
        unknown = da.plan_analogy(
            "distance=240 m; time=? s at what is its quickness")
        assert not unknown["ok"] and unknown["precondition"] == "unknowns"

    def test_a_zero_divisor_is_refused_not_divided(self):
        got = da.plan_analogy(
            "distance=240 m; time=0 s at what is its quickness")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "zero" in got["text"]

    def test_a_bad_declaration_and_a_missing_worked_task_are_refused(self):
        bad = da.plan_analogy("distance 240 m at what is its quickness")
        assert not bad["ok"] and bad["precondition"] == "declaration"
        missing = da.plan_analogy(
            "distance=240 m; time=30 s at what is its quickness", "ZZ")
        assert not missing["ok"] and missing["precondition"] == "law"
        assert "no worked task named" in missing["text"]

    def test_another_worked_task_is_read_for_its_own_operation_and_units(self):
        worked = da.read_operation("S2")
        assert worked["ok"]
        assert worked["operation"] == "divide mass by volume"
        assert worked["units"] == ["g", "cm^3"]
        assert worked["output_unit"] == "g/cm^3"
        got = da.plan_analogy(
            "mass=2400 g; volume=300 cm^3 at what is its heaviness", "S2")
        assert got["ok"]
        assert got["answer"] == "8 g/cm^3"
        assert got["source"] == "S2"

    def test_a_worked_task_that_is_not_one_operation_is_refused(self):
        #  No single binary operation over 1 and 16 gives 8/9, so the pilot
        #  refuses rather than guess.
        worked = dt.Task(
            "F1", "solvable", "A worked task with 1 g/mol and 16 g/mol.",
            (("a", "1", "g/mol", "declared"),
             ("b", "16", "g/mol", "declared")),
            ("mass fraction of O",), "8/9 g/mol")
        got = da.infer_operation(worked)
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "not clear" in got["text"]

    def test_a_worked_answer_without_a_unit_is_refused(self):
        #  A unitless worked answer 8/9 gives no output unit to read.
        worked = dt.Task(
            "U1", "solvable", "A worked task with 1 g/mol and 16 g/mol.",
            (("a", "1", "g/mol", "declared"),
             ("b", "16", "g/mol", "declared")),
            ("mass fraction of O",), "8/9")
        got = da.infer_operation(worked)
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "no readable answer with a unit" in got["text"]

    def test_a_worked_task_with_three_premises_is_refused(self):
        #  S6 has a formula premise as well as the two masses.
        got = da.read_operation("S6")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "3 premises" in got["text"]

    def test_a_read_operation_other_than_division_is_recognised(self):
        worked = dt.Task(
            "M1", "solvable", "A worked task with 6 m and 7 m. What is its x?",
            (("a", "6", "m", "declared"), ("b", "7", "m", "declared")),
            ("multiply a by b",), "42 m")
        got = da.infer_operation(worked)
        assert got["ok"]
        assert got["operation"] == "multiply a by b"
        assert got["kind"] == "multiply"
        assert got["output_unit"] == "m"

    def test_premise_order_does_not_change_the_answer(self):
        got = da.plan_analogy(
            "time=30 s; distance=240 m at what is its quickness")
        assert got["ok"]
        assert got["answer"] == "8 m/s"

    def test_an_extra_or_repeated_premise_is_refused(self):
        extra = da.plan_analogy(
            "distance=240 m; time=30 s; mass=2 kg at what is its quickness")
        assert not extra["ok"]
        assert extra["precondition"] == "law"
        assert "extra mass" in extra["text"]
        repeated = da.plan_analogy(
            "distance=240 m; distance=10 m; time=30 s at what is its quickness")
        assert not repeated["ok"]
        assert repeated["precondition"] == "law"
        assert "repeats" in repeated["text"]

    def test_an_unclear_worked_operation_is_refused_not_guessed(self):
        #  With 0 and 0, add, subtract and multiply all give 0: no one
        #  operation is clear, so the pilot refuses.
        worked = dt.Task(
            "X0", "solvable", "A worked task with 0 m and 0 m. What is its x?",
            (("a", "0", "m", "declared"), ("b", "0", "m", "declared")),
            ("add a and b",), "0 m")
        got = da.infer_operation(worked)
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "not clear" in got["text"]


class TestTheAnalogyOnTheGLChatSurfaces:
    """The pilot reached through the GLM's own surfaces, not only the tool.

    The pilot is wired into the toolbox, and the GLM's question surfaces go
    through the router and then the phrased toolbox.  These tests ask one
    declared question -- ``work out distance=240 m; time=30 s at what is its
    quickness by analogy`` -- at each question surface of ``src/GLM.py``,
    including the interactive REPL, and record what the plain planner and
    grammar flags still refuse for the same words.
    """

    QUESTION = ("work out distance=240 m; time=30 s at what is its quickness "
                "by analogy")

    def _run(self, *args, source=None):
        import GLM as cli
        out = io.StringIO()
        code = cli.main(list(args), out=out, source=source)
        return code, out.getvalue()

    def test_the_batch_surface_answers_by_analogy(self):
        code, text = self._run("-q", self.QUESTION, "-c", "1")
        assert code == 0
        assert "SURFACE toolbox (phrased, after the planner refused)" in text
        assert "ANSWER  analogy:" in text
        assert "Answer 8 m/s, by analogy with worked task S1" in text
        assert "divide distance by time" in text

    def test_the_connected_ask_surface_answers_by_analogy(self):
        code, text = self._run("-a", self.QUESTION)
        assert code == 0
        assert "SURFACE planner" in text
        assert "SURFACE toolbox (phrased, after the planner refused)" in text
        assert "Answer 8 m/s, by analogy with worked task S1" in text

    def test_the_conversation_surface_answers_by_analogy(self):
        code, text = self._run("--converse", self.QUESTION)
        assert code == 0
        assert "TURN    0" in text
        assert "ANSWER  analogy:" in text
        assert "Answer 8 m/s, by analogy with worked task S1" in text

    def test_the_result_model_names_the_tool_surface(self):
        code, text = self._run("-q", self.QUESTION, "--result")
        assert code == 0
        row = json.loads(text)[0]
        assert row["status"] == "answered"
        assert row["surface"] == "toolbox"
        assert "tool" in row["evidence"]
        assert "Answer 8 m/s, by analogy with worked task S1" in row["answer"]

    def test_the_batch_surface_keeps_the_named_refusals(self):
        unit = ("work out distance=240 km; time=30 s at what is its "
                "quickness by analogy")
        code, text = self._run("-q", unit, "-c", "1")
        assert code == 0
        assert "Refused at the unit precondition" in text
        assert "distance is in km where m is required by worked task S1" in text
        law = ("work out distance=240 m; time=30 s at what is its speed "
               "by analogy")
        code, text = self._run("-q", law, "-c", "1")
        assert code == 0
        assert "Refused at the law precondition" in text
        assert "already holds" in text

    def test_the_plain_declared_planner_refuses_a_new_word(self):
        #  Without "by analogy" the same declaration goes to the declared
        #  planner, which refuses at the law precondition: it holds no
        #  operation for the new word "quickness".
        plain = "derive distance=240 m; time=30 s at what is its quickness"
        code, text = self._run("-q", plain, "-c", "1")
        assert code == 0
        assert "SURFACE toolbox (phrased, after the planner refused)" in text
        assert "Refused at the law precondition" in text
        assert "the question names no operation this planner holds" in text
        unit = "derive distance=240 km; time=30 s at what is its quickness"
        code, text = self._run("-q", unit, "-c", "1")
        assert code == 0
        assert "Refused at the law precondition" in text

    def test_the_plan_and_grammar_flags_refuse_the_sentence(self):
        for flag in ("--plan", "--grammar"):
            code, text = self._run(flag, "-q", self.QUESTION)
            assert code == 1
            assert "malformed: parse_query" in text
            assert "holds 2 top-level '=' signs" in text
            assert "a chained equality is not a single relation" in text

    def test_the_interactive_surface_answers_by_analogy(self):
        #  The interactive surface now uses the same router as ``-q``, so the
        #  pilot answers in the REPL.
        source = io.StringIO(self.QUESTION + "\n:quit\n")
        code, text = self._run("--interactive", "--no-banner", "-c", "1",
                               source=source)
        assert code == 0
        assert "SURFACE toolbox (phrased, after the planner refused)" in text
        assert "ANSWER  analogy:" in text
        assert "Answer 8 m/s, by analogy with worked task S1" in text
        assert "[0] ok  routed" in text
        assert "UNSOLVED" not in text


class TestTheMarks:
    def test_the_report_holds_all_three(self):
        report = dp.planner_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 3

    def test_no_float_on_the_path(self):
        from glm_universal.reasoning import exactness
        import pathlib
        sites = exactness.module_float_sites(pathlib.Path(dp.__file__))
        assert not sites

    def test_the_answer_key_is_untouched(self):
        #  The planner reads the tasks; it does not define its own key.
        assert dt.check() == ()
        assert len(dt.TASKS) == len(dt.KINDS) * dt.PER_KIND


class _FakeSolution:
    def __init__(self, ok: bool, answer: str) -> None:
        self.ok, self.answer = ok, answer


class TestTheControlWithoutThePlanner:
    """I3's control: the thirty questions asked with no planner on the path."""

    def test_it_asks_all_thirty_and_counts_what_came_back(self):
        from unittest import mock
        asked = []

        def fake(session, text):
            asked.append(text)
            if text == "How many metres are in 2.5 km?":
                return _FakeSolution(True, "2500 m")
            if text == "A train covers 150 m in 25 s. What is its speed?":
                return _FakeSolution(True, "150 / 25 = 6 km/h")
            return _FakeSolution(False, "refused: it names no carrier")

        with mock.patch("glm_universal.runtime.router.ask_routed", fake):
            report = dp.control_report()
        assert report["of"] == 30
        assert asked == [task.question for task in dt.TASKS]
        assert report["answered_ids"] == ["S1", "S3"]
        assert report["solvable_exact"] == 1
        assert report["controls_answered"] == 0
        assert report["refused"] == 28

    def test_a_unit_spelled_out_is_not_the_keys_text(self):
        #  The tight reading: "2500 m" sits inside "2500 metres" as a
        #  substring, and inside "12500 m" as a substring, and neither is the
        #  key's own text.
        assert dp._shows_key("the answer is 2500 m", "2500 m")
        assert not dp._shows_key("2.5 kilometres = 2500 metres", "2500 m")
        assert not dp._shows_key("that is 12500 m", "2500 m")
        assert not dp._shows_key("16 m across", "6 m")
        #  A decimal point or a minus continues the number: neither is the key.
        assert not dp._shows_key("that is 2.2500 m", "2500 m")
        assert not dp._shows_key("it moved -2500 m", "2500 m")

    def test_the_control_s_answer_in_words_does_not_count_as_exact(self):
        from unittest import mock

        def fake(session, text):
            if text == "How many metres are in 2.5 km?":
                return _FakeSolution(True, "2.5 kilometres = 2500 metres")
            return _FakeSolution(False, "refused: names no carrier")

        with mock.patch("glm_universal.runtime.router.ask_routed", fake):
            report = dp.control_report()
        assert report["answered_ids"] == ["S3"]
        assert report["exact"] == 0
        assert report["solvable_exact"] == 0


class TestTheEfficiencyCeilingLaw:
    def test_a_declared_efficiency_ceiling_answers_exactly(self):
        got = dp.plan_declared(
            "cold temperature=300 K; hot temperature=500 K at what is its "
            "efficiency ceiling")
        assert got["ok"]
        assert got["answer"] == "0.4"
        assert got["value"] == "0.4"
        assert got["law"] == "efficiency ceiling"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "cold temperature=100 K; hot temperature=300 K at what is its "
            "efficiency ceiling")
        assert got["ok"]
        assert got["answer"] == "2/3"
        assert got["value"] == "2/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared(
            "cold temperature=300 K at what is its efficiency ceiling")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "cold temperature=hole K; hot temperature=500 K at what is its "
            "efficiency ceiling")
        assert not data["ok"] and data["precondition"] == "data"
        unit_cold = dp.plan_declared(
            "cold temperature=300 C; hot temperature=500 K at what is its "
            "efficiency ceiling")
        assert not unit_cold["ok"]
        assert unit_cold["precondition"] == "unit"
        assert unit_cold["witness"] == "C"
        unit_hot = dp.plan_declared(
            "cold temperature=300 K; hot temperature=500 C at what is its "
            "efficiency ceiling")
        assert not unit_hot["ok"]
        assert unit_hot["precondition"] == "unit"
        assert unit_hot["witness"] == "C"
        unknowns = dp.plan_declared(
            "cold temperature=? K; hot temperature=500 K at what is its "
            "efficiency ceiling")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_zero_or_negative_hot_temperature_is_refused(self):
        zero = dp.plan_declared(
            "cold temperature=0 K; hot temperature=0 K at what is its "
            "efficiency ceiling")
        assert not zero["ok"]
        assert zero["precondition"] == "data"
        assert "zero" in zero["text"]
        negative = dp.plan_declared(
            "cold temperature=-10 K; hot temperature=-5 K at what is its "
            "efficiency ceiling")
        assert not negative["ok"]
        assert negative["precondition"] == "data"

    def test_a_cold_temperature_not_below_hot_is_refused(self):
        equal = dp.plan_declared(
            "cold temperature=500 K; hot temperature=500 K at what is its "
            "efficiency ceiling")
        assert not equal["ok"]
        assert equal["precondition"] == "data"
        assert "not below" in equal["text"]
        hotter = dp.plan_declared(
            "cold temperature=600 K; hot temperature=500 K at what is its "
            "efficiency ceiling")
        assert not hotter["ok"]
        assert hotter["precondition"] == "data"

    def test_a_changed_hot_temperature_moves_the_answer(self):
        first = dp.plan_declared(
            "cold temperature=300 K; hot temperature=600 K at what is its "
            "efficiency ceiling")
        second = dp.plan_declared(
            "cold temperature=300 K; hot temperature=400 K at what is its "
            "efficiency ceiling")
        assert first["answer"] == "0.5"
        assert second["answer"] == "0.25"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "cold temperature=300 K; hot temperature=500 K at what is its "
            "efficiency ceiling using the law efficiency ceiling = 1 - cold "
            "temperature / hot temperature")
        assert got["ok"] and got["law"] == "efficiency ceiling"


class TestThePotentialEnergyLaw:
    def test_a_declared_potential_energy_answers_exactly(self):
        got = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=3 m at what is its potential "
            "energy")
        assert got["ok"]
        assert got["answer"] == "60 J"
        assert got["value"] == "60"
        assert got["law"] == "potential energy"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "mass=1/2 kg; gravity=10 m/s^2; height=1/3 m at what is its "
            "potential energy")
        assert got["ok"]
        assert got["answer"] == "5/3 J"
        assert got["value"] == "5/3"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2 at what is its potential energy")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "mass=hole kg; gravity=10 m/s^2; height=3 m at what is its "
            "potential energy")
        assert not data["ok"] and data["precondition"] == "data"
        unit_mass = dp.plan_declared(
            "mass=2 g; gravity=10 m/s^2; height=3 m at what is its potential "
            "energy")
        assert not unit_mass["ok"]
        assert unit_mass["precondition"] == "unit"
        assert unit_mass["witness"] == "g"
        unit_gravity = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s; height=3 m at what is its potential "
            "energy")
        assert not unit_gravity["ok"]
        assert unit_gravity["precondition"] == "unit"
        assert unit_gravity["witness"] == "m/s"
        unit_height = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=3 cm at what is its potential "
            "energy")
        assert not unit_height["ok"]
        assert unit_height["precondition"] == "unit"
        assert unit_height["witness"] == "cm"
        unknowns = dp.plan_declared(
            "mass=? kg; gravity=10 m/s^2; height=3 m at what is its potential "
            "energy")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_height_or_gravity_moves_the_answer(self):
        first = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=3 m at what is its potential "
            "energy")
        more_height = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=5 m at what is its potential "
            "energy")
        more_gravity = dp.plan_declared(
            "mass=2 kg; gravity=12 m/s^2; height=3 m at what is its potential "
            "energy")
        assert first["answer"] == "60 J"
        assert more_height["answer"] == "100 J"
        assert more_gravity["answer"] == "72 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=3 m at what is its potential "
            "energy using the law potential energy = mass x gravity x height")
        assert got["ok"] and got["law"] == "potential energy"


class TestTheElasticEnergyLaw:
    def test_a_declared_elastic_energy_answers_exactly(self):
        got = dp.plan_declared(
            "spring constant=200 N/m; extension=1/2 m at what is its elastic "
            "energy")
        assert got["ok"]
        assert got["answer"] == "25 J"
        assert got["value"] == "25"
        assert got["law"] == "elastic energy"

    def test_a_fraction_value_is_kept_exact(self):
        got = dp.plan_declared(
            "spring constant=3 N/m; extension=1/3 m at what is its elastic "
            "energy")
        assert got["ok"]
        assert got["answer"] == "1/6 J"
        assert got["value"] == "1/6"

    def test_the_four_preconditions_are_checked_in_order(self):
        law = dp.plan_declared(
            "spring constant=200 N/m at what is its elastic energy")
        assert not law["ok"] and law["precondition"] == "law"
        data = dp.plan_declared(
            "spring constant=200 N/m; extension=hole m at what is its "
            "elastic energy")
        assert not data["ok"] and data["precondition"] == "data"
        unit_constant = dp.plan_declared(
            "spring constant=200 N; extension=1/2 m at what is its elastic "
            "energy")
        assert not unit_constant["ok"]
        assert unit_constant["precondition"] == "unit"
        assert unit_constant["witness"] == "N"
        unit_extension = dp.plan_declared(
            "spring constant=200 N/m; extension=1/2 cm at what is its elastic "
            "energy")
        assert not unit_extension["ok"]
        assert unit_extension["precondition"] == "unit"
        assert unit_extension["witness"] == "cm"
        unknowns = dp.plan_declared(
            "spring constant=200 N/m; extension=? m at what is its elastic "
            "energy")
        assert not unknowns["ok"]
        assert unknowns["precondition"] == "unknowns"

    def test_a_changed_extension_moves_the_answer(self):
        first = dp.plan_declared(
            "spring constant=200 N/m; extension=1/2 m at what is its elastic "
            "energy")
        second = dp.plan_declared(
            "spring constant=200 N/m; extension=1/4 m at what is its elastic "
            "energy")
        assert first["answer"] == "25 J"
        assert second["answer"] == "6.25 J"

    def test_the_named_law_is_read(self):
        got = dp.plan_declared(
            "spring constant=200 N/m; extension=1/2 m at what is its elastic "
            "energy using the law elastic energy = 1/2 spring constant x "
            "extension^2")
        assert got["ok"] and got["law"] == "elastic energy"

    def test_a_repeated_premise_with_a_conflicting_value_is_refused_at_data(self):
        got = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=3 m; mass=4 kg at what is "
            "its potential energy")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert got["witness"] == "mass"
        assert dp._names(got["witness"],
                         "the mass is repeated with a conflicting value")

    def test_a_repeated_premise_with_the_same_value_is_not_a_conflict(self):
        got = dp.plan_declared(
            "mass=2 kg; gravity=10 m/s^2; height=3 m; mass=2 kg at what is "
            "its potential energy")
        assert got["ok"] and got["answer"] == "60 J"
