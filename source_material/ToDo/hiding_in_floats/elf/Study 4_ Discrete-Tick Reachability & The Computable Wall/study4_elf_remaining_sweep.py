"""
study4_elf_remaining_sweep.py
Sweeps the remaining unswept duplicate-bearing puzzles from submission_glm_tree.csv (185,654),
prioritizing mid_dup (20..49), remaining high_dup (>=50), and low_dup (1..19).
Verifies 1,000/1,000 programs against downloads/puzzles.csv and writes a Kaggle-ready
submission.csv to artifacts/file_generation/ttl=63d/output/submission.csv.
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

    probe_indices = dup_indices[:max_indices]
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


def vine1_fast(seeds, targets, vlim, prog: List[List]) -> List[List]:
    cand = exact_spill_retarget(seeds, prog, targets, max_overwrites=60)
    if len(cand) < len(prog) and verify_full(seeds, cand, vlim, targets):
        return cand
    _, dup_idx = count_dups_and_indices(seeds, prog)
    n = len(prog)
    cand_sites = set()
    for d in dup_idx[:15]:
        for off in (-1, 0, 1):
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


def run_tree_fast(seeds: List[int], targets: List[int], vlim: int, init_prog: List[List], stats: Counter) -> Tuple[List[List], int]:
    best = [inst[:] for inst in init_prog]
    init_len = len(best)
    gen = 0
    while gen < 8:
        gen += 1

        # PATCH A
        cand_A = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, best, vlim, targets), vlim, targets)
        if len(cand_A) < len(best) and verify_full(seeds, cand_A, vlim, targets):
            stats["PATCH_A_ops"] += len(best) - len(cand_A)
            best = cand_A
            continue

        # PATCH B
        cand_B = exact_spill_retarget(seeds, best, targets, max_overwrites=14)
        if len(cand_B) < len(best) and verify_full(seeds, cand_B, vlim, targets):
            stats["PATCH_B_ops"] += len(best) - len(cand_B)
            best = cand_B
            continue

        # INTERNODE
        cand_IN = scan_cones(seeds, targets, vlim, best, max_indices=10, widths=(5, 7), beam_w=8)
        if len(cand_IN) < len(best) and verify_full(seeds, cand_IN, vlim, targets):
            stats["INTERNODE_ops"] += len(best) - len(cand_IN)
            best = cand_IN
            continue

        # VINE 1
        cand_V1 = vine1_fast(seeds, targets, vlim, best)
        if len(cand_V1) < len(best) and verify_full(seeds, cand_V1, vlim, targets):
            stats["VINE1_ops"] += len(best) - len(cand_V1)
            best = cand_V1
            continue

        # VINE 2
        cand_V2 = scan_cones(seeds, targets, vlim, best, max_indices=30, widths=(4, 5), beam_w=10)
        if len(cand_V2) < len(best) and verify_full(seeds, cand_V2, vlim, targets):
            stats["VINE2_ops"] += len(best) - len(cand_V2)
            best = cand_V2
            continue

        break

    return best, len(best) - init_len


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}

    base_csv = "artifacts/file_generation/ttl=63d/output/submission_glm_185797.csv"
    tree_csv = "artifacts/file_generation/ttl=63d/output/submission_glm_tree.csv"
    out_kaggle = "artifacts/file_generation/ttl=63d/output/submission.csv"

    base_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(base_csv))}
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(tree_csv))}

    # Partition remaining duplicate-bearing puzzles
    hi, mid, lo = [], [], []
    for pid, prog in cur_map.items():
        seeds = json.loads(puz_map[pid]["starting_values"])
        d, _ = count_dups_and_indices(seeds, prog)
        if d >= 50:
            hi.append((d, len(prog), pid))
        elif d >= 20:
            mid.append((d, len(prog), pid))
        elif d >= 1:
            lo.append((d, len(prog), pid))
    hi.sort(reverse=True); mid.sort(reverse=True); lo.sort(reverse=True)

    # Order: remaining mid_dup first (highest yield), then remaining hi_dup, then remaining lo_dup
    queue = [x[2] for x in mid[10:]] + [x[2] for x in hi[43:]] + [x[2] for x in lo[10:]]
    print(f"Remaining duplicate-bearing queue: {len(queue)} puzzles (start total={sum(len(p) for p in cur_map.values())})")

    t0 = time.perf_counter()
    stats = Counter()
    swept = 0
    improved = 0
    saved_this_run = 0
    for idx, pid in enumerate(queue, 1):
        if time.perf_counter() - t0 > 240.0:
            print(f"Time budget reached at {idx-1}/{len(queue)}")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        new_prog, delta = run_tree_fast(seeds, targets, vlim, cur_map[pid], stats)
        cur_map[pid] = new_prog
        swept += 1
        if delta < 0:
            improved += 1
            saved_this_run += -delta
            print(f"[{idx}/{len(queue)} | {time.perf_counter()-t0:.1f}s] {pid}: {delta:+d} (run saved={saved_this_run})")

    elapsed = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_map.values())
    base_total = sum(len(p) for p in base_map.values())

    # Full 1,000/1,000 exact verification
    ok_all = 0
    for r in puz_rows:
        pid = r["id"]
        if verify_full(json.loads(r["starting_values"]), cur_map[pid], int(r["value_limit"]), json.loads(r["targets"])):
            ok_all += 1
    assert ok_all == 1000, f"Verification failed: {ok_all}/1000"

    # Write both submission_glm_tree.csv and Kaggle-ready submission.csv
    for path in (tree_csv, out_kaggle):
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "program"])
            for r in puz_rows:
                w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    cum_improved = sum(1 for pid in base_map if len(cur_map[pid]) < len(base_map[pid]))
    print("\n=== REMAINING SWEEP COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Swept: {swept}/{len(queue)} | Improved this run: {improved} | Saved this run: {saved_this_run}")
    print(f"Global Total: {base_total} -> {new_total} (cumulative saved={base_total - new_total} across {cum_improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
    print("Op Breakdown this run:", dict(stats))
