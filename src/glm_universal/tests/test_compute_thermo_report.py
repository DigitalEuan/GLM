"""Tests for the read-only thermodynamic cost report on the PCGS example.

Created 30 December 2026 (Phase 508, temperature and computing cost).
Last altered 30 December 2026 (Phase 509): the ranking test separates the
model mapping effect from the calibration effect.  These
tests check the five-operation cost table, the temperature trajectory of the
NTT(17,4) forward example, calibration of the switch energy, the model
mapping effect on the PCGS physical ranking, and the calibration effect on
the thermo ranking.
"""

from fractions import Fraction

import pytest

from glm_universal.reasoning import compute_thermo as ct
from glm_universal.reasoning import compute_thermo_report as ctr
from glm_universal.reasoning import pcgs


@pytest.fixture(scope="module")
def got():
    return ctr.report()


class TestThePcgsExampleReport:
    def test_the_report_is_read_only_and_names_one_existing_pcgs_example(self, got):
        assert got["read_only"] is True
        assert got["example"]["name"] == "NTT(17,4) forward"
        assert got["example"]["cost_agrees"] is True
        ledger = got["example"]["ledger"]
        assert ledger["algebraic_total"] == 16
        assert ledger["info_bits"] == 17
        assert ledger == pcgs.NumberTheoreticTransform(17, 4).declared_forward_cost().as_dict()

    def test_the_operation_table_prices_all_five_operations_exactly(self, got):
        baseline = got["operation_costs"]["baseline"]
        assert [row["operation"] for row in baseline] == list(ct.OPERATIONS)
        for row in baseline:
            assert int(row["switch_units"]) >= 1
            assert Fraction(row["heat_J"]) > 0
            assert Fraction(row["landauer_heat_J"]) >= 0
            assert Fraction(row["switch_heat_J"]) > 0
            assert Fraction(row["heat_J"]) == (
                Fraction(row["landauer_heat_J"]) + Fraction(row["switch_heat_J"])
            )
            assert Fraction(row["temperature_after_K"]) == (
                Fraction(row["temperature_before_K"])
                + Fraction(row["temperature_rise_K"])
            )
            assert Fraction(row["temperature_after_K"]) > Fraction(row["temperature_before_K"])
        by_name = {row["operation"]: row for row in baseline}
        for name in (ct.READ, ct.XOR, ct.REFUSE):
            assert Fraction(by_name[name]["landauer_heat_J"]) == 0
            assert Fraction(by_name[name]["heat_J"]) > 0
        for name in (ct.WRITE, ct.ERASE):
            assert Fraction(by_name[name]["landauer_heat_J"]) > 0
            assert by_name[name]["erased_bits"] == 1
        assert by_name[ct.REFUSE]["switch_units"] == 1

    def test_calibration_changes_the_table_costs_but_not_their_shape(self, got):
        calibration = got["calibration"]
        baseline = Fraction(calibration["baseline_switch_energy_J"])
        calibrated = Fraction(calibration["calibrated_switch_energy_J"])
        assert calibration["note"]
        assert calibrated == ctr.calibrated_switch_energy()
        assert calibrated != baseline
        assert calibrated > 0
        rows_baseline = got["operation_costs"]["baseline"]
        rows_calibrated = got["operation_costs"]["calibrated"]
        assert len(rows_baseline) == len(rows_calibrated) == 5
        for before, after in zip(rows_baseline, rows_calibrated):
            assert before["operation"] == after["operation"]
            assert before["erased_bits"] == after["erased_bits"]
            assert before["switch_units"] == after["switch_units"]
            assert Fraction(after["landauer_heat_J"]) == Fraction(
                before["landauer_heat_J"])
            assert Fraction(after["switch_heat_J"]) == Fraction(
                before["switch_heat_J"]) * calibrated / baseline
            assert Fraction(after["heat_J"]) == (
                Fraction(after["landauer_heat_J"])
                + Fraction(after["switch_heat_J"]))
            assert Fraction(after["temperature_rise_K"]) == (
                Fraction(after["heat_J"]) / ctr.HEAT_CAPACITY_J_PER_K)

    def test_the_calibration_measurement_is_solved_exactly(self, got):
        calibration = got["calibration"]
        measured = Fraction(calibration["measured_heat_J"])
        floor = 8 * ct.landauer_per_bit(Fraction(calibration["temperature_K"]))
        recovered = Fraction(calibration["calibrated_switch_energy_J"])
        assert measured == floor + 8 * recovered
        below = Fraction(0)
        with pytest.raises(ValueError, match="below the Landauer floor"):
            ct.calibrate_hardware(
                ctr.baseline_hardware(), below, ct.ERASE, bits=8)
        with pytest.raises(ValueError, match="below the Landauer floor"):
            ctr.report(measured_heat=below)

    def test_the_temperature_trajectory_rises_exactly(self, got):
        trajectory = got["temperature_trajectory"]
        assert trajectory["operations"] == 17
        assert trajectory["erased_bits"] == 17
        assert len(trajectory["rows"]) == 17
        previous = Fraction(trajectory["initial_temperature_K"])
        total = Fraction(0)
        for step, row in enumerate(trajectory["rows"], start=1):
            assert row["step"] == step
            assert Fraction(row["heat_J"]) > 0
            assert Fraction(row["landauer_heat_J"]) >= 0
            assert Fraction(row["temperature_before_K"]) == previous
            assert Fraction(row["temperature_after_K"]) > previous
            assert Fraction(row["temperature_after_K"]) == (
                previous + Fraction(row["temperature_rise_K"])
            )
            assert Fraction(row["temperature_rise_K"]) == (
                Fraction(row["heat_J"]) / ctr.HEAT_CAPACITY_J_PER_K
            )
            assert row["operation"] == (
                ct.WRITE if step <= 16 else ct.ERASE)
            previous = Fraction(row["temperature_after_K"])
            total += Fraction(row["heat_J"])
        assert Fraction(trajectory["heat_J"]) == total
        assert Fraction(trajectory["final_temperature_K"]) == previous
        assert Fraction(trajectory["max_temperature_K"]) == previous
        assert Fraction(trajectory["temperature_rise_K"]) == (
            previous - Fraction(trajectory["initial_temperature_K"])
        )

    def test_the_model_mapping_changes_the_pcgs_ranking_and_calibration_does_not(self, got):
        ranking = got["ranking"]
        mapping_order = [
            "NTT(17,4) forward",
            "RM(1,4) encode",
            "NTT(17,4) inverse",
            "sparse stencil n=8",
        ]
        assert ranking["pcgs_physical_ranking"] == [
            "RM(1,4) encode",
            "NTT(17,4) forward",
            "NTT(17,4) inverse",
            "sparse stencil n=8",
        ]
        assert ranking["thermo_baseline_ranking"] == mapping_order
        assert ranking["thermo_calibrated_ranking"] == mapping_order
        assert ranking["model_mapping_changes_pcgs_ranking"] is True
        assert ranking["calibration_changes_thermo_ranking"] is False
        assert "calibrated_changes_pcgs_ranking" not in ranking
        assert "mapping" in ranking["note"].lower()
        assert "calibration" in ranking["note"].lower()
        rows = {row["example"]: row for row in ranking["rows"]}
        assert Fraction(rows["RM(1,4) encode"]["pcgs_physical_J"]) < Fraction(
            rows["NTT(17,4) forward"]["pcgs_physical_J"])
        assert Fraction(rows["NTT(17,4) forward"]["thermo_baseline_J"]) < Fraction(
            rows["RM(1,4) encode"]["thermo_baseline_J"])
        assert Fraction(rows["NTT(17,4) forward"]["thermo_calibrated_J"]) < Fraction(
            rows["RM(1,4) encode"]["thermo_calibrated_J"])
        assert Fraction(rows["NTT(17,4) forward"]["thermo_calibrated_J"]) > Fraction(
            rows["NTT(17,4) forward"]["thermo_baseline_J"])
        assert all(Fraction(row["thermo_baseline_J"]) > 0 for row in rows.values())
        assert all(Fraction(row["thermo_calibrated_J"]) > 0 for row in rows.values())
        rm_ops = {item["operation"]: item for item in rows["RM(1,4) encode"]["schedule"]}
        ntt_ops = {item["operation"]: item for item in rows["NTT(17,4) forward"]["schedule"]}
        assert rm_ops["erase"] == {"operation": "erase", "operations": 1, "bits": 16}
        assert rm_ops["xor"] == {"operation": "xor", "operations": 5, "bits": 5}
        assert ntt_ops["write"] == {"operation": "write", "operations": 16, "bits": 16}
        assert ntt_ops["erase"] == {"operation": "erase", "operations": 1, "bits": 1}

    def test_the_report_is_json_ready_and_uses_only_exact_values(self, got):
        import json
        text = json.dumps(got, sort_keys=True)
        assert json.loads(text) == got
        assert "NTT(17,4) forward" in text

        def no_floats(value):
            if isinstance(value, dict):
                return all(no_floats(item) for item in value.values())
            if isinstance(value, list):
                return all(no_floats(item) for item in value)
            return not isinstance(value, float)

        assert no_floats(got)
        calibration = got["calibration"]
        assert Fraction(calibration["calibrated_switch_energy_J"]) == (
            ctr.calibrated_switch_energy())
        assert isinstance(ctr.calibrated_switch_energy(), Fraction)
