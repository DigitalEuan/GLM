"""
study4_elf_transport_layers.py
3-Layer Transport Network DAG Optimizer (100% exact int, zero floats):
  - Layer 1 (Subterranean Trains): Shared Express Trunk (powers/products/small rack).
  - Layer 2 (Surface Highway): Target-to-Target Affine/Delta Chaining (T_j = k*T_i +/- d).
  - Layer 3 (Drones Above): 2-Hop Air-Bridges (u = a*b +/- c) over existing stations
    that bypass private driveways, verified in inf-reg SSA then contracted to 48 regs
    with Flow Monitoring (live-register policing).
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


def drone_2hop_bridges(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Layer 3 (Drones): For each node u in topo whose subtree cost >= 3 ops,
    check if u can be reached in 2 ops from earlier stations:
      u = a * b + c  (or a * b - c), where a, b, c are already in prefix(u)
      and at least one of (a, b, c) is a small/hub node so we don't blow up!
    """
    cur_expr = dict(expr)
    cur_topo = list(topo)
    seed_set = set(seeds)

    # Compute subtree cost
    cost = {s: 0 for s in seeds}
    for u in cur_topo:
        e = cur_expr[u]
        if e is not None:
            cost[u] = 1 + cost.get(e[1], 1) + cost.get(e[2], 1)

    avail: List[int] = list(dict.fromkeys(seeds))
    avail_set: Set[int] = set(avail)
    drone_hits = 0

    out_deg = defaultdict(int)
    for x in cur_topo:
        ex = cur_expr[x]
        if ex is not None:
            out_deg[ex[1]] += 1
            if ex[2] != ex[1]:
                out_deg[ex[2]] += 1

    for u in list(cur_topo):
        e = cur_expr.get(u)
        if e is None:
            continue
        # Only try drone bypass if u's direct parents aren't already tiny (cost >= 3)
        c_u = 1 + cost.get(e[1], 1) + cost.get(e[2], 1)
        if c_u <= 3:
            avail.append(u)
            avail_set.add(u)
            continue

        # Small multipliers / hubs in avail
        small_avail = [x for x in avail if x <= 5000]
        big_avail = [x for x in avail if x > 5000]
        found_2hop = None

        # Check u = big * small +/- c (or small * small +/- c)
        # Prioritize pairs (a, b) where a*b is close to u so |u - a*b| is in avail_set!
        for a in avail[-80:]:  # recent stations + hubs
            for b in small_avail[:30]:
                prod = a * b
                if prod > vlim or prod <= 0:
                    continue
                rem = u - prod
                if rem > 0 and rem in avail_set:
                    found_2hop = ("+", prod, rem, ("*", a, b))
                    break
                elif rem < 0 and (-rem) in avail_set:
                    found_2hop = ("-", prod, -rem, ("*", a, b))
                    break
            if found_2hop is not None:
                break

        # Also check u = a + b + c? No, u = big + c is 1-op; check u = (a + b) * small
        if found_2hop is None:
            for b in small_avail[:25]:
                if b > 1 and u % b == 0:
                    q = u // b
                    # Is q = a1 + a2 or a1 - a2 in avail_set?
                    for a1 in avail[-80:]:
                        a2 = q - a1
                        if a2 in avail_set and q <= vlim:
                            found_2hop = ("*", q, b, ("+", a1, a2))
                            break
                        a2 = a1 - q
                        if a2 in avail_set and q > 0:
                            found_2hop = ("*", q, b, ("-", a1, a2))
                            break
                    if found_2hop is not None:
                        break

        if found_2hop is not None:
            op2, p_val, other_val, sub_e = found_2hop
            # Flow Monitor Toll Gate: only accept if p_val already exists (free!) OR
            # at least one old parent of u is single-use (will die and free >=1 op)!
            can_kill = (e[1] not in seed_set and out_deg[e[1]] == 1) or (e[2] not in seed_set and out_deg[e[2]] == 1)
            if (p_val in avail_set) or can_kill:
                if p_val not in avail_set:
                    cur_expr[p_val] = sub_e
                    u_pos = cur_topo.index(u)
                    cur_topo.insert(u_pos, p_val)
                    avail.append(p_val)
                    avail_set.add(p_val)
                cur_expr[u] = (op2, p_val, other_val)
                drone_hits += 1

        avail.append(u)
        avail_set.add(u)

    # Prune dead driveways bypassed by drones!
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
    return cur_expr, cur_topo, drone_hits


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    tot_drones = 0
    ssa_b = ssa_a = 0
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(order, 1):
        if time.perf_counter() - t0 > 180.0:
            print(f"Time budget reached at {idx-1}/1000")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        old_p = cur_map[pid]

        expr, topo = soak_and_lift_ssa(seeds, targets, vlim, old_p)
        ssa_b += len(topo)
        d_expr, d_topo, d_hits = drone_2hop_bridges(seeds, targets, vlim, expr, topo)
        tot_drones += d_hits
        r_expr, r_topo, _ = distributive_part_recycle(seeds, targets, vlim, d_expr, d_topo)
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, r_expr, r_topo)
        ssa_a += len(s_topo)

        if len(s_topo) < len(topo) and verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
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
                print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo)}->{len(s_topo)} | drones={d_hits}")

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

    print("\n=== 3-LAYER TRANSPORT NETWORK SWEEP COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Drone 2-hop hits: {tot_drones} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
