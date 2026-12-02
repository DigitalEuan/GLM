#!/usr/bin/env python3
"""Compare a delivered pose with a certificate pose: how far apart are the two packings?

If the world's better side differs from ours by a small rearrangement, a local solver is the
lever.  If the cells land somewhere else entirely, the gap is architectural and no polish helps.
"""
import sys
from fractions import Fraction as F
from decimal import Decimal

import numpy as np
from scipy.optimize import linear_sum_assignment

SUB = "workspace/submission/submission.csv"


def delivered(n):
    out = []
    with open(SUB) as f:
        names = [h.strip() for h in f.readline().split(",")]
        ix = {h: i for i, h in enumerate(names)}
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) < len(names):
                continue
            if int(p[ix["n"]]) != n:
                continue
            out.append((float(p[ix["x"]]), float(p[ix["y"]]), float(p[ix["angle"]])))
    return out


def cert(path):
    n = None
    out = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split()
        if n is None:
            n = int(p[0])
            continue
        t = float(F(p[2]))
        out.append((float(F(p[0])), float(F(p[1])), 2 * np.arctan(t)))
    return out


def compare(a, b, label):
    A = np.array([(x, y) for x, y, _ in a])
    B = np.array([(x, y) for x, y, _ in b])
    assert len(A) == len(B)
    D = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)
    ri, ci = linear_sum_assignment(D)
    d = D[ri, ci]
    ang = np.array([abs(((a[i][2] - b[j][2] + np.pi / 2) % np.pi) - np.pi / 2) for i, j in zip(ri, ci)])
    print(f"\n{label}: n={len(A)}")
    print(f"  displacement  median {np.median(d):.6f}  mean {d.mean():.6f}  max {d.max():.6f}")
    for q in (0.5, 0.75, 0.9, 0.99):
        print(f"    {int(q*100):>2}th pct  {np.quantile(d, q):.6f}")
    print("  fraction of cells moving <0.01 / <0.05 / <0.1 / <0.25 / <0.5:",
          " ".join(f"{(d < t).mean():.2f}" for t in (0.01, 0.05, 0.1, 0.25, 0.5)))
    print(f"  angle change  median {np.degrees(np.median(ang)):.3f} deg   max {np.degrees(ang.max()):.2f} deg")
    print(f"  cells with angle change > 1 deg: {(ang > np.radians(1)).sum()} of {len(ang)}")
    print(f"  cells with angle change > 5 deg: {(ang > np.radians(5)).sum()} of {len(ang)}")
    # is it the same contact architecture?  count pairs at contact in each
    return d, ang


if __name__ == "__main__":
    n = int(sys.argv[1])
    a = delivered(n)
    b = cert(sys.argv[2])
    print(f"delivered {len(a)} cells, cert {len(b)} cells")
    compare(a, b, f"n={n} delivered vs certificate")
