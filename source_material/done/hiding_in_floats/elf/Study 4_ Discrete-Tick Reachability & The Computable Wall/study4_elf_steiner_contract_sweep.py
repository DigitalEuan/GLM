"""
study4_elf_steiner_contract_sweep.py
Back-and-forth Two-Tier Exact Optimization across all 1,000 Elf puzzles:
  1. Lift 48-reg program -> Unrestricted (inf-reg) SSA Value-DAG.
  2. Apply Distributive Part-Recycling (a*b +/- a*c -> a*(b +/- c)) +
     Exact Steiner Reverse-Delete in inf-reg space (verified via verify_inf_dag).
  3. Contract back into Kaggle's strict 48-register VM (slurry_and_contract_R(48)
     + target_aware_prune + exact_spill_retarget + LNS), promoting ONLY on
     strict length reduction + exact verify_full == True.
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
from study4_elf_unrestricted_steiner import (
    slurry_and_contract_R,
    verify_inf_dag,
)


def distributive_part_recycle(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Exact algebraic part recycling in inf-reg SSA:
      If node u = p1 + p2 (or p1 - p2) where p1 = a*b and p2 = a*c (shared factor a),
      try replacing u with a * (b + c) or a * (b - c) when (b +/- c) is cheap or
      already in the pool, allowing p1/p2 to be pruned!
    """
    cur_expr = dict(expr)
    cur_topo = list(topo)
    idx_map = {u: i for i, u in enumerate(cur_topo)}
    known = set(seeds) | set(cur_topo)
    hits = 0

    for u in list(cur_topo):
        e = cur_expr.get(u)
        if e is None or e[0] not in ("+", "-"):
            continue
        op, x, y = e
        ex = cur_expr.get(x)
        ey = cur_expr.get(y)
        if ex is None or ey is None or ex[0] != "*" or ey[0] != "*":
            continue
        # Check for shared factor among (ex[1], ex[2]) and (ey[1], ey[2])
        sx = (ex[1], ex[2])
        sy = (ey[1], ey[2])
        shared = None
        other_x = other_y = None
        for fx in sx:
            if fx in sy:
                shared = fx
                other_x = sx[1] if sx[0] == fx else sx[0]
                other_y = sy[1] if sy[0] == fx else sy[0]
                break
        if shared is None:
            continue
        # u = shared * (other_x op other_y)
        inner = eval_op(op, other_x, other_y, vlim)
        if inner is None or inner <= 0:
            continue
        # Only rewrite if inner is already known OR (x and y are non-targets and single-use!)
        if inner in known and idx_map.get(inner, -1) < idx_map[u]:
            cur_expr[u] = ("*", shared, inner)
            hits += 1

    if hits > 0:
        needed: Set[int] = set()
        stack = [t for t in targets if t in cur_expr]
        while stack:
            z = stack.pop()
            if z in needed:
                continue
            needed.add(z)
            ez = cur_expr[z]
            if ez is not None:
                stack.append(ez[1])
                stack.append(ez[2])
        cur_topo = [z for z in cur_topo if z in needed]
    return cur_expr, cur_topo, hits


def steiner_reverse_delete_dag(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int]]:
    seed_set = set(seeds)
    target_set = set(targets)
    cur_expr = dict(expr)
    cur_topo = list(topo)

    for _pass in range(3):
        changed = False
        idx_map = {u: idx for idx, u in enumerate(cur_topo)}
        users: Dict[int, List[int]] = defaultdict(list)
        for u in cur_topo:
            e = cur_expr[u]
            if e is not None:
                users[e[1]].append(u)
                if e[2] != e[1]:
                    users[e[2]].append(u)

        for u in list(reversed(cur_topo)):
            if u in target_set or u in seed_set:
                continue
            u_users = users.get(u, [])
            if not u_users:
                continue
            rewires = {}
            ok_all = True
            for v in u_users:
                v_idx = idx_map[v]
                avail = set(seeds) | set(cur_topo[:v_idx])
                avail.discard(u)
                avail_list = list(avail)
                found = None
                for a in avail_list:
                    b = v - a
                    if b in avail:
                        found = ("+", a, b)
                        break
                    b = a - v
                    if b in avail:
                        found = ("-", a, b)
                        break
                    if a != 0 and v % a == 0:
                        b = v // a
                        if b in avail:
                            found = ("*", a, b)
                            break
                if found is None:
                    ok_all = False
                    break
                rewires[v] = found

            if ok_all:
                for v, new_e in rewires.items():
                    cur_expr[v] = new_e
                cur_topo = [x for x in cur_topo if x != u]
                del cur_expr[u]
                changed = True
                break
        if not changed:
            break

    needed: Set[int] = set()
    stack = [t for t in targets if t in cur_expr]
    while stack:
        x = stack.pop()
        if x in needed:
            continue
        needed.add(x)
        e = cur_expr[x]
        if e is not None:
            stack.append(e[1])
            stack.append(e[2])
    cur_topo = [x for x in cur_topo if x in needed]
    return cur_expr, cur_topo


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    ssa_before = ssa_after = 0
    improved = 0
    saved_48 = 0

    for idx, pid in enumerate(order, 1):
        if time.perf_counter() - t0 > 240.0:
            print(f"Time budget reached at {idx-1}/1000")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        old_p = cur_map[pid]

        expr, topo = soak_and_lift_ssa(seeds, targets, vlim, old_p)
        ssa_before += len(topo)
        d_expr, d_topo, _ = distributive_part_recycle(seeds, targets, vlim, expr, topo)
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, d_expr, d_topo)
        ssa_after += len(s_topo)

        if len(s_topo) < len(topo) and verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
            # Try contracting back into Kaggle's 48 registers!
            best_p = old_p
            for mode in ("min_live", "target_first"):
                cand = slurry_and_contract_R(seeds, targets, vlim, s_expr, s_topo, num_regs=48, mode=mode)
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 25 and verify_full(seeds, cand, vlim, targets):
                    cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=30)
                    cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
                    if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                        best_p = cand
            if len(best_p) < len(old_p):
                delta = len(old_p) - len(best_p)
                cur_map[pid] = best_p
                improved += 1
                saved_48 += delta
                if delta >= 2 or improved <= 15:
                    print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo)}->{len(s_topo)}")

    elapsed = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_map.values())
    ok_all = sum(1 for r in puz_rows if verify_full(json.loads(r["starting_values"]), cur_map[r["id"]], int(r["value_limit"]), json.loads(r["targets"])))
    assert ok_all == 1000, f"Verification failed: {ok_all}/1000"

    if saved_48 > 0:
        with open(sub_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "program"])
            for r in puz_rows:
                w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    print("\n=== STEINER + PART-RECYCLE CONTRACT SWEEP COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | inf-reg SSA: {ssa_before} -> {ssa_after} (delta={ssa_after - ssa_before:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
