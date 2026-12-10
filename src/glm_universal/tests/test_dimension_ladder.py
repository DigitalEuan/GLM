"""Tests for ``glm_universal.reasoning.dimension_ladder``.

*Created 5 December 2026 (the intake round: the dimension ladder absorbed).*

What is held to: the stored table reproduces itself exactly from
``(centres, mu, det)``; the gain identity and the power-of-two rungs are exact;
the ties and the non-monotonicity are the table's; the proved sets are the
literature's and nothing more; the bridge is a bijection both ways on the
enumerated box; and a perturbed table makes each check refuse (a check that
cannot fail is not a measurement).
"""
from fractions import Fraction
import json
import unittest

from glm_universal.reasoning import dimension_ladder as dl


class TheTableTest(unittest.TestCase):
    def test_every_dimension_one_to_twenty_four_is_present_once(self):
        self.assertEqual(sorted(dl.LADDER), list(range(1, 25)))
        self.assertEqual(len(dl.ROWS), 24)

    def test_the_classic_densities_are_exact(self):
        F = Fraction
        want = {1: F(1, 4), 2: F(1, 12), 3: F(1, 32), 4: F(1, 64),
                8: F(1, 256), 16: F(1, 256), 24: F(1)}
        for n, q in want.items():
            self.assertEqual(dl.delta_squared(n), q, n)
            self.assertIsInstance(dl.delta_squared(n), Fraction)

    def test_the_gains_over_the_grid_are_exact(self):
        F = Fraction
        self.assertEqual(dl.gain_squared(2), F(4, 3))
        self.assertEqual(dl.gain_squared(3), F(2))
        self.assertEqual(dl.gain_squared(4), F(4))
        self.assertEqual(dl.gain_squared(8), F(256))
        self.assertEqual(dl.gain_squared(24), F(2) ** 48)
        self.assertEqual(dl.gain_squared(12), F(2) ** 24 / F(3) ** 6)

    def test_the_kissing_numbers_are_the_classical_ones(self):
        want = {2: 6, 3: 12, 4: 24, 5: 40, 6: 72, 7: 126, 8: 240,
                16: 4320, 24: 196560}
        for n, k in want.items():
            self.assertEqual(dl.LADDER[n].kissing, k, n)

    def test_an_unknown_dimension_is_refused(self):
        with self.assertRaises(KeyError):
            dl.delta_squared(25)


class TheChecksTest(unittest.TestCase):
    def test_the_determinant_identity_holds_on_eighteen_rows(self):
        self.assertEqual(dl.check_determinants(), 18)

    def test_the_gain_identity_holds_and_the_powers_are_exact(self):
        report = dl.check_gains()
        self.assertEqual(report["rows"], 24)
        self.assertEqual(report["powers"]["8"], "256")
        self.assertEqual(report["powers"]["16"], str(Fraction(2) ** 24))
        self.assertEqual(report["powers"]["24"], str(Fraction(2) ** 48))
        self.assertEqual(report["spans"]["8->16"], str(Fraction(2) ** 16))
        self.assertEqual(report["spans"]["16->24"], str(Fraction(2) ** 24))

    def test_eight_sixteen_and_seventeen_tie_and_leech_is_sixteen_e8(self):
        ties = dl.check_ties()
        self.assertEqual(ties["tie_8_16_17"], "1/256")
        self.assertEqual(ties["leech_over_e8"], "256")

    def test_the_record_density_is_not_monotone(self):
        ties = dl.check_ties()
        self.assertEqual(ties["tie_11_13"], "81/65536")
        self.assertNotEqual(ties["twelve_over_thirteen"], "1")

    def test_the_proved_sets_are_the_literature_s(self):
        dims = dl.check_dimensions()
        self.assertEqual(dims["proved_packing"], [1, 2, 3, 8, 24])
        self.assertEqual(dims["proved_lattice"], [1, 2, 3, 4, 5, 6, 7, 8, 24])
        self.assertEqual(dims["open_packing"], 19)
        self.assertEqual(dims["proved_lattice_count"], 9)
        self.assertEqual(dims["open_lattice"], 15)
        self.assertEqual(dims["not_the_laminated_rung"],
                         [10, 11, 12, 13, 18, 19, 20, 21, 22, 23])

    def test_the_two_densities_this_package_can_compute_twice_agree(self):
        self.assertEqual(dl.check_cross_module(), {"8": "1/256", "24": "1"})


class TheBridgeTest(unittest.TestCase):
    def test_the_layers_have_the_classical_shells(self):
        bridge = dl.check_bridge()
        self.assertEqual(bridge["shells"]["L  (A2 layer)"], [2, 6])
        self.assertEqual(bridge["shells"]["D2 (square)"], [2, 4])
        self.assertEqual(bridge["shells"]["D3 (FCC)"], [2, 12])
        self.assertEqual(bridge["shells"]["D4"], [2, 24])
        self.assertEqual(bridge["shells"]["D5"], [2, 40])

    def test_the_section_ratio_and_the_cell_accounting_are_exact(self):
        bridge = dl.check_bridge()
        self.assertEqual(bridge["section_ratio"], "4/3")
        self.assertEqual(bridge["densities"]["L"], "1/12")
        self.assertEqual(bridge["densities"]["D2"], "1/16")
        self.assertEqual(bridge["cell_accounting"], "3 * 4/3 = 4")

    def test_the_bijections_hold_both_ways_on_the_box(self):
        points = dl.check_bridge()["bijection_points"]
        self.assertEqual(points, {"D3": 171, "D4": 1201, "D5": 8403})

    def test_the_maps_refuse_points_outside_their_sets(self):
        with self.assertRaises(ValueError):
            dl.phi3((1, 0, 0))              # sum 1 is odd: not in D3
        with self.assertRaises(ValueError):
            dl.phi3_inv((1, 0, 0), 0)       # not in the layer
        with self.assertRaises(ValueError):
            dl.psi_inv((1, 0, 0), 4)        # odd sum: not in D3

    def test_the_gram_determinants_are_integers(self):
        self.assertEqual(dl._gram_det(dl._BASES["L"]), 3)
        self.assertEqual(dl._gram_det(dl._BASES["D3"]), 4)


class TheControlsTest(unittest.TestCase):
    def test_every_perturbation_is_refused_by_its_check(self):
        controls = dl.perturbations()
        self.assertEqual(len(controls), 3)
        for control in controls:
            self.assertTrue(control["refused"], control["control"])
            self.assertNotIn("accepted", control["why"])

    def test_a_swapped_pair_really_breaks_the_tie_check(self):
        swapped = dict(dl.LADDER)
        a, b = dl.LADDER[12], dl.LADDER[13]
        swapped[12] = dl.Rung(**{**a.__dict__,
                                 "delta_squared": b.delta_squared})
        swapped[13] = dl.Rung(**{**b.__dict__,
                                 "delta_squared": a.delta_squared})
        with self.assertRaises(AssertionError):
            dl.check_ties(swapped)

    def test_a_proved_packing_that_is_not_proved_is_refused(self):
        invented = dict(dl.LADDER)
        nine = dl.LADDER[9]
        invented[9] = dl.Rung(**{**nine.__dict__, "packing_proved": True})
        with self.assertRaises(AssertionError):
            dl.check_dimensions(invented)

    def test_a_wrong_determinant_is_refused(self):
        wrong = dict(dl.LADDER)
        twelve = dl.LADDER[12]
        wrong[12] = dl.Rung(**{**twelve.__dict__, "det": Fraction(727)})
        with self.assertRaises(AssertionError):
            dl.check_determinants(wrong)


class TheReportTest(unittest.TestCase):
    def test_the_report_passes_and_is_json_serialisable(self):
        report = dl.ladder_report()
        self.assertTrue(report["ok"])
        self.assertEqual(report["determinants"], 18)
        self.assertEqual(len(report["rows"]), 24)
        json.dumps(report)

    def test_the_report_carries_no_float(self):
        def walk(value, where="root"):
            if isinstance(value, float):
                self.fail(f"a float at {where}: {value!r}")
            if isinstance(value, dict):
                for key, item in value.items():
                    walk(item, f"{where}.{key}")
            elif isinstance(value, list):
                for i, item in enumerate(value):
                    walk(item, f"{where}[{i}]")
        walk(dl.ladder_report())
        walk(dl.check_bridge())
        walk(dl.check_gains())

    def test_the_text_says_what_the_checks_said(self):
        text = dl.describe()
        self.assertIn("determinant identities  18 rows", text)
        self.assertIn("(111)/(001) = 4/3", text)
        self.assertIn("3 * 4/3 = 4", text)
        self.assertIn("the record is not Lambda_n in [10, 11, 12, 13,", text)
        self.assertEqual(len([line for line in text.splitlines()
                              if line[:3].strip().isdigit()]), 24)

    def test_the_describe_lists_every_perturbation_as_refused(self):
        lines = [line for line in dl.describe().splitlines()
                 if line.startswith("control")]
        self.assertEqual(len(lines), 3)
        for line in lines:
            self.assertIn("refused", line)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
