"""
study4_elf_road_network.py
Full 3-Layer Road Network Optimizer (100% exact int, zero floats):
  1. Layer 1 (Subterranean Express Trunk): Synthesizes a shared backbone of
     1 = s0/s0, small rack {2,3,4,5,6,8,10,12,16,32}, and seed powers/products
     (s_i^k, s_i*s_j <= vlim).
  2. Layer 2 (Surface Highway): Connects sorted targets via exact affine/delta
     links (T_j = T_i + d or T_j = k*T_i +/- d) wherever d can be built cheaply
     from the Express Trunk + SOAK pool, using a strict marginal cost gate.
  3. Layer 3 (Policed Drones): Flow-monitored 2-hop bridges + Distributive
     Part-Recycling + Steiner Reverse-Delete.
  4. Traffic Control (48-Reg Contraction): Contracts into Kaggle's 48-register
     VM, polishes with exact_spill_retarget + LNS, and verifies 1,000/1,000.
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
from study4_elf_unrestricted_steiner import slurry_and_contract_R, verify_inf_dag
from study4_elf_steiner_contract_sweep import steiner_reverse_delete_dag, distributive_part_recycle
from study4_elf_transport_layers import drone_2hop_bridges


def build_express_and_highway_dag(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    prog: List[List],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Combines the SOAK SSA DAG with a clean-slate Subterranean Express Trunk
    (seed powers/products) and Surface Highway (target-to-target affine/delta
    links), pruning any unused trunk nodes so only net-winning highways survive.
    """
    expr, topo = soak_and_lift_ssa(seeds, targets, vlim, prog)
    cur_expr = dict(expr)
    cur_topo = list(topo)
    known = set(seeds) | set(cur_topo)
    seed_set = set(seeds)

    # Build express trunk candidates (not yet in cur_topo; inserted only if used!)
    trunk_expr: Dict[int, Tuple[str, int, int]] = {}
    trunk_order: List[int] = []
    trunk_set = set(seeds)

    def add_trunk(val: int, op: str, a: int, b: int):
        if val <= 0 or val > vlim or val in trunk_set:
            return
        if a not in trunk_set or b not in trunk_set:
            return
        trunk_expr[val] = (op, a, b)
        trunk_order.append(val)
        trunk_set.add(val)

    # 1 = s0 / s0 and small powers of 2
    s0 = seeds[0]
    add_trunk(1, "/", s0, s0)
    for k in (2, 3, 4, 5, 6, 8, 10, 12, 16, 32):
        if k % 2 == 0 and (k // 2) in trunk_set:
            add_trunk(k, "+", k // 2, k // 2)
        elif (k - 1) in trunk_set and 1 in trunk_set:
            add_trunk(k, "+", k - 1, 1)

    # Seed products & powers up to vlim
    for i, si in enumerate(seeds):
        cur = si
        for _p in range(2, 7):
            nxt = cur * si
            if nxt > vlim:
                break
            add_trunk(nxt, "*", cur, si)
            cur = nxt
        for sj in seeds[i + 1 :]:
            if si * sj <= vlim:
                add_trunk(si * sj, "*", si, sj)

    # Surface Highway: check if any target T_j = k * T_i + r (or - r) where
    # k in {1, 2, 3, 4} and |r| is in (known | trunk_set) OR 1-op from trunk_set!
    # Crucially: only rewrite T_j if T_j's current parents have out_deg == 1 (private driveway!)
    # AND the new link adds <= 1 new node (net win!).
    out_deg = defaultdict(int)
    for u in cur_topo:
        ex = cur_expr[u]
        if ex is not None:
            out_deg[ex[1]] += 1
            if ex[2] != ex[1]:
                out_deg[ex[2]] += 1

    # Ancestor check to guarantee acyclicity
    def depends_on(node: int, targ: int, ex_map, seen=None) -> bool:
        if node == targ:
            return True
        if seen is None:
            seen = set()
        if node in seen:
            return False
        seen.add(node)
        e = ex_map.get(node)
        if e is None:
            return False
        return depends_on(e[1], targ, ex_map, seen) or depends_on(e[2], targ, ex_map, seen)

    highway_hits = 0
    sorted_t = sorted(set(targets) - seed_set)
    idx_map = {u: idx for idx, u in enumerate(cur_topo)}

    for j in range(1, len(sorted_t)):
        tj = sorted_t[j]
        ej = cur_expr.get(tj)
        if ej is None:
            continue
        # Count how many private-driveway parents tj has
        priv_parents = (1 if (ej[1] not in seed_set and out_deg[ej[1]] == 1) else 0) + (
            1 if (ej[2] != ej[1] and ej[2] not in seed_set and out_deg[ej[2]] == 1) else 0
        )
        if priv_parents == 0:
            continue

        tj_idx = idx_map.get(tj, len(cur_topo))
        avail_earlier = set(seeds) | set(cur_topo[:tj_idx])
        best_link = None

        # Check highway from earlier targets ti
        for i in range(j):
            ti = sorted_t[i]
            if ti not in avail_earlier and ti not in seed_set:
                continue
            for k in (1, 2, 3):
                base = ti * k
                if base > vlim:
                    continue
                if k > 1 and base not in avail_earlier:
                    continue  # require k*ti already cheap or k=1
                rem = tj - base
                if rem == 0:
                    continue
                abs_r = abs(rem)
                op_r = "+" if rem > 0 else "-"
                if abs_r in avail_earlier:
                    best_link = (op_r, base, abs_r, [])
                    break
                # Or abs_r is 1 op from trunk_set (only if priv_parents >= 2 so net <= -1!)
                if priv_parents >= 2 and abs_r in trunk_set and not depends_on(abs_r, tj, trunk_expr):
                    best_link = (op_r, base, abs_r, [abs_r])
                    break
            if best_link is not None:
                break

        if best_link is not None:
            op_r, base, abs_r, extra_trunk = best_link
            # Materialize any needed trunk ancestors before tj
            ok_acyclic = True
            needed_t = []
            stack = list(extra_trunk)
            seen_t = set()
            while stack:
                x = stack.pop()
                if x in known or x in seen_t:
                    continue
                seen_t.add(x)
                if x in trunk_expr:
                    needed_t.append(x)
                    stack.append(trunk_expr[x][1])
                    stack.append(trunk_expr[x][2])
                else:
                    ok_acyclic = False
                    break
            if ok_acyclic and not depends_on(base, tj, cur_expr) and not depends_on(abs_r, tj, cur_expr):
                u_pos = cur_topo.index(tj)
                for x in reversed(needed_t):
                    if x not in known:
                        cur_expr[x] = trunk_expr[x]
                        cur_topo.insert(u_pos, x)
                        known.add(x)
                cur_expr[tj] = (op_r, base, abs_r)
                highway_hits += 1

    # Prune dead driveways
    needed: Set[int] = set()
    stack = [t for t in targets if t in cur_expr]
    while stack:
        x = stack.pop()
        if x in needed:
            continue
        needed.add(x)
        ex = cur_expr[x]
        if ex is not None:
            stack.append(ex[1])
            stack.append(ex[2])
    cur_topo = [x for x in cur_topo if x in needed]
    return cur_expr, cur_topo, highway_hits


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    tot_hwy = 0
    ssa_b = ssa_a = 0
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(order, 1):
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

        h_expr, h_topo, h_hits = build_express_and_highway_dag(seeds, targets, vlim, old_p)
        tot_hwy += h_hits
        d_expr, d_topo, _ = drone_2hop_bridges(seeds, targets, vlim, h_expr, h_topo)
        r_expr, r_topo, _ = distributive_part_recycle(seeds, targets, vlim, d_expr, d_topo)
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, r_expr, r_topo)
        # Keep strictly smaller inf-reg DAG
        if len(h_topo) < len(s_topo):
            s_expr, s_topo = h_expr, h_topo
        ssa_a += min(len(topo0), len(s_topo))

        if len(s_topo) < len(topo0) and verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
            best_p = old_p
            for mode in ("min_live", "target_first"):
                cand = slurry_and_contract_R(seeds, targets, vlim, s_expr, s_topo, num_regs=48, mode=mode)
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 20 and verify_full(seeds, cand, vlim, targets):
                    cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=30)
                    cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
                    if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                        best_p = cand
            if len(best_p) < len(old_p):
                delta = len(old_p) - len(best_p)
                cur_map[pid] = best_p
                improved += 1
                saved_48 += delta
                print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo0)}->{len(s_topo)} | hwy={h_hits}")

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

    print("\n=== FULL ROAD NETWORK SWEEP COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Highway links: {tot_hwy} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
