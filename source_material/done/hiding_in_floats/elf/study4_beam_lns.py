"""
study4_beam_lns.py
Fast W = 4..8 Phi-Guided Beam LNS on the longest puzzles of submission_glm_185857.csv.
Re-synthesizes W-instruction cones [i, j) into < W ops while preserving:
  - T_win: targets first hit in [i, j)
  - R_out: exact (reg, val) pairs modified in [i, j) and live at j
  - All protected live-through registers at j

100% exact int arithmetic, 0 floats, verified against downloads/puzzles.csv.
"""
import csv
import json
import time
from typing import Dict, List, Optional, Set, Tuple

from study4_elf_puzzles_opt import (
    verify_full,
    target_aware_prune,
    exact_spill_retarget,
    _find_1step_in_regs,
)
from study4_glm_search_engine import phi_potential


def live_regs_at(prog: List[List], step: int) -> Set[int]:
    live: Set[int] = set()
    overwritten: Set[int] = set()
    for k in range(step, len(prog)):
        _, s1, s2, dst = prog[k]
        if s1 not in overwritten:
            live.add(s1)
        if s2 not in overwritten:
            live.add(s2)
        overwritten.add(dst)
    return live


def beam_resynth_window(
    r_in: List[int],
    t_win: Set[int],
    r_out: List[Tuple[int, int]],
    protected: Set[int],
    used_regs_in_win: List[int],
    max_ops: int,
    vlim: int,
    beam_w: int = 6,
) -> Optional[List[List]]:
    if max_ops <= 0:
        return None
    req_vals = set(t_win) | {v for _, v in r_out}
    if not req_vals:
        return []

    r_out_regs = {r for r, _ in r_out}
    scratch_pool = [r for r in range(48) if r not in protected and r not in r_out_regs]
    val_to_out_regs: Dict[int, List[int]] = {}
    for r, v in r_out:
        val_to_out_regs.setdefault(v, []).append(r)

    # Focus branching on registers actually referenced in the window + first few seeds
    focus_regs = []
    seen_f = set()
    for r in used_regs_in_win + [0, 1, 2, 3, 4, 5]:
        if 0 <= r < 48 and r not in seen_f and r_in[r] > 0:
            seen_f.add(r)
            focus_regs.append(r)
        if len(focus_regs) >= 10:
            break

    beam = [(tuple(r_in), (), frozenset())]

    for depth in range(1, max_ops + 1):
        next_cands: List[Tuple[int, Tuple[int, ...], Tuple[Tuple[str, int, int, int], ...], frozenset]] = []
        seen_states: Set[Tuple[int, ...]] = set()

        for regs_t, ops_t, cov_t in beam:
            regs = list(regs_t)
            rem_req = [v for v in req_vals if v not in cov_t]
            if not rem_req:
                if all(regs[r] == v for r, v in r_out):
                    return [list(x) for x in ops_t]
                continue

            rmap: Dict[int, int] = {}
            for idx, rv in enumerate(regs):
                if rv > 0 and rv not in rmap:
                    rmap[rv] = idx

            for target_v in rem_req:
                s1 = _find_1step_in_regs(target_v, regs)
                if s1 is not None:
                    op, a_i, b_i = s1
                    cand_dsts = [r for r in val_to_out_regs.get(target_v, []) if regs[r] != target_v]
                    if cand_dsts:
                        dst = cand_dsts[0]
                    elif scratch_pool:
                        dst = next((r for r in scratch_pool if regs[r] not in req_vals), scratch_pool[0])
                    else:
                        continue
                    nregs = regs[:]
                    nregs[dst] = target_v
                    ncov = cov_t | {target_v}
                    nops = ops_t + ((op, a_i, b_i, dst),)
                    if len(ncov) == len(req_vals) and all(nregs[r] == v for r, v in r_out):
                        return [list(x) for x in nops]
                    if depth < max_ops:
                        rem_after = [v for v in req_vals if v not in ncov]
                        sc = len(rem_after) * 20 + phi_potential(set(nregs), rem_after)
                        sig = tuple(sorted(nregs))
                        if sig not in seen_states:
                            seen_states.add(sig)
                            next_cands.append((sc, tuple(nregs), nops, ncov))

            if depth == max_ops:
                continue

            dst_tmp = next((r for r in scratch_pool if regs[r] not in req_vals), scratch_pool[0] if scratch_pool else None)
            if dst_tmp is None:
                continue

            tried_vals = set()
            for ii in range(len(focus_regs)):
                i_idx = focus_regs[ii]
                a = regs[i_idx]
                for jj in range(ii, len(focus_regs)):
                    j_idx = focus_regs[jj]
                    b = regs[j_idx]
                    cands = [("+", i_idx, j_idx, a + b), ("*", i_idx, j_idx, a * b)]
                    if a > b:
                        cands.append(("-", i_idx, j_idx, a - b))
                    elif b > a:
                        cands.append(("-", j_idx, i_idx, b - a))
                    if b != 0 and a % b == 0:
                        cands.append(("/", i_idx, j_idx, a // b))
                    elif a != 0 and b % a == 0:
                        cands.append(("/", j_idx, i_idx, b // a))
                    for op, x_i, y_i, nv in cands:
                        if 1 <= nv <= vlim and nv not in rmap and nv not in tried_vals:
                            tried_vals.add(nv)
                            nregs = regs[:]
                            nregs[dst_tmp] = nv
                            ncov = cov_t | ({nv} if nv in req_vals else set())
                            rem_after = [v for v in req_vals if v not in ncov]
                            unlock_bonus = 0
                            for rv in rem_after:
                                if (rv > nv and (rv - nv) in rmap) or (nv > rv and (nv - rv) in rmap) or (rv % nv == 0 and (rv // nv) in rmap) or (nv % rv == 0 and (nv // rv) in rmap):
                                    unlock_bonus += 15
                            sc = len(rem_after) * 20 + phi_potential(set(nregs), rem_after) - unlock_bonus
                            sig = tuple(sorted(nregs))
                            if sig not in seen_states:
                                seen_states.add(sig)
                                next_cands.append((sc, tuple(nregs), ops_t + ((op, x_i, y_i, dst_tmp),), ncov))

        if not next_cands:
            break
        next_cands.sort(key=lambda x: x[0])
        beam = [(regs_t, ops_t, cov_t) for _, regs_t, ops_t, cov_t in next_cands[:beam_w]]

    return None


def widen_lns_on_puzzle(seeds: List[int], prog: List[List], vlim: int, targets: List[int]) -> List[List]:
    prog = [inst[:] for inst in prog]
    tset = set(targets) - set(seeds)
    for w in range(4, 9):
        n = len(prog)
        reg = [0] * 48
        for idx, s in enumerate(seeds):
            reg[idx] = s
        reg_snaps = []
        vals = []
        first_hit_t: Set[int] = set()
        seen_t: Set[int] = set()
        for idx, (op, s1, s2, dst) in enumerate(prog):
            reg_snaps.append(reg[:])
            x, y = reg[s1], reg[s2]
            v = x + y if op == "+" else x - y if op == "-" else x * y if op == "*" else x // y
            reg[dst] = v
            vals.append(v)
            if v in tset and v not in seen_t:
                seen_t.add(v)
                first_hit_t.add(idx)
        reg_snaps.append(reg[:])

        i = 0
        while i <= len(prog) - w:
            j = i + w
            live_j = live_regs_at(prog, j)
            r_in = reg_snaps[i]
            r_out_state = reg_snaps[j]
            t_win = {vals[k] for k in range(i, j) if k in first_hit_t}
            protected = {r for r in live_j if r_out_state[r] == r_in[r]}
            r_out = [(r, r_out_state[r]) for r in sorted(live_j) if r_out_state[r] != r_in[r]]
            req_cnt = len(t_win | {v for _, v in r_out})
            if 1 <= req_cnt <= 2:
                used_regs = []
                for k in range(i, j):
                    used_regs.extend([prog[k][1], prog[k][2]])
                repl = beam_resynth_window(r_in, t_win, r_out, protected, used_regs, max_ops=w - 1, vlim=vlim, beam_w=6)
                if repl is not None and len(repl) < w:
                    trial = prog[:i] + repl + prog[j:]
                    if verify_full(seeds, trial, vlim, targets):
                        prog = target_aware_prune(seeds, trial, targets)
                        break  # move to next w after improvement
            i += 2
    return prog


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_rows = {r["id"]: r for r in csv.DictReader(open("downloads/puzzles.csv"))}
    cur_rows = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open("artifacts/file_generation/ttl=63d/output/submission_glm_185857.csv"))}

    ranked = sorted(cur_rows.keys(), key=lambda pid: len(cur_rows[pid]), reverse=True)
    top_k = ranked[:30]

    t0 = time.perf_counter()
    tot_before = sum(len(cur_rows[pid]) for pid in top_k)
    tot_after = 0
    imp = 0
    for pid in top_k:
        pr = puz_rows[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        p0 = cur_rows[pid]
        p1 = widen_lns_on_puzzle(seeds, p0, vlim, targets)
        p1 = exact_spill_retarget(seeds, p1, targets, max_overwrites=10)
        assert verify_full(seeds, p1, vlim, targets), f"Failed {pid}"
        cur_rows[pid] = p1
        tot_after += len(p1)
        if len(p1) < len(p0):
            imp += 1
            print(f"  {pid}: {len(p0)} -> {len(p1)} ({len(p1)-len(p0):+d})")

    dt = time.perf_counter() - t0
    new_total = sum(len(p) for p in cur_rows.values())
    out_path = f"artifacts/file_generation/ttl=63d/output/submission_glm_{new_total}.csv"
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "program"])
        w.writeheader()
        for pid in sorted(cur_rows.keys()):
            w.writerow({"id": pid, "program": json.dumps(cur_rows[pid], separators=(",", ":"))})

    print(f"W=4..8 Beam LNS on top 30 longest puzzles ({dt:.2f}s):")
    print(f"  Top-30: {tot_before:,} -> {tot_after:,} (saved {tot_before - tot_after:,} across {imp} puzzles)")
    print(f"  Full 1,000-puzzle score: 185,857 -> {new_total:,}")
    print(f"  Exported: {out_path}")

