"""
study4_elf_spill_crusher.py
Targets the 250 puzzles with register-spill gap (len(prog) > len(inf_SSA),
totaling 6,635 spill ops; 5,168 in the top 100).
Uses:
  1. Subtree register-demand (Sethi-Ullman) estimation.
  2. Belady Furthest-Next-Use weighted by live_rebuild_cost for eviction.
  3. Multiple scheduling regimes:
     - dfs_subtree_drain (depth-first target/subtree completion)
     - sethi_ullman_min_live (minimum live-register pressure)
     - target_by_target_chain (pick easiest remaining target, drain its cone)
     - stochastic_perturbation (seeded noise on top of pressure heuristic)
  4. Polishes any improvement with exact_spill_retarget + L1 + L3 + prune,
     verifies 1,000/1,000, and updates submission.csv.
"""
import csv
import json
import random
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
from study4_elf_moisture_wallbreaker import soak_and_lift_ssa, compute_node_costs


def compute_subtree_demand(
    seeds: List[int],
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Dict[int, int]:
    """Sethi-Ullman style register demand estimate for each node."""
    seed_set = set(seeds)
    su: Dict[int, int] = {s: 0 for s in seed_set}
    for u in topo:
        e = expr[u]
        if e is None:
            su[u] = 0
            continue
        _, lx, rx = e
        dl = su.get(lx, 1)
        dr = su.get(rx, 1)
        if lx == rx:
            su[u] = max(1, dl)
        elif dl == dr:
            su[u] = dl + 1
        else:
            su[u] = max(dl, dr)
    return su


def compute_target_cones(
    seeds: List[int],
    targets: List[int],
    expr: Dict[int, Optional[Tuple[str, int, int]]],
) -> Dict[int, Set[int]]:
    seed_set = set(seeds)
    cones: Dict[int, Set[int]] = {}
    for t in targets:
        if t in seed_set or t not in expr:
            continue
        c: Set[int] = set()
        stk = [t]
        while stk:
            x = stk.pop()
            if x in c or x in seed_set:
                continue
            c.add(x)
            ex = expr.get(x)
            if ex is not None:
                stk.append(ex[1])
                stk.append(ex[2])
        cones[t] = c
    return cones


def schedule_dag_48(
    seeds: List[int],
    targets: List[int],
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo_vals: List[int],
    mode: str = "dfs_drain",
    rng: Optional[random.Random] = None,
    max_len: int = 1200,
) -> Optional[List[List]]:
    seed_set = set(seeds)
    target_set = set(targets) - seed_set
    num_regs = 48

    rem_uses: Dict[int, int] = defaultdict(int)
    for u in topo_vals:
        e = expr[u]
        if e is not None:
            rem_uses[e[1]] += 1
            rem_uses[e[2]] += 1

    cost = compute_node_costs(seeds, expr, topo_vals)
    su = compute_subtree_demand(seeds, expr, topo_vals)
    topo_pos = {u: i for i, u in enumerate(topo_vals)}

    dependents: Dict[int, List[int]] = defaultdict(list)
    indeg: Dict[int, int] = {}
    for u in topo_vals:
        e = expr[u]
        if e is None:
            indeg[u] = 0
        else:
            _, lx, rx = e
            d = 0
            if lx not in seed_set:
                dependents[lx].append(u)
                d += 1
            if rx not in seed_set and rx != lx:
                dependents[rx].append(u)
                d += 1
            indeg[u] = d

    # For target_chain mode: assign each node to the earliest/smallest target cone
    node_targ_rank: Dict[int, int] = {}
    if mode in ("target_chain", "dfs_drain"):
        cones = compute_target_cones(seeds, targets, expr)
        # Order targets smallest cone first
        ordered_t = sorted(cones.keys(), key=lambda t: (len(cones[t]), topo_pos.get(t, 0)))
        for rank, t in enumerate(ordered_t):
            for x in cones[t]:
                if x not in node_targ_rank:
                    node_targ_rank[x] = rank

    reg_val: List[Optional[int]] = [None] * num_regs
    val_to_reg: Dict[int, int] = {}
    for i, s in enumerate(seeds):
        reg_val[i] = s
        val_to_reg[s] = i

    ready: Set[int] = {u for u, d in indeg.items() if d == 0}
    done: Set[int] = set(seed_set)
    prog: List[List] = []

    def free_dead_regs(protect: Set[int]):
        for r in range(num_regs):
            v = reg_val[r]
            if v is not None and v not in seed_set and v not in protect and rem_uses[v] <= 0:
                del val_to_reg[v]
                reg_val[r] = None

    def live_rebuild_cost(v: int) -> int:
        e = expr.get(v)
        if e is None:
            return 999
        _, lx, rx = e
        c = 1
        if lx not in val_to_reg:
            c += min(cost.get(lx, 40), 25)
        if rx != lx and rx not in val_to_reg:
            c += min(cost.get(rx, 40), 25)
        return c

    def next_use_dist(v: int) -> int:
        best = 10**9
        for dep in dependents.get(v, ()):
            if dep not in done:
                p = topo_pos.get(dep, 10**9)
                if p < best:
                    best = p
        return best

    def alloc_reg(protect: Set[int]) -> Optional[int]:
        free_dead_regs(protect)
        for r in range(num_regs):
            if reg_val[r] is None:
                return r
        best_r = None
        best_score = None
        for r in range(num_regs):
            v = reg_val[r]
            if v is None or v in protect or v in seed_set:
                continue
            lrc = live_rebuild_cost(v)
            nu = next_use_dist(v)
            # Evict low rebuild cost, high distance to next use, low rem_uses
            sc = (lrc * max(1, rem_uses[v]), -nu, cost.get(v, 999))
            if best_score is None or sc < best_score:
                best_score = sc
                best_r = r
        if best_r is None:
            return None
        ev = reg_val[best_r]
        del val_to_reg[ev]
        reg_val[best_r] = None
        return best_r

    def ensure_in_reg(v: int, protect: Set[int], depth: int = 0) -> bool:
        if v in val_to_reg:
            return True
        if depth > 120:
            return False
        e = expr.get(v)
        if e is None:
            return False
        op, lx, rx = e
        # Process higher-demand child first (Sethi-Ullman order)
        if su.get(lx, 0) < su.get(rx, 0):
            if not ensure_in_reg(rx, protect | {lx}, depth + 1):
                return False
            if not ensure_in_reg(lx, protect | {rx}, depth + 1):
                return False
        else:
            if not ensure_in_reg(lx, protect | {rx}, depth + 1):
                return False
            if not ensure_in_reg(rx, protect | {lx}, depth + 1):
                return False
        r1 = val_to_reg[lx]
        r2 = val_to_reg[rx]
        dst = alloc_reg(protect | {lx, rx})
        if dst is None:
            return False
        prog.append([op, r1, r2, dst])
        if len(prog) > max_len:
            return False
        reg_val[dst] = v
        val_to_reg[v] = dst
        return True

    last_u: Optional[int] = None

    while ready:
        best_u = None
        best_sc = None
        for u in ready:
            e = expr[u]
            if e is None:
                best_u = u
                break
            _, lx, rx = e
            discharged = 0
            if lx not in seed_set and lx in val_to_reg and rem_uses[lx] == 1:
                discharged += 1
            if rx != lx and rx not in seed_set and rx in val_to_reg and rem_uses[rx] == 1:
                discharged += 1
            missing = (0 if lx in val_to_reg else 1) + (0 if (rx == lx or rx in val_to_reg) else 1)
            is_targ = 1 if u in target_set else 0
            net_delta = (1 if rem_uses[u] > 0 else 0) - discharged + missing
            chain_bonus = 1 if (last_u is not None and (lx == last_u or rx == last_u)) else 0
            trank = node_targ_rank.get(u, 999)

            if mode == "dfs_drain":
                sc = (missing, -chain_bonus, net_delta, trank, su.get(u, 0), topo_pos.get(u, 0))
            elif mode == "target_chain":
                sc = (missing, trank, net_delta, -chain_bonus, -is_targ, topo_pos.get(u, 0))
            elif mode == "sethi_ullman":
                sc = (missing, net_delta, -discharged, su.get(u, 0), -chain_bonus, topo_pos.get(u, 0))
            else:  # stochastic
                noise = rng.randint(0, 3) if rng else 0
                sc = (missing, net_delta + (noise // 2), -chain_bonus, trank + noise, topo_pos.get(u, 0))

            if best_sc is None or sc < best_sc:
                best_sc = sc
                best_u = u

        ready.remove(best_u)
        e = expr[best_u]
        if e is None:
            done.add(best_u)
            continue

        op, lx, rx = e
        if not ensure_in_reg(lx, {rx}):
            return None
        if not ensure_in_reg(rx, {lx}):
            return None

        r1 = val_to_reg[lx]
        r2 = val_to_reg[rx]
        rem_uses[lx] -= 1
        rem_uses[rx] -= 1

        dst = None
        for r_cand, v_cand in ((r1, lx), (r2, rx)):
            if v_cand not in seed_set and rem_uses[v_cand] <= 0:
                dst = r_cand
                break
        if dst is None:
            dst = alloc_reg({lx, rx})
        if dst is None:
            return None

        old_v = reg_val[dst]
        if old_v is not None and old_v in val_to_reg:
            del val_to_reg[old_v]
        prog.append([op, r1, r2, dst])
        if len(prog) > max_len:
            return None
        reg_val[dst] = best_u
        val_to_reg[best_u] = dst
        done.add(best_u)
        last_u = best_u

        for dep in dependents[best_u]:
            indeg[dep] -= 1
            if indeg[dep] == 0 and dep not in done:
                ready.add(dep)

    return prog


if __name__ == "__main__":
    t0 = time.perf_counter()
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    gap_list = []
    for r in puz_rows:
        pid = r["id"]
        p = cur_map[pid]
        seeds = json.loads(r["starting_values"])
        targets = json.loads(r["targets"])
        vlim = int(r["value_limit"])
        ex, tp = soak_and_lift_ssa(seeds, targets, vlim, p)
        gap = len(p) - len(tp)
        if gap > 0:
            gap_list.append((gap, pid, seeds, targets, vlim, ex, tp))

    gap_list.sort(reverse=True)
    print(f"Found {len(gap_list)} puzzles with spill gap > 0 (total gap = {sum(g[0] for g in gap_list)})")

    saved_48 = 0
    improved = 0
    rng = random.Random(20261210)

    for idx, (gap, pid, seeds, targets, vlim, ex, tp) in enumerate(gap_list, 1):
        if time.perf_counter() - t0 > 150.0:
            print(f"Time budget reached at {idx-1}/{len(gap_list)}")
            break
        old_p = cur_map[pid]
        best_p = old_p

        modes = ["dfs_drain", "target_chain", "sethi_ullman"] + ["stochastic"] * (12 if gap >= 40 else 4)
        for m in modes:
            cand = schedule_dag_48(seeds, targets, ex, tp, mode=m, rng=rng, max_len=len(best_p) + 10)
            if cand is None:
                continue
            cand = target_aware_prune(seeds, cand, targets)
            if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                best_p = cand

        if len(best_p) < len(old_p):
            c1 = exact_spill_retarget(seeds, best_p, targets, max_overwrites=60)
            c1 = layer1_algebraic_rewrite_pass(seeds, c1, vlim, targets)
            c1 = layer3_lns_window_resynth(seeds, c1, vlim, targets)
            c1 = target_aware_prune(seeds, c1, targets)
            if len(c1) < len(best_p) and verify_full(seeds, c1, vlim, targets):
                best_p = c1

        if len(best_p) < len(old_p):
            delta = len(old_p) - len(best_p)
            cur_map[pid] = best_p
            saved_48 += delta
            improved += 1
            print(f"[{idx}/{len(gap_list)} | {time.perf_counter()-t0:.1f}s] {pid} (gap={gap}): {len(old_p)}->{len(best_p)} (-{delta})")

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

    print("\n=== SPILL CRUSHER COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | 48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
