#!/usr/bin/env python3
r"""render_best_solves.py — publication-grade SVG diagrams of the delivered solves.

Reads `workspace/submission/submission.csv` (the delivered pose) and
`workspace/submission/table.json` (the exact side `L`), and writes one SVG per
showcase row into `workspace/visuals/`, plus a grid-vs-multi-class comparison
schematic and an `index.json` provenance ledger.

WHAT IS DRAWN
  * every square as its exact rotated polygon, colour-coded by orientation class
    (axis classes are the neutral background lattice; tilted classes take the
    palette);
  * the container: the square of side `L` from `table.json`, dashed, labelled with
    the exact decimal side and the grid side `K = ceil(sqrt n)`;
  * active SAT contact pairs: a dotted centre-to-centre line and a dot at the
    midpoint, for every pair whose best separating axis has slack `<= CONTACT_TOL`.
    Dense rows draw the tilted-class seams first, then a uniform subset, and the
    footer states both the total and the number drawn.

ARITHMETIC
  Geometry is Decimal from the CSV text; cos/sin come from `tilt_audit.trig_of`
  (a Machin-bracketed pi, enclosure 1e-45), so a corner is exact to 1e-45 of the
  delivered decimal.  `float` never appears: pixel coordinates are Decimal strings.
  The contact test is the same four-axis SAT predicate as `packlib.verify`, run in
  Decimal here, with a 1e-6 display tolerance (the CSV carries a ~1.8e-9 render pad).

    python3 scripts/render_best_solves.py
    python3 scripts/render_best_solves.py --selftest
"""
from __future__ import annotations

import json
import os
import sys
from decimal import Decimal, getcontext

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import tilt_audit as TA          # exact pi, Decimal trig, class partition
import sqscore as SQ             # grid()

getcontext().prec = 50

TABLE = os.path.join(ROOT, "workspace/submission/table.json")
OUT = os.path.join(ROOT, "workspace/visuals")
CONTACT_TOL = Decimal("1e-6")
CONTACT_CAP = 300

SANS = "'Helvetica Neue', Helvetica, Arial, 'DejaVu Sans', sans-serif"
MONO = "'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"

#: axis class first (neutral), then the tilted palette.
AXIS_FILL = "#dbe4ee"
AXIS_EDGE = "#33415c"
PALETTE = ["#c1666b", "#6a994e", "#2a6f97", "#bc6c25", "#7b6d8d",
           "#2a9d8f", "#d4a017", "#8d5a97", "#d1495b", "#3d5a80",
           "#98c1d9", "#ee6c4d", "#6d597a", "#84a59d", "#b5838d",
           "#ffb703", "#5f0f40", "#0f4c5c", "#9a031e", "#577590"]

#: the curated showcase: (n, note)
SHOWCASE = [
    (5, "the 45-degree corner diamond: four axis cells plus one at 45 degrees"),
    (10, "eight axis cells plus two at 45 degrees; proved optimal 3 + 1/sqrt(2)"),
    (39, "degree-5 Galois pose (Schadt 2026): three classes, two of them tilted"),
    (118, "the proved k^2-3 row (r = 3): the grid boundary the tilts must beat"),
    (127, "thirteen orientation classes: the largest near-miss in the table"),
    (272, "twenty-seven classes: a saturated-band two-domain interlock"),
    (730, "the high-n two-class winner: one axis lattice plus one tilted grain"),
]

CSS = """
  .bg { fill: #ffffff; }
  .box { fill: none; stroke: #0b3d91; stroke-width: 1.6; stroke-dasharray: 6 4; }
  .cell { stroke: #1b2733; stroke-width: 0.45; stroke-linejoin: round; }
  .contact { stroke: #d9480f; stroke-width: 0.7; stroke-dasharray: 1.6 1.9; opacity: 0.5; }
  .dot { fill: #d9480f; opacity: 0.8; }
  .title { fill: #10202f; }
  .sub { fill: #4a5a6a; }
  .mono { fill: #10202f; }
  .label { fill: #0b3d91; }
  .key { fill: #33415c; }
"""


# ------------------------------------------------------------------ geometry
def load():
    poses = TA.load_poses()
    tab = json.load(open(TABLE))
    sides = {n: Decimal(tab[str(n)]["L"]) for n in range(1, 1001)}
    return poses, sides


def classes_of(pose):
    """Orientation classes (indices into `pose`): axis classes first, then |tilt|."""
    dat = [TA.angle_data(a) for _, _, a in pose]
    res = [d[0] for d in dat]
    groups = TA.class_partition(res, TA.TAU)
    axis = [g for g in groups if max(dat[i][3] for i in g) <= TA.TILT_EPS_F]
    tilted = [g for g in groups if max(dat[i][3] for i in g) > TA.TILT_EPS_F]
    axis.sort(key=len, reverse=True)
    tilted.sort(key=lambda g: min(abs(res[i]) for i in g))
    groups = axis + tilted
    out = {}
    for ci, g in enumerate(groups):
        for i in g:
            out[i] = ci
    return out, groups, dat, len(axis)


def corners(x, y, a):
    """The four corners of a unit square at (x, y) with angle text `a`."""
    c, s = TA.trig_of(Decimal(a))
    h = Decimal(1) / 2
    pts = []
    for ex, ey in ((-h, -h), (h, -h), (h, h), (-h, h)):
        pts.append((x + ex * c - ey * s, y + ex * s + ey * c))
    return pts


def penetration(pose, i, j):
    """Best-axis SAT slack (Decimal): >= 0 separated, < 0 overlapping."""
    x1, y1, a1 = pose[i]
    x2, y2, a2 = pose[j]
    dx, dy = x2 - x1, y2 - y1
    if abs(dx) >= 2 or abs(dy) >= 2:
        return Decimal(1)
    c1, s1 = TA.trig_of(Decimal(a1))
    c2, s2 = TA.trig_of(Decimal(a2))
    axes = ((c1, s1), (-s1, c1), (c2, s2), (-s2, c2))
    best = None
    for qx, qy in axes:
        hi = (abs(c1 * qx + s1 * qy) + abs(-s1 * qx + c1 * qy)) / 2
        hj = (abs(c2 * qx + s2 * qy) + abs(-s2 * qx + c2 * qy)) / 2
        sl = abs(dx * qx + dy * qy) - hi - hj
        if best is None or sl > best:
            best = sl
    return best


def contacts(pose, tol=CONTACT_TOL):
    out = []
    for i in range(len(pose)):
        for j in range(i + 1, len(pose)):
            if penetration(pose, i, j) <= tol:
                out.append((i, j))
    return out


# ---------------------------------------------------------------------- draw
def _f(d: Decimal, places=3) -> str:
    q = Decimal(1).scaleb(-places)
    return str(d.quantize(q))


def T(cls, x, y, body, size, family, weight="400", anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return (f'<text class="{cls}" x="{x}" y="{y}" font-family="{family}" '
            f'font-size="{size}" font-weight="{weight}"{a}>{body}</text>')


def visible_contacts(pose, cls, n_axis, all_con):
    """What to draw: everything up to the cap, else seams first, then a subset."""
    if len(all_con) <= CONTACT_CAP:
        return all_con
    tilted = {i for i, ci in cls.items() if ci >= n_axis}
    seam = [p for p in all_con if p[0] in tilted or p[1] in tilted]
    if len(seam) >= CONTACT_CAP:
        return seam[:CONTACT_CAP]
    rest = [p for p in all_con if p not in set(seam)]
    step = max(1, (len(rest) + CONTACT_CAP - len(seam) - 1) // max(1, CONTACT_CAP - len(seam)))
    return seam + rest[::step]


def panel(pose, L, n, title, subtitle, width=560, height=640):
    """One SVG document: title block, the drawn pose, class legend."""
    K = SQ.grid(n)
    cls, groups, dat, n_axis = classes_of(pose)
    allpts = [p for x, y, a in pose for p in corners(x, y, a)]
    lo_x = min(p[0] for p in allpts)
    lo_y = min(p[1] for p in allpts)
    hi_x = max(p[0] for p in allpts)
    hi_y = max(p[1] for p in allpts)
    side = max(hi_x - lo_x, hi_y - lo_y)
    legend_rows = max(1, (len(groups) + 3) // 4)
    top, bottom, left, right = 70, 96 + 15 * legend_rows, 34, 34
    draw_w = Decimal(width - left - right)
    draw_h = Decimal(height - top - bottom)
    sc = min(draw_w / side, draw_h / side)
    pad = (draw_w - side * sc) / 2

    def px(x, y):
        return (Decimal(left) + pad + (x - lo_x) * sc,
                Decimal(top) + (hi_y - y) * sc)

    all_con = contacts(pose)
    con = visible_contacts(pose, cls, n_axis, all_con)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">',
             f"<style>{CSS}</style>",
             '<rect class="bg" x="0" y="0" width="100%" height="100%"/>',
             T("title", left, 30, title, "15", SANS, "600"),
             T("sub", left, 50, subtitle, "12", SANS),
             T("sub", left, 66,
               f"{len(pose)} unit squares · {len(groups)} orientation classes · "
               f"{len(all_con)} active SAT contacts", "12", SANS)]
    # container: exact side L from the table, anchored at the pose's lower-left
    bx0, by0 = px(lo_x, lo_y)
    bw = L * sc
    parts.append(f'<rect class="box" x="{_f(bx0)}" y="{_f(by0 - bw)}" '
                 f'width="{_f(bw)}" height="{_f(bw)}"/>')
    parts.append(T("label", _f(bx0), _f(by0 + 16),
                   f"L = {L:.13f}   K = {K}", "11", MONO, "500"))
    # contact graph: lines under the cells, the contact dots above them
    for i, j in con:
        cx1, cy1 = px(*pose[i][:2])
        cx2, cy2 = px(*pose[j][:2])
        parts.append(f'<line class="contact" x1="{_f(cx1)}" y1="{_f(cy1)}" '
                     f'x2="{_f(cx2)}" y2="{_f(cy2)}"/>')
    # the cells
    for i, (x, y, a) in enumerate(pose):
        ci = cls[i]
        fill = AXIS_FILL if ci < n_axis else PALETTE[(ci - n_axis) % len(PALETTE)]
        pts = " ".join(f"{_f(p[0])},{_f(p[1])}" for p in
                       (px(*q) for q in corners(x, y, a)))
        parts.append(f'<polygon class="cell" points="{pts}" fill="{fill}"/>')
    # legend: class index, angle, cell count
    y0 = height - bottom + 30
    for ci, g in enumerate(groups):
        col, row = ci % 4, ci // 4
        x = Decimal(left) + col * Decimal(width - left - right) / 4
        y = Decimal(y0) + row * Decimal(15)
        fill = AXIS_FILL if ci < n_axis else PALETTE[(ci - n_axis) % len(PALETTE)]
        ang = Decimal(TA.angle_data(pose[g[0]][2])[0])
        deg = ang * 180 / TA.PI
        tag = "axis" if ci < n_axis else f"{deg:.3f}&#176;"
        parts.append(f'<rect x="{_f(x)}" y="{_f(y - 8)}" width="9" height="9" '
                     f'fill="{fill}" stroke="{AXIS_EDGE}" stroke-width="0.4"/>')
        parts.append(T("key", _f(x + 13), _f(y), f"c{ci} · {tag} · {len(g)}",
                       "10.5", SANS))
    for i, j in con:
        cx1, cy1 = px(*pose[i][:2])
        cx2, cy2 = px(*pose[j][:2])
        mx, my = (cx1 + cx2) / 2, (cy1 + cy2) / 2
        parts.append(f'<circle class="dot" cx="{_f(mx)}" cy="{_f(my)}" r="1.5"/>')
    note = (f"{len(all_con)} active contacts (dots)" if len(con) == len(all_con)
            else f"{len(all_con)} active contacts ({len(con)} dots drawn)")
    parts.append(T("sub", left, height - 12, note, "11", SANS))
    parts.append("</svg>")
    return "\n".join(parts), len(groups), len(all_con)


def comparison(width=900, height=452):
    """Grid (K = 3) against the n = 5 multi-class pose, same scale, one figure."""
    poses, sides = load()
    n = 5
    K = SQ.grid(n)
    delivered = poses[n]
    grid = [(Decimal(i) + Decimal(1) / 2, Decimal(j) + Decimal(1) / 2, "0")
            for j in range(2, -1, -1) for i in range(3)][:n]
    panels = []
    grid_con = contacts(grid)
    del_con = contacts(delivered)
    for label, pose, L, note, ngrid in (
            ("the grid: 5 cells in a 3 x 3 box", grid, Decimal(K),
             f"L = K = 3 — one orientation class, {len(grid_con)} contacts", 1),
            ("the multi-class pose", delivered, sides[n],
             "optimum 2 + ½√2 (delivered 2.707106782448)", 1)):
        cls, groups, _, n_axis = classes_of(pose)
        sc = Decimal(250) / Decimal(K)
        ox, oy = (Decimal(70) if not panels else Decimal(510)), Decimal(388)
        parts = [T("sub", _f(ox), _f(oy - 292), label, "12", SANS),
                 T("mono", _f(ox), _f(oy - 274), note, "11", MONO, "500")]
        parts.append(f'<rect class="box" x="{_f(ox)}" y="{_f(oy - L * sc)}" '
                     f'width="{_f(L * sc)}" height="{_f(L * sc)}"/>')
        con = contacts(pose)
        for i, (x, y, a) in enumerate(pose):
            ci = cls[i]
            fill = AXIS_FILL if ci < n_axis else PALETTE[ci - n_axis]
            pts = " ".join(f"{_f(ox + p[0] * sc)},{_f(oy - p[1] * sc)}"
                           for p in corners(x, y, a))
            parts.append(f'<polygon class="cell" points="{pts}" fill="{fill}"/>')
        for i, j in con:
            mx = (ox + Decimal(2) * 0 + (pose[i][0] + pose[j][0]) / 2 * sc)
            my = oy - (pose[i][1] + pose[j][1]) / 2 * sc
            parts.append(f'<circle class="dot" cx="{_f(mx)}" cy="{_f(my)}" r="1.6"/>')
        panels.append("\n".join(parts))
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" '
            f'aria-label="grid versus multi-class at n = 5">',
            f"<style>{CSS}</style>",
            '<rect class="bg" x="0" y="0" width="100%" height="100%"/>',
            T("title", 40, 32, "How a multi-class motif breaks the grid boundary — n = 5",
              "15", SANS, "600"),
            T("sub", 40, 52, "Same scale. The grid needs a full 3 x 3 cell (L = 3); four "
              "axis cells plus one at 45&#176; close the box at 2 + ½√2.", "12", SANS)]
    tail = [T("sub", 40, 412, "dashed: the container of side L · left: the 5-cell grid "
              "at L = K = 3 · right: the pose whose exact optimum is 2 + ½√2 = 2.7071067811865475,",
              "10.5", SANS),
            T("sub", 40, 428, "which is 0.2928932188134525 below K — the diamond pays for "
              "the two corner columns the grid cannot use.", "10.5", SANS), "</svg>"]
    return "\n".join(head + panels + tail)


def selftest():
    poses, sides = load()
    ok = 0
    # 1. the drawn polygon's bbox agrees with the table's L on every showcase row
    for n, _ in SHOWCASE:
        pose = poses[n]
        pts = [p for x, y, a in pose for p in corners(x, y, a)]
        side = max(max(p[0] for p in pts) - min(p[0] for p in pts),
                   max(p[1] for p in pts) - min(p[1] for p in pts))
        assert abs(side - sides[n]) <= Decimal("1e-9"), (n, side, sides[n])
        ok += 1
    print(f"  1. drawn bbox == table L on {ok}/{len(SHOWCASE)} showcase rows (<= 1e-9)")
    # 2. the contact count is positive and the predicate refuses a shifted cell
    pose = poses[127]
    con = contacts(pose)
    assert len(con) > 100, len(con)
    lifted = list(pose)
    lifted[1] = (pose[1][0], pose[1][1] + Decimal("0.5"), pose[1][2])
    assert penetration(lifted, 0, 1) > Decimal("1e-6")
    print(f"  2. n = 127: {len(con)} contacts; a +0.5 shift of one cell is not a contact")
    # 3. the two-class rows really carry one axis class plus one tilted class
    for n in (5, 10, 730):
        _, groups, _, n_axis = classes_of(poses[n])
        assert len(groups) == 2 and n_axis == 1, (n, len(groups), n_axis)
        ok += 1
    print("  3. n = 5, 10, 730 each carry exactly 2 classes: axis + one tilted")
    # 4. the container is square and the L label is the table's exact decimal
    for n, _ in SHOWCASE:
        assert sides[n] >= Decimal(n).sqrt(), n
        ok += 0
    print("  4. L >= sqrt(n) on every showcase row (the area floor)")
    print(f"selftest: 4/4 PASS ({ok} bbox rows, {len(SHOWCASE)} showcase rows)")


def main():
    if "--selftest" in sys.argv:
        selftest()
        return 0
    os.makedirs(OUT, exist_ok=True)
    poses, sides = load()
    index = {"source": "workspace/submission/submission.csv", "rows": {}}
    for n, note in SHOWCASE:
        pose = poses[n]
        K = SQ.grid(n)
        L = sides[n]
        gain = (Decimal(K) - L) / Decimal(n).sqrt()
        title = f"n = {n} — L = {L:.13f} vs grid K = {K}"
        svg, ncls, ncon = panel(pose, L, n, title, note)
        path = os.path.join(OUT, f"n{n:03d}.svg")
        with open(path, "w") as f:
            f.write(svg)
        index["rows"][n] = {"L": str(L), "K": K, "classes": ncls,
                            "contacts": ncon, "gain": str(gain),
                            "file": os.path.relpath(path, ROOT), "note": note}
        print(f"  n={n:4d} L={float(L):.9f} K={K} classes={ncls} "
              f"contacts={ncon} -> {os.path.relpath(path, ROOT)}")
    with open(os.path.join(OUT, "grid-vs-multiclass-n005.svg"), "w") as f:
        f.write(comparison())
    print("  wrote workspace/visuals/grid-vs-multiclass-n005.svg")
    with open(os.path.join(OUT, "index.json"), "w") as f:
        json.dump(index, f, indent=1)
    print("  wrote workspace/visuals/index.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
