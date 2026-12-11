#!/usr/bin/env python3
"""Rank real evolved states for alternative active-family topologies.

The score is deliberately threshold-first.  A candidate above the live
usefulness boundary receives a positive threshold penalty and cannot rank as
promotion-ready.  Among candidates at or below the boundary, lower bloat is
preferred; a small diversity bonus favours states whose measured geometry is
not identical to the existing donor basin.

This is an exploratory objective for candidate triage.  It does not replace
exact donor enumeration, certificate construction, or full replay.

Input JSONL records must contain w, h, d, f, and state.  The threshold file is
the keystones ``need.txt`` format: n w h d threshold row ... or the compact
three-key format emitted by this project.  Unknown thresholds are rejected.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np


def read_thresholds(path):
    out = {}
    for line in open(path):
        p = line.split()
        if len(p) < 4:
            continue
        # Current need.txt starts with a row/count field followed by the
        # candidate dimensions.  Accept both observed field layouts.
        vals = [float(x) for x in p]
        candidates = []
        if len(p) >= 5:
            candidates.append((int(vals[1]), int(vals[2]), int(vals[3]), vals[4]))
        candidates.append((int(vals[0]), int(vals[1]), int(vals[2]), vals[3]))
        for w, h, d, t in candidates:
            if 2 <= w <= 100 and 2 <= h <= 100 and 0 <= d <= 100:
                out[(w, h, d)] = t
    return out


def feature_vector(state):
    z = np.asarray(state, dtype=float)
    if z.ndim != 2 or z.shape[1] != 3 or not np.isfinite(z).all():
        raise ValueError("state must be a finite (n,3) array")
    theta = np.remainder(z[:, 2] + math.pi / 4, math.pi / 2) - math.pi / 4
    xy = z[:, :2]
    # Order-independent measured descriptors.  They distinguish flattened,
    # tilted, and out-of-plane realizations without pretending square indices
    # are persistent identities across compositions.
    return np.array([
        float(np.ptp(xy[:, 0])), float(np.ptp(xy[:, 1])), float(np.ptp(z[:, 2])),
        float(np.mean(np.abs(theta))), float(np.std(theta)),
        float(np.quantile(np.abs(theta), 0.9)),
        float(np.mean(z[:, 2] > 1e-6)), float(np.mean(z[:, 2] < -1e-6)),
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidates", help="evolved candidate JSONL")
    ap.add_argument("--need", required=True, help="live usefulness need.txt")
    ap.add_argument("--out", required=True)
    ap.add_argument("--threshold-penalty", type=float, default=1000.0)
    a = ap.parse_args()
    thresholds = read_thresholds(a.need)
    records = []
    for line in open(a.candidates):
        r = json.loads(line)
        k = (int(r["w"]), int(r["h"]), int(r["d"]))
        if k not in thresholds and (k[1], k[0], k[2]) in thresholds:
            k = (k[1], k[0], k[2])
        if k not in thresholds:
            raise SystemExit("missing usefulness threshold for %s" % (k,))
        t = thresholds[k]
        f = float(r["f"])
        feat = feature_vector(r["state"])
        gap = f - t
        # Positive gap is the primary obstruction.  The measured geometry
        # term is only a tie-break among candidates with comparable gaps.
        topology_tiebreak = 1e-6 * float(np.dot(feat, np.array([1, 1, 1, 2, 2, 1, 1, 1])))
        objective = f + a.threshold_penalty * max(gap, 0.0) + topology_tiebreak
        out = {k: v for k, v in r.items() if k != "state"}
        out.update({"canonical_family": list(k), "useful_threshold": t,
                    "threshold_gap": gap, "crosses_threshold": gap < 0,
                    "topology_features": feat.tolist(),
                    "objective": objective})
        records.append(out)
    records.sort(key=lambda x: (x["objective"], x["threshold_gap"], x["f"]))
    result = {"objective": "f + 1000*max(f-threshold,0) + measured-topology-tiebreak",
              "threshold_penalty": a.threshold_penalty, "records": records}
    json.dump(result, open(a.out, "w"), indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
