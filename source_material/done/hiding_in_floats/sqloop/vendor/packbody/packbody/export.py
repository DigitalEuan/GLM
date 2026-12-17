"""Turn PackBody certificates into the squares_in_squares repository's own
`galois-certificate/1` format (field Q), so that repository's independent
verifier (scripts/verify_certificates.py) can judge them."""
import json
from fractions import Fraction as F


def to_cell_sentence(cert, cid):
    cells, xs, ys = [], [], []
    for q in cert["squares_x_y_tanhalf"]:
        x, y, t = (F(v) for v in q)
        d = 1 + t * t
        c, s = (1 - t * t) / d, 2 * t / d
        e = (abs(c) + abs(s)) / 2
        xs += [x - e, x + e]; ys += [y - e, y + e]
        cells.append({"x": str(x), "y": str(y), "r": [str(c), str(-s), str(s), str(c)]})
    side = max(max(xs) - min(xs), max(ys) - min(ys))
    return {"id": cid, "family": "packbody", "field": "Q", "N": cert["n"], "L": str(side),
            "origin": [str(min(xs)), str(min(ys))], "cells": cells,
            "expected": {"ok": True, "violations": 0}}


def document(certificate_paths):
    out = []
    for p in certificate_paths:
        with open(p) as fh:
            c = json.load(fh)
        out.append(to_cell_sentence(c, "packbody-n%d" % c["n"]))
    return {"format": "galois-certificate/1", "certificates": out}
