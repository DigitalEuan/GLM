# Designing an "optimal" substrate for the GLM: what can be built, what cannot, and why

> **Current status (consolidation).** This is a historical phase report. The consolidated and
> current record is `glm_package/README.md`. Where the two differ, the package is current.

*Study report, phase 2 (2026-10-12). Follows `01-golay-optimality-report.md` (phase 1).
Machine-checked results live in `RequestProject/GLM/*.lean`; exploratory computations live in
`experiments/design/` (their numbers are **not** formally verified and are labelled as such).*

Evidence labels used throughout:

* **[Lean]** proved in Lean 4 / Mathlib in this project, no `sorry`. Finite facts about the
  Golay code are checked with `native_decide`, so the axioms are the standard three plus
  `Lean.ofReduceBool` / `Lean.trustCompiler`.
* **[Exp]** produced by a script or C program in `experiments/`, with its log. Exploratory only:
  a search that fails to find something is not a proof that it does not exist.
* **[LP]** floating-point linear-programming scout. Not a certificate.

---

## 0. Summary

The design question from `source_material/design-track/DesignSpec_v1.pdf` is: *which designed
representation supports the required operations at the lowest total cost, under explicit
uncertainty, with checkable guarantees?* For the GLM testbed (24-bit symbols carrying 12 bits,
corruption of up to 3 or 4 bits), phase 2 tried to **construct** a better substrate along every
axis on which "better" can be measured. Results:

1. **Correct-decoding probability (hard decisions): cannot be beaten.** Golay is optimal among
   all 4096-word length-24 substrates with any decoder [Lean, phase 1]. Every design attempt
   here either tied (quasi-perfect codes) or lost.
2. **Failure mode: Golay is the unique best among the equally optimal codes we could test.**
   It never decodes a 4-bit corruption silently to a wrong codeword [Lean]. The 4095 other
   optimal extensions of \(G_{23}\) all do [Exp, phase 1]. Any design that corrects all
   3-bit corruptions and needs fewer than 6 clarification labels **must** fail silently on
   some 4-bit corruption [Lean].
3. **Interactive clarification ("mirror") cost: the only formally open gap, and no
   construction closed it.** Floor 4 labels for any design [Lean], Golay needs exactly 6
   [Lean]. Linear tabu search (13 runs) and non-linear simulated annealing over all \(2^{24}\)
   received words (4 runs) never produced a design whose worst list is below 6 [Exp].
   Floating LP relaxations cannot rule out 4 or 5 [LP]. Designs that *shrink* the ambiguous
   region exist, but the ambiguity then concentrates into larger lists (up to 10–11) [Exp].
4. **Non-interactive clarification (a tag computed by the sender, without knowing the error):
   new, proved result.** For Golay a tag that resolves every corruption of weight \(\le 4\)
   needs **at least 86 labels** (more than 6 bits), and an explicit **linear 7-bit tag**
   suffices [Lean]. This is far more than the 3 bits quoted in the design spec. Those 3 bits
   are only achievable when the label may depend on the corruption (the interactive model).
   A "tag on demand" protocol that sends the 7 bits only when the receiver is unsure is proved
   correct [Lean].
5. **Soft decisions / the Leech layer: where a different design genuinely wins, and Golay
   still comes out best of what was tested.** In a Monte-Carlo AWGN test Golay with soft
   maximum-likelihood decoding beat the other designed codes and gained about 2 dB over hard
   decoding [Exp]. The Leech lattice built on the Golay carrier is now formalised: it is a
   lattice, its minimal norm is 4 (32 in the integral scaling), and it has **exactly 196,560
   minimal vectors** [Lean].

**Bottom line.** In the regime the GLM currently uses (24-bit hard-decision symbols, 12-bit
payload, bounded bit-flip corruption), an "optimal substrate" *can* be stated precisely and it
*is* Golay. Phase 2 found no design that improves any measured axis without losing on another.
The real design freedom is outside that regime: in **how clarification is delivered**
(interactive 3 bits vs non-interactive 7 bits), in **soft information** (Leech), and in
**block length / rate**. Those are the directions to design in, and the report gives the
boundaries for each.

---

## 1. What "optimal" can mean: the axes

A substrate here is a set \(C\subseteq\mathbb F_2^{24}\) of \(4096\) codewords plus a decoder
\(D\) (the tuple \(S=(X,E,T,K,c,D)\) of the design spec). The axes used in this study:

| Axis | Measured as | Golay value | Best possible (any design) |
|---|---|---|---|
| A. Correct decoding, BSC(\(p\)) | success probability | equals the universal bound | **Golay** [Lean] |
| B. Guaranteed correction radius | all weight \(\le t\) corrected | \(t=3\) | \(t=3\); \(t=4\) impossible [Lean] |
| C. Ambiguous region (words decoded at distance \(\ge4\)) | count | \(4096\cdot1771\) | \(\ge 4096\cdot1771\) [Lean] |
| D. Silent weight-4 miscorrections | count of 10,626 | **0** [Lean] | 0 |
| E. Interactive clarification labels \(K\) | worst case | 6 [Lean] | \(\ge 4\) [Lean]; 4–5 open |
| F. Non-interactive tag labels | worst case | between 86 and 128 [Lean] | \(\ge 8\) [Lean, phase 4: `tag_needs_eight_labels`] |
| G. Soft-decision block error (AWGN) | Monte-Carlo | best of the tested codes [Exp] | unknown in this study |
| H. Lattice structure (Euclidean layer) | min norm, kissing number | 4 and 196,560 [Lean] | densest known 24-dim packing (literature) |

The design spec's own cost axes (storage, ops per decode) are implementation properties, not
substrate properties, and were measured there (Table 1 of `DesignSpec_v1.pdf`). They are not
repeated here.

## 2. How the design spec's claims now stand

`DesignSpec_v1.pdf` states that "no [FORMAL] (proof-assistant) claim is made anywhere in this
project". Several of its guarantees are now formal:

| Spec item | Statement | Status now |
|---|---|---|
| O1 (T2, K3) | unique recovery of every \(\le3\)-bit corruption, optimal | [Lean] `golay_corrects_weight_le3`, `golay_optimal` |
| O2 (T2, K4) | unique recovery impossible for **every** system; each weight-4 coset is a sextet of 6 | [Lean] `no_substrate_corrects_all_weight4`, `card_golaySextet`, `golaySextet_disjoint`, `golaySextet_cover`, `golay_candidates_card` |
| O3 (T1) | any \(\le7\) erasures complete uniquely | [Lean] `golay_erasure_unique` (the \(k=8\) octad count is not formalised) |
| O4 (T3, parity) | 3 bits, optimal | [Lean] for the side-information model: `golay_side_info_needs_six`, `golay_side_info_six_suffice`. **Caveat (new):** if the label must be computed from the codeword alone, 3 bits is impossible; see §5 |
| O5 (T3, reveals) | worst case 5 reveals | not formalised (checked by reading in the phase-1 audit) |
| §3, sextet structure | pairwise unions of tetrads are octads; octads form \(S(5,8,24)\) | [Lean] `steiner_5_8_24` (every 5-set lies in exactly one octad) |
| §4, symmetry | \(\lvert M_{24}\rvert = 311{,}351{,}040\) "literature value" | **Incorrect.** The order of \(M_{24}\) is \(244{,}823{,}040\) (the void-complex script in the same folder uses the correct value). Recorded in the audit addendum; corrected text in `DesignSpec_v1-section4-corrected.md` |

## 3. Experiment 1: equally optimal designs differ only in failure mode (phase 1, recap)

All 4096 one-bit extensions of the perfect \([23,12,7]\) code (`golay23_perfect`
[Lean]) are quasi-perfect and therefore tie with Golay on axis A. They differ on axis D:
\(G_{24}\) has 0 silent weight-4 miscorrections and the others have 2695 to 8855
(`experiments/phase1-explorations/extension_family_output.txt`) [Exp]. None of them improves
axis E (all have worst list 6).

## 4. Experiment 2: designing a cheaper mirror (axis E)

**Target.** A 4096-word code in which every received word has at most 5 (ideally 4) codewords
within distance 4. For a linear code this is "every coset contains at most 5 words of weight
\(\le4\)". This is the number of clarification labels the mirror needs.

**Proved constraints going in** [Lean, `Mirror.lean`]: average list size is
\(12951/4096\approx 3.16\), so the worst case is \(\ge 4\) for every design
(`side_info_floor_universal`); any design with minimum distance 8 needs 6
(`side_info_needs_six_of_dist8`); and any design that corrects all 3-bit corruptions with
fewer than 6 labels silently miscorrects some 4-bit corruption (`silent_or_six_labels`).

### 4.1 Linear codes: tabu search (`linear_tabu.c`) [Exp]

Search space: parity-check matrices \(H=[A\mid I_{12}]\) (all systematic \([24,12]\) codes).
Objective: penalise every syndrome whose coset holds more than 5 words of weight \(\le4\).
13 runs (seeds 1–6, 11–14, 21–23; logs `experiments/design/logs/lt*_*.log`).

| Outcome | Value |
|---|---|
| Worst list size reached | **6 in every run** (never 5) |
| Fewest cosets at the worst size | 6 cosets (4 of the 13 runs, all with the same histogram) |
| List-size histogram of that best design (cosets with 0,1,…,6 low-weight words) | 19, 212, 756, 1510, 1304, 289, 6 |
| Golay, for comparison | 2325 cosets with 1, 1771 cosets with 6 |
| Minimum distance of the found designs | 3 to 5 (so they no longer correct all 3-bit corruptions) |

So linear search can make 6-way ambiguity **rare** (6 cosets instead of 1771). The cost is
axis B: minimum distance at most 5, so some 3-bit corruptions are no longer corrected and,
by the trade-off theorem, silent errors appear. The 19 cosets with *no* word of weight
\(\le 4\) are received words farther than 4 from every codeword. Golay has none of those.

### 4.2 Non-linear codes: simulated annealing on the whole space (`nonlinear_sa.c`) [Exp]

Search space: arbitrary 4096-word subsets of \(\mathbb F_2^{24}\). The program keeps the
exact list size \(N(y)=\lvert C\cap B(y,4)\rvert\) for **all** \(2^{24}\) received words and
penalises \(N(y)>5\). Four runs of 1500 CPU-seconds each (three from random codes, one from
Golay; logs `experiments/design/logs/nl_*.log`).

| Run | Start | Received words with \(N\ge6\) | Worst \(N\) |
|---|---|---|---|
| Golay itself | — | 7,254,016 (all of them with \(N=6\)) | 6 |
| 1 | random | 697,109 | 11 |
| 2 | random | 681,645 | 11 |
| 3 | random | 684,170 | 11 |
| 4 | Golay | 620,340 | 10 |

Starting from Golay, the annealer cut the number of 6-or-more-way-ambiguous received words by a
factor of about 12, but only by creating words with 7–10 candidates. **No non-linear design
with worst list \(\le5\) was found.** The ambiguity can be redistributed but not removed.
This is the volume picture of phase 1 at work: the 43 % of space that must be decoded at
distance \(\ge4\) has to go somewhere.

### 4.3 Can linear programming settle it? [LP]

* Delsarte LP on the distance distribution, second-moment form (`lp_scout.py`): the worst list
  must be \(\ge 3.39\), i.e. \(\ge4\). This is the proved floor and nothing more. With minimum
  distance \(\ge8\) the bound jumps to \(5.10\), i.e. \(\ge6\), matching the proved theorem.
* Point-type LP (`lp_types.py`: received-word types, pair counts, Delsarte inequalities):
  feasible for worst list 4 and 5 whenever the minimum distance is \(\le7\), infeasible for
  minimum distance \(\ge8\) (`logs/lp_types.out`). So these LP relaxations **cannot** decide
  whether 4 or 5 labels are achievable. A stronger method (semidefinite / Schrijver-type
  bounds, or an exhaustive structured search) would be needed.

*Update (phase 3, `03-cheaper-mirror-study.md`):* a substrate with a **five-label** mirror now
exists and is certified in Lean (`mirror5_five_labels_suffice`). It has minimum distance 5, and
its mirror must be consulted after every single bit flip. Every design with \(\le5\) labels
must consult the mirror after some corruption of weight \(\le3\)
(`cheap_mirror_forces_early_ambiguity`). Four labels remain open.

**Verdict on axis E (as of phase 2).** Still open. All evidence points to 6 being the practical minimum for any
design that keeps Golay's guarantees, and the trade-off theorem proves that a cheaper mirror
costs silent errors. For the GLM, which values "never silently wrong", that makes Golay the
right choice on this axis too.

## 5. Experiment 3: what if the sender supplies the clarification? (axis F, new theorems)

The phase-1 mirror model lets the clarifying observation depend on the corruption (a reveal,
or a label from someone who knows which branch happened). In a GLM exchange the **sender knows
the codeword but not the corruption**. The natural design is a short *tag* \(\tau(c)\) sent
alongside (or on request). `RequestProject/GLM/Tag.lean` settles what this costs [Lean]:

| Result | Lean name |
|---|---|
| For any code, length, radius \(r\): a tag lets the receiver correct every corruption of weight \(\le r\) **iff** it gives different labels to any two codewords at distance \(\le 2r\) | `tagCorrects_iff` |
| Plotkin-type bound: words pairwise at distance \(\ge d\) agreeing outside \(T\) satisfy \(\lvert S\rvert\cdot2d\le\lvert S\rvert\lvert T\rvert+2d\) | `plotkin_on` |
| At most 48 words of length 24 are pairwise at distance \(\ge12\) | `card_le_48_of_dist_ge_12` |
| **Golay: every resolving tag needs at least 86 labels** (more than 6 bits) | `golay_tag_lower` |
| **An explicit linear 7-bit tag resolves every corruption of weight \(\le4\)** | `golay_tag_upper` (masks in `golayTagMask`) |
| Tag-on-demand protocol: decode; if within distance 3 accept (never wrong for weight \(\le4\)); otherwise request the 7-bit tag and recover exactly | `golay_on_demand` |

Why 86: Golay distances are 0, 8, 12, 16, 24, so a tag class must avoid distance 8, i.e. be
pairwise at distance \(\ge12\). Such a class has at most 48 words, and \(4096/48>85\).

**Design consequences.**

* The spec's "3 bits" for clarification (O4) is correct only for corruption-dependent labels.
  For a sender-side tag the true cost for Golay is **7 bits** (6 is impossible; 7 is achieved).
* Because the receiver can tell when it is unsure (Golay is never silent at weight 4), the
  7 bits only need to be sent for the ambiguous fraction of traffic. At bit-flip probability
  \(p\) that fraction is about \(\binom{24}{4}p^4 = 10626\,p^4\) per symbol to leading order
  (every 4-bit corruption is flagged; heavier corruptions contribute at order \(p^5\)).
* *Can a different substrate have a cheaper tag?* Any code's tag classes must have pairwise
  distance \(\ge 9\), and the Delsarte LP bound \(A(24,9)\le 551\) (`lp_A.py`) [LP; *proved in
  phase 4 as `card_le_551_of_dist_ge_9` / `tag_needs_eight_labels`*] gives
  \(\ge 4096/551\), i.e. \(\ge 8\) labels (3 bits) for **any** design. A design reaching
  that would have to split into a handful of distance-9 pieces, which conflicts with
  keeping 4096 words at distance 8. A directed search (`tag_design.py`) did not finish within
  its time limit, so this axis is **unresolved** between 8 labels (LP) and Golay's 86–128
  labels (proved). For *linear* tags on Golay, 7 bits is optimal because a linear tag's
  kernel is a subcode with minimum weight \(\ge12\), which has at most 48 words, so dimension
  at most 5 (by `card_le_48_of_dist_ge_12`).

## 6. Experiment 4: soft decisions and the Leech layer (axes G, H)

### 6.1 Monte-Carlo comparison on the AWGN channel (`awgn_ml.c`) [Exp]

BPSK, 4096-codeword exhaustive soft maximum-likelihood decoding versus hard minimum-distance
decoding. \(10^5\) trials per point (`awgn_results.txt`). Block error rates:

| Code | soft @4 dB | hard @4 dB | soft @6 dB | hard @6 dB |
|---|---|---|---|---|
| Golay \(G_{24}\) | \(1.9\times10^{-3}\) | \(3.9\times10^{-2}\) | \(1.0\times10^{-5}\) | \(1.7\times10^{-3}\) |
| \(G_{23}\) + dead bit | \(3.5\times10^{-3}\) | \(3.9\times10^{-2}\) | \(3\times10^{-5}\) | \(1.8\times10^{-3}\) |
| best tabu design (§4.1) | \(4.4\times10^{-3}\) | \(5.3\times10^{-2}\) | \(5\times10^{-5}\) | \(3.9\times10^{-3}\) |
| random \([24,12]\) | \(8.1\times10^{-3}\) | \(7.8\times10^{-2}\) | \(2.2\times10^{-4}\) | \(8.9\times10^{-3}\) |

The ordering is the same as in the hard-decision theory. Soft decoding is worth roughly 2 dB
at these error rates. The counts at 6 dB are small (1–22 errors), so those entries are rough.
**This is the strongest practical lever found in the study:** if the GLM front end can supply
confidence values instead of bits, keeping the Golay code and switching to soft decoding gains
more than any change of code found here.

### 6.2 The Leech lattice on the Golay carrier [Lean]

Ported from the GLM repository (`GLM/Shortcut/Leech.lean`) and completed here:

| Result | Lean name | File |
|---|---|---|
| Leech vectors (standard Golay construction, integral scaling): every nonzero one has norm \(\ge32\) | `leech_min_norm` | `Leech.lean` |
| They form an additive subgroup of \(\mathbb Z^{24}\) | `leechLattice` | `Leech.lean` |
| Classification: a Leech vector has norm 32 **iff** it has shape \((\pm4,\pm4,0^{22})\), \((\pm2)^8\) on an octad with an even number of minus signs, or \((\mp3,\pm1^{23})\) from a Golay codeword | `mem_leechMinimal_iff` | `LeechKissing.lean` |
| Counts \(1104\), \(97152\), \(98304\) | `card_parA_image`, `card_parB_image`, `card_parC_image` | `LeechKissing.lean` |
| **Kissing number: exactly 196,560 Leech vectors of minimal norm** | `leech_kissing`, `leech_kissing_number` | `LeechKissing.lean` |
| Octads form the Steiner system \(S(5,8,24)\); puncturing gives the perfect \([23,12,7]\) code | `steiner_5_8_24`, `golay23_perfect` | `Steiner.lean` |

In `golay_leech_certify.py` (Part 7) the count 196,560 came from exhibiting that many vectors
and appealing to the theta series and the uniqueness of the Leech lattice to exclude any
others. Here the classification is proved directly from the definition, so no appeal to
outside results is needed.

What this means for design: at the Euclidean layer the Golay–Leech pairing is already the
known optimum (the Leech lattice is the densest 24-dimensional lattice packing, a published
theorem not re-proved here). Every point has exactly 196,560 nearest neighbours, which is the
Euclidean counterpart of the 6-way sextet ambiguity. **A soft-decision GLM inherits a
substrate that is already optimal in that regime.** Phase 2 found nothing to design there.

## 7. Where the boundaries are, and why

| Boundary | Why it is there | Status |
|---|---|---|
| No 4096-word code corrects every 4-bit corruption | \(4096\cdot V(24,4) > 2^{24}\) (volume) | [Lean] |
| At most 1/6 of 4-bit corruptions resolvable once all 3-bit ones are | \(10626 = 6\cdot1771\) | [Lean] |
| Mirror below 6 labels forces silent errors | counting inside a radius-4 ball | [Lean] |
| Mirror below 4 labels impossible | average list \(12951/4096>3\) | [Lean] |
| Mirror at 4 or 5 labels | — | open; searches and LP scouts did not settle it |
| Golay sender-side tag \(\ge 86\) labels; 128 achieved | Plotkin bound on distance-12 classes | [Lean] |
| Any sender-side tag \(\ge8\) labels | \(A(24,9)\le551\) | [Lean, phase 4: `card_le_551_of_dist_ge_9`] |
| Soft decoding: ~2 dB gain at the same code | Euclidean vs Hamming geometry | [Exp] |
| Leech: 196,560 nearest neighbours, minimal norm 4 | Golay construction | [Lean] |
| Longer blocks / other rates | the theorems compare equal length and size only | outside scope |

## 8. Recommendations for the GLM

1. **Keep \(G_{24}\) as the 24-bit substrate.** No design found or provable improves on it in
   the hard-decision regime, and its failure mode (always flagged, sextet-structured) is the
   best possible for a mirror layer.
2. **Choose the clarification channel deliberately.**
   * If the mirror can *ask* (reveal coordinates, or receive a corruption-aware label):
     budget **3 bits** per ambiguous symbol, which is optimal for Golay.
   * If clarification must come from the sender without knowledge of the error: budget
     **7 bits**, sent **on demand** only for symbols flagged ambiguous. Use the proved
     masks in `Tag.lean` (`golayTagMask`).
3. **Treat the negative space as an information interface, not a second lattice.** The
   experiments show that redistributing ambiguity (designing a "different negative space")
   only trades many 6-way lists for fewer, larger ones.
4. **If the front end can supply soft confidences, switch to soft decoding / the Leech
   layer.** This was the largest gain measured.
5. **Open problem worth a dedicated attempt:** a 4096-word length-24 code whose radius-4
   lists are all \(\le5\). It would need semidefinite bounds or structured exhaustive
   search. Even if it exists, it must accept silent 4-bit errors (proved).

## 9. Reproducing

```
lake build                       # all Lean files; no sorry
cd experiments/design
gcc -O2 -o linear_tabu linear_tabu.c && ./linear_tabu SEED 5 SECONDS [MODE]
gcc -O2 -o nonlinear_sa nonlinear_sa.c && ./nonlinear_sa SEED 5 SECONDS [INIT]   # needs ~16 MB RAM
gcc -O2 -o awgn_ml awgn_ml.c -lm && ./awgn_ml awgn_codes.txt 100000 1
python3 lp_scout.py; python3 lp_types.py; python3 lp_A.py      # need scipy, numpy
```

See `experiments/README.md` for a description of every script and log.
