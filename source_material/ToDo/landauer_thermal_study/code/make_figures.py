#!/usr/bin/env python3
"""Generate every figure of the Landauer thermal study.

Each figure is drawn from `glm_universal.reasoning.landauer_thermal` directly,
never from a transcribed number, so the pictures cannot drift from the reported
figures.  Run from the GLM repository root:

    PYTHONPATH=src python3 code/make_figures.py --out figures

Exact rationals are converted to floats only for plotting; no reported figure
anywhere in the study depends on a float (GLM directive D7).
"""
from __future__ import annotations

import argparse
import pathlib
from fractions import Fraction

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from glm_universal.reasoning import landauer_thermal as lt
from glm_universal.reasoning.pcgs import PhysicalCostLayer as PCL

INK = "#1a1a2e"
HOT = "#c0392b"      # heat that is forced / erasure
COOL = "#2471a3"     # reversible / free
WARN = "#d68910"     # switching, the term that dominates
GREY = "#7f8c8d"


def _f(x) -> float:
    return float(Fraction(x))


def _style(ax, title, xlabel=None, ylabel=None):
    ax.set_title(title, fontsize=11, fontweight="bold", color=INK, pad=10)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=9, color=INK)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=9, color=INK)
    ax.tick_params(labelsize=8, colors=INK)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GREY)
    ax.grid(axis="y", alpha=0.25, linewidth=0.6)


def fig1_erasure_ledger(out: pathlib.Path):
    """Bits erased by each operation, measured by enumerating its domain."""
    ledger = lt.operation_ledger()
    ledger = sorted(ledger, key=lambda r: (r["erased_lower"], r["operation"]))
    names = [r["operation"] for r in ledger]
    erased = [int(r["erased_lower"]) for r in ledger]
    colours = [COOL if r["reversible"] else HOT for r in ledger]

    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    bars = ax.barh(names, erased, color=colours, height=0.66)
    for bar, row in zip(bars, ledger):
        width = bar.get_width()
        label = (f"0 bits  ({row['domain']}→{row['image']})" if width == 0
                 else f"{int(width)} bits  ({row['domain']}→{row['image']})")
        ax.text(width + 0.06, bar.get_y() + bar.get_height() / 2, label,
                va="center", fontsize=7.6, color=INK)
    ax.set_xlim(0, 4.4)
    _style(ax, "Figure 1 — Erasure is measured, not named",
           "bits erased, log₂(|domain| / |image|)")
    ax.legend(handles=[Patch(color=COOL, label="bijective → erases nothing"),
                       Patch(color=HOT, label="not bijective → erases")],
              fontsize=8, loc="lower right", frameon=False)
    fig.tight_layout()
    fig.savefig(out / "fig1_erasure_ledger.png", dpi=170)
    plt.close(fig)


def fig2_the_gap(out: pathlib.Path):
    """The two terms of the heat, on a log scale: the whole result in one plot."""
    per_bit = _f(lt.landauer_per_bit_bracket()["lower"])
    switching = _f(PCL.cmos_per_op())
    same = lt.same_work_report()
    erased = int(same["irreversible"]["bits_erased"])

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    labels = ["erase 1 bit\n(Landauer floor)", f"erase {erased} bits\n(the whole job)",
              "one CMOS\nswitching event"]
    values = [per_bit, per_bit * erased, switching]
    bars = ax.bar(labels, values, color=[HOT, HOT, WARN], width=0.55)
    ax.set_yscale("log")
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value * 1.5,
                f"{value:.3e} J", ha="center", fontsize=8.4, color=INK)
    ax.annotate("", xy=(2, switching), xytext=(0, per_bit),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=1.1,
                                connectionstyle="arc3,rad=-0.25"))
    rate = _f(lt.exchange_rate()["R"])
    ax.text(1.0, switching * 0.06,
            f"one operation = the heat of erasing\n{rate:,.2f} bits  (R)",
            ha="center", fontsize=9, color=INK, fontweight="bold")
    ax.set_ylim(per_bit * 0.3, switching * 40)
    _style(ax, "Figure 2 — The gap that decides the question",
           None, "joules (log scale)")
    fig.tight_layout()
    fig.savefig(out / "fig2_the_gap.png", dpi=170)
    plt.close(fig)


def fig3_same_work(out: pathlib.Path):
    """The same work, two routes: Landauer heat vanishes, total heat doubles."""
    same = lt.same_work_report()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 4.0))

    landauer = [_f(same["irreversible"]["landauer_J_lower"]),
                _f(same["reversible"]["landauer_J_upper"])]
    ax1.bar(["irreversible\nin place", "reversible\ninto ancilla"], landauer,
            color=[HOT, COOL], width=0.5)
    for i, value in enumerate(landauer):
        ax1.text(i, value + max(landauer) * 0.04,
                 f"{value:.3e} J" if value else "0 J exactly",
                 ha="center", fontsize=8.4, color=INK, fontweight="bold")
    ax1.set_ylim(0, max(landauer) * 1.28)
    _style(ax1, "Landauer heat\nreversible wins: exactly zero", None, "joules")

    total = [_f(same["irreversible"]["total_J_lower"]),
             _f(same["reversible"]["total_J_lower"])]
    ax2.bar(["irreversible\nin place", "reversible\ninto ancilla"], total,
            color=[HOT, COOL], width=0.5)
    for i, value in enumerate(total):
        ax2.text(i, value + max(total) * 0.04, f"{value:.3e} J",
                 ha="center", fontsize=8.4, color=INK, fontweight="bold")
    ax2.set_ylim(0, max(total) * 1.28)
    ax2.text(0.5, max(total) * 0.55, "×2 hotter", ha="center", fontsize=10,
             color=WARN, fontweight="bold")
    _style(ax2, "Total heat\nreversible loses: twice the operations", None, "joules")
    fig.suptitle("Figure 3 — The same work, two routes",
                 fontsize=11.5, fontweight="bold", color=INK, y=1.0)
    fig.tight_layout()
    fig.savefig(out / "fig3_same_work.png", dpi=170)
    plt.close(fig)


def fig4_break_even(out: pathlib.Path):
    """Where reversibility starts paying: the adiabatic boundary."""
    be = lt.break_even_report()
    per_bit = _f(lt.landauer_per_bit_bracket()["lower"])
    stated = _f(PCL.cmos_per_op())
    e = int(be["bits_erased_per_block_irreversibly"])
    d = int(be["extra_operations_per_block_reversibly"])

    xs = [Fraction(10) ** (Fraction(k, 4)) * Fraction(10) ** -24
          for k in range(0, 49)]
    xs_f = [_f(x) for x in xs]
    saving = [per_bit * e] * len(xs)
    extra = [_f(x) * d for x in xs]

    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    ax.loglog(xs_f, saving, color=HOT, lw=2,
              label=f"Landauer heat avoided  ({e} bits)")
    ax.loglog(xs_f, extra, color=WARN, lw=2,
              label=f"extra switching heat  ({d} extra operation)")
    crossover = per_bit * e / d
    ax.axvline(_f(crossover), color=INK, ls="--", lw=1.2)
    ax.axvline(stated, color=GREY, ls=":", lw=1.4)
    ax.text(_f(crossover) * 1.4, per_bit * e * 30,
            f"break even\n{_f(crossover):.2e} J/op", fontsize=8.4, color=INK)
    ax.text(stated * 0.55, per_bit * e * 3e4,
            f"this package's\nstated CMOS\n{stated:.2e} J/op",
            fontsize=8.4, color=GREY, ha="right")
    ax.fill_between(xs_f, saving, extra,
                    where=[x > _f(crossover) for x in xs_f],
                    color=WARN, alpha=0.12)
    ax.text(_f(crossover) * 30, per_bit * e * 0.02,
            "reversible is HOTTER here\n(the machine as it is)",
            fontsize=8.6, color=WARN, fontweight="bold")
    ax.text(_f(crossover) / 300, per_bit * e * 8,
            "reversible\nwins here", fontsize=8.6, color=COOL, fontweight="bold")
    _style(ax, "Figure 4 — Where reversibility starts paying",
           "switching energy per operation (J, log scale)", "heat per block (J)")
    ax.legend(fontsize=8, loc="upper left", frameon=False)
    fig.tight_layout()
    fig.savefig(out / "fig4_break_even.png", dpi=170)
    plt.close(fig)


def fig5_access_model(out: pathlib.Path):
    """Read, write and delete: erasure against operation count."""
    ledger = list(lt.access_ledger())
    labels = [r["access"].replace(" (", "\n(").replace(", into", ",\ninto")
              for r in ledger]
    erased = [int(r["erased_lower"]) for r in ledger]
    ops = [int(r["operations"]) for r in ledger]

    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    for x, (e, o, row) in enumerate(zip(erased, ops, ledger)):
        colour = COOL if row["bijective"] else HOT
        ax.scatter(o, e, s=200, color=colour, zorder=3, edgecolor="white", lw=1.2)
        ax.annotate(labels[x], (o, e), textcoords="offset points",
                    xytext=(9, 6), fontsize=6.9, color=INK)
    ax.set_xlabel("operations", fontsize=9, color=INK)
    ax.set_ylabel("bits erased", fontsize=9, color=INK)
    ax.set_xlim(-0.4, 4.2)
    ax.set_ylim(-0.4, 3.7)
    ax.legend(handles=[Patch(color=COOL, label="erases nothing"),
                       Patch(color=HOT, label="erases")],
              fontsize=8, loc="upper right", frameon=False)
    _style(ax, "Figure 5 — Read, write and delete priced on both axes",
           "operations (the expensive axis)", "bits erased (the cheap axis)")
    fig.tight_layout()
    fig.savefig(out / "fig5_access_model.png", dpi=170)
    plt.close(fig)


def fig6_optimality_map(out: pathlib.Path):
    """The decision surface: cost in operation equivalents."""
    rate = _f(lt.exchange_rate()["R"])
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    ops = [Fraction(k, 4) for k in range(0, 49)]
    for bits, colour, style in ((0, COOL, "-"), (1, "#5499c7", "--"),
                                (24, WARN, "-."), (4096, HOT, ":")):
        ys = [_f(Fraction(int(o)) + Fraction(bits) / Fraction(rate)) for o in ops]
        ax.plot([_f(o) for o in ops], ys, style, color=colour, lw=1.9,
                label=f"{bits} bits erased")
    ax.plot([_f(o) for o in ops], [_f(o) for o in ops], color=INK, lw=2.2,
            label="operations only (0 bits erased)")
    ax.set_ylim(0, 12)
    _style(ax, "Figure 6 — Why erasure barely moves the bill",
           "gate operations", "total heat (operation equivalents)")
    ax.legend(fontsize=8, loc="upper left", frameon=False)
    ax.text(6.0, 3.2,
            f"even 4096 bits erased — a whole Golay\nsnap — adds only "
            f"{4096 / rate:.4f} of one operation",
            fontsize=8.6, color=INK)
    fig.tight_layout()
    fig.savefig(out / "fig6_optimality_map.png", dpi=170)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="figures")
    args = parser.parse_args()
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for maker in (fig1_erasure_ledger, fig2_the_gap, fig3_same_work,
                  fig4_break_even, fig5_access_model, fig6_optimality_map):
        maker(out)
        print("wrote", maker.__name__)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
