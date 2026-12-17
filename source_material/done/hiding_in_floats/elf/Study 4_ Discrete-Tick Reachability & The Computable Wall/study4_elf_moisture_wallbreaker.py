"""
study4_elf_moisture_wallbreaker.py
Prototype of the Wall-Breaking Moisture Toolkit:
  SOAK -> EXPAND -> SLURRY -> DISSOLVE -> CONTRACT
on the Elf 48-register VM (exact int arithmetic, zero floats).

1. SOAK: Lift baseline program into an infinite-register deduplicated SSA Value-DAG
   and saturate a 1..2-op exact bridge table across all DAG nodes + seeds.
2. EXPAND: Temporarily lift the 48-register wall; replace expensive subtrees with
   cheaper cross-target 1-op or 2-op bridges found in the soaked pool.
3. SLURRY: Reorder/cluster the DAG using Sethi-Ullman / minimum-liveness +
   target-completion heuristics (dissolving the baseline's rigid target order).
4. DISSOLVE: Discard the baseline instruction sequence & register bindings.
5. CONTRACT: Compile the softened DAG back into <= 48 physical registers,
   rematerializing only the cheapest nodes if live count ever reaches 48,
   then run target_aware_prune + exact_spill_retarget + verify_full!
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


def eval_op(op: str, x: int, y: int, vlim: int) -> Optional[int]:
    if op == "+":
        v = x + y
    elif op == "-":
        v = x - y
    elif op == "*":
        v = x * y
    elif op == "/":
        if y == 0:
            return None
        v = x // y
    else:
        return None
    if abs(v) > vlim:
        return None
    return v


def soak_and_lift_ssa(seeds: List[int], targets: List[int], vlim: int, prog: List[List]):
    """
    SOAK: Lift linear program into an exact deduplicated SSA Value-DAG:
      val -> (op, left_val, right_val) or None for seeds.
    """
    reg = [0] * 48
    for i, s in enumerate(seeds):
        reg[i] = s
    expr: Dict[int, Optional[Tuple[str, int, int]]] = {s: None for s in seeds}
    topo_vals: List[int] = []
    seen_topo = set(seeds)

    for op, s1, s2, dst in prog:
        x, y = reg[s1], reg[s2]
        v = eval_op(op, x, y, vlim)
        assert v is not None
        if v not in expr:
            expr[v] = (op, x, y)
            topo_vals.append(v)
            seen_topo.add(v)
        reg[dst] = v

    # Prune SSA DAG to only ancestors of targets
    needed: Set[int] = set()
    stack = [t for t in targets if t in expr]
    while stack:
        u = stack.pop()
        if u in needed:
            continue
        needed.add(u)
        e = expr[u]
        if e is not None:
            _, lx, rx = e
            stack.append(lx)
            stack.append(rx)

    topo_vals = [v for v in topo_vals if v in needed]
    return expr, topo_vals


def expand_with_soaked_bridges(seeds: List[int], targets: List[int], vlim: int, expr: Dict[int, Optional[Tuple[str, int, int]]], topo_vals: List[int]):
    """
    EXPAND: In infinite-register space, check if any node u in topo_vals can be
    expressed in 1 op from earlier nodes (or small soaked constants) that have
    already been computed, shortening its critical dependency depth!
    """
    avail: List[int] = list(dict.fromkeys(seeds))
    avail_set: Set[int] = set(avail)
    new_expr = dict(expr)
    target_set = set(targets)

    # Build a fast pairwise lookup of 1-op combinations for small prefix / seeds
    # and check if any later node u equals a 1-op combination of two earlier nodes
    # that are already in avail_set (reducing dependency on deep dead subtrees).
    # To keep it fast O(N^2) on ~300 nodes: 300^2 = 90,000 checks (<0.05s)!
    pair_hits = 0
    for idx, u in enumerate(topo_vals):
        e = new_expr[u]
        if e is None:
            continue
        # Check if u can be formed directly from two nodes already in avail[:idx]
        # Prefer pairs where both operands are already heavily used (high out-degree) or seeds
        found = None
        # Only try replacing if u's current operands aren't both seeds
        _, lx, rx = e
        if lx in seeds and rx in seeds:
            avail.append(u)
            avail_set.add(u)
            continue

        # Fast hash check: for each a in avail_set, check what b would be needed for u = a op b
        for a in avail:
            # + : u = a + b => b = u - a
            b = u - a
            if b in avail_set:
                found = ("+", a, b)
                break
            # - : u = a - b => b = a - u ; or u = b - a => b = u + a
            b = a - u
            if b in avail_set:
                found = ("-", a, b)
                break
            # * : u = a * b => b = u // a if a != 0 and u % a == 0
            if a != 0 and u % a == 0:
                b = u // a
                if b in avail_set:
                    found = ("*", a, b)
                    break
        if found is not None and found != e:
            # Verify no cycle (both operands are in avail_set, strictly earlier!)
            new_expr[u] = found
            pair_hits += 1
        avail.append(u)
        avail_set.add(u)

    # Re-prune after EXPAND!
    needed: Set[int] = set()
    stack = [t for t in targets if t in new_expr]
    while stack:
        u = stack.pop()
        if u in needed:
            continue
        needed.add(u)
        e = new_expr[u]
        if e is not None:
            stack.append(e[1])
            stack.append(e[2])
    new_topo = [v for v in topo_vals if v in needed]
    return new_expr, new_topo, pair_hits


def compute_node_costs(seeds: List[int], expr: Dict[int, Optional[Tuple[str, int, int]]], topo_vals: List[int]) -> Dict[int, int]:
    cost = {s: 0 for s in seeds}
    for u in topo_vals:
        e = expr[u]
        if e is None:
            cost[u] = 0
        else:
            cost[u] = 1 + cost.get(e[1], 1) + cost.get(e[2], 1)
    return cost


def slurry_and_contract(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo_vals: List[int],
    mode: str = "min_live",
) -> Optional[List[List]]:
    """
    SLURRY + DISSOLVE + CONTRACT:
    Schedules the infinite-register SSA DAG into 48 physical registers.
    If all 48 registers are live and a new node needs a slot, it rematerializes
    only the cheapest non-seed value (evicting it and recomputing it later if still needed).
    """
    seed_regs = {s: i for i, s in enumerate(seeds)}
    seed_set = set(seeds)
    target_set = set(targets) - seed_set

    # Compute remaining uses of each value in the DAG
    rem_uses: Dict[int, int] = defaultdict(int)
    for u in topo_vals:
        e = expr[u]
        if e is not None:
            rem_uses[e[1]] += 1
            rem_uses[e[2]] += 1

    # Subtree size / cost for Sethi-Ullman ordering
    cost = compute_node_costs(seeds, expr, topo_vals)

    # Build children map (dependents)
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

    # Track register file: reg_val[r] = current value in register r (or None)
    reg_val: List[Optional[int]] = [None] * 48
    val_to_reg: Dict[int, int] = {}
    for i, s in enumerate(seeds):
        reg_val[i] = s
        val_to_reg[s] = i

    ready: Set[int] = {u for u, d in indeg.items() if d == 0}
    done: Set[int] = set(seed_set)
    prog: List[List] = []

    def is_dead(v: int) -> bool:
        if v in seed_set:
            return False
        return rem_uses[v] <= 0

    def free_dead_regs(protect=()):
        for r in range(48):
            v = reg_val[r]
            if v is not None and v not in seed_set and v not in protect and rem_uses[v] <= 0:
                if v in val_to_reg:
                    del val_to_reg[v]
                reg_val[r] = None

    def ensure_in_reg(v: int, protect: Set[int]) -> bool:
        """Ensure value v is in a register (recomputing it if it was evicted)."""
        if v in val_to_reg:
            return True
        e = expr.get(v)
        if e is None:
            return False
        op, lx, rx = e
        if not ensure_in_reg(lx, protect | {rx}):
            return False
        if not ensure_in_reg(rx, protect | {lx}):
            return False
        r1 = val_to_reg[lx]
        r2 = val_to_reg[rx]
        dst = alloc_reg(protect | {lx, rx})
        if dst is None:
            return False
        prog.append([op, r1, r2, dst])
        if len(prog) > 700:
            return False
        reg_val[dst] = v
        val_to_reg[v] = dst
        return True

    def alloc_reg(protect: Set[int]) -> Optional[int]:
        free_dead_regs(protect)
        for r in range(48):
            if reg_val[r] is None:
                return r

        # Otherwise evict the non-protected, non-seed value with lowest rematerialization cost
        # (and fewest remaining uses!)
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
            # Fallback: evict a seed with lowest rem_uses if desperate (not ideal)
            return None
        evicted_v = reg_val[best_r]
        del val_to_reg[evicted_v]
        reg_val[best_r] = None
        return best_r

    while ready:
        free_dead_regs()
        # Score ready nodes
        best_u = None
        best_key = None
        for u in ready:
            e = expr[u]
            _, lx, rx = e
            # How many operands are currently in registers?
            in_reg_cnt = (1 if lx in val_to_reg else 0) + (1 if rx in val_to_reg else 0)
            # How many operands die immediately after this op?
            freed = 0
            if lx not in seed_set and lx in val_to_reg and rem_uses[lx] == (2 if lx == rx else 1):
                freed += 1
            if rx != lx and rx not in seed_set and rx in val_to_reg and rem_uses[rx] == 1:
                freed += 1
            is_targ = 1 if u in target_set else 0
            if mode == "min_live":
                # Prefer: both operands in reg, frees regs, is target, small cost
                key = (-in_reg_cnt, -freed, -is_targ, cost.get(u, 0))
            elif mode == "target_first":
                key = (-is_targ, -in_reg_cnt, -freed, cost.get(u, 0))
            else:  # high_cost_first (Sethi-Ullman style)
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

        # Decrement uses BEFORE allocating dst so dead operand registers can be reused in-place!
        rem_uses[lx] -= 1
        rem_uses[rx] -= 1
        dst = alloc_reg(set())
        if dst is None:
            return None
        prog.append([op, r1, r2, dst])
        if len(prog) > 700:
            return None
        reg_val[dst] = u
        val_to_reg[u] = dst
        done.add(u)

        for dep in dependents[u]:
            indeg[dep] -= 1
            if indeg[dep] == 0 and dep not in done:
                ready.add(dep)

    return prog


def run_moisture_wallbreaker(pid: str, seeds: List[int], targets: List[int], vlim: int, prog: List[List]):
    expr, topo_vals = soak_and_lift_ssa(seeds, targets, vlim, prog)
    print(f"  [SOAK] {pid}: baseline={len(prog)} ops -> SSA unique={len(topo_vals)} ops (latent dups={len(prog)-len(topo_vals)})")

    exp_expr, exp_topo, pair_hits = expand_with_soaked_bridges(seeds, targets, vlim, expr, topo_vals)
    print(f"  [EXPAND] {pid}: soaked bridge hits={pair_hits}, pruned SSA={len(exp_topo)} ops")

    best = prog
    for name, cur_expr, cur_topo in [("baseline_ssa", expr, topo_vals), ("expanded_ssa", exp_expr, exp_topo)]:
        for mode in ("min_live", "target_first", "sethi_ullman"):
            cand = slurry_and_contract(seeds, targets, vlim, cur_expr, cur_topo, mode=mode)
            if cand is None:
                print(f"    [CONTRACT {name}/{mode}] FAILED (exceeded budget/regs)")
                continue
            if not verify_full(seeds, cand, vlim, targets):
                print(f"    [CONTRACT {name}/{mode}] FAILED exact verify_full")
                continue
            cand = target_aware_prune(seeds, cand, targets)
            cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=30)
            cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
            ok = verify_full(seeds, cand, vlim, targets)
            print(f"    [CONTRACT {name}/{mode}] len={len(cand)} (delta={len(cand)-len(prog):+d}) verify={ok}")
            if ok and len(cand) < len(best):
                best = cand
    return best


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz = {r["id"]: r for r in csv.DictReader(open("downloads/puzzles.csv"))}
    sub = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open("artifacts/file_generation/ttl=63d/output/submission.csv"))}

    t0 = time.perf_counter()
    tot_b = tot_a = 0
    for pid in ["scored_0279", "scored_0312", "scored_0610", "scored_0009"]:
        pr = puz[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        print(f"\n=== {pid} (baseline={len(sub[pid])}) ===")
        best = run_moisture_wallbreaker(pid, seeds, targets, vlim, sub[pid])
        tot_b += len(sub[pid])
        tot_a += len(best)
    print(f"\nMoisture Wall-Breaker Test ({time.perf_counter()-t0:.2f}s): {tot_b} -> {tot_a} (delta={tot_a-tot_b:+d})")
