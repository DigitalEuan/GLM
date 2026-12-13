"""Tests for ``glm_universal.reasoning.hidden_memory`` -- the note's verification step.

*Created 9 December 2026* (the `hidden_memory` round; mark I1 of
`studies/HIDDEN_MEMORY_STUDY.md` §3).

The supplied note says: verify the benchmark before measuring anything.  Three
facts must hold, and this file is the check of them:

* the hidden family contains configurations with the same visible state,
  different hidden state and different futures;
* the Markov control contains none;
* a predictor given the hidden state is exact on both, so the task is solvable.

Two further tests guard the study's own reading of this package: the tree
already carries state across steps, and the module builds no float.
"""
import io
import unittest
from contextlib import redirect_stdout
from fractions import Fraction

from glm_universal import tools
from glm_universal.reasoning import hidden_memory as hm
from glm_universal.reasoning import hidden_memory_words as words


class BenchmarkVerification(unittest.TestCase):
    """The note's step 1, on the whole declared family."""

    def test_family_is_every_rule(self) -> None:
        self.assertEqual(len(hm.rules()), 3 * 8 * 8 * 4)
        self.assertEqual(len(set(hm.rules())), len(hm.rules()))

    def test_split_is_disjoint_and_complete(self) -> None:
        build, held_out = hm.split()
        self.assertEqual(len(build) + len(held_out), len(hm.rules()))
        self.assertEqual(set(build) & set(held_out), set())
        self.assertEqual(set(build) | set(held_out), set(hm.rules()))
        self.assertGreater(len(held_out), 0)

    def test_hidden_family_separates(self) -> None:
        v = hm.verification()
        self.assertGreater(v["hidden_separating"], 0)
        w = v["witness"]
        rule = hm.Rule(*w["rule"])
        x, a = w["x"], w["action"]
        self.assertNotEqual(w["y1"], w["y2"])
        self.assertNotEqual(hm.hidden_next(rule, x, w["y1"], a)[0],
                            hm.hidden_next(rule, x, w["y2"], a)[0])

    def test_markov_control_does_not_separate(self) -> None:
        self.assertEqual(hm.verification()["markov_separating"], 0)

    def test_oracle_is_exact_on_both(self) -> None:
        v = hm.verification()
        self.assertEqual(v["oracle_hits_hidden"], v["oracle_total_hidden"])
        self.assertEqual(v["oracle_hits_markov"], v["oracle_total_markov"])
        self.assertGreater(v["oracle_total_hidden"], 0)

    def test_the_benchmark_is_verified(self) -> None:
        v = hm.verification()
        self.assertTrue(v["verified"])
        self.assertTrue(hm.report().startswith("hidden-memory benchmark, verified"))

    def test_verification_is_deterministic(self) -> None:
        self.assertEqual(hm.verification(), hm.verification())

    def test_no_float_is_built_on_the_path(self) -> None:
        allowed = (int, bool, str, type(None), tuple, list, dict)

        def walk(value) -> None:
            self.assertIsInstance(value, allowed, f"a {type(value).__name__} reached the result")
            if isinstance(value, dict):
                for key, item in value.items():
                    walk(key)
                    walk(item)
            elif isinstance(value, (list, tuple)):
                for item in value:
                    walk(item)

        walk(hm.verification())

    def test_visible_state_is_shared_by_four_hidden_states(self) -> None:
        for x in range(hm.VISIBLE):
            ys = {y for x2, y in hm.configurations() if x2 == x}
            self.assertEqual(len(ys), hm.HIDDEN)


class TheMeasurement(unittest.TestCase):
    """I3 on the held-out rules: exact fractions, and this round's reading."""

    def test_the_figures_are_exact_fractions(self) -> None:
        m = hm.measurement()
        for name in ("no memory", "memory", "history", "oracle"):
            self.assertIsInstance(m["hidden"][name], Fraction)
            self.assertIsInstance(m["control"][name], Fraction)
        self.assertEqual(m["hidden"]["oracle"], Fraction(1))
        self.assertEqual(m["control"]["oracle"], Fraction(1))

    def test_the_predictions_are_counted_not_sampled(self) -> None:
        m = hm.measurement()
        self.assertEqual(m["predictions"],
                         m["held_out_rules"] * hm.VISIBLE * hm.HIDDEN
                         * (1 << hm.WALK) * hm.WALK)

    def test_the_gain_is_pinned_under_the_floor(self) -> None:
        """Pinned: the best register's gain, and that it is under the floor."""
        m = hm.measurement("triple")
        self.assertEqual(m["gain"], Fraction(235, 49152))
        self.assertLess(m["gain"], hm.MIN_GAIN)

    def test_the_floor_is_declared(self) -> None:
        self.assertEqual(hm.MIN_GAIN, Fraction(1, 100))

    def test_no_register_meets_the_floor(self) -> None:
        """Pinned: I3 is not met, and a pass would have to be re-read."""
        for name in hm.REGISTERS:
            m = hm.measurement(name)
            self.assertFalse(m["meets_floor"], name)
            self.assertFalse(m["bar_met"], name)

    def test_the_ablations_show_the_register_carries_history(self) -> None:
        c = hm.controls("triple")
        self.assertLess(c["gain_after_reset"], 0)
        self.assertLess(c["gain_after_shuffle"], c["gain_after_reset"])
        self.assertLess(c["gain_after_shuffle"], c["gain"])

    def test_the_three_registers_are_declared(self) -> None:
        self.assertEqual(hm.REGISTERS, {"low-bits": 2, "observation": 3, "triple": 7})
        for name, bits in hm.REGISTERS.items():
            m = hm.measurement(name)
            self.assertEqual(m["memory_bits"], bits)
            self.assertEqual(m["memory_states"], 1 << bits)

    def test_the_triple_register_gains_and_the_others_do_not(self) -> None:
        """Pinned: the round's finding, one register at a time."""
        low = hm.measurement("low-bits")["hidden"]
        observation = hm.measurement("observation")["hidden"]
        triple = hm.measurement("triple")["hidden"]
        self.assertLessEqual(low["memory"], low["no memory"])
        self.assertEqual(observation["memory"], observation["no memory"])
        self.assertGreater(triple["memory"], triple["no memory"])
        control = hm.measurement("triple")["control"]
        self.assertEqual(control["memory"], control["no memory"])

    def test_memory_does_not_gain_on_this_benchmark(self) -> None:
        """Pinned: the 2-bit register the first run used gains nothing."""
        m = hm.measurement()
        self.assertLessEqual(m["hidden"]["memory"], m["hidden"]["no memory"])
        self.assertEqual(m["control"]["memory"], m["control"]["no memory"])

    def test_the_no_memory_system_is_below_the_oracle(self) -> None:
        m = hm.measurement()
        self.assertLess(m["hidden"]["no memory"], m["hidden"]["oracle"])


class TheTreeAlreadyCarriesState(unittest.TestCase):
    """The correction of 9 December 2026: this package does keep state.

    The first draft of the study said no module kept state between transitions.
    It was wrong, and these two facts are the ones that matter for the note's
    history-buffer baseline and for its memory condition.
    """

    def test_a_session_keeps_its_history(self) -> None:
        from glm_universal.runtime.session import GeometricSession

        self.assertTrue(hasattr(GeometricSession, "history"))
        self.assertTrue(hasattr(GeometricSession, "clear_history"))

    def test_a_conversation_keeps_a_question_open_across_turns(self) -> None:
        from glm_universal.runtime import conversation

        self.assertTrue(hasattr(conversation.Conversation, "open_tie"))
        self.assertTrue(hasattr(conversation.Conversation, "open_ties"))


class TheBenchmarkInWords(unittest.TestCase):
    """The frame of `hidden_memory_words`, and the eight declared questions.

    *Last altered 13 December 2026 (the round declared in
    `ENGINEERING_LANGUAGE_STUDY.md` §19).*
    """

    def test_the_frame_checks_hold(self) -> None:
        r = words.checks_report()
        self.assertEqual(r["checks"], 8)
        self.assertEqual(r["failed"], [])

    def test_the_declared_set_scores_with_no_wrong(self) -> None:
        r = words.surface()
        self.assertEqual(r["questions"], 8)
        self.assertEqual(r["counts"], {"correct": 6, "wrong": 0,
                                       "refused": 0, "correct-refusal": 2})
        self.assertEqual(r["wrong"], [])

    def test_the_rule_count_is_the_whole_family(self) -> None:
        verdict, got, _ = words.answer(
            "how many rules does the hidden memory benchmark enumerate")
        self.assertEqual(verdict, "answered")
        self.assertIn("768", got.text)
        self.assertEqual(dict(got.values)["rules"], "768")

    def test_the_control_separates_nothing(self) -> None:
        verdict, got, _ = words.answer(
            "does the markov control separate them")
        self.assertEqual(verdict, "answered")
        self.assertEqual(dict(got.values)["markov_separating"], "0")

    def test_the_gain_is_under_the_floor_and_said_to_be(self) -> None:
        verdict, got, _ = words.answer(
            "did the seven-bit register clear the floor")
        self.assertEqual(verdict, "answered")
        self.assertIn("235/49152", got.text)
        self.assertIn("under the floor 1/100", got.text)
        self.assertNotIn("met", got.text)

    def test_a_longer_walk_refuses_by_name(self) -> None:
        verdict, _, reason = words.answer(
            "what will the hidden memory benchmark show on a longer walk")
        self.assertEqual(verdict, "refused")
        self.assertTrue(reason.startswith("HIDDEN_MEMORY_NOT_MEASURED"), reason)

    def test_the_hidden_state_refuses_by_name(self) -> None:
        verdict, _, reason = words.answer(
            "which hidden state does the machine have after ten steps")
        self.assertEqual(verdict, "refused")
        self.assertTrue(reason.startswith("HIDDEN_STATE_NOT_VISIBLE"), reason)

    def test_a_question_outside_the_benchmark_is_unread(self) -> None:
        self.assertEqual(words.answer("what is the capital of France")[0],
                         "unread")

    def test_no_float_is_built_on_the_path(self) -> None:
        self.assertIsInstance(words.RECORDED["gain"], Fraction)
        for q in words.answer(
                "did the seven-bit register clear the floor")[1].values.items():
            self.assertIsInstance(q[1], str)

    def test_the_tool_line_prints_the_figures(self) -> None:
        class Args:
            verify_only = True
            json = False

        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(tools._hidden_memory(Args()), 0)
        text = out.getvalue()
        self.assertIn("hidden-memory benchmark, verified", text)
        self.assertIn("768", text)
        self.assertIn("6 correct, 2 correct refusals, 0 wrong", text)


if __name__ == "__main__":
    unittest.main()
