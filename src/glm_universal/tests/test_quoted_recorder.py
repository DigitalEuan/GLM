"""The quoted recorder armed at package import, pinned.

*Created 1 January 2027 (Phase 572: implementation of QUOTED_RECORDER_STUDY,
committed as 7f1b9021 before this module existed).*
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from glm_universal import quoted_measurements as qm
from glm_universal.reasoning import exactness
from glm_universal.runtime import quoted_recorder as QR


@lru_cache(maxsize=1)
def _report():
    return QR.quoted_recorder_report()


def test_fresh_process_prior_and_plain_blocks():
    report = _report()
    fresh = report["fresh"]
    assert fresh["armed_at_import"] is True
    assert fresh["prior_empty"] == [QR.PRIOR_MEASUREMENT]
    assert fresh["plain_empty"] == []
    assert fresh["plain_read"] == [QR.READ_TARGET]
    assert fresh["prior_read"] == sorted([QR.PRIOR_MEASUREMENT,
                                          QR.READ_TARGET])
    assert fresh["prior_excluded"] == sorted([QR.PRIOR_MEASUREMENT,
                                               QR.READ_TARGET])
    assert fresh["excluded"] == fresh["prior_excluded"]
    assert fresh["excluded_added"] == []
    assert fresh["armed_after"] is True
    assert fresh["restored"] is True
    assert report["marks"] == {"R1": True, "R2": True, "R3": True,
                               "R4": True}


def test_call_sites_and_stored_lists():
    report = _report()
    assert [site["function"] for site in report["call_sites"]] == [
        "compute", "result_row"]
    assert all(site["include_prior"] is True
               for site in report["call_sites"])
    assert all(count > 0 for count in report["stored"].values())
    # The armed recorder is installed in this process and a plain block keeps
    # its contract.
    assert qm.armed() is True
    with qm.recording() as seen:
        pass
    assert seen == set()
    assert qm.armed() is True


def test_exactness_on_changed_path():
    report = _report()
    assert report["exactness"]["passed"] is True
    root = Path(qm.__file__).resolve().parent
    for name in QR.EXACT_FILES:
        path = (Path(QR.__file__).resolve()
                if name == "runtime/quoted_recorder.py" else root / name)
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
    for name, statement in QR.MARKS:
        assert statement
        assert name in report["marks"]
