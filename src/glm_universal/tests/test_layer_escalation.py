"""Tests for the layer-escalation instrument (``reasoning/layer_escalation``).

`BUILD_ORDER.md` #4, Phase 293: the benchmark is declared before the
instrument is measured (D13).  Ten carriers cases are declared in
``layer_escalation.SEPARATION_CASES`` with their expected first separating
layer, carrying facets and whole squared distance; the bar is at least 9 of 10
exact with 0 wrong.  An equal pair proves no layer at any resolution
separates; every case's six facet parts sum exactly to the whole
(``GLM.Facets.pythagoras``); each of the six facets is attributed on its own
case; no distinct carrier first separates above the rational layer; and
``tool layer escalation`` answers and reaches its English opening.

*Created 15 December 2026 (Phase 293; ``BUILD_ORDER.md`` #4 -- the
layer-escalation instrument).*

*Last altered 27 December 2026 (T8, Stage 1 batch 5: tests for the
refinement law ``refinement_law`` -- the zero layers form a prefix and the
separating layers a suffix on every declared case and on a rational-layer
pair, the certificate names the shape, and a float carrier is refused).*

*Last altered 27 December 2026 (T8, Stage 1 batch 6: tests for the top-layer
law ``top_layer_law`` -- the rational layer measures the whole squared
distance, the Griess and universal layers agree, the difference is the
non-negative semantic part, the law agrees with ``refinement_law``, and a
float carrier is refused).*
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.reasoning import layer_escalation as le
from glm_universal.reasoning import metric
from glm_universal.runtime import toolbox as tb


class TestDeclaredBenchmark(unittest.TestCase):

    def test_the_declared_cases_meet_the_bar(self):
        report = le.layer_escalation_report()
        self.assertEqual(report["cases"], 10)
        self.assertEqual(report["answered"], 10)
        self.assertEqual(report["wrong"], 0)
        self.assertEqual(report["bar"], 9)
        self.assertTrue(report["bar_met"])
        self.assertTrue(report["checks_hold"])
        self.assertTrue(report["never_above_rational"])

    def test_the_cases_cover_a_separation_and_no_separation(self):
        rows = le.layer_escalation_report()["rows"]
        self.assertIn(None, [row["first_layer"] for row in rows])
        self.assertIn("substrate", [row["first_layer"] for row in rows])
        self.assertIn("integer", [row["first_layer"] for row in rows])
        self.assertIn("rational", [row["first_layer"] for row in rows])

    def test_the_five_layers_are_walked_in_order(self):
        self.assertEqual(le.LAYER_NAMES,
                         ("substrate", "integer", "rational", "griess",
                          "universal"))
        got = le.separation(le.carrier_of_coordinate(),
                            le.carrier_of_coordinate(0, 1))
        self.assertEqual([row["layer"] for row in got["views"]],
                         list(le.LAYER_NAMES))
        self.assertEqual(len(got["views"]), 5)

    def test_the_first_layer_is_the_first_nonzero_measure(self):
        got = le.separation(le.carrier_of_coordinate(),
                            le.carrier_of_coordinate(0, 2))
        self.assertEqual(got["first_layer"], "integer")
        self.assertEqual(got["first_measure"], Fraction(2))
        self.assertEqual(got["layer_measures"]["substrate"], Fraction(0))
        self.assertTrue(got["separated"])
        self.assertIn("integer", got["proof"])

    def test_no_separation_is_proved_at_every_resolution(self):
        carrier = le.carrier_of_coordinate(0, 1)
        got = le.separation(carrier, carrier)
        self.assertFalse(got["separated"])
        self.assertIsNone(got["first_layer"])
        self.assertEqual(got["whole"], Fraction(0))
        self.assertTrue(all(value == 0
                            for value in got["layer_measures"].values()))
        self.assertIn("no layer at any resolution separates", got["proof"])
        self.assertEqual(got["carrying"], [])

    def test_each_facet_is_attributed_on_its_own_case(self):
        seen = set()
        for cid, left, right, _want_layer, want_carrying, _whole \
                in le.SEPARATION_CASES:
            got = le.separation(le._carrier_for(left), le._carrier_for(right))
            if len(want_carrying) == 1:
                self.assertEqual(got["carrying"], list(want_carrying), cid)
                seen.update(want_carrying)
        self.assertEqual(seen, set(("dimension", "scale", "tensor_rank",
                                    "context", "nominal_kind", "domain")))

    def test_the_facet_parts_sum_to_the_whole(self):
        for cid, left, right, _want_layer, _want_carrying, _whole \
                in le.SEPARATION_CASES:
            a = le._carrier_for(left)
            b = le._carrier_for(right)
            got = le.separation(a, b)
            whole = metric.distance2(a, b)
            self.assertEqual(got["whole"], whole, cid)
            self.assertEqual(sum(got["facets"].values(), Fraction(0)),
                             whole, cid)
            self.assertTrue(got["pythagoras_holds"], cid)
            carrying = [name for name, value in got["facets"].items()
                        if value != 0]
            self.assertEqual(got["carrying"], carrying, cid)


class TestTheRefinementLaw(unittest.TestCase):

    def test_the_law_holds_on_every_declared_case(self):
        for cid, left, right, want_layer, _want_carrying, _whole \
                in le.SEPARATION_CASES:
            a = le._carrier_for(left)
            b = le._carrier_for(right)
            law = le.refinement_law(a, b)
            self.assertTrue(law["holds"], cid)
            self.assertEqual(law["first_layer"], want_layer, cid)
            zero = law["zero_layers"]
            self.assertEqual(zero, le.LAYER_NAMES[:len(zero)], cid)
            separating = law["separating_layers"]
            self.assertEqual(separating,
                             le.LAYER_NAMES[len(zero):], cid)

    def test_the_law_on_equal_carriers_has_a_whole_prefix(self):
        carrier = le.carrier_of_coordinate(0, 1)
        law = le.refinement_law(carrier, carrier)
        self.assertTrue(law["holds"])
        self.assertIsNone(law["first_layer"])
        self.assertEqual(law["zero_layers"], le.LAYER_NAMES)
        self.assertEqual(law["separating_layers"], ())
        self.assertIn("all five layers measure 0", law["certificate"])

    def test_the_law_states_the_prefix_and_the_suffix(self):
        law = le.refinement_law(le.carrier_of_coordinate(),
                                le.carrier_of_coordinate(0, Fraction(1, 2)))
        self.assertTrue(law["holds"])
        self.assertEqual(law["zero_layers"], ("substrate", "integer"))
        self.assertEqual(law["separating_layers"],
                         ("rational", "griess", "universal"))
        self.assertEqual(law["first_layer"], "rational")
        self.assertEqual(law["measures"]["rational"], Fraction(1, 32))
        self.assertIn("the layers below rational (substrate, integer) "
                      "measure 0", law["certificate"])
        self.assertIn("every layer above it (rational, griess, universal) "
                      "separate", law["certificate"])

    def test_the_law_agrees_with_the_separation(self):
        for cid, left, right, _want_layer, _want_carrying, _whole \
                in le.SEPARATION_CASES:
            a = le._carrier_for(left)
            b = le._carrier_for(right)
            law = le.refinement_law(a, b)
            got = le.separation(a, b)
            self.assertEqual(law["first_layer"], got["first_layer"], cid)
            self.assertEqual(law["measures"], got["layer_measures"], cid)

    def test_a_float_carrier_is_refused_by_the_law(self):
        carrier = list(le.carrier_of_coordinate())
        carrier[0] = 0.5
        with self.assertRaises(TypeError):
            le.refinement_law(carrier, le.carrier_of_coordinate())


class TestTheTopLayerLaw(unittest.TestCase):

    def test_the_law_holds_on_every_declared_case(self):
        for cid, left, right, _want_layer, _want_carrying, whole \
                in le.SEPARATION_CASES:
            a = le._carrier_for(left)
            b = le._carrier_for(right)
            law = le.top_layer_law(a, b)
            self.assertTrue(law["holds"], cid)
            self.assertTrue(law["rational_equals_whole"], cid)
            self.assertTrue(law["top_layers_agree"], cid)
            self.assertEqual(law["whole"], whole, cid)
            self.assertEqual(law["measures"]["rational"], whole, cid)
            self.assertEqual(law["measures"]["griess"],
                             law["measures"]["universal"], cid)
            self.assertEqual(law["spread"],
                             law["measures"]["griess"]
                             - law["measures"]["rational"], cid)
            self.assertEqual(law["spread"], law["semantic"], cid)
            self.assertGreaterEqual(law["spread"], Fraction(0), cid)

    def test_the_law_on_a_rational_pair_names_the_measures(self):
        law = le.top_layer_law(le.carrier_of_coordinate(),
                               le.carrier_of_coordinate(7, 2))
        self.assertTrue(law["holds"])
        self.assertEqual(law["whole"], Fraction(1, 2))
        self.assertEqual(law["measures"]["rational"], Fraction(1, 2))
        self.assertIn("the rational layer measures the whole squared "
                      "distance 1/2", law["certificate"])
        self.assertIn("the Griess and universal layers report one and the "
                      "same measure", law["certificate"])

    def test_the_law_on_equal_carriers_measures_zero_at_the_top(self):
        carrier = le.carrier_of_coordinate(0, 1)
        law = le.top_layer_law(carrier, carrier)
        self.assertTrue(law["holds"])
        self.assertEqual(law["whole"], Fraction(0))
        self.assertEqual(law["measures"]["rational"], Fraction(0))
        self.assertEqual(law["measures"]["griess"], Fraction(0))
        self.assertEqual(law["measures"]["universal"], Fraction(0))
        self.assertEqual(law["semantic"], Fraction(0))

    def test_the_law_agrees_with_the_separation_and_the_refinement_law(self):
        for cid, left, right, _want_layer, _want_carrying, whole \
                in le.SEPARATION_CASES:
            a = le._carrier_for(left)
            b = le._carrier_for(right)
            law = le.top_layer_law(a, b)
            got = le.separation(a, b)
            refined = le.refinement_law(a, b)
            self.assertEqual(law["measures"], got["layer_measures"], cid)
            self.assertEqual(law["measures"], refined["measures"], cid)
            self.assertEqual(law["whole"], got["whole"], cid)

    def test_a_float_carrier_is_refused_by_the_law(self):
        carrier = list(le.carrier_of_coordinate())
        carrier[0] = 0.5
        with self.assertRaises(TypeError):
            le.top_layer_law(carrier, le.carrier_of_coordinate())


class TestRefusalsAndTool(unittest.TestCase):

    def test_a_float_carrier_is_refused(self):
        carrier = list(le.carrier_of_coordinate())
        carrier[0] = 0.5
        with self.assertRaises(TypeError):
            le.separation(carrier, le.carrier_of_coordinate())

    def test_a_carrier_of_the_wrong_length_is_refused(self):
        with self.assertRaises(ValueError):
            le.separation([1, 2, 3], le.carrier_of_coordinate())

    def test_the_tool_answers_with_the_proof(self):
        result = tb.run_tool("tool layer escalation energy torque")
        self.assertTrue(result.ok, result.text)
        self.assertIn("separates at substrate", result.text)
        self.assertIn("carrying the difference: dimension, tensor_rank, "
                      "nominal_kind", result.text)
        self.assertIn("facet sum 3/8 = whole 3/8", result.text)
        self.assertEqual(result.figures["first_layer"], "substrate")
        self.assertTrue(result.figures["pythagoras_holds"])

    def test_the_tool_refuses_a_bad_query(self):
        result = tb.run_tool("tool layer escalation energy")
        self.assertFalse(result.ok)
        self.assertIn("refused:", result.text)
        result = tb.run_tool("tool layer escalation energy tuesday")
        self.assertFalse(result.ok)
        self.assertIn("refused:", result.text)

    def test_an_english_question_reaches_the_tool(self):
        self.assertEqual("tool layer escalation energy torque",
                         tb.phrase_tool(
                             "which layer separates energy from torque"))


class TestExactness(unittest.TestCase):

    def test_no_float_on_the_path(self):
        from glm_universal.reasoning import exactness
        import pathlib
        sites = exactness.module_float_sites(pathlib.Path(le.__file__))
        self.assertEqual({}, sites)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
