#!/usr/bin/env python3
"""Figure for the consolidated edition's new Section 2: the dimension landscape.

The map: best-known centre densities (min-distance-2 normalisation = Conway-
Sloane radius-one convention) for d = 1..36, read from Cohn-Elkies (2003)
Table 3 'Best Packing Known' column (cross-checked equal to CS Table 1.1),
the published LP anchors (CE Table 3), and this study's deepest exactly
certified bounds (sorties 2-4).  Log scale: the landscape spans five orders
of magnitude by d = 36.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

NAVY, BLUE, BRASS, MUTED, RUST, INK = "#162032", "#4A90C4", "#8B7E5A", "#8898A8", "#9C4A3C", "#2A3646"

# ---- CE 2003 Table 3, read from the arXiv source (math/0110009) ----
BEST = {1: 0.5, 2: 0.28868, 3: 0.17678, 4: 0.125, 5: 0.08839, 6: 0.07217,
        7: 0.0625, 8: 0.0625, 9: 0.04419, 10: 0.03906, 11: 0.03516,
        12: 0.03704, 13: 0.03516, 14: 0.03608, 15: 0.04419, 16: 0.0625,
        17: 0.0625, 18: 0.07508, 19: 0.08839, 20: 0.13154, 21: 0.17678,
        22: 0.33254, 23: 0.5, 24: 1.0, 25: 0.70711, 26: 0.57735,
        27: 0.70711, 28: 1.0, 29: 0.70711, 30: 1.0, 31: 1.2095,
        32: 2.5658, 33: 2.2220, 34: 2.2220, 35: 2.8284, 36: 4.4394}
ANCHOR = {1: 0.5, 2: 0.28868, 3: 0.18616, 4: 0.13126, 5: 0.09975,
          6: 0.08084, 7: 0.06933, 8: 0.06251, 9: 0.05900, 10: 0.05804,
          11: 0.05932, 12: 0.06279, 13: 0.06870, 14: 0.07750, 15: 0.08999,
          16: 0.10738, 17: 0.13150, 18: 0.16503, 19: 0.21202, 20: 0.27855,
          21: 0.37389, 22: 0.51231, 23: 0.71601, 24: 1.01998, 25: 1.48001,
          26: 2.18614, 27: 3.28537, 28: 5.02059, 29: 7.79782, 30: 12.30390,
          31: 19.71397, 32: 32.06222, 33: 52.90924, 34: 88.55925,
          35: 150.29783, 36: 258.54994}
EXACT = {1, 2, 3, 8, 24}
CERT = {1: 0.539906, 2: 0.363743, 3: 0.271386, 4: 0.262035, 8: 0.271338}
CERT_D4_NEW = 4  # new this edition
PHANTOM = 0.5 * 1.012725   # the phantom line at d = 23

fig, ax = plt.subplots(figsize=(7.6, 4.5), dpi=300,
                       constrained_layout=True)

ds = np.array(sorted(BEST))
bv = np.array([BEST[d] for d in ds])
an = np.array([ANCHOR[d] for d in ds])

# frontier band 25..40
ax.axvspan(24.5, 36.5, color=BLUE, alpha=0.08, lw=0)
ax.text(30.5, 0.028, "degree frontier\n25–40 (budget wall)",
        ha="center", va="bottom", fontsize=7.5, color=BLUE, alpha=0.9)

# published LP anchors
ax.plot(ds, an, "--", color=BRASS, lw=1.0, alpha=0.85, zorder=2)
ax.plot(ds, an, "x", color=BRASS, ms=4.5, mew=1.1, zorder=3,
        label="published LP bound (Cohn\u2013Elkies 2003, Table 3)")

# best-known census: filled at exact dims, open elsewhere
exact_ds = np.array([d for d in ds if d in EXACT])
ach_ds = np.array([d for d in ds if d not in EXACT])
ax.plot(ach_ds, [BEST[d] for d in ach_ds], "o", mfc="white", mec=BLUE,
        ms=5, mew=1.2, zorder=4,
        label="best known (achieved; CS Table 1.1 = CE census)")
ax.plot(exact_ds, [BEST[d] for d in exact_ds], "o", color=NAVY, ms=5.5,
        zorder=5, label="exact optimum (1, 2, 3, 8, 24)")

# our certified bounds (sorties 2-4): rust squares, arrow = upper bound
cds = np.array(sorted(CERT))
cvs = np.array([CERT[d] for d in cds])
ax.plot(cds, cvs, "s", color=RUST, ms=4.6, zorder=6,
        label=r"this study, exactly certified $\leq$ (sorties II--IV)")
for d, v in CERT.items():
    ax.annotate("", xy=(d, v * 1.02), xytext=(d, v * 1.16),
                arrowprops=dict(arrowstyle="-|>", color=RUST, lw=0.9,
                                alpha=0.75))
# the new d=4 record highlighted
ax.plot([4], [CERT[4]], "s", color=RUST, ms=7.5, mfc="none", mew=1.6,
        zorder=7)
ax.annotate("new this edition:\n$0.262035$ at $m{=}11$",
            xy=(4, CERT[4]), xytext=(5.2, 0.155), fontsize=7.5, color=RUST,
            arrowprops=dict(arrowstyle="-", color=RUST, lw=0.8, alpha=0.7))

# the phantom line at d = 23 (1.27% above the achieved 0.5 -- visually
# merged at map scale, which is itself the honest statement)
ax.plot([22.3, 23.7], [PHANTOM, PHANTOM], "-", color=RUST, lw=2.2, zorder=6)
ax.annotate("phantom line $0.5064$",
            xy=(22.55, PHANTOM), xytext=(14.8, 0.60), fontsize=7.5,
            color=RUST,
            arrowprops=dict(arrowstyle="-", color=RUST, lw=0.8, alpha=0.7))

# the d=23 smoke: off-scale, annotate with a break arrow
ax.annotate("our $d{=}23$ certificate:\n$\\leq 28.515$ (m=9, sortie II)",
            xy=(23.25, 1.25), xytext=(26.4, 0.17), fontsize=7.5, color=MUTED,
            arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.9,
                            connectionstyle="arc3,rad=-0.2"))

ax.set_yscale("log")
ax.set_xlim(0.2, 37.3)
ax.set_ylim(2.2e-2, 6e2)
ax.set_xticks([1, 4, 8, 12, 16, 20, 24, 28, 32, 36])
ax.set_xlabel("dimension $d$", fontsize=9)
ax.set_ylabel("centre density (min-distance-2 normalisation)", fontsize=9)
ax.tick_params(labelsize=8)
ax.grid(True, which="major", axis="y", color=MUTED, alpha=0.25, lw=0.5)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(loc="upper left", bbox_to_anchor=(0.015, 0.995), fontsize=7.2,
          frameon=True, framealpha=0.92, edgecolor=MUTED, borderpad=0.5)

fig.savefig("/home/z/my-project/work/packing-study/figs/fig_map_landscape.png")
print("fig_map_landscape.png written")
