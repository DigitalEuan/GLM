"""
================================================================================
UBP Semantic Engine — Lite Edition (KB-only, stdlib-only, Fraction-exact)
================================================================================
The full ubp_semantic_engine module from the Core Studio is not in this package
(it depends on the Pyodide app runtime).  This is a *real* substitute that reads
the SAME ubp_system_kb.json (v9.9 ultra-compact columnar format) and exposes
the two methods the rest of the stack expects:

    load(kb_path)
    query(text, top_k=5) -> list[Result]

Internals are float-free:
  * 24-bit vectors are integer lists (Golay codewords)
  * resonance is Fraction-valued (Hamming-distance / 24, inverted)
  * NRCI values are stored as the exact Fraction strings the KB ships with

The engine performs bipolar query-chord construction (matches the v8.0
"Semantic Engine v8.0 (Cosine Resonance)" described in the Core Studio readme,
adapted to integer arithmetic — no FP cosine, just integer dot product over
±1 mapping).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple


@dataclass
class SemResult:
    ubp_id: str
    lexicon: str
    tags: List[str]
    vector: List[int]
    nrci_val: Fraction          # exact rational
    tax_str: str
    mog_tensor: list
    resonance_score: Fraction   # exact rational in [0,1]

    def __repr__(self):
        return (f"<SemResult {self.ubp_id} res={float(self.resonance_score):.4f} "
                f"nrci={float(self.nrci_val):.4f}>")


class UBPSemanticEngine:
    """KB-driven semantic engine. Float-free where it matters."""

    STOP_WORDS = {
        "is","the","a","an","of","to","and","in","with","for","on",
        "at","by","be","are","as","or","that","this","it","its",
        "from","into","over","under","between","such","which","where",
        "we","our","they","their","let","consider","define","given",
        "i","you","what","find","compute","calculate","evaluate","determine",
    }

    def __init__(self):
        self.all_kb: Dict[str, dict] = {}
        self._lex_index: Dict[str, List[str]] = {}   # token -> list of ubp_ids
        self._fields: List[str] = []
        self._params: Dict[str, list] = {}
        self.loaded = False

    # ────────────────────────────────────────────────────────────────────
    def load(self, kb_path: str = "ubp_system_kb.json", lang_kb: Optional[str] = None) -> None:
        path = Path(kb_path)
        if not path.exists():
            raise FileNotFoundError(kb_path)
        with path.open() as f:
            raw = json.load(f)

        self._fields = raw["_fields"]
        self._params = raw.get("_params", {})
        entries = raw.get("entries", {})

        # Columnar -> dict per entry
        for key, row in entries.items():
            rec = dict(zip(self._fields, row))
            # exact-rational NRCI
            nrci_str = rec.get("nrci_str", "0/1")
            try:
                rec["nrci_frac"] = Fraction(nrci_str)
            except Exception:
                rec["nrci_frac"] = Fraction(0)
            self.all_kb[key] = rec

            # lexicon token index
            lex = (rec.get("lexicon") or "").lower()
            for tok in re.findall(r"[a-z][a-z0-9_]{2,}", lex):
                if tok in self.STOP_WORDS:
                    continue
                self._lex_index.setdefault(tok, []).append(key)

        self.loaded = True

    # ────────────────────────────────────────────────────────────────────
    def _tokens(self, text: str) -> List[str]:
        text = text.lower()
        toks = re.findall(r"[a-z][a-z0-9_]{2,}", text)
        return [t for t in toks if t not in self.STOP_WORDS]

    def _hamming(self, a: List[int], b: List[int]) -> int:
        # 24-bit Hamming distance — integer only
        if len(a) != len(b):
            return 24
        return sum(1 for x, y in zip(a, b) if x != y)

    def _bipolar_chord(self, candidate_keys: List[str]) -> Optional[List[int]]:
        """
        Build a bipolar 24-vector by stacking ±1 votes per bit position
        across all candidates whose lexicon matched the query tokens.
        Then map back to {0,1} by sign (≥0 -> 1, <0 -> 0).
        Fully integer arithmetic.
        """
        if not candidate_keys:
            return None
        votes = [0] * 24
        for k in candidate_keys:
            v = self.all_kb[k].get("vector")
            if not v or len(v) != 24:
                continue
            for i, bit in enumerate(v):
                votes[i] += (1 if bit else -1)
        return [1 if x >= 0 else 0 for x in votes]

    # ────────────────────────────────────────────────────────────────────
    def query(self, text: str, top_k: int = 5) -> List[SemResult]:
        if not self.loaded:
            raise RuntimeError("Engine not loaded — call .load() first")
        tokens = self._tokens(text)
        if not tokens:
            return []

        # 1) gather candidates by token hit (lexical recall)
        candidate_score: Dict[str, int] = {}
        for tok in tokens:
            # exact token
            for k in self._lex_index.get(tok, []):
                candidate_score[k] = candidate_score.get(k, 0) + 3
            # substring fall-back (cheap, integer)
            for indexed_tok, keys in self._lex_index.items():
                if tok in indexed_tok and tok != indexed_tok:
                    for k in keys:
                        candidate_score[k] = candidate_score.get(k, 0) + 1

        if not candidate_score:
            return []

        # 2) build the bipolar chord from the top-N lexical candidates
        ranked_keys = sorted(candidate_score, key=candidate_score.get, reverse=True)
        chord = self._bipolar_chord(ranked_keys[:32])
        if chord is None:
            return []

        # 3) score every candidate by integer-Hamming resonance:
        #       resonance = (24 - hamming) / 24    -- exact Fraction
        results: List[SemResult] = []
        for k, lex_score in candidate_score.items():
            rec = self.all_kb[k]
            v = rec.get("vector") or []
            if len(v) != 24:
                continue
            d = self._hamming(chord, v)
            geo_res = Fraction(24 - d, 24)
            lex_norm = Fraction(min(lex_score, 30), 30)   # cap at 30
            # weighted blend (3/4 geometric, 1/4 lexical) — exact
            res = Fraction(3, 4) * geo_res + Fraction(1, 4) * lex_norm
            results.append(SemResult(
                ubp_id=rec["ubp_id"],
                lexicon=rec.get("lexicon", ""),
                tags=rec.get("tags") or [],
                vector=v,
                nrci_val=rec["nrci_frac"],
                tax_str=rec.get("tax_str", ""),
                mog_tensor=rec.get("mog_tensor") or [],
                resonance_score=res,
            ))

        results.sort(key=lambda r: r.resonance_score, reverse=True)
        return results[:top_k]


# Self-test
if __name__ == "__main__":
    eng = UBPSemanticEngine()
    eng.load("ubp_system_kb.json")
    print(f"Loaded {len(eng.all_kb)} entries, {len(eng._lex_index)} tokens.")
    for q in ["proton mass", "fine structure constant",
              "Weyl anomaly holographic", "quantum error correction"]:
        print(f"\n--- {q} ---")
        for r in eng.query(q, top_k=3):
            print(f"  {r.ubp_id:22s} res={r.resonance_score!s:>10s}  {r.lexicon[:80]}")
