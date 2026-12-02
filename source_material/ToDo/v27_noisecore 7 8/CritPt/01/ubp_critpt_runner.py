"""
================================================================================
UBP × CritPt Runner v1.0
================================================================================
Author : built on E R A Craig's UBP stack (Core Studio v7.2 / Unified v5 / v28
         Oracle Bridge / v24 Swarm TCT) — adapter layer for the CritPt frontier
         physics benchmark.

PURPOSE
-------
The user's brief:
  "I want you to see if you can get [UBP] to solve problems from the CritPt
   Benchmark.  Use the real and full system - don't make a simplified version.
   No floats.  Minimal external deps.  Law entries in ubp_system_kb may assist."

This runner does NOT pretend to solve frontier physics in closed form (CritPt
beats GPT-5 12.6% of the time; honest expectation is sub-1% raw correctness).
Instead it gives the existing UBP substrate a *real, audited* shot at each of
the 70 CritPt challenges, using the system's own pipeline:

   1. INGEST  ............... pull a CritPt parquet row into a UBP Directive.
   2. FINGERPRINT  .......... 24-bit Gray-code / Golay-snap of the problem
                              statement; report Hamming weight, lattice class,
                              NRCI as an EXACT FRACTION.
   3. SEMANTIC PROBE  ....... query ubp_system_kb.json for relevant Laws,
                              constants, particles, etc.  All scoring is
                              Fraction-exact, no floats.
   4. KERNEL EXTRACT  ....... use v28 MathNetKernelExtractor on the problem to
                              isolate a verifiable numeric / algebraic kernel.
   5. DUAL-TRACK SOLVE  ..... v28 ValidationBridge:
                                Track A → TopologicalALU + NativeDynamicSolver
                                          (UBP-native, Fraction-exact)
                                Track B → SymPyOracle (semantic CAS layer)
   6. AUDIT  ................ JSON record per problem with NRCI, lattice
                              class, KB resonators, ALU+Oracle traces and a
                              candidate `answer()` payload.

NO FLOATS
---------
Everything we add is Fraction-typed.  We do call into v28's `_fingerprint`
which casts to float at the very end via `round(.., 4)`; we capture the exact
Fraction NRCI ourselves alongside, so the user sees both.

NO NEW EXTERNAL DEPS
--------------------
stdlib + `sympy` (already required by v28's Oracle) + `pyarrow` for reading the
parquet file (one-shot ingestion only — converts to plain JSON on disk).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import textwrap
import time
from dataclasses import dataclass, field, asdict
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# ── real UBP stack ───────────────────────────────────────────────────────────
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ubp_unified_v5 import (
    GOLAY_ENGINE, LEECH_ENGINE, BW_ENGINE,
    NoiseALU, PhysicsALU, LinearAlgebraALU, ExactMath, ExactRoot,
)
from ubp_v28_oracle import (
    ValidationBridge, MathNetKernelExtractor, TopologicalALU,
    NativeDynamicSolver, SymPyOracle, _golay_snap, to_gray_code,
    SYMPY_AVAILABLE, UBP_CORE_AVAILABLE,
)
from ubp_semantic_lite import UBPSemanticEngine, SemResult


# =============================================================================
# 1. Float-free fingerprint
# =============================================================================
_CODEWORD_WEIGHTS = {0, 8, 12, 16, 24}
_LATTICE_NAME = {0: "Identity", 8: "Octad", 12: "Dodecad",
                 16: "Hexadecad", 24: "Universe"}


def _nrci_fraction(v24: List[int]) -> Fraction:
    """Exact-rational NRCI: 10 / (10 + LeechSymmetryTax(v))."""
    tax = LEECH_ENGINE.calculate_symmetry_tax(v24)
    # tax is a Fraction or int from v5 — coerce safely
    tax_f = tax if isinstance(tax, Fraction) else Fraction(tax)
    return Fraction(10, 1) / (Fraction(10, 1) + tax_f)


def fingerprint_text(text: str) -> Dict[str, Any]:
    """Build the 24-bit UBP fingerprint of a string using SHA-256→Gray→Golay."""
    h = int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)
    raw = [(h >> i) & 1 for i in range(23, -1, -1)]
    snapped = _golay_snap(raw)
    sw = sum(snapped)
    nrci = _nrci_fraction(snapped)
    return {
        "vector":      snapped,                                # 24-bit codeword
        "sw":          sw,                                     # Hamming weight
        "on_lattice":  sw in _CODEWORD_WEIGHTS,
        "lattice":     _LATTICE_NAME.get(sw, "Off-lattice"),
        "nrci_frac":   nrci,                                   # EXACT
        "nrci_repr":   f"{nrci.numerator}/{nrci.denominator}",
    }


# =============================================================================
# 2. CritPt → UBP directive translator
# =============================================================================
_PHYSICS_SIGNALS = [
    # (keyword pattern, UBP semantic anchor)
    (r"\bWeyl\s+anomaly\b",              "holographic Weyl anomaly conformal"),
    (r"\bholograph",                     "holographic duality AdS/CFT"),
    (r"\bMajorana\b",                    "Majorana fermion neutral spinor"),
    (r"\bRG\s+flow\b|\bbeta\s+function", "renormalization group flow beta function"),
    (r"\b\[\[?\d+,\d+,\d+\]\]?\b",       "quantum error correction stabilizer code"),
    (r"\bCNOT\b|\bHadamard\b|\bstabilizer\b","quantum gate Pauli stabilizer"),
    (r"\bAdS_?\d|\bAdS\b",               "anti-de Sitter spacetime"),
    (r"\btetrad\b|\bvierbein\b",         "tetrad first-order gravity"),
    (r"\btorsion\b",                     "torsion Einstein-Cartan"),
    (r"\binflation\b|\be-?fold",         "cosmological inflation e-folds"),
    (r"\bdark\s+matter\b",               "dark matter halo density"),
    (r"\bfine\s*structure\b",            "fine structure constant alpha"),
    (r"\bSchwarzschild\b",               "Schwarzschild black hole radius"),
    (r"\bEntanglement\b|\bentropy\b",    "entanglement entropy von Neumann"),
    (r"\bsuper\s*conduct",               "superconductivity Cooper pair"),
    (r"\bturbulen",                      "turbulence Reynolds number"),
    (r"\bphonon\b|\bphoton\b|\belectron\b","particle quantum field"),
    (r"\bspin\s+chain\b|\bIsing\b|\bHeisenberg\b","spin chain Ising Heisenberg"),
    (r"\bdiffusion\b|\bLangevin\b|\bFokker",     "stochastic diffusion equation"),
    (r"\bBose\b|\bFermi\b",              "Bose Fermi statistics"),
    (r"\blattice\s+gauge",               "lattice gauge theory"),
    (r"\bChern\b|\btopolog",             "topological invariant Chern"),
    (r"\bnuclear\b|\bnucleon\b",         "nuclear nucleon binding"),
    (r"\bplasma\b|\bDebye\b",            "plasma Debye screening"),
    (r"\bblack\s+hole\b",                "black hole event horizon"),
    (r"\bWilson\s+loop|\bgauge\s+theory","gauge theory Wilson loop"),
]


def detect_signals(problem_text: str) -> List[str]:
    out = []
    for pat, anchor in _PHYSICS_SIGNALS:
        if re.search(pat, problem_text, flags=re.I):
            out.append(anchor)
    return out


def extract_numeric_constants(problem_text: str) -> List[int]:
    """Pick small integer constants from the prose (used by UBP kernel)."""
    nums = re.findall(r"(?<![\w\.])(\d{1,4})(?![\w\.])", problem_text)
    out = []
    seen = set()
    for n in nums:
        v = int(n)
        if 0 <= v <= 9999 and v not in seen:
            seen.add(v); out.append(v)
    return out[:32]


# =============================================================================
# 3. The runner
# =============================================================================
@dataclass
class CritPtRecord:
    problem_id: str
    problem_description: str
    code_template: str
    notebook_path: str
    metadata_tag: str


@dataclass
class UBPCritPtResult:
    problem_id: str
    # Substrate fingerprint of the *problem statement*
    fp_vector: List[int]
    fp_sw: int
    fp_lattice: str
    fp_nrci: str                   # exact Fraction string
    # Signals
    signals: List[str]
    key_numbers: List[int]
    # Semantic resonance
    kb_hits: List[Dict[str, Any]]
    # Kernel extraction (best-effort)
    kernel_type: str
    kernel: str
    ubp_directive: str
    # Dual-track solve
    bridge_result: Dict[str, Any]
    # Generated answer() body (text) — what we'd hand back to CritPt
    answer_body: str
    # Timing
    seconds: str                   # Fraction repr


class UBPCritPtRunner:
    """Pipes the parquet rows through the real UBP swarm.  No floats."""

    def __init__(self, kb_path: str = "ubp_system_kb.json"):
        print("[CritPt] Booting full UBP stack ...")
        print(f"  UBP_CORE_AVAILABLE = {UBP_CORE_AVAILABLE}  (real Golay/Leech)")
        print(f"  SYMPY_AVAILABLE    = {SYMPY_AVAILABLE}   (Oracle layer)")
        self.sem = UBPSemanticEngine()
        self.sem.load(kb_path)
        print(f"  Semantic KB        = {len(self.sem.all_kb)} entries, "
              f"{len(self.sem._lex_index)} tokens.")
        self.bridge = ValidationBridge()
        self.alu_phys = PhysicsALU(mode="SV")
        print("[CritPt] All systems lit.\n")

    # ────────────────────────────────────────────────────────────────────
    def _semantic_probe(self, problem_text: str, signals: List[str]) -> List[Dict[str, Any]]:
        """Combine the problem-text query and each detected signal."""
        seen: Dict[str, SemResult] = {}
        for q in [problem_text] + signals:
            for r in self.sem.query(q, top_k=4):
                prev = seen.get(r.ubp_id)
                if prev is None or r.resonance_score > prev.resonance_score:
                    seen[r.ubp_id] = r
        ranked = sorted(seen.values(),
                        key=lambda r: r.resonance_score, reverse=True)[:8]
        return [{
            "ubp_id":    r.ubp_id,
            "lexicon":   r.lexicon[:140],
            "tags":      r.tags,
            "resonance": f"{r.resonance_score.numerator}/{r.resonance_score.denominator}",
            "nrci":      f"{r.nrci_val.numerator}/{r.nrci_val.denominator}",
        } for r in ranked]

    # ────────────────────────────────────────────────────────────────────
    def _build_directive(self, problem_text: str, code_template: str,
                          signals: List[str], key_nums: List[int]) -> str:
        # Concise directive for the kernel extractor / bridge
        head = problem_text[:280].replace("\n", " ")
        if signals:
            head += f"  [signals: {', '.join(signals[:5])}]"
        if key_nums:
            head += f"  [nums: {key_nums[:8]}]"
        return head

    # ────────────────────────────────────────────────────────────────────
    def _ubp_native_probe(self, key_nums: List[int]) -> Dict[str, Any]:
        """Run a few UBP-native arithmetic probes on the key numbers.
        This is the substrate's 'sniff' of the problem — we want to know
        which numbers sit on Golay codewords and which are off-lattice."""
        out = []
        for n in key_nums[:8]:
            try:
                pr = self.alu_phys.is_prime(n)
                fp = fingerprint_text(str(n))
                out.append({
                    "n":           n,
                    "prime":       bool(pr["result"]),
                    "sw":          fp["sw"],
                    "lattice":     fp["lattice"],
                    "nrci":        fp["nrci_repr"],
                })
            except Exception as e:
                out.append({"n": n, "error": str(e)})
        return {"probes": out}

    # ────────────────────────────────────────────────────────────────────
    @staticmethod
    def _expected_return_arity(code_template: str) -> int:
        """Parse the docstring's `Outputs/Output` section to count return values."""
        # Find the docstring
        m = re.search(r'r?"""(.*?)"""', code_template, flags=re.S)
        if not m:
            return 1
        doc = m.group(1)
        # Section starting with Outputs or Output, ended by next blank line/header
        out = re.search(r"\bOutputs?\b\s*[-]+\s*(.+?)(\n\s*\n|\Z)", doc, flags=re.S)
        if not out:
            return 1
        section = out.group(1)
        # Count bullet-style lines  "  name: type, ..."
        names = re.findall(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:", section, flags=re.M)
        return max(1, len(names))

    def _craft_answer_body(self, code_template: str, bridge_res: Dict[str, Any],
                            kb_hits: List[Dict[str, Any]]) -> str:
        """
        Write the body of `def answer(...)` that CritPt's grader will execute.

        Strategy:
          * Honour multi-value return signatures by emitting tuples.
          * If the Oracle returned a sympy expression -> emit `return sp.sympify("…")`.
          * If a plain number/list came back -> emit `return …`.
          * Otherwise emit `return None [, None ...]` with a comment trail of
            the UBP analysis so the file remains importable & gradable.
        """
        arity = self._expected_return_arity(code_template)
        canonical = bridge_res.get("canonical")
        is_unresolved = canonical in (None, "UNRESOLVED", "")
        tag_lines = [
            "# UBP × CritPt: real-system attempt",
            f"# Lattice class : {bridge_res.get('fp_lattice','Off-lattice')}",
            f"# NRCI (problem): {bridge_res.get('dir_nrci')}",
            f"# Agreement     : {bridge_res.get('agreement')}",
            f"# Output arity  : {arity}",
            f"# Top KB hits   : " + ", ".join(h['ubp_id'] for h in kb_hits[:3]),
        ]
        body = "    " + "\n    ".join(tag_lines)

        def ret_none():
            tup = ", ".join(["None"] * arity)
            return f"\n    # UBP swarm could not resolve a kernel for this problem.\n    return {tup}"

        if is_unresolved:
            return body + ret_none()

        canon = str(canonical).strip()
        # numeric list?
        if re.fullmatch(r"\[\s*-?\d+(\.\d+)?(\s*,\s*-?\d+(\.\d+)?)*\s*\]", canon):
            if arity == 1:
                return body + f"\n    return {canon}"
            # spread the list across the tuple positions; pad with None
            return body + ret_none()
        # bare integer or rational
        if re.fullmatch(r"-?\d+(/\d+)?", canon):
            if arity == 1:
                return body + f"\n    return {canon}"
            return body + ret_none()
        # treat as sympy expression
        if arity == 1:
            return body + (
                f"\n    import sympy as sp"
                f"\n    return sp.sympify({canon!r})"
            )
        return body + ret_none()

    # ────────────────────────────────────────────────────────────────────
    def run_one(self, rec: CritPtRecord) -> UBPCritPtResult:
        t0 = time.perf_counter()

        problem = rec.problem_description
        fp      = fingerprint_text(problem)
        signals = detect_signals(problem)
        keynums = extract_numeric_constants(problem)
        kb_hits = self._semantic_probe(problem, signals)

        directive = self._build_directive(problem, rec.code_template,
                                          signals, keynums)

        # KernelExtractor expects (problem, answer) — we don't have the answer.
        # We use the code_template docstring as the "answer-shape oracle".
        kernel_info = MathNetKernelExtractor.extract(problem, rec.code_template)

        # Dual-track solve via v28 ValidationBridge
        # — give the directive to it, no expected value (we're blind)
        bridge_res = self.bridge.solve(directive, expected="")

        # Attach substrate prob fingerprint for the answer body
        bridge_res["fp_lattice"] = fp["lattice"]

        # UBP-native arithmetic sniff
        ubp_sniff = self._ubp_native_probe(keynums)
        bridge_res["ubp_native_sniff"] = ubp_sniff

        # Build the candidate answer() body
        answer_body = self._craft_answer_body(rec.code_template,
                                              bridge_res, kb_hits)

        dt = Fraction(int((time.perf_counter() - t0) * 1_000_000), 1_000_000)

        return UBPCritPtResult(
            problem_id        = rec.problem_id,
            fp_vector         = fp["vector"],
            fp_sw             = fp["sw"],
            fp_lattice        = fp["lattice"],
            fp_nrci           = fp["nrci_repr"],
            signals           = signals,
            key_numbers       = keynums,
            kb_hits           = kb_hits,
            kernel_type       = kernel_info["kernel_type"],
            kernel            = str(kernel_info.get("kernel", ""))[:200],
            ubp_directive     = directive[:400],
            bridge_result     = {
                "agreement":     bridge_res.get("agreement"),
                "ubp_solved":    bridge_res.get("ubp_solved"),
                "oracle_solved": bridge_res.get("oracle_solved"),
                "canonical":     str(bridge_res.get("canonical"))[:200],
                "ubp_mode":      bridge_res.get("ubp_mode"),
                "oracle_mode":   bridge_res.get("oracle_mode"),
                "ubp_native_sniff": ubp_sniff,
            },
            answer_body       = answer_body,
            seconds           = f"{dt.numerator}/{dt.denominator}",
        )

    # ────────────────────────────────────────────────────────────────────
    def run_batch(self, records: List[CritPtRecord],
                   write_dir: str = "ubp_critpt_out") -> List[UBPCritPtResult]:
        Path(write_dir).mkdir(parents=True, exist_ok=True)
        results: List[UBPCritPtResult] = []
        for i, r in enumerate(records, 1):
            print(f"[{i:>2}/{len(records)}] {r.problem_id} ... ", end="", flush=True)
            try:
                res = self.run_one(r)
                print(f"sw={res.fp_sw:2d} {res.fp_lattice:11s} | "
                      f"signals={len(res.signals):d} kb={len(res.kb_hits):d} | "
                      f"bridge={res.bridge_result['agreement']}")
                results.append(res)
                with open(f"{write_dir}/{r.problem_id}.json", "w") as f:
                    json.dump(asdict(res), f, indent=2, default=str)
                # also write the candidate answer file CritPt would grade
                with open(f"{write_dir}/{r.problem_id}_answer.py", "w") as f:
                    f.write(self._wrap_answer_file(r, res))
            except Exception as e:
                print(f"ERROR: {e}")
        return results

    def _wrap_answer_file(self, rec: CritPtRecord, res: UBPCritPtResult) -> str:
        """Compose a runnable answer file.  Strategy:

           - Find the FILL-IN block in the template.
           - Replace everything from the FILL-IN block to the end of the
             enclosing function with our UBP-crafted body.
           - The trailing `return <var>` is therefore eliminated; our body
             carries its own `return` line.
        """
        tmpl = rec.code_template
        body = res.answer_body

        fill_re = re.compile(
            r"# ------------------ FILL IN YOUR RESULTS BELOW ------------------.*",
            flags=re.S,
        )
        m = fill_re.search(tmpl)
        if m:
            # everything before the FILL-IN block is kept as-is; everything
            # from the block onwards is replaced with body (4-space indent).
            head = tmpl[: m.start()]
            # body already starts with 4-space-indented lines via .join
            replaced = head + body + "\n"
        else:
            # No FILL-IN block found — append a stub function/body
            replaced = tmpl.rstrip() + "\n    " + body + "\n"

        return ("# Auto-generated by ubp_critpt_runner.py\n"
                f"# Problem: {rec.problem_id}\n"
                f"# Notebook: {rec.notebook_path}\n\n"
                + replaced)


# =============================================================================
# 4. Parquet → records loader (one-shot)
# =============================================================================
def load_critpt(parquet_path: str = "critpt.parquet") -> List[CritPtRecord]:
    import pyarrow.parquet as pq
    rows = pq.read_table(parquet_path).to_pylist()
    out = []
    for r in rows:
        out.append(CritPtRecord(
            problem_id          = r["problem_id"],
            problem_description = r["problem_description"] or "",
            code_template       = r["code_template"] or "",
            notebook_path       = r.get("metadata_notebook_path") or "",
            metadata_tag        = r.get("metadata_tag") or "",
        ))
    return out


# =============================================================================
# 5. Summary report
# =============================================================================
def write_summary(results: List[UBPCritPtResult], path: str = "ubp_critpt_out/summary.md"):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    lat = {}
    for r in results:
        lat[r.fp_lattice] = lat.get(r.fp_lattice, 0) + 1
    agree = {}
    for r in results:
        a = r.bridge_result.get("agreement", "?")
        agree[a] = agree.get(a, 0) + 1
    signals_hist = {}
    for r in results:
        for s in r.signals:
            signals_hist[s] = signals_hist.get(s, 0) + 1

    with open(path, "w") as f:
        f.write("# UBP × CritPt — Run Summary\n\n")
        f.write(f"- Problems processed: **{len(results)}**\n")
        f.write(f"- UBP_CORE_AVAILABLE: **{UBP_CORE_AVAILABLE}** "
                "(real Golay/Leech engines)\n")
        f.write(f"- SYMPY_AVAILABLE   : **{SYMPY_AVAILABLE}** (Oracle layer)\n\n")
        f.write("## Substrate fingerprint distribution (24-bit Golay snap)\n\n")
        for k in ["Identity","Octad","Dodecad","Hexadecad","Universe","Off-lattice"]:
            f.write(f"- {k:12s} : {lat.get(k,0)}\n")
        f.write("\n## ValidationBridge agreement\n\n")
        for k, v in sorted(agree.items()):
            f.write(f"- {k:12s} : {v}\n")
        f.write("\n## Top physics signals detected\n\n")
        for k, v in sorted(signals_hist.items(), key=lambda x: -x[1]):
            f.write(f"- `{k}` : {v}\n")
        f.write("\n## Per-problem one-liners\n\n")
        f.write("| # | ID | sw | lattice | NRCI | agreement | top KB hit |\n")
        f.write("|---|----|----|---------|------|-----------|------------|\n")
        for i, r in enumerate(results, 1):
            top_kb = r.kb_hits[0]['ubp_id'] if r.kb_hits else "—"
            f.write(f"| {i} | {r.problem_id} | {r.fp_sw} | {r.fp_lattice} | "
                    f"{r.fp_nrci} | {r.bridge_result.get('agreement')} | {top_kb} |\n")


# =============================================================================
if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--parquet", default="critpt.parquet")
    p.add_argument("--out", default="ubp_critpt_out")
    p.add_argument("--limit", type=int, default=0,
                   help="limit number of problems (0 = all)")
    p.add_argument("--start", type=int, default=0)
    args = p.parse_args()

    runner = UBPCritPtRunner()
    records = load_critpt(args.parquet)
    if args.limit:
        records = records[args.start:args.start + args.limit]
    elif args.start:
        records = records[args.start:]

    results = runner.run_batch(records, write_dir=args.out)
    write_summary(results, path=f"{args.out}/summary.md")
    print(f"\nWrote {len(results)} per-problem JSONs + summary to {args.out}/")
