# Is the Golay–Leech substrate optimal for the GLM, and can a better one be designed?

> **Current status (consolidation).** This is a historical phase report. The consolidated and
> current record is `glm_package/README.md`. Two statements below have since been overtaken.
> (1) §0 Q3 and §4: a design with a **five-label** mirror now exists (`mirror5_five_labels_suffice`,
> report 03), so the open question is only whether **four** labels are possible. (2) §7 item 5: the
> census scripts were supplied and reproduce CP-RE16 (audit addendum §7).

*Study report, 2026-10-11. Companion files: `SOURCE-MATERIAL-AUDIT.md` (audit of the uploaded
folder), `RequestProject/GLM/*.lean` (machine-checked proofs), `experiments/phase1-explorations/` (exploratory
computations, **not** formally verified).*

> **Phase-2 note (2026-10-12).** The design follow-up — attempts to construct a better
> substrate, sender-side tags, soft decoding and the Leech kissing number — is in
> `02-designed-substrate-study.md`. The census scripts mentioned in §7 have since been supplied
> and reproduce CP-RE16 (audit addendum §7).

## 0. Short answers

**Q1. Is the Golay substrate optimal?** Yes, within its regime, and this is now a theorem.
For 24-bit symbols carrying 12 bits (4096 codewords) under independent bit flips (the binary
symmetric channel with flip probability \(p \le 1/2\)), **no substrate (linear or not) with
any decoder** has a higher probability of decoding correctly than \(G_{24}\) with its syndrome
decoder (`GLM.golay_optimal`).

**Q2. Where is the boundary, and why?** The boundary comes from counting volume, not from
anything special about Golay. A 24-bit space has \(2^{24}\) points. 4096 codewords, each with
a radius-3 ball of 2325 points, use up 9,523,200 of them. The remaining \(4096\cdot 1771\) points
(43.24 %) must be decoded at distance \(\ge 4\) **by every design**
(`GLM.negative_space_floor`). In particular:

* no 4096-word design corrects every 4-bit corruption (`no_substrate_corrects_all_weight4`);
* a design that corrects all 3-bit corruptions can correct at most **one sixth** of the 4-bit
  ones, because \(10626 = 6\cdot 1771\) (`weight4_resolvable_le`);
* unique 4-bit correction needs at most 1295 codewords, i.e. at most about 10.3 bits per
  24-bit symbol (`card_le_of_corrects_weight4`).

Golay reaches every one of these limits exactly. It corrects all of weight \(\le 3\), decodes
every word within distance 4, and gets exactly one sixth of the weight-4 events right. That
is also where the **6** in "six-way ambiguity" comes from: it is the volume ratio
\(\binom{24}{4}/(2^{12}-V(24,3))\).

**Q3. Can a better substrate be designed?**

* *On correct-decoding probability in this regime:* **no.** Golay ties with every
  *quasi-perfect* design (`successProb_eq_qpBound_of_quasiPerfect`), and nothing exceeds that
  bound.
* *On how it fails:* Golay is extreme in the useful direction. A weight-4 corruption is
  **never** silently decoded to a wrong codeword; every such failure is flagged and passed to
  the negative-space layer (`golay_no_silent_weight4`). In an exploratory scan of the 4095 other
  one-bit extensions of the \([23,12,7]\) code, which tie with Golay on success probability,
  every one silently miscorrects between 2695 and 8855 of the 10626 weight-4 patterns (§5.1).
* *On the paired system (substrate + negative-space "mirror"):* this is the one place where
  room is formally left. Golay needs exactly 6 clarification labels (3 bits), necessary and
  sufficient. The proven floor for *any* 24/12 design is 4 labels (2 bits). A design that
  needs fewer than 6 labels **must accept silent weight-4 errors** (`silent_or_six_labels`).
  Whether such a design reaches 4 or 5 at all is **open**. Exploratory searches over linear
  codes never got below 6 (§5.2).
* *Outside the regime* (soft information, longer blocks, other rates, erasure-dominated or
  bursty noise) the optimality theorem does not apply, and other designs can do better.
  §6 lists where.

## 1. What was formalised

Everything below compiles in Lean 4 / Mathlib with no `sorry`. The concrete finite facts
about \(G_{24}\) are checked with `native_decide`, so they rely on Lean's compiler being
trusted (the axioms are the standard `propext`, `Classical.choice`, `Quot.sound` plus
`Lean.ofReduceBool` / `Lean.trustCompiler`).

### 1.1 Universal limits: any code, any decoder (`RequestProject/GLM/Bounds.lean`)

| Result | Lean name |
|---|---|
| Hamming sphere of radius \(i\) has \(\binom{n}{i}\) points | `card_sphere`, `card_ball` |
| **BSC bound:** for every code, every decoder, \(p\le 1/2\), threshold \(t<n\): success probability \(\le\) `qpBound n |C| t p` | `successProb_le_qpBound` |
| **Design criterion:** a decoder that always outputs a codeword, corrects all weight \(\le t\), and decodes within distance \(t+1\) has success probability **equal** to that bound | `successProb_eq_qpBound_of_quasiPerfect` |
| Sphere packing for decoders: correcting all weight \(\le t\) forces \(\lvert C\rvert\cdot V(n,t)\le 2^n\) | `card_mul_ballVol_le_of_corrects` |
| Negative-space floor: at most \(\lvert C\rvert\cdot V(n,t)\) words are decoded within distance \(t\) | `card_near_le` |
| Next-shell ceiling: if all weight \(\le t\) are corrected, at most \(2^n-\lvert C\rvert V(n,t)\) weight-\((t{+}1)\) events are | `card_corrected_next_shell_le` |
| Clarification floor: with a side observation of \(K\) values about the corruption, correcting all weight \(\le r\) needs \(\lvert C\rvert\cdot V(n,r)\le 2^n K\) | `card_mul_ballVol_le_side_info` |

Here `successProb C D p` is the probability that a uniformly chosen codeword, sent through
the binary symmetric channel and decoded by `D`, comes back correctly, and
\[ \texttt{qpBound}(n,M,t,p) = \frac{M\sum_{i\le t}\binom{n}{i}(w_i-w_{t+1}) + 2^n w_{t+1}}{M}, \qquad w_i = p^i(1-p)^{n-i}. \]

### 1.2 The Golay substrate (`Golay.lean`, `GolayOptimal.lean`)

| Result | Lean name |
|---|---|
| 4096 codewords; weight enumerator \(1+759z^8+2576z^{12}+759z^{16}+z^{24}\); minimum weight 8; self-orthogonal generator; code = kernel of syndrome | `card_golayCode`, `golay_weight_enumerator`, `golay_min_weight`, `golayRow_dot_golayRow`, `mem_golayCode_iff` |
| Coset-leader census \(1, 24, 276, 2024, 1771\); covering radius 4 | `golayLeader_wt_count`, `golay_dist_le_four` |
| Exact success probability \(w_0+24w_1+276w_2+2024w_3+1771w_4\) | `golay_successProb` |
| **Optimality** among all 4096-word length-24 substrates and decoders, all \(p\le 1/2\) | `golay_optimal` |
| Corrects every corruption of weight \(\le 3\); completes any 7 erasures | `golay_corrects_weight_le3`, `golay_erasure_unique` |
| No 4096-word substrate corrects all weight-4 corruptions | `no_substrate_corrects_all_weight4` |
| One-sixth ceiling for weight-4 events; Golay attains it exactly | `weight4_resolvable_le`, `golay_weight4_resolved` |
| Negative-space floor \(4096\cdot1771\) words for every design | `negative_space_floor` |
| Rate boundaries: \(\le 1295\) words for 4-bit correction, \(\le 7216\) for 3-bit | `card_le_of_corrects_weight4`, `card_le_of_corrects_weight3` |

### 1.3 The negative space and the mirror (`Mirror.lean`)

| Result | Lean name |
|---|---|
| Every minimum-weight-4 coset holds **exactly six** weight-4 words, pairwise disjoint, covering all 24 coordinates (a sextet) | `card_golaySextet`, `golaySextet_disjoint`, `golaySextet_cover` |
| After a weight-4 corruption, exactly 6 codewords lie within distance 4 of the received word | `golay_candidates_card` |
| After a weight-4 corruption, **no** codeword lies within distance 3 (no silent miscorrection) | `golay_no_silent_weight4` |
| Codeword parity questions are syndrome functions, so they give zero branch information (generalised Lemma EIO) | `dot_golayEncode`, `codeword_parity_constant_on_coset` |
| Universal clarification floor: \(K\ge 4\) labels (2 bits) for any 24/12 design | `side_info_floor_universal` |
| Golay: \(K\ge 6\) necessary, \(K=6\) sufficient (3 bits) | `golay_side_info_needs_six`, `golay_side_info_six_suffice` |
| Any design with minimum distance 8 needs \(K\ge6\) | `side_info_needs_six_of_dist8` |
| **Trade-off:** any design that corrects all weight \(\le3\) either silently miscorrects some weight-4 corruption or needs \(K\ge 6\) | `silent_or_six_labels` |

The sextet theorem is proved by counting, not by enumeration. There are 10626 weight-4
words. Minimum distance 8 forces the weight-4 words in one coset to have disjoint supports,
so a coset holds at most \(24/4 = 6\) of them. There are only 1771 such cosets, and
\(6\cdot1771 = 10626\), so every one of them holds exactly six.

## 2. Why Golay is optimal: the volume picture

Think of the 24-bit space as \(2^{24}\) cells and the 4096 codewords as owners. On the binary
symmetric channel a received word at distance \(i\) from its owner has probability weight
\(w_i\), and \(w_0>w_1>\dots\) when \(p<1/2\). So the best possible design gives each owner
the cells closest to it first. Each owner can hold at most \(\binom{24}{i}\) cells at
distance \(i\). Filling greedily gives each owner 1, 24, 276 and 2024 cells at distances
0–3 (2325 in all), and the leftover \(2^{24}/4096 - 2325 = 1771\) cells per owner must sit at
distance at least 4. `successProb_le_qpBound` is the formal version of this argument, for
every length and code size. Golay's decoding regions are *exactly* the greedy filling: full
radius-3 balls plus 1771 cells at distance exactly 4. So it meets the bound with equality.

Three consequences matter for the GLM:

1. **The negative space is a property of the parameters (24, 12), not of Golay.** Any
   substrate you design at these parameters has at least the same 43.24 % negative space.
   Golay makes it as *shallow* as possible: everything is at distance 4, nothing deeper.
2. **Golay is not the only optimal design.** Any quasi-perfect decoder ties with it. The
   criterion theorem tells you exactly what a competing design has to satisfy.
3. **The ambiguity is the price of rate.** With 12 bits per 24-bit symbol you cannot
   uniquely correct 4 flips (that needs \(\le 1295\) codewords). Each further message bit
   costs correction power, and these bounds say exactly how much.

## 3. The negative space as its own layer: what it can and cannot do

The idea in the source of a second "mirror" substrate that catches what falls off the Golay
network fits the formal picture as follows.

* **Structure (proved).** The negative space is the union of 1771 cosets. Each one carries a
  sextet: six disjoint tetrads tiling the 24 coordinates. A weight-4 event always yields this
  structured, exhaustive list of exactly six candidates, and never a silent wrong answer.
* **Limitation (proved).** No function of the received word can pick the branch. Everything
  the receiver can compute depends only on the received word, and that word is identical for
  all six branches. Even "natural" parity questions along codewords reduce to the syndrome
  (`dot_golayEncode`). The negative space therefore **cannot error-correct on its own**; it is
  an *interface for new information*.
* **Exact information price (proved).** For Golay, resolving every weight-\(\le4\) event
  takes a side observation with exactly 6 possible values: 3 bits are necessary and
  sufficient. The 3-bit parity protocol in the source (Arm A) is therefore optimal for
  Golay. For the 24/12 problem in general, the floor is 4 values (2 bits).
* **Relation to the Leech lattice (literature, not formalised here).** In the Euclidean
  picture the corresponding "negative space" is the set of deep holes of \(\Lambda_{24}\)
  (covering radius \(\sqrt2\) times the packing radius; 23 deep-hole types corresponding to
  the Niemeier lattices; Conway–Sloane, *SPLAG*, ch. 23). The source's void-complex work
  maps some sextet cosets onto half-lattice deep-hole classes (claim VP-M2). That is a
  correspondence between structures, not a decoding mechanism, and the formal results above
  confirm that any recovery has to come from the side observation.

**Design reading.** The paired system "Golay + sextet mirror + 3-bit clarification" is the
right architecture in this regime. The primary layer is optimal (§1.2), its failures are all
flagged (`golay_no_silent_weight4`), the candidate list is complete and minimal (exactly six
candidates, and by the one-sixth ceiling no 3-error-correcting design does better on
average), and the clarification cost is exactly Golay's floor.

## 4. Can the paired system be beaten? (the open gap)

The only formal slack is **4 labels (universal floor) versus 6 (Golay)**. A design that
needed only 4 or 5 labels would ask fewer clarification questions, about 2 bits instead of 3.
What is known:

* For **linear** codes with syndrome-dependent questions, the number of labels needed equals
  the maximum, over cosets, of the number of words of weight \(\le4\) in the coset. The
  average is \(12951/4096\approx3.16\), which is where the floor of 4 comes from.
* **Any such design must give up something Golay has (proved).** For every 4096-word
  length-24 substrate, linear or not, whose decoder corrects all corruptions of weight
  \(\le 3\): either some weight-4 corruption is *silently* decoded to a different codeword,
  or every clarification layer needs at least 6 labels (`silent_or_six_labels`). In
  particular, every minimum-distance-8 design needs at least 6 labels
  (`side_info_needs_six_of_dist8`). So a cheaper mirror has to give up Golay's
  "never silent" guarantee.
* **Exploratory evidence (not verified):** a simulated-annealing search over linear
  \([24,12]\) codes minimising that maximum (4 runs × 200 restarts, `experiments/phase1-explorations/`) always
  stalled at **6**, with minimum distance 5. No design with 4 or 5 labels was found.

This is a concrete, well-posed open problem for the study: *does any 4096-word length-24
code have at most 5 words of weight \(\le4\) in every coset (or, for non-linear codes, in
every radius-4 ball)?*

## 5. Designed alternatives that were explored

### 5.1 Equally optimal designs: the 4096 extensions of \(G_{23}\) *(exploratory)*

Take the perfect \([23,12,7]\) Golay code and append a 24th bit computed as an arbitrary
linear function of the message (4096 choices; one of them is the parity bit, giving
\(G_{24}\)). Every such code corrects all \(\le3\)-bit errors and has covering radius
\(\le4\) (the script confirms both). By the formal criterion
(`successProb_eq_qpBound_of_quasiPerfect`), **all of them tie with \(G_{24}\) on success
probability**. The criterion is proved; that these particular codes satisfy its hypotheses
was checked only by the exploratory script. `experiments/phase1-explorations/extension_family.py` measures how they differ:

| # codes | silent weight-4 miscorrections (of 10626) | max candidates per coset |
|---|---|---|
| 1 (\(G_{24}\)) | **0** | 6 |
| 23 | 2695 | 6 |
| 253 | 3920 | 6 |
| 1771 | 4375 | 6 |
| 1771 | 4480 | 6 |
| 253 | 4935 | 6 |
| 23 | 6160 | 6 |
| 1 (dead 24th bit) | 8855 | 6 |

So among equally optimal designs, \(G_{24}\) is the only one that never fails silently, and
none of them improves the clarification cost. This is the clearest quantitative answer to
"why Golay rather than some other optimal code": **it turns all of its residual error into
flagged, structured ambiguity**, which is exactly what a mirror layer needs.
(The zero-silent-error property of \(G_{24}\) is proved in Lean. The table itself is an
exploratory computation.)

### 5.2 Searching for a cheaper mirror *(exploratory)*

`experiments/phase1-explorations/coset_list_search.c` searched linear \([24,12]\) codes for a smaller maximum
coset list. See §4: no value below 6 was found.

### 5.3 Rate as a design knob (proved bounds)

| Codewords in 24 bits | What the volume bounds allow |
|---|---|
| \(\le 1295\) (≈10.3 bits) | unique 4-bit correction not excluded by volume |
| 1296 – 7216 | at most 3-bit unique correction (Golay's 4096 sits here) |
| > 7216 | not even all 3-bit corruptions can be corrected |

These are necessary conditions only. They do not claim that codes reaching them exist.

## 6. Where Golay stops being optimal (boundaries of the theorem)

The optimality theorem has explicit assumptions. Each one marks a boundary where a different
design can win:

1. **Hard decisions on independent bit flips.** If the GLM front end produces real-valued
   ("soft") evidence, the relevant object is the Euclidean **Leech lattice**, which is
   proved to give the densest sphere packing in 24 dimensions (Cohn–Kumar–Miller–Radchenko–
   Viazovska, 2017). Soft decoding of Golay/Leech is generally much stronger than the
   hard-decision regime analysed here. Nothing about that regime is formalised in this
   project.
2. **Block length 24.** The theorem compares substrates of the *same* length. Longer codes
   (concatenated, LDPC, polar) beat any 24-bit block code at the same rate as \(n\) grows.
   Golay's advantage is exactness, small fixed size and algebraic structure (the sextet
   interface), not asymptotic efficiency.
3. **Uniform message prior and symmetric noise.** With skewed priors over meanings, or
   asymmetric or bursty corruption, maximum-likelihood decoding and the optimal code change.
   The universal bound in `Bounds.lean` assumes neither, but the Golay optimality statement
   does.
4. **Rate 1/2.** At other rates the yardstick is the same `qpBound`. Golay-like optimality
   needs a (quasi-)perfect code at those parameters, and such codes are rare. Besides the
   repetition and Hamming codes, the \([23,12,7]\) Golay code is the only nontrivial perfect
   binary multiple-error-correcting code (Tietäväinen; van Lint).
5. **Erasures and byte-level symbols.** For completion tasks (T1), \(G_{24}\) completes any 7
   erasures (proved). Non-binary MDS codes (e.g. Reed–Solomon over bytes) can do more per
   symbol if the GLM's natural unit is a byte rather than a bit.

## 7. Recommendations for the GLM

1. **Keep \(G_{24}\) as the primary substrate** for 12-bit payloads in 24-bit symbols under
   bit-flip noise. Its optimality and its "no silent weight-4 failure" property are now
   proved, not just measured.
2. **Keep the sextet mirror, framed as an information interface.** It does not correct
   errors by itself; it turns every weight-4 failure into six structured candidates. Budget
   exactly 3 bits (6 labels) of clarification per ambiguous event, which is optimal for
   Golay.
3. **If clarification is expensive,** the open question in §4 is the place to look for a
   better design. Any such design must give up either "never silent at weight 4" or full
   3-bit correction (proved).
4. **If the GLM produces soft scores,** move the design comparison to the Euclidean (Leech)
   layer. The binary theorems here do not cover that regime.
5. **Source hygiene** (see the audit): name one canonical paper, restore the missing census
   scripts before relying on CP-RE16, and correct the "no randomness / no numpy" statement for
   `golay_leech_certify.py`.

## 8. Building and checking

```
lake build RequestProject.GLM.Bounds RequestProject.GLM.Golay \
           RequestProject.GLM.GolayOptimal RequestProject.GLM.Mirror
```

`Golay.lean` takes about two minutes because of the `native_decide` checks over all 4096
syndromes and messages. No file contains `sorry`, and no axiom is added.
