"""Tests for the ten cross-domain atlas witnesses of Phase 314.

*Created 17 December 2026 (Phase 314; declared in
``studies/EXACT_COMPARE_STUDY.md`` §10 before code).*
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import cross_domain_atlas as ca
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox


class AtlasReportTest(unittest.TestCase):
    def test_report_holds_all_six_marks_and_all_ten_witnesses(self) -> None:
        report = ca.atlas_report()
        self.assertTrue(report["holds"])
        self.assertEqual((report["held"], report["of"]), (6, 6))
        self.assertEqual(report["witness_count"], ca.WITNESS_COUNT)
        self.assertEqual(report["exact_count"], ca.WITNESS_COUNT)
        self.assertEqual([m["mark"] for m in report["marks"]], list(ca.MARKS))
        self.assertTrue(all(row["exact"] for row in report["witnesses"]))
        self.assertEqual([row["id"] for row in report["witnesses"]],
                         [f"CS{i}" for i in range(1, 11)])

    def test_cs1_gauss_two_paths_and_reconstruction(self) -> None:
        facts = ca.atlas_report()["facts"]["gauss"]
        self.assertEqual((facts["numerator"], facts["denominator"]),
                         (1346269, 2178309))
        self.assertEqual(facts["steps"], 30)
        self.assertEqual(facts["digits"], [1] * 29 + [2])
        self.assertEqual(facts["reconstructed"], "1346269/2178309")
        cf = ca.gauss_fraction(1346269, 2178309)
        self.assertEqual(cf, ca.gauss_euclid(1346269, 2178309))
        self.assertEqual(ca.reconstruct(cf), Fraction(1346269, 2178309))
        self.assertEqual(ca.gauss_fraction(3, 4), (1, 3))
        self.assertEqual(ca.gauss_fraction(5, 8), (1, 1, 1, 2))
        self.assertTrue(facts["small_ok"])

    def test_cs2_hilbert_solve_and_inverse(self) -> None:
        facts = ca.atlas_report()["facts"]["hilbert"]
        self.assertEqual(facts["solution"], ["1/1"] * 12)
        self.assertTrue(facts["inverse_identity"])
        self.assertEqual(ca._hilbert_solution(12), [Fraction(1)] * 12)
        self.assertTrue(ca._hilbert_inverse_identity(4))

    def test_cs3_cassini_and_cs4_dhondt(self) -> None:
        facts = ca.atlas_report()["facts"]
        self.assertEqual(facts["cassini"], {"n19": -1, "n40": 1, "n41": -1})
        self.assertEqual(facts["dhondt"], {"ties": 1000, "of": 1000})

    def test_cs5_cs6_cs8_exact_signs_and_thresholds(self) -> None:
        facts = ca.atlas_report()["facts"]
        self.assertEqual(facts["relu"]["pre"], "-1/100000000")
        self.assertEqual(facts["simplex"]["reduced_cost"], "1/1000000000")
        self.assertEqual(facts["branching"]["R0"],
                         "500000000000000001/500000000000000000")
        self.assertEqual(facts["branching"]["surv"],
                         "6/1000000000000000003")

    def test_cs7_cs9_cs10_pagerank_rotation_audio_currency(self) -> None:
        facts = ca.atlas_report()["facts"]
        pi = ca._pagerank_solution()
        self.assertEqual(len(pi), 6)
        self.assertEqual(sum(pi, Fraction(0)), Fraction(1))
        self.assertGreater(pi[2], pi[1])
        self.assertEqual(len(facts["pagerank"]["pi"]), 6)
        self.assertTrue(ca._rotation_keeps_norm(100))
        self.assertEqual(facts["rotation_audio"]["audio"], "11/1")
        self.assertEqual(facts["currency"]["amount"], "1000000/1")


class AtlasToolTest(unittest.TestCase):
    def test_tool_and_phrase_route_answer_and_refuse(self) -> None:
        self.assertEqual(ca.PHASE, 314)
        self.assertEqual(toolbox.phrase_tool(ca.PHRASE), "tool atlas")
        self.assertIsNotNone(toolbox.tool_named("atlas"))
        result = toolbox.run_tool("tool atlas")
        self.assertTrue(result.ok)
        self.assertIn("10 of 10", result.text)
        self.assertIn("6 of 6", result.text)
        self.assertEqual((result.figures.get("held"), result.figures.get("of")),
                         (6, 6))
        self.assertTrue(toolbox.run_tool("tool atlas report").ok)
        refused = toolbox.run_tool("tool atlas nonsense")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)

    def test_no_float_site_or_certain_float_division(self) -> None:
        path = Path(ca.__file__)
        self.assertEqual(exactness.module_float_sites(path), {})
        self.assertEqual(exactness.module_certain_float_divisions(path), ())


if __name__ == "__main__":
    unittest.main()
