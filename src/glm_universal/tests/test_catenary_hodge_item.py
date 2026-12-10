"""The item's 18 tests, run under pytest with the exit code held.

*Created 9 December 2026 (the ``catenary_hodge_package`` round, D22).*

The supplied suite ends in a ``__main__`` that runs pytest through
``subprocess.run`` and drops its exit code, so running the file as a script --
the intake's ``item:`` form -- passes whatever the tests read.  The ledger
names this file instead: it copies the item to a scratch folder (the supplied
folder is never run in place), runs the suite there with pytest and fails when
pytest fails.  :func:`test_the_gate_fails_when_a_test_fails` proves the gate
can fail, by breaking one assertion in a copy of the suite and reading
pytest's exit code.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

from glm_universal.constants import PACKAGE_ROOT

#: The item's folder name under ``source_material/``.
ITEM = "catenary_hodge_package"
#: The suite, relative to the item's ``01/``.
SUITE = Path("tests") / "test_catenary_hodge.py"
#: The number of tests the suite declares and the study records (§8).
TESTS = 18


def _item() -> Path:
    """The item's ``01/`` folder, in ``ToDo/`` or (once absorbed) in ``done/``."""
    source = PACKAGE_ROOT.parents[1] / "source_material"
    for folder in ("ToDo", "done"):
        path = source / folder / ITEM / "01"
        if path.is_dir():
            return path
    raise AssertionError(
        f"{ITEM}/01 is neither in source_material/ToDo nor in source_material/done: "
        "the item the ledger names as tested is not in this checkout")


def _copy(tmp: Path) -> Path:
    """A scratch copy of the item's ``01/`` (the supplied folder is not run in place)."""
    dest = tmp / "01"
    shutil.copytree(_item(), dest,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".lake"))
    return dest


def _run(scratch: Path, *args: str) -> subprocess.CompletedProcess:
    """Run pytest in the scratch copy, with the copy on ``PYTHONPATH``."""
    env = dict(os.environ)
    paths = [str(scratch)] + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else [])
    env["PYTHONPATH"] = os.pathsep.join(paths)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.setdefault("MPLBACKEND", "Agg")
    return subprocess.run([sys.executable, "-m", "pytest", "-q", *args],
                          cwd=str(scratch), env=env, capture_output=True, text=True,
                          timeout=1800)


def _tail(done: subprocess.CompletedProcess) -> str:
    return (done.stdout + done.stderr)[-2000:]


def test_the_items_18_tests_pass(tmp_path: Path) -> None:
    """pytest exits 0 on the item's suite, and it collects the 18 tests."""
    scratch = _copy(tmp_path)
    done = _run(scratch, str(SUITE))
    assert done.returncode == 0, (
        f"the item's suite failed: pytest exited {done.returncode}\n{_tail(done)}")
    assert f"{TESTS} passed" in done.stdout + done.stderr, (
        f"the item's suite did not report {TESTS} passed:\n{_tail(done)}")


def test_the_gate_fails_when_a_test_fails(tmp_path: Path) -> None:
    """The control: one broken assertion makes the gate fail.

    The copy of the suite is edited, never the supplied file: the 759 octads
    of ``test_golay_code_invariants`` become 760, so that one test fails.
    """
    scratch = _copy(tmp_path)
    suite = scratch / SUITE
    text = suite.read_text(encoding="utf-8")
    broken = text.replace("assert len(g.get_octads()) == 759",
                          "assert len(g.get_octads()) == 760", 1)
    assert broken != text, (
        "the assertion this control breaks is no longer in the suite: the control "
        "must break a test the suite still holds")
    suite.write_text(broken, encoding="utf-8")
    done = _run(scratch, f"{SUITE}::test_golay_code_invariants")
    assert done.returncode == 1, (
        f"the gate passed a suite with a failing test (pytest exited "
        f"{done.returncode}):\n{_tail(done)}")
    assert "1 failed" in done.stdout + done.stderr, (
        f"pytest did not read the broken test as failed:\n{_tail(done)}")
