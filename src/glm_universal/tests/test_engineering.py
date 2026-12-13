"""Tests for :mod:`glm_universal.engineering` -- electrical and mechanical as
languages the GLM can be asked in."""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.engineering import (analogy, delta_sigma, phasors, smith,
                                       speak, study, wheels)
from glm_universal.evaluation import engineering_heldout as held


class TestWheels(unittest.TestCase):

    def test_relation_vector_carries_coefficient(self):
        self.assertEqual(wheels.relation_vector("energy = 1/2 * mass * v^2"),
                         {"energy": 1, "mass": -1, "v": -2, "#2": 1})

    def test_ohm_wheel_has_twelve_spokes(self):
        w = wheels.wheel_named("W1")
        spokes = [s.text() for q in wheels.wheel_quantities(w)
                  for s in wheels.wheel_spokes(w, q)]
        self.assertEqual(len(spokes), 12)
        self.assertIn("power = voltage^2 / resistance", spokes)
        self.assertIn("current = (power / resistance)^(1/2)", spokes)

    def test_certificate_replays(self):
        s = wheels.derive_from("power", ("voltage", "resistance"),
                               wheels.wheel_named("W1").axioms)
        weights = dict(s.certificate.weights)
        self.assertEqual(weights["voltage = current * resistance"], -1)
        self.assertEqual(weights["power = voltage * current"], 1)

    def test_negative_control_not_derivable(self):
        self.assertFalse(wheels.is_derivable(
            "power = voltage * resistance", wheels.wheel_named("W1").axioms))

    def test_report_matches_preregistration(self):
        r = wheels.wheels_report()
        self.assertEqual(r["cases"], 41)
        for key in ("reference_si_agree", "reference_explicit_agree",
                    "register_si7_agree", "register_ext10_agree",
                    "derivable_agree", "register_held"):
            self.assertEqual(r[key], 41, key)
        self.assertEqual(r["union_flips"], ["W6-03"])

    def test_layer_disagreement_is_the_angle(self):
        self.assertTrue(wheels.consistency("angular_velocity = frequency",
                                           "si7")["consistent"])
        ext = wheels.consistency("angular_velocity = frequency", "ext10")
        self.assertEqual(ext["residual"], {"A": 1})

    def test_dependent_inputs_refused(self):
        self.assertIsNone(wheels.derive_from(
            "power", ("resistance", "impedance"),
            wheels.wheel_named("W1").axioms))


class TestSmith(unittest.TestCase):

    def test_sixteen_checks(self):
        checks = smith.smith_checks()
        self.assertEqual(len(checks), 16)
        self.assertTrue(all(ok for _, ok in checks))

    def test_vswr_radical_when_irrational(self):
        g = smith.gamma_of(smith.GaussQ.of(Fraction(1, 2), Fraction(1, 2)))
        value, shown = smith.vswr(g)
        self.assertIsNone(value)
        self.assertIn("^(1/2)", shown)

    def test_match_never_worse_than_bypass(self):
        m = smith.smith_report()["match"]
        self.assertLessEqual(m["worst_gamma2"], m["bypass_gamma2"])


class TestLosslessLine(unittest.TestCase):
    """The reference-plane rotation: exact at a quarter turn, refused elsewhere.

    *Last altered 13 December 2026 (Phase 235: the lossless line).*
    """

    def test_eight_named_checks_hold(self):
        checks = smith.line_checks()
        self.assertEqual(len(checks), 8)
        self.assertEqual([n for n, ok in checks if not ok], [])

    def test_the_report_carries_the_line_checks(self):
        line = smith.smith_report()["line"]
        self.assertEqual(line["checks"], 8)
        self.assertEqual(line["passed"], 8)
        self.assertEqual(line["failed"], [])

    def test_a_quarter_wavelength_inverts_the_load(self):
        z = smith.GaussQ.of(Fraction(2), Fraction(-3))
        self.assertEqual(smith.rotated_load(z, 2), z.inv())
        self.assertEqual(smith.quarter_turns_of_wavelengths(Fraction(1, 4)), 2)

    def test_a_half_wavelength_repeats_the_load(self):
        z = smith.GaussQ.of(Fraction(1, 2), Fraction(1, 2))
        self.assertEqual(smith.rotated_load(z, 4), z)
        self.assertEqual(smith.quarter_turns_of_wavelengths(Fraction(1, 2)), 4)

    def test_the_rotation_keeps_the_reflected_power(self):
        g = smith.gamma_of(smith.GaussQ.of(Fraction(2), Fraction(-3)))
        for k in range(4):
            self.assertEqual(smith.line_rotation(g, k).norm2(), g.norm2())

    def test_any_integer_turns_are_read_modulo_four(self):
        g = smith.gamma_of(smith.GaussQ.of(Fraction(2), Fraction(-3)))
        self.assertEqual(smith.line_rotation(g, 5), smith.line_rotation(g, 1))
        self.assertEqual(smith.line_rotation(g, -1), smith.line_rotation(g, 3))

    def test_a_length_that_is_not_a_quarter_turn_is_refused_by_name(self):
        with self.assertRaises(smith.LineRefusal) as caught:
            smith.quarter_turns_of_wavelengths(Fraction(1, 3))
        self.assertEqual(caught.exception.reason, "LINE_NOT_QUARTER_TURN")
        self.assertIn("8/3", str(caught.exception))

    def test_part_of_a_quarter_turn_is_refused_by_name(self):
        g = smith.gamma_of(smith.GaussQ.of(Fraction(2), Fraction(-3)))
        with self.assertRaises(smith.LineRefusal) as caught:
            smith.line_rotation(g, Fraction(1, 2))
        self.assertEqual(caught.exception.reason, "LINE_NOT_QUARTER_TURN")

    def test_a_float_length_is_refused_before_it_is_converted(self):
        with self.assertRaises(smith.LineRefusal) as caught:
            smith.quarter_turns_of_wavelengths(0.125)
        self.assertEqual(caught.exception.reason, "LINE_NOT_EXACT")
        with self.assertRaises(smith.LineRefusal) as again:
            smith.line_rotation(smith.GaussQ.of(0), 0.25)
        self.assertEqual(again.exception.reason, "LINE_NOT_EXACT")

    def test_the_three_refusal_names_are_the_declared_ones(self):
        self.assertEqual(smith.LINE_REFUSALS,
                         ("LINE_NOT_EXACT", "LINE_NOT_QUARTER_TURN",
                          "LINE_LOSS_NOT_IN_RANGE"))

    def test_the_refusal_names_are_in_the_module_surface(self):
        self.assertIn("LINE_REFUSALS", smith.__all__)


class TestLosslessLineWords(unittest.TestCase):
    """The line asked in words, and refused by the names ``smith`` declares.

    *Last altered 13 December 2026 (Phase 236).*
    """

    def test_the_surface_has_a_line_frame(self):
        self.assertIn("line", [name for name, _ in speak.FRAMES])

    def test_an_eighth_of_a_wavelength_multiplies_gamma_by_minus_j(self):
        verdict, got, _ = speak.answer(
            "rotate reflection coefficient 1/3 by an eighth of a wavelength")
        self.assertEqual(verdict, "answered")
        self.assertEqual(got.frame, "line")
        self.assertEqual(dict(got.values)["gamma"], "-1/3j")
        self.assertEqual(dict(got.values)["quarter_turns"], "1")
        self.assertEqual(dict(got.values)["reflected_power"], "1/9")

    def test_a_quarter_wavelength_inverts_the_load_in_words(self):
        verdict, got, _ = speak.answer(
            "rotate the load 2 - 3j ohm by a quarter of a wavelength on a "
            "50 ohm line")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["impedance"],
                         "5000/13 + 7500/13j")

    def test_a_length_that_is_not_a_quarter_turn_is_refused_by_name(self):
        verdict, _, reason = speak.answer(
            "rotate reflection coefficient 1/3 by one third of a wavelength")
        self.assertEqual(verdict, "refused")
        self.assertTrue(reason.startswith("LINE_NOT_QUARTER_TURN"))
        self.assertIn("8/3", reason)

    def test_a_decimal_length_is_refused_by_name(self):
        verdict, _, reason = speak.answer(
            "rotate reflection coefficient 1/3 by 0.125 of a wavelength")
        self.assertEqual(verdict, "refused")
        self.assertTrue(reason.startswith("LINE_NOT_EXACT"))

    def test_every_expected_refusal_name_is_declared(self):
        for _, _, refusal in speak.LINE_QUESTIONS:
            if refusal:
                self.assertIn(refusal, smith.LINE_REFUSALS)

    def test_the_line_scores_its_own_questions(self):
        r = speak.line_surface()
        self.assertEqual(r["wrong_questions"], [])
        self.assertEqual(r["wrong"], 0)
        self.assertEqual(r["correct"], 9)
        self.assertEqual(r["refused_by_name"], 3)
        self.assertEqual(r["correct"] + r["refused_by_name"],
                         r["questions"])

    def test_the_report_carries_the_line_language(self):
        r = study.engineering_report()["line_language"]
        self.assertEqual(r["questions"], len(speak.LINE_QUESTIONS))
        self.assertEqual(r["wrong"], 0)


class TestLossyLine(unittest.TestCase):
    """The line with a loss: the rotation first, then the factor it keeps.

    *Last altered 13 December 2026 (Phase 238).*
    """

    def test_ten_checks_hold(self):
        checks = smith.lossy_checks()
        self.assertEqual(len(checks), 10)
        self.assertEqual([n for n, ok in checks if not ok], [])

    def test_the_report_carries_the_lossy_checks(self):
        lossy = smith.smith_report()["line"]["lossy"]
        self.assertEqual(lossy["checks"], 10)
        self.assertEqual(lossy["failed"], [])

    def test_a_loss_of_one_quarter_leaves_three_quarters(self):
        self.assertEqual(smith.line_loss_factor(Fraction(1, 4)),
                         Fraction(3, 4))
        self.assertEqual(smith.line_loss_factor(0), 1)

    def test_a_loss_that_leaves_a_factor_out_of_range_is_refused_by_name(self):
        for lost in (Fraction(3, 2), Fraction(-1, 2)):
            with self.assertRaises(smith.LineRefusal) as caught:
                smith.line_loss_factor(lost)
            self.assertEqual(caught.exception.reason,
                             "LINE_LOSS_NOT_IN_RANGE")

    def test_a_float_loss_is_refused_by_name(self):
        with self.assertRaises(smith.LineRefusal) as caught:
            smith.line_loss_factor(0.25)
        self.assertEqual(caught.exception.reason, "LINE_NOT_EXACT")

    def test_a_half_wavelength_with_a_loss_repeats_the_phase_only(self):
        z = smith.GaussQ.of(2)
        self.assertEqual(smith.lossy_load(z, 4, Fraction(1, 4)),
                         smith.GaussQ.of(Fraction(5, 3)))

    def test_the_words_read_a_loss(self):
        verdict, got, _ = speak.answer(
            "rotate reflection coefficient 1/3 by a half of a wavelength "
            "with a loss of 1/4")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["gamma"], "1/4")
        self.assertEqual(dict(got.values)["loss_factor"], "3/4")

    def test_a_loss_of_the_whole_wave_presents_a_match(self):
        verdict, got, _ = speak.answer(
            "rotate the load 2 ohm by a half of a wavelength on a 50 ohm "
            "line with a loss of 1")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["z"], "1")
        self.assertEqual(dict(got.values)["impedance"], "50")

    def test_the_loss_refusals_carry_their_names(self):
        for question, name in (
                ("rotate reflection coefficient 1/3 by a half of a wavelength "
                 "with a loss of 3/2", "LINE_LOSS_NOT_IN_RANGE"),
                ("rotate reflection coefficient 1/3 by a half of a wavelength "
                 "with a loss of 0.25", "LINE_NOT_EXACT"),
                ("rotate reflection coefficient 1/3 by one third of a "
                 "wavelength with a loss of 1/4", "LINE_NOT_QUARTER_TURN")):
            verdict, _, reason = speak.answer(question)
            self.assertEqual(verdict, "refused")
            self.assertTrue(reason.startswith(name), reason)

    def test_the_declared_set_scores_with_no_wrong(self):
        r = study.lossy_language_report()
        self.assertEqual(r["counts"], {"correct": 7, "wrong": 0,
                                       "refused": 0, "correct-refusal": 3})
        self.assertEqual(r["before"], {"answered": 1, "refused": 6,
                                       "unread": 3})

    def test_the_lossless_questions_still_score(self):
        surface = speak.line_surface()
        self.assertEqual(surface["wrong"], 0)
        self.assertEqual(surface["correct"], 9)
        self.assertEqual(study.interference()["read"], [])


class TestPhasors(unittest.TestCase):
    """Exact AC power: typed operators, and a phase refused off a quarter turn.

    *Last altered 13 December 2026 (Phase 237).*
    """

    def test_every_check_holds(self):
        r = phasors.phasor_report()
        self.assertEqual(r["failed"], [])
        self.assertEqual(r["passed"], r["checks"])

    def test_the_impedance_route_is_exact(self):
        s = phasors.power_of_impedance(Fraction(10), smith.GaussQ.of(2, 2))
        self.assertEqual(phasors.components(s), (25, 25))
        self.assertEqual(phasors.apparent(s), (None, "(1250)^(1/2)"))

    def test_a_quarter_turn_is_exact_and_an_eighth_is_refused(self):
        self.assertEqual(phasors.quarter_turns_of_cycles(Fraction(1, 4)), 1)
        with self.assertRaises(phasors.PhaseRefusal) as caught:
            phasors.quarter_turns_of_cycles(Fraction(1, 8))
        self.assertEqual(caught.exception.reason, "PHASE_NOT_QUARTER_TURN")
        self.assertIn("1/2", str(caught.exception))

    def test_a_float_phase_is_refused(self):
        with self.assertRaises(phasors.PhaseRefusal) as caught:
            phasors.quarter_turns_of_cycles(0.25)
        self.assertEqual(caught.exception.reason, "PHASE_NOT_EXACT")
        self.assertEqual(phasors.PHASE_REFUSALS,
                         ("PHASE_NOT_EXACT", "PHASE_NOT_QUARTER_TURN"))

    def test_the_frame_answers_active_power_from_an_impedance(self):
        verdict, got, _ = speak.answer(
            "what is the active power of 10 volts rms across an impedance "
            "of 2 + 2j ohm")
        self.assertEqual(verdict, "answered")
        self.assertEqual(got.frame, "phasor")
        self.assertEqual(dict(got.values)["active_power"], "25")

    def test_a_capacitive_load_returns_reactive_power(self):
        verdict, got, _ = speak.answer(
            "what is the reactive power of 10 volts rms across an impedance "
            "of 2 - 2j ohm")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["reactive_power"], "-25")

    def test_lagging_and_leading_are_opposite(self):
        _, lag, _ = speak.answer(
            "what is the reactive power of 10 volts rms and 2 amps rms at a "
            "quarter of a cycle lagging")
        _, lead, _ = speak.answer(
            "what is the reactive power of 10 volts rms and 2 amps rms at a "
            "quarter of a cycle leading")
        self.assertEqual(dict(lag.values)["reactive_power"], "20")
        self.assertEqual(dict(lead.values)["reactive_power"], "-20")

    def test_a_phase_with_no_direction_is_ambiguous(self):
        verdict, _, reason = speak.answer(
            "what is the active power of 10 volts rms and 2 amps rms at a "
            "quarter of a cycle out of phase")
        self.assertEqual(verdict, "refused")
        self.assertIn("ambiguous", reason)

    def test_the_phase_refusals_carry_their_names(self):
        for question, name in (
                ("what is the active power of 10 volts rms and 2 amps rms at "
                 "an eighth of a cycle lagging", "PHASE_NOT_QUARTER_TURN"),
                ("what is the active power of 10 volts rms and 2 amps rms at "
                 "0.25 of a cycle lagging", "PHASE_NOT_EXACT")):
            verdict, _, reason = speak.answer(question)
            self.assertEqual(verdict, "refused")
            self.assertTrue(reason.startswith(name), reason)

    def test_the_declared_set_scores_with_no_wrong(self):
        r = study.phasor_language_report()
        self.assertEqual(r["counts"], {"correct": 10, "wrong": 0,
                                       "refused": 0, "correct-refusal": 2})
        self.assertEqual(r["before"], {"answered": 0, "refused": 12})

    def test_nothing_else_moves(self):
        self.assertEqual(study.interference()["read"], [])
        self.assertEqual(study.language_report()["questions"], 63)
        self.assertEqual(study.language_report()["total"]["wrong"], 0)

    def test_the_report_carries_the_phasor_figures(self):
        r = study.engineering_report()
        self.assertEqual(r["phasors"]["failed"], [])
        self.assertEqual(r["phasor_language"]["counts"]["wrong"], 0)


class TestCrossWheel(unittest.TestCase):
    """The same typed operators on wheel W5's (force, velocity) pair.

    *Last altered 13 December 2026 (Phase 239).*
    """

    def test_four_statements_carry_the_pair(self):
        r = phasors.cross_wheel_report()
        self.assertEqual(r["checks"], 4)
        self.assertEqual(r["failed"], [])

    def test_the_wheel_derives_its_own_power_law(self):
        self.assertTrue(wheels.is_derivable(
            "power = force * velocity", wheels.wheel_named("W5").axioms))

    def test_in_phase_is_the_wheels_own_answer(self):
        verdict, got, _ = speak.answer(
            "what is the active power of a 10 newton force and a 2 metre per "
            "second velocity in phase")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["active_power"], "20")
        self.assertEqual(dict(got.values)["reactive_power"], "0")

    def test_a_quarter_cycle_is_all_quadrature(self):
        verdict, got, _ = speak.answer(
            "what is the reactive power of a 10 newton force and a 2 metre "
            "per second velocity at a quarter of a cycle lagging")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["reactive_power"], "20")
        self.assertEqual(dict(got.values)["active_power"], "0")

    def test_the_phase_refusals_are_domain_free(self):
        for question, name in (
                ("what is the active power of a 10 newton force and a 2 metre "
                 "per second velocity at an eighth of a cycle lagging",
                 "PHASE_NOT_QUARTER_TURN"),
                ("what is the active power of a 10 newton force and a 2 metre "
                 "per second velocity at 0.25 of a cycle lagging",
                 "PHASE_NOT_EXACT")):
            verdict, _, reason = speak.answer(question)
            self.assertEqual(verdict, "refused")
            self.assertTrue(reason.startswith(name), reason)

    def test_a_phase_with_no_direction_is_ambiguous(self):
        verdict, _, reason = speak.answer(
            "what is the active power of a 10 newton force and a 2 metre per "
            "second velocity a quarter of a cycle out of phase")
        self.assertEqual(verdict, "refused")
        self.assertIn("ambiguous", reason)

    def test_the_declared_set_scores_with_no_wrong(self):
        r = study.cross_wheel_language_report()
        self.assertEqual(r["counts"], {"correct": 7, "wrong": 0,
                                       "refused": 0, "correct-refusal": 3})
        self.assertEqual(r["wrong"], [])

    def test_nothing_else_moves(self):
        self.assertEqual(study.interference()["read"], [])
        rep = study.engineering_report()
        self.assertEqual(rep["language"]["total"]["wrong"], 0)
        self.assertEqual(rep["line_language"]["wrong"], 0)
        self.assertEqual(rep["lossy_language"]["counts"]["wrong"], 0)
        self.assertEqual(rep["phasor_language"]["counts"]["wrong"], 0)


class TestRotational(unittest.TestCase):
    """The same typed operators on wheel W4's (torque, angular_velocity) pair.

    *Last altered 13 December 2026 (Phase 240).*
    """

    def test_four_statements_carry_the_pair(self):
        r = phasors.rotating_report()
        self.assertEqual(r["checks"], 4)
        self.assertEqual(r["failed"], [])

    def test_the_wheel_derives_its_own_law(self):
        self.assertTrue(wheels.is_derivable(
            "power = torque * angular_velocity", wheels.wheel_named("W4").axioms))

    def test_the_plane_angle_cancels(self):
        torque = wheels.dimension("torque", "ext10")
        spin = wheels.dimension("angular_velocity", "ext10")
        self.assertNotEqual(torque, wheels.dimension("power", "ext10"))
        self.assertEqual(tuple(a + b for a, b in zip(torque, spin)),
                         wheels.dimension("power", "ext10"))
        self.assertTrue(wheels.consistency(
            "power = torque * angular_velocity", "ext10")["consistent"])

    def test_the_other_product_is_not_power(self):
        momentum = tuple(a + b for a, b in zip(
            wheels.dimension("moment_of_inertia", "ext10"),
            wheels.dimension("angular_velocity", "ext10")))
        self.assertEqual(momentum, wheels.dimension("angular_momentum", "ext10"))
        self.assertNotEqual(momentum, wheels.dimension("power", "ext10"))

    def test_in_phase_is_the_wheels_own_product(self):
        verdict, got, _ = speak.answer(
            "what is the active power of a 10 newton metre torque and a 2 "
            "radian per second angular velocity in phase")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["active_power"], "20")
        self.assertEqual(dict(got.values)["reactive_power"], "0")

    def test_a_quarter_cycle_is_all_quadrature(self):
        verdict, got, _ = speak.answer(
            "what is the reactive power of a 10 newton metre torque and a 2 "
            "radian per second angular velocity at a quarter of a cycle "
            "lagging")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["reactive_power"], "20")
        self.assertEqual(dict(got.values)["active_power"], "0")

    def test_a_whole_cycle_returns_the_power(self):
        verdict, got, _ = speak.answer(
            "what is the active power of a 4 newton metre torque and a 5 "
            "radian per second angular velocity at a whole cycle lagging")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["active_power"], "20")

    def test_the_phase_refusals_are_domain_free(self):
        for question, name in (
                ("what is the active power of a 10 newton metre torque and a "
                 "2 radian per second angular velocity at an eighth of a "
                 "cycle lagging", "PHASE_NOT_QUARTER_TURN"),
                ("what is the active power of a 10 newton metre torque and a "
                 "2 radian per second angular velocity at 0.25 of a cycle "
                 "lagging", "PHASE_NOT_EXACT")):
            verdict, _, reason = speak.answer(question)
            self.assertEqual(verdict, "refused")
            self.assertTrue(reason.startswith(name), reason)

    def test_a_phase_with_no_direction_is_ambiguous(self):
        verdict, _, reason = speak.answer(
            "what is the active power of a 10 newton metre torque and a 2 "
            "radian per second angular velocity a quarter of a cycle out of "
            "phase")
        self.assertEqual(verdict, "refused")
        self.assertIn("ambiguous", reason)

    def test_a_mixed_pair_is_refused(self):
        for question in (
                "what is the active power of a 10 newton force and a 2 "
                "radian per second angular velocity in phase",
                "what is the active power of a 10 newton metre torque and a 2 "
                "metre per second velocity in phase"):
            verdict, _, reason = speak.answer(question)
            self.assertEqual(verdict, "refused")
            self.assertIn("not one the surface reads", reason)

    def test_the_declared_set_scores_with_no_wrong(self):
        r = study.rotating_language_report()
        self.assertEqual(r["counts"], {"correct": 7, "wrong": 0,
                                       "refused": 0, "correct-refusal": 3})
        self.assertEqual(r["wrong"], [])
        self.assertEqual(r["first_run"], held.ROTATIONAL_FIRST_RUN)

    def test_nothing_else_moves(self):
        self.assertEqual(study.interference()["read"], [])
        rep = study.engineering_report()
        self.assertEqual(rep["language"]["total"]["wrong"], 0)
        self.assertEqual(rep["line_language"]["wrong"], 0)
        self.assertEqual(rep["lossy_language"]["counts"]["wrong"], 0)
        self.assertEqual(rep["phasor_language"]["counts"]["wrong"], 0)
        self.assertEqual(rep["cross_wheel_language"]["counts"]["wrong"], 0)


class TestAnalogy(unittest.TestCase):

    def test_force_voltage_preserves_every_law(self):
        r = analogy.structure_check(analogy.FORCE_VOLTAGE)
        self.assertEqual(r["electrical_to_mechanical"], 9)
        self.assertEqual(r["mechanical_to_electrical"], 9)

    def test_force_current_breaks_only_quality_factor(self):
        r = analogy.structure_check(analogy.FORCE_CURRENT)
        self.assertEqual(r["electrical_to_mechanical"], 8)
        self.assertTrue(all("quality_factor" in a for a, _ in r["failures"]))

    def test_scrambled_control_fails(self):
        r = analogy.structure_check(analogy.SCRAMBLED)
        self.assertLess(r["electrical_to_mechanical"], 9)

    def test_no_degeneracy(self):
        self.assertEqual(analogy.degeneracy(),
                         {"electrical": None, "mechanical": None})

    def test_translation_keeps_order(self):
        self.assertEqual(analogy.translate_equation(
            "power = current^2 * resistance", analogy.FORCE_VOLTAGE,
            "to_mechanical"), "power = velocity^2 * damping_coefficient")


class TestDeltaSigma(unittest.TestCase):

    def test_six_checks(self):
        self.assertEqual(delta_sigma.delta_sigma_report()["passed"], 6)

    def test_rational_period_is_denominator(self):
        bits = delta_sigma.first_order_bits(Fraction(3, 8), 256)
        self.assertEqual(delta_sigma.detect_period(bits, 64), 8)
        self.assertEqual(delta_sigma.rational_period(Fraction(6, 12)), 2)

    def test_sqrt2_bits_match_loop(self):
        from math import isqrt
        bits = delta_sigma.sqrt2_minus_1_bits(50)
        self.assertEqual(sum(bits), isqrt(2 * 50 * 50) - 50)

    def test_db_floor_exact(self):
        self.assertEqual(delta_sigma.db_floor(Fraction(100)), 20)
        self.assertEqual(delta_sigma.db_floor(Fraction(99)), 19)


class TestSurface(unittest.TestCase):

    def test_preregistered_sets(self):
        rep = study.language_report()
        self.assertEqual(rep["total"]["wrong"], 0)
        self.assertEqual(rep["questions"], 63)
        self.assertEqual(rep["stress_now"]["counts"], held.STRESS_FIRST_RUN)

    def test_never_reads_an_existing_question(self):
        self.assertEqual(study.interference()["read"], [])

    def test_unnamed_analogy_refused(self):
        verdict, _, reason = speak.answer("what is the electrical analogue "
                                          "of mass?")
        self.assertEqual(verdict, "refused")
        self.assertIn("ambiguous", reason)

    def test_two_routes_agree(self):
        verdict, got, _ = speak.answer("quality factor of a 1 kg mass, "
                                       "16 N/m spring and 2 N s/m damper")
        self.assertEqual(verdict, "answered")
        self.assertIn("q = 2", got.text)

    def test_session_falls_through(self):
        from glm_universal.runtime.session import GeometricSession
        s = GeometricSession()
        a = s.ask_engineering("what is the atomic weight of carbon")
        b = s.ask_planned("what is the atomic weight of carbon")
        self.assertEqual(a.answer, b.answer)

    def test_envelopes(self):
        env = study.evidence_envelopes()
        self.assertEqual([e["claim_id"] for e in env],
                         ["ENG-WHEELS", "ENG-SMITH", "ENG-ANALOGY",
                          "ENG-DELTA-SIGMA"])


if __name__ == "__main__":
    unittest.main()
