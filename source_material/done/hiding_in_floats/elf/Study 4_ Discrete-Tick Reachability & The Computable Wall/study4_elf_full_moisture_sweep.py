"""
study4_elf_full_moisture_sweep.py
Sweeps SOAK -> EXPAND -> SLURRY -> DISSOLVE -> CONTRACT across all 1,000 puzzles
in artifacts/file_generation/ttl=63d/output/submission.csv (185,435),
polishes harvested tips with exact_spill_retarget + LNS, verifies 1,000/1,000
against downloads/puzzles.csv, and writes the updated submission.csv.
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
from study4_elf_moisture_wallbreaker import (
    eval_op,
    soak_and_lift_ssa,
    expand_with_soaked_bridges,
    compute_node_costs,
)


def slurry_and_contract_fast(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo_vals: List[int],
    mode: str = "min_live",
    max_ops_cap: int = 900,
) -> Optional[List[List]]:
    seed_set = set(seeds)
    target_set = set(targets) - seed_set

    rem_uses: Dict[int, int] = defaultdict(int)
    for u in topo_vals:
        e = expr[u]
        if e is not None:
            rem_uses[e[1]] += 1
            rem_uses[e[2]] += 1

    cost = compute_node_costs(seeds, expr, topo_vals)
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

    reg_val: List[Optional[int]] = [None] * 48
    val_to_reg: Dict[int, int] = {}
    for i, s in enumerate(seeds):
        reg_val[i] = s
        val_to_reg[s] = i

    ready: Set[int] = {u for u, d in indeg.items() if d == 0}
    done: Set[int] = set(seed_set)
    prog: List[List] = []

    def free_dead_regs(protect=()):
        for r in range(48):
            v = reg_val[r]
            if v is not None and v not in seed_set and v not in protect and rem_uses[v] <= 0:
                if v in val_to_reg:
                    del val_to_reg[v]
                reg_val[r] = None

    def alloc_reg(protect: Set[int]) -> Optional[int]:
        free_dead_regs(protect)
        for r in range(48):
            if reg_val[r] is None:
                return r
        best_r = None
        best_score = (10**18, 10**18)
        for r in range(48):
            v = reg_val[r]
            if v is None or v in protect or v in seed_set:
                continue
            sc = (cost.get(v, 999), rem_uses[v])
            if sc < best_score:
                best_score = sc
                best_r = r
        if best_r is None:
            return None
        evicted_v = reg_val[best_r]
        del val_to_reg[evicted_v]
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
        if len(prog) > max_ops_cap:
            return False
        reg_val[dst] = v
        val_to_reg[v] = dst
        return True

    while ready:
        free_dead_regs()
        best_u = None
        best_key = None
        for u in ready:
            e = expr[u]
            _, lx, rx = e
            in_reg_cnt = (1 if lx in val_to_reg else 0) + (1 if rx in val_to_reg else 0)
            freed = 0
            if lx not in seed_set and lx in val_to_reg and rem_uses[lx] == (2 if lx == rx else 1):
                freed += 1
            if rx != lx and rx not in seed_set and rx in val_to_reg and rem_uses[rx] == 1:
                freed += 1
            is_targ = 1 if u in target_set else 0
            if mode == "min_live":
                key = (-in_reg_cnt, -freed, -is_targ, cost.get(u, 0))
            elif mode == "target_first":
                key = (-is_targ, -in_reg_cnt, -freed, cost.get(u, 0))
            else:
                key = (-in_reg_cnt, -cost.get(u, 0), -freed, -is_targ)
            if best_key is None or key < best_key:
                best_key = key
                best_u = u

        u = best_u
        ready.remove(u)
        op, lx, rx = expr[u]
        if not ensure_in_reg(lx, {rx}):
            return None
        if not ensure_in_reg(rx, {lx}):
            return None
        r1 = val_to_reg[lx]
        r2 = val_to_reg[rx]

        rem_uses[lx] -= 1
        rem_uses[rx] -= 1
        dst = alloc_reg(set())
        if dst is None:
            return None
        prog.append([op, r1, r2, dst])
        if len(prog) > max_ops_cap:
            return None
        reg_val[dst] = u
        val_to_reg[u] = dst
        done.add(u)

        for dep in dependents[u]:
            indeg[dep] -= 1
            if indeg[dep] == 0 and dep not in done:
                ready.add(dep)

    return prog


def solve_puzzle_moisture(seeds: List[int], targets: List[int], vlim: int, prog: List[List]) -> List[List]:
    best = prog
    expr, topo_vals = soak_and_lift_ssa(seeds, targets, vlim, prog)
    exp_expr, exp_topo, _ = expand_with_soaked_bridges(seeds, targets, vlim, expr, topo_vals)

    candidates = []
    for cur_expr, cur_topo in [(expr, topo_vals), (exp_expr, exp_topo)]:
        for mode in ("min_live", "target_first", "sethi_ullman"):
            cand = slurry_and_contract_fast(seeds, targets, vlim, cur_expr, cur_topo, mode=mode, max_ops_cap=max(700, len(best) + 120))
            if cand is not None:
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best) + 35:
                    candidates.append(cand)

    # Polish only promising candidates (saves huge time!)
    candidates.sort(key=len)
    for cand in candidates[:3]:
        if not verify_full(seeds, cand, vlim, targets):
            continue
        cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=30)
        cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
        if len(cand) < len(best) and verify_full(seeds, cand, vlim, targets):
            best = cand
    return best


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    # Sort all 1,000 puzzles by length descending (highest upside first)
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    improved_cnt = 0
    saved_total = 0
    swept = 0

    for idx, pid in enumerate(order, 1):
        if time.perf_counter() - t0 > 320.0:
            print(f"Time budget reached at {idx-1}/1000")
            break
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        old_p = cur_map[pid]
        new_p = solve_puzzle_moisture(seeds, targets, vlim, old_p)
        swept += 1
        if len(new_p) < len(old_p):
            delta = len(old_p) - len(new_p)
            cur_map[pid] = new_p
            improved_cnt += 1
            saved_total += delta
            if delta >= 3 or improved_cnt <= 15 or improved_cnt % 15 == 0:
                print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: {len(old_p)}->{len(new_p)} (-{delta}) | total_saved={saved_total}")

    elapsed = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_map.values())

    # Full 1,000/1,000 exact verification
    ok_all = 0
    for r in puz_rows:
        pid = r["id"]
        if verify_full(json.loads(r["starting_values"]), cur_map[pid], int(r["value_limit"]), json.loads(r["targets"])):
            ok_all += 1
    assert ok_all == 1000, f"Verification failed: {ok_all}/1000"

    with open(sub_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "program"])
        for r in puz_rows:
            w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    print("\n=== FULL MOISTURE SWEEP COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Swept: {swept}/1000 | Improved: {improved_cnt}")
    print(f"Global Total: {start_total} -> {new_total} (saved={start_total - new_total})")
    print(f"Exact Verification: {ok_all}/1000 PASS")
