"""
study4_elf_unordered_remaining.py
Runs the Clean-Slate Unordered Value-Graph Solver + Signal Machine contraction
across the remaining 678 puzzles (indices 322..999 in descending program length),
polishes improvements, updates submission.csv, and verifies 1,000/1,000.
"""
import csv
import json
import time

from study4_elf_puzzles_opt import (
    verify_full,
    target_aware_prune,
    exact_spill_retarget,
)
from study4_glm_search_engine import (
    layer1_algebraic_rewrite_pass,
    layer3_lns_window_resynth,
)
from study4_elf_moisture_wallbreaker import soak_and_lift_ssa
from study4_elf_unrestricted_steiner import verify_inf_dag
from study4_elf_steiner_contract_sweep import steiner_reverse_delete_dag
from study4_elf_signal_machine_v2 import tick_signal_schedule_48
from study4_elf_unordered_value_graph import unordered_value_graph_solve

if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)
    rem_order = order[322:]

    t0 = time.perf_counter()
    tot_hubs = 0
    ssa_b = ssa_a = 0
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(rem_order, 323):
        if time.perf_counter() - t0 > 200.0:
            print(f"Time budget reached at {idx-1}/1000")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        old_p = cur_map[pid]

        expr0, topo0 = soak_and_lift_ssa(seeds, targets, vlim, old_p)
        ssa_b += len(topo0)

        u_expr, u_topo, u_hits = unordered_value_graph_solve(seeds, targets, vlim, expr0, topo0)
        tot_hubs += u_hits
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, u_expr, u_topo)
        if len(u_topo) < len(s_topo):
            s_expr, s_topo = u_expr, u_topo

        ssa_a += min(len(topo0), len(s_topo))

        if len(s_topo) < len(topo0) and verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
            best_p = old_p
            for prof in ("zero_load_pipeline", "target_drain", "adaptive_phase"):
                cand = tick_signal_schedule_48(seeds, targets, vlim, s_expr, s_topo, num_regs=48, profile=prof)
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 12 and verify_full(seeds, cand, vlim, targets):
                    cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=30)
                    cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
                    cand = target_aware_prune(seeds, cand, targets)
                    if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                        best_p = cand
            if len(best_p) < len(old_p):
                delta = len(old_p) - len(best_p)
                cur_map[pid] = best_p
                improved += 1
                saved_48 += delta
                print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo0)}->{len(s_topo)} | hubs={u_hits}")

    elapsed = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_map.values())
    ok_all = sum(1 for r in puz_rows if verify_full(json.loads(r["starting_values"]), cur_map[r["id"]], int(r["value_limit"]), json.loads(r["targets"])))
    assert ok_all == 1000

    if saved_48 > 0:
        with open(sub_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "program"])
            for r in puz_rows:
                w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    print("\n=== REMAINING 678 UNORDERED VALUE-GRAPH COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Hub hits: {tot_hubs} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
