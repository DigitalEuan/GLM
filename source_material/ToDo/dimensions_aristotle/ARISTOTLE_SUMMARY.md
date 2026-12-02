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