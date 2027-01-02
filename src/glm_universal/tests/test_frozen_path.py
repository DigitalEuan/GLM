"""Tests for ``reasoning/frozen_path`` -- the lattice round's frozen-path
comparison (Phase 123, mark B5), and the marks of the round read together.

``studies/LATTICE_COMPLETION_STUDY.md`` §2.B declared that every evaluation
case present before the round returns the same answer and refusal after it.
These tests pin:

* the **baseline** -- every case it holds is still an evaluation case, and
  the round added exactly one case;
* the **declared causes** name only cases of the baseline;
* the stored **comparison** (which must describe its sources, D4): no case
  moved between answered and refused and no moved text is undeclared;
* the round's **marks**, as §7.2 scores them.

*Last altered 28 December 2026 (T12: the shared causes may name cases added
after this oldest baseline, such as ``tool-leech-norm-12`` from Phase 220;
the module's own causes still name only baseline cases).*
"""

from __future__ import annotations

import pytest

from glm_universal.evaluation import cases as ev
from glm_universal.reasoning import declared_causes as dc
from glm_universal.reasoning import frozen_path as fp
from glm_universal.reasoning import lattice_completion as lc

_CARRIER = {"carrier-clean", "carrier-two-flips", "carrier-tie", "carrier-tag",
            "carrier-protected-tag", "carrier-flagged", "carrier-soft",
            "carrier-not-a-word", "carrier-tag-width"}


def test_every_baseline_case_is_still_an_evaluation_case():
    ids = {case.id for case in ev.CASES}
    before = [str(row["id"]) for row in fp.baseline()["before"]]
    assert len(before) == len(set(before)) == 178
    assert set(before) <= ids
    # Phase 134 added the nine cases of the carrier kind.
    # Last altered 31 October 2026 (repository check): every round since
    # Phase 134 has added evaluation cases (223 now), so the cases this round
    # added are required to be among the new ones, not to be all of them.
    assert ({"report-hole-configuration"} | _CARRIER) <= ids - set(before)


def test_the_declared_causes_name_only_baseline_cases():
    before = {str(row["id"]) for row in fp.baseline()["before"]}
    shared = set(dc.SHARED)
    # A shared cause may name a case added after this oldest baseline;
    # the causes this module keeps for itself stay within the baseline.
    assert set(fp.DECLARED_CAUSES) - shared <= before
    assert set(fp.DECLARED_CAUSES) <= before | shared


def test_the_stored_comparison_holds():
    report = fp.frozen_path_report()
    if not report["available"]:
        pytest.skip(report["reason"])
    assert report["cases"] == report["present"] == 178
    assert report["same_status"] == 178
    assert report["undeclared"] == ()
    # Last altered 31 October 2026 (repository check): as in the first test,
    # the cases added since the baseline are every evaluation case not in it
    # (49 at the 31 October 2026 re-take), the round's own among them.
    before = {str(row["id"]) for row in fp.baseline()["before"]}
    assert report["new_cases"] == tuple(sorted(
        {case.id for case in ev.CASES} - before))
    assert ({"report-hole-configuration"} | _CARRIER) <= set(
        report["new_cases"])
    assert report["holds"] is True


def test_the_marks_of_the_round_as_scored():
    report = lc.lattice_completion_report()
    marks = report["marks"]
    if marks["B5"] is None:
        pytest.skip("the frozen-path comparison is not current")
    assert marks == {
        "L1": True, "A1": False, "A2": True, "A3": False, "A4": False,
        "B1": True, "B2": True, "B3": True, "B4": True, "B5": True,
        "B6": True, "C1": True, "C2": False, "C3": True,
    }
    assert report["marks_met"] == 10 and report["marks_scored"] == 14
    post_hoc = report["census"]["post_hoc"]
    assert post_hoc["available"]
    assert post_hoc["marks"] == {"A1": True, "A2": True, "A3": True,
                                 "A4": True}
