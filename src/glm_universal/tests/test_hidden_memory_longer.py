"""Tests for the Phase 414 follow-up on the supplied hidden-memory item.

The earlier study fixed the benchmark at WALK = 4 and left one question open:
whether a longer walk or a second-order register clears the declared floor
``1/100``.  This file holds the pre-registered marks J1-J6 of
``HIDDEN_MEMORY_LONGER_STUDY.md`` and the exact results:

* WALK = 5 and WALK = 6 with the 7-bit register;
* the 14-bit last-two-transitions register at WALK = 4;
* the Markov control, the history baseline and the oracle;
* the exactness, the unchanged supplied bytes and the tool routes.

*Created 20 December 2026 (Phase 414).*
"""

from __future__ import annotations

import contextlib
import io
import json
from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.reasoning import hidden_memory_longer as hml
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_marks_are_declared_and_the_second_order_mark_misses():
    report = hml.report()
    assert report["marks"] == {
        "marks": 6,
        "met": ["J1", "J2", "J3", "J4", "J6"],
        "missed": ["J5"],
    }
    got = hml.marks()
    assert [name for name, _, _ in got] == ["J1", "J2", "J3", "J4", "J5", "J6"]
    assert dict((name, held) for name, _, held in got) == {
        "J1": True, "J2": True, "J3": True,
        "J4": True, "J5": False, "J6": True,
    }


def test_the_walk_four_baseline_matches_the_published_figures():
    check = hml.baseline_check()
    assert check["all_match"] is True
    assert set(check["matches"]) == {
        "no memory", "memory", "history", "oracle",
        "control no memory", "control memory", "gain",
    }
    assert all(check["matches"].values())
    m = check["measurement"]
    assert m["gain"] == Fraction(235, 49152)
    assert m["hidden"]["no memory"] == Fraction(4319, 16384)
    assert m["hidden"]["history"] == Fraction(623, 3072)
    assert m["control"]["memory"] == 1 and m["control"]["no memory"] == 1


def test_the_longer_walks_are_exact_and_walk_six_clears_the_floor():
    report = hml.report()
    w5, w6 = report["longer"]
    assert (w5["walk"], w5["predictions"]) == (5, 491520)
    assert (w6["walk"], w6["predictions"]) == (6, 1179648)
    assert w5["register"] == w6["register"] == "triple"
    assert w5["memory_bits"] == w6["memory_bits"] == 7
    assert w5["gain"] == "691/122880" and w5["meets_floor"] is False
    assert w6["gain"] == "10637/589824" and w6["meets_floor"] is True
    for m in (w5, w6):
        assert m["control"]["no memory"] == "1"
        assert m["control"]["memory"] == "1"
        assert m["hidden"]["oracle"] == "1"
        assert m["control"]["oracle"] == "1"
        assert m["control_gain"] == "0"
    assert w6["hidden"]["no memory"] == "53453/196608"
    assert w6["hidden"]["memory"] == "42749/147456"
    assert w6["hidden"]["history"] == "15947/73728"
    assert w6["bar_met"] is True
    assert all(w6["conditions"].values())
    assert w5["bar_met"] is False


def test_the_second_order_register_loses_at_walk_four():
    second = hml.report()["second_order"]
    assert second["register"] == "order-two"
    assert second["memory_bits"] == 14
    assert second["walk"] == 4
    assert second["predictions"] == 196608
    assert second["gain"] == "-383/49152"
    assert second["meets_floor"] is False
    assert second["bar_met"] is False
    assert second["hidden"]["no memory"] == "4319/16384"
    assert second["hidden"]["memory"] == "6287/24576"
    assert second["hidden"]["history"] == "623/3072"
    assert second["control_gain"] == "0"
    assert second["conditions"]["gain on the hidden family"] is False
    assert second["conditions"]["no gain on the Markov control"] is True


def test_unknown_registers_and_walks_and_bad_splits_are_refused():
    with pytest.raises(ValueError):
        hml.measure(3, "triple")
    with pytest.raises(ValueError):
        hml.measure(4, "unknown")
    with pytest.raises(ValueError):
        hml._check_split([], [])
    build, held_out = __import__(
        "glm_universal.reasoning.hidden_memory", fromlist=["split"]).split()
    with pytest.raises(ValueError):
        hml._check_split(build[1:], held_out)


def test_no_float_reaches_the_report_and_the_module_has_no_float_site():
    assert exactness.module_float_sites(Path(hml.__file__)) == {}
    report = hml.report()

    def walk(value) -> None:
        assert not isinstance(value, float), value
        if isinstance(value, dict):
            for key, item in value.items():
                walk(key)
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)

    walk(report)
    json.dumps(report, sort_keys=True)


def test_the_supplied_item_is_unchanged():
    got = hml.item_file()
    assert got["bytes"] == 12341
    assert got["sha256"] == (
        "cc1e059889e99f7dd0b5e2e1ca2ad7497d76da68ee6f636aa44aa57792311486")


def test_tool_and_english_routes_answer_with_the_marks_first():
    assert phrase_tool("show the hidden memory longer") == "tool hidden memory longer"
    assert phrase_tool("does a longer walk clear the hidden memory floor") == (
        "tool hidden memory longer")
    assert phrase_tool("does a second-order register clear the hidden memory floor") == (
        "tool hidden memory longer")
    assert tool_named("hidden memory longer") is not None
    got = run_tool("tool hidden memory longer")
    assert got.ok
    assert got.text.startswith(
        "hidden memory longer: marks 5/6 met, missed J5.")
    assert "10637/589824" in got.text
    assert "-383/49152" in got.text
    assert "WALK = 6" in got.text and "WALK = 5" in got.text


def test_cli_prints_the_marks_first_and_the_json_parses():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._hidden_memory_longer(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "J5  MISSED" in text
    assert "10637/589824" in text
    assert "-383/49152" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._hidden_memory_longer(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == ["J5"]
    assert payload["figures"]["longer"][1]["gain"] == "10637/589824"


def test_summary_lines_state_the_answer_plainly():
    lines = hml.summary_lines()
    assert len(lines) == 6
    assert lines[0].startswith("baseline WALK = 4 triple gain 235/49152")
    assert lines[2].startswith("longer WALK = 6 triple gain 10637/589824")
    assert "met" in lines[2] and "not met" in lines[1]
    assert lines[3].startswith("second-order WALK = 4")
    assert "42749/147456" in lines[4] and "15947/73728" in lines[4]
    assert "clears the floor at WALK = 6" in lines[5]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
