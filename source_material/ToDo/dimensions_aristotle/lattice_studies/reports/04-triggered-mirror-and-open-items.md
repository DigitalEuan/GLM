# The triggered mirror, and the open items revisited

> **Current status (consolidation).** This is a historical phase report. The consolidated and
> current record is `glm_package/README.md`. Where the two differ, the package is current.

*Study report, phase 4 (2026-10-12). Follows `03-cheaper-mirror-study.md`.*

This phase did three things:

1. Applied the one-line \(|M_{24}|\) correction to both void-complex protocol files.
2. Went back through every item the earlier reports left open, and closed what could be closed.
3. Took up the "trigger" idea. The five-label design should only be needed once a corruption
   goes past the 3-flip threshold, and the large ambiguous region of the Golay–Leech substrate
   should be put to use as well.

## Ground rules (unchanged)

* **[Lean]** means a Lean 4 / Mathlib theorem in `RequestProject/GLM/`, built with no `sorry` and
  no added axioms. All arithmetic is exact, over \(\mathbb F_2\), \(\mathbb N\), \(\mathbb Z\) or
  \(\mathbb Q\). Finite facts about explicit objects are checked with `native_decide`, so those
  proofs also trust Lean's compiler.
* **[Exp]** means an exploratory computation: a search result, not a proof.
* New Lean files: `TriggeredMirror.lean` (the trigger and what it buys) and `Delsarte.lean`
  (a certified linear-programming bound).

---

## 1. The protocol fix

`source_material/design-track/Void-Complex_Protocol_v1.1.md` (line 91) and
`source_material/design-track/census23/Void-Complex_Protocol_v1.2.md` (line 95) now read

> …is part of this protocol; |M₂₄| = 244,823,040 as a literature anchor; corrected from v1's
> 311,351,040 per the erratum above). …

No other line was touched. The edit is logged in `REORGANISATION-LOG.md` §4, and
`DesignSpec_v1-section4-corrected.md` notes that it has been applied.

## 2. The open items

| Item (where it was left open) | Status now | Evidence |
|---|---|---|
| Any sender-side tag needs \(\ge 8\) labels, for every 4096-word design (report 02, axis F; was a floating-point LP estimate) | **closed** | [Lean] `tag_needs_eight_labels` |
| "Reserve one label for *unresolved*" variant of the partial mirror (report 03 §2.5; a remark, not formalised) | **closed, in a stronger form** | [Lean] `golay_triggered_list_mirror`, `golay_triggered_list_lower` |
| A mirror with **4** labels for some design (report 03, item 9) | open | see §2.2 |
| A mirror with **5** labels and minimum distance \(\ge 6\) (report 03, item 10) | open; new searches also stop at 6 | [Exp] §2.2 |
| Exact sender-tag cost for Golay (between 86 and 128 labels) | open; the obvious LP gives nothing new | §2.2 |
| Is there a design whose sender tag needs fewer than Golay's 86 labels? (proved range for the best design: 8 to 86) | open | §2.1 gives the floor of 8 |

### 2.1 Closed: every sender tag needs 8 labels (`Delsarte.lean`)

Suppose a tag is computed by the sender from the codeword alone. A tag that lets the receiver
correct every corruption of weight \(\le 4\) must give different labels to any two codewords
within distance 8 (`tagCorrects_iff`, phase 2). So every label class is a code with minimum
distance \(\ge 9\). The new theorem bounds such codes:

\[
|S| \le 551 \quad\text{for every } S\subseteq\mathbb F_2^{24} \text{ with pairwise distances} \ge 9
\qquad(\texttt{card\_le\_551\_of\_dist\_ge\_9}).
\]

Since \(7\cdot551 = 3857 < 4096\), every such tag takes at least 8 values, i.e. 3 bits
(`tag_needs_eight_labels`). This holds for any 4096-word design, linear or not.

How it is proved:

* **Delsarte's inequalities, from scratch** (`delsarte_nonneg`). For any set \(S\) and any \(k\),
  \(\sum_{x,y\in S}K_k(d(x,y))\ge0\), where \(K_k\) is the Krawtchouk number. The proof writes
  \(K_k(d(x,y))\) as a sum of characters (`sum_chi_powersetCard`, proved by induction on the
  coordinate set). The double sum then becomes a sum of squares.
* **An integer dual certificate.** Take coefficients \(65, 53, 19, 7, 1\) on \(K_0,\dots,K_4\) and
  \(1, 7, 19, 53\) on \(K_{21},\dots,K_{24}\). The resulting function of the distance equals
  \(35840\) at distance 0 and is \(\le 0\) at every distance from 9 to 24. This gives
  \(65|S|^2\le 35840|S|\), i.e. \(|S|\le 551\). The 17 values are checked by `native_decide`.
  Everything else is a general proof.

For Golay itself the floor stays at 86 (`golay_tag_lower`). Golay's codewords sit too close
together for an 8-label tag.

### 2.2 Still open, and why

**Four labels (any design).** The proved range is still \(4\le K_{\min}\le5\). Phase 2 showed
that the standard linear-programming relaxations, both the distance-distribution form and the
point-type form, are *feasible* at 4 and at 5 whenever the minimum distance is \(\le 7\)
(`experiments/design/logs/lp_scout.out`, `lp_types.out`). So no certificate of the kind used in
§2.1 can exist for this question. Settling it needs a stronger tool, such as a semidefinite
(Schrijver-type) bound or a much larger structured exhaustive search. Neither fits in this phase.

**Five labels with minimum distance \(\ge6\).** This phase ran six more fixed-seed searches over
block-circulant codes, with the distance-6 constraint enforced and block sizes 2, 3, 4 and 6, for
1200 s each. Block sizes 4 and 6 had not been tried with this constraint before. Every run
stopped at a worst list of 6 [Exp] (`experiments/mirror5/logs/T5D6_m*_s3*.log`). This is
evidence, not proof.

**Golay sender tag, exact value.** The Delsarte LP restricted to Golay's own distances
\(\{12,16,24\}\) gives 48 again, the same as the Plotkin bound already used. So the obvious LP
does not lift the floor of 86 [LP, floating point; not a proof].

---

## 3. The triggered mirror: using the ambiguous space

### 3.1 What a trigger can and cannot do

The five-label count is **not a module that can be switched on** when needed. It is a property
of a *whole substrate* (`mirror5Code`), and it comes from spreading that substrate's ambiguity
over every error weight. Phase 3 proved this is unavoidable: any design whose mirror uses
\(\le5\) labels is already ambiguous after some corruption of \(\le3\) flips
(`cheap_mirror_forces_early_ambiguity`). For `mirror5Code` that happens after *every* single flip.
So "five labels, but only above the threshold" cannot be had by swapping substrates.

What *can* be done is to keep Golay, whose ambiguity starts exactly at the threshold, and wake the
mirror only when it is needed. The rest of this section proves that this works and what it costs.

### 3.2 The trigger is exact and free

`golayTrigger y` holds when the coset leader of the received word has weight 4. It is read off
the same 12-bit syndrome the decoder already computes.

| Fact | Lean |
|---|---|
| It fires on exactly \(4096\cdot1771 = 7\,254\,016\) words (43.2 % of \(\mathbb F_2^{24}\)), namely the words at distance \(\ge4\) from every codeword | `card_golayTrigger`, `golayTrigger_iff_far` |
| It never fires after \(\le3\) flips | `golayTrigger_off_le3` |
| It always fires after 4 flips | `golayTrigger_on_4` |
| For corruptions of weight \(\le4\) it fires exactly when the receiver's candidate list is ambiguous | `golayTrigger_iff_ambiguous` |
| Whether it fires, and which sextet it names, depend **only on the corruption**, not on the message | `golayTrigger_error_only` |

### 3.3 The geometry of the ambiguous space

When the trigger fires, the candidates are the received word plus the six tetrads of one sextet
(`golay_triggered_candidates`). They are **pairwise at distance exactly 8**
(`golay_triggered_candidates_dist`). Every triggered word is therefore a deep hole: it sits at
distance 4 from a regular "hexad" of six codewords.

This answers the question of what the vast ambiguous region holds. It holds **information about
the noise, not about the message**:

* the syndrome pins down which of the 1771 sextets the corruption came from (about 10.8 bits
  about the error);
* the received word cuts the message from 4096 possibilities down to 6.

To use the space is to exploit that knowledge, and §3.4–3.6 give three proved ways to do it. It
is *not* a robust carrier of extra message bits. A triggered word is one bit flip away from words
at distance 3 from some codeword, so on its own it does not survive noise.

### 3.4 Labels on demand, with no silent errors (`golay_triggered_list_mirror`)

For every number of labels \(K\ge1\) there is a label \(\sigma\) and a list decoder \(L\) such that:

* below the threshold the label is the constant 0, so nothing is sent;
* when the trigger is off the decoder ignores the label and returns the ordinary Golay decision;
* every list consists of codewords and has **at most \(\lceil 6/K\rceil\)** members;
* for every corruption of weight \(\le4\) the transmitted codeword **is in the list**, so the
  scheme never makes a silent error.

`golay_triggered_list_lower` proves this is optimal. For any \(K\)-label scheme whose lists always
contain the transmitted codeword, some list has \(\ge 6/K\) members.

| Labels sent on trigger | Worst list after a 4-flip event | Bits (fixed length) |
|---|---|---|
| 6 | 1 (full resolution) | 3 |
| 5 or 4 | 2 | 3 or 2 |
| 3 | 2 | 2 |
| 2 | 3 | 1 |
| 1 (no label) | 6 | 0 |

This is the precise version of "five labels only above the threshold" on the Golay substrate.
With four labels (2 bits), sent only on demand, every triggered event shrinks to at most two
candidates and nothing is ever silently wrong.

### 3.5 Batching (`golay_batch_labels_lower`, `golay_batch_labels_suffice`)

If several triggered events share one joint label, \(m\) events need **exactly \(6^m\)** label
values. So the cost per event drops from 3 bits towards \(\log_2 6\approx 2.585\) bits; for
example, 5 events fit in 13 bits since \(6^5 = 7776 \le 8192\). That recovers most of the
fractional saving a five-label design would offer (\(\log_2 5\approx2.32\)), without moving the
ambiguity below the threshold.

### 3.6 Reliabilities resolve the ambiguous space for free (`posLik_shift`, `posLik_le_iff`)

Suppose the GLM front end supplies a per-position flip probability \(p_j\), even a rough one.
The likelihood of the candidate \(y+t\) is

\[
P(y\mid y+t) \;=\; \prod_j (1-p_j)\;\cdot\;\prod_{j\in t}\frac{p_j}{1-p_j}.
\]

The six tetrads of a sextet are disjoint and cover all 24 positions, so each position's
reliability counts towards exactly one candidate. The maximum-likelihood choice is the
**least reliable tetrad**, and no mirror label is needed. With equal \(p_j\) all six tie, which is
exactly why hard decisions need the mirror. This is consistent with the soft-decoding gain
measured in phase 2 [Exp].

### 3.7 Cost comparison (`golay_triggered_bits_lt_mirror5`)

Charge triggered Golay a full 3 bits per trigger. Charge the five-label substrate only 2 bits per
consultation, less than both \(\lceil\log_2 5\rceil=3\) and \(\log_2 5\). Golay still needs fewer
expected label bits per symbol for every \(0<p\le\tfrac14\):
\(3\cdot10626\,p^4(1-p)^{20} < 2\,P_{\text{5-label}}(p)\).

### 3.8 Recommended design: the triggered sextet mirror

1. Decode with the Golay syndrome decoder.
2. If the trigger is off, accept. This is never wrong for \(\le3\) flips.
3. If the trigger is on, the receiver knows the sextet and the six candidate codewords.
   * If reliabilities are available, pick the least reliable tetrad (§3.6, zero bits).
   * Otherwise request a label: 3 bits for full resolution, or 2 bits for a list of \(\le2\)
     (§3.4). Batch requests across symbols to approach 2.585 bits per event (§3.5).
   * If the label must come from the sender, who does not know the error, use the 7-bit tag on
     demand (`golay_on_demand`, phase 2). No 4096-word design could do this with fewer than
     3 bits (§2.1).
4. Pass any remaining two-candidate lists to the next layer (for example an outer check across
   symbols) as erasure-like information.

---

## 4. Files

| File | Contents |
|---|---|
| `RequestProject/GLM/TriggeredMirror.lean` | trigger, its exactness and count, candidate geometry, on-demand list mirror (upper and lower bound), batching, reliability ranking, cost comparison |
| `RequestProject/GLM/Delsarte.lean` | characters and Krawtchouk numbers, Delsarte's inequalities, \(A(24,9)\le551\), any sender tag needs \(\ge8\) labels |
| `experiments/mirror5/logs/T5D6_m*_s3*.log` | the new five-label, distance-6 searches [Exp] |

Rebuild with `lake build`.
