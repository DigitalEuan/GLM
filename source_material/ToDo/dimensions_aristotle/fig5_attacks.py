#!/usr/bin/env python3
"""Figure 5 for the Designed Dimensions study: the two headline results of the
attacks on the surviving conjectures.
(a) The best-known staircase, audited: exactly one riser, and it lands on 24
    (data: CS Table 1.1(a); exact optima filled).
(b) The currency trilogy: cube-vs-Euclid code-size ratio under three budget
    matchings -- the winner depends on the currency (exact values).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
import matplotlib.pyplot as plt
from math import pi, log2, sqrt, factorial

mp = None
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

NAVY, BLUE, BRASS, MUTED, INK = "#162032", "#4A90C4", "#8B7E5A", "#8898A8", "#2A3646"
RUST = "#9C4A3C"

def V(d, r=1.0):
    return pi ** (d / 2) * r ** d / float(np.math.gamma(d / 2 + 1) if hasattr(np, 'math') else factorial(d // 2) * 0)

# clean implementation via math.gamma
from math import gamma
def Vd(d, r=1.0):
    return pi ** (d / 2) * r ** d / gamma(d / 2 + 1)

# ---- CS Table 1.1(a) data (radius-one centre densities; best of lattice/nonlattice)
cs = {
    1: (1/2, "A1"), 2: (1/(2*sqrt(3)), "A2"), 3: (1/(4*sqrt(2)), "D3"),
    4: (1/8, "D4"), 5: (1/(8*sqrt(2)), "D5"), 6: (1/(8*sqrt(3)), "E6"),
    7: (1/16, "E7"), 8: (1/16, "E8"), 9: (1/(16*sqrt(2)), "L9"),
    10: (5/128, "P10c"), 11: (9/256, "P11a"), 12: (1/27, "K12"),
    13: (9/256, "P13a"), 14: (1/(16*sqrt(3)), "L14"), 15: (1/(16*sqrt(2)), "L15"),
    16: (1/16, "L16"), 17: (1/16, "L17"), 18: (3**9/4**9, "B18"),
    19: (1/(8*sqrt(2)), "L19"), 20: (7**10/2**31, "B20"), 21: (1/(4*sqrt(2)), "L21"),
    22: (0.33254, "A22"), 23: (1/2, "L23"), 24: (1.0, "L24"), 25: (1/sqrt(2), "L25"),
}
exact = {1: 1.0, 2: pi/sqrt(12), 3: pi/sqrt(18), 8: pi**4/384, 24: pi**12/factorial(12)}
D = {d: dl * Vd(d) for d, (dl, _) in cs.items()}
for d in exact:
    D[d] = exact[d]

fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.6), dpi=220, constrained_layout=True,
                               gridspec_kw={"width_ratios": [1.25, 1]})

# ================= (a) the audited staircase =================
ds = sorted(D)
xs = [d for d in ds if d in (1, 2, 3, 8, 24)]
ys = [np.log10(D[d]) for d in xs]
xo = [d for d in ds if d not in (1, 2, 3, 8, 24)]
yo = [np.log10(D[d]) for d in xo]
axL.plot(xo, yo, "-", color=MUTED, lw=1.3, zorder=3)
axL.scatter(xo, yo, s=24, facecolor="white", edgecolor=BLUE, linewidth=1.2, zorder=5,
            label="densest known packings (CS Table 1.1)")
axL.scatter(xs, ys, s=48, color=BLUE, edgecolor="white", linewidth=1.0, zorder=6,
            label="exact optimum (proven)")

# the riser 23 -> 24
axL.annotate("", xy=(24, np.log10(D[24]) + 0.05), xytext=(23, np.log10(D[23]) + 0.05),
             arrowprops=dict(arrowstyle="-|>", color=RUST, lw=1.8))
axL.annotate("the only riser in 25 steps:\n$\\Delta_{24}/\\Delta_{23} = 2V_{24}/V_{23} = 1.0127$:\n"
             "the lamination into 24 beats any\nproduct stacking by exactly 4",
             xy=(23.5, (np.log10(D[23]) + np.log10(D[24])) / 2 + 0.04), xytext=(5.4, -3.38),
             fontsize=7.4, color=RUST, ha="left", va="bottom",
             arrowprops=dict(arrowstyle="-", color=RUST, lw=0.7, alpha=0.6))

# the conditional 23-dimensional target
axL.plot([23, 23], [np.log10(D[23]) - 0.02, np.log10(D[24]) + 0.02], ls=(0, (3, 2)), color=BRASS, lw=1.5, zorder=4)
axL.scatter([23], [np.log10(D[24])], s=42, facecolor=BRASS, edgecolor="white", linewidth=0.9,
            marker="D", zorder=7)
axL.annotate("if the staircase holds from 23 on,\nthe optimal 23-dim packing lives here:\n"
             "$\\geq \\pi^{12}/12!$ -- 1.27% above every\npacking currently known",
             xy=(22.95, np.log10(D[24])), xytext=(1.6, -2.42), fontsize=7.4, color=BRASS, ha="left",
             arrowprops=dict(arrowstyle="-", color=BRASS, lw=0.7, alpha=0.7))

axL.set_xlim(0.4, 28.5)
axL.set_ylim(-3.62, 0.35)
axL.set_xlabel("dimension  $d$", fontsize=9.5, color=INK)
axL.set_ylabel(r"$\log_{10}\Delta_d$   (best known)", fontsize=9.5, color=INK)
axL.spines["top"].set_visible(False); axL.spines["right"].set_visible(False)
axL.spines["left"].set_color(MUTED); axL.spines["bottom"].set_color(MUTED)
axL.tick_params(colors=INK, labelsize=8.5)
axL.grid(True, ls="--", lw=0.5, alpha=0.2)
leg = axL.legend(loc="upper right", frameon=False, fontsize=7.4)
for t in leg.get_texts():
    t.set_color(INK)
axL.set_title("(a) Attack A: the staircase has one riser", fontsize=9, color=INK)

# ================= (b) the currency trilogy =================
ds3 = [2, 3, 8, 24]
delta_d = {2: pi/sqrt(12), 3: pi/sqrt(18), 8: pi**4/384, 24: pi**12/factorial(12)}
rad = [-log2(2**d * delta_d[d] / Vd(d)) for d in ds3]          # cube/Euclid = 1/(2^d delta)
vol = [-log2(delta_d[d]) for d in ds3]                          # cube/Euclid = 1/Delta
en = [log2(((d + 2) / 12) ** (d / 2) * Vd(d) / (2**d * delta_d[d])) for d in ds3]

x = np.arange(len(ds3))
w = 0.26
b1 = axR.bar(x - w, rad, w, color=NAVY, label="radius matched", zorder=3)
b2 = axR.bar(x, vol, w, color=BLUE, label="volume matched", zorder=3)
b3 = axR.bar(x + w, en, w, color=BRASS, label="energy matched", zorder=3)
axR.axhline(0, color=INK, lw=0.9, zorder=4)
for bars, vals in ((b1, rad), (b2, vol), (b3, en)):
    for rect, v in zip(bars, vals):
        axR.text(rect.get_x() + rect.get_width()/2, v + (0.55 if v >= 0 else -0.55),
                 f"{v:+.1f}", ha="center", va="bottom" if v >= 0 else "top",
                 fontsize=6.6, color=INK, zorder=6)
axR.text(0.02, 0.965, "cube wins", transform=axR.transAxes, fontsize=7.2,
         color=MUTED, ha="left", va="top")
axR.set_xticks(x)
axR.set_xticklabels(["$d=2$", "$d=3$", "$d=8$", "$d=24$"], fontsize=8.5, color=INK)
axR.set_ylabel(r"$\log_2\, M^{\rm cube}_\varepsilon / M^{\rm Euclid}_\varepsilon$  [bits]",
               fontsize=8.6, color=INK)
axR.set_ylim(-27.5, 12.6)
axR.spines["top"].set_visible(False); axR.spines["right"].set_visible(False)
axR.spines["left"].set_color(MUTED); axR.spines["bottom"].set_color(MUTED)
axR.tick_params(colors=INK, labelsize=8.5)
axR.grid(True, axis="y", ls="--", lw=0.5, alpha=0.2)
leg = axR.legend(loc="lower left", frameon=False, fontsize=6.9)
for t in leg.get_texts():
    t.set_color(INK)
axR.set_title("(b) Attack B: the currency decides", fontsize=9, color=INK)

fig.savefig("/home/z/my-project/work/packing-study/figs/fig5_attacks.png", facecolor="white")
plt.close(fig)
print("fig5 saved")
print("trilogy values (d=2,3,8,24):")
print("  radius:", [f"{v:.4f}" for v in rad])
print("  volume:", [f"{v:.4f}" for v in vol])
print("  energy:", [f"{v:.4f}" for v in en])
