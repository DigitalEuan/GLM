"""Tests for the reusable exact dynamics templates (``reasoning/dynamics_templates``).

`BUILD_ORDER.md` #4, Phase 294: the benchmark is declared before it is measured
(D13).  Ten cases across the five templates are declared in
``dynamics_templates.TEMPLATE_CASES`` with their expected verdicts: four
gradient-descent cases (convergent, marginal, divergent, and a convergent case
with an offset), two logistic cases (growing and dyadic), one conserved
diffusion case, and three replicator cases (declared, off-battery and
absorbing at step 0).  The bar is at least 9 of 10 exact with 0 wrong answers.

Controls: a missing parameter is refused by name, an unknown domain is refused
by name, the Hénon template is declared and instantiates its record but refuses
a fate with the study's reason, and no float sits on the path.  A declared
perturbation moves the verdict, and the query kind reads through the templates.

*Created 15 December 2026 (Phase 294; ``BUILD_ORDER.md`` #4 -- reusable exact
dynamics templates).*
"""
from __future__ import annotations

import pathlib
import unittest
from fractions import Fraction

from glm_universal.reasoning import dynamics_read as dr
from glm_universal.reasoning import dynamics_templates as dt
from glm_universal.reasoning import exactness


class TestDeclaredBenchmark(unittest.TestCase):

    def test_the_declared_cases_meet_the_bar(self):
        report = dt.templates_report()
        self.assertEqual(report["cases"], 10)
        self.assertEqual(report["answered"], 10)
        self.assertEqual(report["wrong"], 0)
        self.assertEqual(report["bar"], 9)
        self.assertTrue(report["bar_met"])
        self.assertTrue(report["checks_hold"])

    def test_all_five_templates_are_declared(self):
        self.assertEqual(dt.template_names(),
                         ("gd", "logistic", "diff", "repl", "henon"))
        self.assertEqual(dr.NEEDS,
                         {"gd": ("eta", "a"),
                          "logistic": ("r", "x0"),
                          "diff": (),
                          "repl": ("matrix", "x0")})

    def test_every_benchmark_case_uses_a_decided_template(self):
        for cid, name, given, expected in dt.TEMPLATE_CASES:
            self.assertTrue(dt.TEMPLATES[name].decides, cid)
            got = dt.TEMPLATES[name].decide(**dict(given))
            self.assertEqual(got["domain"], name, cid)
            self.assertIn("certificate", got, cid)
            if expected in ("convergent", "divergent", "marginal"):
                self.assertEqual(got["answer"], expected, cid)
            else:
                self.assertTrue(got["answer"].startswith(expected + ":"), cid)

    def test_the_cases_cover_both_outcomes_of_each_decided_predicate(self):
        answers = {row["id"]: row["answer"]
                   for row in dt.templates_report()["rows"]}
        for cid in ("gd-convergent", "gd-marginal", "gd-divergent"):
            self.assertIn(answers[cid], ("convergent", "marginal",
                                         "divergent"))
        self.assertTrue(answers["logistic-growing"].startswith("yes:"))
        self.assertTrue(answers["logistic-dyadic"].startswith("no:"))
        self.assertTrue(answers["diff-conserved"].startswith("yes:"))
        self.assertTrue(answers["repl-absorbing"].startswith("yes:"))
        self.assertTrue(answers["repl-off"].startswith("no:"))


class TestInputsAndRefusals(unittest.TestCase):

    def test_a_missing_parameter_is_refused_by_name(self):
        with self.assertRaises(ValueError) as caught:
            dt.TEMPLATES["gd"].decide(eta="0.4")
        self.assertIn("a", str(caught.exception))
        self.assertIn("none of a", str(caught.exception))
        with self.assertRaises(ValueError) as caught:
            dt.TEMPLATES["repl"].decide(matrix="[[2,1],[1,2]]")
        self.assertIn("x0", str(caught.exception))
        self.assertIn("none of x0", str(caught.exception))

    def test_an_unknown_domain_is_refused_by_name(self):
        with self.assertRaises(ValueError) as caught:
            dt.template("lorenz")
        self.assertIn("the five are", str(caught.exception))
        with self.assertRaises(ValueError) as caught:
            dr.read("lorenz")
        self.assertIn("the four are", str(caught.exception))

    def test_the_henon_template_instantiates_but_refuses_its_fate(self):
        henon = dt.template("henon")
        self.assertFalse(henon.decides)
        record = henon.instantiate(a="1.4", b="0.3", x0="0", y0="0")
        self.assertEqual(record["domain"], "henon")
        self.assertEqual(record["inputs"]["a"], "1.4")
        with self.assertRaises(ValueError) as caught:
            henon.decide(a="1.4", b="0.3", x0="0", y0="0")
        self.assertIn("inconclusive", str(caught.exception))
        self.assertIn("fate", str(caught.exception))

    def test_an_optional_offset_is_carried_into_the_record(self):
        got = dt.TEMPLATES["gd"].decide(eta="0.5", a="1", c="1/3")
        self.assertEqual(got["record"]["inputs"]["c"], "1/3")
        self.assertEqual(got["answer"], "convergent")
        default = dt.TEMPLATES["gd"].decide(eta="0.5", a="1")
        self.assertEqual(default["record"]["inputs"]["c"], "0")

    def test_a_short_window_can_be_asked_for(self):
        got = dt.TEMPLATES["diff"].decide(steps=5)
        self.assertEqual(got["window"]["stop"], 5)
        self.assertTrue(got["answer"].startswith("yes:"))
        logistic = dt.TEMPLATES["logistic"].decide(
            r="4", x0="1/3", steps=3)
        self.assertEqual(logistic["window"]["stop"], 3)

    def test_the_query_kind_reads_through_the_templates(self):
        self.assertEqual(
            dr.read("gd", eta="2.5", a="1"),
            dt.TEMPLATES["gd"].decide(eta="2.5", a="1"))
        self.assertEqual(dr.read("diff"),
                         dt.TEMPLATES["diff"].decide())
        self.assertEqual(dr.read("repl", matrix="[[0,0],[1,1]]", x0="0.5"),
                         dt.TEMPLATES["repl"].decide(
                             matrix="[[0,0],[1,1]]", x0="0.5"))

    def test_the_multiplier_verdict_is_the_exact_sign(self):
        for eta, a, want in (
            ("0.4", "3", "convergent"),
            ("0.25", "8", "marginal"),
            ("2.5", "1", "divergent"),
        ):
            mult = 1 - Fraction(eta) * Fraction(a)
            got = dt.TEMPLATES["gd"].decide(eta=eta, a=a)
            self.assertEqual(got["answer"], want)
            self.assertIn(str(mult), got["certificate"])


class TestPerturbationAndExactness(unittest.TestCase):

    def test_one_changed_parameter_moves_the_verdict(self):
        before = dt.TEMPLATES["gd"].decide(eta="0.4", a="3")
        after = dt.TEMPLATES["gd"].decide(eta="1", a="3")
        self.assertEqual(before["answer"], "convergent")
        self.assertEqual(after["answer"], "divergent")
        self.assertIn("-2", after["certificate"])

    def test_no_float_on_the_path(self):
        sites = exactness.module_float_sites(
            pathlib.Path(dt.__file__))
        self.assertEqual({}, sites)
        sites = exactness.module_float_sites(
            pathlib.Path(dr.__file__))
        self.assertEqual({}, sites)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
