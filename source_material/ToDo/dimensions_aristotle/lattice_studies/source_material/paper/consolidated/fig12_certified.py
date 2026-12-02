#!/usr/bin/env python3
"""Figures 1 & 2 (revised) for the Designed Dimensions study.
Fig 1: What is actually certified -- achieved densities, exact optima, and the
       bounds one may legitimately draw (no 'forbidden zone' language).
Fig 2: The magic margin: exact values at 2,3,8,24; certified intervals elsewhere;
       the achieved-margin curve crossing Psi(24); unboundedness via Schmidt/Rogers.
Data: CS Table 1.1(a) (3rd-edition material) centre densities delta = Delta/V_d(1);
exact optima at d = 1,2,3,8,24 (Thue/Fejes Toth/Hales/Viazovska/CKMRV).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
import matplotlib.pyplot as plt
from math import pi, log2, factorial
import mpmath as mp

mp.mp.dps = 40
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

NAVY, BLUE, BRASS, MUTED, INK = "#162032", "#4A90C4", "#8B7E5A", "#8898A8", "#2A3646"

def V(d, r=1.0):
    return float(pi ** (d / 2) * r ** d / mp.gamma(d / 2 + 1))

def zeta(d):
    return float(mp.zeta(d))

# ---- exact optima ----
Delta_exact = {1: 1.0, 2: pi / np.sqrt(12), 3: pi / np.sqrt(18),
               8: pi ** 4 / 384.0, 24: pi ** 12 / factorial(12)}

# ---- CS Table 1.1(a): densest known LATTICE centre densities (radius-one convention) ----
cs_delta = {4: 1/8, 5: 1/(8*np.sqrt(2)), 6: 1/(8*np.sqrt(3)), 7: 1/16,
            9: 1/(16*np.sqrt(2)), 10: 1/(16*np.sqrt(3)), 11: 1/(18*np.sqrt(3)),
            12: 1/27, 13: 1/(18*np.sqrt(3)), 14: 1/(16*np.sqrt(3)), 15: 1/(16*np.sqrt(2)),
            16: 1/16, 17: 1/16, 18: 1/(8*np.sqrt(3)), 19: 1/(8*np.sqrt(2)), 20: 1/8,
            21: 1/(4*np.sqrt(2)), 22: 1/(2*np.sqrt(3)), 23: 1/2,
            25: 1/np.sqrt(2), 26: 1/np.sqrt(3), 27: 1/np.sqrt(2), 28: 1.0,
            29: 1/np.sqrt(2), 30: 1.0, 31: 1.2095,
            32: 3**16 / 2**24, 33: 3**16.5 / 2**25, 34: 3**16.5 / 2**25}
# nonlattice improvements (nonlattice column), for the achieved curve where better
cs_nonlattice = {10: 5/128, 11: 9/256, 13: 9/256, 18: 3**9/4**9, 20: 7/10 * 0 + 7*10**0, 22: 0.33254}
cs_nonlattice = {10: 5/128, 11: 9/256, 13: 9/256, 18: 3**9 / 4**9, 20: 0.13154, 22: 0.33254}

Delta_ach = {}
for d, dl in cs_delta.items():
    Delta_ach[d] = dl * V(d)
for d, dn in cs_nonlattice.items():
    if dn * V(d) > Delta_ach.get(d, 0):
        Delta_ach[d] = dn * V(d)

print("=== certified margins (achieved = CS Table 1.1) ===")
Psi_lb = {}
for d in sorted(Delta_ach):
    val = log2(2 ** (d - 1) * Delta_ach[d] / zeta(d))
    Psi_lb[d] = val
    print(f"d={d:2d}  Delta_LB={Delta_ach[d]:.6g}  Psi_LB={val:.3f}")

print("=== exact margins ===")
Psi_exact = {}
for d in sorted(Delta_exact):
    if d == 1:
        continue
    val = log2(2 ** (d - 1) * Delta_exact[d] / zeta(d))
    Psi_exact[d] = val
    print(f"d={d:2d}  Psi={val:.4f}  (factor {2**val:,.1f})")

print("=== certified interval upper ends (Delta_d < 1) ===")
for d in (4, 5, 6, 7, 16):
    print(f"d={d:2d}  Psi < {log2(2**(d-1)/zeta(d)):.3f}")

print("=== Schmidt/Rogers crossing ===")
c = 1/3  # any c < ln sqrt(2) = 0.3466 is certified (Schmidt 1963)
for d in range(2, 2_000_000):
    if log2(c * d / (2 * zeta(d))) > Psi_exact[24]:
        print(f"Rogers-type lower bound crosses Psi(24) at d ~ {d}")
        break

# ================= FIG 1 : what is certified =================
fig, ax = plt.subplots(figsize=(6.4, 4.1), dpi=220, constrained_layout=True)

ds = np.arange(2, 41)
mh = [np.log10(zeta(int(d)) / 2.0 ** (d - 1)) for d in ds]
kl = [np.log10(2.0 ** (-0.5990 * d)) for d in ds]
sch = [np.log10(c * d * 2.0 ** (-d)) for d in ds]

ax.plot(ds, kl, color=NAVY, lw=2.0, ls=(0, (5, 3)),
        label="Kabatiansky–Levenshtein asymptote $2^{-0.5990d}$\n(a statement about $d\\to\\infty$, not a bound at any finite $d$)")
ax.plot(ds, sch, color=BRASS, lw=1.8, ls=(0, (1, 2)),
        label="Schmidt-type lower bound $c\\,d\\,2^{-d}$\n(any $c<0.35$; Rogers lineage)")
ax.plot(ds, mh, color=MUTED, lw=1.8, ls=(0, (5, 3)),
        label="Minkowski–Hlawka lower bound $\\zeta(d)/2^{d-1}$")

# achieved packings (certified lower bounds)
ax_d = sorted(Delta_ach)
ax_y = [np.log10(Delta_ach[d]) for d in ax_d]
ax.scatter(ax_d, ax_y, s=26, facecolor="white", edgecolor=BLUE, linewidth=1.4, zorder=5,
           label="densest known packings (achieved;\ncertified lower bounds, CS Table 1.1)")

# exact optima
ex_d = [2, 3, 8, 24]
ex_y = [np.log10(Delta_exact[d]) for d in ex_d]
ax.scatter(ex_d, ex_y, s=58, color=BLUE, edgecolor="white", linewidth=1.2, zorder=6,
           label="exact optimum $\\Delta_d$ (proven)")
for d, tx, ty, txt, col in [(8, 9.0, 0.28, "$\\pi^4/384$", INK), (24, 17.6, -3.15, "$\\pi^{12}/12!$", BRASS)]:
    ax.annotate(txt, xy=(d, np.log10(Delta_exact[d])), xytext=(tx, ty),
                fontsize=8.4, color=col,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))

ax.annotate("the asymptote passes BELOW the\nachieved densities here: finite dimensions\nare simply not its business",
            xy=(24, np.log10(2 ** (-0.5990 * 24))), xytext=(25.4, -4.05),
            fontsize=8.0, color=NAVY, ha="left",
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))

ax.set_xlim(1.5, 40)
ax.set_ylim(-11.4, 0.6)
ax.set_xlabel("dimension  $d$", fontsize=10, color=INK)
ax.set_ylabel(r"$\log_{10}\Delta$   (packing density)", fontsize=10, color=INK)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color(MUTED)
ax.spines["bottom"].set_color(MUTED)
ax.tick_params(colors=INK, labelsize=9)
ax.grid(True, ls="--", lw=0.5, alpha=0.2)
leg = ax.legend(loc="lower left", bbox_to_anchor=(0.015, 0.02), frameon=False, fontsize=7.4)
for t in leg.get_texts():
    t.set_color(INK)
fig.savefig("/home/z/my-project/work/packing-study/figs/fig1_certified.png", facecolor="white")
plt.close(fig)
print("fig1 saved")

# ================= FIG 2 : the margin is unbounded =================
fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.6, 3.5), dpi=220, constrained_layout=True,
                               gridspec_kw={"width_ratios": [1.25, 1]})

# --- left: Psi vs d, certified ---
d_list = sorted(set(list(Delta_ach.keys()) + [2, 3, 8, 24]))
psi_pts = []
for d in d_list:
    if d in Psi_exact:
        psi_pts.append((d, Psi_exact[d], True))
    else:
        psi_pts.append((d, Psi_lb[d], False))
xs = [p[0] for p in psi_pts]
ys = [p[1] for p in psi_pts]
exact_mask = [p[2] for p in psi_pts]
axL.plot([x for x, m in zip(xs, exact_mask) if not m], [y for y, m in zip(ys, exact_mask) if not m],
         "-", color=MUTED, lw=1.4, zorder=3,
         label="certified lower bound (achieved packings)")
axL.scatter(xs, ys, s=30, color=[BLUE if m else "white" for m in exact_mask],
            edgecolor=[BLUE if not m else "white" for m in exact_mask],
            linewidth=1.3, zorder=5)
for d in (2, 3, 8, 24):
    axL.scatter([d], [Psi_exact[d]], s=52, color=BLUE, edgecolor="white", linewidth=1.1, zorder=6)
axL.axhline(Psi_exact[24], color=BRASS, lw=1.0, ls=(0, (4, 3)), alpha=0.85, zorder=2)
axL.text(1.5, Psi_exact[24] + 0.5, "$\\Psi(24)=13.98$: max among the exactly solved dimensions",
         fontsize=7.6, color=BRASS, ha="left", va="bottom")
for d, tx, ty in ((23, 18.5, 10.9), (33, 27.5, 17.6)):
    v = Psi_lb.get(d) or Psi_exact[d]
    axL.annotate(f"$\\Lambda_{{{d}}}$: {v:.1f} bits", xy=(d, v), xytext=(tx, ty),
                 fontsize=7.6, color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.6))
axL.set_xlim(0, 35)
axL.set_ylim(-1, 20.4)
axL.set_xlabel("dimension  $d$", fontsize=9.5, color=INK)
axL.set_ylabel(r"margin  $\Psi(d)$  [bits]", fontsize=9.5, color=INK)
axL.spines["top"].set_visible(False)
axL.spines["right"].set_visible(False)
axL.spines["left"].set_color(MUTED)
axL.spines["bottom"].set_color(MUTED)
axL.tick_params(colors=INK, labelsize=8.5)
axL.grid(True, ls="--", lw=0.5, alpha=0.2)
leg = axL.legend(loc="upper left", frameon=False, fontsize=7.6)
for t in leg.get_texts():
    t.set_color(INK)
axL.set_title("(a) the certified margin", fontsize=9, color=INK)

# --- right: unboundedness ---
dd = np.linspace(2, 400000, 4000)
rogers = [log2(c * d / (2 * zeta(min(int(d), 60)))) if d < 60 else log2(c * d / 2) for d in dd]
axR.plot(dd, rogers, color=BRASS, lw=1.9,
         label="lower envelope $\\log_2(c\\,d/2\\zeta(d))$")
axR.axhline(Psi_exact[24], color=BLUE, lw=1.2, ls=(0, (4, 3)))
axR.text(400000 * 0.98, Psi_exact[24] - 1.7, "$\\Psi(24)=13.98$", fontsize=8.2,
         color=BLUE, ha="right", va="top")
axR.axvline(97200, color=MUTED, lw=0.9, ls=(0, (2, 3)))
axR.text(97200 * 1.15, 3.2, "envelope crossing near\n$d\\approx10^5$ (asymptotic\nthreshold unspecified):\nlocates the envelope, not a\ncertified dimension",
         fontsize=7.2, color=INK, ha="left")
axR.set_xscale("log")
axR.set_xlim(2, 400000)
axR.set_ylim(0, 16)
axR.set_xlabel("dimension  $d$  (log scale)", fontsize=9.5, color=INK)
axR.set_ylabel(r"$\Psi$ lower envelope  [bits]", fontsize=9.5, color=INK)
axR.spines["top"].set_visible(False)
axR.spines["right"].set_visible(False)
axR.spines["left"].set_color(MUTED)
axR.spines["bottom"].set_color(MUTED)
axR.tick_params(colors=INK, labelsize=8.5)
axR.grid(True, ls="--", lw=0.5, alpha=0.2, which="both")
leg = axR.legend(loc="upper left", frameon=False, fontsize=7.6)
for t in leg.get_texts():
    t.set_color(INK)
axR.set_title("(b) Proposition: the margin is unbounded", fontsize=9, color=INK)

fig.savefig("/home/z/my-project/work/packing-study/figs/fig2_margin_unbounded.png", facecolor="white")
plt.close(fig)
print("fig2 saved")
