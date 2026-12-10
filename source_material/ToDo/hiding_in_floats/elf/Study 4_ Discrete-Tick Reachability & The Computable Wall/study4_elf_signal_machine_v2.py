"""
study4_elf_signal_machine_v2.py
Tick-by-Tick Signal Machine & Sub-Mix Console (100% exact int, zero floats):
  1. Sub-Mix Stem Synthesizer (Meet-in-the-Middle Hub Discovery):
     - Scans pairwise target differences d = T_b - T_a across all targets;
       if d appears >= 3 times and can be built in <= 2 ops from the
       express/small-rack pool, synthesizes d once onto the Sub-Mix Bus.
     - Also checks 2-op meet-in-the-middle rewrites for targets with >= 2
       private-driveway parents (priv_parents >= 2).
  2. Tick-by-Tick Clock-Synced Signal Machine (48-Slot Bus):
     Runs 4 distinct tick-level operating profiles at every step:
       - zero_load_pipeline (2-tick zero-net-register lookahead)
       - target_drain (finish nearly-ready target subtrees to release caps)
       - high_inductance_shield (protect >=4-op stems, evict cheap 1-op nodes)
       - adaptive_phase (fan-out below 36/48, strict drain above 36/48)
  3. Polishes every improved program with exact_spill_retarget + LNS +
     algebraic rewrite + target_aware_prune, and verifies 1,000/1,000.
"""
import csv
import json
import time
from collections import Counter, defaultdict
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
from study4_elf_analog_audio_circuit import analog_audio_stage_dag
from study4_elf_circuit_machine import busbar_hub_synthesis


def submix_stem_synthesizer(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Discovers shared Sub-Mix Stems (common pairwise target differences d = T_b - T_a)
    that can be built cheaply from the known/small-rack pool, and rewires
    private-driveway targets onto the shared stem.
    """
    cur_expr = dict(expr)
    cur_topo = list(topo)
    seed_set = set(seeds)
    known = set(seeds) | set(cur_topo)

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

    # Build 1-op candidate expressions from known small values (<= 256)
    small_known = sorted(x for x in known if 1 <= x <= 256)
    one_op_build: Dict[int, Tuple[str, int, int]] = {}
    for i, a in enumerate(small_known):
        for b in small_known[i:]:
            for op, val in (("+", a + b), ("*", a * b)):
                if 1 <= val <= vlim and val not in known and val not in one_op_build:
                    one_op_build[val] = (op, a, b)
            if b > a:
                val = b - a
                if val not in known and val not in one_op_build:
                    one_op_build[val] = ("-", b, a)

    sorted_t = sorted(set(targets) - seed_set)
    idx_map = {u: i for i, u in enumerate(cur_topo)}

    # Count pairwise differences d = tj - ti where tj has priv_parents >= 1
    diff_pairs: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
    for j in range(1, len(sorted_t)):
        tj = sorted_t[j]
        ej = cur_expr.get(tj)
        if ej is None:
            continue
        pp = (1 if (ej[1] not in seed_set and out_deg[ej[1]] == 1) else 0) + (
            1 if (ej[2] != ej[1] and ej[2] not in seed_set and out_deg[ej[2]] == 1) else 0
        )
        if pp == 0:
            continue
        tj_idx = idx_map.get(tj, len(cur_topo))
        for i in range(j):
            ti = sorted_t[i]
            if idx_map.get(ti, -1) < tj_idx or ti in seed_set:
                d = tj - ti
                if d in one_op_build:
                    diff_pairs[d].append((ti, tj))

    hits = 0
    # Materialize any stem d that serves >= 2 private-driveway targets!
    for d, pairs in sorted(diff_pairs.items(), key=lambda kv: -len(kv[1])):
        if len(pairs) < 2 or d in known:
            continue
        op_d, a_d, b_d = one_op_build[d]
        if a_d not in known or b_d not in known:
            continue
        # Find earliest safe insertion point after a_d and b_d
        pos_a = idx_map.get(a_d, -1)
        pos_b = idx_map.get(b_d, -1)
        ins_pos = max(pos_a, pos_b) + 1
        valid_pairs = []
        for ti, tj in pairs:
            pos_ti = idx_map.get(ti, -1)
            pos_tj = idx_map.get(tj, -1)
            if pos_ti < pos_tj and ins_pos <= pos_tj:
                if not depends_on(ti, tj, cur_expr) and not depends_on(a_d, tj, cur_expr) and not depends_on(b_d, tj, cur_expr):
                    valid_pairs.append((ti, tj))
        if len(valid_pairs) >= 2:
            cur_expr[d] = (op_d, a_d, b_d)
            cur_topo.insert(ins_pos, d)
            known.add(d)
            idx_map = {u: i for i, u in enumerate(cur_topo)}
            for ti, tj in valid_pairs:
                if not depends_on(ti, tj, cur_expr) and not depends_on(d, tj, cur_expr):
                    cur_expr[tj] = ("+", ti, d)
                    hits += 1

    if hits == 0:
        return expr, topo, 0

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
    return cur_expr, cur_topo, hits


def tick_signal_schedule_48(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo_vals: List[int],
    num_regs: int = 48,
    profile: str = "zero_load_pipeline",
) -> Optional[List[List]]:
    """
    Tick-by-tick Signal Machine 48-register scheduler with 4 physical operating profiles.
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
        best_score = (10**18, 10**18, 10**18)
        for r in range(num_regs):
            v = reg_val[r]
            if v is None or v in protect or v in seed_set:
                continue
            lrc = live_rebuild_cost(v)
            if profile == "high_inductance_shield":
                # Strongly shield nodes with lrc >= 3 or rem_uses >= 2
                shield = 1 if (lrc >= 3 or rem_uses[v] >= 2) else 0
                sc = (shield, lrc * max(1, rem_uses[v]), cost.get(v, 999))
            else:
                is_t = 1 if v in target_set else 0
                sc = (is_t, lrc * max(1, rem_uses[v]), cost.get(v, 999))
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
        live_cnt = sum(1 for v in reg_val if v is not None)
        best_u = None
        best_sc = (10**18, 10**18, 10**18, 10**18, 10**18)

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
            unlocks_targ = sum(1 for dep in dependents[u] if indeg[dep] == 1 and dep in target_set)
            # 2-tick zero-load pipeline: does u have only 1 use and unlock a node whose other parent is live?
            pipe_bonus = 0
            if u not in target_set and rem_uses[u] == 1:
                for dep in dependents[u]:
                    if indeg[dep] == 1:
                        pipe_bonus += 1

            net_delta = (1 if (u in target_set or rem_uses[u] > 0) else 0) - discharged + missing

            if profile == "zero_load_pipeline":
                sc = (missing, net_delta, -pipe_bonus, -unlocks_targ, topo_pos.get(u, 0))
            elif profile == "target_drain":
                sc = (missing, -is_targ, -unlocks_targ, net_delta, topo_pos.get(u, 0))
            elif profile == "adaptive_phase":
                if live_cnt >= 36:
                    sc = (missing, net_delta, -unlocks_targ, -is_targ, topo_pos.get(u, 0))
                else:
                    sc = (missing, -rem_uses[u], -discharged, -unlocks_targ, topo_pos.get(u, 0))
            else:  # high_inductance_shield
                sc = (missing, net_delta, -discharged, -is_targ, topo_pos.get(u, 0))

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


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}
    sub_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(sub_path))}

    start_total = sum(len(p) for p in cur_map.values())
    order = sorted(cur_map.keys(), key=lambda pid: len(cur_map[pid]), reverse=True)

    t0 = time.perf_counter()
    tot_submix = 0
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

        m_expr, m_topo, m_hits = submix_stem_synthesizer(seeds, targets, vlim, expr0, topo0)
        tot_submix += m_hits
        a_expr, a_topo, _ = analog_audio_stage_dag(seeds, targets, vlim, m_expr, m_topo)
        b_expr, b_topo, _ = busbar_hub_synthesis(seeds, targets, vlim, a_expr, a_topo)
        r_expr, r_topo, _ = distributive_part_recycle(seeds, targets, vlim, b_expr, b_topo)
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, r_expr, r_topo)
        if len(m_topo) < len(s_topo):
            s_expr, s_topo = m_expr, m_topo
        if len(topo0) < len(s_topo):
            s_expr, s_topo = expr0, topo0
        ssa_a += min(len(topo0), len(s_topo))

        best_p = old_p
        dag_candidates = [(s_expr, s_topo)]
        if s_topo != topo0:
            dag_candidates.append((expr0, topo0))

        for c_expr, c_topo in dag_candidates:
            if not verify_inf_dag(seeds, targets, vlim, c_expr, c_topo):
                continue
            for prof in ("zero_load_pipeline", "target_drain", "adaptive_phase", "high_inductance_shield"):
                cand = tick_signal_schedule_48(seeds, targets, vlim, c_expr, c_topo, num_regs=48, profile=prof)
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 12 and verify_full(seeds, cand, vlim, targets):
                    for _ in range(2):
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
            print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo0)}->{len(s_topo)} | submix={m_hits}")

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

    print("\n=== TICK SIGNAL MACHINE V2 COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Sub-Mix hits: {tot_submix} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
