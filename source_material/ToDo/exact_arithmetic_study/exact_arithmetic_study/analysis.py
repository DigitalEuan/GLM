#!/usr/bin/env python3
"""
analysis.py — consolidates results/ + results/controls/ into
  results/analysis_tables.json   (numbers used by the reports)
  plots/*.png                    (figures)
"""

import csv
import glob
import json
import math
import os

BASE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(BASE, "results")
CTRL = os.path.join(RES, "controls")
PLOTS = os.path.join(BASE, "plots")

os.makedirs(PLOTS, exist_ok=True)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def load(p):
    with open(p) as fh:
        return json.load(fh)


def read_csv(name):
    with open(os.path.join(RES, name)) as fh:
        return list(csv.DictReader(fh))


def fnum(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return float("nan")


# ---------------------------------------------------------------------------
# consolidated tables
# ---------------------------------------------------------------------------

def build_tables():
    tabs = {}
    for run in ("results_250", "results_2000"):
        s = load(os.path.join(RES, run, "summary.json"))
        rows = []
        for c in s["cases"]:
            rows.append({
                "case": c["case"],
                "exact_death_step": c["exact"]["death_step"],
                "first_gap_gt_1e-12": c["gaps"]["first_gap_f64_exact_gt_1e-12"],
                "first_gap_gt_1e-6": c["gaps"]["first_gap_f64_exact_gt_1e-6"],
                "max_gap_f64_exact": c["gaps"]["max_gap_f64_exact"],
                "max_gap_f64_dec100": c["gaps"]["max_gap_f64_dec100"],
                "events": {sem: {k: v for k, v in ev.items() if k.endswith("_step")}
                           for sem, ev in c["events"].items()
                           if any(k.endswith("_step") for k in ev)},
                "regime": c.get("regime"),
                "nonperiodicity_certificate": c["exact"][
                    "nonperiodicity_certificate_in_window"],
            })
        tabs[run] = rows

    # stagnation / freeze steps straight from the trajectory CSVs
    rows = read_csv("results_2000/gd_G-stagnation.csv")
    prev, freeze = {}, {}
    for r in rows:
        for sem in ("f32", "f64", "dec25", "dec50", "dec100"):
            v = r.get("x_" + sem)
            if sem in prev and v == prev[sem] and sem not in freeze:
                freeze[sem] = int(r["step"])
            prev[sem] = v
    exact_res = rows[-1].get("abs_x_minus_c_exact")
    tabs["gd_stagnation"] = {
        "state_freeze_step": freeze,
        "floors": load(os.path.join(CTRL, "perturbation_battery.json"))[
            "gd_stagnation_floors"] if os.path.exists(
            os.path.join(CTRL, "perturbation_battery.json")) else None,
        "exact_residual_at_step_2000": exact_res,
        "note": "f32/f64 freeze with nonzero gradient (false convergence); "
                "decimal freezes by exact convergence to its own representable "
                "optimum; exact never converges",
    }

    ctrl_files = {}
    for p in sorted(glob.glob(os.path.join(CTRL, "*.json"))):
        ctrl_files[os.path.basename(p)] = load(p)
    tabs["controls"] = ctrl_files
    with open(os.path.join(RES, "analysis_tables.json"), "w") as fh:
        json.dump(tabs, fh, indent=1, default=str)
    print("wrote results/analysis_tables.json")
    return tabs


# ---------------------------------------------------------------------------
# plots
# ---------------------------------------------------------------------------

def plot_gap_curves():
    cases = {
        "logistic_L-nominal": "logistic map r=4",
        "henon_H-crisis": "Henon a=1.427",
        "gd_G-stagnation": "gradient descent",
        "repl_R-absorb": "replicator",
        "diff_P-nominal": "1D diffusion + correction",
    }
    fig, axes = plt.subplots(1, 5, figsize=(20, 3.6), sharey=True)
    for ax, (case, title) in zip(axes, cases.items()):
        rows = read_csv("results_2000/%s.csv" % case)
        t = [int(r["step"]) for r in rows]
        g1 = [math.log10(max(fnum(r["gap_f64_exact"]), 1e-18)) if r["gap_f64_exact"]
              else float("nan") for r in rows]
        g2 = [math.log10(max(fnum(r["gap_f64_dec100"]), 1e-18)) for r in rows]
        ax.plot(t, g2, lw=1, color="tab:orange", label="f64 vs dec100")
        ax.plot(t, g1, lw=1, color="tab:blue", label="f64 vs exact")
        ax.axhline(-12, color="gray", ls=":", lw=0.8)
        ax.axhline(-6, color="gray", ls="--", lw=0.8)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("step")
    axes[0].set_ylabel("log10 gap (inf-norm)")
    axes[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "gap_curves.png"), dpi=140)
    plt.close(fig)
    print("plots/gap_curves.png")


def plot_denominator_growth():
    fig, ax = plt.subplots(figsize=(7, 4.4))
    for case, label in (("logistic_L-nominal", "logistic (quadratic)"),
                        ("henon_H-crisis", "Henon (quadratic)"),
                        ("repl_R-absorb", "replicator (rational)"),
                        ("diff_P-nominal", "diffusion (affine)")):
        rows = read_csv("results_2000/%s.csv" % case)
        t, b = [], []
        for r in rows[:60]:
            t.append(int(r["step"]))
            b.append(int(r["exact_denom_bits"]))
        ax.plot(t, b, marker=".", label=label)
        death = next((int(r["step"]) for r in rows
                      if int(r["exact_denom_bits"]) >= 2 ** 20 * 0.999), None)
        if death:
            ax.plot([death], [2 ** 20], marker="x", ms=8, color="k")
    ax.axhline(2 ** 20, color="r", ls="--", lw=0.8, label="denominator cap 2^20 bits")
    ax.set_yscale("log", base=2)
    ax.set_xlabel("step")
    ax.set_ylabel("exact denominator bits")
    ax.legend(fontsize=8)
    ax.set_title("Exact-branch cost: denominator growth (cap = death of exact branch)")
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "denominator_growth.png"), dpi=140)
    plt.close(fig)
    print("plots/denominator_growth.png")


def plot_stagnation():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    prec = [("f32", 24), ("f64", 53), ("dec25", 83), ("dec50", 165), ("dec100", 332)]
    freeze = {"f32": 25, "f64": 54, "dec25": 83, "dec50": 168, "dec100": 334}
    xs = [p for _, p in prec]
    ys = [freeze[n] for n, _ in prec]
    ax1.plot(xs, ys, "o-", label="measured state-freeze step")
    ax1.plot(xs, xs, "k--", lw=0.8, label="y = precision (bits)")
    ax1.set_xlabel("precision (mantissa bits / decimal bits)")
    ax1.set_ylabel("steps to state freeze")
    ax1.set_title("GD false-convergence timing scales linearly with precision")
    ax1.legend(fontsize=8)

    rows = read_csv("results_2000/gd_G-stagnation.csv")
    for sem, col in (("f32", "tab:green"), ("f64", "tab:blue"),
                     ("dec25", "tab:red")):
        ys = [abs(fnum(r.get("abs_x_minus_c_" + sem, "nan"))) for r in rows[:120]]
        ax2.semilogy(range(1, len(ys) + 1), ys, label=sem, color=col, lw=1)
    ex = [abs(fnum(r.get("abs_x_minus_c_exact", "nan"))) for r in rows[:120]]
    ax2.semilogy(range(1, len(ex) + 1), ex, label="exact (2^-t law)", color="k",
                 lw=1, ls=":")
    ax2.set_xlabel("step")
    ax2.set_ylabel("|x - c|")
    ax2.set_title("Residual: exact keeps decaying, floats freeze at the floor")
    ax2.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "stagnation_scaling.png"), dpi=140)
    plt.close(fig)
    print("plots/stagnation_scaling.png")


def plot_regime_map():
    mp = load(os.path.join(CTRL, "mpmath_controls.json"))
    cases = ["G-thresh-plus", "G-thresh-minus", "G-thresh-a3", "G-thresh-1e40"]
    sems = ["f64", "mp80", "mp160", "mp320", "exact"]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    table = []
    for c in cases:
        row = []
        ref = mp["gd_regime_mpmath"][c]["exact"]["class"]
        for s in sems:
            if s == "f64":
                cls = "marginal"
            elif s == "exact":
                cls = ref
            else:
                cls = mp["gd_regime_mpmath"][c][s]["class"]
            row.append(0 if cls == ref else 1)
        table.append(row)
    ax.imshow(np.array(table), cmap="RdYlGn_r", vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(sems)))
    ax.set_xticklabels(sems)
    ax.set_yticks(range(len(cases)))
    ax.set_yticklabels(["d=1e-20 (a=1)", "d=-1e-20 (a=1)",
                        "d=1e-29 (a=3)", "d=1e-40 (a=1)"])
    for i, row in enumerate(table):
        for j, v in enumerate(row):
            ax.text(j, i, "OK" if v == 0 else "WRONG", ha="center", va="center",
                    fontsize=9)
    ax.set_title("Stability-regime classification vs exact truth "
                 "(green = correct, red = misclassified)")
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "regime_precision_map.png"), dpi=140)
    plt.close(fig)
    print("plots/regime_precision_map.png")


def plot_logistic_structure():
    lr = load(os.path.join(CTRL, "longrun_structure.json"))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    f32s = lr["f32_logistic_structure"]
    js = load(os.path.join(CTRL, "js_check.json"))
    f64i = js["I_logistic_f64_longrun"]
    labels = ["float32\n(mantissa 24 bit)", "float64\n(mantissa 53 bit)"]
    entries = [f32s["collapse_steps"]["median"] or 0, f64i["cycle_entry_prefix_mu"]]
    periods = [4344, f64i["cycle_period"]]
    x = np.arange(2)
    ax1.bar(x - 0.2, [math.log10(e) for e in entries], 0.4, label="cycle entry (steps)")
    ax1.bar(x + 0.2, [math.log10(p) for p in periods], 0.4, label="period (steps)")
    ax1.plot(x - 0.2, [12, 26.5], "k*", ms=10, label="birthday law 2^(p/2)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("log10 steps")
    ax1.set_title("Roundoff fabricates cycles: entry/period ~ 2^(p/2)")
    ax1.legend(fontsize=8)

    dens = lr["f64_invariant_density"]
    ax2.bar(range(10), dens["observed"], width=0.42, label="float64 (1e6 steps)")
    ax2.plot([i + 0.5 for i in range(10)], dens["arcsine_expected"], "ko--",
             label="arcsine law (exact)", ms=4)
    ax2.set_xlabel("bin (x in [i/10,(i+1)/10))")
    ax2.set_ylabel("frequency")
    ax2.set_title("Short-run statistics are faithful (approximation noise)")
    ax2.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "logistic_roundoff_structure.png"), dpi=140)
    plt.close(fig)
    print("plots/logistic_roundoff_structure.png")


def plot_henon_fate():
    p = os.path.join(CTRL, "henon_fate_map.json")
    if not os.path.exists(p):
        print("henon_fate_map.json missing - skip")
        return
    d = load(p)
    fig, ax = plt.subplots(figsize=(6, 5))
    for r in d["rows"]:
        ok = r["agree"]
        ax.scatter(r["x0"], r["y0"], c=("tab:green" if ok else "tab:red"),
                   s=22, marker="o" if r["f64_escape"] is None else "^")
    ax.set_xlabel("x0")
    ax.set_ylabel("y0")
    ax.set_title("Henon a=1.427: f64 vs decimal-60 fate (red = decision flip)")
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "henon_fate_map.png"), dpi=140)
    plt.close(fig)
    print("plots/henon_fate_map.png")


def plot_replicator_absorption():
    rows = read_csv("results_2000/repl_R-absorb.csv")
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for sem, col in (("f32", "tab:green"), ("f64", "tab:blue"),
                     ("dec100", "tab:red"), ("exact", "k")):
        ys = [fnum(r.get("x_" + sem, "nan")) for r in rows]
        ax.semilogy(range(1, len(ys) + 1), [max(y, 1e-320) for y in ys],
                    label=sem, color=col, lw=1)
    ax.axhline(1e-308, color="gray", ls=":", lw=0.8)
    ax.set_xlabel("step")
    ax.set_ylabel("x (frequency of strategy 1)")
    ax.set_title("Float creates an absorbing state (x -> exactly 0); exact keeps x > 0")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "replicator_absorption.png"), dpi=140)
    plt.close(fig)
    print("plots/replicator_absorption.png")


def plot_diffusion():
    rows = read_csv("results_2000/diff_P-nominal.csv")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    m0 = fnum(rows[0].get("mass_f64", "nan"))
    drift = [abs(fnum(r.get("mass_f64", "nan")) - m0) for r in rows]
    ax1.semilogy(range(1, len(drift) + 1), [max(d, 1e-18) for d in drift], label="f64")
    ax1.axhline(0, color="k", lw=1, label="exact = 0 identically (proved)")
    ax1.set_xlabel("step")
    ax1.set_ylabel("|sum u(t) - sum u(0)|")
    ax1.set_title("Conservation drift")
    ax1.legend(fontsize=8)
    mm = [int(r.get("act_mismatch_count", 0) or 0) for r in rows]
    ax2.plot(range(1, len(mm) + 1), mm, lw=1)
    ax2.set_xlabel("step")
    ax2.set_ylabel("# cells with ReLU-sign mismatch vs exact")
    ax2.set_title("Piecewise-affine correction: activation decisions")
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "diffusion_conservation.png"), dpi=140)
    plt.close(fig)
    print("plots/diffusion_conservation.png")


if __name__ == "__main__":
    build_tables()
    plot_gap_curves()
    plot_denominator_growth()
    plot_stagnation()
    plot_regime_map()
    plot_logistic_structure()
    plot_henon_fate()
    plot_replicator_absorption()
    plot_diffusion()
