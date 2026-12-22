"""Focused tests for the Stepwise condition repair
(Phase 476, STEPWISE_CONDITION_REPAIR_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import stepwise_script as ss
from glm_universal.runtime import stepwise as sw
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"

A4 = ("if the number of gate moves from 0x7 to 0x3 is equal to the "
      "numerator of convergent 1 of pi, the atomic number of copper, "
      "otherwise the atomic number of iron")
C2_Q = ("if the numerator of convergent 1 of pi is equal to the numerator "
        "of convergent 1 of 22/7, 29, otherwise 26")
C3_Q = ("if the denominator of convergent 1 of pi is equal to the "
        "denominator of convergent 2 of pi, 29, otherwise 26")
C4_Q = ("if the number of gate moves from 0xzz to 0x3 is equal to the "
        "numerator of convergent 1 of pi, 29, otherwise 26")
C5_Q = A4.replace("the numerator of convergent 1 of pi", "2")
C6_Q = ("if 0xff is unreachable from 0x0, the atomic number of copper, "
        "otherwise the atomic number of iron")


def _steps(a):
    return [s.op for s in a.chain.steps]


def _tools(a):
    out = {}
    for s in a.chain.steps:
        comp = str(s.detail.get("computation", ""))
        if comp.startswith("tool "):
            name = comp.split()[1]
            out[name] = out.get(name, 0) + 1
    return out


def _branches(a):
    return [s.detail.get("branch") for s in a.chain.steps
            if s.detail.get("branch")]


class TestTheDeclaredRepairCases:

    def test_c1_a4_now_answers_the_reference_and_shape(self):
        a = sw.answer(GeometricSession(), A4)
        assert a.answered and a.value == "26"
        assert _steps(a) == ["planned", "planned", "compare", "lookup",
                             "choose"]
        assert _tools(a) == {"gates": 1, "convergent": 1}
        assert _branches(a) == ["otherwise"]
        assert [s.value for s in a.chain.steps[:3]] == [1, 3, "False"]
        assert a.chain.steps[2].detail["symbol"] == "="
        assert a.chain.steps[2].detail["relation"] == "equal"
        # only the taken branch is built: iron, not copper
        labels = " ".join(s.label for s in a.chain.steps).lower()
        assert "iron" in labels and "copper" not in labels

    def test_c2_true_cross_tool_equality_chooses_then(self):
        a = sw.answer(GeometricSession(), C2_Q)
        assert a.answered and a.value == "29"
        assert _steps(a) == ["planned", "planned", "compare", "literal",
                             "choose"]
        assert _tools(a) == {"convergent": 2}
        assert _branches(a) == ["then"]
        assert [s.value for s in a.chain.steps[:3]] == [3, 3, "True"]

    def test_c3_false_cross_tool_equality_chooses_otherwise(self):
        a = sw.answer(GeometricSession(), C3_Q)
        assert a.answered and a.value == "26"
        assert _steps(a) == ["planned", "planned", "compare", "literal",
                             "choose"]
        assert _tools(a) == {"convergent": 2}
        assert _branches(a) == ["otherwise"]
        assert [s.value for s in a.chain.steps[:3]] == [1, 7, "False"]

    def test_c5_numeric_equality_path_is_unchanged(self):
        a = sw.answer(GeometricSession(), C5_Q)
        assert a.answered and a.value == "26"
        assert _steps(a) == ["planned", "lookup", "choose"]
        assert _tools(a) == {"gates": 1}
        assert _branches(a) == ["otherwise"]
        assert a.chain.steps[0].detail["recompute"][0] == "verdict"

    def test_c6_flag_negation_path_is_unchanged(self):
        a = sw.answer(GeometricSession(), C6_Q)
        assert a.answered and a.value == "29"
        assert _steps(a) == ["planned", "lookup", "choose"]
        assert _tools(a) == {"gates": 1}
        assert _branches(a) == ["then"]
        assert a.chain.steps[0].detail["recompute"][0] == "verdict"


class TestRefusalSafety:

    def test_c4_malformed_tool_side_refuses_by_name(self):
        a = sw.answer(GeometricSession(), C4_Q)
        assert not a.answered
        assert a.verdict == "refused"
        assert a.refusal == "UNKNOWN_STEP"
        assert "0xzz" in a.reason
        assert a.chain is None
        assert "29" not in a.value


class TestGatesAndControls:

    def test_every_answered_chain_passes_the_gates(self):
        for q in (A4, C2_Q, C3_Q, C5_Q, C6_Q):
            a = sw.answer(GeometricSession(), q)
            assert a.answered
            ok, notes = ss.chain_check(a.chain)
            assert ok, notes
            assert a.ladder is not None
            assert not a.ladder.drift
            assert a.ladder.gated
            assert a.ladder.read

    def test_the_conservative_control_is_unread(self):
        a = sw.answer(GeometricSession(), "what is the atomic number of iron")
        assert a.verdict == "unread"

    def test_changed_module_builds_no_float(self):
        path = PACKAGE / "runtime/stepwise.py"
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
