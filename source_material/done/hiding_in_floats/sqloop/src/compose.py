"""Build the packing a gadget chain describes."""
import math
import numpy as np


def boxes(a, sym):
    """Dihedral image of a packing, bounding box moved to (0,0).  Same convention as gadgets.cpp."""
    x, y, t = a[:, 0].copy(), a[:, 1].copy(), a[:, 2].copy()
    if sym & 1:                       # reflect across y = x
        x, y, t = y, x, math.pi / 2 - t
    h = (np.abs(np.cos(t)) + np.abs(np.sin(t))) / 2
    Mx, My = (x + h).max(), (y + h).max()
    if sym & 2:
        x, t = Mx - x, math.pi - t
    if sym & 4:
        y, t = My - y, -t
    x = x - (x - h).min()
    y = y - (y - h).min()
    t = np.remainder(t + math.pi / 4, math.pi / 2) - math.pi / 4
    return np.c_[x, y, t], h


def gadget(a, g):
    """The squares of gadget g cut from donor packing a, relative to the gadget origin."""
    p, h = boxes(a, g["sym"])
    xlo, ylo = p[:, 0] - h - g["ox"], p[:, 1] - h - g["oy"]
    keep = np.nonzero((xlo >= -1e-9) & (ylo >= -1e-9))[0]
    xhi = p[keep, 0] + h[keep] - g["ox"]
    yhi = p[keep, 1] + h[keep] - g["oy"]
    r = np.maximum(np.maximum(xhi - g["w"], yhi - g["h"]), 0)
    k = g["w"] * g["h"] + g["d"]
    order = np.argsort(r, kind="stable")[:k]
    assert len(order) == k and r[order[-1]] <= g["f"] + 1e-9, (g, len(order), r[order[-1]])
    q = p[keep[order]].copy()
    q[:, 0] -= g["ox"]
    q[:, 1] -= g["oy"]
    return q


def compose(rec, donors):
    """rec: one line of gadgets.cpp output.  Returns (state, side)."""
    K, chain = rec["K"], rec["chain"]
    parts = [gadget(donors[g["donor"]], g) for g in chain]
    f = 0.0
    for p, g in zip(parts, chain):
        h = (np.abs(np.cos(p[:, 2])) + np.abs(np.sin(p[:, 2]))) / 2
        f = max(f, (p[:, 0] + h).max() - g["w"], (p[:, 1] + h).max() - g["h"])
    pos = []
    for i, g in enumerate(chain):
        if i == 0:
            ox, oy = 0, K - g["h"]
        else:
            ox = ox + chain[i - 1]["w"] + (1 if g["mode"] == 1 else 0)
            oy = oy - g["h"] - (1 if g["mode"] == 2 else 0)
        assert oy >= 0 and ox + g["w"] <= K
        pos.append((ox, oy))
    t = np.empty(K, dtype=int)
    used = np.zeros((K, K), dtype=bool)
    col = 0
    for i, ((ox, oy), g) in enumerate(zip(pos, chain)):
        if ox > col:                          # buffer column: keeps the previous threshold
            t[col:ox] = pos[i - 1][1]
        t[ox:ox + g["w"]] = oy
        used[ox:ox + g["w"], oy:oy + g["h"]] = True
        col = ox + g["w"]
    t[col:] = pos[-1][1]
    squares = []
    for i in range(K):
        for j in range(K):
            if not used[i, j]:
                shift = f if j >= t[i] else 0.0
                squares.append((i + 0.5 + shift, j + 0.5 + shift, 0.0))
    for p, (ox, oy) in zip(parts, pos):
        squares.extend(map(tuple, p + [ox, oy, 0.0]))
    return np.array(squares), K + f
