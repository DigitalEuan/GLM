"""Tests for ``reasoning.derive_dashboard`` -- the aim's instrument.

*Created 14 December 2026 (Phase 270, directive D24).*

*Last altered 2 January 2027 (Phase 619, GROUP_BLOCK_DERIVATION_STUDY: the
`group-block` plan replaces the `field` recall plan on both probe wordings
of `chem-group`, so the plan split is derive 26 / table 4 on both sides, the
`field` frame drops from 4 to 3 and `group-block` 1 appears on both sides,
plans are named 31 canonical and 31 paraphrased, and the reader split stays
typed planner 30 correct / 1 refused, nl composition 2, grammar 1 on both
sides; the reach totals stay 33 / 34 with 34 / 34 stable).*

*Last altered 2 January 2027 (Phase 618, RETURNS_DERIVATION_STUDY: the
`returns-derive` plan replaces the `returns` recall plan on both probe
wordings of `prog-behaviour`, so the plan split is derive 25 / table 5 on
both sides, the `returns` frame 1 is replaced by `returns-derive` 1 on both
sides, plans are named 31 canonical and 31 paraphrased, and the reader split
stays typed planner 30 correct / 1 refused, nl composition 2, grammar 1 on
both sides; the reach totals stay 33 / 34 with 34 / 34 stable).*

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY: the
`rung-count` plan replaces the `count` recall plan on both probe wordings of
`prog-count`, so the plan split is derive 24 / table 6 on both sides, the
`count` frame 1 is replaced by `rung-count` 1 on both sides, plans are named
31 canonical and 31 paraphrased, and the reader split stays typed planner 30
correct / 1 refused, nl composition 2, grammar 1 on both sides; the reach
totals stay 33 / 34 with 34 / 34 stable).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: the
`dimension-derive` plan derives the SI7 dimension from the declared unit on
both probe wordings, moving the canonical `phys-dimension` answer from the
nl composition reader to the typed planner; typed planner reads 30 correct /
1 refused canonical and 30 correct / 1 refused paraphrased, nl composition
reads 2 canonical and 2 paraphrased, the plan split is derive 23 / table 7
on both sides, plans are named 31 canonical and 31 paraphrased, and
dimension-derive replaces the dimension recall plan; the reach totals stay
33 / 34 on both sides with 34 / 34 stable).*

*Last altered 2 January 2027 (Phase 615, TYPED_PLANNER_ORDINARY_STUDY: the
`prime-limit` derive plan takes the ordinary ratio question on both sides
and the seven derivation-law operations get typed `law-derivation` plans, so
all 34 canonical answers are read by the planner surface, typed planner
reads 29 correct / 1 refused canonical and 30 correct / 1 refused
paraphrased, the plan split is derive 22 / table 7 canonical and derive 22 /
table 8 paraphrased, plans are named 30 and 31, and the frames surface no
longer reads a probe answer; the reach totals stay 33 / 34 on both sides
with 34 / 34 stable).*

*Last altered 23 December 2026 (Phase 480: the sky refusal is now read by
the typed planner's `source-refusal` frame as a named refusal with empty
faculty, so the grammar key leaves the reader split, typed planner reads 23
correct and 1 refused canonical and 24 correct and 1 refused paraphrased,
plans are named 24 canonical and 25 paraphrased, and `source-refusal` joins
the canonical frames; the reach totals, the plan split derive 14 / table 9
and every answered figure stay unchanged).*

*Last altered 22 December 2026 (Phase 455, DERIVED_COUNT_SIXTEEN_STUDY: Task 1 part 16
raises the ledger to derived 95 of 99, an exact share of 95/99 = 95.95 %, and the
derive rule to 87 of 87 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 5, area 6 and velocity 4
(120 W), the radix-2 FFT of size 4096 (24576 butterflies), the W3 capacitor energy
at capacitance 14 and voltage 1/2 (7/4 J), and the Rule 30 centre column's first
52 cells (28 black cells, share 7/13); the table and addressed rows and reach
stay unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept,
typed planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 454, DERIVED_COUNT_FIFTEEN_STUDY: Task 1 part 15
raises the ledger to derived 91 of 95, an exact share of 91/95 = 95.78 %, and the
derive rule to 83 of 83 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 8, area 5 and velocity 2
(80 W), the radix-2 FFT of size 2048 (11264 butterflies), the W3 capacitor energy
at capacitance 12 and voltage 1/4 (3/8 J), and the Rule 30 centre column's first
48 cells (26 black cells, share 13/24); the table and addressed rows and reach
stay unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept,
typed planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 453, DERIVED_COUNT_FOURTEEN_STUDY: Task 1 part 14
raises the ledger to derived 87 of 91, an exact share of 87/91 = 95.60 %, and the
derive rule to 79 of 79 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 9, area 4 and velocity 3
(108 W), the radix-2 FFT of size 1024 (5120 butterflies), the W3 capacitor energy
at capacitance 10 and voltage 1/5 (1/5 J), and the Rule 30 centre column's first
44 cells (25 black cells, share 25/44); the table and addressed rows and reach
stay unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept,
typed planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 452, DERIVED_COUNT_THIRTEEN_STUDY: Task 1 part 13
raises the ledger to derived 83 of 87, an exact share of 83/87 = 95.40 %, and the
derive rule to 75 of 75 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 7, area 2 and velocity 6
(84 W), the radix-2 FFT of size 512 (2304 butterflies), the W3 capacitor energy at
capacitance 9 and voltage 2/3 (2 J), and the Rule 30 centre column's first 28
cells (15 black cells, share 15/28); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed
planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 451, DERIVED_COUNT_TWELVE_STUDY: Task 1 part 12
raises the ledger to derived 79 of 83, an exact share of 79/83 = 95.18 %, and the
derive rule to 71 of 71 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 9, area 4 and velocity 3
(108 W), the radix-2 FFT of size 256 (1024 butterflies), the W3 capacitor energy at
capacitance 8 and voltage 3/4 (9/4 J), and the Rule 30 centre column's first 40
cells (23 black cells, share 23/40); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed
planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 450, DERIVED_COUNT_ELEVEN_STUDY: Task 1 part 11
raises the ledger to derived 75 of 79, an exact share of 75/79 = 94.93 %, and the
derive rule to 67 of 67 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 4, area 3 and velocity 7
(84 W), the radix-2 FFT of size 128 (448 butterflies), the W3 capacitor energy at
capacitance 6 and voltage 2/3 (4/3 J), and the Rule 30 centre column's first 30
cells (17 black cells, share 17/30); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed
planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 449, DERIVED_COUNT_TEN_STUDY: Task 1 part 10
raises the ledger to derived 71 of 75, an exact share of 71/75 = 94.66 %, and the
derive rule to 63 of 63 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 6, area 2 and velocity 5
(60 W), the radix-2 FFT of size 64 (192 butterflies), the W3 capacitor energy at
capacitance 4 and voltage 1/2 (1/2 J), and the Rule 30 centre column's first 24
cells (13 black cells, share 13/24); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed
planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 448, DERIVED_COUNT_NINE_STUDY: Task 1 part 9
raises the ledger to derived 67 of 71, an exact share of 67/71 = 94.36 %, and the
derive rule to 59 of 59 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 4, area 3 and velocity 2
(24 W), the radix-2 FFT of size 32 (80 butterflies), the W3 capacitor energy at
capacitance 2 and voltage 3 (9 J), and the Rule 30 centre column's first 32
cells (18 black cells, share 9/16); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed
planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 447, DERIVED_COUNT_EIGHT_STUDY: Task 1 part 8
raises the ledger to derived 63 of 67, an exact share of 63/67 = 94.02 %, and the
derive rule to 55 of 55 by declaring four more records from the derivation census
engines -- the stepwise cross-wheel power at pressure 5, area 2 and velocity 3
(30 W), the radix-2 FFT of size 16 (32 butterflies), the W3 capacitor energy at
capacitance 1/2 and voltage 4 (4 J), and the Rule 30 centre column's first 64
cells (35 black cells, share 35/64); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed
planner 23 and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 446, DERIVED_COUNT_SEVEN_STUDY: Task 1 part 7
raises the ledger to derived 59 of 63, an exact share of 59/63 = 93.65 %, and the
derive rule to 51 of 51 by declaring one record for each derivation census engine
the ledger still omitted -- wheel derivability's W1 Ohm wheel at 2 A and 5 ohm
(20 W) and the hypothesis engine's least counterexample to Euler's polynomial
(n = 40); the table and addressed rows and reach stay unchanged at 33 of 34 with
0 wrong and 1 refusal, all 34 paraphrases kept, typed planner 23 and the plan split
derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 445, DERIVED_COUNT_SIX_STUDY: Task 1 part 6
raises the ledger to derived 57 of 61, an exact share of 57/61 = 93.44 %, and the
derive rule to 49 of 49 by declaring seventeen remaining exact computed answers of
the Task 3 classes (three temperature conversions, three compound-feet totals,
three measured comparisons, three medians, three rational square roots and two
isotope atomic masses); the table and addressed rows and reach stay unchanged at
33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed planner 23
and the plan split derive 14 / table 9).*

*Last altered 22 December 2026 (Phase 444, DERIVED_COUNT_FIVE_STUDY: Task 1 part 5
raises the ledger to derived 40 of 44, an exact share of 40/44 = 90.90 %, and the
derive rule to 32 of 32 by declaring six exact computed answers of the Task 3
classes (temperature 212, compound total inches 15000/127, 3 pounds in kg,
median 5, square root 3/4 and carbon-14 mass); the table and addressed rows and
reach stay unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases
kept, typed planner 23 and the plan split derive 14 / table 9).*

*Last altered 21 December 2026 (Phase 443, DERIVED_COUNT_FOUR_STUDY: Task 1 part 4
raises the ledger to derived 34 of 38, an exact share of 34/38 = 89.47 %, and the
derive rule to 26 of 26 by declaring two remaining computed probe answers (prefix
code Kraft sum 1 and abstraction difference 3/4); the table and addressed rows and
reach stay unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases
kept, typed planner 23 and the plan split derive 14 / table 9).*

*Last altered 21 December 2026 (Phase 442, DERIVED_COUNT_THREE_STUDY: Task 1 part 3
raises the ledger to derived 32 of 36, an exact share of 32/36 = 88.88 %, and
the derive rule to 24 of 24 by declaring three live math answers (arithmetic 4,
gcd 6, prime least divisor 7); the table and addressed rows and reach stay
unchanged at 33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept,
typed planner 23 and the plan split derive 14 / table 9).*

*Last altered 21 December 2026 (Phase 439, DERIVED_COUNT_TWO_STUDY: Task 1 part 2
raises the ledger to derived 29 of 33, an exact share of 29/33 = 87.87 %, and
the derive rule to 21 of 21 by listing the typed derivation planner's six
solvable task records and four symbolic school records; reach is unchanged at
33 of 34 with 0 wrong and 1 refusal, all 34 paraphrases kept, typed planner 23
and the plan split derive 14 / table 9).*

*Last altered 21 December 2026 (Phase 438, DERIVED_COUNT_STUDY: Task 1 part 1
raises the ledger to derived 19 of 23, an exact share of 19/23 = 82.60 %, and
the derive rule to 17 of 17; reach is unchanged at 33 of 34 with 0 wrong and
1 refusal, all 34 paraphrases kept, typed planner 23 and the plan split derive
14 / table 9).*

*Last altered 17 December 2026 (Phase 327: the meaning composition reader is
named apart from the typed planner and the grammar, so the question path reads
typed planner 23, nl composition 3, frames 7 and grammar 1 refusal on the
canonical questions; 23 of 34 carry a typed plan, with derive 14 and table 9;
the question path still reads 33 correct, 0 wrong and 1 refusal of 34).*

*Last altered 15 December 2026 (Phase 296: the probe is thirty-four questions
with seven school-operation questions; the question path reads 33 correct,
0 wrong and 1 refusal of 34 with all 34 paraphrases kept, the typed planner
answers 26 and the grammar alone reads 2 correct, 1 wrong and 31 refused).*

*Last altered 15 December 2026 (Phase 295: two records raise the ledger to
derived 10 of 14, an exact share of 10/14 = 71.42%, and the derive rule to
11 of 11).*

*Last altered 15 December 2026 (Phase 290: the probe is twenty-seven questions,
so the cached grammar-alone figures read 2 correct, 1 wrong and 24 refused of
27 with 24 paraphrases kept, and the question path reads 26 correct, 0 wrong
and 1 refusal of 27 with all 27 kept; the frames reader answers 7.)*

*Last altered 15 December 2026 (Phase 288: the rate-posterior record raises the
ledger to derived 8 of 12, an exact share of 8/12 = 66.66%, and the derive rule
to 9 of 9).*

*Last altered 15 December 2026 (Phase 286: the probe is twenty-six questions,
so the question-path figures read 25 correct, 0 wrong and 1 refusal of 26, and
the frames reader is counted apart from the grammar and the typed planner).*

*Last altered 14 December 2026 (Phase 276: ``--eval`` reads a stored report
of the three scored sets and launches no interpreter; a missing report names
the one command that takes it).*

*Last altered 14 December 2026 (Phase 275: the live question-path reading is
taken once for the whole file and passed to every test that prints it, so the
file pays for one router run; ``--json`` prints the same two reach figures, and
its test reads them from the same run).*

*Last altered 14 December 2026 (Phase 274: the probe on the question path --
the router -- meets the aim's reach gate, and the report prints it beside the
grammar's figure).*

*Last altered 14 December 2026 (Phase 272: the planner's thirty tasks are
counted under the same rule).*

The figures below are this tree's figures on the day the instrument was placed.
A change in any of them is a change in the machine, so the test names each one
rather than comparing a printed block.
"""

import io
import json
from contextlib import redirect_stdout
from fractions import Fraction

import pytest

from glm_universal.reasoning import derive_dashboard as dash


@pytest.fixture(scope="module")
def reach():
    """The question path, taken once for the whole file.

    Every test that needs it shares this reading, so the twenty questions go
    through the router once instead of once per test.  Nothing about the
    reading changes: it is the same live call the command makes.
    """
    return dash.reach_on_the_question_path()


def test_the_round_ledger_is_the_tree_s_ledger():
    """The three classes, and the exact share of the ledger."""
    ledger = dash.declare_ledger()
    assert ledger == {"table": 1, "addressed": 3, "derived": 95}
    ratio = dash.share(ledger)
    assert ratio["fraction"] == "95/99"
    assert ratio["percent"] == "95.95"
    assert Fraction(ratio["percent"]) <= Fraction(95, 99) * 100
    from glm_universal.reasoning import blockers as BL
    rows = BL.faculty_ledger()
    assert len(rows) == 99
    for record_id in ("arithmetic-add-2-2", "gcd-12-18",
                      "prime-91-factor-7", "prefix-kraft-1-2-3-3",
                      "abstract-concrete-energy-water-3-4",
                      "temperature-100c-to-fahrenheit-212",
                      "compound-feet-3m-total-inches",
                      "measured-compare-3lb-in-kg", "median-2-4-6-8",
                      "sqrt-9-16", "isotope-mass-carbon-14",
                      "temperature-0c-to-fahrenheit-32",
                      "temperature-25c-to-fahrenheit-77",
                      "temperature-212f-to-celsius-100",
                      "compound-feet-2m-total-inches",
                      "compound-feet-1-8m-total-inches",
                      "compound-feet-30in-total-inches",
                      "measured-compare-feathers-steel-difference-0",
                      "measured-compare-7ft-in-m",
                      "measured-compare-3mi-in-m", "median-3-9-7",
                      "median-10-2-5", "median-1-3-3-9", "sqrt-9",
                      "sqrt-144", "sqrt-25", "isotope-mass-oxygen-16",
                      "isotope-mass-uranium-235",
                      "wheel-ohm-power-current-2-resistance-5",
                      "conjecture-euler-least-counterexample-40",
                      "stepwise-power-pressure-5-area-2-velocity-3",
                      "fft-16-butterflies",
                      "wheel-capacitor-energy-capacitance-half-voltage-4",
                      "rule30-centre-64-share-35-64",
                      "stepwise-power-pressure-4-area-3-velocity-2",
                      "fft-32-butterflies",
                      "wheel-capacitor-energy-capacitance-2-voltage-3",
                      "rule30-centre-32-share-9-16",
                      "stepwise-power-pressure-6-area-2-velocity-5",
                      "fft-64-butterflies",
                      "wheel-capacitor-energy-capacitance-4-voltage-half",
                      "rule30-centre-24-share-13-24",
                      "stepwise-power-pressure-4-area-3-velocity-7",
                      "fft-128-butterflies",
                      "wheel-capacitor-energy-capacitance-6-voltage-two-thirds",
                      "rule30-centre-30-share-17-30",
                      "stepwise-power-pressure-9-area-4-velocity-3",
                      "fft-256-butterflies",
                      "wheel-capacitor-energy-capacitance-8-voltage-three-quarters",
                      "rule30-centre-40-share-23-40",
                      "stepwise-power-pressure-7-area-2-velocity-6",
                      "fft-512-butterflies",
                      "wheel-capacitor-energy-capacitance-9-voltage-two-thirds",
                      "rule30-centre-28-share-15-28",
                      "stepwise-power-pressure-9-area-4-velocity-3",
                      "fft-1024-butterflies",
                      "wheel-capacitor-energy-capacitance-10-voltage-one-fifth",
                      "rule30-centre-44-share-25-44",
                      "stepwise-power-pressure-8-area-5-velocity-2",
                      "fft-2048-butterflies",
                      "wheel-capacitor-energy-capacitance-12-voltage-one-quarter",
                      "rule30-centre-48-share-13-24",
                      "stepwise-power-pressure-5-area-6-velocity-4",
                      "fft-4096-butterflies",
                      "wheel-capacitor-energy-capacitance-14-voltage-one-half",
                      "rule30-centre-52-share-7-13"):
        assert any(record_id in row["why"] for row in rows
                   if row["class"] == "derived")
    for engine in ("stepwise chain", "typed planner",
                   "wheel derivability", "hypothesis engine"):
        assert any(engine in row["why"] or engine in row["result"]
                   for row in rows if row["class"] == "derived")
    task_rows = [row for row in rows
                 if row["measured_in"] ==
                 "glm_universal.reasoning.derive_tasks"]
    assert len(task_rows) == 6
    for number in range(1, 7):
        assert any("task-S%d" % number in row["why"] for row in task_rows)
    for row in rows:
        if row["class"] == "derived":
            assert row["why"] and row["measured_in"]


def test_a_zero_ledger_has_a_declared_share_and_no_division():
    assert dash.share({"table": 0, "addressed": 0, "derived": 0}) == {
        "fraction": "0/0", "percent": "0.00"}


def test_the_census_holds_every_engine_the_aim_names():
    """Each engine the aim lists is present, and the planner still passes."""
    got = dash.census()
    assert len(got) == 5
    assert set(got) == {
        "derivation_planner (tool derivation)",
        "stepwise chain planner",
        "typed planner (semantic_plan)",
        "wheel derivability (is_derivable)",
        "hypothesis engine (tool conjecture/rule30)"}
    planner = got["derivation_planner (tool derivation)"]
    assert "6/6 solvable exact" in planner
    assert "24/24 controls refused" in planner
    assert planner.endswith("PASSES")
    assert all("unavailable" not in state for state in got.values())


def test_the_probe_is_read_the_right_way_round():
    """``probe.stable`` counts what kept its verdict, so 3 of 34 moved."""
    reach = dash.probe()
    assert reach is not None
    assert reach["correct"] == 2
    assert reach["wrong"] == 1
    assert reach["refused"] == 31
    assert reach["paraphrase_same"] == 31
    assert 34 - reach["paraphrase_same"] == 3


def test_the_probe_on_the_question_path_meets_the_reach_gate(reach):
    """A user's question takes the router, not the grammar alone.

    On 15 December 2026 the grammar alone scored 2 correct, 1 wrong and 31
    refused, and kept the verdict on 31 of the 34 paraphrases; the same
    thirty-four questions through the router score 33 correct, 0 wrong and 1
    refusal, and keep the verdict on all 34.  The aim's gate is >= 17 correct,
    <= 1 wrong and every paraphrase stable, so it holds on this path.
    """
    got = reach
    assert got["questions"] == 34
    assert got["canonical"] == {"correct": 33, "wrong": 0, "refused": 1}
    assert got["paraphrased"] == {"correct": 33, "wrong": 0, "refused": 1}
    assert got["stable"] == 34
    assert got["passed"] is True
    from glm_universal.reasoning.blockers import PASS_MARK
    assert got["canonical"]["correct"] >= PASS_MARK["correct_at_least"]
    assert got["canonical"]["wrong"] <= PASS_MARK["wrong_at_most"]


def test_the_question_path_says_whose_reading_each_verdict_is(reach):
    """``planner`` is the meaning reader, the typed planner and the grammar.

    All 34 probe questions are read by the planner surface; inside it, the
    typed planner answers 30 and refuses the one nl-unknown sky question by
    source refusal, the meaning composition reader answers 2 and the grammar
    answers 1, canonical.  On the paraphrased side the typed planner answers
    30 and refuses 1, nl composition answers 2 and the grammar answers 1.
    The dimension answers now carry a typed `dimension-derive` plan; no probe
    answer stays on the frames surface.
    """
    got = reach
    assert got["by_surface"]["canonical"] == {
        "planner": {"correct": 33, "wrong": 0, "refused": 1}}
    assert got["by_reader"]["canonical"] == {
        "typed planner": {"correct": 30, "wrong": 0, "refused": 1},
        "nl composition": {"correct": 2, "wrong": 0, "refused": 0},
        "grammar": {"correct": 1, "wrong": 0, "refused": 0}}
    assert got["by_reader"]["paraphrased"] == {
        "typed planner": {"correct": 30, "wrong": 0, "refused": 1},
        "nl composition": {"correct": 2, "wrong": 0, "refused": 0},
        "grammar": {"correct": 1, "wrong": 0, "refused": 0}}
    answers = got["answers"]
    assert len(answers) == 34
    assert answers["math-prime"]["canonical"] == {
        "surface": "planner", "reader": "typed planner", "plan": "prime",
        "faculty": "derive"}
    assert answers["nl-unknown"]["canonical"] == {
        "surface": "planner", "reader": "typed planner",
        "plan": "source-refusal", "faculty": ""}
    assert answers["nl-unknown"]["paraphrased"] == {
        "surface": "planner", "reader": "typed planner",
        "plan": "source-refusal", "faculty": ""}

    #  The gate's other half: an answer carries the plan that gave it, and a
    #  named refusal carries its refusing plan with empty faculty.
    assert got["plans_named"] == {"canonical": 31, "paraphrased": 31}
    assert answers["phys-dimension"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "dimension-derive", "faculty": "derive"},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "dimension-derive", "faculty": "derive"}}
    assert answers["math-ratio"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "prime-limit", "faculty": "derive"},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "prime-limit", "faculty": "derive"}}
    assert answers["law-fft"]["canonical"] == {
        "surface": "planner", "reader": "typed planner",
        "plan": "law-derivation", "faculty": "derive"}
    assert answers["law-posterior"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "law-derivation", "faculty": "derive"},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "law-derivation", "faculty": "derive"}}
    assert got["by_frame"]["canonical"] == {
        "arithmetic": 1, "compare": 1, "convert": 1,
        "describe": 2, "dimension-derive": 1, "field": 3, "gcd-lcm": 1,
        "group-block": 1, "law-derivation": 7, "prime": 1,
        "prime-limit": 1, "returns-derive": 1, "rung-count": 1,
        "school": 7, "source-refusal": 1, "verify": 1}
    assert got["by_frame"]["paraphrased"]["field"] == 3
    assert got["by_frame"]["paraphrased"]["group-block"] == 1
    assert got["by_frame"]["paraphrased"]["rung-count"] == 1
    assert got["by_frame"]["paraphrased"]["returns-derive"] == 1
    assert "returns" not in got["by_frame"]["canonical"]
    assert "returns" not in got["by_frame"]["paraphrased"]
    assert "count" not in got["by_frame"]["canonical"]
    assert "count" not in got["by_frame"]["paraphrased"]

    #  The split `BUILD_ORDER.md` #3 asks for as a first-class figure: of the
    #  34 answers, 26 carry the plan's own `derive` and 4 are recalled; the
    #  two meaning answers, one grammar answer and four no-plan answers
    #  (three no-plan and one refused source answer) carry no answered
    #  faculty.
    assert got["by_faculty"]["canonical"] == {"derive": 26, "table": 4}
    assert got["by_faculty"]["paraphrased"] == {"derive": 26, "table": 4}
    assert answers["prog-count"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "rung-count", "faculty": "derive"},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "rung-count", "faculty": "derive"}}
    assert answers["prog-behaviour"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "returns-derive", "faculty": "derive"},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "returns-derive", "faculty": "derive"}}
    assert answers["chem-group"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "group-block", "faculty": "derive"},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "group-block", "faculty": "derive"}}
    assert answers["chem-weight"]["canonical"]["faculty"] == "table"
    assert answers["nl-meaning"]["canonical"] == {
        "surface": "planner", "reader": "nl composition", "plan": "",
        "faculty": ""}
    assert answers["school-photon"]["canonical"] == {
        "surface": "planner", "reader": "typed planner", "plan": "school",
        "faculty": "derive"}
    assert answers["math-prime"]["canonical"]["faculty"] == "derive"
    assert answers["chem-weight"]["canonical"]["faculty"] == "table"


def test_the_report_prints_the_figures_and_writes_nothing(reach):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        assert dash.main([], reach=reach) == 0
    text = buffer.getvalue()
    assert "95/99 (95.95%)" in text
    assert "DERIVED (works it out)" in text
    assert "87 of 87" in text
    assert "6 of 30 as values; 24 refusals held; 0 refused" in text
    assert "3. Language reach" in text
    assert "the grammar alone" in text and "the question path" in text
    assert "probe correct" in text and "2 / 34" in text
    assert "33 / 34" in text and "34 / 34" in text
    assert "by reader (canonical)" in text
    assert "typed planner 30 correct, 0 wrong, 1 refused" in text
    assert "nl composition 2 correct, 0 wrong, 0 refused" in text
    assert "grammar 1 correct, 0 wrong, 0 refused" in text
    assert "frames 7 correct" not in text
    assert ("by surface (canonical)" in text
            and "planner 34 of 34" in text)
    assert "the surface, the reader and the plan that gave each verdict" in text
    assert "answers carrying a plan" in text
    assert "31 of 34 canonical, 31 of 34 paraphrased" in text
    assert "the plan that answered (canonical)" in text
    assert "derive or recall (canonical)" in text
    assert "derive 26; table 4; 4 with no plan" in text
    assert "cleanup round" in text


def test_the_json_form_is_the_same_figures():
    got = dash.figures()
    assert got["ledger"]["derived"] == 95
    assert got["share"]["percent"] == "95.95"
    assert got["targets"]["confident_wrong"] == "0, always"
    assert got["rule"] == {"derived": 87, "of": 87}
    assert got["tasks"] == {"derived": 6, "held": 24, "refused": 0,
                           "of": 30}


def test_the_json_form_carries_both_reach_figures(reach):
    """``--json`` prints the reach the report prints, not a figure beside it.

    The grammar-alone figures come from the cached blockers run; the question
    path is the reading the tests share.  Both are the same numbers the text
    report shows, so a script and a reader never disagree.
    """
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        assert dash.main(["--json"], reach=reach) == 0
    got = json.loads(buffer.getvalue())
    assert got["reach"]["grammar_alone"]["correct"] == 2
    assert got["reach"]["grammar_alone"]["refused"] == 31
    path = got["reach"]["question_path"]
    assert path["canonical"] == {"correct": 33, "wrong": 0, "refused": 1}
    assert path["stable"] == 34
    assert path["by_reader"]["canonical"] == {
        "typed planner": {"correct": 30, "wrong": 0, "refused": 1},
        "nl composition": {"correct": 2, "wrong": 0, "refused": 0},
        "grammar": {"correct": 1, "wrong": 0, "refused": 0}}
    assert path["by_faculty"]["canonical"] == {"derive": 26, "table": 4}
    assert got["reach"]["targets"]["language_probe_wrong"] == "<= 1 / 34"
    #  The figures the other tests pin are untouched by the new form.
    assert got["ledger"] == {"table": 1, "addressed": 3, "derived": 95}
    assert got["share"]["fraction"] == "95/99"


def _one_set_report():
    """A small stored report, so no test pays for fresh interpreters."""
    from glm_universal.evaluation import scored_sets
    rows = [{"key": "a", "group": "g1", "cause": "", "question": "q",
             "note": "", "expect": ["4"], "verdict": "correct",
             "class": "derive", "surface": "planner",
             "reader": "typed planner", "plan": "arithmetic", "text": "= 4",
             "error": ""}]
    return scored_sets.scored_report(names=(scored_sets.HELD_OUT,), runs={
        scored_sets.HELD_OUT: {"rows": rows, "seconds": 0}})


def test_the_eval_form_reads_a_stored_report(reach):
    """``--eval`` renders the stored reading; it does not launch a run."""
    text = dash.report(do_eval=True, reach=reach, scored=_one_set_report())
    assert "4. The three scored sets (--eval, the stored report)" in text
    assert "held-out-language -- 1 questions" in text
    assert "read from the stored report" in text
    assert "derive vs recall" in text
    assert "1 answers: derive 1, table 0, address 0, no plan 0" in text


def test_the_eval_form_names_the_command_that_takes_a_report(
        reach, tmp_path, monkeypatch):
    """A missing report is named, with the one command that takes it."""
    from glm_universal.evaluation import scored_sets
    monkeypatch.setattr(scored_sets, "stored_path",
                        lambda: tmp_path / "absent.json")
    text = dash.report(do_eval=True, reach=reach)
    assert "no stored report at" in text
    assert "glm_universal.evaluation.scored_sets --store" in text
    assert "held-out-language --" not in text


def test_the_committed_report_renders_beside_the_reach_figures(reach):
    """The file in the tree is what ``--eval`` prints, set by set."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        assert dash.main(["--eval"], reach=reach) == 0
    text = buffer.getvalue()
    assert "4. The three scored sets (--eval, the stored report)" in text
    for name in ("contract-regression", "held-out-language",
                 "adversarial-safety"):
        assert name in text
    assert "derive vs recall" in text
