"""Tests for the Landauer thermal instrument (``reasoning/landauer_thermal``).

The six marks of ``LANDAUER_THERMAL_STUDY`` were declared before the module was
run, and these tests hold them to their figures.  Three of them confirm the
expected answer and three qualify or refute it, so a test file that only checked
"the reversible route wins" would be testing the wrong thing.

Every figure below is exact: integers and ``Fraction`` throughout, no float, no
seed, nothing sampled (D7).  The tests are written so that they fail if the
measurement is faked -- the erasure of each operation is recomputed here from
the map itself, and the Gray successor is checked to move exactly one bit at
every state, which is the check that caught the one wrong draft of this module.

*Last altered 30 December 2026 (Phase 516): the tool-surface tests also cover
`tool landauer access` and `tool landauer noise` and the English phrase
openings that route to the tool.*
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.reasoning import landauer_thermal as lt
from glm_universal.reasoning import reversible as rv
from glm_universal.reasoning.pcgs import PhysicalCostLayer as PCL


class TestErasureIsMeasured(unittest.TestCase):
    """The ledger is enumerated from the maps, not read off their names."""

    def test_a_bijection_erases_exactly_nothing(self):
        for name, mapping in lt.block_maps().items():
            measured = lt.erasure_of_map(mapping)
            if measured["bijective"]:
                self.assertEqual(measured["bits"], 0, name)

    def test_a_constant_map_erases_the_whole_window(self):
        for value in range(8):
            measured = lt.erasure_of_map({x: value for x in range(8)})
            self.assertTrue(measured["constant"])
            self.assertEqual(measured["bits"], 3)

    def test_bits_lost_brackets_a_collapse_that_is_not_a_whole_number(self):
        # 8 states onto 3, and 8 onto 7: neither is a whole number of states,
        # so the instrument brackets rather than rounding or refusing.
        bracket = lt.bits_lost(8, 3)
        self.assertFalse(bracket["exact"])
        self.assertIsNone(bracket["bits"])
        self.assertEqual(bracket["ratio"], Fraction(8, 3))
        self.assertEqual(bracket["lower"], 1)
        self.assertEqual(bracket["upper"], 2)
        # and the bracket really contains the true value
        self.assertLessEqual(bracket["lower"], 1.415)
        self.assertGreaterEqual(bracket["upper"], 1.415)

    def test_bits_lost_refuses_only_an_impossible_map(self):
        with self.assertRaises(ValueError):
            lt.bits_lost(4, 8)          # image larger than domain
        with self.assertRaises(ValueError):
            lt.bits_lost(0, 0)          # empty domain
        with self.assertRaises(ValueError):
            lt.bits_lost(8, 0)          # empty image

    def test_every_gate_the_package_calls_reversible_is_a_bijection(self):
        for gate in (rv.toffoli, rv.fredkin):
            mapping = {v: rv.int_of(gate(rv.bits_of(v, 3))) for v in range(8)}
            self.assertTrue(lt.erasure_of_map(mapping)["bijective"])
        # The single-block round, as this module builds it, and the package's
        # own 24-coordinate round, which is the same gate on eight blocks.
        block_round = {v: rv.int_of(rv.fredkin(rv.toffoli(rv.bits_of(v, 3))))
                       for v in range(8)}
        self.assertTrue(lt.erasure_of_map(block_round)["bijective"])
        for value in range(0, 1 << 24, 4093):
            vector = rv.bits_of(value, rv.N)
            forward = rv.round_forward(vector)
            self.assertEqual(rv.round_backward(forward), vector)

    def test_in_place_masking_erases_what_the_mask_clears(self):
        for mask in range(8):
            set_bits = bin(mask).count("1")
            measured = lt.erasure_of_map({x: x & mask for x in range(8)})
            self.assertEqual(measured["bits"], 3 - set_bits, f"mask {mask:03b}")


class TestPhysicsIsExactAndRight(unittest.TestCase):
    """The Landauer bracket must bracket the true constant, and be proved."""

    def test_the_bracket_contains_the_true_landauer_constant(self):
        # The true value, computed here with a float *only* as an independent
        # cross-check of the exact arithmetic -- no result depends on it.
        import math
        truth = 1.380649e-23 * 300.0 * math.log(2)
        per_bit = lt.landauer_per_bit_bracket()
        lower = per_bit["lower"].numerator / per_bit["lower"].denominator
        upper = per_bit["upper"].numerator / per_bit["upper"].denominator
        self.assertLessEqual(lower, truth)
        self.assertGreaterEqual(upper, truth)
        self.assertGreater(per_bit["lower"], 0)

    def test_the_bracket_is_tighter_than_a_part_in_a_thousand(self):
        per_bit = lt.landauer_per_bit_bracket()
        self.assertLess(per_bit["relative_width"], Fraction(1, 1000))

    def test_zero_bits_erased_forces_zero_heat(self):
        heat = lt.landauer_energy_bracket(0, 0)
        self.assertEqual(heat["lower"], 0)
        self.assertEqual(heat["upper"], 0)

    def test_landauer_energy_is_monotone_in_the_bits_erased(self):
        previous = lt.landauer_energy_bracket(0, 0)["lower"]
        for bits in range(1, 10):
            current = lt.landauer_energy_bracket(bits, bits)["lower"]
            self.assertGreater(current, previous)
            previous = current

    def test_switching_energy_is_the_layers_own_constant(self):
        self.assertEqual(lt.switching_energy(1), PCL.cmos_per_op())
        self.assertEqual(lt.switching_energy(0), 0)
        self.assertEqual(lt.switching_energy(4), 4 * PCL.cmos_per_op())

    def test_the_switching_constant_dominates_the_landauer_constant(self):
        # The whole verdict turns on this inequality, so it is tested directly.
        per_bit = lt.landauer_per_bit_bracket()["lower"]
        self.assertGreater(PCL.cmos_per_op(), per_bit)
        self.assertGreater(PCL.cmos_per_op() / per_bit, 1000)


class TestTemperatureAndRendering(unittest.TestCase):

    def test_temperature_rise_is_energy_over_heat_capacity(self):
        energy = Fraction(3, 1000)
        capacity = Fraction(2, 1000)
        self.assertEqual(lt.temperature_rise(energy, capacity), Fraction(3, 2))

    def test_temperature_rise_refuses_a_non_positive_capacity(self):
        with self.assertRaises(ValueError):
            lt.temperature_rise(Fraction(1), Fraction(0))

    def test_ratios_are_independent_of_the_declared_thermal_mass(self):
        a = lt.same_work_report(thermal_mass=Fraction(1, 100))
        b = lt.same_work_report(thermal_mass=Fraction(7, 3))
        self.assertEqual(a["total_ratio_reversible_over_irreversible_lower"],
                         b["total_ratio_reversible_over_irreversible_lower"])
        self.assertNotEqual(a["irreversible"]["temperature_rise_K_lower"],
                            b["irreversible"]["temperature_rise_K_lower"])

    def test_decimal_rendering_is_exact_and_rounds_half_up(self):
        self.assertEqual(lt.decimal_string(Fraction(1, 2), 0), "1")
        self.assertEqual(lt.decimal_string(Fraction(1, 4), 2), "0.25")
        self.assertEqual(lt.decimal_string(Fraction(-1, 8), 3), "-0.125")
        self.assertEqual(lt.decimal_string(Fraction(0), 4), "0.0000")

    def test_scientific_rendering_agrees_with_the_value(self):
        for exponent in range(-24, 4):
            value = Fraction(3, 7) * Fraction(10) ** exponent
            rendered = lt.scientific_string(value, 6)
            self.assertIn("e", rendered)
            self.assertTrue(rendered.startswith("4.285714e"), rendered)
        self.assertEqual(lt.scientific_string(Fraction(0)), "0")


class TestSameWorkTwoRoutes(unittest.TestCase):
    """L3 and L4: the expected answer holds on Landauer heat and fails on
    total heat, and both halves are tested."""

    def test_the_reversible_route_erases_nothing(self):
        report = lt.same_work_report()
        self.assertEqual(report["reversible"]["bits_erased"], 0)
        self.assertEqual(report["reversible"]["landauer_J_upper"], 0)

    def test_the_irreversible_route_erases_what_the_mask_clears(self):
        for mask in range(8):
            report = lt.same_work_report(mask)
            expected = (3 - bin(mask).count("1")) * report["block_operations"]
            self.assertEqual(report["irreversible"]["bits_erased"], expected)

    def test_the_reversible_route_wins_on_landauer_heat(self):
        report = lt.same_work_report()
        self.assertTrue(report["reversible_route_is_cooler_on_landauer_alone"])
        self.assertEqual(report["landauer_ratio_reversible_over_irreversible"],
                         Fraction(0))
        self.assertGreater(report["landauer_saved_J_lower"], 0)

    def test_the_reversible_route_loses_on_total_heat(self):
        report = lt.same_work_report()
        self.assertFalse(report["reversible_route_is_cooler_on_total_heat"])
        self.assertGreater(report["extra_switching_J"],
                           report["landauer_saved_J_upper"])
        self.assertGreater(
            report["total_ratio_reversible_over_irreversible_lower"], 1)

    def test_the_reversible_route_costs_more_operations_and_holds_ancilla(self):
        report = lt.same_work_report(mask=0b011)
        self.assertGreater(report["reversible"]["operations"],
                           report["irreversible"]["operations"])
        self.assertEqual(report["reversible"]["ancilla_bits_held"], 24)

    def test_mask_zero_needs_no_extra_operation_and_therefore_wins(self):
        # x AND 0 is 0 whatever x was, so the reversible route does nothing at
        # all: cheaper on every axis at once.  The instrument must say so.
        report = lt.break_even_report(mask=0b000)
        self.assertEqual(report["extra_operations_per_block_reversibly"], 0)
        self.assertTrue(
            report["reversibility_lowers_total_heat_at_stated_constants"])


class TestReclaimingTheWorkspace(unittest.TestCase):
    """The erasure reversibility avoided is deferred, not escaped."""

    def test_resetting_a_block_is_a_constant_map(self):
        report = lt.reclaim_report()
        self.assertTrue(report["reset_is_constant"])
        self.assertEqual(report["reset_of_one_block_erases"], 3)

    def test_reclaiming_the_ancilla_erases_at_least_what_route_A_erased(self):
        report = lt.reclaim_report(mask=0b011)
        self.assertGreaterEqual(report["reclaim_bits_erased"],
                                report["irreversible_route_bits_erased"])
        self.assertTrue(report["erasure_deferred_equals_erasure_avoided"])

    def test_uncomputing_costs_operations_but_no_erasure(self):
        report = lt.reclaim_report(mask=0b011)
        self.assertGreater(report["uncompute_operations"], 0)
        self.assertGreater(report["operations_if_workspace_reclaimed"],
                           report["uncompute_operations"])


class TestNormalisationTax(unittest.TestCase):
    """L6: the erasure a carrier held in the Golay code cannot avoid."""

    def test_the_syndrome_map_erases_twelve_bits_exactly(self):
        report = lt.normalisation_report()
        self.assertEqual(report["substrate_bits"], 24)
        self.assertEqual(report["code_dimension_bits"], 12)
        self.assertEqual(report["parity_rank_over_F2"], 12)
        self.assertTrue(report["syndrome_map_is_surjection"])
        self.assertEqual(report["syndrome_erases_bits"], 12)

    def test_the_legacy_snap_fixes_codewords_so_its_image_is_the_code(self):
        report = lt.normalisation_report()
        self.assertTrue(report["legacy_snap_fixes_codewords"])
        self.assertEqual(report["legacy_snap_fixed_those_codewords"],
                         report["legacy_snap_sampled_codewords"])
        self.assertEqual(report["legacy_snap_erases_bits"], 12)

    def test_the_complete_decoder_refuses_and_so_erases_nothing(self):
        report = lt.normalisation_report()
        self.assertGreater(report["syndromes_where_complete_decoder_refuses"], 0)
        self.assertLess(report["syndromes_where_complete_decoder_refuses"],
                        report["syndromes_total"])
        self.assertTrue(report["refusal_erases_nothing"])
        self.assertEqual(report["sampled_answers_that_are_codewords"],
                         report["sampled_answered"])

    def test_the_gates_do_not_conserve_the_syndrome(self):
        report = lt.normalisation_report()
        self.assertFalse(report["gate_round_conserves_syndrome"])
        self.assertFalse(report["normalisation_is_avoidable_under_these_gates"])
        self.assertGreater(len(report["syndrome_values_seen_under_the_gates"]), 1)

    def test_the_coset_census_matches_the_codes_known_structure(self):
        report = lt.normalisation_report()
        census = report["coset_leader_size_census"]
        self.assertEqual(report["syndromes_total"], 4096)
        self.assertIn(1, census)        # unique-leader cosets
        self.assertIn(6, census)        # the ties the decoder refuses


class TestFlipsAreNotErasure(unittest.TestCase):
    """L5: the correction to the common reading of Gray code."""

    def test_both_counting_orders_are_bijections_and_erase_nothing(self):
        report = lt.counter_report(8)
        self.assertTrue(report["binary_is_bijection"])
        self.assertTrue(report["gray_is_bijection"])
        self.assertEqual(report["binary_erases_bits"], 0)
        self.assertEqual(report["gray_erases_bits"], 0)
        self.assertTrue(report["both_landauer_costs_are_zero"])

    def test_the_gray_successor_really_moves_one_bit_at_every_state(self):
        # This is the check that caught the draft of this module whose Gray
        # successor map was the binary one written twice.
        for width in (2, 3, 5, 8):
            report = lt.counter_report(width)
            self.assertTrue(
                report["gray_successor_moves_one_bit_at_every_state"], width)
            self.assertLess(report["binary_successor_moves_one_bit_at_states"],
                            report["binary_successor_states"])

    def test_gray_is_cheaper_in_switching_and_not_in_landauer_heat(self):
        report = lt.counter_report(8)
        self.assertTrue(report["gray_is_cheaper_in_switching"])
        self.assertFalse(report["gray_is_cheaper_in_landauer"])
        self.assertLess(report["gray_flips"], report["binary_flips"])
        self.assertGreater(report["switching_saved_by_gray_J"], 0)

    def test_flips_are_not_erasure(self):
        for width in (4, 8):
            self.assertTrue(lt.counter_report(width)["flips_are_not_erasure"])

    def test_the_flip_counts_agree_with_the_packages_own_channel_report(self):
        channel = rv.channel_report(8)
        report = lt.counter_report(8)
        self.assertEqual(report["binary_flips"], channel["binary"]["flips"])
        self.assertEqual(report["gray_flips"], channel["gray"]["flips"])


class TestBreakEven(unittest.TestCase):
    """The regime where the claim comes true, solved exactly."""

    def test_the_break_even_switching_energy_is_the_landauer_cost(self):
        report = lt.break_even_report(mask=0b011)
        per_bit = lt.landauer_per_bit_bracket()
        self.assertEqual(
            report["switching_energy_per_op_that_would_break_even_J_lower"],
            per_bit["lower"] * report["bits_erased_per_block_irreversibly"])

    def test_the_stated_switching_energy_is_far_above_break_even(self):
        report = lt.break_even_report(mask=0b011)
        self.assertFalse(
            report["reversibility_lowers_total_heat_at_stated_constants"])
        self.assertGreater(report["stated_over_break_even_lower"], 1000)
        self.assertEqual(report["stated_switching_energy_per_op_J"],
                         PCL.cmos_per_op())

    def test_break_even_scales_with_the_mask(self):
        for mask in (0b001, 0b011, 0b111):
            report = lt.break_even_report(mask=mask)
            erased = 3 - bin(mask).count("1")
            self.assertEqual(report["bits_erased_per_block_irreversibly"],
                             erased)


class TestTheMarksAndTheWholeReport(unittest.TestCase):

    def test_all_six_marks_hold(self):
        verdicts = lt.marks()
        self.assertEqual(len(verdicts), 6)
        self.assertEqual([m["mark"] for m in verdicts],
                         ["L1", "L2", "L3", "L4", "L5", "L6"])
        for mark in verdicts:
            self.assertTrue(mark["holds"], mark["mark"])
            self.assertTrue(mark["figure"])

    def test_the_marks_recompute_from_the_measurements(self):
        report = lt.landauer_thermal_report()
        self.assertEqual(report["marks_holding"], report["mark_count"])
        self.assertEqual(report["mark_count"], 6)

    def test_the_report_names_the_package_it_uses_and_substitutes_nothing(self):
        report = lt.landauer_thermal_report()
        provenance = report["provenance"]
        self.assertIn("reasoning.reversible", provenance["gates"])
        self.assertIn("reasoning.pcgs.PhysicalCostLayer", provenance["physics"])
        self.assertIn("substrate.golay_decode", provenance["code"])

    def test_the_report_states_the_constants_it_declares(self):
        constants = lt.landauer_thermal_report()["constants"]
        self.assertEqual(constants["temperature_K"], PCL.ROOM_TEMP_T)
        self.assertEqual(constants["boltzmann_J_per_K"], PCL.BOLTZMANN_K)
        self.assertIn("declared choice", constants["thermal_mass_basis"])

    def test_the_report_is_reproducible_in_a_fresh_call(self):
        first = lt.landauer_thermal_report()
        second = lt.landauer_thermal_report()
        self.assertEqual(first["landauer_per_bit_J_lower"],
                         second["landauer_per_bit_J_lower"])
        self.assertEqual(first["counter"]["gray_flips"],
                         second["counter"]["gray_flips"])
        self.assertEqual([m["holds"] for m in first["marks"]],
                         [m["holds"] for m in second["marks"]])

    def test_bad_arguments_are_refused(self):
        with self.assertRaises(ValueError):
            lt.block_maps(mask=8)
        with self.assertRaises(ValueError):
            lt.same_work_report(blocks=0)
        with self.assertRaises(ValueError):
            lt.landauer_energy_bracket(3, 1)


class TestOptimalProcedure(unittest.TestCase):
    """The optimal operational procedure, derived from the measurements."""

    def test_the_exchange_rate_is_switching_over_landauer(self):
        rate = lt.exchange_rate()
        per_bit = lt.landauer_per_bit_bracket()["lower"]
        # R must be exactly the switching energy divided by the Landauer
        # quantum, both read from the package's own constants (D21).
        self.assertEqual(rate["R"], PCL.cmos_per_op() / per_bit)
        self.assertEqual(rate["R_upper"], PCL.cmos_per_op() / per_bit)
        self.assertGreater(rate["R_lower"], 0)
        self.assertLessEqual(rate["R_lower"], rate["R_upper"])
        self.assertGreater(rate["R"], 1000)
        self.assertEqual(rate["switching_per_op_J"], PCL.cmos_per_op())

    def test_one_operation_is_worth_the_erasure_of_R_bits(self):
        rate = lt.exchange_rate()["R"]
        equivalents = lt.operation_equivalents(0)
        self.assertEqual(equivalents["operation_equivalents"], 0)
        # R bits of erasure must cost exactly one operation.
        self.assertEqual(lt.operation_equivalents(int(rate))["operation_equivalents"],
                         Fraction(int(rate)) / rate)

    def test_heat_in_operation_equivalents_adds_the_two_axes(self):
        value = lt.heat_in_operation_equivalents(3, 0)
        self.assertEqual(value["total_operation_equivalents"], 3)
        self.assertEqual(value["erasure_in_operation_equivalents"], 0)
        both = lt.heat_in_operation_equivalents(3, 100)
        self.assertEqual(both["total_operation_equivalents"],
                         3 + Fraction(100) / lt.exchange_rate()["R"])

    def test_the_same_work_is_optimally_done_irreversibly(self):
        decision = lt.optimality_report()["same_work_decision"]
        self.assertFalse(decision["reversible_is_optimal"])
        self.assertTrue(decision["irreversible_is_optimal"])
        self.assertLess(decision["margin_operation_equivalents"], 0)

    def test_the_rule_flips_when_the_erasure_avoided_is_large_enough(self):
        # The rule must actually bite: avoid more than R bits per extra
        # operation and reversible becomes optimal.  This is the mutation
        # check that the procedure is a derived condition and not a preference.
        rate = lt.exchange_rate()["R"]
        big = int(rate) * 10
        decision = lt.optimal_route(1, big, 2, 0)
        self.assertTrue(decision["reversible_is_optimal"])
        small = lt.optimal_route(1, 1, 2, 0)
        self.assertFalse(small["reversible_is_optimal"])

    def test_no_extra_operation_means_reversible_always_wins(self):
        decision = lt.optimal_route(1, 8, 1, 0)
        self.assertTrue(decision["reversible_is_optimal"])
        self.assertEqual(decision["extra_operations_of_the_reversible_route"], 0)

    def test_refusing_dominates_snapping_on_both_axes(self):
        decoders = lt.decoder_cost_report()
        self.assertTrue(decoders["refusal_is_cheaper_in_operations"])
        self.assertTrue(decoders["refusal_erases_less"])
        self.assertTrue(decoders["refusal_dominates_on_both_axes"])
        self.assertEqual(decoders["operation_ratio_snap_over_complete"],
                         Fraction(4096))
        self.assertEqual(decoders["complete_decoder_erases_bits"], 0)
        self.assertEqual(decoders["legacy_snap_erases_bits"], 12)

    def test_the_decoder_counts_are_measured_not_asserted(self):
        # Counting the calls twice must give the same answer, and the decoder's
        # own behaviour must be restored afterwards.
        from glm_universal.substrate import golay_decode as gd
        before = gd.popcount
        first = lt.decoder_cost_report()
        second = lt.decoder_cost_report()
        self.assertIs(gd.popcount, before)
        self.assertEqual(first["legacy_snap_popcount_calls"],
                         second["legacy_snap_popcount_calls"])
        self.assertGreater(first["legacy_snap_popcount_calls"],
                           first["complete_decoder_popcount_calls"])

    def test_reaching_a_target_is_reversible_optimal_only_at_one_move(self):
        one = lt.target_reach_report(0x000007, 0x000003)
        self.assertEqual(one["least_reversible_moves"], 1)
        self.assertTrue(one["reversible_is_optimal"])
        self.assertTrue(one["reversible_wins_only_at_a_single_move"])
        # The threshold is just above one, which is the whole point.
        self.assertGreater(one["threshold_moves_below_which_reversible_wins"], 1)
        self.assertLess(one["threshold_moves_below_which_reversible_wins"],
                        Fraction(1001, 1000))

    def test_an_unreachable_target_is_reported_not_priced(self):
        report = lt.target_reach_report(0b101100111000110101001110,
                                        0b011011000111001010110001)
        self.assertFalse(report["reachable"])
        self.assertIsNone(report["least_reversible_moves"])
        self.assertNotIn("reversible_route", report)

    def test_every_procedure_is_licensed_by_a_measurement(self):
        report = lt.optimality_report()
        self.assertEqual(report["procedure_count"], 13)
        self.assertEqual(report["procedures_licensed"], 13)
        self.assertTrue(report["all_procedures_licensed"])
        identifiers = [p["id"] for p in report["procedures"]]
        self.assertEqual(identifiers, [f"P{i}" for i in range(1, 14)])
        for procedure in report["procedures"]:
            self.assertTrue(procedure["because"])
            self.assertTrue(procedure["figure"])
            self.assertTrue(procedure["licensed"], procedure["id"])

    def test_the_procedures_name_the_measurements_they_rest_on(self):
        report = lt.optimality_report()
        by_id = {p["id"]: p for p in report["procedures"]}
        self.assertIn("R =", by_id["P1"]["figure"])
        self.assertIn("popcount", by_id["P6"]["figure"])
        self.assertIn("ancilla", by_id["P8"]["figure"])
        self.assertIn("break even", by_id["P9"]["figure"])
        self.assertIn("XOR", by_id["P10"]["procedure"])
        self.assertIn("clean register", by_id["P11"]["procedure"])
        self.assertIn("Budget reads", by_id["P12"]["procedure"])
        self.assertIn("A2", by_id["P10"]["figure"])
        self.assertIn("period", by_id["P13"]["procedure"])
        self.assertIn("identity", by_id["P13"]["figure"])


class TestAccessModel(unittest.TestCase):
    """Read, write and delete: the axis the first pass left unpriced."""

    def test_a_clean_non_destructive_read_erases_nothing(self):
        ledger = {r["access"]: r for r in lt.access_ledger()}
        clean = ledger["read (non-destructive, into a clean register)"]
        self.assertTrue(clean["bijective"])
        self.assertEqual(clean["erased_upper"], 0)
        self.assertGreater(clean["operations"], 0)

    def test_a_destructive_or_dirty_read_erases_the_whole_window(self):
        ledger = {r["access"]: r for r in lt.access_ledger()}
        for name in ("read (destructive: the source is cleared)",
                     "read (into a register already holding something)"):
            self.assertFalse(ledger[name]["bijective"], name)
            self.assertEqual(ledger[name]["erased_lower"], 3, name)

    def test_an_overwrite_erases_where_an_xor_write_does_not(self):
        ledger = {r["access"]: r for r in lt.access_ledger()}
        overwrite = ledger["write (overwrite in place with a fixed value)"]
        xor_write = ledger["write (XOR / toggle in place)"]
        self.assertEqual(overwrite["erased_lower"], 3)
        self.assertFalse(overwrite["bijective"])
        self.assertEqual(xor_write["erased_upper"], 0)
        self.assertTrue(xor_write["bijective"])
        # and they cost the same, which is what makes it a free win
        self.assertEqual(overwrite["operations"], xor_write["operations"])

    def test_the_xor_write_is_a_bijection_for_every_value(self):
        for value in range(8):
            maps = lt.access_maps(value)
            measured = lt.erasure_of_map(maps["write (XOR / toggle in place)"])
            self.assertTrue(measured["bijective"], value)

    def test_a_conditional_write_is_a_bijection(self):
        measured = lt.erasure_of_map(
            lt.access_maps()["write (conditional, under a control bit)"])
        self.assertTrue(measured["bijective"])
        self.assertEqual(measured["bits"], 0)

    def test_a_delete_is_the_cheapest_access_in_operation_equivalents(self):
        ledger = {r["access"]: r for r in lt.access_ledger()}
        delete = ledger["delete (reset to zero)"]
        read = ledger["read (non-destructive, into a clean register)"]
        self.assertLess(delete["operation_equivalents"],
                        read["operation_equivalents"])
        self.assertGreater(read["operations"], delete["operations"])

    def test_a_workload_is_priced_from_the_ledger_not_assumed(self):
        cost = lt.access_cost(reads=8, overwrite_writes=8, deletes=8)
        self.assertEqual(cost["operations"], 48)
        self.assertEqual(cost["bits_erased"], 48)
        self.assertEqual(cost["switching_J"], PCL.cmos_energy(48))
        self.assertLess(cost["erasure_share_of_total_heat"], Fraction(1, 1000))
        # every line must come from the ledger's own per-access figures
        ledger = {r["access"]: r for r in lt.access_ledger()}
        for line in cost["lines"]:
            self.assertEqual(line["operations_each"],
                             ledger[line["access"]]["operations"])

    def test_an_empty_workload_costs_nothing(self):
        cost = lt.access_cost()
        self.assertEqual(cost["operations"], 0)
        self.assertEqual(cost["bits_erased"], 0)
        self.assertEqual(cost["total_J_upper"], 0)

    def test_all_four_access_marks_hold(self):
        report = lt.access_report()
        self.assertEqual(report["mark_count"], 4)
        self.assertEqual(report["marks_holding"], 4)
        self.assertEqual([m["mark"] for m in report["marks"]],
                         ["A1", "A2", "A3", "A4"])
        self.assertGreater(report["counts"]["accesses_priced"], 5)
        self.assertGreater(report["counts"]["erasing_accesses"], 0)

    def test_bits_lost_brackets_a_collapse_that_is_not_whole_states(self):
        bracket = lt.bits_lost(8, 7)
        self.assertFalse(bracket["ratio_is_a_whole_number_of_states"])
        self.assertFalse(bracket["exact"])
        self.assertEqual((bracket["lower"], bracket["upper"]), (0, 1))
        truth = Fraction(8, 7)
        self.assertLessEqual(bracket["lower"], 1)
        self.assertGreaterEqual(bracket["upper"], 0)
        del truth

    def test_bad_access_arguments_are_refused(self):
        with self.assertRaises(ValueError):
            lt.access_maps(8)
        with self.assertRaises(ValueError):
            lt.access_cost(reads=-1)

    def test_the_access_model_is_carried_into_the_optimality_report(self):
        report = lt.optimality_report()
        self.assertIn("access", report)
        self.assertEqual(report["access"]["marks_holding"], 4)

    def test_the_optimality_report_is_reproducible(self):
        first = lt.optimality_report()
        second = lt.optimality_report()
        self.assertEqual(first["exchange_rate"]["R"],
                         second["exchange_rate"]["R"])
        self.assertEqual([p["licensed"] for p in first["procedures"]],
                         [p["licensed"] for p in second["procedures"]])

    def test_bad_arguments_are_refused(self):
        with self.assertRaises(ValueError):
            lt.operation_equivalents(-1)
        with self.assertRaises(ValueError):
            lt.heat_in_operation_equivalents(-1, 0)
        with self.assertRaises(ValueError):
            lt.target_reach_report(-1, 0)
        with self.assertRaises(ValueError):
            lt.target_reach_report(0, 1 << 24)


class TestNoiseNative(unittest.TestCase):
    """Is the standard model backwards?  Noise as the ground state."""

    def test_initialisation_is_an_exact_bill_of_the_whole_window(self):
        report = lt.initialisation_report()
        self.assertEqual(report["bits_erased"], 24)
        self.assertTrue(report["exact"])
        self.assertGreater(report["operation_equivalents"], 0)
        for width in (1, 3, 8):
            self.assertEqual(lt.initialisation_report(width)["bits_erased"],
                             width)

    def test_a_dirty_ancilla_computes_with_no_initialisation_and_no_erasure(self):
        report = lt.dirty_ancilla_report()
        self.assertTrue(report["map_is_a_bijection"])
        self.assertEqual(report["bits_erased"], 0)
        self.assertTrue(report["round_trip_is_exact"])
        self.assertEqual(report["states_returned_by_applying_it_twice"],
                         report["workspace_states"])
        self.assertTrue(report["visible_result_correct_with_a_clean_ancilla"])
        self.assertTrue(report["visible_result_is_a_xor_f_with_a_dirty_ancilla"])
        self.assertEqual(report["dirty_ancilla_states_checked"], 56)

    def test_the_dirty_ancilla_saving_is_smaller_than_its_copy_out(self):
        report = lt.dirty_ancilla_report()
        self.assertFalse(report["dirty_ancilla_is_cheaper"])
        self.assertGreater(report["copy_out_operations_needed"], 0)

    def test_the_gate_round_has_order_three_and_the_cube_is_the_identity(self):
        report = lt.maintenance_rate_report()
        self.assertEqual(report["gate_round_period"], 3)
        self.assertTrue(report["round_cubed_is_the_identity"])
        self.assertEqual(rv.gate_period(), 3)

    def test_a_codeword_leaves_the_code_and_returns_at_multiples_of_three(self):
        report = lt.maintenance_rate_report()
        self.assertGreater(report["share_leaving_after_one_round"],
                           Fraction(9, 10))
        self.assertEqual(report["share_leaving_at_multiples_of_the_period"], 0)
        self.assertTrue(
            report["every_codeword_returns_at_multiples_of_the_period"])
        self.assertTrue(
            report["maintenance_is_avoidable_by_checkpoint_choice"])

    def test_the_maintenance_bill_is_zero_at_a_well_chosen_checkpoint(self):
        noise = lt.noise_native_report()
        standard = noise["standard_route"]
        self.assertTrue(standard["checkpoint_is_well_chosen"])
        self.assertEqual(standard["bits_erased_from_maintenance"], 0)
        self.assertGreater(standard["maintenance_worst_case_bits"], 0)

    def test_majority_voting_is_computed_exactly_not_simulated(self):
        report = lt.sampling_report(Fraction(3, 4), Fraction(1, 1000))
        self.assertTrue(report["reached_target"])
        self.assertEqual(report["least_odd_samples"], 33)
        error = report["error_probability_there"]
        self.assertLessEqual(error, Fraction(1, 1000))
        self.assertIsInstance(error, Fraction)
        # and one sample fewer must NOT reach the target, or it is not the least
        fewer = lt._majority_error_probability(31, Fraction(3, 4))
        self.assertGreater(fewer, Fraction(1, 1000))

    def test_sampling_refuses_impossible_parameters(self):
        with self.assertRaises(ValueError):
            lt.sampling_report(Fraction(0))
        with self.assertRaises(ValueError):
            lt.sampling_report(Fraction(3, 2))
        with self.assertRaises(ValueError):
            lt.sampling_report(Fraction(3, 4), Fraction(0))

    def test_computing_from_noise_is_dearer_at_these_constants(self):
        noise = lt.noise_native_report()
        self.assertTrue(noise["reached_a_verdict"])
        self.assertFalse(noise["noise_native_is_cheaper"])
        self.assertGreater(noise["extra_operations_it_spends"], 0)
        self.assertGreater(noise["break_even_bits_that_must_be_saved"],
                           noise["bits_of_erasure_the_noise_native_route_saves"])
        self.assertGreater(noise["the_saving_falls_short_by_a_factor_of"], 1000)

    def test_all_four_noise_marks_hold(self):
        report = lt.noise_report()
        self.assertEqual(report["mark_count"], 4)
        self.assertEqual(report["marks_holding"], 4)
        self.assertEqual([m["mark"] for m in report["marks"]],
                         ["N1", "N2", "N3", "N4"])

    def test_bad_noise_arguments_are_refused(self):
        with self.assertRaises(ValueError):
            lt.initialisation_report(0)
        with self.assertRaises(ValueError):
            lt.dirty_ancilla_report(8)
        with self.assertRaises(ValueError):
            lt.maintenance_rate_report(0, 1)
        with self.assertRaises(ValueError):
            lt.noise_native_report(blocks=0)


class TestToolSurface(unittest.TestCase):
    """The instrument is reachable through the GLM's own toolbox."""

    def test_the_tool_is_registered_and_answers(self):
        from glm_universal.runtime import toolbox as tb
        self.assertIn("landauer", [tool.name for tool in tb.TOOLS])
        result = tb.run_tool("tool landauer")
        self.assertTrue(result.ok, result.text)
        self.assertIn("Landauer", result.text)
        self.assertIn("landauer_ratio_reversible_over_irreversible",
                      result.figures)

    def test_the_tool_refuses_an_argument_it_does_not_take(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool landauer nonsense")
        self.assertFalse(result.ok)
        self.assertIn("refused", result.text)

    def test_the_tool_answers_the_optimal_procedure(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool landauer optimal")
        self.assertTrue(result.ok, result.text)
        self.assertIn("P1", result.text)
        self.assertIn("R =", result.text)
        self.assertEqual(result.figures["procedure_count"], 13)
        self.assertTrue(result.figures["all_procedures_licensed"])
        self.assertTrue(result.figures["refusal_dominates_on_both_axes"])

    def test_the_tool_answers_the_access_model(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool landauer access")
        self.assertTrue(result.ok, result.text)
        self.assertIn("A1", result.text)
        self.assertIn("A4", result.text)
        self.assertEqual(result.figures["access_marks_holding"], 4)
        self.assertEqual(result.figures["access_mark_count"], 4)
        self.assertEqual(result.figures["accesses_priced"], 10)
        self.assertTrue(result.figures["non_destructive_read_erases_nothing"])
        self.assertEqual(result.figures["overwrite_erases"], 3)
        self.assertEqual(result.figures["xor_write_erases"], 0)
        self.assertEqual(result.figures["delete_erases"], 3)

    def test_the_tool_answers_the_noise_native_report(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool landauer noise")
        self.assertTrue(result.ok, result.text)
        self.assertIn("N1", result.text)
        self.assertIn("N4", result.text)
        self.assertEqual(result.figures["noise_marks_holding"], 4)
        self.assertEqual(result.figures["noise_mark_count"], 4)
        self.assertFalse(result.figures["noise_native_is_cheaper"])
        self.assertEqual(result.figures["extra_operations_it_spends"], 768)
        self.assertEqual(result.figures["initialisation_bits_erased"], 24)
        self.assertEqual(result.figures["dirty_ancilla_bits_erased"], 0)
        self.assertEqual(result.figures["samples_for_confidence"], 33)

    def test_english_openings_reach_the_tool(self):
        from glm_universal.runtime import toolbox as tb
        self.assertEqual(tb.phrase_tool("does reversibility cool a computer"),
                         "tool landauer")
        self.assertEqual(tb.phrase_tool("show the landauer study"),
                         "tool landauer")
        self.assertEqual(tb.phrase_tool("what are the landauer optimal procedures"),
                         "tool landauer optimal")
        self.assertEqual(tb.phrase_tool("what is the optimal procedure for landauer"),
                         "tool landauer optimal")
        self.assertEqual(tb.phrase_tool("show the landauer access model"),
                         "tool landauer access")
        self.assertEqual(tb.phrase_tool("is computing from noise cheaper"),
                         "tool landauer noise")
        self.assertEqual(tb.phrase_tool("the landauer noise report"),
                         "tool landauer noise")
