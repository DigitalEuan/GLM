"""Read the best-known table from a squares_in_squares checkout, and rescore."""
import json
import math

import numpy as np


def load(path):
    """{n: (side, state)} from workspace/submission/table.json."""
    with open(path) as fh:
        t = json.load(fh)
    return {int(k): (float(v["L"]), np.array(v["state"], dtype=float)) for k, v in t.items()}


def grid_side(n):
    r = math.isqrt(n)
    return r if r * r == n else r + 1
