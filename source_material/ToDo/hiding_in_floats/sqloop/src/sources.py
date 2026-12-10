"""Load packings from every local source as float arrays (x, y, theta).

Sources are read as data only.  Everything produced from them is re-verified
exactly before it is trusted.
"""
import json, math, os, glob, re
from fractions import Fraction as F
import numpy as np

import sys
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
import paths

JLEVY = os.environ.get("SQ_JLEVY", "")      # optional: <jlevy/squares>/packing/witnesses/known-best
MISHA = os.environ.get("SQ_MISHA", "")      # optional: <mishapolk>/certificates


def norm(a):
    a = np.array(a, float)
    h = (np.abs(np.cos(a[:, 2])) + np.abs(np.sin(a[:, 2]))) / 2
    x0, y0 = (a[:, 0] - h).min(), (a[:, 1] - h).min()
    a[:, 0] -= x0
    a[:, 1] -= y0
    a[:, 2] = np.remainder(a[:, 2] + math.pi / 4, math.pi / 2) - math.pi / 4
    return a


def side(a):
    h = (np.abs(np.cos(a[:, 2])) + np.abs(np.sin(a[:, 2]))) / 2
    return float(max((a[:, 0] + h).max() - (a[:, 0] - h).min(), (a[:, 1] + h).max() - (a[:, 1] - h).min()))


def table(path=None):
    T = json.load(open(path or paths.table_path()))
    return {int(n): norm(v["state"]) for n, v in T.items()}


def num(v):
    s = str(v).strip()
    try:
        return float(F(s))
    except (ValueError, ZeroDivisionError):
        return float(s)


def jlevy(path):
    import yaml
    W = yaml.load(open(path), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))["witness"]
    rep, unit = W["representation"], W["coordinates"].get("angle_unit")
    out = []
    for q in W["squares"]:
        if rep == "corners":
            p = [(num(a), num(b)) for a, b in q["corners"]]
            x = sum(a for a, _ in p) / 4
            y = sum(b for _, b in p) / 4
            t = math.atan2(p[1][1] - p[0][1], p[1][0] - p[0][0])
        else:
            x, y = (num(v) for v in q["center"])
            if rep == "center-basis":
                c, s = (num(v) for v in q["basis"])
                t = math.atan2(s, c)
            else:
                t = num(q["angle"])
                if unit == "degrees":
                    t = math.radians(t)
        out.append((x, y, t))
    return int(W["n"]), norm(out)


def cert(path):
    body = [l for l in open(path) if l.strip() and not l.startswith("#")]
    n = int(body[0].split()[0])
    out = []
    for line in body[1:n + 1]:
        x, y, t = (num(v) for v in line.split()[:3])
        out.append((x, y, 2 * math.atan(t)))
    return n, norm(out)
