"""Tests for the exact thermodynamic cost model of computing operations.

Created 30 December 2026 (Phase 507, temperature and computing cost).
Last altered 30 December 2026 (Phase 510): adds operation-specific switch
energies and per-operation calibration.  These tests check the
temperature-change law, the Landauer floor as temperature changes, a positive
cost for Read, Write, Erase, XOR and Refuse, the dynamic switch-energy
feedback, and calibration against a measured heat.
"""

from fractions import Fraction

import pytest

from glm_universal.reasoning import compute_thermo as ct
from glm_universal.reasoning.pcgs import PhysicalCostLayer


def simple_hardware(**changed):
    """A small exact model for checking the arithmetic by hand."""
    values = dict(
        temperature=Fraction(300),
        heat_capacity=Fraction(1, 100),
        switch_energy=Fraction(1, 10),
        dynamic_per_kelvin=Fraction(1, 100),
        reference_temperature=Fraction(300),
    )
    values.update(changed)
    return ct.Hardware(**values)


class TestTemperatureChangeLaws:
    def test_heat_capacity_is_mass_times_specific_heat(self):
        assert ct.heat_capacity(2, 10) == 20
        assert ct.heat_capacity(Fraction(1, 2), 10) == 5

    def test_temperature_change_is_heat_over_capacity(self):
        assert ct.temperature_change(300, 2, 10) == 15
        assert ct.temperature_change(Fraction(1, 2), Fraction(1, 2), 10) == Fraction(1, 10)
        assert ct.heat_for_change(2, 10, 15) == 300

    def test_zero_heat_capacity_is_refused(self):
        with pytest.raises(ValueError, match="heat capacity is zero"):
            ct.temperature_change(300, 0, 10)
        with pytest.raises(ValueError, match="heat capacity is zero"):
            ct.temperature_change(300, 2, 0)

    def test_negative_inputs_and_floats_are_refused(self):
        with pytest.raises(ValueError):
            ct.heat_capacity(-1, 10)
        with pytest.raises(ValueError):
            ct.heat_capacity(1, -10)
        with pytest.raises(TypeError):
            ct.temperature_change(1.5, 1, 1)


class TestLandauerAndOperationCosts:
    def test_landauer_per_bit_matches_pcgs_at_room_temperature(self):
        assert ct.landauer_per_bit() == PhysicalCostLayer.landauer_per_bit()

    def test_landauer_per_bit_scales_exactly_with_temperature(self):
        cold = ct.landauer_per_bit(300)
        hot = ct.landauer_per_bit(600)
        assert hot == 2 * cold
        assert isinstance(hot, Fraction)
        with pytest.raises(ValueError):
            ct.landauer_per_bit(0)

    def test_read_xor_and_refuse_erase_nothing_but_still_cost(self):
        table = ct.cost_table(simple_hardware(dynamic_per_kelvin=0))
        for name in (ct.READ, ct.XOR, ct.REFUSE):
            row = table[name]
            assert row["erased_bits"] == 0
            assert row["landauer_heat"] == 0
            assert row["switch_heat"] > 0
            assert row["heat"] > 0
        assert table[ct.REFUSE]["switch_units"] == 1
        assert table[ct.READ]["switch_units"] == 1
        assert table[ct.XOR]["switch_units"] == 1

    def test_write_and_erase_erase_bits_and_pay_both_costs(self):
        table = ct.cost_table(simple_hardware(dynamic_per_kelvin=0), bits=8)
        for name in (ct.WRITE, ct.ERASE):
            row = table[name]
            assert row["erased_bits"] == 8
            assert row["landauer_heat"] == 8 * ct.landauer_per_bit(300)
            assert row["switch_heat"] == 8 * Fraction(1, 10)
            assert row["heat"] == row["landauer_heat"] + row["switch_heat"]

    def test_write_of_unchanged_bits_erases_nothing_but_still_switches(self):
        row = ct.operation_cost(
            simple_hardware(dynamic_per_kelvin=0), ct.WRITE, bits=8,
            changed_bits=0)
        assert row["erased_bits"] == 0
        assert row["landauer_heat"] == 0
        assert row["switch_heat"] > 0
        assert row["heat"] > 0

    def test_every_operation_has_a_positive_cost_with_pcgs_constants(self):
        hardware = ct.Hardware()
        table = ct.cost_table(hardware, bits=1)
        assert set(table) == set(ct.OPERATIONS)
        for name in ct.OPERATIONS:
            assert table[name]["heat"] > 0
            assert isinstance(table[name]["heat"], Fraction)


class TestDynamicTemperature:
    def test_switch_energy_rises_with_temperature(self):
        hardware = simple_hardware()
        assert hardware.switch_energy_at(300) == Fraction(1, 10)
        assert hardware.switch_energy_at(310) == Fraction(11, 100)
        assert hardware.switch_energy_at(400) == Fraction(2, 10)

    def test_a_sequence_heats_the_hardware_and_later_ops_cost_more(self):
        hardware = simple_hardware()
        after_read, first = ct.apply_operation(hardware, ct.READ, bits=1)
        after_second, second = ct.apply_operation(after_read, ct.READ, bits=1)
        assert first["heat"] == Fraction(1, 10)
        assert first["temperature_rise"] == Fraction(10)
        assert after_read.temperature == Fraction(310)
        assert second["heat"] == Fraction(11, 100)
        assert second["temperature_rise"] == Fraction(11)
        assert after_second.temperature == Fraction(321)
        assert second["heat"] > first["heat"]

    def test_all_five_operations_form_a_ledger_with_temperature_feedback(self):
        hardware = simple_hardware()
        ops = [
            (ct.READ, 8),
            (ct.WRITE, 4),
            (ct.ERASE, 4),
            (ct.XOR, 8),
            (ct.REFUSE, 1),
        ]
        ledger = ct.run_operations(hardware, ops)
        assert ledger["operations"] == 5
        assert len(ledger["rows"]) == 5
        assert ledger["erased_bits"] == 8
        assert ledger["heat"] == sum(
            (row["heat"] for row in ledger["rows"]), Fraction(0))
        assert ledger["landauer_heat"] == sum(
            (row["landauer_heat"] for row in ledger["rows"]), Fraction(0))
        assert ledger["switch_heat"] == sum(
            (row["switch_heat"] for row in ledger["rows"]), Fraction(0))
        assert ledger["heat"] == ledger["landauer_heat"] + ledger["switch_heat"]
        assert ledger["final_temperature"] == (
            hardware.temperature
            + ledger["heat"] / hardware.heat_capacity)
        assert ledger["temperature_rise"] == ledger["heat"] / hardware.heat_capacity
        assert ledger["max_temperature"] == ledger["final_temperature"]
        assert all(row["heat"] > 0 for row in ledger["rows"])
        assert ledger["rows"][0]["temperature"] == Fraction(300)
        assert ledger["rows"][1]["temperature"] == ledger["rows"][0]["temperature_after"]

    def test_temperature_stays_exact_for_pcgs_defaults(self):
        hardware = ct.Hardware(heat_capacity=Fraction(1, 10 ** 12))
        ledger = ct.run_operations(hardware, [(ct.WRITE, 8), (ct.READ, 8)])
        assert isinstance(ledger["final_temperature"], Fraction)
        assert ledger["final_temperature"] > hardware.temperature
        assert ledger["rows"][1]["temperature"] > ledger["rows"][0]["temperature"]

    def test_zero_or_negative_heat_capacity_hardware_is_refused(self):
        with pytest.raises(ValueError, match="heat capacity"):
            ct.Hardware(heat_capacity=Fraction(0))
        with pytest.raises(ValueError, match="heat capacity"):
            ct.Hardware(heat_capacity=Fraction(-1))
        with pytest.raises(ValueError):
            ct.Hardware(switch_energy=Fraction(0))
        with pytest.raises(ValueError):
            ct.Hardware(temperature=Fraction(0))

    def test_negative_dynamic_factor_is_refused(self):
        with pytest.raises(ValueError, match="dynamic factor"):
            simple_hardware().switch_energy_at(Fraction(1))


class TestCalibration:
    def test_calibration_recovers_the_base_switch_energy(self):
        hardware = simple_hardware(temperature=Fraction(320))
        measured = ct.operation_cost(hardware, ct.WRITE, bits=4)["heat"]
        recovered = ct.calibrate_hardware(hardware, measured, ct.WRITE, bits=4)
        assert recovered == Fraction(1, 10)
        assert recovered == hardware.switch_energy

    def test_calibration_subtracts_the_landauer_floor(self):
        hardware = ct.Hardware(
            temperature=Fraction(300),
            heat_capacity=Fraction(1),
            switch_energy=Fraction(1, 100),
            dynamic_per_kelvin=Fraction(0),
        )
        measured = ct.operation_cost(hardware, ct.ERASE, bits=8)["heat"]
        recovered = ct.calibrate_hardware(hardware, measured, ct.ERASE, bits=8)
        assert recovered == Fraction(1, 100)
        floor = 8 * ct.landauer_per_bit(300)
        assert measured == floor + 8 * Fraction(1, 100)

    def test_a_measurement_below_the_landauer_floor_is_refused(self):
        with pytest.raises(ValueError, match="below the Landauer floor"):
            ct.calibrate_switch_energy(
                Fraction(0), erased_bits_count=1, switch_units_count=1,
                temperature=Fraction(300))

    def test_calibration_refuses_bad_units_and_bad_dynamic_factor(self):
        with pytest.raises(ValueError):
            ct.calibrate_switch_energy(
                Fraction(1), erased_bits_count=0, switch_units_count=0,
                temperature=Fraction(300))
        with pytest.raises(ValueError):
            ct.calibrate_switch_energy(
                Fraction(1), erased_bits_count=0, switch_units_count=1,
                temperature=Fraction(300), dynamic_per_kelvin=Fraction(-1, 300))
        with pytest.raises(TypeError):
            ct.calibrate_switch_energy(
                1.0, erased_bits_count=0, switch_units_count=1,
                temperature=Fraction(300))

    def test_calibration_needs_an_exact_positive_measurement(self):
        with pytest.raises(ValueError):
            ct.calibrate_switch_energy(
                Fraction(1), erased_bits_count=0, switch_units_count=1,
                temperature=Fraction(300), dynamic_per_kelvin=Fraction(1, 100),
                reference_temperature=Fraction(400))


class TestOperationSpecificEnergies:
    def test_operation_energies_price_each_operation_apart(self):
        hardware = simple_hardware(
            dynamic_per_kelvin=Fraction(0),
            operation_switch_energies={
                ct.READ: Fraction(1, 20),
                ct.ERASE: Fraction(3, 10),
            },
        )
        assert hardware.switch_energy_for(ct.READ) == Fraction(1, 20)
        assert hardware.switch_energy_for(ct.ERASE) == Fraction(3, 10)
        assert hardware.switch_energy_for(ct.WRITE) == Fraction(1, 10)
        table = ct.cost_table(hardware, bits=1)
        assert table[ct.READ]["switch_heat"] == Fraction(1, 20)
        assert table[ct.ERASE]["switch_heat"] == Fraction(3, 10)
        assert table[ct.WRITE]["switch_heat"] == Fraction(1, 10)
        assert table[ct.REFUSE]["switch_heat"] == Fraction(1, 10)
        assert table[ct.READ]["switch_energy"] == Fraction(1, 20)
        assert table[ct.ERASE]["switch_energy"] == Fraction(3, 10)

    def test_operation_energy_rises_with_temperature(self):
        hardware = simple_hardware(
            operation_switch_energies={ct.READ: Fraction(1, 20)})
        assert hardware.switch_energy_at(300, ct.READ) == Fraction(1, 20)
        assert hardware.switch_energy_at(310, ct.READ) == (
            Fraction(1, 20) * Fraction(11, 10))
        assert hardware.switch_energy_at(310) == Fraction(11, 100)

    def test_operation_energies_do_not_change_heat_feedback(self):
        hardware = simple_hardware(
            operation_switch_energies={ct.READ: Fraction(1, 20)})
        after, row = ct.apply_operation(hardware, ct.READ, bits=1)
        assert row["switch_heat"] == Fraction(1, 20)
        assert row["heat"] == Fraction(1, 20)
        assert row["temperature_rise"] == Fraction(5)
        assert after.temperature == Fraction(305)

    def test_calibrate_hardware_operations_recovers_each_operation_energy(self):
        wanted = {
            ct.READ: Fraction(1, 20),
            ct.WRITE: Fraction(1, 5),
            ct.ERASE: Fraction(3, 10),
            ct.XOR: Fraction(1, 20),
            ct.REFUSE: Fraction(1, 40),
        }
        hardware = simple_hardware(
            temperature=Fraction(320),
            operation_switch_energies=wanted,
        )
        measured = {
            name: ct.operation_cost(hardware, name, bits=1)["heat"]
            for name in ct.OPERATIONS
        }
        plain = simple_hardware(temperature=Fraction(320))
        calibrated = ct.calibrate_hardware_operations(plain, measured, bits=1)
        for name, energy in wanted.items():
            assert calibrated.switch_energy_for(name) == energy
        assert calibrated.temperature == plain.temperature
        assert calibrated.switch_energy == plain.switch_energy
        assert len(calibrated.operation_switch_energies) == 5
        assert len(set(value for _, value in
                       calibrated.operation_switch_energies)) == 4

    def test_calibrate_operation_switch_energy_solves_one_operation(self):
        plain = simple_hardware(temperature=Fraction(320))
        measured = ct.operation_cost(
            simple_hardware(
                temperature=Fraction(320),
                operation_switch_energies={ct.XOR: Fraction(1, 20)}),
            ct.XOR, bits=4,
        )["heat"]
        solved = ct.calibrate_operation_switch_energy(
            ct.XOR, measured, bits=4, temperature=Fraction(320),
            dynamic_per_kelvin=plain.dynamic_per_kelvin,
            reference_temperature=plain.reference_temperature)
        assert solved == Fraction(1, 20)

    def test_unmeasured_operations_keep_the_shared_energy(self):
        hardware = simple_hardware(temperature=Fraction(320))
        measured = ct.operation_cost(hardware, ct.READ, bits=1)["heat"]
        calibrated = ct.calibrate_hardware_operations(
            hardware, {ct.READ: measured}, bits=1)
        assert calibrated.switch_energy_for(ct.READ) == hardware.switch_energy
        assert calibrated.switch_energy_for(ct.WRITE) == hardware.switch_energy
        assert calibrated.switch_energy_for(ct.REFUSE) == hardware.switch_energy

    def test_bad_operation_energies_and_measurements_are_refused(self):
        with pytest.raises(ValueError):
            ct.Hardware(operation_switch_energies={ct.READ: Fraction(0)})
        with pytest.raises(ValueError):
            ct.Hardware(operation_switch_energies={ct.READ: Fraction(-1)})
        with pytest.raises(ValueError):
            ct.Hardware(operation_switch_energies={"bogus": Fraction(1)})
        with pytest.raises(ValueError):
            ct.Hardware(operation_switch_energies=(
                (ct.READ, Fraction(1)), (ct.READ, Fraction(2))))
        with pytest.raises(TypeError):
            ct.Hardware(operation_switch_energies=Fraction(1))
        with pytest.raises(TypeError):
            ct.Hardware(operation_switch_energies={ct.READ: 0.5})
        with pytest.raises(ValueError):
            ct.calibrate_hardware_operations(ct.Hardware(), {})
        with pytest.raises(ValueError):
            ct.calibrate_hardware_operations(ct.Hardware(), [], bits=1)
        with pytest.raises(ValueError, match="Landauer floor"):
            ct.calibrate_hardware_operations(
                simple_hardware(dynamic_per_kelvin=Fraction(0)),
                {ct.WRITE: Fraction(0)}, bits=1)
