"""Tests for the Lean derivation certificates (``reasoning/derivation_certificates``).

`BUILD_ORDER.md` #4, Phase 294: the benchmark is declared before it is measured
(D13).  Two substrate-touching derives have Lean certificates in
``src/lean/RequestProject/GLM/Derivation/``:

* **squared distance** -- ``Geometry.lean``: 3 declared theorems;
* **layer escalation** -- ``LayerEscalation.lean``: 7 declared theorems.

The bar is 10 of 10 declared theorems present in their ``GLM.Derivation``
namespace, 0 wrong, both files free of ``sorry`` and ``axiom``, and both
imported by ``AxiomAuditAll.lean``.  The Python derives are checked against the
stated laws too: the geometry answers match the squared-distance identity and
the layer instrument's facet sums match the facet-sum law.  The report never
claims Lean verification: ``lake build`` is the owner's step and is named as
not run here.

*Created 15 December 2026 (Phase 294; ``BUILD_ORDER.md`` #4 -- Lean-checked
derivation certificates for substrate-touching derives).*
"""
from __future__ import annotations

import pathlib
import unittest
from fractions import Fraction

from glm_universal import lean_check
from glm_universal.constants import LEAN_AUDIT_FILE, LEAN_GLM_DIR
from glm_universal.reasoning import derivation_certificates as dc
from glm_universal.reasoning import derivation_planner as dp
from glm_universal.reasoning import layer_escalation as le


class TestDeclaredCertificates(unittest.TestCase):

    def test_the_declared_certificates_meet_the_bar(self):
        report = dc.certificate_report()
        self.assertEqual(report["certificates"], 2)
        self.assertEqual(report["theorems"], 10)
        self.assertEqual(report["exact"], 2)
        self.assertEqual(report["wrong"], 0)
        self.assertTrue(report["holds"])
        self.assertFalse(report["built"])

    def test_every_declared_theorem_is_present_and_audited(self):
        for row in dc.certificate_report()["rows"]:
            self.assertTrue(row["exists"], row["derive"])
            self.assertEqual(row["missing"], [], row["derive"])
            self.assertEqual(row["declared"], row["expected"], row["derive"])
            self.assertFalse(row["sorry"], row["derive"])
            self.assertFalse(row["axiom"], row["derive"])
            self.assertFalse(row["unproved"], row["derive"])
            self.assertTrue(row["audited"], row["derive"])

    def test_the_audit_file_imports_both_modules(self):
        imports = {name for name, _public
                   in lean_check.parse_file(LEAN_AUDIT_FILE).imports}
        for cert in dc.CERTIFICATES:
            self.assertIn(cert.module, imports)

    def test_the_lean_tree_has_no_static_error(self):
        got = lean_check.check_tree()
        self.assertTrue(got.ok, got.errors[:3])

    def test_each_file_is_dated_and_names_its_namespace(self):
        for cert in dc.CERTIFICATES:
            path = LEAN_GLM_DIR / cert.path
            text = path.read_text(encoding="utf-8")
            self.assertIn("Created 15 December 2026", text)
            self.assertIn("namespace GLM.Derivation", text)
            for word in ("sorry", "admit", "native_decide"):
                self.assertNotIn(word, text, f"{cert.path}: {word}")
            self.assertNotIn("axiom ", text, cert.path)

    def test_statement_texts_keep_the_laws_they_certify(self):
        geometry = (LEAN_GLM_DIR / "Derivation/Geometry.lean").read_text(
            encoding="utf-8")
        for phrase in (
            "def sqDist {n : Nat} (p q : Fin n → ℚ)",
            "0 ≤ sqDist p q",
            "sqDist p q = sqDist q p",
            "sqDist p q = 0 ↔ p = q",
        ):
            self.assertIn(phrase, geometry)
        layers = (LEAN_GLM_DIR / "Derivation/LayerEscalation.lean").read_text(
            encoding="utf-8")
        for phrase in (
            "0 ≤ normSq (proj f u - proj f v)",
            "0 ≤ normSq v",
            "normSq v = 0 ↔ v = 0",
            "(∑ f : Facet, normSq (proj f u - proj f v)) = normSq (u - v)",
            "(∑ f : Facet, normSq (proj f u - proj f v)) = 0 ↔ u = v",
            "∃ f : Facet, normSq (proj f u - proj f v) ≠ 0",
            "L.Indist u v",
        ):
            self.assertIn(phrase, layers)

    def test_the_geometry_certificate_matches_the_planned_answer(self):
        got = dp.plan_declared(
            "coordinate a1=0 -; coordinate a2=3 -; coordinate b1=4 -; "
            "coordinate b2=0 - at what is the squared distance from a to b?")
        self.assertTrue(got["ok"])
        self.assertEqual(got["answer"], "25")
        points = ([Fraction(0), Fraction(3)], [Fraction(4), Fraction(0)])
        direct = sum((p - q) * (p - q)
                     for p, q in zip(points[0], points[1]))
        self.assertEqual(direct, Fraction(got["value"]))
        cert = got["certificate"]
        self.assertEqual(cert["module"], "RequestProject.GLM.Derivation.Geometry")
        self.assertIn("sqDist_eq_zero_iff", cert["theorems"])
        equal = dp.plan_declared(
            "coordinate a1=1/3 -; coordinate a2=2 -; coordinate b1=1/3 -; "
            "coordinate b2=2 - at what is the squared distance from a to b?")
        self.assertTrue(equal["ok"])
        self.assertEqual(equal["answer"], "0")

    def test_the_layer_certificate_matches_the_instrument(self):
        a = le.carrier_of_coordinate(0, 2)
        b = le.carrier_of_coordinate()
        got = le.separation(a, b)
        self.assertTrue(got["pythagoras_holds"])
        self.assertEqual(got["facet_sum"], got["whole"])
        self.assertTrue(got["separated"])
        self.assertTrue(any(value != 0 for value in got["facets"].values()))
        equal = le.separation(a, a)
        self.assertFalse(equal["separated"])
        self.assertEqual(equal["facet_sum"], Fraction(0))
        self.assertTrue(all(value == 0 for value in equal["facets"].values()))
        self.assertEqual(
            got["certificate"]["module"],
            "RequestProject.GLM.Derivation.LayerEscalation")
        self.assertIn("facet_separates_of_ne",
                      got["certificate"]["theorems"])
        self.assertIn("no_layer_separates_of_eq",
                      equal["certificate"]["theorems"])

    def test_a_missing_declaration_is_not_counted(self):
        missing = dc.Certificate(
            derive="absent", law="absent",
            module="RequestProject.GLM.Derivation.Absent",
            path="Derivation/Absent.lean",
            theorems=("absent_theorem",),
            says="nothing")
        row = dc._row(missing)
        self.assertFalse(row["exists"])
        self.assertFalse(row["ok"])
        self.assertEqual(row["missing"], ["absent_theorem"])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
