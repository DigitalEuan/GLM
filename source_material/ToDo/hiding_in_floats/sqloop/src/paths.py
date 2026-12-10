"""Where things live.  Everything can be overridden with environment variables."""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "out")
sys.path.insert(1, os.environ.get("PACKBODY_DIR") or os.path.join(ROOT, "vendor"))


def repo():
    """The squares_in_squares directory: $SQ_REPO, or found above or beside this folder."""
    if os.environ.get("SQ_REPO"):
        return os.environ["SQ_REPO"]
    d = ROOT
    for _ in range(6):
        for c in (d, os.path.join(d, "squares_in_squares")):
            if os.path.exists(os.path.join(c, "workspace", "submission", "table.json")):
                return c
        d = os.path.dirname(d)
    return None


def table_path():
    r = repo()
    if not r:
        raise SystemExit("Cannot find your repository.  Set SQ_REPO=/path/to/squares_in_squares "
                         "(the folder that contains workspace/submission/table.json), or pass --table.")
    return os.path.join(r, "workspace", "submission", "table.json")


def binary(name, shared=False):
    """Compile src/NAME.cpp if needed and return the path of the result."""
    src = os.path.join(HERE, name + ".cpp")
    out = os.path.join(HERE, name + (".so" if shared else ".bin"))
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
        return out
    cxx = os.environ.get("CXX") or shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    if not cxx:
        raise SystemExit("No C++ compiler found.  macOS: xcode-select --install ; Linux: install g++.")
    base = [cxx, "-O3", "-ffp-contract=off", "-std=c++17", "-pthread"] + (["-shared", "-fPIC"] if shared else [])
    for extra in (["-march=native"], []):
        tmp = out + ".tmp%d" % os.getpid()
        r = subprocess.run(base + extra + [src, "-o", tmp], capture_output=True, text=True)
        if r.returncode == 0:
            os.replace(tmp, out)
            return out
    raise SystemExit("compiling %s failed:\n%s" % (name, r.stderr[-3000:]))
