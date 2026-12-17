"""
study4_elf_unordered_value_graph.py
Clean-Slate Unordered Value-Graph Solver + Signal Machine Contraction
(100% exact int, zero floats):
  1. Starts from ONLY `seeds` (ignoring old program order) and builds an
     unordered value graph `V`:
       - 1-op direct hits: t = a op b (a, b in V)
       - 2-op meet-in-the-middle & multi-target shared hub scoring:
         finds intermediate values `h = a op b` that unlock >= 2 targets
         or reach a target in 2 ops (including exact quotient/remainder
         t = q*v + r and t = q*v - r).
       - Minimal cone graft fallback from `expr0` for any deep target,
         automatically reusing all values already in `V`.
  2. Runs Steiner Reverse-Delete on the unordered DAG.
  3. Contracts strictly smaller (or equal) DAGs into 48 registers using
     `tick_signal_schedule_48` + polish, and verifies 1,000/1,000.
"""
import csv
import json
import time
from collections import defaultdict
from typing import Dict, List, Optional, Set, Tuple

from study4_elf_puzzles_opt import (
    verify_full,
    target_aware_prune,
    exact_spill_retarget,
)
from study4_glm_search_engine import (
    layer1_algebraic_rewrite_pass,
    layer3_lns_window_resynth,
)
from study4_elf_moisture_wallbreaker import soak_and_lift_ssa, eval_op
from study4_elf_unrestricted_steiner import verify_inf_dag
from study4_elf_steiner_contract_sweep import steiner_reverse_delete_dag
from study4_elf_signal_machine_v2 import tick_signal_schedule_48


def unordered_value_graph_solve(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr0: Dict[int, Optional[Tuple[str, int, int]]],
    topo0: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Clean-slate unordered value-graph construction from seeds toward targets,
    with minimal-cone fallback from expr0 for deep targets.
    """
    seed_set = set(seeds)
    target_set = set(targets) - seed_set
    if not target_set:
        return {s: None for s in seeds}, [], 0

    V: Set[int] = set(seeds)
    expr: Dict[int, Optional[Tuple[str, int, int]]] = {s: None for s in seeds}
    topo: List[int] = []
    rem_targets: Set[int] = set(target_set)
    hub_hits = 0

    def add_node(val: int, op: str, a: int, b: int):
        if val in V:
            return
        V.add(val)
        expr[val] = (op, a, b)
        topo.append(val)
        if val in rem_targets:
            rem_targets.remove(val)

    # Seed 1 = s0 / s0 if helpful
    s0 = seeds[0]
    if 1 not in V:
        add_node(1, "/", s0, s0)

    def find_1op(t: int, pool: Set[int]) -> Optional[Tuple[str, int, int]]:
        # Check +, -, *, / against pool
        plist = sorted(pool)
        # Check small/fast ops first
        for a in plist:
            if a < t:
                b = t - a
                if b in pool:
                    return ("+", a, b)
            if a > t:
                b = a - t
                if b in pool:
                    return ("-", a, b)
            if a >= 2 and t % a == 0:
                b = t // a
                if b in pool:
                    return ("*", a, b)
            if a >= 1 and t * a <= vlim and (t * a) in pool:
                return ("/", t * a, a)
        return None

    # Compute cost of grafting t from expr0 given current V
    def graft_cost(t: int, seen_g: Optional[Set[int]] = None) -> int:
        if t in V:
            return 0
        if seen_g is None:
            seen_g = set()
        if t in seen_g:
            return 0
        seen_g.add(t)
        e = expr0.get(t)
        if e is None:
            return 999
        return 1 + graft_cost(e[1], seen_g) + graft_cost(e[2], seen_g)

    def do_graft(t: int):
        if t in V:
            if t in rem_targets:
                rem_targets.remove(t)
            return
        e = expr0.get(t)
        if e is None:
            return
        do_graft(e[1])
        do_graft(e[2])
        add_node(t, e[0], e[1], e[2])

    # Iterative unordered expansion
    while rem_targets:
        # 1. Drain all 1-op reachable targets
        progressed = True
        while progressed and rem_targets:
            progressed = False
            for t in sorted(rem_targets):
                hit = find_1op(t, V)
                if hit is not None:
                    add_node(t, hit[0], hit[1], hit[2])
                    progressed = True
        if not rem_targets:
            break

        # 2. Check 2-op meet-in-the-middle / shared hub across rem_targets
        # Build small 1-op frontier from V_small (<= 1000) + seeds + targets-so-far
        v_small = sorted(x for x in V if x <= 2048)[:60]
        v_hubs = sorted(V)[:80]
        best_2op = None
        best_score = (0, 0)  # (targets_unlocked, -cost_saved)

        # Check quotient/remainder and offset hubs against V
        cand_hubs: Dict[int, Tuple[Tuple[str, int, int], List[Tuple[int, str, int, int]]]] = {}
        for t in sorted(rem_targets):
            gc = graft_cost(t)
            if gc <= 2:
                continue
            # Try t = q * v + r or t = q * v - r for v in v_small (v >= 2)
            for v in v_small:
                if v < 2:
                    continue
                q = t // v
                r = t % v
                if r == 0 and q in V:
                    # already 1-op, handled above
                    continue
                if q in V and r in V:
                    qv = q * v
                    if qv <= vlim and qv not in V:
                        cand_hubs.setdefault(qv, (("*", q, v), []))[1].append((t, "+", qv, r))
                # Also check t = h + a or t = h - a where a in v_small and h is 1-op from V
            for a in v_small[:30]:
                for h, op_t in ((t - a, "+"), (t + a, "-")):
                    if 1 <= h <= vlim and h not in V:
                        h1 = find_1op(h, V)
                        if h1 is not None:
                            cand_hubs.setdefault(h, (h1, []))[1].append((t, op_t, h, a))

        # Pick hub that unlocks >= 2 targets, OR unlocks 1 target with gc >= 3
        best_h = None
        best_unlock = 0
        for h, (h_ex, t_list) in cand_hubs.items():
            # Deduplicate targets
            uniq_t = {}
            for t, op_t, x1, x2 in t_list:
                uniq_t[t] = (op_t, x1, x2)
            if len(uniq_t) >= 2 and len(uniq_t) > best_unlock:
                best_unlock = len(uniq_t)
                best_h = (h, h_ex, list(uniq_t.items()))
        if best_h is not None:
            h, h_ex, t_items = best_h
            add_node(h, h_ex[0], h_ex[1], h_ex[2])
            for t, (op_t, x1, x2) in t_items:
                add_node(t, op_t, x1, x2)
            hub_hits += 1
            continue

        # Check any single target with gc >= 3 that has a 2-op bridge
        bridged = False
        for h, (h_ex, t_list) in cand_hubs.items():
            t0, op_t, x1, x2 = t_list[0]
            if graft_cost(t0) >= 3:
                add_node(h, h_ex[0], h_ex[1], h_ex[2])
                add_node(t0, op_t, x1, x2)
                hub_hits += 1
                bridged = True
                break
        if bridged:
            continue

        # 3. Minimal-cone graft from expr0 for the cheapest remaining target
        best_t = min(rem_targets, key=lambda t: (graft_cost(t), t))
        do_graft(best_t)

    # Prune any unused nodes (e.g. if 1 = s0/s0 wasn't needed)
    needed: Set[int] = set()
    stack = [t for t in targets if t in expr]
    while stack:
        x = stack.pop()
        if x in needed:
            continue
        needed.add(x)
        ex = expr[x]
        if ex is not None:
            stack.append(ex[1])
            stack.append(ex[2])
    topo = [x for x in topo if x in needed]
    return expr, topo, hub_hits


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    tot_hubs = 0
    ssa_b = ssa_a = 0
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(order, 1):
        if time.perf_counter() - t0 > 160.0:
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

    print("\n=== UNORDERED VALUE-GRAPH + SIGNAL MACHINE COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Hub hits: {tot_hubs} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
