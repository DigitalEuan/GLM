"""ctypes bridge to core/packcore.cpp (compiled on first use)."""
import ctypes as C
import os
import shutil
import subprocess
import sys

import numpy as np

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SRC = os.path.join(_ROOT, "core", "packcore.cpp")
_LIB = os.path.join(_ROOT, "core", "packcore." + ("dylib" if sys.platform == "darwin" else "so"))

OPS = ["jitter", "relocate", "twist", "cluster", "swap", "align", "burst", "slide"]


def _build():
    if os.path.exists(_LIB) and os.path.getmtime(_LIB) >= os.path.getmtime(_SRC):
        return
    cxx = os.environ.get("CXX") or shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    if not cxx:
        raise RuntimeError("No C++ compiler found. macOS: `xcode-select --install`; Linux: install g++.")
    base = [cxx, "-O3", "-std=c++17", "-shared", "-fPIC", _SRC, "-o", _LIB]
    if subprocess.run(base[:2] + ["-march=native", "-ffp-contract=off"] + base[2:]).returncode != 0:
        subprocess.run(base, check=True)


_build()
_lib = C.CDLL(_LIB)
_dp = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
_ip = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
_lib.pb_energy.restype = C.c_double
_lib.pb_energy.argtypes = [C.c_int, C.c_double, _dp, _dp]
_lib.pb_relax.restype = C.c_double
_lib.pb_relax.argtypes = [C.c_int, C.c_double, _dp, C.c_int]
_lib.pb_hop.restype = C.c_int
_lib.pb_hop.argtypes = [C.c_int, C.c_double, _dp, C.c_uint64, C.c_int, C.c_int, C.c_double, _dp,
                        C.POINTER(C.c_double), _ip, _ip]
assert _lib.pb_nops() == len(OPS)


def _flat(state):
    return np.array(state, dtype=np.float64).reshape(-1).copy()


def energy(state, L):
    z = _flat(state)
    g = np.zeros_like(z)
    return _lib.pb_energy(len(z) // 3, L, z, g), g.reshape(-1, 3)


def relax(state, L, iters=2000):
    z = _flat(state)
    E = _lib.pb_relax(len(z) // 3, L, z, iters)
    return z.reshape(-1, 3), E


def hop(state, L, seed, hops, weights, iters=600, etol=1e-20):
    """Basin hopping at side L.  Releases the GIL, so threads run in parallel."""
    z = _flat(state)
    w = np.array(weights, dtype=np.float64)
    tries = np.zeros(len(OPS), dtype=np.int32)
    wins = np.zeros(len(OPS), dtype=np.int32)
    E = C.c_double()
    done = _lib.pb_hop(len(z) // 3, L, z, seed & (2**64 - 1), hops, iters, etol, w, C.byref(E), tries, wins)
    return z.reshape(-1, 3), E.value, done, tries, wins
