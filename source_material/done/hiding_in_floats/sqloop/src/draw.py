"""Draw rectangle gadgets."""
import json, math, sys, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle


def square(ax, x, y, t):
    c, s = math.cos(t), math.sin(t)
    P = [(x + a * c - b * s, y + a * s + b * c) for a, b in ((.5, .5), (-.5, .5), (-.5, -.5), (.5, -.5))]
    tilt = abs((math.degrees(t) + 45) % 90 - 45)
    ax.add_patch(Polygon(P, closed=True, fc="#dde3ea" if tilt < 0.05 else plt.cm.viridis(tilt / 45), ec="k", lw=.4))


def gadgets(rs, path, cols=4):
    rows = (len(rs) + cols - 1) // cols
    fig, axs = plt.subplots(rows, cols, figsize=(4.6 * cols, 4.8 * rows), squeeze=False)
    for ax in axs.flat:
        ax.axis("off")
    for ax, r in zip(axs.flat, rs):
        W, H = r["w"] + r["f"], r["h"] + r["f"]
        for q in r["state"]:
            square(ax, *q)
        ax.add_patch(Rectangle((0, 0), W, H, fill=False, ec="crimson", lw=1.2))
        ax.set_xlim(-.1, W + .1); ax.set_ylim(-.1, H + .1); ax.set_aspect("equal")
        ax.set_title("%d x %d, +%d squares, extra width %.6f" % (r["w"], r["h"], r["d"], r["f"]), fontsize=10)
    plt.tight_layout()
    plt.savefig(path, dpi=90)


if __name__ == "__main__":
    R = {}
    for l in open(sys.argv[1]):
        r = json.loads(l)
        k = (r["w"], r["h"], r["d"])
        if k not in R or r["f"] < R[k]["f"]:
            R[k] = r
    keys = sorted(R, key=lambda k: R[k]["f"] - R[k]["old"])[:int(sys.argv[3])]
    gadgets([R[k] for k in keys], sys.argv[2])
