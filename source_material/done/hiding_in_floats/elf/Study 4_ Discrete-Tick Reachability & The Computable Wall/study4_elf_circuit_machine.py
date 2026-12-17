"""
study4_elf_circuit_machine.py
Full Operational Electrical Circuit Optimizer (100% exact int, zero floats):
  1. Busbar (Shared Power-Rail Synthesizer): Finds shared difference/sum/factor
     hubs (T_j = T_i +/- d or T_j = k*T_i +/- r) and multi-target common deltas.
  2. Transformer (Step-Up / Step-Down): Materializes clean multiples/quotients
     only when >= 2 downstream nodes tap the transformed rail.
  3. Diode (One-Way Acyclic Gate + Reverse-Delete): Enforces strict forward
     DAG flow and prunes dead-end reverse leakage.
  4. Capacitor Bank & Inductor Regulator (48-Slot Bus Scheduler):
     - Immediate Discharge Clustering: prioritizes ops that discharge
       nearly-spent capacitors (rem_uses == 1) or highway hubs immediately.
     - Live-Inductance Eviction: when all 48 slots are full, scores each live
       capacitor by exact live-rebuild cost (1 op if both parents are live)
       multiplied by remaining uses, minimizing total spill ops.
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
from study4_elf_moisture_wallbreaker import soak_and_lift_ssa, compute_node_costs
from study4_elf_unrestricted_steiner import verify_inf_dag
from study4_elf_steiner_contract_sweep import steiner_reverse_delete_dag, distributive_part_recycle
from study4_elf_road_network import build_express_and_highway_dag


def capacitor_schedule_48(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo_vals: List[int],
    num_regs: int = 48,
    mode: str = "capacitor_cluster",
) -> Optional[List[List]]:
    """
    Exact 48-register Capacitor-Bank & Inductor scheduler.
    """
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

    reg_val: List[Optional[int]] = [None] * num_regs
    val_to_reg: Dict[int, int] = {}
    for i, s in enumerate(seeds):
        reg_val[i] = s
        val_to_reg[s] = i

    ready: Set[int] = {u for u, d in indeg.items() if d == 0}
    done: Set[int] = set(seed_set)
    prog: List[List] = []

    def free_dead_regs(protect=()):
        for r in range(num_regs):
            v = reg_val[r]
            if v is not None and v not in seed_set and v not in protect and rem_uses[v] <= 0:
                if v in val_to_reg:
                    del val_to_reg[v]
                reg_val[r] = None

    def live_rebuild_cost(v: int) -> int:
        e = expr.get(v)
        if e is None:
            return 999
        _, lx, rx = e
        c = 1
        if lx not in val_to_reg:
            c += min(cost.get(lx, 50), 20)
        if rx != lx and rx not in val_to_reg:
            c += min(cost.get(rx, 50), 20)
        return c

    def alloc_reg(protect: Set[int]) -> Optional[int]:
        free_dead_regs(protect)
        for r in range(num_regs):
            if reg_val[r] is None:
                return r
        best_r = None
        best_score = (10**18, 10**18)
        for r in range(num_regs):
            v = reg_val[r]
            if v is None or v in protect or v in seed_set:
                continue
            # Inductor eviction score: exact live rebuild cost * remaining uses
            lrc = live_rebuild_cost(v)
            sc = (lrc * max(1, rem_uses[v]), cost.get(v, 999))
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
        if len(prog) > 1200:
            return False
        reg_val[dst] = v
        val_to_reg[v] = dst
        return True

    topo_pos = {u: i for i, u in enumerate(topo_vals)}

    while ready:
        # Score ready nodes
        best_u = None
        best_sc = (10**18, 10**18, 10**18)
        for u in ready:
            e = expr[u]
            if e is None:
                best_u = u
                break
            _, lx, rx = e
            # How many live capacitors get discharged (rem_uses drops to 0) by firing u?
            discharged = 0
            if lx not in seed_set and lx in val_to_reg and rem_uses[lx] == 1:
                discharged += 1
            if rx != lx and rx not in seed_set and rx in val_to_reg and rem_uses[rx] == 1:
                discharged += 1
            # How many operands need inductor rematerialization?
            missing = (0 if lx in val_to_reg else 1) + (0 if (rx == lx or rx in val_to_reg) else 1)
            is_targ = 1 if u in target_set else 0

            if mode == "capacitor_cluster":
                # Prioritize: 0 missing operands, max discharged capacitors, targets/hubs
                sc = (missing, -discharged, -is_targ, topo_pos.get(u, 0))
            else:
                # Tight discharge-first: discharge dead capacitors immediately even if 1 rebuild
                net_regs = 1 - discharged + missing
                sc = (net_regs, missing, -is_targ, topo_pos.get(u, 0))
            if sc < best_sc:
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

        # Can best_u overwrite a just-discharged capacitor directly?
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
        if len(prog) > 1200:
            return None
        reg_val[dst] = best_u
        val_to_reg[best_u] = dst
        done.add(best_u)

        for dep in dependents[best_u]:
            indeg[dep] -= 1
            if indeg[dep] == 0 and dep not in done:
                ready.add(dep)

    return prog


def busbar_hub_synthesis(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Busbar (Shared Power-Rail Synthesizer):
    Finds common small deltas d = |T_b - T_a| that appear >= 2 times across
    targets, or where d is 1-op from known nodes, and rewires private-driveway
    targets to tap the shared Busbar.
    """
    cur_expr = dict(expr)
    cur_topo = list(topo)
    seed_set = set(seeds)

    out_deg = defaultdict(int)
    for u in cur_topo:
        e = cur_expr[u]
        if e is not None:
            out_deg[e[1]] += 1
            if e[2] != e[1]:
                out_deg[e[2]] += 1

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

    # Count shared deltas among private-driveway targets
    priv_targets = []
    for t in set(targets) - seed_set:
        e = cur_expr.get(t)
        if e is None:
            continue
        pp = (1 if (e[1] not in seed_set and out_deg[e[1]] == 1) else 0) + (
            1 if (e[2] != e[1] and e[2] not in seed_set and out_deg[e[2]] == 1) else 0
        )
        if pp >= 1:
            priv_targets.append(t)

    sorted_t = sorted(set(targets) - seed_set)
    idx_map = {u: i for i, u in enumerate(cur_topo)}
    bus_hits = 0

    for tj in priv_targets:
        ej = cur_expr.get(tj)
        if ej is None:
            continue
        pp = (1 if (ej[1] not in seed_set and out_deg[ej[1]] == 1) else 0) + (
            1 if (ej[2] != ej[1] and ej[2] not in seed_set and out_deg[ej[2]] == 1) else 0
        )
        if pp == 0:
            continue
        tj_idx = idx_map.get(tj, len(cur_topo))
        avail = set(seeds) | set(cur_topo[:tj_idx])

        # Try 1-op transformer: tj = ti + d or tj = ti - d where d is already in avail
        # OR tj = (ti * m) where m in avail
        found = None
        for ti in sorted_t:
            if ti >= tj or ti not in avail:
                continue
            d = tj - ti
            if d in avail and not depends_on(ti, tj, cur_expr) and not depends_on(d, tj, cur_expr):
                found = ("+", ti, d)
                break
        if found is None and pp >= 1:
            # Check division/multiplication rails
            for ti in sorted_t:
                if ti <= 1 or ti not in avail:
                    continue
                if tj % ti == 0:
                    q = tj // ti
                    if q in avail and not depends_on(ti, tj, cur_expr) and not depends_on(q, tj, cur_expr):
                        found = ("*", ti, q)
                        break

        if found is not None:
            cur_expr[tj] = found
            bus_hits += 1

    if bus_hits == 0:
        return expr, topo, 0

    # Diode prune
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
    return cur_expr, cur_topo, bus_hits


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    tot_bus = 0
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

        # Build full circuit DAG: Express + Highway + Busbar + Recycle + Diode Reverse-Delete
        h_expr, h_topo, _ = build_express_and_highway_dag(seeds, targets, vlim, old_p)
        b_expr, b_topo, b_hits = busbar_hub_synthesis(seeds, targets, vlim, h_expr, h_topo)
        tot_bus += b_hits
        r_expr, r_topo, _ = distributive_part_recycle(seeds, targets, vlim, b_expr, b_topo)
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, r_expr, r_topo)
        if len(b_topo) < len(s_topo):
            s_expr, s_topo = b_expr, b_topo
        if len(topo0) < len(s_topo):
            s_expr, s_topo = expr0, topo0
        ssa_a += min(len(topo0), len(s_topo))

        # Run Capacitor Bank & Inductor Scheduler on BOTH the optimized DAG and original DAG
        best_p = old_p
        dag_candidates = [(s_expr, s_topo)]
        if s_topo != topo0:
            dag_candidates.append((expr0, topo0))

        for c_expr, c_topo in dag_candidates:
            if not verify_inf_dag(seeds, targets, vlim, c_expr, c_topo):
                continue
            for mode in ("capacitor_cluster", "discharge_first"):
                cand = capacitor_schedule_48(seeds, targets, vlim, c_expr, c_topo, num_regs=48, mode=mode)
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 16 and verify_full(seeds, cand, vlim, targets):
                    cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=30)
                    cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
                    if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                        best_p = cand

        if len(best_p) < len(old_p):
            delta = len(old_p) - len(best_p)
            cur_map[pid] = best_p
            improved += 1
            saved_48 += delta
            print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo0)}->{len(s_topo)}")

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

    print("\n=== ELECTRICAL CIRCUIT MACHINE COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Busbar hits: {tot_bus} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
