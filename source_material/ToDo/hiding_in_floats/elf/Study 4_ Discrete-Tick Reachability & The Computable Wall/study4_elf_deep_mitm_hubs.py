"""
study4_elf_deep_mitm_hubs.py
Deep 3-Op Meet-in-the-Middle (MITM) Hub Search + Signal Machine Contraction
on the top 150 largest puzzles (100% exact int, zero floats):
  1. Builds Forward 1-op (`F_1`) and 2-op (`F_2`) value frontiers from seeds
     and live nodes `V`.
  2. Builds Backward 1-op frontier `B_1(t)` from each unbuilt target `t`
     against `V_pool` (`+`, `-`, `*`, `/` exact integer inverses).
  3. Intersects `B_1(t)` with `F_1` and `F_2`:
       - Multi-target shared hubs (`u in B_1(t1) ∩ B_1(t2)`)
       - Deep 3-op single-target shortcuts (`u in B_1(t) ∩ F_2` where `graft_cost(t) >= 4`)
  4. Runs Steiner Reverse-Delete + 4-profile `tick_signal_schedule_48` +
     polish, updates submission.csv, and verifies 1,000/1,000.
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
from study4_elf_moisture_wallbreaker import soak_and_lift_ssa
from study4_elf_unrestricted_steiner import verify_inf_dag
from study4_elf_steiner_contract_sweep import steiner_reverse_delete_dag
from study4_elf_signal_machine_v2 import tick_signal_schedule_48


def deep_mitm_solve(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr0: Dict[int, Optional[Tuple[str, int, int]]],
    topo0: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    seed_set = set(seeds)
    target_set = set(targets) - seed_set
    if not target_set:
        return {s: None for s in seeds}, [], 0

    V: Set[int] = set(seeds)
    expr: Dict[int, Optional[Tuple[str, int, int]]] = {s: None for s in seeds}
    topo: List[int] = []
    rem_targets: Set[int] = set(target_set)
    mitm_hits = 0

    def add_node(val: int, op: str, a: int, b: int):
        if val in V:
            return
        V.add(val)
        expr[val] = (op, a, b)
        topo.append(val)
        if val in rem_targets:
            rem_targets.remove(val)

    s0 = seeds[0]
    if 1 not in V:
        add_node(1, "/", s0, s0)

    def find_1op(t: int, pool: Set[int]) -> Optional[Tuple[str, int, int]]:
        plist = sorted(pool)
        for a in plist:
            if a < t and (t - a) in pool:
                return ("+", a, t - a)
            if a > t and (a - t) in pool:
                return ("-", a, a - t)
            if a >= 2 and t % a == 0 and (t // a) in pool:
                return ("*", a, t // a)
            if a >= 1 and t * a <= vlim and (t * a) in pool:
                return ("/", t * a, a)
        return None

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

    while rem_targets:
        # 1. Drain 1-op reachable targets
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

        # 2. Build Forward F_1 and F_2 from V_pool
        v_sorted = sorted(V)
        v_small = [x for x in v_sorted if x <= 4096][:45]
        v_hubs = v_sorted[:35] + v_sorted[-25:] if len(v_sorted) > 60 else v_sorted
        v_pool = sorted(set(v_small) | set(v_hubs))

        F1: Dict[int, Tuple[str, int, int]] = {}
        for i, a in enumerate(v_pool):
            for b in v_pool[i:]:
                if a + b <= vlim and (a + b) not in V and (a + b) not in F1:
                    F1[a + b] = ("+", a, b)
                if a * b <= vlim and (a * b) not in V and (a * b) not in F1:
                    F1[a * b] = ("*", a, b)
                if b > a and (b - a) not in V and (b - a) not in F1:
                    F1[b - a] = ("-", b, a)
                if a >= 2 and b % a == 0 and (b // a) not in V and (b // a) not in F1:
                    F1[b // a] = ("/", b, a)

        # F2: expand first 120 F1 values (prioritizing small/medium) with v_small[:25]
        F2: Dict[int, Tuple[str, int, int]] = {}
        f1_keys = sorted(F1.keys())[:120]
        for h in f1_keys:
            for a in v_small[:25]:
                if h + a <= vlim and (h + a) not in V and (h + a) not in F1 and (h + a) not in F2:
                    F2[h + a] = ("+", h, a)
                if h > a and (h - a) not in V and (h - a) not in F1 and (h - a) not in F2:
                    F2[h - a] = ("-", h, a)
                if a > h and (a - h) not in V and (a - h) not in F1 and (a - h) not in F2:
                    F2[a - h] = ("-", a, h)
                if h * a <= vlim and (h * a) not in V and (h * a) not in F1 and (h * a) not in F2:
                    F2[h * a] = ("*", h, a)

        # 3. Backward 1-op frontier B_1(t) for targets with graft_cost >= 3
        shared_b1: Dict[int, List[Tuple[int, str, int, int]]] = defaultdict(list)
        deep_3op = None

        for t in sorted(rem_targets):
            gc = graft_cost(t)
            if gc <= 2:
                continue
            for a in v_pool:
                # t = u + a  => u = t - a
                if t > a:
                    u = t - a
                    if u in F1:
                        shared_b1[u].append((t, "+", u, a))
                    elif gc >= 4 and u in F2 and deep_3op is None:
                        deep_3op = (t, "+", u, a, u)
                # t = u - a  => u = t + a
                if t + a <= vlim:
                    u = t + a
                    if u in F1:
                        shared_b1[u].append((t, "-", u, a))
                    elif gc >= 4 and u in F2 and deep_3op is None:
                        deep_3op = (t, "-", u, a, u)
                # t = a - u  => u = a - t
                if a > t:
                    u = a - t
                    if u in F1:
                        shared_b1[u].append((t, "-", a, u))
                    elif gc >= 4 and u in F2 and deep_3op is None:
                        deep_3op = (t, "-", a, u, u)
                # t = u * a  => u = t // a
                if a >= 2 and t % a == 0:
                    u = t // a
                    if u in F1:
                        shared_b1[u].append((t, "*", u, a))
                    elif gc >= 4 and u in F2 and deep_3op is None:
                        deep_3op = (t, "*", u, a, u)

        # Pick multi-target shared hub u in F1 first
        best_u = None
        best_cnt = 1
        best_list = []
        for u, tlist in shared_b1.items():
            uniq = {}
            for t, op_t, x1, x2 in tlist:
                uniq[t] = (op_t, x1, x2)
            if len(uniq) > best_cnt:
                best_cnt = len(uniq)
                best_u = u
                best_list = list(uniq.items())

        if best_u is not None:
            ex_u = F1[best_u]
            add_node(best_u, ex_u[0], ex_u[1], ex_u[2])
            for t, (op_t, x1, x2) in best_list:
                add_node(t, op_t, x1, x2)
            mitm_hits += 1
            continue

        # Next, single-target 2-op (gc >= 3)
        if shared_b1:
            u0, tlist0 = next(iter(shared_b1.items()))
            t0, op_t, x1, x2 = tlist0[0]
            ex_u = F1[u0]
            add_node(u0, ex_u[0], ex_u[1], ex_u[2])
            add_node(t0, op_t, x1, x2)
            mitm_hits += 1
            continue

        # Next, deep 3-op shortcut (gc >= 4)
        if deep_3op is not None:
            t0, op_t, x1, x2, u2 = deep_3op
            op2, h1, a2 = F2[u2]
            op1, p1, p2 = F1[h1]
            add_node(h1, op1, p1, p2)
            add_node(u2, op2, h1, a2)
            add_node(t0, op_t, x1, x2)
            mitm_hits += 1
            continue

        # 4. Minimal-cone graft from expr0
        best_t = min(rem_targets, key=lambda t: (graft_cost(t), t))
        do_graft(best_t)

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
    return expr, topo, mitm_hits


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)[:150]

    t0 = time.perf_counter()
    tot_mitm = 0
    ssa_b = ssa_a = 0
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(order, 1):
        if time.perf_counter() - t0 > 170.0:
            print(f"Time budget reached at {idx-1}/150")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        old_p = cur_map[pid]

        expr0, topo0 = soak_and_lift_ssa(seeds, targets, vlim, old_p)
        ssa_b += len(topo0)

        m_expr, m_topo, m_hits = deep_mitm_solve(seeds, targets, vlim, expr0, topo0)
        tot_mitm += m_hits
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, m_expr, m_topo)
        if len(m_topo) < len(s_topo):
            s_expr, s_topo = m_expr, m_topo
        ssa_a += min(len(topo0), len(s_topo))

        if len(s_topo) < len(topo0) and verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
            best_p = old_p
            for prof in ("zero_load_pipeline", "target_drain", "adaptive_phase", "high_inductance_shield"):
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
                print(f"[{idx}/150 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo0)}->{len(s_topo)} | mitm={m_hits}")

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

    print("\n=== DEEP 3-OP MITM HUB SEARCH COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | MITM hits: {tot_mitm} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
