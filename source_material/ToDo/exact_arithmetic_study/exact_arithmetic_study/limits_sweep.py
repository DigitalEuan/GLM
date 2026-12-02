#!/usr/bin/env python3
"""
limits_sweep.py — sweep the recorded limitations of the study:

 1. f32_bitwise: struct-emulated float32 vs numpy float32 bitwise over the FULL
    battery (every case, 2 000 steps) + 2e6 random-op comparison -> eliminates
    the double-rounding caveat empirically.
 2. lowp_logistic: float16 and bfloat16 logistic structure (collapse rate, cycle
    entry/period) -> adds 2 points to the 2^(p/2) law (p = 8, 11).
"""

import json
import os
import random
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_arithmetic_study as E  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "controls")
SEED = 20261202


def f16(x):
    return struct.unpack("e", struct.pack("e", x))[0]


def bf16(x):
    b = struct.unpack("I", struct.pack("f", x))[0]
    b += 0x7FFF + ((b >> 16) & 1)
    b &= 0xFFFF0000
    return struct.unpack("f", struct.pack("I", b))[0]


def part_f32_bitwise():
    import numpy as np

    rng = random.Random(SEED)
    report = {}

    # 2e6 random single ops: + - * / on random float32 values, struct vs numpy
    mism = 0
    N = 2_000_000
    for i in range(N):
        a = struct.unpack("f", struct.pack("f", rng.uniform(-2, 2)))[0]
        b = struct.unpack("f", struct.pack("f", rng.uniform(-2, 2)))[0]
        op = i % 5
        sa = np.float32(a)
        sb = np.float32(b)
        if op == 0:
            e = struct.unpack("f", struct.pack("f", a + b))[0]
            n = np.float32(sa + sb)
        elif op == 1:
            e = struct.unpack("f", struct.pack("f", a - b))[0]
            n = np.float32(sa - sb)
        elif op == 2:
            e = struct.unpack("f", struct.pack("f", a * b))[0]
            n = np.float32(sa * sb)
        elif op == 3:
            if b == 0.0:
                continue
            e = struct.unpack("f", struct.pack("f", a / b))[0]
            n = np.float32(sa / sb)
        else:
            e = struct.unpack("f", struct.pack("f", 1.0 - a))[0]
            n = np.float32(np.float32(1.0) - sa)
        if float(n) != e:
            mism += 1
            if mism <= 5:
                report.setdefault("examples", []).append(
                    {"op": op, "a": a, "b": b, "struct": e, "numpy": float(n)})
    report["random_ops"] = {"n": N, "mismatches": mism}

    # full battery: replay every case for 2000 steps in both f32 paths
    case_diffs = {}
    for c in E.CASES:
        F = E.F32Field()
        st = E.init_state(c, F)
        prm = E.init_params(c, F)
        st_np = E.init_state(c, F)
        bad = None
        for t in range(1, 2001):
            st = E.step_state(c, st, prm, F, "a")
            # numpy-float32 replay of the same operations via np.float32 wrappers
            st_np = np_step(c, st_np, prm)
            if not states_equal(st, st_np):
                bad = t
                break
        case_diffs[E.case_id(c)] = bad
    report["full_battery_2000_steps_first_divergence"] = case_diffs
    with open(os.path.join(OUT, "f32_bitwise_validation.json"), "w") as fh:
        json.dump(report, fh, indent=1, default=str)
    print("f32_bitwise:", json.dumps(report.get("random_ops")), "battery:", case_diffs)


class _NP:
    """numpy-float32 field with the same interface as E.F32Field."""

    name = "f32np"

    def __init__(self):
        import numpy as np
        self.np = np
        self.one = np.float32(1.0)
        self.zero = np.float32(0.0)

    def from_str(self, s):
        return self.np.float32(float(s))

    def add(self, a, b):
        return self.np.float32(a + b)

    def sub(self, a, b):
        return self.np.float32(a - b)

    def mul(self, a, b):
        return self.np.float32(a * b)

    def div(self, a, b):
        return self.np.float32(a / b)

    def neg(self, a):
        return self.np.float32(-a)

    def abs(self, a):
        return self.np.float32(abs(a))

    def sign(self, a):
        return int(a > 0) - int(a < 0)

    def is_zero(self, a):
        return a == 0

    def lt(self, a, b):
        return a < b

    def gt(self, a, b):
        return a > b

    def max(self, a, b):
        return self.np.float32(a if a > b else b)

    def min(self, a, b):
        return self.np.float32(a if a < b else b)

    def to_float(self, a):
        return float(a)

    def to_head(self, a):
        return repr(float(a))

    def denom_bits(self, a):
        return 0


_NPF = None


def np_step(c, st, prm):
    global _NPF
    if _NPF is None:
        _NPF = _NP()
    return E.step_state(c, st, prm, _NPF, "a")


def states_equal(st_a, st_b):
    if "u" in st_a:
        return all(float(x) == float(y) for x, y in zip(st_a["u"], st_b["u"]))
    return all(float(st_a[k]) == float(st_b[k]) for k in st_a)


def part_lowp_logistic():
    """logistic r=4 structure in float16 (p=11) and bfloat16 (p=8)."""
    rng = random.Random(SEED)
    out = {}
    for name, cast in (("float16", f16), ("bfloat16", bf16)):
        collapses = 0
        periods = {}
        entries = []
        for i in range(200):
            x = cast(rng.random())
            seen = {}
            for t in range(1, 20001):
                if x in seen:
                    p = t - seen[x]
                    periods[p] = periods.get(p, 0) + 1
                    entries.append(t)
                    break
                seen[x] = t
                x = cast(cast(4.0 * x) * cast(1.0 - x))
                if x == 0.0 or x == 1.0:
                    collapses += 1
                    entries.append(t)
                    break
        entries.sort()
        out[name] = {
            "orbits": 200, "collapsed": collapses,
            "cycle_periods": dict(sorted(periods.items(), key=lambda kv: -kv[1])[:6]),
            "entry_steps": {"min": entries[0] if entries else None,
                            "median": entries[len(entries) // 2] if entries else None,
                            "max": entries[-1] if entries else None},
            "predicted_2^(p/2)": {"float16": 45, "bfloat16": 16}[name],
        }
    out["law_check"] = ("2^(p/2): p=8 -> 16, p=11 -> 45, p=24 -> 4096 (measured 4344), "
                        "p=53 -> 9.5e7 (measured entry 8.7e7)")
    with open(os.path.join(OUT, "lowp_logistic_structure.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print("lowp logistic:", json.dumps(out, indent=1, default=str)[:1200])


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "f32_bitwise"):
        part_f32_bitwise()
    if which in ("all", "lowp_logistic"):
        part_lowp_logistic()
