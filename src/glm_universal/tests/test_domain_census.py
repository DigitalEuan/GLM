"""Tests for the union census read by its declared words (Phase 349).

*Created 18 December 2026 (Phase 349).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import domains as dmn
from glm_universal.engineering import domains_census as cs
from glm_universal.engineering import domains_census_tasks as tasks
from glm_universal.engineering import domains_reread as drr
from glm_universal.reasoning import exactness


def test_report_meets_marks_and_has_no_float_site():
    report = cs.census_report()
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["C1", "C2", "C3", "C4"], "missed": [],
    }
    assert report["checks"]["reread_ok"] is True
    assert report["checks"]["census_state_unchanged"] is True
    for name, statement, held in cs.marks(report):
        assert statement == dict(cs.MARKS)[name]
        assert held is True
    root = Path(cs.__file__).resolve().parent.parent
    for name in cs._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name


def test_one_wheel_answer_counts_as_in_wheel():
    declared = tasks.ONE_WHEEL
    exp = declared["expected"]
    cen = dmn.census(names=declared["names"], labels=declared["labels"])
    assert cen["questions"] == exp["questions"] == 3
    assert cen["in_wheel"] == exp["in_wheel"] == 2
    assert cen["one_wheel_in_wheel"] == exp["one_wheel_in_wheel"] == 2
    assert cen["gained"] == exp["gained"] == 0
    assert cen["rows"] == []
    assert cen["gained_right"] == 0
    assert cen["positive"]["gained_right"] == 0
    # the direct all-three-names check alone does not see W13 here
    assert dmn.in_one_wheel("frequency", "period", "area") is None


def test_labels_match_any_nonzero_multiple_with_positive_beside():
    declared = tasks.LABEL_MULTIPLE
    exp = declared["expected"]
    cen = dmn.census(names=declared["names"], labels=declared["labels"])
    assert cen["questions"] == exp["questions"] == 30
    assert cen["in_wheel"] == exp["in_wheel"] == 3
    assert cen["one_wheel_in_wheel"] == exp["one_wheel_in_wheel"] == 0
    assert cen["gained"] == exp["gained"] == 3
    assert cen["gained_right"] == exp["gained_right"] == 3
    assert cen["positive"] == {
        "gained_right": 2, "naive_new": 0, "naive_refused": 0,
    }
    assert cen["naive_new"] == 0 and cen["naive_refused"] == 0
    assert all(len(r["wheels"]) > 1 and not r.get("one_wheel")
               for r in cen["rows"])
    rr = drr.reread(cen, labels=list(declared["labels"]))
    assert (rr["one_wheel"], rr["reread_gained"], rr["right"]) == (0, 3, 3)
    old = dmn.domains_report(census=True)
    assert old["marks"]["D4"] is True
    assert len(old["wheels"]) == 5 and len(old["junctions"]) == 10
    assert dmn.derive_domains("density", ("mass", "volume")).formula == \
        "mass / volume"
