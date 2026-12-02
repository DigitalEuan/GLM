# A cheaper mirror? Fewer than six clarification labels

> **Current status (consolidation).** This is a historical phase report. The consolidated and
> current record is `glm_package/README.md`. Where the two differ, the package is current.

*Study report, phase 3 (2026-10-12). Follows `02-designed-substrate-study.md` §4, where this
was the one formally open gap: every design needs at least 4 labels, Golay needs exactly 6, and
nothing in between had been built or ruled out.*

## Ground rules for this phase

* **Every certified claim is exact.** Claims marked **[Lean]** are Lean 4 / Mathlib theorems in
  `RequestProject/GLM/`, built with no `sorry`. They are statements about \(\mathbb F_2\),
  \(\mathbb N\) and \(\mathbb Q\) only. Probabilities are rational functions of a rational
  crossover probability \(p\). There are no floats, no randomness, no rounding and no
  numerical libraries on any claim path. Finite facts about explicit codes are checked with
  `native_decide`, so those proofs also trust Lean's compiler (`Lean.ofReduceBool`,
  `Lean.trustCompiler`).
* **[Exp-det]** marks a deterministic, exhaustive enumeration in C with integer arithmetic
  only (`experiments/mirror5/qc_enum.c`, `bdc_enum.c`). Its output is a search result, not a
  proof, but it involves no randomness or floating point.
* **[Exp]** marks a local search with fixed-seed pseudo-random moves and a CPU-time limit
  (`experiments/mirror5/qc_search.c`, integer arithmetic). It was used for discovery only. Nothing certified
  depends on it. Any code it suggests is re-checked from scratch in Lean.
* No linear programming was used in this phase.

**The model** (unchanged from phases 1–2). A substrate is 4096 words \(C\subseteq\mathbb
F_2^{24}\). A *mirror with \(K\) labels* is a map \(\sigma:\mathbb F_2^{24}\to\{0,\dots,K-1\}\)
from the corruption to a label, together with a decoder \(D(y,k)\). It *resolves* a corruption
radius of 4 if \(D(c+e,\sigma(e))=c\) for every codeword \(c\) and every \(e\) of weight
\(\le 4\). For a linear code the least possible \(K\) equals the largest number of words of
weight \(\le4\) in a coset.

---

## 1. Results at a glance

| # | Result | Status | Lean |
|---|---|---|---|
| 1 | **A 4096-word substrate whose mirror needs only 5 labels exists**: the explicit linear code `mirror5Code` | [Lean] | `mirror5_five_labels_suffice`, `mirror5_needs_five`, `card_mirror5Code` |
| 2 | Its minimum distance is exactly 5 | [Lean] | `mirror5_min_dist` |
| 3 | **For every design, a mirror with \(\le5\) labels forces early ambiguity**: some corruption of weight \(\le 3\) leaves \(\ge2\) codewords within distance 4 | [Lean] | `cheap_mirror_forces_early_ambiguity` |
| 3′ | Equivalently: if no corruption of weight \(\le3\) is ever ambiguous, any mirror needs \(\ge6\) labels (Golay is optimal in that class) | [Lean] | `six_labels_of_unambiguous_le3`, `dist_ge_of_unambiguous` |
| 4 | For `mirror5Code`, **every single bit flip** is ambiguous (\(\ge4\) codewords within distance 4) | [Lean] | `mirror5_single_flip_ambiguous` |
| 5 | Exact probability that the mirror must be consulted: Golay \(10626\,p^4(1-p)^{20}\); `mirror5Code` \(24p(1-p)^{23}+258p^2(1-p)^{22}+1910p^3(1-p)^{21}+10446p^4(1-p)^{20}\) | [Lean] | `golay_consultProb`, `mirror5_consultProb` |
| 6 | For every rational \(0<p\le\tfrac12\), the five-label substrate consults its mirror strictly more often than Golay; at \(p=\tfrac1{100}\), more than 2000 times as often | [Lean] | `golay_consult_lt_mirror5`, `mirror5_consult_at_one_percent` |
| 7 | List-size histogram of `mirror5Code` over the 4096 syndromes: 18, 313, 346, 2000, 1149, 270 cosets with 0–5 low-weight words (Golay: 2325 with 1, 1771 with 6) | [Lean] | `mirror5_list_histogram` |
| 8 | **Partial mirrors on Golay**: \(K\) labels resolve at most \(K\cdot1771\cdot4096\) of the \(6\cdot1771\cdot4096\) (codeword, 4-bit corruption) pairs, i.e. a fraction \(K/6\). Every \(1\le K\le6\) attains this exactly | [Lean] | `golay_partial_mirror_upper`, `golay_partial_mirror_achieves` |
| 9 | Four labels (2 bits) for any design | **open** (still open after phase 4, see report 04 §2.2) | floor `side_info_floor_universal` (\(K\ge4\)) |
| 10 | Five labels with minimum distance \(\ge6\) (no single-flip ambiguity) | **open** (phase-4 searches also stop at 6) | not found by any search |

## 2. What this means for the GLM

**Yes, the mirror can be made cheaper than six labels. In practice, though, it does not pay.**

1. **Worst-case labels: 6 → 5 is possible (result 1).** `mirror5Code` is a systematic
   \([24,12]\) code with parity-check matrix \(H=[A\mid I_{12}]\). Here \(A\) is a \(2\times2\)
   block matrix of \(6\times6\) circulants whose first columns are the bit masks 29, 9, 7, 5
   (`mirror5Col` lists all twelve columns of \(A\)). Every coset has at most five words of
   weight \(\le 4\), and some coset has exactly five, so this code needs exactly five labels.
   This closes half of the phase-2 gap. The remaining open question is 4 versus 5.

2. **Five labels do not save a bit.** A fixed-length label needs \(\lceil\log_2K\rceil\) bits,
   and \(4<5\le6\le8\), so five and six labels both need 3 bits per ambiguous event. Only four
   labels (2 bits) would save a whole bit. A saving appears only if labels are batched. Since
   \(5^3=125\le128=2^7\), three five-way labels fit in 7 bits, while \(6^3=216>128\) needs 8.
   That saves at most one bit per three ambiguous events.

3. **The price is ambiguity at low error weights (results 3–6).** Golay's six labels are only
   needed after 4-bit corruptions: the receiver never has to ask after 0–3 bit flips.
   Result 3 shows this is not a Golay accident. *Any* design with \(\le5\) labels must ask
   after some corruption of weight \(\le3\). For `mirror5Code` it is much worse: every
   single bit flip leaves four or five candidates (result 4). The exact consultation
   probabilities (result 5) make the cost concrete. The difference
   \[
   P_{\text{5-label}}(p)-P_{\text{Golay}}(p)=p(1-p)^{20}\bigl(24(1-p)^3+258p(1-p)^2+1910p^2(1-p)-180p^3\bigr)
   \]
   is positive for every \(0<p\le\tfrac12\). At \(p=\tfrac1{100}\) the five-label substrate
   asks more than 2000 times as often (result 6).

   *Why the receiver must ask even after one flip.* A received word at distance 1 from one
   codeword may be at distance 4 from three others. The receiver cannot tell a 1-bit
   corruption from a 4-bit one. If it simply trusts the nearest codeword, some 4-bit
   corruptions are decoded silently to the wrong word. That is the trade-off theorem of
   phase 2 (`silent_or_six_labels`) at work.

4. **Hard-decision quality also drops (result 2).** The minimum distance of `mirror5Code` is
   5, against 8 for Golay. Unique decoding is therefore only guaranteed up to 2 bit flips.
   Golay's success probability is the maximum over all 4096-word codes (`golay_optimal`,
   phase 1), so the five-label code is no better on that axis.

5. **What can actually be used: a partial mirror on Golay (result 8).** If label bandwidth
   is the binding constraint, keep Golay and send fewer labels. Each label value buys
   exactly one sixth of the 4-bit corruptions, and nothing can do better. With 2 bits
   (four labels), exactly \(\tfrac23\) of all 4-bit corruptions are resolved. With 1 bit, \(\tfrac13\).
   Caveat: the mirror that attains \(K/6\) decodes the remaining 4-bit corruptions to the
   wrong codeword. Reserving one label for "unresolved" keeps those failures flagged, at the
   cost of one resolved branch: \((K-1)/6\) are resolved and the rest stay flagged. *Update
   (phase 4):* a stronger flagged variant is now proved. With \(K\) labels sent only when the
   trigger fires, the receiver always outputs a list of at most \(\lceil6/K\rceil\) codewords that
   contains the transmitted one, and this is optimal (`golay_triggered_list_mirror`,
   `golay_triggered_list_lower`; report 04 §3.4).

**Recommendation.** Keep Golay with the 6-label (3-bit) mirror. It is the cheapest design in
which the mirror is never needed below 4 bit flips (result 3′). If labels must be cheaper,
use a partial mirror on Golay (result 8) rather than a different substrate. Do not adopt
`mirror5Code` or similar codes for the GLM. They shave the worst case from 6 to 5 labels, do
not save a bit at fixed label length, and make the mirror necessary for almost every
corrupted symbol.

## 3. How the five-label code was found [Exp-det] / [Exp]

| Family (all \(H=[A\mid I_{12}]\)) | Size | Method | Best worst-case list | Log |
|---|---|---|---|---|
| \(A\) a \(12\times12\) circulant | 4096 | exhaustive [Exp-det] | 6 (192 codes) | `logs/fam1.log` |
| \(A\) a \(2\times2\) block of \(6\times6\) circulants | \(2^{24}\) | exhaustive [Exp-det] | **5** (864 codes, all with the same weight enumerator and list histogram) | `logs/fam2_*.log` |
| bordered double circulant | 16384 | exhaustive [Exp-det] | 5 (44 codes, all degenerate: they contain a codeword of weight 1 or 2) | `logs/bdc_enum.log` |
| block circulants, block size 1, 2, 3, 4, 6; target 4 | — | fixed-seed tabu, 1500 s each [Exp] | 5 (the same histogram as above) or 6 | `logs/T4_*.log` |
| block size 1, 2, 3; target 5 *and* minimum distance \(\ge6\) | — | fixed-seed tabu, 1500 s each [Exp] | 6 | `logs/T5D6_*.log` |

The phase-2 searches (tabu over general systematic codes, simulated annealing over non-linear
codes) never left the worst case at 6. The symmetric \(2\times2\) block-circulant family is
what reached 5. The weight enumerator of the 864 codes is
\(1 + 18z^5 + 28z^6 + 186z^8 + 648z^9 + 492z^{10} + 648z^{12} + 1212z^{13} + 468z^{14} + 189z^{16} + 168z^{17} + 36z^{18} + 2z^{21}\)
[Exp-det, `logs/mirror5_census.txt`]. Only the minimum distance 5 and the list histogram are
certified in Lean.

## 4. Where the boundary now is

* **Proved:** \(4\le K_{\min}\le5\) over all 4096-word length-24 designs. The lower bound is
  `side_info_floor_universal` and the upper bound is `mirror5_five_labels_suffice`.
* **Proved:** \(K\le5\) forces a corruption of weight \(\le3\) to be ambiguous
  (`cheap_mirror_forces_early_ambiguity`). In the class of designs whose mirror is never
  needed below 4 bit flips, Golay's 6 is optimal.
* **Open:** whether \(K=4\) is achievable by any design, linear or not. No search found one.
  The structured families above all bottom out at 5.
* **Open:** whether \(K=5\) is achievable with minimum distance \(\ge6\), i.e. with no
  ambiguity after a single bit flip. Searches with that constraint bottom out at 6.
* **Settled for Golay:** the exact value of partial mirrors (result 8).

## 5. Reproducing

```
lake build                                   # all Lean files, including the new ones
gcc -O2 -o qc_enum experiments/mirror5/qc_enum.c
./qc_enum 1 6                                # circulant family
./qc_enum 2 5 0 16777216                     # 2x2 block-circulant family (split the range to parallelise)
gcc -O2 -o bdc_enum experiments/mirror5/bdc_enum.c && ./bdc_enum
python3 experiments/mirror5/ambig.py   477 954 1845 3627 3159 2286 329 658 1316 2569 1106 2212
python3 experiments/mirror5/analyze.py 477 954 1845 3627 3159 2286 329 658 1316 2569 1106 2212
```

New Lean files:

| File | Contents |
|---|---|
| `RequestProject/GLM/CheapMirror.lean` | code-independent facts: labels from a syndrome bound, candidate lists of linear codes, `cheap_mirror_forces_early_ambiguity` |
| `RequestProject/GLM/Mirror5.lean` | the five-label substrate and its certified properties |
| `RequestProject/GLM/MirrorConsult.lean` | exact consultation probabilities over \(\mathbb Q\) and the comparison with Golay |
| `RequestProject/GLM/GolayPartialMirror.lean` | partial mirrors on Golay: exactly \(K/6\) |
| `RequestProject/GLM/GolaySymmetry.lean` | the cyclic shift of `DesignSpec_v1.pdf` §4 maps \(G_{24}\) onto itself (supports the corrected §4 text) |
