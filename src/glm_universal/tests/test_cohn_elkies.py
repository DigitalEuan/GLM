"""Tests for the phantom-hunt certificate audit (``reasoning/cohn_elkies.py``).

The marks H1-H8 and the controls are declared in ``DIMENSIONS_CERTIFICATE_STUDY``
§3-§4 before the audit code: the folder read, the exact engine rebuilt, the five
stored rational certificates, the parity law, the E8 shell counts, the controls
and refusals, the classification of the folder's claims, and ``tool cohn elkies``
with its English routes.

*Created 20 December 2026 (Phase 406).*
"""
from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import cohn_elkies as CE
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb


class TestMarksAndCertificates(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = CE.audit()
        self.assertEqual(CE.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(CE.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_five_stored_certificates_verify_exactly(self):
        report = CE.audit()
        self.assertEqual(report["dims"], [1, 2, 3, 4, 8])
        for d in report["dims"]:
            cert = report["certificates"][d]
            self.assertTrue(cert["ok"], (d, cert["checks"]))
            self.assertEqual(cert["checks"], {k: True for k in cert["checks"]})
        self.assertEqual(report["degrees"],
                         {"1": 17, "2": 13, "3": 11, "4": 11, "8": 11})
        self.assertEqual(
            report["certificates"][1]["bound_decimal_40"],
            "0.5501129521326115233398278170814521677134")
        self.assertEqual(
            report["certificates"][8]["bound_decimal_40"],
            "0.2713377734826903633082345310882526974884")


class TestExactEngine(unittest.TestCase):

    def test_five_gate_zero_and_seven_gate_d_tests_reproduce(self):
        got = CE.engine_self_tests()
        self.assertEqual(len(got), 12)
        self.assertTrue(all(got.values()), got)

    def test_laguerre_basis_and_round_trip(self):
        F = Fraction
        self.assertEqual(CE.laguerre_coeffs(1, F(3)), [F(4), F(-1)])
        self.assertEqual(CE.laguerre_coeffs(2, F(3)),
                         [F(10), F(-5), F(1, 2)])
        self.assertEqual(CE.laguerre_coeffs(1, F(-1, 2)),
                         [F(1, 2), F(-1)])
        u = [F(7 * k + 3, k + 5) for k in range(1)]
        # round trip on a small polynomial
        p = [F(-6), F(11), F(-6), F(1)]
        alpha = F(1, 2)
        self.assertEqual(CE.from_laguerre(CE.to_laguerre(p, alpha), alpha), p)

    def test_sturm_counts_and_multiplicity(self):
        F = Fraction
        p = [F(-6), F(11), F(-6), F(1)]          # (t-1)(t-2)(t-3)
        self.assertEqual(CE.count_roots_open(p, F(0), F(10)), 3)
        self.assertEqual(CE.count_roots_open(p, F(3, 2), F(5, 2)), 1)
        self.assertEqual(CE.count_roots_open(p, F(4)), 0)
        q = CE.pmul(CE.pmul([F(-3), F(1)], [F(-3), F(1)]), [F(-5), F(1)])
        self.assertEqual(CE.multiplicity(q, F(3)), (2, F(-2)))
        self.assertEqual(CE.multiplicity(q, F(5))[0], 1)


class TestCertificateStructure(unittest.TestCase):

    def test_laguerre_identity_and_halfline_signs(self):
        F = Fraction
        for d in CE.DIMS:
            raw = CE.load_certificate(d)
            alpha = F(d, 2) - 1
            a = [F(s) for s in raw["U_laguerre"]]
            U = [F(s) for s in raw["U_monomial"]]
            V = [F(s) for s in raw["V_monomial"]]
            T_p = F(raw["T_p"])
            omegas = [F(s) for s in raw["omegas"]]
            self.assertEqual(CE.from_laguerre(a, alpha), U)
            self.assertEqual(
                CE.from_laguerre([F((-1) ** j) * aj for j, aj in enumerate(a)],
                                 alpha), V)
            self.assertEqual(CE.peval(U, F(0)), 1)
            self.assertNotEqual(CE.peval(V, F(0)), 0)
            self.assertTrue(CE.peval(V, F(0)) > 0)
            self.assertTrue(CE.certify_u(U, T_p, int(raw["kappa"])), d)
            self.assertTrue(CE.certify_v(V, omegas), d)

    def test_bound_square_and_decimal_are_exact(self):
        F = Fraction
        for d in CE.DIMS:
            raw = CE.load_certificate(d)
            beta = F(raw["beta"])
            V0 = F(raw["V0"])
            B = F(raw["bound_square_exact"])
            self.assertEqual(beta ** d / (V0 ** 2), B)
            self.assertEqual(CE.peval(
                [F(s) for s in raw["V_monomial"]], F(0)), V0)
            dec = str(raw["bound_decimal_40"])
            D = F(dec)
            places = len(dec.split(".")[1])
            half = F(1, 2 * 10 ** places)
            self.assertTrue((D - half) ** 2 < B < (D + half) ** 2, d)

    def test_parity_identity_and_odd_degree(self):
        F = Fraction
        report = CE.audit()
        self.assertTrue(report["parity"]["identity_all"])
        self.assertTrue(report["parity"]["all_odd"])
        for d in CE.DIMS:
            raw = CE.load_certificate(d)
            m = int(raw["m"])
            U = [F(s) for s in raw["U_monomial"]]
            V = [F(s) for s in raw["V_monomial"]]
            self.assertEqual(V[-1], F((-1) ** m) * U[-1])
            self.assertTrue(U[-1] < 0 and V[-1] > 0 and m % 2 == 1)
        # an even degree breaks both the leading-coefficient identity and the sign
        bad = dict(CE.load_certificate(2))
        bad["m"] = 12
        checked = CE.verify_certificate(bad)
        self.assertFalse(checked["checks"]["lc_ratio"])
        self.assertFalse(checked["checks"]["lc_sign_parity"])


class TestE8ShellsAndTripwire(unittest.TestCase):

    def test_e8_shells_by_direct_enumeration(self):
        shells = CE.e8_shells(6)
        self.assertEqual(shells, {2: 240, 4: 2160, 6: 6720,
                                  8: 17520, 10: 30240, 12: 60480})
        self.assertEqual(shells, {2 * n: 240 * CE.sigma3(n)
                                  for n in range(1, 7)})
        report = CE.audit()
        self.assertTrue(report["e8"]["match"])
        self.assertTrue(report["e8"]["log_match"])
        self.assertEqual(report["e8"]["log"] and
                         {int(k): v for k, v in report["e8"]["log"].items()},
                         shells)

    def test_exact_tripwire_above_achieved_density(self):
        report = CE.audit()
        self.assertTrue(all(report["tripwire"].values()))
        self.assertEqual(CE.ACHIEVED_CENTRE_SQUARE[1], Fraction(1, 4))
        self.assertEqual(CE.ACHIEVED_CENTRE_SQUARE[2], Fraction(1, 12))
        self.assertEqual(CE.ACHIEVED_CENTRE_SQUARE[8], Fraction(1, 256))
        for d in CE.DIMS:
            raw = CE.load_certificate(d)
            self.assertTrue(Fraction(raw["bound_square_exact"])
                            > CE.ACHIEVED_CENTRE_SQUARE[d])


class TestControlsAndTool(unittest.TestCase):

    def test_four_perturbations_refused_and_folder_helper_refuses(self):
        report = CE.audit()
        controls = report["controls"]
        self.assertTrue(controls["perturbations_refused"])
        for name in ("changed_T_p", "changed_omega", "negated_V",
                     "dropped_double_factor"):
            self.assertTrue(controls["perturbations"][name]["refused"], name)
        self.assertTrue(controls["synthetic_ok"])
        self.assertTrue(controls["synthetic"]["good_u_accepted"])
        self.assertTrue(controls["synthetic"]["bad_u_refused"])
        self.assertTrue(controls["synthetic"]["good_v_accepted"])
        self.assertTrue(controls["synthetic"]["bad_v_refused"])
        self.assertTrue(controls["folder_dual_helper_refuses"])
        self.assertFalse(any(controls["folder_dual_accepts"].values()))

    def test_no_float_site(self):
        self.assertEqual(exactness.module_float_sites(Path(CE.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool cohn elkies")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("cohn elkies: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["degrees"],
                         {"1": 17, "2": 13, "3": 11, "4": 11, "8": 11})
        self.assertTrue(got.figures["all certified"])
        self.assertTrue(got.figures["E8 shell match"])
        one = tb.run_tool("tool cohn elkies 2")
        self.assertTrue(one.ok, one.text)
        self.assertIn("dimension 2: certificate verified", one.text)
        self.assertEqual(one.figures["degree"], 13)
        refused = tb.run_tool("tool cohn elkies 5")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        self.assertEqual(tb.phrase_tool(
            "what is the cohn elkies bound of dimension 2"),
            "tool cohn elkies 2")
        self.assertEqual(tb.phrase_tool("show the cohn elkies certificates"),
                         "tool cohn elkies")
        route = tb.phrase_tool("what is the cohn elkies bound of dimension 2")
        self.assertTrue(tb.run_tool(route).ok)


if __name__ == "__main__":
    unittest.main()
