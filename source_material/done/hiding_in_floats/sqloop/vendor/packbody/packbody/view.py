"""report.html: a self-contained picture of what the body currently holds."""
import html
import json
import math
import os

import numpy as np

from .geometry import corners, tilted_count
from .tables import grid_side

CSS = """body{font:14px/1.45 system-ui,sans-serif;margin:24px;background:#f6f5f1;color:#1d1d1b}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}
.c{background:#fff;border:1px solid #ddd9ce;border-radius:8px;padding:12px}svg{width:100%;height:auto}
b{font-size:16px}.m{color:#666;font-size:12.5px}"""


def svg(state, side, forces=None):
    z = np.array(state)
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    top = max(forces) if forces is not None and max(forces) > 0 else None
    out = ['<svg viewBox="-0.03 -0.03 %f %f">' % (side + 0.06, side + 0.06),
           '<rect x="0" y="0" width="%f" height="%f" fill="none" stroke="#222" stroke-width="0.03"/>' % (side, side)]
    for i in range(len(z)):
        if forces is None or top is None:
            fill = "#d8cfae"
        elif forces[i] < 1e-9:
            fill = "#ffffff"                                  # unloaded: free or redundant
        else:
            t = math.sqrt(forces[i] / top)
            fill = "rgb(%d,%d,%d)" % (236 - 40 * t, 228 - 138 * t, 200 - 150 * t)
        pts = " ".join("%.5f,%.5f" % (X[i, k], side - Y[i, k]) for k in range(4))
        out.append('<polygon points="%s" fill="%s" stroke="#33302a" stroke-width="0.018"/>' % (pts, fill))
    return "".join(out) + "</svg>"


def report(memory, targets, path, refs=None, refresh=True):
    cards = []
    for n in targets:
        b = memory.best(n)
        if not b:
            continue
        z = np.array(b["state"])
        f = b.get("forces")
        lines = ["side %.10f &nbsp; (grid %d)" % (b["side"], grid_side(n)),
                 "%d tilted, %s unloaded, born by <i>%s</i>" % (
                     tilted_count(z), "?" if f is None else sum(v < 1e-9 for v in f), html.escape(b["born"]))]
        if refs and n in refs:
            gap = b["side"] - refs[n][0]
            lines.append("reference %.10f &nbsp; gap <b>%+.2e</b>" % (refs[n][0], gap))
        cards.append('<div class="c"><b>n = %d</b>%s<div class="m">%s</div></div>'
                     % (n, svg(z, b["side"], f), "<br>".join(lines)))
    doc = ('<!doctype html><meta charset="utf-8">%s<meta name="viewport" content="width=device-width">'
           '<title>PackBody</title><style>%s</style><h2>PackBody</h2>'
           '<p class="m">%d episodes lived. Darker squares carry more contact force; white squares carry none in this force solution (free, or redundant).</p>'
           '<div class="g">%s</div>') % ('<meta http-equiv="refresh" content="20">' if refresh else "", CSS,
                                         memory.d["episodes"], "".join(cards))
    with open(path + ".tmp", "w") as fh:
        fh.write(doc)
    os.replace(path + ".tmp", path)
