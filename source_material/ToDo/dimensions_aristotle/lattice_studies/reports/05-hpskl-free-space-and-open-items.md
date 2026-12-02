# HPSKL, free use of the ambiguous space, and the open mirror items

> **Current status (consolidation).** This is a historical phase report. The consolidated and
> current record is `glm_package/README.md`. Where the two differ, the package is current.

*Study report, phase 5 (2026-10-12). Follows `04-triggered-mirror-and-open-items.md`.*

This phase took up three requests:

1. Test the **Holographic Phase-Space Kissing Lattice (HPSKL)** concept
   (`source_material/HPSKL.txt`, the "HPSKL v0" brief) seriously, and find what part of it is
   scientific and useful for the GLM.
2. Make **"using the ambiguous space for free"** (report 04 §3.6) work properly.
3. Try to close the two open mirror items: **a mirror with 4 labels for any design**, and
   **5 labels with minimum distance ≥ 6**.

## Ground rules (unchanged)

* **[Lean]** means a Lean 4 / Mathlib theorem in `RequestProject/GLM/`, built with no `sorry` and
  no added axioms. Finite facts about explicit objects are checked with `native_decide`, so those
  proofs also trust Lean's compiler. Real-number statements are exact mathematics over `ℝ`/`ℂ`.
* **[Exp]** means an exploratory computation (search, floating-point LP/SDP, Monte Carlo). It is
  evidence, not proof.
* **[Lit]** means a published result that is quoted, not re-proved here.
* New Lean files: `HPSKLLeech.lean`, `QuantumDiscrimination.lean`, `HPSKLVerdict.lean`
  (item 1), `SoftResolve.lean` (item 2), `GolayExtWitness.lean` + `GolayExtMirror.lean` (item 3).

## Summary

| Question | Answer |
|---|---|
| Is HPSKL v0 scientific? | **Yes, in the v0 form.** Its objects are precise and its falsification tests can be run. We ran the decisive ones exactly. |
| Does the Leech codebook give a quantum advantage (Module I)? | **No, at the sizes the brief names (16, 64, 256).** Product-state codebooks match or beat it on both minimum Bures distance and discrimination error [Lean + Lit]. Its real strength is elsewhere: 98,280 rays with pairwise overlap ≤ 1/2. |
| Does noise create its own "entropic" contact structure (guardrail 2)? | **No.** Depolarizing noise rescales every pairwise distance by the same factor, so the noisy contact graph *is* the noiseless one at a rescaled threshold [Lean]. |
| Can a 5-qubit HPSKL state carry a GLM symbol? | **No.** Any 5-qubit codebook for 4096 symbols is read correctly with probability ≤ 1/128 [Lean]. This is a dimension limit, not a geometry problem. |
| What is useful for the GLM? | The **phase-space embedding**, read classically: the GLM's Golay codewords as `±1` vectors in `ℝ²⁴`. That is exactly the soft-decision geometry, and it is what makes item 2 work. |
| Free use of the ambiguous space | **Works, with the right gate.** A worst-case certificate is proved but rarely fires on triggered events. A calibrated posterior gate is also proved, and in simulation it removes 59–99 % of label requests with no measurable rise in errors [Lean + Exp]. |
| 4 labels for any design | **Still open.** Now shown to be out of reach of every certificate built from pairs or triples of codewords (LP and Schrijver SDP both feasible) [Exp]. |
| 5 labels with distance ≥ 6 | **Still open in general. Closed for the Golay-extension family** (all 4096 codes, distance ≥ 7, need 6 labels) [Lean]. |

---

## 1. HPSKL: what can be made scientific

### 1.1 Reading the brief

The v0 brief already removes the speculative claims. What is left is a bounded quantum
information question: *does a codebook made from the 196,560 minimal Leech vectors, one pure
state per antipodal pair (98,280 real states in `ℝ²⁴ ⊂ ℂ³²`), beat ordinary codebooks for state
discrimination under depolarizing noise?* It names its own tests: minimum post-noise Bures
distance at `M ∈ {16, 64, 256}`, discrimination error, a contact graph, and baselines
(product states, random codes). Every claim in that list is a mathematical statement, so the
concept is scientific in this form. The useful move is to prove the outcomes rather than
simulate them.

### 1.2 The geometry of the Leech codebook (`HPSKLLeech.lean`)

| Fact | Lean |
|---|---|
| Every Leech vector has `‖x‖² ≡ 0 (mod 16)` in the `×√8` scaling (the lattice is even) | `leech_normSq_mod16` |
| Inner products of Leech vectors are multiples of 8 | `leech_inner_dvd8` |
| For two minimal vectors, `⟪x,y⟫ ∈ {±32, ±16, ±8, 0}`, with `±32` exactly for `y = ±x` | `leech_min_inner_cases` |
| So two different HPSKL states have overlap `|⟨ψ_x|ψ_y⟩| ∈ {0, 1/4, 1/2}`, fidelity `∈ {0, 1/16, 1/4}`, and Bures distance `≥ 1` | `leech_codebook_fidelity` |
| Any HPSKL sub-codebook with more than 24 states has two states with overlap `≥ 1/4` | `leech_codebook_large_overlap` |

Contact counts per state, computed exactly [Exp, integer arithmetic,
`experiments/hpskl/hpskl_tables.out`]: of the other 98,279 rays, 4,600 are at overlap 1/2,
47,104 at overlap 1/4 and 46,575 orthogonal. So the "kissing number" of the brief's contact graph
at the tightest threshold is 4,600 per state.

**Where Leech is genuinely optimal.** No set of lines in `ℝ²⁴` with pairwise `|cos| ≤ 1/2` has more
than 98,280 members, because doubling it gives a spherical code with angle `≥ 60°`, and the
kissing number in 24 dimensions is 196,560 [Lit: Levenshtein 1979; Odlyzko–Sloane 1979]. That is
the honest form of the HPSKL intuition. **At its own size, and in the worst case, the Leech
codebook packs real states as tightly as possible.** This property is quoted, not formalised
here. Our Lean development proves the 196,560 count and the overlap values, not the upper bound.

### 1.3 Noise adds no structure of its own (`QuantumDiscrimination.lean`)

Guardrail 2 of the brief asks whether the noisy contact graph is "better predicted by an entropy
variable than by ordinary geometry and the noise model". For the depolarizing channel
`N_p(ρ) = (1-p)ρ + p·I/32` the answer is exact:

* `depolarize_sub`: `N_p(ρ) - N_p(σ) = (1-p)(ρ - σ)` [Lean].
* `contact_iff`: for **any** absolutely homogeneous distinguishability measure (the trace
  distance, or any norm), two states are within `τ` after noise exactly when they were within
  `τ/(1-p)` before it [Lean].

For the Bures distance the same conclusion holds, though it is not formalised. Both noisy states
equal `(p/32)·I` on the 30-dimensional complement of `span{ψ, φ}`, and the standard two-by-two
fidelity formula gives the closed form

\[
\sqrt{F} \;=\; \sqrt{(1-p)^2 c^2 + 4q(1-p+q)} \;+\; 30q,
\qquad c = |\langle\psi|\phi\rangle|,\; q = p/32 .
\]

This is strictly increasing in `c` for `p < 1`. So the Bures contact graph after noise is again the
overlap graph at a different threshold. The noise reorders nothing. The table below gives values
from this formula [Exp, floating point]:

| pair (overlap) | Bures, `p=0` | `p=0.1` | `p=0.3` | trace distance `(1-p)√(1-c²)`, `p=0.3` |
|---|---|---|---|---|
| Leech, 1/2 | 1.000 | 0.942 | 0.816 | 0.606 |
| GLM phase states, 1/3 | 1.155 | 1.084 | 0.932 | 0.660 |
| Leech, 1/4 | 1.225 | 1.147 | 0.979 | 0.678 |
| computational vs Hadamard basis, `1/√32` | 1.283 | 1.196 | 1.014 | 0.689 |
| orthogonal | 1.414 | 1.265 | 1.054 | 0.700 |

**Verdict on guardrail 2:** the "entropic kissing" hypothesis is rejected for this noise model.
Ordinary geometry predicts the contact structure exactly.

### 1.4 Discrimination is capped by dimension, not geometry

| Fact | Lean |
|---|---|
| For `M` pure states in the range of a projector `P` and **any** measurement (POVM), `∑ᵢ P(correct ∣ i) ≤ Tr P` | `QD.success_sum_le` |
| After depolarizing noise, `∑ᵢ P(correct ∣ i) ≤ (1-p)·Tr P + p` | `QD.success_sum_le_depolarized` |
| Every tight frame (`∑ ψᵢψᵢ* = (M/d)·P`) attains `Tr P` with the pretty-good measurement | `QD.tight_frame_success` |
| Five qubits: summed success `≤ 32 - 31p`, so average success `≤ (32-31p)/M` | `five_qubit_success_le` |
| **One GLM symbol (4096 messages) in one 5-qubit state: average success `≤ 1/128`**, for every codebook | `five_qubit_glm_symbol` |
| HPSKL's real 24-dimensional restriction: summed success `≤ 24 - 23p` | `real24_success_le` |
| The 4096 GLM symbols as real phase states `phase(c)/√24` form a tight frame and attain the optimum 24 (average 3/512) | `golay_phase_frame`, `glm_phase_codebook_optimal` |

Consequences:

* **Average discrimination error does not reward the Leech geometry.** Every tight frame ties.
  The minimal Leech vectors also form a tight frame: they are a spherical 11-design [Lit], so
  the 98,280-state codebook attains `24/98280` exactly. So does the GLM's own phase codebook at
  its size. Geometry only decides the *worst-case* pair, not the average.
* **Restricting to `ℝ²⁴` throws away a quarter of the attainable success.** The cap is
  `24 − 23p` instead of `32 − 31p`.
* **This is the formal boundary for HPSKL v0.** It is the finite, measurement-level face of the
  Holevo bound: a single 5-qubit state holds at most 5 bits that a measurement can reliably read
  out, and a GLM symbol has 12. Using `N` copies replaces `32` by the dimension of the symmetric
  subspace, which is 300 for two copies and 2600 for three in `ℝ²⁴`. A 4096-symbol alphabet needs
  at least 4 copies before the cap even allows certainty. (The copy count is an informal
  corollary, not formalised.)

### 1.5 Module I verdict at the brief's sizes

| `M` | Best product-state baseline | Leech-derived codebook | Outcome |
|---|---|---|---|
| 16 | 16 computational basis states. Orthogonal, Bures `√2`, error 0 at `p = 0` | can at best tie (24 orthogonal Leech directions exist) | **no advantage** |
| 64 | computational basis ∪ Hadamard basis `H^{⊗5}\|x⟩`. All are product states; max overlap `1/√32 ≈ 0.177` | **some pair has overlap ≥ 1/4** [Lean, `leech_codebook_large_overlap`]; success cap `24/64` vs `32/64` [Lean] | **product baseline wins** on both metrics |
| 256 | 8 mutually unbiased bases of `ℂ³²` (overlap `1/√32`) [Lit: Wootters–Fields 1989] | some pair has overlap `≥ 1/4` [Lean] | **dominated** |

The brief's own falsification criterion for Module I ("no Pareto benefit … at equal `M`, `p` and
budget") is therefore met at all three sizes. Because of §1.3, this holds for every noise level `p`.
The overlap `1/√32` of the computational and Hadamard bases is a standard one-line fact and is
not formalised here.

### 1.6 Modules II–IV

* **II (adaptive effective dimension).** §1.4 shows that the operational resource is the
  dimension `Tr P` of the occupied subspace. No adaptive refinement of a codebook can push
  average success past `(1-p)·Tr P + p` [Lean]. An "effective dimension" read from covering
  numbers is a property of the represented family, not of the hardware, as the brief itself
  notes. We found nothing that would change that.
* **III (quantum error correction).** As the brief says, a well-separated codebook is not a code
  subspace. The scientifically sound "Golay inside quantum error correction" object already
  exists: the CSS construction applied to the perfect `[23,12,7]` Golay code (proved perfect in
  `Steiner.lean`) gives the quantum Golay code `[[23,1,7]]` [Lit: Steane]. It is the right
  baseline for any HPSKL-III claim, not a surface code. It encodes one qubit, not a GLM symbol.
* **IV** stays deferred, as the brief requires, since I–III do not give a viable encoding
  advantage.

### 1.7 What HPSKL gives the GLM

The quantum programme does not help a classical GLM. Read classically, though, its central
object is useful:

* **The phase-space embedding is the soft-decision embedding.** Sending a GLM codeword `c` as
  `phase(c) ∈ {±1}²⁴` (HPSKL's "real amplitudes") puts the 4096 symbols on a sphere with
  overlaps only `{1, 1/3, 0, −1/3, −1}`. The overlap is `±1` only for `c' = c` or `c' = c + 1`
  (`golay_phase_inner_cases`) [Lean]. In Euclidean terms, distinct codewords are at squared
  distance `≥ 32` (`golay_phase_sqDist_ge`) [Lean]. This is the geometry that §2 uses.
* **The contact graph is the mirror's ambiguity structure.** The six candidates of a triggered
  event (report 04 §3.3) are pairwise at Hamming distance 8, i.e. pairwise overlap 1/3 in this
  embedding.
* **Caveat for any future quantum use.** `phase(c + 1) = −phase(c)` (`phase_add_one`) [Lean].
  As quantum states, `c` and its complement are the *same* ray, so a real-amplitude quantum
  encoding of the GLM alphabet loses one bit unless a global phase reference is added.
* **The Leech lattice remains the natural soft-decision decoder space** (report 02: about 2 dB
  gained by soft decoding [Exp]).

---

## 2. Using the space for free, properly (`SoftResolve.lean`)

Report 04 §3.6 noted that per-position reliabilities rank the six candidates of a triggered
event. "Properly" needs two things: a rule for *when* the free answer may be trusted, and a
guarantee for that rule.

### 2.1 What can be guaranteed deterministically [Lean]

The receiver has the soft vector `r ∈ ℝ²⁴`.

| Fact | Lean |
|---|---|
| `‖phase c − phase c'‖² = 4·d(c,c')`; distinct Golay codewords are `≥ 32` apart | `sqDist_phase`, `golay_phase_sqDist_ge` |
| **Certificate:** if `‖r − phase c‖² < 8` for a Golay codeword `c`, then `c` is strictly closer to `r` than every other codeword. The receiver computes this number itself | `soft_certificate` |
| The radius 8 cannot be enlarged (midpoints of codewords at distance 8) | `soft_certificate_sharp` |
| Noise of squared energy `< 8` causes at most 7 hard flips | `soft_noise_flips_le_seven` |
| A received vector with **7 hard flips** that the certificate resolves with no label | `soft_beats_hard_example` |
| For the hard decision `y` of `r`, flipping the set `t` costs exactly `4 ∑_{i∈t} \|rᵢ\|`. So the nearest triggered candidate is the least reliable tetrad | `sqDist_flip_tetrad` |

So whenever the noise energy is below 8, free soft resolution is always right. That covers up to
7 flips, well past the 4-flip point where the hard receiver needs the mirror. The receiver can
also check the condition on its own.

### 2.2 Why the worst-case certificate is not enough in practice [Exp]

`experiments/soft-free/gated_free.py` (BPSK, AWGN, rate 1/2, 200,000 symbols per point, fixed
seed) compares three protocols. **A**: hard decoding, with a mirror label on every trigger.
**B**: free choice, accepted only when the certificate holds. **D**: free choice, accepted when
its posterior probability is `≥ 1 − ε`.

| `E_b/N_0` (dB) | triggers per symbol | free choice right, per trigger | A: labels per symbol | B: labels per symbol | **D (ε=10⁻²): labels per symbol** | symbol error A / B / D |
|---|---|---|---|---|---|---|
| 3 | 0.0867 | 0.897 | 0.0867 | 0.0867 | **0.0356** (−59 %) | 3.67 / 3.67 / 3.68 ×10⁻² |
| 4 | 0.0352 | 0.950 | 0.0352 | 0.0351 | **0.0063** (−82 %) | 1.03 / 1.03 / 1.03 ×10⁻² |
| 5 | 0.0101 | 0.985 | 0.0101 | 0.0099 | **0.00055** (−95 %) | 1.88 / 1.88 / 1.88 ×10⁻³ |
| 6 | 0.0019 | 0.997 | 0.0019 | 0.0018 | **0.00002** (−99 %) | 2.05 / 2.05 / 2.05 ×10⁻⁴ |

The certificate almost never fires on a triggered event, and the reason is structural. A trigger
means at least four positions deviated by more than 1, which already contributes about 4 to
`‖r − phase c‖²`. The other 20 positions must then contribute less than 4, which realistic noise
rarely allows. The free *choice*, however, is right 90–99.7 % of the time. What fails is the
worst-case *gate*.

### 2.3 The proper gate: calibrated posterior [Lean + Exp]

`posterior_gate_silent_error_le` [Lean]: accept the free answer only when its posterior
probability is at least `1 − ε`. Then, for any prior and any finite observation alphabet
(for example quantised soft values from a digital front end),

\[
P(\text{accepted and wrong}) \;\le\; \varepsilon \cdot P(\text{accepted}).
\]

The table shows the effect. Label traffic falls by 59–99 % across 3–6 dB with no measurable
change in symbol error. At 3 dB, 3.67 becomes 3.68 ×10⁻², within Monte-Carlo noise. The
remaining errors in all three protocols come from corruptions of 5 or more flips, which hard
decoding cannot see and no mirror label can fix. Full soft maximum-likelihood decoding removes
most of them (error 1.21×10⁻² at 3 dB, 2.00×10⁻³ at 4 dB [Exp]).

**What the gate needs:** an estimate of the noise level (`σ`) from the GLM front end. The
posterior of the chosen candidate is a softmax over the correlations `⟪r, phase c⟫/σ²`, cheap
to compute over the six candidates. The table used all 4096 codewords, the exact version. If `σ`
is unknown, the deterministic certificate of §2.1 is still a valid, if conservative, gate.

### 2.4 Updated protocol (replaces report 04 §3.8, step 3)

1. Decode the hard decisions with the Golay syndrome decoder. If the trigger is off, accept.
2. If the trigger is on, take the least reliable tetrad (`sqDist_flip_tetrad`).
3. Accept it for free if `‖r − phase ĉ‖² < 8` (certificate), **or** if its posterior is
   `≥ 1 − ε` (calibrated gate; silent errors `≤ ε` of accepted cases).
4. Otherwise request a label (3 bits; or 2 bits for a list of ≤ 2; batch to approach 2.585
   bits; or the 7-bit sender tag), exactly as in report 04.
5. If the front end can afford it, replace steps 1–3 by full soft decoding (report 02).

---

## 3. The open mirror items

Recap. A *mirror* gives the receiver a label `σ(e) ∈ {1,…,K}` that depends on the corruption,
and must let it correct every corruption of weight `≤ 4`. Proved so far: every 4096-word
design needs `K ≥ 4`; some design achieves `K = 5` (`mirror5Code`, distance 5); every design
with `K ≤ 5` is ambiguous below 4 flips, i.e. has distance `≤ 7`.

### 3.1 Newly closed: the Golay-extension family (`GolayExtMirror.lean`) [Lean]

The obvious place to look for "distance `≥ 6` with 5 labels" is to keep the perfect `[23,12,7]`
Golay code and choose the 24th bit as any linear parity `f·m` of the message. That gives 4096
codes, all with minimum distance `≥ 7` (`ext23Encode_wt_ge`). `f = (1,…,1)` gives back the
extended Golay code.

* `ext23_needs_six`: **every one of these 4096 codes needs at least six mirror labels.** The proof
  certifies, for each `f`, one received word with six distinct codewords within distance 4. It
  uses 75 explicit witnesses checked by `native_decide`, then the general bound
  `card_candidates_le_side_info`.

So five labels with distance `≥ 6`, if possible at all, needs a code that is not one bit away
from Golay on 23 coordinates.

### 3.2 Why the general questions resist [Exp]

Two stronger relaxations than those of phases 2–4 were set up (`experiments/open-items/`):

* **Third-moment LP** (`lp3.py`). The point-type LP of phase 2 plus third moments of the list
  sizes, tied to the counts of codeword *triples* in each of the 2,925 configurations of
  `𝔽₂²⁴`.
* **Schrijver SDP + moments** (`sdp3.py`). Schrijver's semidefinite bound on triples (2005,
  Terwilliger-algebra block diagonalisation, re-derived and checked numerically on small random
  codes in `schrijver.py`), combined with the same moment constraints.

Sanity rows behave as they must. "6 labels, distance ≥ 8" is feasible, because Golay exists.
"5 labels, distance ≥ 8" is infeasible, which agrees with the Lean theorem. **Every open case
is feasible:**

| Question | LP, 3rd moments | SDP + moments |
|---|---|---|
| 4 labels, any distance (also distance ≥ 3, 5, 6, 7) | feasible | feasible |
| 5 labels, distance ≥ 6 | feasible | feasible |
| 5 labels, distance ≥ 7 | feasible | feasible (solver: "inaccurate") |

(`experiments/open-items/logs/relaxations_summary.out`.) A feasible relaxation proves nothing
about existence. It does show that **no certificate built from pairs and triples of codewords
can settle either question**, even for distance 7, so the next step would need four-point
(quadruple) constraints. The level-4 semidefinite hierarchy has been used for other code-size
bounds and is much larger at length 24. We did not attempt it here.

### 3.3 Status

| Item | Status |
|---|---|
| 4 labels for some 4096-word design | **open** (known: `4 ≤ K_min ≤ 5`) |
| 5 labels with distance ≥ 6 | **open in general**; **closed (impossible) for the 4096 Golay-extension codes**; impossible for distance ≥ 8 (phase 1) |
| Extra evidence | all structured searches of phases 2–4 stop at 6 [Exp]; triple-level relaxations cannot decide [Exp] |

For the GLM this does not change the recommendation. Even a hypothetical 5-label design would
save less than the batching of report 04 §3.5 already recovers (2.585 bits per event versus
`log₂ 5 ≈ 2.32`), and §2 removes most label traffic outright.

---

## 4. Files

| File | Contents |
|---|---|
| `RequestProject/GLM/HPSKLLeech.lean` | Leech norms mod 16, inner products mod 8, overlap classification of the HPSKL codebook, >24 states force overlap ≥ 1/4, GLM phase states and their overlaps, complement blind spot |
| `RequestProject/GLM/QuantumDiscrimination.lean` | general discrimination bound for any POVM (`ℝ` or `ℂ`), depolarized version, tight frames attain it, noise rescales all distances, contact-graph invariance |
| `RequestProject/GLM/HPSKLVerdict.lean` | five-qubit bounds, GLM symbol ≤ 1/128, real-24 restriction, GLM phase codebook is a tight frame and optimal |
| `RequestProject/GLM/SoftResolve.lean` | soft certificate (radius 8, sharp), ≤ 7 flips, 7-flip example, least reliable tetrad = nearest candidate, posterior-gate guarantee |
| `RequestProject/GLM/GolayExtWitness.lean`, `GolayExtMirror.lean` | Golay-extension family needs six labels; its distance is ≥ 7 |
| `experiments/hpskl/` | contact counts, Bures / trace-distance table [Exp] |
| `experiments/soft-free/` | AWGN simulation of protocols A/B/C/D [Exp] |
| `experiments/open-items/` | `lp3.py`, `schrijver.py`, `sdp3.py` (relaxations), `golay23_ext*.py`, `cover.py`, `gen_lean_ext.py` (family check and Lean witness generation), logs |

Rebuild with `lake build`.
