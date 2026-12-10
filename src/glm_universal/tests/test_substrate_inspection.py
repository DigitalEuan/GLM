"""Tests for the substrate inspection ported from ``glm_vision_experiments_v14``."""

from __future__ import annotations

import unittest

from glm_universal.reasoning import substrate_inspection as si


class SubstrateInspectionTest(unittest.TestCase):
    def test_every_declared_kind_is_inspected(self) -> None:
        for kind in si.KINDS:
            item = si.inspect_all()[si.KINDS.index(kind)]
            self.assertTrue(item.description)
            self.assertTrue(item.imagined)
            self.assertTrue(item.checked)
            self.assertTrue(item.narrative)

    def test_the_carrier_is_the_codecs_own_layout(self) -> None:
        for item in si.inspect_all():
            self.assertIn("24 coords (yes)", item.checked, item.target)

    def test_the_two_substituted_kinds_say_so(self) -> None:
        """The constructors the package lost are named, not hidden."""
        day = si.inspect_meaning("calendar_day", 20701)
        self.assertIn("no longer has a `calendar_day` constructor", day.description)
        mask = si.inspect_meaning("modulator_target", 0x5A5A5A)
        self.assertIn("no longer has a `modulator_target` constructor", mask.description)

    def test_the_mask_weight_is_counted(self) -> None:
        mask = 0x5A5A5A
        item = si.inspect_meaning("modulator_target", mask)
        self.assertIn(f"Hamming weight {bin(mask).count('1')}", item.description)
        self.assertIn("delta-sigma", item.checked)

    def test_an_unknown_kind_says_so(self) -> None:
        item = si.inspect_meaning("thermodynamic")
        self.assertIn("unknown kind", item.description)
        self.assertIn("not inspected", item.checked)

    def test_the_report_names_every_target(self) -> None:
        text = si.report()
        for item in si.inspect_all():
            self.assertIn(item.target, text)

    def test_an_inspection_serialises(self) -> None:
        d = si.inspect_meaning("number", 42).as_dict()
        self.assertEqual(sorted(d), ["checked", "description", "imagined", "narrative", "target"])


if __name__ == "__main__":
    unittest.main()
