"""
study4_elf_branching_tree.py
Executable Failure -> Patch -> Test Branching Tree on the Elf Problem Set
(downloads/puzzles.csv + submission_glm_185797.csv).

All exact int arithmetic, zero floats.
Implements:
  - Tip Harvesting: every PASS is harvested as a new frontier tip and built upon.
  - Tool-Relative Walls: a WALL is only for the tool in play; hitting a wall
    spawns THINNER_VINE probes (finer/narrower operators) to wiggle through gaps.
"""
import csv
import json
import time
from dataclasses import dataclass, field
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
from study4_beam_lns import live_regs_at, beam_resynth_window


@dataclass
class TreeNode:
    node_id: str
    parent_id: Optional[str]
    kind: str  # ROOT, TEST, PATCH, INTERNODE, HARVEST_TIP, WALL, THINNER_VINE, TERMINAL_WALL
    label: str
    len_prog: int
    status: str = "OPEN"  # OPEN, PASS, FAIL, WALL, HARVESTED
    reason: str = ""
    children: List[str] = field(default_factory=list)


class ElfBranchingTree:
    def __init__(self, pid: str, seeds: List[int], targets: List[int], vlim: int, init_prog: List[List]):
        self.pid = pid
        self.seeds = seeds
        self.targets = targets
        self.vlim = vlim
        self.nodes: Dict[str, TreeNode] = {}
        self.best_prog = [inst[:] for inst in init_prog]
        self.counter = 0

    def add_node(self, parent_id: Optional[str], kind: str, label: str, prog: List[List], status: str = "OPEN", reason: str = "") -> str:
        self.counter += 1
        nid = f"N{self.counter}"
        node = TreeNode(nid, parent_id, kind, label, len(prog), status, reason)
        self.nodes[nid] = node
        if parent_id is not None:
            self.nodes[parent_id].children.append(nid)
        return nid

    def test_prog(self, parent_id: str, prog: List[List], ref_len: int, label: str) -> Tuple[str, bool]:
        ok = verify_full(self.seeds, prog, self.vlim, self.targets)
        if not ok:
            nid = self.add_node(parent_id, "TEST", label, prog, status="FAIL", reason="EXACT_VERIFICATION_FAILED")
            return nid, False
        if len(prog) < ref_len:
            self.best_prog = [inst[:] for inst in prog]
            nid = self.add_node(parent_id, "TEST", label, prog, status="PASS", reason=f"IMPROVED_{ref_len}_TO_{len(prog)}")
            return nid, True
        nid = self.add_node(parent_id, "TEST", label, prog, status="FAIL", reason="NO_LENGTH_REDUCTION")
        return nid, False

    def count_dups(self, prog: List[List]) -> int:
        reg = [0] * 48
        for i, s in enumerate(self.seeds):
            reg[i] = s
        seen = set(self.seeds)
        dups = 0
        for op, s1, s2, dst in prog:
            x, y = reg[s1], reg[s2]
            v = x + y if op == "+" else x - y if op == "-" else x * y if op == "*" else x // y
            if v in seen:
                dups += 1
            seen.add(v)
            reg[dst] = v
        return dups

    def _scan_dup_cones(self, prog: List[List], max_dups: Optional[int], widths: Tuple[int, ...], beam_w: int) -> List[List]:
        prog = [inst[:] for inst in prog]
        tset = set(self.targets) - set(self.seeds)
        n = len(prog)
        reg = [0] * 48
        for idx, s in enumerate(self.seeds):
            reg[idx] = s
        reg_snaps = []
        vals = []
        first_hit_t: Set[int] = set()
        seen_t: Set[int] = set()
        seen_all = set(self.seeds)
        dup_indices = []
        for idx, (op, s1, s2, dst) in enumerate(prog):
            reg_snaps.append(reg[:])
            x, y = reg[s1], reg[s2]
            v = x + y if op == "+" else x - y if op == "-" else x * y if op == "*" else x // y
            if v in seen_all:
                dup_indices.append(idx)
            seen_all.add(v)
            reg[dst] = v
            vals.append(v)
            if v in tset and v not in seen_t:
                seen_t.add(v)
                first_hit_t.add(idx)
        reg_snaps.append(reg[:])

        # If 0 dups (e.g. scored_0009), scan all indices; otherwise scan dup_indices
        probe_indices = dup_indices[:max_dups] if (dup_indices and max_dups is not None) else (dup_indices if dup_indices else list(range(0, n, 2)))
        for d_idx in probe_indices:
            for w in widths:
                i = max(0, d_idx - 1)
                j = i + w
                if j > n:
                    continue
                live_j = live_regs_at(prog, j)
                r_in = reg_snaps[i]
                r_out_state = reg_snaps[j]
                t_win = {vals[k] for k in range(i, j) if k in first_hit_t}
                protected = {r for r in live_j if r_out_state[r] == r_in[r]}
                r_out = [(r, r_out_state[r]) for r in sorted(live_j) if r_out_state[r] != r_in[r]]
                req_cnt = len(t_win | {v for _, v in r_out})
                if 1 <= req_cnt <= 4:
                    used_regs = []
                    for k in range(i, j):
                        used_regs.extend([prog[k][1], prog[k][2]])
                    repl = beam_resynth_window(r_in, t_win, r_out, protected, used_regs, max_ops=w - 1, vlim=self.vlim, beam_w=beam_w)
                    if repl is not None and len(repl) < w:
                        trial = prog[:i] + repl + prog[j:]
                        if verify_full(self.seeds, trial, self.vlim, self.targets):
                            return target_aware_prune(self.seeds, trial, self.targets)
        return prog

    def internode_targeted_dup_cone(self, prog: List[List]) -> List[List]:
        return self._scan_dup_cones(prog, max_dups=12, widths=(5, 7, 9), beam_w=10)

    def thinner_vine_long_spill_and_swap(self, prog: List[List]) -> List[List]:
        """Thinner Vine 1: long-range spill retarget (K<=60) + adjacent independent instruction swap
        to open register-liveness gaps missed by K<=14."""
        cand = exact_spill_retarget(self.seeds, prog, self.targets, max_overwrites=60)
        if len(cand) < len(prog) and verify_full(self.seeds, cand, self.vlim, self.targets):
            return cand

        # Try surgical 1-swap of adjacent independent instructions followed by spill retarget + prune
        n = len(prog)
        for k in range(n - 1):
            op1, a1, b1, d1 = prog[k]
            op2, a2, b2, d2 = prog[k + 1]
            # Independent iff neither reads the other's dst and dsts differ (or don't clobber)
            if d1 != d2 and d1 not in (a2, b2) and d2 not in (a1, b1):
                swapped = prog[:k] + [prog[k + 1], prog[k]] + prog[k + 2 :]
                cand2 = exact_spill_retarget(self.seeds, swapped, self.targets, max_overwrites=30)
                if len(cand2) < len(prog) and verify_full(self.seeds, cand2, self.vlim, self.targets):
                    return target_aware_prune(self.seeds, cand2, self.targets)
        return prog

    def thinner_vine_all_cones_narrow(self, prog: List[List]) -> List[List]:
        """Thinner Vine 2: scan ALL duplicate cones (not just first 12) with narrow W=4,5,6 and beam=16."""
        return self._scan_dup_cones(prog, max_dups=None, widths=(4, 5, 6), beam_w=16)

    def run(self) -> Tuple[int, int]:
        init_len = len(self.best_prog)
        dups = self.count_dups(self.best_prog)
        cur_parent = self.add_node(
            None,
            "ROOT",
            f"{self.pid} (len={init_len}, dups={dups})",
            self.best_prog,
            status="FAIL" if dups > 0 else "OPEN",
            reason=f"DUPLICATES_{dups}_DETECTED" if dups > 0 else "SEEK_SHORTER",
        )

        # Iterative tip-harvesting loop: whenever any branch passes, harvest tip & build on it!
        gen = 0
        while True:
            gen += 1
            cur_dups = self.count_dups(self.best_prog)

            # Branch 1: PATCH A — Algebraic E-Graph + LNS 3-for-2
            pA_id = self.add_node(cur_parent, "PATCH", f"Gen{gen} AlgebraicRewrite + LNS-3for2", self.best_prog)
            cand_A = layer3_lns_window_resynth(self.seeds, layer1_algebraic_rewrite_pass(self.seeds, self.best_prog, self.vlim, self.targets), self.vlim, self.targets)
            tA_id, okA = self.test_prog(pA_id, cand_A, len(self.best_prog), "Verify PATCH A")
            if okA:
                cur_parent = self.add_node(tA_id, "HARVEST_TIP", f"Harvested tip len={len(self.best_prog)}", self.best_prog, status="HARVESTED", reason="BUILD_ON_TIP")
                continue

            # Branch 2: PATCH B — Spill Retarget K <= 14
            pB_id = self.add_node(cur_parent, "PATCH", f"Gen{gen} SpillRetarget K<=14", self.best_prog)
            cand_B = exact_spill_retarget(self.seeds, self.best_prog, self.targets, max_overwrites=14)
            tB_id, okB = self.test_prog(pB_id, cand_B, len(self.best_prog), "Verify PATCH B")
            if okB:
                cur_parent = self.add_node(tB_id, "HARVEST_TIP", f"Harvested tip len={len(self.best_prog)}", self.best_prog, status="HARVESTED", reason="BUILD_ON_TIP")
                continue

            # Step back to cur_parent, reflect on both failures, and spawn INTERNODE
            in_id = self.add_node(
                cur_parent,
                "INTERNODE",
                f"Gen{gen} Reflect(A,B failed) -> Targeted Dup-Cone Beam (top12; W=5,7,9)",
                self.best_prog,
            )
            cand_IN = self.internode_targeted_dup_cone(self.best_prog)
            tIN_id, okIN = self.test_prog(in_id, cand_IN, len(self.best_prog), "Verify INTERNODE")
            if okIN:
                cur_parent = self.add_node(tIN_id, "HARVEST_TIP", f"Harvested tip len={len(self.best_prog)}", self.best_prog, status="HARVESTED", reason="BUILD_ON_TIP")
                continue

            # Tool-Relative Wall: wall is only for the coarse tools in play!
            base_wall = "REGISTER_PRESSURE_CEILING_48" if cur_dups > 0 else "LOCAL_CONE_PLATEAU"
            w_id = self.add_node(
                in_id,
                "WALL",
                f"{base_wall}[tool=Coarse_LNS+Spill_K14+Top12Cone]",
                self.best_prog,
                status="WALL",
                reason="Wall for coarse tools -> probe thinner vines",
            )

            # Thinner Vine 1: Long-Range Spill K<=60 + Independent Adjacent Swap
            v1_id = self.add_node(w_id, "THINNER_VINE", "Vine1: LongSpill K<=60 + AdjSwap", self.best_prog)
            cand_V1 = self.thinner_vine_long_spill_and_swap(self.best_prog)
            tv1_id, okV1 = self.test_prog(v1_id, cand_V1, len(self.best_prog), "Verify Vine1")
            if okV1:
                cur_parent = self.add_node(tv1_id, "HARVEST_TIP", f"Wall bypassed! Tip len={len(self.best_prog)}", self.best_prog, status="HARVESTED", reason="BUILD_ON_TIP")
                continue

            # Thinner Vine 2: All-Cone Narrow Scan (all dups, W=4,5,6, beam=16)
            v2_id = self.add_node(w_id, "THINNER_VINE", "Vine2: All-Cone Narrow (W=4..6, beam=16)", self.best_prog)
            cand_V2 = self.thinner_vine_all_cones_narrow(self.best_prog)
            tv2_id, okV2 = self.test_prog(v2_id, cand_V2, len(self.best_prog), "Verify Vine2")
            if okV2:
                cur_parent = self.add_node(tv2_id, "HARVEST_TIP", f"Wall bypassed! Tip len={len(self.best_prog)}", self.best_prog, status="HARVESTED", reason="BUILD_ON_TIP")
                continue

            # All available thinner vines exhausted -> certify terminal wall for current toolset
            self.add_node(w_id, "TERMINAL_WALL", base_wall, self.best_prog, status="WALL", reason=f"No gap found by Vine1/Vine2 at len={len(self.best_prog)}")
            break

        return init_len, len(self.best_prog)

    def format_tree(self, nid: str = "N1", indent: str = "") -> List[str]:
        node = self.nodes[nid]
        lines = [f"{indent}[{node.kind}] {node.node_id}: {node.label} -> {node.status}" + (f" ({node.reason})" if node.reason else "")]
        for cid in node.children:
            lines.extend(self.format_tree(cid, indent + "  "))
        return lines


if __name__ == "__main__":
    csv.field_size_limit(10_000_000)
    puz_map = {r["id"]: r for r in csv.DictReader(open("downloads/puzzles.csv"))}
    cur_map = {r["id"]: json.loads(r["program"]) for r in csv.DictReader(open("artifacts/file_generation/ttl=63d/output/submission_glm_185797.csv"))}

    test_pids = ["scored_0279", "scored_0312", "scored_0844", "scored_0610", "scored_0009"]
    t0 = time.perf_counter()
    tot_before = tot_after = 0
    for pid in test_pids:
        pr = puz_map[pid]
        seeds = json.loads(pr["starting_values"])
        targets = json.loads(pr["targets"])
        vlim = int(pr["value_limit"])
        tree = ElfBranchingTree(pid, seeds, targets, vlim, cur_map[pid])
        b_len, a_len = tree.run()
        tot_before += b_len
        tot_after += a_len
        print("\n" + "\n".join(tree.format_tree()))

    print(f"\nTree run complete ({time.perf_counter()-t0:.2f}s): {tot_before} -> {tot_after} (delta={tot_after-tot_before:+d})")
