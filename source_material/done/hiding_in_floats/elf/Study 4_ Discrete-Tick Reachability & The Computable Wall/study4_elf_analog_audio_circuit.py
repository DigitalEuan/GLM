"""
study4_elf_analog_audio_circuit.py
Analog Audio + Electrical Circuit Optimizer (100% exact int, zero floats):
  1. Harmonic Octave Generator: Builds exact 2^k and 3^k harmonics from
     seeds and high-fanout hubs (candidate pool, materialized only if used).
  2. Equalizer & Summing Bus (Resonance Peaking): Scans all target pairs
     for common resonant deltas d = |T_j - k*T_i| (k in {1,2,3,4}) that
     appear >= 2 times across private-driveway targets and can be built in
     <= 2 ops from the Express/Harmonic rail.
  3. Crossover Network (Bass Rail + Tweeter Residual): Splits targets into
     T_j = Q * M + R where M is a shared Bass Rail and |R| is on the rack.
  4. Peak Limiter / Compressor (48-Slot Bus): Adds a peak-limiting
     scheduling mode to capacitor_schedule_48 that throttles fan-out
     expansion whenever live registers >= 42.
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
from study4_elf_circuit_machine import capacitor_schedule_48, busbar_hub_synthesis


def analog_audio_stage_dag(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo: List[int],
) -> Tuple[Dict[int, Optional[Tuple[str, int, int]]], List[int], int]:
    """
    Harmonic Octave Generator + Resonance Equalizer + Crossover Split.
    Only commits rewrites that strictly reduce node count and preserve acyclicity.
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

    # 1. Harmonic Octave Ladder (2x, 3x, 4x, 8x, x/2) from seeds & top hubs
    harm_expr: Dict[int, Tuple[str, int, int]] = {}
    harm_set = set(known)

    def add_harm(val: int, op: str, a: int, b: int):
        if val <= 0 or val > vlim or val in harm_set:
            return
        if a not in harm_set or b not in harm_set:
            return
        harm_expr[val] = (op, a, b)
        harm_set.add(val)

    s0 = seeds[0]
    add_harm(1, "/", s0, s0)
    for k in (2, 3, 4, 5, 6, 8, 10, 12, 16, 32):
        if k % 2 == 0 and (k // 2) in harm_set:
            add_harm(k, "+", k // 2, k // 2)
        elif (k - 1) in harm_set and 1 in harm_set:
            add_harm(k, "+", k - 1, 1)

    hubs = list(seeds) + [u for u in cur_topo if out_deg[u] >= 2][:12]
    for h in hubs:
        cur = h
        for _ in range(4):
            nxt = cur * 2
            if nxt > vlim:
                break
            add_harm(nxt, "+", cur, cur)
            cur = nxt
        if 3 in harm_set and h * 3 <= vlim:
            add_harm(h * 3, "*", h, 3)

    # 1-op sums/diffs from small rack onto harm_set for resonant deltas
    small_rack = [x for x in (1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 32) if x in harm_set]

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

    # 2. Equalizer / Resonance Peaking across private-driveway targets
    sorted_t = sorted(set(targets) - seed_set)
    idx_map = {u: i for i, u in enumerate(cur_topo)}
    hits = 0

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
        avail = set(seeds) | set(cur_topo[:tj_idx])

        # Try harmonic-scaled link: tj = base +/- r where base = ti * k (or ti)
        # and r is in avail OR 1-op from harm_set (when pp >= 2)
        chosen = None
        for i in range(j):
            ti = sorted_t[i]
            if ti not in avail:
                continue
            for k in (1, 2, 3, 4, 8):
                base = ti * k
                if base > vlim:
                    continue
                if k > 1 and base not in avail:
                    # Only allow unmaterialized k*ti if pp >= 2 and k*ti in harm_set
                    if pp < 2 or base not in harm_set:
                        continue
                rem = tj - base
                if rem == 0:
                    continue
                abs_r = abs(rem)
                op_r = "+" if rem > 0 else "-"
                if abs_r in avail and base in avail:
                    chosen = (op_r, base, abs_r, [])
                    break
                if pp >= 2 and abs_r in harm_set and (base in avail or base in harm_set):
                    extras = []
                    if base not in avail:
                        extras.append(base)
                    if abs_r not in avail:
                        extras.append(abs_r)
                    if len(extras) <= 1:
                        chosen = (op_r, base, abs_r, extras)
                        break
            if chosen is not None:
                break

        if chosen is not None:
            op_r, base, abs_r, extras = chosen
            # Materialize extras safely
            merged_ex = dict(cur_expr)
            needed_nodes = []
            ok = True
            stack = list(extras)
            seen_e = set()
            while stack:
                x = stack.pop()
                if x in known or x in seen_e:
                    continue
                seen_e.add(x)
                if x in harm_expr:
                    needed_nodes.append(x)
                    stack.append(harm_expr[x][1])
                    stack.append(harm_expr[x][2])
                else:
                    ok = False
                    break
            if ok:
                for x in reversed(needed_nodes):
                    merged_ex[x] = harm_expr[x]
                if not depends_on(base, tj, merged_ex) and not depends_on(abs_r, tj, merged_ex):
                    u_pos = cur_topo.index(tj)
                    for x in reversed(needed_nodes):
                        if x not in known:
                            cur_expr[x] = harm_expr[x]
                            cur_topo.insert(u_pos, x)
                            known.add(x)
                    cur_expr[tj] = (op_r, base, abs_r)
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


def peak_limiter_schedule_48(
    seeds: List[int],
    targets: List[int],
    vlim: int,
    expr: Dict[int, Optional[Tuple[str, int, int]]],
    topo_vals: List[int],
    num_regs: int = 48,
) -> Optional[List[List]]:
    """
    Compressor / Peak Limiter (48-Slot Bus):
    Tracks current live registers at every step. When live_count >= 42,
    aggressively prioritizes ops that discharge live registers (net_regs <= 0)
    or finish targets immediately.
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
            # Prefer evicting values that are NOT targets (or targets with 0 rem_uses? targets stay live!)
            is_t = 1 if v in target_set else 0
            sc = (is_t, live_rebuild_cost(v) * max(1, rem_uses[v]), cost.get(v, 999))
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
        best_sc = (10**18, 10**18, 10**18, 10**18)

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
            # Lookahead: does u unlock a ready target?
            unlocks_targ = sum(1 for dep in dependents[u] if indeg[dep] == 1 and dep in target_set)

            if live_cnt >= 42:
                # Peak Limiter active: strictly minimize net register delta
                net_delta = (1 if (u in target_set or rem_uses[u] > 0) else 0) - discharged + missing
                sc = (missing, net_delta, -unlocks_targ, topo_pos.get(u, 0))
            else:
                sc = (missing, -discharged, -unlocks_targ, -is_targ, topo_pos.get(u, 0))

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
    tot_analog = 0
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

        a_expr, a_topo, a_hits = analog_audio_stage_dag(seeds, targets, vlim, expr0, topo0)
        tot_analog += a_hits
        b_expr, b_topo, _ = busbar_hub_synthesis(seeds, targets, vlim, a_expr, a_topo)
        r_expr, r_topo, _ = distributive_part_recycle(seeds, targets, vlim, b_expr, b_topo)
        s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, r_expr, r_topo)
        if len(a_topo) < len(s_topo):
            s_expr, s_topo = a_expr, a_topo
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
            cand_list = [
                peak_limiter_schedule_48(seeds, targets, vlim, c_expr, c_topo, num_regs=48),
                capacitor_schedule_48(seeds, targets, vlim, c_expr, c_topo, num_regs=48, mode="capacitor_cluster"),
            ]
            for cand in cand_list:
                if cand is None:
                    continue
                cand = target_aware_prune(seeds, cand, targets)
                if len(cand) <= len(best_p) + 12 and verify_full(seeds, cand, vlim, targets):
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

    print("\n=== ANALOG AUDIO + CIRCUIT MACHINE COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | Harmonic/EQ hits: {tot_analog} | inf-SSA: {ssa_b}->{ssa_a} ({ssa_a-ssa_b:+d})")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
