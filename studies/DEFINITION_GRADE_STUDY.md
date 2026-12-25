# A definition's grade that predicts agreement, declared — four parts scored before any answer is read, and three bands held to their order

## Tier 0 — the coarse read

**Question.** Can a definition's grade say whether the answer agrees with a gloss held out of the corpus — a score built from the answer's own declared parts, whose bands are ordered by agreement on the held-out glossary, better than the corpus order and stricter than the two-way grade Phase 168 measured?

**Verdict.** No. The four declared parts, one point each, do not predict agreement: the 3–4 band is empty (no answer scored 3 or 4), the middle band agrees 4 of 9 (44.4%) and the low band 7 of 13 (53.8%), so the order the study declared inverts. The parts still describe the answers — 22 of 22 carry them — and the corpus-order control separates by only 7.1 points, so the inversion is not the corpus's order. The two-way grade Phase 168 measured separates on the same terms (strong 11 of 18, weak 0 of 4).

**Deciding figure.** 2 of 5 marks (G4 and G5 met): scores 0 for 2 terms, 1 for 11, 2 for 9, 3–4 for none; bands low 7 of 13, middle 4 of 9, top empty; control by corpus order 50.0% against 42.9%, a gap of 7.1 points; the two-way grade strong 61.1% against weak 0.0%.

**Recomputed by.** `glm_universal.knowledge.definition_grade.definition_grade_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 12 December 2026 (pre-registered 12 December 2026: §§0–5 were committed before any figure of this round was read; measured 12 December 2026, §6).*

## 0. What this document is

Every `define` answer already carries a description of its own quality
(`CONFIDENCE_CURVE_STUDY` §3): the pattern that matched and its strength, the
source's rank, and the context support — how many of the term's twelve
sentence-scale context words the witness sentence holds. That description
grades the answer **strong** or **weak**, and the study found the grade
describes more than it predicts: strong answers agreed with the held-out gloss
4 of 15 times in October, weak ones 2 of 8.

§7.4 of that study asks for the next thing: *a definition grade that predicts
agreement*. This round declares one before reading any answer, and states what
would make it a predictor rather than a label.

## 1. The measure

The measure is Phase 155's, unchanged, so the figures are comparable:

* the **glossary** is Appendix E of the paper — 27 `(term, gloss)` entries;
* the **hold-out** removes every sentence holding a gloss as a contiguous run
  before `define` is asked, so no answer can quote the gloss it is graded
  against;
* an answer **agrees** when it shares at least 2 content words with its gloss,
  both sides folded, the term's own words left out;
* the answer graded is the first `define` returns under the context ranking,
  the one `corpus define` uses.

Nothing else changes, and no term is dropped to improve a figure.

## 2. The score

A four-part score, each part read off the answer's own description, one point
each — 0 to 4:

| part | point when |
|---|---|
| **strongest** | the pattern's strength is 0 (the strongest declared shape: `X: gloss`) |
| **written** | the source is the written tier — `tier-0` or `state document` — not a docstring, a Lean doc comment, an archive copy or a data file |
| **two** | the context support is at least 2 of the term's twelve context words |
| **half** | the context support is at least 6 of the twelve |

The three parts `strongest`, `written` and `two` are the three judgements Phase
168's grade already makes, counted rather than thresholded; `half` is the new
one, and it asks for a witness sentence that holds half of what the corpus says
around the term. The **bands** are 0–1, 2 and 3–4. A term `define` refuses is
not in a band: it is counted separately and its refusal named.

## 3. The marks

| mark | met when |
|---|---|
| **G1** | the score predicts: the top band's agreement rate is at least 25 points above the bottom band's, with at least 3 answered terms in each of the two bands |
| **G2** | the top band is worth reading: at least two thirds of the answers in the 3–4 band agree, and the band holds at least 3 terms |
| **G3** | the score orders: agreement falls strictly across the three bands (top > middle > bottom), each band holding at least 3 answered terms |
| **G4** | the grade is reported: every answered term carries the score and all four parts, 100% of the answered terms |
| **G5** | the order control: the same three bands cut by the answer's **address** (corpus order) have a top-minus-bottom gap of at most 10 points, so the score's separation is not the corpus's order |

## 4. What would count against

G1 and G3 missed would mean the four parts do not order agreement: the grade
describes the answer and does not predict it, which is where Phase 168 left
this. G2 missed would mean the best-scoring band is not trustworthy even when
small. G5 missed would mean the separation the score finds is one the corpus
order finds too, so the score is a renaming of position. G4 missed would mean
the description is not carried by the answer `corpus define` gives.

## 5. What is not claimed

The sample is small — 22 of the 27 terms answer, in October's reading — and
bands of three to nine terms cannot settle a rate. Every figure is reported
with its counts, and a band with fewer than three terms is named rather than
judged. Agreement by 2 shared content words is a crude test of meaning: an
answer can agree by vocabulary and be wrong, or be right in other words. The
score is not fitted: its four parts and three bands are declared here, before
the answers are read, and a fitted score needs a split this round does not
make. Nothing here changes which answer `define` returns first.

## 6. What came out

`PYTHONPATH=src python3 -m glm_universal.tools definition-grade --write`
(stored in `knowledge/_data/definition_grade.json`, digest-guarded; the run
takes about four minutes). Appendix E parsed to 27 entries; 22 answered and 5
were refused (`TGIC`, `Construction A/B/C`, `Hull certificate`, `Query kind`,
`Licensing`), and no term was dropped.

| mark | result | met |
|---|---|---|
| **G1** | the top band is empty (0 terms, 0 agree); low 7 of 13 (53.8%), middle 4 of 9 (44.4%): the gap is 9.4 points the wrong way | **missed** |
| **G2** | no answered term scored 3 or 4: the four parts never all fire | **missed** |
| **G3** | the order inverts: low 53.8% > middle 44.4%, and the top band has no terms | **missed** |
| **G4** | 22 of 22 answered terms carry the score and all four parts | met |
| **G5** | the corpus-order control's top-minus-bottom gap is 7.1 points (50.0% against 42.9%), under the 10-point ceiling | met |

**2 of 5 marks.** G1, G2 and G3 are kept as misses.

**Why the score cannot reach its top.** The score never passed 2, because the
four parts do not coincide. `half` (support of 6 of the twelve context words)
fires on 1 of the 22 answers; `strongest` on 5; `written` on 5, since 11 of the
22 answers quote an archive or a supplied copy and 4 a docstring. So the scores
are 0 for 2 terms, 1 for 11 and 2 for 9, and the declared 3–4 band is empty. A
band that holds no term cannot be two thirds right; the mark is a miss for a
structural reason, not a small sample.

**The inversion.** The 13 answers scoring 0 or 1 agree more often (7 of 13,
53.8%) than the 9 scoring 2 (4 of 9, 44.4%). Counting the parts equally mixes
answers that hold one strong sign with answers that hold two weak ones: an
answer whose pattern is the strongest shape but whose support is 1 scores 1,
exactly like an answer with support 4 and a docstring source.

**The two-way grade still separates.** On the same 22 answers the grade of
`CONFIDENCE_CURVE_STUDY` §3 — strong when the strength is at most 2 and the
support at least 2 — puts 18 answers in the strong band, 11 of which agree
(61.1%), and 4 in the weak band, none of which agree. The threshold does what
the equal-weight count does not. So the honest reading is that the parts
predict when they are **conjoined**, as Phase 168 had them, and not when they
are added.

**The control.** Bands cut by the answer's address separate 50.0% against
42.9% — 7.1 points, under the declared ceiling of 10 — so neither the score's
separation nor its inversion is the corpus's order (G5).

## 7. What is left

* **A score that can reach the top band**: the four parts must be either
  conjoined, as the two-way grade already does, or weighted so that a term can
  score 3. A declared conjunction of three parts — strength at most 1, a
  written source, support of at least 3 — would top out at 3, and this round
  measured every part separately so the weights can be set before the next run.
* **A larger sample**: 22 answered terms in bands of 9 and 13 cannot settle a
  rate; the 5 refused terms are the corpus's own limit, so a larger glossary
  is the only way to widen the bands.
* **The support part alone**, read as a threshold rather than a count: the
  figures above show support of 2 or more separates with the strength part and
  not without it, which is the next thing to declare.
* The quality description is still computed beside `define` and not printed by
  `corpus-ask`.

## In one paragraph

Declared 12 December 2026, before any answer of this round was read: a
definition's grade built from four declared parts of its own description —
strongest pattern, written source, support of two, support of six — scored 0
to 4, banded 0–1, 2 and 3–4, and held to five marks: a 25-point separation,
two thirds agreement in the top band, a strict order across three bands, the
score carried by every answer, and a corpus-order control that must not
separate.

The measurement is a no, kept as a no: **2 of 5 marks**. The score never passed
2 — the four parts fire on 5, 5, 18 and 1 of the 22 answered terms and never
together — so the top band is empty and the declared order inverts, the 0–1
band agreeing 7 of 13 (53.8%) against the 2 band's 4 of 9 (44.4%). The parts
are carried (22 of 22) and the corpus-order control separates by 7.1 points,
so neither the description nor the order is at fault; the equal weighting is.
On the same terms the conjoined two-way grade of Phase 168 separates: strong
11 of 18 (61.1%), weak 0 of 4.
