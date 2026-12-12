# A definition's grade that predicts agreement, declared — four parts scored before any answer is read, and three bands held to their order

## Tier 0 — the coarse read

**Question.** Can a definition's grade say whether the answer agrees with a gloss held out of the corpus — a score built from the answer's own declared parts, whose bands are ordered by agreement on the held-out glossary, better than the corpus order and stricter than the two-way grade Phase 168 measured?

**Verdict.** Declared 12 December 2026; the measurement follows.

**Deciding figure.** *(to be measured)*

**Recomputed by.** `glm_universal.knowledge.definition_grade.definition_grade_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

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

*(measured after this section was committed)*

## 7. What is left

*(after the measurement)*

## In one paragraph

Declared 12 December 2026, before any answer of this round was read: a
definition's grade built from four declared parts of its own description —
strongest pattern, written source, support of two, support of six — scored 0
to 4, banded 0–1, 2 and 3–4, and held to five marks: a 25-point separation,
two thirds agreement in the top band, a strict order across three bands, the
score carried by every answer, and a corpus-order control that must not
separate. The measurement follows.
