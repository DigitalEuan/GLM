"""The exact arithmetic ``ExactArithmetic.lean`` states, against the exact engine.

*Created 6 December 2026 (the package test `studies/EXACT_ARITHMETIC_STUDY.md`
§5 owes; intake of `source_material/ToDo/exact_arithmetic_study`, D22).  Last
altered 6 December 2026 (the engine moved to
`glm_universal/reasoning/exact_arithmetic.py`, so this test and the §8
measurement's query kind share one copy; the test keeps the agreement with the
supplied run, not a second engine).*

What is checked:

* **the Lean file** -- `RequestProject/GLM/ExactArithmetic.lean` is in the
  build tree, imported by `AxiomAuditAll.lean`, dated, free of `sorry` /
  `axiom` / `native_decide`, states the six claims of §5 (each theorem's law
  read from its own text, not only its name), and carries no declaration the
  six claims do not need;
* **the engine's table** -- `glm_universal.reasoning.exact_arithmetic.CASES`
  is the supplied runner's fifteen cases: domain, name and every input equal
  to the stored `results/results_250/summary.json`, case for case, so a
  transcription that drifts from the battery fails here;
* **the engine** -- the package's own exact arithmetic (`Fraction`, no float)
  reproduces that battery's exact column on all `EXACT_ARITHMETIC_CASES`
  cases: death step, whether the orbit ended alive, whether the denominator
  bits rose at every step, and -- for the diffusion case -- that the mass was
  conserved exactly;
* **the statements, on the windows of those cases** -- the multiplier law and
  the threshold on the six gradient-descent cases (and the boundary `−1` and
  the 2-cycle it makes, where no supplied case sits), the odds law and
  `0 < x_t < 1` on the three replicator cases, the telescoping correction and
  the conserved mass on the diffusion case, the squared denominator on the
  logistic cases wherever it is odd, and the halved deviation on the stalled
  gradient case (`c = 1/3`, `η·a = 1/2`), which is the clean case's own
  non-convergence;
* **the counts** -- the cases, the steps and the denominator-bit cap are read
  from `glm_universal.constants` (D21) by the engine, never typed twice.

The supplied item is the less reliable tier (`source_material/`): when it is
not in the checkout the engine's own checks against the stored run skip, and
the Lean file's checks still run.
"""

from __future__ import annotations

import json
import re
import unittest
from fractions import Fraction

from glm_universal import constants as C
from glm_universal.constants import lean_file
from glm_universal.lean_check import audited_or_held
from glm_universal.reasoning import exact_arithmetic as XA
from glm_universal.reasoning import exact_arithmetic_study as XS

LEAN_FILE = "ExactArithmetic.lean"
NAMESPACE = "GLM.ExactArithmetic"

#: The file's declarations: the six claims of §5 and what they rest on, and
#: nothing else.  A helper the claims do not need fails this list rather than
#: quietly staying in the build.
THEOREMS = (
    "multiplier_law",
    "gd_threshold", "boundary_multiplier",
    "replicator_odds", "share_between", "share_no_absorption",
    "telescoping_zero", "mass_identity",
    "aperiodicity_den",
    "towardStep_deviation", "toward_deviation", "half_never_converges",
)
DEFINITIONS = (
    "multiplierStep", "multiplierRun",
    "oddsStep", "oddsRun",
    "shareStep", "shareRun",
    "towardStep", "towardRun",
)

#: The law each theorem states, as the file writes it.  A test that read only
#: the names would pass a file whose theorems said something else.
STATEMENTS = (
    "multiplierRun η a t x₀ = (1 - η * a) ^ t * x₀",
    "|1 - η * a| < 1 ↔ η * a < 2",
    "1 - η * a = -1",
    "oddsRun f₁ f₂ t o₀ = o₀ * (f₁ / f₂) ^ t",
    "0 < shareStep f₁ f₂ x ∧ shareStep f₁ f₂ x < 1",
    "0 < shareRun f₁ f₂ t x₀ ∧ shareRun f₁ f₂ t x₀ < 1",
    "∑ i, (u (σ i) - u i) = 0",
    "(∑ i, (u i + (w (σ i) - w i))) = ∑ i, u i",
    ".den = q * q",
    "towardRun (1 / 2) 1 c t x₀ ≠ c",
)

_ITEM = C.source_material_item("exact_arithmetic_study")
_SUMMARY_PATH = (_ITEM / "exact_arithmetic_study" / "results" / "results_250"
                 / "summary.json")
requires_item = unittest.skipUnless(_SUMMARY_PATH.is_file(),
                                    "the supplied item is not in this checkout")

_SUMMARY = None
_TAKEN = {}


def summary():
    """The battery's stored 250-step summary, read once."""
    global _SUMMARY
    if _SUMMARY is None:
        _SUMMARY = json.loads(_SUMMARY_PATH.read_text(encoding="utf-8"))
    return _SUMMARY


def taken(record):
    """The case's exact window, taken once: the battery is dear to recompute."""
    key = (record["domain"], record["case"])
    if key not in _TAKEN:
        _TAKEN[key] = XA.window(record)
    return _TAKEN[key]


def code(text):
    """The file with its comments removed: what Lean actually reads."""
    text = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    return re.sub(r"--[^\n]*", "", text)


_WINDOWS = None


def windows():
    """Every case's window, taken once and shared with the measurement."""
    global _WINDOWS
    if _WINDOWS is None:
        _WINDOWS = {record["case"]: taken(record) for record in XA.CASES}
    return _WINDOWS


def cases(domain):
    return [c for c in XA.CASES if c["domain"] == domain]


def refuses(question):
    """A stub with the shape of the GLM's refusal, for the measurement's tests.

    The real baseline is measured once, by `python3 -m ...exact_arithmetic_study`
    through `src/GLM.py -q`, and is recorded in §8 of the study; a test that
    shelled out nine times would measure the machine again on every run.
    """
    return "UNSOLVED        no query kind of this GLM states that"


# ---------------------------------------------------------------------------
# The Lean file
# ---------------------------------------------------------------------------

class TestTheLeanFile(unittest.TestCase):

    def setUp(self):
        self.text = lean_file(LEAN_FILE).read_text(encoding="utf-8")

    def test_in_the_build_tree_and_audited(self):
        self.assertTrue(lean_file(LEAN_FILE).is_file())
        self.assertTrue(audited_or_held(f"{C.LEAN_LIBRARY}.GLM.ExactArithmetic"))

    def test_header_and_date(self):
        self.assertTrue(self.text.startswith("module\n"))
        self.assertIn("public import Mathlib", self.text)
        self.assertIn("@[expose] public section", self.text)
        self.assertIn(f"namespace {NAMESPACE}", self.text)
        self.assertIn("Created 6 December 2026", self.text)   # D17
        self.assertIn("Last altered 6 December 2026", self.text)

    def test_no_unproved_statement(self):
        text = code(self.text)
        for bad in ("sorry", "admit", "native_decide"):
            self.assertNotIn(bad, text)
        self.assertIsNone(re.search(r"^\s*axiom\b", text, re.MULTILINE))

    def test_the_six_claims_and_their_helpers_and_nothing_else(self):
        stated = set(re.findall(r"^(?:private )?(?:theorem|def|lemma) (\w+)",
                                code(self.text), re.MULTILINE))
        self.assertEqual(stated, set(THEOREMS) | set(DEFINITIONS))

    def test_each_claim_states_its_law(self):
        for statement in STATEMENTS:
            self.assertIn(statement, self.text)

    def test_a_tampered_statement_is_caught(self):
        bad = self.text.replace(
            "multiplierRun η a t x₀ = (1 - η * a) ^ t * x₀",
            "multiplierRun η a t x₀ = (1 - η * a) ^ (t + 1) * x₀", 1)
        self.assertNotEqual(bad, self.text)
        self.assertFalse(all(s in bad for s in STATEMENTS))


# ---------------------------------------------------------------------------
# The engine against the stored run
# ---------------------------------------------------------------------------

@requires_item
class TestAgainstTheStoredRun(unittest.TestCase):

    def test_the_cases_are_the_supplied_runners(self):
        stored = summary()["cases"]
        self.assertEqual(len(XA.CASES), C.EXACT_ARITHMETIC_CASES)
        self.assertEqual([c["case"] for c in XA.CASES], [c["case"] for c in stored])
        for mine, theirs in zip(XA.CASES, stored):
            self.assertEqual(mine["domain"], theirs["domain"], mine["case"])
            self.assertEqual(dict(mine["inputs"]), dict(theirs["inputs"]), mine["case"])
        self.assertEqual(summary()["steps"], C.EXACT_ARITHMETIC_STEPS)
        self.assertEqual(summary()["cap_bits"], C.EXACT_ARITHMETIC_CAP_BITS)

    def test_every_case_reproduces_its_exact_window(self):
        agree = 0
        for record, stored in zip(XA.CASES, summary()["cases"]):
            with self.subTest(case=record["case"]):
                want = stored["exact"]
                got = taken(record)
                self.assertEqual(got["death_step"], want["death_step"])
                self.assertEqual(got["death_step"] is None, want["alive_at_end"])
                self.assertEqual(got["denominator_bits_strictly_increasing"],
                                 want["denominator_bits_strictly_increasing"])
                if record["domain"] == "diff":
                    first = sum(got["orbit"][0]["u"])
                    for state in got["orbit"]:
                        self.assertEqual(sum(state["u"]), first)
                    self.assertTrue(want["mass_conserved_exactly"])
                agree += 1
        self.assertEqual(agree, C.EXACT_ARITHMETIC_CASES)

    def test_a_narrower_cap_ends_the_branch_earlier(self):
        record = XA.named("logistic_L-nominal")
        wide = taken(record)["death_step"]
        self.assertIsNotNone(wide)
        narrow = XA.run(record, cap=2 ** 12)["death_step"]
        self.assertIsNotNone(narrow)
        self.assertLess(narrow, wide)


# ---------------------------------------------------------------------------
# The statements on the windows of the cases
# ---------------------------------------------------------------------------

@requires_item
class TestTheMultiplierLaw(unittest.TestCase):

    def test_the_six_gradient_descent_cases(self):
        self.assertEqual(len(cases("gd")), 6)

    def test_the_law_holds_at_every_step(self):
        for record in cases("gd"):
            prm = XA.params(record)
            multiplier = 1 - prm["eta"] * prm["a"]
            target = prm["c"]
            start = XA.initial(record)["x"]
            orbit = taken(record)["orbit"]
            for t, state in enumerate(orbit):
                # the deviation law, which for c = 0 is `multiplier_law` itself
                self.assertEqual(state["x"] - target,
                                 multiplier ** t * (start - target),
                                 (record["case"], t))
                if target == 0:
                    self.assertEqual(state["x"], multiplier ** t * start,
                                     (record["case"], t))

    def test_the_threshold_is_where_the_file_puts_it(self):
        for record in cases("gd"):
            prm = XA.params(record)
            multiplier = 1 - prm["eta"] * prm["a"]
            product = prm["eta"] * prm["a"]
            self.assertEqual(abs(multiplier) < 1, product < 2, record["case"])
            want = ("convergent" if abs(multiplier) < 1
                    else "divergent" if abs(multiplier) > 1 else "marginal")
            index = [c["case"] for c in XA.CASES].index(record["case"])
            self.assertEqual(summary()["cases"][index]["regime"]["exact"]["class"],
                             want, record["case"])

    def test_the_boundary_is_a_reflection(self):
        # No supplied case sits exactly at η·a = 2; the statement is checked on
        # the case it names, and the 2-cycle the engine then makes.
        record = {"domain": "gd", "case": "boundary", "inputs":
                  {"a": "1", "eta": "2", "c": "0"}}
        prm = XA.params(record)
        self.assertEqual(1 - prm["eta"] * prm["a"], -1)
        values = [state["x"] for state in XA.run(record, steps=6)["orbit"]]
        self.assertEqual(values, [1, -1, 1, -1, 1, -1, 1])
        self.assertTrue(all(abs(v) == 1 for v in values))


@requires_item
class TestTheReplicatorOddsLaw(unittest.TestCase):

    def test_the_three_replicator_cases(self):
        self.assertEqual(len(cases("repl")), 3)

    def test_the_odds_are_the_fitness_ratio_to_the_t(self):
        record = XA.named("repl_R-odds")
        prm = XA.params(record)
        orbit = taken(record)["orbit"]
        for state in orbit:
            x = state["x"]
            self.assertEqual(prm["m11"] * x + prm["m12"] * (1 - x), Fraction(3, 2))
            self.assertEqual(prm["m21"] * x + prm["m22"] * (1 - x), Fraction(1))
        ratio = Fraction(3, 2)
        odds0 = orbit[0]["x"] / (1 - orbit[0]["x"])
        for t, state in enumerate(orbit):
            self.assertEqual(state["x"] / (1 - state["x"]), odds0 * ratio ** t)

    def test_no_absorbing_state_is_reached(self):
        for record in cases("repl"):
            run = taken(record)
            for t in range(run["stop"] + 1):
                self.assertLess(0, run["orbit"][t]["x"], (record["case"], t))
                self.assertLess(run["orbit"][t]["x"], 1, (record["case"], t))


@requires_item
class TestTheTelescopingConservation(unittest.TestCase):

    def test_the_mass_is_conserved_exactly(self):
        run = taken(XA.named("diff_P-nominal"))
        first = sum(run["orbit"][0]["u"])
        for t, state in enumerate(run["orbit"]):
            self.assertEqual(sum(state["u"]), first, t)

    def test_the_correction_sums_to_zero_around_the_ring(self):
        record = XA.named("diff_P-nominal")
        theta = XA.params(record)["theta"]
        run = taken(record)
        for state in run["orbit"]:
            u = state["u"]
            n = len(u)
            h = [v - theta if v - theta > 0 else Fraction(0) for v in u]
            # `telescoping_zero` on the cycle permutation i ↦ i + 1.
            self.assertEqual(sum(h[i] - h[(i + 1) % n] for i in range(n)), 0)


@requires_item
class TestTheSquaredDenominator(unittest.TestCase):

    def test_the_denominator_squares_wherever_it_is_odd(self):
        checked = 0
        for record in cases("logistic"):
            run = taken(record)
            for t in range(run["stop"]):
                x = run["orbit"][t]["x"]
                q = x.denominator
                if q % 2 == 0:
                    continue
                p = x.numerator
                self.assertLess(0, p, (record["case"], t))
                self.assertLess(p, q, (record["case"], t))
                image = run["orbit"][t + 1]["x"]
                self.assertEqual(image, 4 * x * (1 - x))
                self.assertEqual(image.numerator, 4 * p * (q - p), (record["case"], t))
                self.assertEqual(image.denominator, q * q, (record["case"], t))
                checked += 1
        self.assertGreater(checked, 0, "no case reached an odd denominator")


@requires_item
class TestTheCleanCase(unittest.TestCase):

    def test_the_half_step_never_reaches_the_target(self):
        record = XA.named("gd_G-stagnation")
        prm = XA.params(record)
        self.assertEqual(prm["eta"] * prm["a"], Fraction(1, 2))
        start = XA.initial(record)["x"]
        target = prm["c"]
        run = taken(record)
        for t, state in enumerate(run["orbit"]):
            self.assertEqual(state["x"] - target,
                             Fraction(1, 2) ** t * (start - target))
            self.assertNotEqual(state["x"], target, t)


@requires_item
class TestTheMeasurement(unittest.TestCase):
    """§8's I3, recomputed from the windows this file has already taken."""

    def setUp(self):
        self.report = XS.report(windows=windows(), ask=refuses)

    def test_the_nine_decisions_are_the_studys(self):
        rows = self.report["rows"]
        self.assertEqual([row["id"] for row in rows], list(range(1, 10)))
        self.assertEqual(len({row["case"] for row in rows}), 9)
        self.assertEqual(self.report["study"], XS.STUDY)

    def test_the_exact_route_certifies_all_nine_and_is_never_wrong(self):
        self.assertEqual(self.report["exact_certified"], 9)
        self.assertEqual(self.report["exact_wrong"], 0)
        for row in self.report["rows"]:
            self.assertTrue(row["exact_right"], row["id"])
            self.assertTrue(row["certificate"], row["id"])

    def test_the_binary64_control_is_right_once_on_the_dyadic_control(self):
        rows = self.report["rows"]
        self.assertEqual(self.report["binary64_right"], 1)
        self.assertEqual([row["id"] for row in rows if row["binary64_right"]], [7])

    def test_the_bars_are_the_ones_the_study_fixed(self):
        self.assertEqual(self.report["bars"], {"exact_certified_min": 9,
                                               "exact_wrong_max": 0,
                                               "binary64_right_max": 1,
                                               "glm_answered_max": 0})
        self.assertTrue(self.report["met"])

    def test_an_answering_glm_would_be_counted(self):
        rep = XS.report(windows=windows(), ask=lambda q: "ANSWER  divergent")
        self.assertEqual(rep["glm_answered"], 9)
        self.assertFalse(rep["met"])


class TestTheQueryKind(unittest.TestCase):
    """§4's nine decisions, asked in words and answered by the engine.

    The kind is `dynamics` (`runtime/parser.py` reads the question, and
    `reasoning/dynamics_read.py` answers it from the same engine this file
    checks).  Nothing here looks up a case by name: the questions are the
    study's own nine, the parameters travel as the decimal strings they were
    written as, and the answer is compared with what §4 declared before any
    of it ran -- which is what makes this a measurement rather than a table.
    """

    def test_the_nine_questions_parse_as_dynamics(self):
        from glm_universal.runtime.parser import parse_query
        for decision in XS.DECISIONS:
            query = parse_query(decision["asked"])
            self.assertEqual(query.kind, "dynamics", decision["id"])
            self.assertEqual(query.options["domain"],
                             XA.named(decision["case"])["domain"],
                             decision["id"])

    def test_the_nine_questions_are_answered_as_declared(self):
        from glm_universal.runtime.parser import parse_query
        from glm_universal.reasoning import dynamics_read as dr
        for decision in XS.DECISIONS:
            query = parse_query(decision["asked"])
            given = {name: value for name, value in query.options.items()
                     if name != "domain"}
            answer = str(dr.read(query.options["domain"], **given)["answer"])
            declared = decision["truth"]
            self.assertTrue(answer == declared
                            or answer.startswith(declared + ":"),
                            (decision["id"], answer))

    def test_a_domain_named_without_a_decision_stays_a_description(self):
        """The opening alone does not claim a question.

        `logistic map` and `replicator` are ordinary noun phrases of this
        repository's own documents, so a question naming one and asking for
        no decision keeps every rule it had: it is described, not refused for
        naming no parameter.
        """
        from glm_universal.runtime.parser import parse_query
        self.assertEqual(parse_query("what is the logistic map").kind,
                         "describe")
        self.assertEqual(parse_query("describe the replicator").kind,
                         "describe")

    def test_the_report_subject_re_reads_both_halves(self):
        """`report dynamics` re-reads the battery's four and four it never ran.

        The off-battery rows are what makes the report a measurement: an
        answer stored per case name has no name to look up, and the gradient
        descent decides differently at the off-battery parameters than at the
        declared threshold case beside it.
        """
        from glm_universal.reasoning import dynamics_read as dr
        from glm_universal.runtime.session import REPORT_SUBJECTS
        assert "dynamics" in REPORT_SUBJECTS
        report = dr.report()
        self.assertEqual((report["cases"], report["declared"],
                          report["off_battery"]), (8, 4, 4))
        self.assertEqual(report["distinct"], 8)
        declared = [row["answer"] for row in report["rows"]
                    if row["declared"] and row["domain"] == "gd"]
        off = {row["answer"] for row in report["rows"]
               if not row["declared"] and row["domain"] == "gd"}
        self.assertEqual(declared, ["divergent"])
        self.assertEqual(off, {"convergent", "marginal"})

    def test_a_case_the_battery_does_not_hold_is_still_answered(self):
        """`eta = 2.5` is nobody's stored case, and is decided all the same."""
        from glm_universal.reasoning import dynamics_read as dr
        self.assertEqual(dr.read("gd", eta="2.5", a="1")["answer"],
                         "divergent")
        self.assertEqual(dr.read("gd", eta="1.5", a="1")["answer"],
                         "convergent")

    def test_a_question_that_names_too_little_is_refused(self):
        from glm_universal.reasoning import dynamics_read as dr
        with self.assertRaises(ValueError) as caught:
            dr.read("gd", a="1")
        self.assertIn("eta", str(caught.exception))
        with self.assertRaises(ValueError):
            dr.read("stability")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
