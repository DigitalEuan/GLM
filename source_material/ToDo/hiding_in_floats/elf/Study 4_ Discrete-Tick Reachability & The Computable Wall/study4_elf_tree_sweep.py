"""
study4_elf_tree_sweep.py
Stratified Table Sweep of ElfBranchingTree v2 (Tip Harvesting + Tool-Relative Walls / Thinner Vines)
across all 4 regimes of the Elf puzzle table:
  1. High-Spill (dups >= 50)
  2. Mid-Spill (20 <= dups < 50)
  3. Low-Spill (1 <= dups < 20)
  4. Zero-Dup Plateau (dups == 0)

Tracks per-regime & per-node telemetry, verifies all 1,000 puzzles against downloads/puzzles.csv,
and updates artifacts/file_generation/ttl=63d/output/submission_glm_tree.csv.
"""
import csv
import json
import os
import time
from collections import Counter
from typing import Dict, List, Set, Tuple

from study4_elf_puzzles_opt import (
    verify_full,
    target_aware_prune,
    exact_spill_retarget,
)
from study4_glm_search_engine import (
    layer1_algebraic_rewrite_pass,
    layer3_lns_window_resynth,
)
from study4_beam_lns import live_regs_at, beam_resynth_window


def count_dups_and_indices(seeds: List[int], prog: List[List]) -> Tuple[int, List[int]]:
    reg = [0] * 48
    for i, s in enumerate(seeds):
        reg[i] = s
    seen = set(seeds)
    dup_indices = []
    for idx, (op, s1, s2, dst) in enumerate(prog):
        x, y = reg[s1], reg[s2]
        v = x + y if op == "+" else x - y if op == "-" else x * y if op == "*" else x // y
        if v in seen:
            dup_indices.append(idx)
        seen.add(v)
        reg[dst] = v
    return len(dup_indices), dup_indices


def scan_cones(seeds, targets, vlim, prog, max_indices: int, widths: Tuple[int, ...], beam_w: int) -> List[List]:
    prog = [inst[:] for inst in prog]
    tset = set(targets) - set(seeds)
    n = len(prog)
    reg = [0] * 48
    for idx, s in enumerate(seeds):
        reg[idx] = s
    reg_snaps = []
    vals = []
    first_hit_t: Set[int] = set()
    seen_t: Set[int] = set()
    seen_all = set(seeds)
    dup_indices = []
    for idx, (op, s1, s2, dst) in enumerate(prog):
        reg_snaps.append(reg[:])
        x, y = reg[s1], reg[s2]
        v = x + y if op == "+" else x - y if op == "-" else x * y if op == "*" else x // y
        if v in seen_all:
            dup_indices.append(idx)
        seen_all.add(v)
        reg[dst] = v
        vals.append(v)
        if v in tset and v not in seen_t:
            seen_t.add(v)
            first_hit_t.add(idx)
    reg_snaps.append(reg[:])

    if dup_indices:
        probe_indices = dup_indices[:max_indices]
    else:
        probe_indices = list(range(0, n, 2))[:max_indices]

    for d_idx in probe_indices:
        for w in widths:
            i = max(0, d_idx - 1)
            j = i + w
            if j > n:
                continue
            live_j = live_regs_at(prog, j)
            r_in = reg_snaps[i]
            r_out_state = reg_snaps[j]
            t_win = {vals[k] for k in range(i, j) if k in first_hit_t}
            protected = {r for r in live_j if r_out_state[r] == r_in[r]}
            r_out = [(r, r_out_state[r]) for r in sorted(live_j) if r_out_state[r] != r_in[r]]
            req_cnt = len(t_win | {v for _, v in r_out})
            if 1 <= req_cnt <= 4:
                used_regs = []
                for k in range(i, j):
                    used_regs.extend([prog[k][1], prog[k][2]])
                repl = beam_resynth_window(r_in, t_win, r_out, protected, used_regs, max_ops=w - 1, vlim=vlim, beam_w=beam_w)
                if repl is not None and len(repl) < w:
                    trial = prog[:i] + repl + prog[j:]
                    if verify_full(seeds, trial, vlim, targets):
                        return target_aware_prune(seeds, trial, targets)
    return prog


def vine1_long_spill_and_dup_swap(seeds, targets, vlim, prog: List[List]) -> List[List]:
    cand = exact_spill_retarget(seeds, prog, targets, max_overwrites=60)
    if len(cand) < len(prog) and verify_full(seeds, cand, vlim, targets):
        return cand
    _, dup_idx = count_dups_and_indices(seeds, prog)
    n = len(prog)
    cand_sites = set()
    for d in dup_idx[:25]:
        for off in (-2, -1, 0, 1):
            if 0 <= d + off < n - 1:
                cand_sites.add(d + off)
    for k in sorted(cand_sites):
        op1, a1, b1, d1 = prog[k]
        op2, a2, b2, d2 = prog[k + 1]
        if d1 != d2 and d1 not in (a2, b2) and d2 not in (a1, b1):
            swapped = prog[:k] + [prog[k + 1], prog[k]] + prog[k + 2 :]
            cand2 = exact_spill_retarget(seeds, swapped, targets, max_overwrites=30)
            if len(cand2) < len(prog) and verify_full(seeds, cand2, vlim, targets):
                return target_aware_prune(seeds, cand2, targets)
    return prog


def run_tree_for_puzzle(pid: str, regime: str, seeds: List[int], targets: List[int], vlim: int, init_prog: List[List], stats: Counter) -> Tuple[List[List], Dict]:
    best = [inst[:] for inst in init_prog]
    init_len = len(best)
    init_dups, _ = count_dups_and_indices(seeds, best)
    gen = 0
    wall_hits = 0
    wall_bypasses = 0
    reopened_coarse = 0
    harvested_by = Counter()
    saw_wall = False

    while gen < 12:
        gen += 1
        cur_dups, _ = count_dups_and_indices(seeds, best)

        # PATCH A: Algebraic Rewrite + LNS 3-for-2
        cand_A = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, best, vlim, targets), vlim, targets)
        if len(cand_A) < len(best) and verify_full(seeds, cand_A, vlim, targets):
            delta = len(best) - len(cand_A)
            best = cand_A
            stats["PATCH_A_wins"] += 1
            stats["PATCH_A_ops"] += delta
            harvested_by["PATCH_A"] += 1
            if saw_wall:
                reopened_coarse += 1
            continue

        # PATCH B: Spill Retarget K<=14
        cand_B = exact_spill_retarget(seeds, best, targets, max_overwrites=14)
        if len(cand_B) < len(best) and verify_full(seeds, cand_B, vlim, targets):
            delta = len(best) - len(cand_B)
            best = cand_B
            stats["PATCH_B_wins"] += 1
            stats["PATCH_B_ops"] += delta
            harvested_by["PATCH_B"] += 1
            if saw_wall:
                reopened_coarse += 1
            continue

        # INTERNODE: Reflect on A,B failure -> Top-12 Dup-Cone Beam (W=5,7)
        cand_IN = scan_cones(seeds, targets, vlim, best, max_indices=12, widths=(5, 7), beam_w=10)
        if len(cand_IN) < len(best) and verify_full(seeds, cand_IN, vlim, targets):
            delta = len(best) - len(cand_IN)
            best = cand_IN
            stats["INTERNODE_wins"] += 1
            stats["INTERNODE_ops"] += delta
            harvested_by["INTERNODE"] += 1
            if saw_wall:
                reopened_coarse += 1
            continue

        # Tool-Relative Wall reached
        wall_hits += 1
        saw_wall = True
        wall_type = "REGISTER_PRESSURE_CEILING_48" if cur_dups > 0 else "LOCAL_CONE_PLATEAU"
        stats[f"WALL_{wall_type}"] += 1

        # Thinner Vine 1: LongSpill K<=60 + Dup-Adjacent Swap
        cand_V1 = vine1_long_spill_and_dup_swap(seeds, targets, vlim, best)
        if len(cand_V1) < len(best) and verify_full(seeds, cand_V1, vlim, targets):
            delta = len(best) - len(cand_V1)
            best = cand_V1
            wall_bypasses += 1
            stats["VINE1_wins"] += 1
            stats["VINE1_ops"] += delta
            harvested_by["VINE1"] += 1
            continue

        # Thinner Vine 2: Deeper Cone Narrow (up to 45 cones, W=4,5, beam=12)
        cand_V2 = scan_cones(seeds, targets, vlim, best, max_indices=45, widths=(4, 5), beam_w=12)
        if len(cand_V2) < len(best) and verify_full(seeds, cand_V2, vlim, targets):
            delta = len(best) - len(cand_V2)
            best = cand_V2
            wall_bypasses += 1
            stats["VINE2_wins"] += 1
            stats["VINE2_ops"] += delta
            harvested_by["VINE2"] += 1
            continue

        # Terminal Wall for current toolset
        stats[f"TERMINAL_{wall_type}"] += 1
        break

    return best, {
        "pid": pid,
        "regime": regime,
        "init_len": init_len,
        "final_len": len(best),
        "delta": len(best) - init_len,
        "init_dups": init_dups,
        "generations": gen,
        "wall_hits": wall_hits,
        "wall_bypasses": wall_bypasses,
        "reopened_coarse": reopened_coarse,
        "harvested_by": dict(harvested_by),
    }


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    os.makedirs("artifacts/file_generation/ttl=63d/intermediate", exist_ok=True)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}

    base_csv = "artifacts/file_generation/ttl=63d/output/submission_glm_185797.csv"
    tree_csv = "artifacts/file_generation/ttl=63d/output/submission_glm_tree.csv"
    start_csv = tree_csv if os.path.exists(tree_csv) else base_csv

    base_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(base_csv))}
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(start_csv))}

    # Partition into 4 regimes
    hi, mid, lo, zero = [], [], [], []
    for pid, prog in cur_map.items():
        seeds = json.loads(puz_map[pid]["starting_values"])
        d, _ = count_dups_and_indices(seeds, prog)
        if d >= 50:
            hi.append((d, len(prog), pid))
        elif d >= 20:
            mid.append((d, len(prog), pid))
        elif d >= 1:
            lo.append((d, len(prog), pid))
        else:
            zero.append((len(prog), pid))
    hi.sort(reverse=True); mid.sort(reverse=True); lo.sort(reverse=True); zero.sort(reverse=True)

    # Stratified interleave: 15 from each regime (skipping first 33 of hi already swept, taking 33..48)
    hi_sample = [x[2] for x in hi[33:48]]
    mid_sample = [x[2] for x in mid[:15]]
    lo_sample = [x[2] for x in lo[:15]]
    zero_sample = [x[1] for x in zero[:15]]

    sweep_items = []
    for i in range(15):
        if i < len(hi_sample): sweep_items.append((hi_sample[i], "high_dup_>=50"))
        if i < len(mid_sample): sweep_items.append((mid_sample[i], "mid_dup_20_49"))
        if i < len(lo_sample): sweep_items.append((lo_sample[i], "low_dup_1_19"))
        if i < len(zero_sample): sweep_items.append((zero_sample[i], "zero_dup_0"))

    print(f"Stratified sweep: {len(sweep_items)} puzzles across 4 regimes...")

    t0 = time.perf_counter()
    stats = Counter()
    results = []
    for idx, (pid, regime) in enumerate(sweep_items, 1):
        if time.perf_counter() - t0 > 220.0:
            print(f"Time budget reached at puzzle {idx-1}/{len(sweep_items)}")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        new_prog, info = run_tree_for_puzzle(pid, regime, seeds, targets, vlim, cur_map[pid], stats)
        cur_map[pid] = new_prog
        results.append(info)
        if info["delta"] < 0 or idx % 12 == 0:
            print(f"[{idx}/{len(sweep_items)} | {time.perf_counter()-t0:.1f}s] {pid} ({regime}): {info['init_len']}->{info['final_len']} ({info['delta']:+d}) | bypasses={info['wall_bypasses']} reopened={info['reopened_coarse']}")

    elapsed = time.perf_counter() - t0
    total_ops = sum(len(p) for p in cur_map.values())
    base_ops = sum(len(p) for p in base_map.values())

    ok_all = 0
    for r in puz_rows:
        pid = r["id"]
        if verify_full(json.loads(r["starting_values"]), cur_map[pid], int(r["value_limit"]), json.loads(r["targets"])):
            ok_all += 1

    with open(tree_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "program"])
        for r in puz_rows:
            w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    by_regime = {}
    for reg_name in ["high_dup_>=50", "mid_dup_20_49", "low_dup_1_19", "zero_dup_0"]:
        sub = [r for r in results if r["regime"] == reg_name]
        by_regime[reg_name] = {
            "swept": len(sub),
            "improved": sum(1 for r in sub if r["delta"] < 0),
            "saved": -sum(r["delta"] for r in sub),
            "wall_hits": sum(r["wall_hits"] for r in sub),
            "wall_bypasses": sum(r["wall_bypasses"] for r in sub),
            "reopened_coarse": sum(r["reopened_coarse"] for r in sub),
        }

    # Also compute cumulative delta vs 185,797
    cum_changed = [(pid, len(base_map[pid]), len(cur_map[pid]), len(cur_map[pid]) - len(base_map[pid]))
                   for pid in base_map if len(cur_map[pid]) < len(base_map[pid])]
    cum_changed.sort(key=lambda x: x[3])

    summary = {
        "elapsed_s": round(elapsed, 2),
        "puzzles_swept_this_round": len(results),
        "puzzles_improved_this_round": sum(1 for r in results if r["delta"] < 0),
        "saved_this_round": -sum(r["delta"] for r in results),
        "base_global_total": base_ops,
        "new_global_total": total_ops,
        "cumulative_saved_vs_185797": base_ops - total_ops,
        "cumulative_puzzles_improved": len(cum_changed),
        "verified_1000": ok_all,
        "by_regime": by_regime,
        "stats": dict(stats),
        "top_cumulative_wins": cum_changed[:15],
    }
    with open("artifacts/file_generation/ttl=63d/intermediate/tree_sweep_stats.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\n=== STRATIFIED SWEEP SUMMARY ===")
    print(json.dumps(summary, indent=2))
