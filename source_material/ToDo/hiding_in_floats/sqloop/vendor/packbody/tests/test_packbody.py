"""python3 tests/test_packbody.py   (no test framework needed)"""
import json
import math
import os
import shutil
import sys
import tempfile
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from packbody import closure, core
from packbody.brain import Organism
from packbody.certify import certify, check, verify_certificate
from packbody.squeeze import squeeze

S5 = 2 + math.sqrt(0.5)


def t_gradient():
    rng = np.random.default_rng(0)
    z = np.c_[rng.uniform(0.4, 2.6, (8, 2)), rng.uniform(0, 1.5, 8)]
    E, g = core.energy(z, 3.0)
    num = np.zeros_like(z)
    for i in range(8):
        for k in range(3):
            a, b = z.copy(), z.copy()
            a[i, k] += 1e-6; b[i, k] -= 1e-6
            num[i, k] = (core.energy(a, 3.0)[0] - core.energy(b, 3.0)[0]) / 2e-6
    assert E > 0 and np.abs(num - g).max() < 1e-6, np.abs(num - g).max()


def t_exact_gate():
    h = F(1, 2)
    assert check([(h, h, F(0)), (F(3, 2), h, F(0))])[:2] == (True, F(2))        # exact touching is legal
    assert not check([(h, h, F(0)), (F(3, 2) - F(1, 10 ** 30), h, F(0))])[0]     # 1e-30 of overlap is not
    c = certify([(0.5, 0.5, 0.0), (1.6, 0.5, 0.3)])
    assert verify_certificate(c)[0]
    bad = dict(c, side_exact="1", side_upper_bound="1")
    assert not verify_certificate(bad)[0]


def t_squeeze_n5():
    rng = np.random.default_rng(3)
    exact = [(0.5, 0.5, 0), (S5 - 0.5, 0.5, 0), (0.5, S5 - 0.5, 0), (S5 - 0.5, S5 - 0.5, 0),
             (S5 / 2, S5 / 2, math.pi / 4)]
    z = np.array(exact) * [1.02, 1.02, 1] + rng.normal(0, 0.01, (5, 3))
    z, L, info = squeeze(z, want_forces=True)
    assert abs(L - S5) < 1e-9, L
    assert float(certify(z)["side_upper_bound"]) >= S5 - 1e-12


def t_closure():
    c = certify([(0.5, 0.5, 0.0), (1.6, 0.5, 0.0)])
    d = closure.l_strip(c, 5)
    assert verify_certificate(d)[0] and F(d["side_exact"]) == F(c["side_exact"]) + 1
    assert verify_certificate(closure.removed(d, 3))[0]


def t_blind_and_replay():
    got = []
    for _ in range(2):
        d = tempfile.mkdtemp()
        o = Organism(d, [5], seed=7, workers=1, log=lambda s: None)
        o.live(episodes=30)
        b = o.m.best(5)
        got.append(b["side"])
        with open(os.path.join(d, "certificates", "n5.json")) as fh:
            assert verify_certificate(json.load(fh))[0]
        shutil.rmtree(d)
    assert abs(got[0] - S5) < 1e-8, got
    assert got[0] == got[1], "same seed and episode count must replay exactly: %r" % got


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("t_"):
            fn()
            print("ok  " + name[2:])
