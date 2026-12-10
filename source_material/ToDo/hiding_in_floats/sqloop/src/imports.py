"""Read other people's (or your own) submission CSVs as packings.

Expected columns: n, square_id (optional), x, y, angle (radians).  Values with a
leading letter (some Kaggle competitions prefix "s") are accepted.  Nothing read
here is trusted: a row is only taken after an exact certificate.
"""
import csv
import math

import numpy as np

import sources


def _num(v):
    v = v.strip()
    return float(v[1:] if v[:1].isalpha() else v)


def read(path):
    groups = {}
    with open(path, newline="") as fh:
        rd = csv.DictReader(fh)
        cols = {c.strip().lower(): c for c in rd.fieldnames or []}
        nk = cols.get("n")
        ak = next((cols[k] for k in ("angle", "theta", "deg", "rotation") if k in cols), None)
        if not ("x" in cols and "y" in cols and ak):
            raise ValueError("%s: need columns n (or id), x, y, angle; found %s" % (path, rd.fieldnames))
        for r in rd:
            n = int(r[nk]) if nk else int(r[cols["id"]].split("_")[0])
            groups.setdefault(n, []).append((_num(r[cols["x"]]), _num(r[cols["y"]]), _num(r[ak])))
    out = {}
    for n, sq in groups.items():
        if len(sq) == n:
            a = np.array(sq)
            if cols.get("deg") == ak:
                a[:, 2] = np.radians(a[:, 2])
            out[n] = sources.norm(a)
    return out
