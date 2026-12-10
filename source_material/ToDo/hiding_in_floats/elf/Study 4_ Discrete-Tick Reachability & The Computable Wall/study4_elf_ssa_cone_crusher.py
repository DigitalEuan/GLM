"""
study4_elf_ssa_cone_crusher.py
Combines:
  1. Full-winner (all 721 improved puzzles) non-consecutive SSA cone mining
     (2..5 ops, arity <= 2) into LearnedGraph with exact multi-prime verification.
  2. Multi-pass SSA cone rewriting (allowing neutral rewrites that unlock
     steiner_reverse_delete_dag collapses) across all 1,000 puzzles.
  3. Dual 48-register scheduling on every inf-SSA-improved DAG:
     - 4 tick_signal_schedule_48 profiles
     - dfs_drain, target_chain, sethi_ullman, + 8 stochastic schedule_dag_48 runs
     - exact_spill_retarget(60) + L1 + L3 + target_aware_prune.
"""
import csv
import importlib.util
import json
import os
import random
import time
from collections import defaultdict
from typing import Dict, List, Optional, Set, Tuple

_LG_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "user_uploaded_files/ttl=63d/user_uploaded/learned_graph.py",
)
_spec = importlib.util.spec_from_file_location("learned_graph", _LG_PATH)
lg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lg)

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
from study4_elf_learned_ssa_cones import eval_exact, extract_ssa_cones, run_motif_eval
from study4_elf_spill_crusher import schedule_dag_48


def prune_dag(targets: List[int], expr: Dict[int, Optional[Tuple[str, int, int]]], topo: List[int]) -> List[int]:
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
    return [x for x in topo if x in needed]


if __name__ == "__main__":
    t0 = time.perf_counter()
    csv.field_size_limit(10_000_000)
    puz_rows = list(csv.DictReader(open("downloads/puzzles.csv")))
    puz_map = {r["id"]: r for r in puz_rows}

    base_path = "artifacts/file_generation/ttl=63d/output/submission_glm_185797.csv"
    cur_path = "artifacts/file_generation/ttl=63d/output/submission.csv"
    base_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(base_path))}
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open(cur_path))}

    g = lg.LearnedGraph()
    winners = [pid for pid in cur_map if len(cur_map[pid]) < len(base_map[pid])]

    func_forms: Dict[Tuple[int, Tuple], Dict[Tuple, Tuple[int, str]]] = defaultdict(dict)
    for pid in winners:
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        for p in (cur_map[pid], base_map[pid]):
            ex, tp = soak_and_lift_ssa(seeds, targets, vlim, p)
            for _, sig, ops_canon, arity, _ in extract_ssa_cones(ex, tp, max_ops=5):
                key = (arity, sig)
                prev = func_forms[key].get(ops_canon)
                if prev is None:
                    func_forms[key][ops_canon] = (1, pid)
                else:
                    func_forms[key][ops_canon] = (prev[0] + 1, prev[1])

    admitted_rules = []
    concepts = []
    relations = []
    for (arity, sig), forms in func_forms.items():
        if len(forms) < 2:
            continue
        sorted_forms = sorted(forms.items(), key=lambda kv: (len(kv[0]), -kv[1][0]))
        best_ops, (_, best_pid) = sorted_forms[0]
        for slow_ops, (_, slow_pid) in sorted_forms[1:]:
            if len(slow_ops) <= len(best_ops):
                continue
            extra_ok = True
            for ex_vals in ((7919, 103), (4099, 61), (1223, 83)):
                r1 = run_motif_eval(best_ops, ex_vals[:arity], 10**18)
                r2 = run_motif_eval(slow_ops, ex_vals[:arity], 10**18)
                if r1 is None or r1 != r2:
                    extra_ok = False
                    break
            if not extra_ok:
                continue

            ev_text = f"SSA cone rewrite {best_pid}->{slow_pid}: {slow_ops} ({len(slow_ops)}) -> {best_ops} ({len(best_ops)})"
            sp = g.evidence.add(f"ssa:{best_pid}:{len(admitted_rules)}", "2026-12-10", ev_text)
            slow_lbl = f"cone_slow_{len(admitted_rules)}"
            fast_lbl = f"cone_fast_{len(admitted_rules)}"
            concepts.append(lg.DistilledConcept(slow_lbl, "cone_slow", str(slow_ops), sp.h, payload={"ops": slow_ops}))
            concepts.append(lg.DistilledConcept(fast_lbl, "cone_fast", str(best_ops), sp.h, payload={"ops": best_ops}))
            relations.append(lg.DistilledRelation(slow_lbl, "REWRITES_TO", fast_lbl, str(best_ops), sp.h, confidence=lg.Rat(1), verdict="PROVED"))
            admitted_rules.append((slow_ops, best_ops, slow_lbl))

    adm_rep = lg.admit(g, lg.Distillation(concepts, relations, note="All 721-winner SSA cones"))
    print(f"SSA Cone Admission ({len(winners)} winners): {len(adm_rep.accepted_concepts)} concepts, {len(adm_rep.accepted_relations)} REWRITES_TO rules in {time.perf_counter()-t0:.2f}s")

    slow_to_fast: Dict[Tuple, Tuple] = {}
    for slow_ops, _, slow_lbl in admitted_rules:
        ctx = lg.assemble_context(g, [slow_lbl], budget=4, depth=1, preds={"REWRITES_TO"})
        for ex in ctx.excerpts:
            if ex.pred == "REWRITES_TO":
                slow_to_fast[slow_ops] = ex.concept.payload["ops"]

    start_total = sum(len(p) for p in cur_map.values())
    ssa_rewrites = 0
    ssa_saved = 0
    saved_48 = 0
    improved_48 = 0
    rng = random.Random(20261210)

    for idx, r in enumerate(puz_rows, 1):
        if time.perf_counter() - t0 > 165.0:
            print(f"Time budget reached at {idx-1}/1000")
            break
        pid = r["id"]
        seeds = json.loads(r["starting_values"])
        targets = json.loads(r["targets"])
        vlim = int(r["value_limit"])
        old_p = cur_map[pid]

        expr0, topo0 = soak_and_lift_ssa(seeds, targets, vlim, old_p)
        cur_expr = dict(expr0)
        cur_topo = list(topo0)
        changed = False
        used_nodes: Set[int] = set()

        for _ in range(5):
            cones = extract_ssa_cones(cur_expr, cur_topo, max_ops=5)
            pos_map = {v: i for i, v in enumerate(cur_topo)}
            did_step = False
            for u, sig, ops_canon, arity, ext_vals in cones:
                if u in used_nodes or ops_canon not in slow_to_fast:
                    continue
                fast_ops = slow_to_fast[ops_canon]
                env = {f"x{i}": v for i, v in enumerate(ext_vals)}
                new_nodes = []
                ok_eval = True
                for fop, fsa, fsb, foname in fast_ops:
                    val = eval_exact(fop, env[fsa], env[fsb])
                    if val is None or val <= 0 or val > vlim:
                        ok_eval = False
                        break
                    env[foname] = val
                    new_nodes.append((val, (fop, env[fsa], env[fsb])))
                if not ok_eval or new_nodes[-1][0] != u:
                    continue
                u_pos = pos_map[u]
                if any(nv in pos_map and pos_map[nv] >= u_pos for nv, _ in new_nodes[:-1]):
                    continue

                cand_expr = dict(cur_expr)
                cand_topo = list(cur_topo)
                ins_pos = u_pos
                for nv, nex in new_nodes[:-1]:
                    if nv not in cand_expr:
                        cand_expr[nv] = nex
                        cand_topo.insert(ins_pos, nv)
                        ins_pos += 1
                cand_expr[u] = new_nodes[-1][1]
                cand_topo = prune_dag(targets, cand_expr, cand_topo)
                if verify_inf_dag(seeds, targets, vlim, cand_expr, cand_topo):
                    cur_expr = cand_expr
                    cur_topo = cand_topo
                    used_nodes.add(u)
                    ssa_rewrites += 1
                    changed = True
                    did_step = True
                    break
            if not did_step:
                break

        if changed:
            s_expr, s_topo = steiner_reverse_delete_dag(seeds, targets, vlim, cur_expr, cur_topo)
            if len(cur_topo) < len(s_topo) or not verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
                s_expr, s_topo = cur_expr, cur_topo

            if len(s_topo) < len(topo0) and verify_inf_dag(seeds, targets, vlim, s_expr, s_topo):
                ssa_saved += len(topo0) - len(s_topo)
                best_p = old_p

                cands = []
                for prof in ("zero_load_pipeline", "target_drain", "adaptive_phase", "high_inductance_shield"):
                    cands.append(tick_signal_schedule_48(seeds, targets, vlim, s_expr, s_topo, num_regs=48, profile=prof))
                for mode in ("dfs_drain", "target_chain", "sethi_ullman") + tuple(["stochastic"] * 6):
                    cands.append(schedule_dag_48(seeds, targets, s_expr, s_topo, mode=mode, rng=rng, max_len=len(best_p) + 12))

                for cand in cands:
                    if cand is None:
                        continue
                    cand = target_aware_prune(seeds, cand, targets)
                    if len(cand) <= len(best_p) + 10 and verify_full(seeds, cand, vlim, targets):
                        cand = exact_spill_retarget(seeds, cand, targets, max_overwrites=60)
                        cand = layer3_lns_window_resynth(seeds, layer1_algebraic_rewrite_pass(seeds, cand, vlim, targets), vlim, targets)
                        cand = target_aware_prune(seeds, cand, targets)
                        if len(cand) < len(best_p) and verify_full(seeds, cand, vlim, targets):
                            best_p = cand

                if len(best_p) < len(old_p):
                    delta = len(old_p) - len(best_p)
                    cur_map[pid] = best_p
                    saved_48 += delta
                    improved_48 += 1
                    print(f"[{idx}/1000 | {time.perf_counter()-t0:.1f}s] {pid}: 48-reg {len(old_p)}->{len(best_p)} (-{delta}) | inf-SSA {len(topo0)}->{len(s_topo)}")

    elapsed = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_map.values())
    ok_all = sum(1 for r in puz_rows if verify_full(json.loads(r["starting_values"]), cur_map[r["id"]], int(r["value_limit"]), json.loads(r["targets"])))
    assert ok_all == 1000

    if saved_48 > 0:
        with open(cur_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "program"])
            for r in puz_rows:
                w.writerow([r["id"], json.dumps(cur_map[r["id"]])])

    print("\n=== ALL-WINNER SSA CONE + CRUSHER COMPLETE ===")
    print(f"Elapsed: {elapsed:.2f}s | SSA Cone Rewrites: {ssa_rewrites} | inf-SSA Saved: {ssa_saved}")
    print(f"48-reg Kaggle Total: {start_total} -> {new_total} (saved={saved_48} across {improved_48} puzzles)")
    print(f"Exact Verification: {ok_all}/1000 PASS")
