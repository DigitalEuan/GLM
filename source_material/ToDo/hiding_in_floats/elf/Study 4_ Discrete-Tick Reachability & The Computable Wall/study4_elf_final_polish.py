"""
study4_elf_final_polish.py
Final Polish & Full 1,000/1,000 Kaggle Format Audit on submission.csv:
  1. Targets puzzles that still have register-spill overhead (len(p) > len(topo0))
     and runs all 4 Signal Machine profiles + exact_spill_retarget + L1 algebraic
     rewrite + L3 LNS window resynth + target_aware_prune.
  2. Runs a fast L1 + L3 + exact_spill_retarget polish pass across remaining puzzles.
  3. Verifies strict Kaggle CSV format + 1,000/1,000 exact int execution.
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
from study4_elf_signal_machine_v2 import tick_signal_schedule_48

if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    # Prioritize puzzles with largest spill gap (len(p) - len(topo0)) then largest len(p)
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(order, 1):
        if time.perf_counter() - t0 > 140.0:
            print(f"Time budget reached at {idx-1}/1000")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        old_p = cur_map[pid]
        best_p = old_p

        # Direct polish on current program
        c1 = exact_spill_retarget(seeds, old_p, targets, max_overwrites=40)
        c1 = layer1_algebraic_rewrite_pass(seeds, c1, vlim, targets)
        c1 = layer3_lns_window_resynth(seeds, c1, vlim, targets)
        c1 = target_aware_prune(seeds, c1, targets)
        if len(c1) < len(best_p) and verify_full(seeds, c1, vlim, targets):
            best_p = c1

        # If spill gap remains, re-run 4-profile Signal Machine on lifted SSA
        expr0, topo0 = soak_and_lift_ssa(seeds, targets, vlim, best_p)
        if len(best_p) > len(topo0) and verify_inf_dag(seeds, targets, vlim, expr0, topo0):
            for prof in ("zero_load_pipeline", "target_drain", "adaptive_phase", "high_inductance_shield"):
                cand = tick_signal_schedule_48(seeds, targets, vlim, expr0, topo0, num_regs=48, profile=prof)
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 8 and verify_full(seeds, cand, vlim, targets):
                    cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=40)
                    cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
                    cand = target_aware_prune(seeds, cand, targets)
                    if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                        best_p = cand

        if len(best_p) < len(old_p):
            delta = len(old_p) - len(best_p)
            cur_map[pid] = best_p
            improved += 1
            saved_48 += delta
            print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: {len(old_p)}->{len(best_p)} (-{delta})")

    elapsed = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_map.values())

    if saved_48 > 0:
        with open(sub_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "program"])
            for r in puz_rows:
                w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    # Independent strict Kaggle format & exactness audit
    sub_rows = list(csv.DictReader(open(sub_path)))
    assert len(sub_rows) == 1000, f"Expected 1000 rows, got {len(sub_rows)}"
    assert [r["id"] for r in sub_rows] == [r["id"] for r in puz_rows], "ID order mismatch"
    ok_all = 0
    for r, sr in zip(puz_rows, sub_rows):
        prog = json.loads(sr["program"])
        assert isinstance(prog, list)
        for ins in prog:
            assert len(ins) == 4 and ins[0] in ("+", "-", "*", "/")
            assert 0 <= ins[1] < 48 and 0 <= ins[2] < 48 and 0 <= ins[3] < 48
        assert verify_full(json.loads(r["starting_values"]), prog, int(r["value_limit"]), json.loads(r["targets"]))
        ok_all += 1

    print("\n=== FINAL POLISH & KAGGLE AUDIT COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Strict Format & Exact Execution Audit: {ok_all}/1000 PASS")
