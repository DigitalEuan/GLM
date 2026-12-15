"""Phase 107 -- the rest of track P.

``studies/DERIVATION_TWO_STUDY.md`` declares marks Q1-Q11 before any code
(:mod:`glm_universal.evaluation.derivation_two_cases`).  These tests hold the
facts the round rests on at a sampled scale; the full measurement is
``python3 -m glm_universal.tools derivation-two``.

*Last altered 15 December 2026 (Phase 293, `BUILD_ORDER.md` #4): the
information-inequality frame reads through the typed planner's law -- all 16
declared inequalities give their declared verdict through
`ask_information_inequality`, every answer that stops at the law's verdict
equals the law's own answer, the beyond-Shannon and five-variable fallbacks
stand, a patched planner reader answers (so the frame has no reader of its
own), and scripts verify with their mutants rejected.*

*Last altered 15 December 2026 (Phase 289, `BUILD_ORDER.md` #4): the
rate-distortion frame reads through the typed planner's law, its four tight
sources answer with the law's own answer, the one gap source keeps Phase 118's
whole-range reading, and the program's matrix distortion refusal passes to the
matrix frame.*
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.evaluation import derivation_two_cases as C
from glm_universal.evaluation import question_set_b_cases as qc
from glm_universal.reasoning import coding_theory as CT
from glm_universal.reasoning import fft_derivation as FD
from glm_universal.reasoning import info_inequality as II
from glm_universal.runtime import derivation_two_frames as DF
from glm_universal.runtime import derivation_two_report as R
from glm_universal.runtime import question_frames as qf


class TestInequalities(unittest.TestCase):

    def test_subadditivity_has_a_certificate(self):
        v = II.decide(II.parse_problem("|- H(X) + H(Y) >= H(X,Y)"))
        self.assertEqual(v.kind, "proved")
        self.assertEqual(v.lines(), ["H(X) + H(Y) - H(X,Y) = I(X;Y)"])

    def test_superadditivity_has_a_counterexample(self):
        v = II.decide(II.parse_problem("|- H(X,Y) >= H(X) + H(Y)"))
        self.assertEqual(v.kind, "NOT_VALID")
        self.assertIsNotNone(v.distribution)

    def test_declared_inequalities(self):
        self.assertTrue(R.inequality_marks(run_scripts=False)["met"])

    def test_battery_sample(self):
        out = R.inequality_battery(60)
        self.assertEqual(out["unsound"], 0)
        self.assertEqual(out["undecided"], 0)
        self.assertEqual(out["script_failures"], 0)


class TestCodes(unittest.TestCase):

    def test_an_ambiguous_code_and_its_string(self):
        words = ["0", "01", "10"]
        self.assertFalse(CT.sardinas_patterson(words)[0])
        s, a, b = CT.ambiguous_string(words)
        self.assertEqual("".join(a), s)
        self.assertEqual("".join(b), s)
        self.assertNotEqual(a, b)

    def test_kraft_and_the_canonical_code(self):
        self.assertEqual(CT.kraft_sum([1, 2, 2], 2), Fraction(1))
        code = CT.canonical_prefix_code([1, 2, 3, 3])
        self.assertEqual(code, ["0", "10", "110", "111"])
        self.assertTrue(CT.is_prefix_free(code))

    def test_declared_codes_and_rate_distortion(self):
        self.assertTrue(R.code_marks(run_scripts=False)["met"])
        self.assertTrue(R.rd_marks(run_scripts=False)["met"])

    def test_battery_sample(self):
        out = R.code_battery(80)
        self.assertEqual(out["disagreements"], 0)
        self.assertEqual(out["kraft_violations"], 0)
        self.assertEqual(out["construction_failures"], 0)


class TestThePrefixFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 279: one reader and one refusal model.

    Declared before the frame was rewired: the frame's phrasing gives exactly
    the answer the planner's law gives, the frame parses nothing itself (a
    patched planner reader is what answers), its declared `KRAFT_VIOLATED`
    code stays, and a length that is not a whole number is refused by the
    planner's law rather than by a second reader.
    """

    def test_the_frames_phrasing_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        question = C.PREFIX_CONSTRUCTIONS[0][1]
        rd = DF.read_operation(question)
        got = dp.ask_prefix_code(question)
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, got["answer"])
        self.assertTrue(rd.value.startswith("prefix code 0, 10, 110, 111 "))

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp

        def fake(text):
            return {"ok": True, "answer": "prefix code X (Kraft sum 1 <= 1)",
                    "value": "1", "plan": [], "law": "prefix code",
                    "precondition": None, "witness": "", "lengths": [1],
                    "alphabet": 2}

        with mock.patch.object(dp, "ask_prefix_code", fake):
            rd = DF.read_operation("construct prefix code with lengths 1")
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "prefix code X (Kraft sum 1 <= 1)")

    def test_the_kraft_refusal_keeps_the_frames_declared_code(self):
        rd = DF.read_operation("construct prefix code with lengths 1, 1, 2")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "KRAFT_VIOLATED")
        self.assertIn("5/4", rd.value)

    def test_a_length_that_is_not_whole_is_the_planners_refusal(self):
        rd = DF.read_operation("construct prefix code with lengths 3/2, 2")
        self.assertFalse(rd.answered)
        self.assertIn("whole numbers", rd.value)


class TestOperations(unittest.TestCase):

    def test_declared_maxent_eigen_and_the_rest(self):
        self.assertTrue(R.maxent_marks(run_scripts=False)["met"])
        self.assertTrue(R.eigen_marks(run_scripts=False)["met"])
        self.assertTrue(R.other_marks(run_scripts=False)["met"])

    def test_declared_refusals(self):
        self.assertTrue(R.refusal_marks()["met"])

    def test_an_eight_point_fft(self):
        f = FD.derive_fft(8)
        self.assertEqual(f.n, 8)
        self.assertEqual(f.stages, 3)
        self.assertEqual(f.output_order, [0, 4, 2, 6, 1, 5, 3, 7])


class TestTheUniqueFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 280: one reader for the code frame.

    Declared before the frame was rewired: every declared code of the program
    reads through the typed planner's law with the program's own verdict -- 8
    of 8, 0 wrong; the frame's phrasing gives exactly the law's answer; a
    patched planner reader is what answers, which shows the frame has no reader
    of its own; the refused `NOT_UD` code stays; and an alphabet smaller than
    the words use is refused by the law.
    """

    def test_every_declared_code_of_the_program_answers_in_the_law(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, ud, pf, kraft, amb in C.CODES:
            got = dp.ask_unique_decodability(q)
            self.assertTrue(got["ok"], cid)
            v = got["verdict"]
            self.assertEqual((v.unique, v.prefix_free, v.kraft),
                             (ud, pf, Fraction(kraft)), cid)
            self.assertEqual(amb is None, v.ambiguous is None, cid)
            if amb is not None:
                self.assertEqual(v.ambiguous[0], amb, cid)

    def test_the_frames_phrasing_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        question = C.CODES[0][1]
        rd = DF.read_operation(question)
        got = dp.ask_unique_decodability(question)
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, got["answer"])
        self.assertTrue(rd.value.startswith("uniquely decodable (a prefix "
                                            "code)"))

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp

        def fake(text):
            return {"ok": True, "answer": "uniquely decodable (patched)",
                    "value": "1", "plan": [], "law": "unique decodability",
                    "precondition": None, "witness": "",
                    "verdict": CT.decide_words(["0"])}

        with mock.patch.object(dp, "ask_unique_decodability", fake):
            rd = DF.read_operation("decide unique decodability: 0")
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "uniquely decodable (patched)")

    def test_the_not_ud_refusal_keeps_the_frames_declared_code(self):
        rd = DF.read_operation("decide unique decodability: 0, 01, 10")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "NOT_UD")
        self.assertIn("010", rd.value)

    def test_an_alphabet_smaller_than_the_words_use_is_the_laws_refusal(self):
        rd = DF.read_operation("decide unique decodability: 0, 10 over 1 "
                               "symbols")
        self.assertFalse(rd.answered)
        self.assertIn("1 declared", rd.value)


class TestTheMaximumEntropyFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 281: one reader for the entropy frame.

    Declared before the frame was rewired: every declared problem of the
    program reads through the typed planner's law with the program's own
    density and entropy -- 4 of 4, 0 wrong; the frame's answer is exactly the
    law's; a patched planner reader is what answers, which shows the frame has
    no reader of its own; and the program's `UNBOUNDED` refusal stays the
    frame's.
    """

    def test_every_declared_problem_answers_in_the_law(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, density, entropy in C.MAXENT:
            got = dp.ask_maximum_entropy(q)
            self.assertTrue(got["ok"], cid)
            self.assertIn(f"f*(x) = {density}", got["answer"], cid)
            self.assertIn(f"h = {entropy} nats", got["answer"], cid)

    def test_the_frames_answer_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, _density, _entropy in C.MAXENT:
            rd = DF.read_operation(q)
            self.assertTrue(rd.answered, cid)
            self.assertEqual(rd.value, dp.ask_maximum_entropy(q)["answer"], cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp

        from glm_universal.reasoning import maxent as ME
        record = ME.maximum_entropy("(-inf,inf)", "mean mu and variance sigma^2")

        def fake(text):
            return {"ok": True, "answer": "f*(x) = patched", "value": "0",
                    "plan": [], "law": "maximum entropy", "precondition": None,
                    "witness": "", "record": record}

        with mock.patch.object(dp, "ask_maximum_entropy", fake):
            rd = DF.read_operation(C.MAXENT[0][1])
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "f*(x) = patched")

    def test_the_programs_refusal_is_the_frames(self):
        rd = DF.read_operation("derive maximum entropy density on "
                               "(-inf, inf) with mean mu")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "UNBOUNDED")
        self.assertIn("not integrable", rd.value)

    def test_a_declaration_failure_is_unreadable(self):
        rd = DF.read_operation("derive maximum entropy density on [a, b] "
                               "with mean")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "UNREADABLE")


class TestTheEigenvalueFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 282: one reader for the eigenvalue frame.

    Declared before the frame was rewired: every declared problem of the
    program reads through the typed planner's law with the program's own
    eigenvalue, index range and eigenfunction -- 6 of 6, 0 wrong; the frame's
    answer is exactly the law's; a patched planner reader is what answers,
    which shows the frame has no reader of its own; the program's
    `UNDERDETERMINED` refusal stays the frame's; and a Robin end the law
    refuses still goes to the frame that solves it.
    """

    def test_the_frames_answer_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, _lam, _idx, _ef in C.EIGEN:
            rd = DF.read_operation(q)
            self.assertTrue(rd.answered, cid)
            self.assertEqual(rd.value, dp.ask_eigenvalue_problem(q)["answer"],
                             cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp
        from glm_universal.reasoning import spectral as SP
        eigen = SP.eigenvalue_problem("d2(y)/dx2 + lambda*y = 0",
                                      ["y(0) = 0", "y(L) = 0"])

        def fake(text):
            return {"ok": True, "answer": "lambda_n = patched", "value": "0",
                    "plan": [], "law": "eigenvalue problem",
                    "precondition": None, "witness": "", "eigen": eigen,
                    "parts": ["d2(y)/dx2 + lambda*y = 0", "y(0) = 0",
                              "y(L) = 0"]}

        with mock.patch.object(dp, "ask_eigenvalue_problem", fake):
            rd = DF.read_operation(C.EIGEN[0][1])
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "lambda_n = patched")

    def test_the_programs_underdetermined_refusal_is_the_frames(self):
        rd = DF.read_operation("solve eigenvalue problem for y(x): "
                               "d2(y)/dx2 + lambda*y = 0")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "UNDERDETERMINED")

    def test_a_robin_end_still_goes_to_the_robin_frame(self):
        #  The law refuses a Robin end TRANSCENDENTAL; the frame that solves
        #  Robin problems then reads it, and its own refusal is the one shown.
        rd = DF.read_operation("solve eigenvalue problem for y(x): "
                               "d2(y)/dx2 + lambda*y = 0; "
                               "y(0) + d(y)/dx(0) = 0; "
                               "y(L) + d(y)/dx(L) = 0")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "UNSUPPORTED")
        self.assertIn("Robin conditions", rd.value)


class TestTheTransmissionFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 283: one reader for the transmission frame.

    Declared before the frame was rewired: every declared potential of the
    program reads through the typed planner's law with the program's own
    coefficient -- 5 of 5, 0 wrong; the frame's answer is exactly the law's; a
    patched planner reader is what answers, which shows the frame has no reader
    of its own; and the program's `UNREADABLE` refusal stays the frame's.
    """

    def test_the_frames_answer_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, coefficient in C.SCATTERING:
            got = dp.ask_transmission(q)
            self.assertTrue(got["ok"], cid)
            self.assertEqual(got["value"], coefficient, cid)
            rd = DF.read_operation(q)
            self.assertTrue(rd.answered, cid)
            self.assertEqual(rd.value, got["answer"], cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp
        from glm_universal.reasoning import spectral as SP
        record = SP.transmission("alpha*delta(x)")

        def fake(text):
            return {"ok": True, "answer": "T = patched", "value": "0",
                    "plan": [], "law": "transmission", "precondition": None,
                    "witness": "", "scattering": record}

        with mock.patch.object(dp, "ask_transmission", fake):
            rd = DF.read_operation(C.SCATTERING[0][1])
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "T = patched")

    def test_the_programs_refusal_is_the_frames(self):
        rd = DF.read_operation("derive transmission coefficient for V(x) = 3")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "UNREADABLE")
        self.assertIn("cannot read the term", rd.value)

    def test_a_step_with_its_energy_side_unsaid_is_the_laws_refusal(self):
        rd = DF.read_operation(
            "derive transmission coefficient for V(x) = V0*step(x)")
        self.assertFalse(rd.answered)
        self.assertIn("say whether E > V0 or E < V0", rd.value)


class TestTheFFTFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 284: one reader for the FFT frame.

    Declared before the frame was rewired: every declared transform of the
    program reads through the typed planner's law with the program's own
    stages, butterflies, twiddles and orders -- 4 of 4, 0 wrong; the frame's
    answer is exactly the law's; a patched planner reader is what answers, which
    shows the frame has no reader of its own; and the program's
    `NOT_POWER_OF_TWO` refusal stays the frame's.
    """

    def test_the_frames_answer_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, stages, flies, twiddles, _out, _in in C.FFT:
            got = dp.ask_fft(q)
            self.assertTrue(got["ok"], cid)
            self.assertEqual(got["fft"].stages, stages, cid)
            self.assertEqual(len(got["fft"].butterflies), flies, cid)
            self.assertEqual(got["fft"].nontrivial_twiddles, twiddles, cid)
            rd = DF.read_operation(q)
            self.assertTrue(rd.answered, cid)
            self.assertEqual(rd.value, got["answer"], cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp
        from glm_universal.reasoning import fft_derivation as FD
        record = FD.derive_fft(8, "dif")

        def fake(text):
            return {"ok": True, "answer": "3 stages, patched", "value": "0",
                    "plan": [], "law": "fft", "precondition": None,
                    "witness": "", "fft": record}

        with mock.patch.object(dp, "ask_fft", fake):
            rd = DF.read_operation(C.FFT[0][1])
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "3 stages, patched")

    def test_the_programs_refusal_is_the_frames(self):
        rd = DF.read_operation("derive decimation-in-frequency fft for N = 6")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "NOT_POWER_OF_TWO")
        self.assertIn("not a power of two", rd.value)


class TestTheRatePosteriorFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 287: one reader for the rate-posterior frame.

    Declared before the frame was rewired: every declared posterior of the
    program reads through the typed planner's law with the program's own
    normalising constant or formula, mode, grid peak and guard flag -- 4 of 4,
    0 wrong; the frame's answer is exactly the law's, its script verifies and
    its mutant is rejected; a patched planner reader is what answers, which
    shows the frame has no reader of its own; and the program's `INCONSISTENT`
    refusal stays the frame's.
    """

    def test_the_frames_answer_is_the_planners_answer(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, const, mode, peak, guard in C.POSTERIOR:
            got = dp.ask_rate_posterior(q)
            self.assertTrue(got["ok"], cid)
            post = got["posterior"]
            self.assertEqual(post.constant, const, cid)
            self.assertEqual(post.mode, mode, cid)
            if peak is not None:
                self.assertEqual(str(post.peak), peak, cid)
                self.assertEqual(post.peak == post.guard, guard, cid)
            rd = DF.read_operation(q)
            self.assertTrue(rd.answered, cid)
            self.assertEqual(rd.value, got["answer"], cid)
            self.assertTrue(qf.run_gate(rd.script, 20)[0], cid)
            mut = DF.mutated_operation(q)
            self.assertFalse(qf.run_gate(mut.script, 20)[0], cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp
        record = CT.rate_posterior(3, 20, True)

        def fake(text):
            return {"ok": True, "answer": "posterior density patched",
                    "value": "0", "plan": [], "law": "rate posterior",
                    "precondition": None, "witness": "",
                    "posterior": record}

        with mock.patch.object(dp, "ask_rate_posterior", fake):
            rd = DF.read_operation(C.POSTERIOR[1][1])
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "posterior density patched")

    def test_the_programs_refusal_is_the_frames(self):
        rd = DF.read_operation("derive rate posterior for k = 5 errors in "
                               "n = 3 bits")
        self.assertFalse(rd.answered)
        self.assertEqual(rd.code, "INCONSISTENT")
        self.assertIn("cannot be observed", rd.value)


class TestTheRateDistortionFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 289: one reader for the rate-distortion frame.

    Declared before the frame was rewired: every declared source of the
    program reads through the typed planner's law with its own function, tight
    end, zero point and gap flag -- 5 of 5, 0 wrong; the four sources whose
    bound is tight give the frame the law's own answer, and the one gap source
    keeps Phase 118's whole-range reading; a patched planner reader is what
    answers, which shows the frame has no reader of its own; the program's
    `UNSUPPORTED` refusal passes to the matrix frame; and every script verifies
    with its mutant rejected.
    """

    def test_every_declared_source_answers_through_the_law(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, q, fn, tight, zero, gap in C.RATE_DISTORTION:
            got = dp.ask_rate_distortion(q)
            self.assertTrue(got["ok"], cid)
            r = got["rd"]
            self.assertEqual(
                (r.function, r.tight_end, r.zero_from, r.gap),
                (fn, tight, zero, gap), cid)
            rd = DF.read_operation(q)
            self.assertTrue(rd.answered, cid)
            if gap:
                self.assertIn("NOT_TIGHT", rd.value, cid)
                self.assertIn("Past D =", rd.value, cid)
            else:
                self.assertEqual(rd.value, got["answer"], cid)
            self.assertTrue(qf.run_gate(rd.script, 20)[0], cid)
            mut = DF.mutated_operation(q)
            self.assertFalse(qf.run_gate(mut.script, 20)[0], cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp
        record = CT.hamming_rate_distortion("bernoulli(1/4)", "hamming")

        def fake(text):
            return {"ok": True, "answer": "R(D) patched", "value": "0",
                    "plan": [], "law": "rate distortion",
                    "precondition": None, "witness": "", "rd": record}

        with mock.patch.object(dp, "ask_rate_distortion", fake):
            rd = DF.read_operation(C.RATE_DISTORTION[1][1])
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "R(D) patched")

    def test_the_programs_refusal_passes_to_the_matrix_frame(self):
        from glm_universal.reasoning import derivation_planner as dp
        text = next(q for cid, q, code in C.REFUSALS
                    if cid == "rd-non-hamming")
        got = dp.ask_rate_distortion(text)
        self.assertFalse(got["ok"])
        self.assertEqual(got["witness"], "UNSUPPORTED")
        rd = DF.read_operation(text)
        self.assertTrue(rd.answered)
        self.assertIn("D_max = 2/3", rd.value)


class TestTheInformationInequalityFrameReadsThroughTheLaw(unittest.TestCase):
    """`BUILD_ORDER.md` #4, Phase 293: one reader for the inequality frame.

    Declared before the frame was rewired: every declared inequality of the
    program reads through the typed planner's law with its declared verdict --
    16 of 16, 0 wrong; an answer that stops at the law's verdict equals the
    law's own answer, while the beyond-Shannon and five-variable cases keep
    their Phase 118 and Phase 119 readings; a patched planner reader is what
    answers, which shows the frame has no reader of its own; the program's
    `UNREADABLE` refusal stays the frame's; and scripts verify with their
    mutants rejected.
    """

    def test_every_declared_inequality_answers_through_the_law(self):
        from glm_universal.reasoning import derivation_planner as dp
        for cid, question, want in C.INEQUALITIES:
            got = dp.ask_information_inequality(question)
            self.assertTrue(got["ok"], cid)
            self.assertEqual(got["value"], want, cid)
            self.assertEqual(got["verdict"].kind, want, cid)
            rd = DF.read_operation(question)
            if want == "proved":
                self.assertTrue(rd.answered, cid)
                self.assertEqual(rd.value, got["answer"], cid)
            elif want == "NOT_VALID":
                self.assertFalse(rd.answered, cid)
                self.assertEqual(rd.code, "NOT_VALID", cid)
                self.assertEqual(rd.value, got["answer"], cid)
            else:
                self.assertTrue(rd.script, cid)

    def test_the_frame_has_no_reader_of_its_own(self):
        from unittest import mock
        from glm_universal.reasoning import derivation_planner as dp
        question = C.INEQUALITIES[0][1]
        real = dp.ask_information_inequality(question)

        def fake(text):
            out = dict(real)
            out["answer"] = "information inequality patched"
            return out

        with mock.patch.object(dp, "ask_information_inequality", fake):
            rd = DF.read_operation(question)
        self.assertTrue(rd.answered)
        self.assertEqual(rd.value, "information inequality patched")

    def test_the_fallbacks_and_unreadable_refusal_stand(self):
        from glm_universal.reasoning import derivation_planner as dp
        questions = dict((cid, q) for cid, q, _ in C.INEQUALITIES)
        refusals = dict((cid, q) for cid, q, _ in C.REFUSALS)
        zhang = questions["zhang-yeung"]
        got = dp.ask_information_inequality(zhang)
        rd = DF.read_operation(zhang)
        self.assertTrue(rd.answered)
        self.assertNotEqual(rd.value, got["answer"])
        five = DF.read_operation(refusals["inequality-five-variables"])
        self.assertTrue(five.answered)
        bad = DF.read_operation(refusals["inequality-unreadable"])
        self.assertFalse(bad.answered)
        self.assertEqual(bad.code, "UNREADABLE")

    def test_scripts_verify_and_mutants_are_rejected(self):
        for question in (C.INEQUALITIES[0][1], C.INEQUALITIES[10][1],
                         C.INEQUALITIES[14][1],
                         dict((cid, q) for cid, q, _ in C.REFUSALS)[
                             "inequality-five-variables"]):
            rd = DF.read_operation(question)
            self.assertTrue(qf.run_gate(rd.script, 20)[0], question)
            mut = DF.mutated_operation(question)
            self.assertFalse(qf.run_gate(mut.script, 20)[0], question)


class TestReadings(unittest.TestCase):

    def test_scripts_verify_and_mutants_fail(self):
        for q in (C.INEQUALITIES[0][1], C.CODES[0][1],
                  C.RATE_DISTORTION[0][1], C.MAXENT[0][1], C.EIGEN[0][1],
                  C.SCATTERING[0][1]):
            rd = DF.read_operation(q)
            self.assertTrue(qf.run_gate(rd.script, 20)[0], q)
            mut = DF.mutated_operation(q)
            self.assertFalse(qf.run_gate(mut.script, 20)[0], q)

    def test_outside_rest_of_class_p(self):
        items = qc.outside()
        for idx, frag in C.OUTSIDE_P2:
            rd = qf.read(items[idx].text)
            self.assertTrue(rd.answered, idx)
            self.assertIn(frag, rd.value, idx)
            self.assertTrue(rd.gate[0], idx)

    def test_declared_refusals_stay_unframed(self):
        # Phase 120 answers the three with its explanation frames, tried
        # after every other frame (``explanation_cases.PREVIOUSLY_REFUSED``);
        # no frame before them reads any of the three.
        items = qc.outside()
        saved = qf.EXPLANATIONS
        try:
            qf.EXPLANATIONS = False
            for idx in C.STAYS_REFUSED:
                self.assertIsNone(qf.frame_of(items[idx].text), idx)
        finally:
            qf.EXPLANATIONS = saved

    def test_the_switch_restores_the_frame_layer(self):
        idx = C.OUTSIDE_P2[0][0]
        saved = qf.DERIVATIONS_TWO
        try:
            qf.DERIVATIONS_TWO = False
            self.assertIsNone(qf.frame_of(qc.outside()[idx].text))
            self.assertIsNone(qf.frame_of(C.CODES[0][1]))
        finally:
            qf.DERIVATIONS_TWO = saved


class TestLean(unittest.TestCase):

    def test_lean_file(self):
        self.assertTrue(R.lean_mark()["met"])


if __name__ == "__main__":
    unittest.main()
