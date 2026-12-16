"""The school question forms -- every form answers, and every refusal is named.

Created 11 December 2026 (the school fortnight).  The forms are declared in
``reasoning/school_forms`` and read by the typed planner's ``school`` frame, so
a question of one of these shapes is answered by the ordinary path
(``GLM.py -q``), not by a set of its own.

Last altered 16 December 2026 (Phase 310: the indefinite-integral form, its
refusal and its second case; the form count is 22).

Last altered 15 December 2026 (the seven operation forms, their refusals and
their second cases).
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from glm_universal.reasoning import school_forms as sf
from glm_universal.runtime.router import ask_routed
from glm_universal.runtime.session import GeometricSession


class TestTheForms:
    def test_every_form_is_declared_once(self):
        assert len(sf.FORMS) == len({form.id for form in sf.FORMS}) == 22
        assert set(sf.FORMS_BY_ID) == {form.id for form in sf.FORMS}

    @pytest.mark.parametrize("question,expected", [
        ("what is 25% of 160", "40"),
        ("what is the third angle of a triangle whose other angles are "
         "45 degrees and 65 degrees", "70"),
        ("what is the average speed of a car that travels 120 km in 2 hours",
         "60"),
        ("what is the net force on a 5 kg object accelerating at 3 m/s^2", "15"),
        ("what is the kinetic energy of a 2 kg ball moving at 4 m/s", "16"),
        ("what is the speed of a wave with frequency 50 Hz and wavelength 4 m",
         "200"),
        ("what is the current through a 10 ohm resistor across 20 V", "2"),
        ("what is the equivalent resistance of 6 ohm and 3 ohm in parallel", "2"),
        ("what is the slope through (2, 5) and (6, 13)", "2"),
        ("what is log2(32)", "5"),
        ("how many permutations of the letters of STATISTICS", "50400"),
        ("what is the modulus of 3+4i", "5"),
        ("what is the area of a circle with radius 4 cm", "16*pi"),
        ("what is sin(theta) in a right triangle with opposite 3 and adjacent 4",
         "3/5"),
        ("simplify the expression: 2(3x - 4) + 5x", "11x - 8"),
        ("find the roots of x^2 - 5x + 6 = 0", "x = 2, x = 3"),
        ("find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9",
         "12x^2 - 4x + 7"),
        ("what is the integral of x squared?", "(1/3)x^3 + C"),
        ("evaluate the definite integral: the integral from 0 to 2 of "
         "(3x^2 + 2x) dx", "12"),
        ("what is the value of the limit as x goes to 0 of sin(5x)/x", "5"),
        ("A projectile is launched from level ground at an angle of 30 "
         "degrees with an initial speed of 20 m/s. Ignoring air resistance "
         "and using g = 10 m/s^2, what is the maximum height reached?", "5"),
        ("A photon has a wavelength of 400 nm. Using Planck's constant "
         "h = 6.63e-34 J s and c = 3e8 m/s, what is its approximate energy?",
         "4.97e-19"),
    ])
    def test_a_form_answers_its_own_value(self, question, expected):
        got = sf.read(question)
        assert got is not None
        form_id, values, _words = got
        value, answer = sf.solve(form_id, *values)
        assert value == expected
        assert expected.replace("*", "") in answer.replace("*", "")

    def test_a_question_with_no_form_reads_as_nothing(self):
        assert sf.read("what is the speed of light") is None
        assert sf.read("what is the atomic weight of carbon") is None
        assert sf.read("") is None


class TestTheRefusals:
    def test_a_logarithm_that_is_not_an_exact_power_refuses(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("log2", Fraction(48))

    def test_two_equal_abscissas_refuse_a_slope(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("slope", Fraction(2), Fraction(5), Fraction(2),
                     Fraction(13))

    def test_angles_that_already_exceed_180_degrees_refuse(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("third-angle", Fraction(100), Fraction(90))

    def test_a_modulus_that_is_not_a_perfect_square_refuses(self):
        #  1 + 1 = 2, whose square root is not rational.
        with pytest.raises(sf.FormRefusal):
            sf.solve("modulus", Fraction(1), Fraction(1))

    def test_a_quadratic_with_no_rational_root_refuses(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("quadratic-roots", "x^2 - 2")

    def test_a_non_polynomial_refuses_derivative_and_integral(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("derivative", "sin(x)")
        with pytest.raises(sf.FormRefusal):
            sf.solve("definite-integral", Fraction(0), Fraction(2), "1/x")

    def test_a_sine_limit_with_zero_denominator_or_other_point_refuses(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("sine-limit", Fraction(5), Fraction(0), Fraction(0))
        with pytest.raises(sf.FormRefusal):
            sf.solve("sine-limit", Fraction(5), Fraction(1), Fraction(1))

    def test_a_projectile_with_no_exact_sine_or_zero_g_refuses(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("projectile-height", Fraction(20), Fraction(20),
                     Fraction(10))
        with pytest.raises(sf.FormRefusal):
            sf.solve("projectile-height", Fraction(20), Fraction(30),
                     Fraction(0))

    def test_a_photon_with_zero_wavelength_refuses(self):
        with pytest.raises(sf.FormRefusal):
            sf.solve("photon-energy", sf.SCHOOL_CONSTANTS["h"],
                     sf.SCHOOL_CONSTANTS["c"], Fraction(0))


class TestTheReading:
    def test_the_permutation_is_read_from_the_word_not_the_filler(self):
        #  The first reader took the first `of` -- the word `the` -- and
        #  answered 3! = 6 for the letters of STATISTICS.  A wrong answer is
        #  worse than a refusal, so the word is named by `letters of`.
        got = sf.read("how many distinct permutations of the letters of "
                      "STATISTICS are there")
        assert got is not None
        form_id, values, _words = got
        assert str(values[0]) == "STATISTICS"
        assert sf.solve(form_id, *values)[0] == "50400"

    def test_a_mean_speed_says_the_units_it_was_read_in(self):
        #  `150 m in 25 s` is 6 m/s.  The form printed a fixed `km/h`, so the
          #  number was right and the unit word was wrong (14 December 2026).
        got = sf.read("a car travels 150 m in 25 s, what is its average speed")
        assert got is not None
        form_id, values, words = got
        assert words == ("150 m", "25 s")
        value, answer = sf.solve(form_id, *values, words=words)
        assert value == "6"
        assert "6 m/s" in answer and "km/h" not in answer

    def test_a_mean_speed_in_hours_is_said_in_km_h(self):
        got = sf.read("what is the average speed of a car that travels 120 km "
                      "in 2 hours")
        assert got is not None
        value, answer = sf.solve(got[0], *got[1], words=got[2])
        assert value == "60" and "60 km/h" in answer

    def test_a_mean_speed_with_no_unit_word_states_no_unit(self):
        value, answer = sf.solve("average-speed", Fraction(150), Fraction(25))
        assert value == "6" and "m/s" not in answer and "km/h" not in answer

    def test_the_sine_is_written_as_the_fraction_the_key_gives(self):
        got = sf.read("what is sin(theta) in a right triangle with opposite 3 "
                      "and adjacent 4")
        assert got is not None
        value, answer = sf.solve(got[0], *got[1])
        assert value == "3/5" and "0.6" in answer

    def test_every_slot_says_where_it_was_read_from(self):
        got = sf.read("what is 25% of 160")
        assert got is not None and got[2] == ("25", "160")

    @pytest.mark.parametrize("question,expected", [
        ("simplify 3(3x - 4) + 2x + 4", "11x - 8"),
        ("find the roots of x^2 - x - 2 = 0", "x = 2"),
        ("find the derivative of f(x) = 4x^3 - 2x^2 + 7x + 4",
         "12x^2 - 4x + 7"),
        ("evaluate the integral from 0 to 2 of 6x dx", "12"),
        ("what is the limit as x goes to 0 of sin(10x)/(2x)", "5"),
        ("what is the maximum height of a projectile launched at 45 degrees "
         "with 20 m/s and g = 20 m/s^2", "5"),
        ("what is the energy of a photon with wavelength 400 nm", "4.97"),
    ])
    def test_the_new_forms_answer_a_second_case(self, question, expected):
        got = sf.read(question)
        assert got is not None
        form_id, values, words = got
        value, answer = sf.solve(form_id, *values, words=words)
        assert expected in answer and expected in value

    def test_the_supplied_quadratic_wording_is_a_half_match(self):
        #  The two words the machine's presentation leaves out are the half
        #  the form does not read; the reading pass answers it.
        question = ("find the roots of the quadratic equation "
                    "x^2 - 5x + 6 = 0")
        assert sf.read(question) is None
        assert sf.read_half(question) == ("quadratic-roots",
                                          ("quadratic", "equation"))
        read = sf.read("find the roots of x^2 - 5x + 6 = 0")
        assert read is not None and read[0] == "quadratic-roots"


class TestTheWholeQuestion:
    """A form answers only when it consumes the whole question (11 December 2026)."""

    def test_a_word_the_form_does_not_read_makes_a_half_match(self):
        #  grammes are a unit this form does not carry, so the form reads half
        #  the question and must not answer it.
        assert sf.read("what is 25% of 160 grams") is None
        assert sf.read_half("what is 25% of 160 grams") == ("percent-of",
                                                           ("grams",))

    def test_a_half_match_refuses_on_the_ordinary_path_and_names_the_word(self):
        answer = ask_routed(GeometricSession(), "what is 25% of 160 grams")
        assert not answer.ok
        said = f"{getattr(answer, 'error', '') or ''} {answer.answer or ''}"
        assert "grams" in said and "half read" in said

    def test_the_words_that_carry_nothing_are_consumed(self):
        #  A question word, an article and a linking verb carry nothing the
        #  form reads, and the same question answers with them and without.
        assert sf.read("what is 25% of 160") is not None
        assert sf.read("how much is 25% of 160") is not None

    def test_every_form_declares_the_words_it_reads(self):
        for form in sf.FORMS:
            assert form.consumes, f"{form.id} declares no word it reads"

    @pytest.mark.parametrize("question", [
        "what is 25% of 160",
        "what is the third angle of a triangle whose other angles are 45 "
        "degrees and 65 degrees",
        "what is the kinetic energy of a 2 kg ball moving at 4 m/s",
        "simplify the expression: 2(3x - 4) + 5x",
        "find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9",
        "what is the value of the limit as x goes to 0 of sin(5x)/x",
        "what is the energy of a photon with wavelength 400 nm",
    ])
    def test_a_full_match_leaves_no_word_over(self, question):
        got = sf.read(question)
        assert got is not None
        assert sf.residue(got[0], question, got[2]) == ()


class TestTheLawsAreDeclaredOnce:
    def test_the_speed_law_and_the_force_law_have_one_record(self):
        from glm_universal.reasoning import derivation_planner as dp
        from glm_universal.reasoning import physics_laws as pl
        assert dp.LAWS["speed"] is pl.LAWS["speed"]
        assert dp.LAWS["force"] is pl.LAWS["force"]
        assert sf.FORMS_BY_ID["average-speed"].says == pl.LAWS["speed"].says
        assert sf.FORMS_BY_ID["force"].says == pl.LAWS["force"].says

    def test_a_law_refuses_a_zero_divisor_instead_of_raising(self):
        from glm_universal.reasoning import physics_laws as pl
        with pytest.raises(pl.LawRefusal):
            pl.LAWS["speed"].value(Fraction(120), Fraction(0))
        with pytest.raises(sf.FormRefusal):
            sf.solve("average-speed", Fraction(120), Fraction(0))


class TestTheWiring:
    @pytest.mark.parametrize("question,fragment", [
        ("what is 25% of 160", "40"),
        ("what is log2(32)", "32"),
        ("what is the modulus of 3+4i", "5"),
        ("find the roots of x^2 - 5x + 6 = 0", "x = 2"),
        ("find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9",
         "12x^2 - 4x + 7"),
        ("what is the maximum height of a projectile launched at 30 degrees "
         "with 20 m/s and g = 10 m/s^2", "5"),
        ("what is the energy of a photon with wavelength 400 nm", "4.97"),
    ])
    def test_a_school_question_answers_on_the_ordinary_path(self, question,
                                                            fragment):
        answer = ask_routed(GeometricSession(), question)
        assert answer.ok
        assert fragment in (answer.answer or "")

    def test_the_planner_holds_the_frame(self):
        from glm_universal.runtime import semantic_plan as sp
        assert "school" in [name for name, _frame in sp.FRAMES]

    def test_a_school_form_goes_to_the_planner_before_the_symbolic_frame(self):
        from glm_universal.runtime.router import reader_of
        assert reader_of("find the roots of x^2 - 5x + 6 = 0") == "planner"
        assert reader_of("find the roots of the quadratic equation "
                         "x^2 - 5x + 6 = 0") == "planner"
