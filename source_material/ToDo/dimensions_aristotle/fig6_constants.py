#!/usr/bin/env python3
"""Figure 6 for the Designed Dimensions study: Attack E, the two named constants.
(a) The pancake (coin) stack in H^1: hexagonal layers at half-integer t, exactly
    tangent -- centres at gauge distance sqrt(2) < 2 with interior-disjoint unit
    balls.  Disjointness is not distance-controlled in the Heisenberg group.
(b) The certified constants ladder: theta_{H^1} >= pi^2/(8*sqrt(3)) = 0.7123
    clears the Assouad-matched benchmark threshold pi^2/64 = 0.1542 by the exact
    factor 8/sqrt(3) = 4.6188; the ratio c(H^1)/c(Euclid-4) is pinned in
    [8/sqrt(3), 64/pi^2] = [4.62, 6.48].
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
import matplotlib.pyplot as plt
from math import pi, sqrt

plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

NAVY, BLUE, BRASS, MUTED, INK = "#162032", "#4A90C4", "#8B7E5A", "#8898A8", "#2A3646"
RUST = "#9C4A3C"
PAPER = "#F4F6F9"

fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.55), dpi=220,
                               constrained_layout=True,
                               gridspec_kw={"width_ratios": [1.08, 1]})

# ================= (a) the coin stack, (x,t) cross-section =================
def pancake(cx, ct, ax, fc="#DCE9F4", ec=NAVY, lw=1.0, z=3):
    tt = np.linspace(-0.25, 0.25, 161)
    xx = (np.maximum(0.0, 1.0 - 16 * tt ** 2)) ** 0.25
    ax.fill(np.r_[cx + xx, cx - xx[::-1]], np.r_[ct + tt, ct + tt[::-1]],
            facecolor=fc, edgecolor=ec, linewidth=lw, zorder=z)

# stack: columns x = 2k (one hex-lattice row), layers t = m/2 (coin spacing)
for k in range(-1, 3):
    for m in range(-1, 3):
        pancake(2 * k, m / 2, axL)

# tangent points: vertical contacts (2k, m/2 + 1/4); head-on contacts (2k+1, m/2)
vt = [(2 * k, m / 2 + 0.25) for k in range(-1, 3) for m in range(0, 2)]
ht = [(2 * k + 1, m / 2) for k in range(-1, 3) for m in range(-1, 3)]
axL.scatter([p[0] for p in vt], [p[1] for p in vt], s=16, color=RUST, zorder=6,
            marker="o", label="vertical tangency\n(gauge distance $\\sqrt{2}<2$)")
axL.scatter([p[0] for p in ht], [p[1] for p in ht], s=16, facecolor="white",
            edgecolor=RUST, linewidth=1.1, zorder=6, marker="o",
            label="head-on tangency\n($|z| = 2$, phase $0$)")

axL.text(-3.3, 1.86, r"$\theta_{H^1} \geq \pi^2/(8\sqrt{3}) = 0.7123$",
         fontsize=8.8, color=NAVY, ha="left", va="center", fontweight="bold")
axL.text(5.3, 1.86, "interiors disjoint,\nexactly", fontsize=7.6, color=RUST,
         ha="right", va="center")

axL.set_xlim(-3.6, 5.6)
axL.set_ylim(-1.55, 2.15)
axL.set_xlabel("$x$   (one row of the $z$-plane)", fontsize=9, color=INK)
axL.set_ylabel("$t$", fontsize=9, color=INK)
axL.spines["top"].set_visible(False); axL.spines["right"].set_visible(False)
axL.spines["left"].set_color(MUTED); axL.spines["bottom"].set_color(MUTED)
axL.tick_params(colors=INK, labelsize=8)
leg = axL.legend(loc="lower left", frameon=False, fontsize=6.7,
                 handlelength=1.0, borderaxespad=0.1, labelspacing=0.35)
for t in leg.get_texts():
    t.set_color(INK)
axL.set_title("(a) Attack E: the pancake stack is exactly tangent",
              fontsize=9, color=INK)

# ================= (b) the certified constants ladder =================
labels = ["Euclid-3 threshold\n(topologically matched)", "Euclid-4 threshold\n(Assouad matched)",
          "naive metric-route stack\n$\\pi^2/(16\\sqrt{3})$", "coin stack (certified)\n$\\pi^2/(8\\sqrt{3})$"]
vals = [pi ** 2 * sqrt(2) / 128, pi ** 2 / 64, pi ** 2 / (16 * sqrt(3)), pi ** 2 / (8 * sqrt(3))]
cols = [MUTED, NAVY, "#A9C8E0", BLUE]
y = np.arange(len(vals))
axR.barh(y, vals, height=0.58, color=cols, edgecolor="white", linewidth=0.8, zorder=3)
for yi, v in zip(y, vals):
    axR.text(v + 0.012, yi, f"{v:.4f}", va="center", ha="left", fontsize=7.6, color=INK,
             zorder=6)
# the remaining room: theta in [0.7123, 1]
axR.axvspan(pi ** 2 / (8 * sqrt(3)), 1.0, color=BRASS, alpha=0.12, zorder=1)
axR.axvline(1.0, color=BRASS, lw=1.2, ls=(0, (4, 2)), zorder=2)
axR.text(1.025, 3.30, "trivial upper\nbound $\\theta \\leq 1$", fontsize=6.9, color=BRASS,
         ha="left", va="center")
axR.annotate("", xy=(pi ** 2 / 64, -0.60), xytext=(pi ** 2 / (8 * sqrt(3)), -0.60),
             arrowprops=dict(arrowstyle="<->", color=RUST, lw=1.1))
axR.text((pi ** 2 / 64 + pi ** 2 / (8 * sqrt(3))) / 2, -0.74,
         "the exact factor $8/\\sqrt{3} = 4.62$",
         fontsize=7.2, color=RUST, ha="center", va="top")
axR.text(0.985, 0.03,
         "code-size ratio pinned:\n"
         r"$c(H^1)/c(\mathrm{Euclid\text{-}4}) \in [8/\sqrt{3},\ 64/\pi^2]$"
         f"\n= [{8/sqrt(3):.2f}, {64/pi**2:.2f}]",
         transform=axR.transAxes, fontsize=7.2, color=NAVY, ha="right", va="bottom",
         bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor=MUTED, lw=0.6))
axR.set_yticks(y)
axR.set_yticklabels(labels, fontsize=7.2, color=INK)
axR.set_xlim(0, 1.30)
axR.set_ylim(-1.05, 3.85)
axR.set_xlabel(r"$\theta$ = packing density of Kor\'anyi unit balls", fontsize=8.8, color=INK)
axR.spines["top"].set_visible(False); axR.spines["right"].set_visible(False)
axR.spines["left"].set_color(MUTED); axR.spines["bottom"].set_color(MUTED)
axR.tick_params(colors=INK, labelsize=7.5)
axR.grid(True, axis="x", ls="--", lw=0.5, alpha=0.2)
axR.set_title("(b) the certified ladder of densities", fontsize=9, color=INK)

fig.savefig("/home/z/my-project/work/packing-study/figs/fig6_constants.png",
            facecolor="white")
plt.close(fig)
print("fig6 saved")
print("ladder:", [f"{v:.6f}" for v in vals])
print("ratios: benchmark x", f"{(pi**2/(8*sqrt(3)))/(pi**2/64):.4f}",
      "= 8/sqrt(3);  topological x", f"{(pi**2/(8*sqrt(3)))/(pi**2*sqrt(2)/128):.4f}")
print("true constant:", repr(pi**2/(8*sqrt(3))), " 64/pi^2 =", repr(64/pi**2))
