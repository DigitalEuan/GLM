"""Tests for the colour conversation over the 1,080 set after the route fix
(Phase 487, ``COLOUR_CONVERSATION_FULL_STUDY``, marks M1-M8 and E1).

*Created 23 December 2026 (Phase 487).*

*Last altered 24 December 2026 (Phase 505: the live conversation also asks the 15 ``untested`` rows through the shipped readable fitted probe of `COLOUR_INDUCTION_STUDY.md` §28, so the live tallies move to 162 right, 164 questions and replies, 1,350 total right and 0 refused; the stored Phase 487 report and its 1,060 right, 20 refused record stay unchanged).*

*Last altered 24 December 2026 (Phase 503: the live measurement follows the
shipped count-probe ask of `COLOUR_INDUCTION_STUDY.md` §26: live fixed
dialogues and tool rows move to `120/000` and `990/000/009`, the live ask
loop is 147 right, 0 wrong, 149 asks, the live conversation is 147 right, 0
wrong, 0 still refused, 149 replies, total 1,330 right, 0 wrong, 20 refused,
and the live cost bound includes the count probes (26 per ask, 78 per query).
The stored Phase 487 report and the stored reports of Phases 481–486 stay
unchanged as the records).*

*Last altered 23 December 2026 (Phase 494: the Phase 481 stored-report and live `arc_right` pins gain `d43fd935` after the line-drawing operator `lines_to_hub` of `COLOUR_INDUCTION_STUDY.md` §17; the synthetic and live conversation figures stay unchanged).*

*Last altered 23 December 2026 (Phase 493: the Phase 481 stored-report and live `arc_right` pins gain `5521c0d9` after the per-object operator `lift_objects` of `COLOUR_INDUCTION_STUDY.md` §16; the synthetic and live conversation figures stay unchanged).*

*Last altered 23 December 2026 (Phase 492: the Phase 481 and live conversation
pins move to the retaken report after the in-vocabulary families `chain3`
and `chain4` join the set: in vocabulary 1,350 queries, 1,183 right, 0 wrong,
167 refused; live baseline answered 1,183; live conversation 1,320 right, 0
wrong, 30 refused).*

*Last altered 23 December 2026 (Phase 491: the Phase 481 stored-report pin
moves to the retaken report after the out-of-vocabulary family
`recolour_by_exact_size` joins the set: in vocabulary 1,170 queries, 1,003
right, 0 wrong, 167 refused; outside 450 queries, 0 right, 0 wrong, 450
refused; 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 490: the Phase 481 stored-report pin
moves to the retaken report after `count_bar` moved in vocabulary and
`diagonal_line` replaced it outside: in vocabulary 1,170 queries, 1,003
right, 0 wrong, 167 refused; outside 360 queries, 0 right, 0 wrong, 360
refused; 10 of 12 marks with C4 and L missed).*

*Last altered 23 December 2026 (Phase 489: the Phase 481 stored-report pin
moves to 65 right, 0 wrong, 295 refused outside and 10 of 12 marks with C4 and
L missed, after `bar_of_objects` of `COLOUR_INDUCTION_STUDY.md` §12; the
stored Phase 487 report stays unchanged as that round's record).*

*Last altered 23 December 2026 (Phase 488: the Phase 481 stored-report pin
moves to the eight ARC right tasks of the retaken report after the three new
colour-induction families of `COLOUR_INDUCTION_STUDY.md` §11; the live check
compares the fixed tool checks and row statuses rather than the reason texts'
hypothesis counts, which the wider vocabulary changes, and reads the retaken
Phase 481 report. The stored Phase 487 report stays unchanged as that round's
record.)*

The measurement re-runs the Phase 485 conversation after the Phase 486 route
fix: ``enclosed_fill`` seed 3008 is answered right with no question, the
answered-baseline block reads 938 right with 0 refused, and the total over the
1,080 queries reads 1,060 right, 0 wrong and 20 governed refused.  The tests
pin the named task, the stored report, the unchanged Phase 481-486 reports
and the exactness of the changed modules.
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.evaluation import colour_conversation as CC
from glm_universal.evaluation import colour_conversation_full as CF
from glm_universal.evaluation import colour_route as CR
from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import colour_induction_study as cis
from glm_universal.reasoning.exactness import (module_certain_float_divisions,
                                               module_float_sites)

_NAMED_ANSWER = "0001110/0001110/0001110/0001110/0001110/0001110"


def _has_float(value) -> bool:
    if isinstance(value, float):
        return True
    if isinstance(value, dict):
        return any(_has_float(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_float(v) for v in value)
    return False


def test_named_boundary_task_answered_right_without_question():
    named = CF._named()
    assert named["family"] == "enclosed_fill"
    assert named["seed"] == 3008 and named["demos"] == 3
    assert named["is_colour_task"] is True
    assert named["truth"] == _NAMED_ANSWER
    assert named["ok"] is True
    assert named["answer"] == _NAMED_ANSWER
    assert named["solver"] == "colour"
    assert named["status"] == "answered"
    assert named["has_ask"] is False
    assert named["question"] is None
    assert named["question_from_text"] is None


def test_stored_report_marks_and_figure():
    stored = CF.load()
    assert stored is not None
    assert stored["taken"] == "2026-12-23" and stored["fresh"] is False
    marks = stored["marks"]
    for key in ("M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "E1"):
        assert marks[key] is True, key
    assert stored["met"] == 9 and stored["marks_taken"] == 9
    assert _has_float(stored) is False
    c = stored["conversation"]
    assert c["total_right"] == 1060
    assert c["total_wrong"] == 0
    assert c["total_refused"] == 20
    assert c["governed_refusals"] == {"untested": 15, "unsolved": 5}
    text = CF.render(stored)
    assert "total over the set: 1060 right, 0 wrong, 20 refused" in text
    assert "9 of 9 marks" in text


def test_baseline_and_answered_block():
    stored = CF.load()
    assert stored is not None
    assert stored["baseline"]["statuses"] == {
        "answered": 938, "ambiguous": 98, "unread": 24,
        "untested": 15, "unsolved": 5}
    assert stored["baseline"]["refusals"] == 122
    assert stored["baseline"]["ambiguous"] == 98
    assert stored["baseline"]["unread"] == 24
    c = stored["conversation"]
    assert c["answered_baseline"] == {
        "queries": 938, "right": 938, "wrong": 0, "refused": 0,
        "refused_tasks": []}
    assert c["by_baseline_status"]["untested"] == {
        "queries": 15, "right": 0, "wrong": 0, "refused": 15}
    assert c["by_baseline_status"]["unsolved"] == {
        "queries": 5, "right": 0, "wrong": 0, "refused": 5}
    assert c["by_baseline_status"]["answered"] == {
        "queries": 938, "right": 938, "wrong": 0, "refused": 0}
    named = stored["named"]
    assert named["answer"] == _NAMED_ANSWER
    assert named["solver"] == "colour" and named["has_ask"] is False
    assert named["question"] is None


def test_questions_and_replies():
    stored = CF.load()
    assert stored is not None
    c = stored["conversation"]
    assert c["questions"] == 123
    assert c["tasks_questioned"] == 122
    assert c["settle_questions"] == 111
    assert c["read_questions"] == 12
    assert c["questions_match_choice"] == 123
    assert c["question_mismatches"] == []
    assert c["questions_on_non_refusals"] == 0
    assert c["non_refusal_tasks"] == 958
    assert c["replies"] == 123
    assert c["right"] == 122 and c["wrong"] == 0
    assert c["still_refused"] == 0
    assert c["one_reply_right"] == 121
    assert c["two_reply_right"] == 1
    assert c["two_reply_tasks"] == [["mirror_h", 2024, 2]]
    assert c["recolour_2023_one_reply"] is True
    assert c["bindings_ok"] == 123 and c["rewrites_ok"] == 123
    assert c["binding_exceptions"] == []
    assert c["rewrite_exceptions"] == []


def test_fixed_checks_unchanged():
    stored = CF.load()
    assert stored is not None
    fixed = stored["fixed_dialogues"]
    assert all(bool(v["expected_ok"]) for v in fixed.values())
    assert set(fixed) == {"mirror_h_2024", "recolour_by_size_2023",
                          "recolour_by_size_2000", "mirror_h_2001"}
    stack = stored["stack_scripts"]
    for key in ("two_open", "newest_wins", "named_older",
                "unrelated_keeps", "unrelated_binds", "window_open",
                "window_expired", "stack_off_open", "stack_off_binds"):
        assert stack[key] is True, key
    controls = stored["controls"]
    for key in ("non_grid_not_reply", "non_grid_leaves_open",
                "non_grid_whole_query", "non_grid_then_binds",
                "quoted_grid_read", "padded_grid_read",
                "quoted_reply_shape", "fresh_session_no_answer",
                "fresh_session_tool_no_tie"):
        assert controls[key] is True, key
    assert all(bool(v) for v in stored["tool_fixed"]["checks"].values())
    assert stored["ask_loop"] == {"right": 122, "wrong": 0, "asks": 123}
    assert stored["cost_bound"]["max_candidates_seen"] == 23
    assert stored["cost_bound"]["candidates_per_ask_max"] == 23
    assert stored["cost_bound"]["candidates_per_query_max"] == 69


def test_phases_481_to_486_unchanged():
    ok, info = CC._phase_482_unchanged()
    assert ok and info["met"] == 7 and info["Q5"] is False
    ok, info = CC._phase_483_unchanged()
    assert ok and info["right"] == 120 and info["still_refused"] == 2
    ok, info = CC._phase_484_unchanged()
    assert ok and info["right"] == 122 and info["asks"] == 123
    ok, info = CR._phase_485_unchanged()
    assert ok
    assert info["total_right"] == 1059 and info["total_refused"] == 21
    assert info["questions"] == 123 and info["right"] == 122
    ok, info = CF._phase_486_unchanged()
    assert ok
    assert info["met"] == 8 and info["marks_taken"] == 9
    assert info["N3"] is False
    assert info["old_colour"] == 1079 and info["new_colour"] == 1080
    assert info["tool"]["right"] == 938 and info["tool"]["refused"] == 142
    assert info["named_tool_ok"] is True
    assert info["named_tool_answer"] == _NAMED_ANSWER
    assert info["ask_loop"] == {"right": 122, "wrong": 0, "asks": 123}
    assert (info["binary_same_router"], info["binary_same_tool"],
            info["binary_routed_to_colour"]) == (200, 200, 0)
    assert cis.state()["verdict"] == "current"
    r = cis.current()
    assert r is not None
    assert r["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert r["synthetic"]["totals"]["shipped"]["out"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert r["arc"]["right"] == ["00dbd492", "1e0a9b12", "45737921",
                                 "5521c0d9", "7953d61e", "a85d4709",
                                 "ae58858e", "b91ae062", "d43fd935",
                                 "d631b094"]
    assert r["met"] == 11 and r["taken"] == 12
    assert sorted(k for k, v in r["marks"].items() if not v) == ["L"]


def test_live_measurement_with_count_bar_in_vocabulary():
    live = CF.colour_conversation_full_report()
    stored = CF.load()
    assert stored is not None
    # The stored Phase 487 report stays the record of 1,080 queries; the live
    # measurement now covers the 1,170 in-vocabulary queries after count_bar
    # moved in, so its set-dependent tallies move and its Phase 487 marks stay
    # the stored record.  The fixed parts match the stored report.
    for key in ("named", "stack_scripts", "controls", "phase_482",
                "phase_483", "phase_484", "phase_485", "phase_486",
                "marks_taken"):
        assert live[key] == stored[key], key
    # Phase 503 ships the count-probe ask: the live fixed dialogues and fixed
    # tool rows move, while the stored report stays the record.
    assert all(bool(v["expected_ok"])
               for v in live["fixed_dialogues"].values())
    assert live["fixed_dialogues"]["mirror_h_2024"]["replies"] == [
        "120021/000000"]
    assert live["fixed_dialogues"]["recolour_by_size_2023"]["replies"] == [
        "770/000/001"]
    assert all(bool(v) for v in live["tool_fixed"]["checks"].values())
    assert live["tool_fixed"]["rows"]["mirror_h_2024"]["ask"] == "120/000"
    assert live["tool_fixed"]["rows"]["recolour_by_size_2023"]["ask"] \
        == "990/000/009"
    assert stored["marks"]["M1"] and stored["met"] == 9
    assert live["baseline"]["statuses"] == {
        "answered": 1188, "ambiguous": 123, "unread": 24,
        "untested": 15}
    assert live["ask_loop"] == {"right": 162, "wrong": 0, "asks": 164}
    assert live["cost_bound"]["max_candidates_seen"] == 26
    assert live["cost_bound"]["candidates_per_ask_max"] == 26
    assert live["cost_bound"]["candidates_per_query_max"] == 78
    assert live["phase_481"]["fresh"] is True
    assert live["phase_481"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert live["phase_481"]["out"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert live["phase_481"]["arc_right"] == [
        "00dbd492", "1e0a9b12", "45737921", "5521c0d9",
        "7953d61e", "a85d4709", "ae58858e", "b91ae062",
        "d43fd935", "d631b094"]
    assert live["phase_481"]["met"] == 11
    assert live["marks"]["M7"] and live["marks"]["M8"]
    c = live["conversation"]
    assert c["right"] == 162
    assert c["wrong"] == 0
    assert c["still_refused"] == 0
    assert c["questions"] == 164 and c["tasks_questioned"] == 162
    assert c["settle_questions"] == 137 and c["read_questions"] == 27
    assert c["questions_match_choice"] == 164
    assert not c["question_mismatches"]
    assert c["replies"] == 164
    assert c["one_reply_right"] == 160 and c["two_reply_right"] == 2
    assert c["two_reply_tasks"] == [["count_bar", 2008, 2],
                                     ["count_bar", 2027, 2]]
    assert c["bindings_ok"] == 164 and c["rewrites_ok"] == 164
    assert c["total_right"] == 1350
    assert c["total_wrong"] == 0
    assert c["total_refused"] == 0
    assert c["governed_refusals"] == {"untested": 0}
    assert live["named"]["ok"] is True
    assert live["named"]["question"] is None


def test_exactness_on_changed_modules():
    root = Path(CF.__file__).resolve().parents[1]
    for rel in ("evaluation/colour_conversation_full.py",
                "reasoning/yaml_tag_tasks.py",
                "reasoning/nl_composition_tasks.py",
                "tests/test_colour_conversation_full.py"):
        path = root / rel
        assert module_float_sites(path) == {}, rel
        assert len(module_certain_float_divisions(path)) == 0, rel
    assert ci.is_colour_task(*ci.parse_task(
        "10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10")[:2]) is False
