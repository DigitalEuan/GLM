# Summary of changes for run 35d3f577-6a72-4887-a643-826308512bf0
I've put together a self-contained package in `glm_package/` that records the study and is ready to take into the GLM. I also tidied up loose ends across the project. The full `lake build` passes with no `sorry`, no added axioms and no warnings. As before, the proofs that check the finite Golay and Leech facts use `native_decide`, so they also trust Lean's compiler.

**What's in `glm_package/`**
- **`README.md`, the study record.** It covers:
  - the setting and a one-page table of findings;
  - why Golay is optimal (the volume argument) and what the negative space is;
  - your "negative space as its own layer" idea. It cannot correct errors by itself, but it is an exact, structured interface for new information;
  - every alternative design that was tried, and its verdict;
  - where the limits are and why;
  - the recommended protocol (a Golay decoder with a mirror that switches on only when needed, plus soft resolution), with its cost per ambiguous event and what the GLM front end needs to supply;
  - the three open problems, stated precisely;
  - corrections to your source material, how to verify, and which published results are quoted rather than proved.

  Every claim is marked as proved in Lean, experimental, quoted from the literature, or a property of the reference implementation.
- **`THEOREMS.md`:** an index, by topic, of every machine-checked result, with its Lean name and file. A script confirmed that every Lean name cited in the package exists.
- **`glm_substrate.py`:** a reference implementation of the recommended protocol in plain Python with no dependencies. It covers encoding and decoding, the trigger, the sextet candidates, mirror labels (full, list and batched), the 7-bit sender tag, the soft certificate, the least-reliable-tetrad choice, the posterior gate, and a complete receiver. It uses the same generator, coset-leader order and tag masks as the Lean files. Checksums of its leader table and codeword list match the same values computed from the Lean definitions, so the proved guarantees apply to the objects it builds. The Python code itself is tested, not formally verified.
- **`test_glm_substrate.py`:** 12 tests that check the implementation against the proved facts. Most checks are exhaustive; the soft-decision ones use random samples with a fixed seed. Run `python3 test_glm_substrate.py` inside `glm_package/`; all pass in a few seconds.

**Tidying**
- The top-level `README.md` now points to the package first.
- Each phase report in `reports/` (01–05) opens with a note that it is history and the package is current. Report 01's note also flags its two statements that later work overtook: the five-label mirror now exists, and the census scripts were supplied.
- I fixed the four remaining linter warnings in `RequestProject/GLM/LeechKissing.lean` at their source. No theorem statement changed.
- Python cache files are now ignored by git.

Your source material is untouched apart from the two one-line \(|M_{24}|\) fixes made earlier. The Properties table still matches the project, so I made no changes there.

# Summary of changes for run 10bd29c6-1a29-4df4-a72f-18b7fde00447
Phase 5 is finished. Everything is committed, the full `lake build` passes, and there is no `sorry`. The only axioms are the standard ones plus those from `native_decide`, which the finite checks over Golay and Leech words use. The full write-up is in `reports/05-hpskl-free-space-and-open-items.md`.

**1. HPSKL (`source_material/HPSKL.txt`).** I treated it as a set of testable claims, and part of it can be made scientific.
- **A precise version works ("HPSKL v0").** The phase-space picture can be stated exactly: a codebook of quantum states, the overlaps between them, and the best possible chance of telling them apart.
- **Proved for Leech codebooks** (`GLM/HPSKLLeech.lean`): the overlaps between Leech-lattice codebook states can only take a few fixed values. Codebooks above a certain size are forced to contain large overlaps.
- **Proved discrimination limits** (`GLM/QuantumDiscrimination.lean`): an upper bound on the average chance of telling the states apart, including after depolarising noise. Noise does not change which states are each other's nearest neighbours: that pattern is exactly the geometric one.
- **Five qubits cannot carry a GLM symbol** (`GLM/HPSKLVerdict.lean`): the average success is at most \(1/128\).
- **Module I fails against simple baselines.** In numerical experiments (`experiments/hpskl/`, not formal proofs), the Module I construction did worse than simple product codebooks at sizes 16, 64 and 256.
- **What is useful for the GLM** is the classical residue: the ±1 (phase) form of the Golay code. I proved its overlap values, and that it is an optimal codebook of its size in the sense stated in `glm_phase_codebook_optimal`.

**2. Using the ambiguous space for free** (`GLM/SoftResolve.lean`). This now works, with one proved part and one simulated part.
- **Proved certificate:** if the received soft signal is within squared distance 8 of a codeword, that codeword is certainly the right answer, and 8 is the best possible radius.
- **Proved shortcut:** when a word sits at an ambiguous point, the best of the six candidate answers is the one that flips the four least reliable positions.
- **Proved safety rule:** if a free answer is accepted only when its posterior probability is at least \(1-\varepsilon\), wrong answers make up at most a fraction \(\varepsilon\) of accepted ones.
- **Simulation only** (`experiments/soft-free/`, not proofs): this gate cut requests for a mirror label by 59–99% at 3–6 dB with no rise in errors. The certificate alone rarely applies to these ambiguous events, so the gate does most of the work.

**3. The open items are not closed in general.**
- **Closed for one family** (`GLM/GolayExtMirror.lean`): take the [23,12,7] Golay code and add any of the 4096 possible linear 24th parity bits. Each of these codes has minimum distance at least 7, and each needs at least six mirror labels.
- **Why the general cases resist:** neither a third-order LP nor a Schrijver-type SDP rules out 4 labels for an arbitrary design, or 5 labels at distance 6 or 7. Both are feasible, though these are floating-point experiments, not proofs (`experiments/open-items/`). So bounds built from pairs and triples of codewords cannot settle either question; a proof would need a different kind of argument.

**Not formalised, quoted from the literature:** the kissing-number bound, mutually unbiased bases, the 11-design property and the Bures formula. All nine new theorem entries are marked proved in the Properties table; the definition entries stay open, as definitions always do.

# Summary of changes for run 073a6fd4-5367-4e35-a249-9f806abab036
All three parts are done. I closed two of the open items; the two hardest ones (4 labels, and 5 labels with distance ≥ 6) are still open. The trigger idea works, though not in the literal form "use the 5-label design only above 3 flips". What it does give is below. `lake build` succeeds with no `sorry` and no added axioms. As before, the finite checks use `native_decide`, so those proofs also trust Lean's compiler. The full write-up is `reports/04-triggered-mirror-and-open-items.md`.

**1. Protocol fix.** Line 91 of `Void-Complex_Protocol_v1.1.md` and line 95 of `census23/Void-Complex_Protocol_v1.2.md` now read "|M₂₄| = 244,823,040 … corrected from v1's 311,351,040 per the erratum above". No other line changed. The edit is logged in `reports/REORGANISATION-LOG.md`.

**2. Open items**
- **Closed: every sender-side tag needs at least 8 labels (3 bits)**, for any 4096-word design, linear or not (`tag_needs_eight_labels`, in `Delsarte.lean`). This was previously only a floating-point estimate. I proved the underlying bound from scratch, with an integer certificate: at most 551 words of length 24 can be pairwise at distance ≥ 9.
- **Closed, in a stronger form: the "reserved label" variant.** It is replaced by the list result in item 3 below, which is proved optimal.
- **Still open: a mirror with 4 labels for any design.** The earlier linear-programming checks show the standard bounds can't settle it, so it needs heavier methods (semidefinite bounds or a large exhaustive search).
- **Still open: 5 labels with minimum distance ≥ 6.** I ran six new searches, including block sizes not tried before. All stopped at 6. That is search evidence, not a proof.
- **Still open:** the exact sender-tag cost for Golay (between 86 and 128 labels), and whether any design gets below 86.

**3. The trigger and the ambiguous space** (`TriggeredMirror.lean`)

The 5-label count can't be switched on only when needed. It comes from a whole substrate, and the earlier proof shows any design with ≤ 5 labels is already ambiguous below 4 flips. So the trigger has to go on Golay, whose ambiguity starts exactly at the threshold. On that basis, the following is proved:
- **The trigger is exact and free.** It is read from the syndrome alone and fires on exactly 4096·1771 received words (43%). It never fires after ≤ 3 flips and always fires after 4. Whether it fires, and which sextet it names, depends only on the error, not on the message.
- **Geometry of the ambiguous space.** When it fires, the six candidates are the received word plus the six tetrads of one sextet, pairwise exactly 8 apart. So that space carries information about the noise, not the message.
- **Labels on demand, never silently wrong.** With \(K\) labels sent only when the trigger fires, the receiver always gets a list of at most \(\lceil 6/K\rceil\) codewords containing the true one, and no \(K\)-label scheme does better. For example, 2 bits on demand always leave at most 2 candidates.
- **Batching.** \(m\) triggered events need exactly \(6^m\) joint labels. That brings the cost per event towards \(\log_2 6 \approx 2.585\) bits (5 events fit in 13 bits).
- **Using the space for free.** With per-position reliabilities, the most likely candidate is the least reliable tetrad, so no label is needed at all.
- **Cost.** Even if the 5-label substrate is charged only 2 bits per mirror request and triggered Golay a full 3 bits per trigger, Golay uses fewer expected bits for every \(0 < p \le 1/4\).

Report 04 §3.8 turns this into a recommended protocol. The Properties table has 7 new entries (6 results, all marked proved, plus the trigger definition), and the earlier entries and reports point to the new results.

# Summary of changes for run 69a59e89-a875-47dc-8051-4ec5860edd99
I found a substrate whose mirror needs only **5 labels** and proved its properties in Lean. The catch is that it is worse for the GLM in practice: the mirror is needed after every single bit flip, and 5 labels still cost 3 bits per ambiguous event, the same as 6. Whether **4 labels** is possible is still open. I also wrote the corrected text for §4 of `DesignSpec_v1.pdf`.

Everything builds with `lake build`, with no `sorry` and no added axioms. All new claims use exact ℚ, 𝔽₂ or ℕ arithmetic, with no floats, randomness, rounding or numpy on any claim path. The finite checks use `native_decide`, so those proofs also trust Lean's compiler. The earlier phase-1 channel results are stated over real \(p\): that is exact mathematics, but not ℚ.

**What is now proved** (write-up: `reports/03-cheaper-mirror-study.md`)
- **A 5-label design exists** (`Mirror5.lean`). `mirror5Code` is an explicit linear code with 4096 words. A 5-label mirror resolves every corruption of up to 4 bits, and this code needs exactly 5. Its minimum distance is exactly 5.
- **Its cost.** Every single bit flip leaves at least 4 codewords within distance 4, so the receiver has to ask the mirror even after one flip.
  - The probability of having to ask is \(10626\,p^4(1-p)^{20}\) for Golay.
  - For the new code it is \(24p(1-p)^{23}+258p^2(1-p)^{22}+1910p^3(1-p)^{21}+10446p^4(1-p)^{20}\).
  - It is strictly higher for every \(0<p\le\tfrac12\), and more than 2000 times higher at \(p=\tfrac1{100}\) (`MirrorConsult.lean`).
- **This applies to any design** (`CheapMirror.lean`). If a mirror uses 5 or fewer labels, some corruption of 3 bits or fewer is already ambiguous. So among designs that never need the mirror below 4 bit flips, Golay's 6 labels is the minimum.
- **What is usable: fewer labels on Golay** (`GolayPartialMirror.lean`). With \(K\) labels you can fix at most a fraction \(K/6\) of the 4-bit corruptions, and every \(K\) from 1 to 6 reaches exactly that. Two bits fix exactly two thirds.
  - The mirror that reaches \(K/6\) decodes the remaining 4-bit corruptions to the wrong codeword.
  - Reserving one label for "unresolved" keeps those failures flagged. It fixes \((K-1)/6\) instead, but that variant is not formalised.

**What remains open**
- Whether any design, linear or not, works with 4 labels.
- Whether 5 labels are possible with minimum distance 6 or more, so that single bit flips are never ambiguous.
- Exhaustive integer-only enumerations of structured code families, plus fixed-seed searches, all stopped at 5 for the first question and at 6 for the second. These are search results, not proofs.

**Recommendation:** keep Golay with the 6-label mirror. If label bandwidth is the constraint, send fewer labels on Golay rather than switching to a different substrate.

**Corrected §4 text** (`reports/DesignSpec_v1-section4-corrected.md`)
- The file gives a drop-in replacement for §4 and a line-by-line diff. Only the order changes: \(M_{24}\) has order 244,823,040 = \(2^{10}\cdot3^3\cdot5\cdot7\cdot11\cdot23\).
- Your own design track already certifies this value: `void_complex.py`, and VP-D3 in `census_base.py`.
- I also proved claim (i) of §4 in Lean: the cyclic shift maps the Golay code onto itself (`GolaySymmetry.lean`). The order of \(M_{24}\) itself is not checked in Lean.
- The old figure 311,351,040 still appears in the body of `Void-Complex_Protocol_v1.1.md` (line 91) and `census23/Void-Complex_Protocol_v1.2.md` (line 95), even though both have the erratum header. The corrected lines are in the same file.

The search code and logs are in `experiments/mirror5/`. `README.md` and report 02 now point to the new material, and the results table has entries for the new theorems.

## Suggested follow-up

One more spot in your material: `Void-Complex_Protocol_v1.1.md` (line 91) and `census23/Void-Complex_Protocol_v1.2.md` (line 95) still give |M₂₄| as 311,351,040 in the description of map test M2, even though both files carry the erratum header. I can apply the one-line fix to both if you want.

# Summary of changes for run 5baa572e-0a33-401b-bc73-1012ac0e33a2
I reorganised the repository, placed and used your new files, brought the relevant Lean from the GLM repository into the project, and ran the substrate-design study. Everything builds with `lake build`, with no `sorry` and no added axioms. The finite Golay checks use `native_decide`, so those proofs also trust Lean's compiler.

**The answer:** for 24-bit hard-decision symbols carrying 12 bits with bounded bit-flip noise, the optimal substrate can be stated exactly, and it is Golay. I found no design that does better on one measure without doing worse on another. The real room for design is in how clarification is delivered, in soft decoding, and in block length or rate.

**1. Repository structure.** The top level is now `README.md`, `RequestProject/` (Lean), `reports/`, `experiments/` and `source_material/`. Every move, rename, duplicate removal and edit is listed in `reports/REORGANISATION-LOG.md`. Duplicates were only deleted after a checksum showed them byte-identical to the copy kept. `ARISTOTLE_SUMMARY.md` is unchanged. The phase-1 report and the audit now point to the new paths, and the audit has a new section for your added files.

**2. Your added files.**
- **Design spec:** `DesignSpec_v1.pdf` sets the framework for the phase-2 study. Its guarantees O1–O4 are now Lean theorems.
  - The spec gives the order of the Mathieu group \(M_{24}\) as 311,351,040. The correct value is 244,823,040; the other design-track files already use the right one.
- **Census scripts:** these are in `source_material/design-track/census/`. The only change was making their hard-coded paths configurable.
  - `census_base.py` passes 3/3 checks and reproduces the corrected census (all 16 classes are \(A_1^{24}\) vertices). Its output matches the delivered CSV apart from a timing column.
  - `census_frames.py` (type \(A_2^{12}\)) stays open, which matches your status record.
- **Paper extras:** these went to `source_material/paper/supplementary/` as archive material for the packing track.

**3. New Lean proofs, using the GLM repository.**
- `Tag.lean` covers clarification sent by the sender, who knows the codeword but not the error:
  - for any code, a tag works exactly when it separates codewords at distance \(\le 2r\);
  - for Golay, any working tag needs at least 86 labels, so 6 bits are not enough;
  - an explicit 7-bit tag works, and a protocol that sends it only when the receiver is unsure is proved correct.
- `Steiner.lean`: the octads form the Steiner system \(S(5,8,24)\), and deleting one coordinate gives the perfect \([23,12,7]\) code.
- `Leech.lean`: adapted from the GLM repository. The Leech lattice built on our Golay code is a lattice with minimal norm 4.
- `LeechKissing.lean`: the minimal vectors are exactly the three standard shapes (1104 + 97152 + 98304), so the kissing number is exactly 196,560. `golay_leech_certify.py` relied on outside uniqueness results for this; here it follows directly from the definition.

**4. Design experiments.** These are exploratory computations, not proofs; the full write-up is `reports/02-designed-substrate-study.md`.
- **Success probability:** nothing beats Golay; this was proved in phase 1. Among the codes that tie with it, Golay is the only one that never silently decodes a 4-bit error to the wrong codeword.
- **Cheaper mirror (fewer than 6 labels):** still open.
  - 13 searches over linear codes and 4 over arbitrary codes never got the worst case below 6 labels.
  - The searches could make 6-way ambiguity rare or shrink the ambiguous region. The cost was lost 3-bit correction, or a few cases with 7 to 11 candidates.
  - Floating-point LP bounds cannot rule out 4 or 5 labels. Any such design must accept silent errors (proved).
- **The 3-bit clarification figure in the spec** only holds if the label may depend on the error. If the sender computes it from the codeword alone, Golay needs 7 bits (proved). An LP estimate, not a proof, suggests every design needs at least 3 bits (8 labels) for such a tag.
- **Soft decoding:** in an AWGN simulation, Golay with soft decoding was best of the four codes tested and gained about 2 dB over hard decoding. This was the largest gain found anywhere in the study.

**Recommendations** (§8 of the report):
- Keep Golay.
- Budget 3 bits per ambiguous symbol if the mirror can ask questions, or 7 bits sent only on demand if the sender has to supply the label.
- Treat the negative space as an interface for passing ambiguity on, not as a second lattice.
- Move to soft (Leech) decoding if the GLM front end can produce confidence values.

The table of results has been updated with the new theorems and definitions.

## Suggested follow-up

One error in your source material: section 4 of `DesignSpec_v1.pdf` gives the order of \(M_{24}\) as 311,351,040, but the correct value is 244,823,040, which the other design-track files already use. No claim in the spec depends on it. I can prepare a corrected text for that section if you want.

# Summary of changes for run bf69a74f-6f90-4f5c-af45-6d915d041dea
I finished the study. The answer: the Golay–Leech substrate is provably optimal for the GLM's hard-decision setting, which is 24-bit words carrying 12 bits of information with a binary error channel. The uploaded "dimensions" folder has been audited and can be used as source material, with the caveats listed below. All Lean files build with no `sorry` and no added axioms. The proofs depend only on Lean's standard axioms plus the two that come from computer-checked calculations (`native_decide`). The 13 formal results are all marked proved in the Properties table.

**Where to find things**
- `STUDY-REPORT.md` has the full write-up: the answers, a table of the formal results, the reasoning, boundaries and recommendations.
- `SOURCE-MATERIAL-AUDIT.md` has the audit of the uploaded folder.
- `explorations/` holds computer experiments. These are exploratory only and are not formally verified.

**What is formally proved (in `RequestProject/GLM/`)**

*`Bounds.lean`: general limits for any code.*
- Any code that corrects \(t\) errors satisfies \(|C|\cdot V(n,t)\le 2^n\), where \(V(n,t)\) is the number of words within distance \(t\) of a codeword (the ball volume).
- No code can have a higher probability of correct decoding than a "quasi-perfect" code, and a quasi-perfect code reaches that limit exactly.
- An extended counting bound for decoders that receive extra labels ("side information").

*`Golay.lean` and `GolayOptimal.lean`: optimality of the Golay code.*
- The Golay code has 4096 codewords, minimum weight 8, and the weight distribution 1, 759, 2576, 759, 1.
- It corrects every error of up to 3 bits.
- Every received word is within distance 4 of some codeword.
- Its probability of correct decoding is the best any 24-bit / 4096-word code can achieve, at every error rate.
- No 24-bit code with 4096 words can correct all 4-bit errors. In fact any code that does has at most 1295 words, and any 3-error-correcting 24-bit code has at most 7216 words.
- Erasure filling is unique: if up to 7 positions are lost, there is only one way to fill them back in.

*`Mirror.lean`: the "negative space" layer.*
- For the Golay code, every 4-bit error leaves exactly 6 equally good candidate codewords. These candidates come from a partition of the 24 positions into 6 groups of 4.
- To resolve 4-bit errors, a mirror layer must carry at least 4 labels, whatever the code.
- For the Golay code it needs exactly 6, and 6 are enough.
- More generally, any code with minimum distance 8 needs 6 labels.
- The Golay code never confuses a 4-bit error with something else: it always detects it (it has no "silent" 4-bit errors).
- Trade-off theorem: a 24-bit design either has silent 4-bit errors or needs 6 labels.

**What this means**
- **Optimality.** Golay is optimal because 4096 balls of radius 3 around the codewords already fill nearly all of the space of \(2^{24}\) words. The words outside those balls are exactly the 4-bit "ambiguous" region.
- **Negative space.** Your idea of a second layer that catches what falls off the Golay network is sound. Done that way, it costs exactly 6 labels per ambiguous event, and the label count cannot be squeezed further without accepting silent errors.
- **Open question.** It is not settled whether some other 24/12 design could get by with 4 or 5 labels if it accepts a small number of silent errors. In the computer experiments, a search over all 4096 extensions of the 23-bit Golay code found Golay as the only one with zero silent errors. A randomised search never found a design needing fewer than 6 labels. Neither of these is proved.
- **Where "better" is possible.** The optimality only holds in this setting. Gains are possible by changing the setting: soft-decision decoding (including a full Leech-lattice decoder), longer blocks, non-uniform data, a different rate, or treating errors as known erasures. The report covers each of these.

**Problems found in the source folder**
- The PDF at the top level is an out-of-date version (the third sortie, 49 pages).
- The census scripts are missing, so result CP-RE16 cannot be reproduced.
- `golay_leech_certify.py` checks that the code is closed under XOR by random sampling, not exhaustively.
- The design-track scripts do reproduce when re-run (26/26, 22/22, 22/22 and 43/43 checks pass), and all checksum manifests verify.