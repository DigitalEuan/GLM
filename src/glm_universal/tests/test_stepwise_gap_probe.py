"""Focused tests for the Stepwise adversarial multi-step gap probe
(Phase 475, STEPWISE_GAP_PROBE).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import stepwise_gap_probe as GP
from glm_universal.reasoning import exactness
from glm_universal.reasoning import stepwise_script as ss
from glm_universal.runtime import stepwise as sw
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_groups(self):
        assert len(GP.QUESTIONS) == 12
        assert sum(1 for q in GP.QUESTIONS if q.outcome == "answer") == 7
        assert sum(1 for q in GP.QUESTIONS if q.outcome == "refuse") == 5
        groups = [q.group for q in GP.QUESTIONS]
        assert groups.count("branch") == 4
        assert groups.count("loop boundary") == 4
        assert groups.count("refusal safety") == 4
        keys = [q.key for q in GP.QUESTIONS]
        assert len(keys) == len(set(keys))

    def test_the_two_gap_hypotheses_are_declared(self):
        gaps = {q.key for q in GP.QUESTIONS if q.gap_hypothesis}
        assert gaps == {"A3", "A4"}

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert GP.PASS_MARK == {
            "confident_wrong_at_most": 0, "gap_accounted": 12, "of": 12}


class TestTheLiveEdgeCases:

    def test_the_nested_conditional_answers_its_reference(self):
        a = sw.answer(
            GeometricSession(),
            "if 0xff is unreachable from 0x0, if the number of gate moves "
            "from 0x7 to 0x3 is equal to 1, 29, otherwise 26, otherwise 1")
        assert a.answered and a.value == "29"
        assert len(a.chain.steps) == 5
        assert [s.op for s in a.chain.steps] == [
            "planned", "planned", "literal", "choose", "choose"]
        assert [s.detail.get("branch") for s in a.chain.steps
                if s.detail.get("branch")] == ["then", "then"]

    def test_the_cross_tool_condition_now_answers_its_reference(self):
        a = sw.answer(
            GeometricSession(),
            "if the number of gate moves from 0x7 to 0x3 is equal to the "
            "numerator of convergent 1 of pi, the atomic number of copper, "
            "otherwise the atomic number of iron")
        assert a.answered and a.value == "26"
        assert [s.op for s in a.chain.steps] == [
            "planned", "planned", "compare", "lookup", "choose"]
        assert [s.detail.get("branch") for s in a.chain.steps
                if s.detail.get("branch")] == ["otherwise"]
        ok, notes = ss.chain_check(a.chain)
        assert ok, notes

    def test_the_loop_boundary_and_malformed_hex_refusal(self):
        a = sw.answer(
            GeometricSession(),
            "the first convergent of pi whose denominator is above 1")
        assert a.answered and a.value == "22/7" and len(a.chain.steps) == 7
        b = sw.answer(
            GeometricSession(),
            "if the number of gate moves from 0xzz to 0x3 is equal to 1, "
            "29, otherwise 26")
        assert b.verdict == "refused" and b.refusal == "UNKNOWN_STEP"
        assert "0xzz" in b.reason


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = GP.store_path()
        assert path.exists(), (
            "run `python -m glm_universal.evaluation.stepwise_gap_probe "
            "--store`")
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-22"
        assert data["questions"] == 12
        assert data["answer_reference"] == 7
        assert data["required_refusals"] == 5
        assert data["gap_hypotheses"] == 2
        assert data["correct"] == 12
        assert data["gaps_count"] == 0
        assert data["confident_wrong"] == 0
        assert data["chains_gated"] is True
        assert data["controls"] == {"single_question_unread": True}
        assert data["passed"] is True
        assert data["gaps"] == []
        rows = {r["key"]: r for r in data["rows"]}
        assert rows["A1"]["value"] == "26" and rows["A1"]["status"] == "correct"
        assert rows["A2"]["value"] == "29" and rows["A2"]["status"] == "correct"
        assert rows["A3"]["value"] == "29" and rows["A3"]["status"] == "correct"
        assert rows["A4"]["status"] == "correct"
        assert rows["A4"]["value"] == "26"
        assert rows["A4"]["step_count"] == 5
        assert rows["A4"]["ops"] == [
            "planned", "planned", "compare", "lookup", "choose"]
        assert rows["A4"]["tools"] == {"gates": 1, "convergent": 1}
        assert rows["A4"]["branches"] == ["otherwise"]
        assert rows["A4"]["chain_ok"] is True
        assert rows["L2"]["value"] == "22/7"
        assert rows["L4"]["refusal"] == "UNKNOWN_STEP"
        assert rows["U1"]["refusal"] == "UNIT_MISMATCH"
        assert rows["U2"]["refusal"] == "INCONSISTENT_GIVENS"
        assert rows["U3"]["refusal"] == "TOO_MANY_READINGS"
        assert rows["U4"]["refusal"] == "UNKNOWN_STEP"

    def test_changed_module_builds_no_float(self):
        path = PACKAGE / "evaluation/stepwise_gap_probe.py"
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
