# Definition grade, second pass — a score that can reach its top band

## Tier 0 — the coarse read

**Question.** Can a definition-grade score that can reach its top band — built from the answer's own declared parts of strength, source and context support — predict agreement with the held-out glossary better than the equal-weight score of Phase 208?

**Verdict.** Pre-registered only; no code or score measurement yet. The Phase 208 score tops out at 2 on the 22 answered terms, so its 3–4 band is empty. This study declares a 0–4 score that reaches 3 or 4, with bands low 0–1, middle 2 and top 3–4, before scoring any row.

**Deciding figure.** Pre-registered only: 2 parts carry a base of 2 points and 2 parts add 1 each, so a score can reach 4; 0 rows scored by this study yet.

**Recomputed by.** `glm_universal.knowledge.definition_grade_two.definition_grade_two_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 608; pre-registered before any code or new score measurement).*

## 1. The measure

The measure is Phase 155's and Phase 208's, unchanged: Appendix E has 27 `(term, gloss)` entries, 22 answer and 5 refuse under the held-out context ranking; an answer agrees when it shares at least 2 content words with its gloss, with the term's own words left out.

This round scores the current stored 22 rows of `knowledge/definition_grade.json` again. The stored source digest is fresh against the current tree. This is a re-reading of the same 22 answers, not a fresh corpus reading; no term is dropped and no new answer is asked.

## 2. The score, declared first

A 0–4 score read off the answer's own description:

| part | points when |
|---|---|
| **two-way base** | **2 points** when pattern strength is at most 2 **and** context support is at least 2 — the conjoined strong grade of Phase 168 |
| **stronger pattern** | **1 point** when pattern strength is at most 1 |
| **written source** | **1 point** when the source is the written tier (`tier-0` or `state document`) |

The score is the sum, 0 to 4. The bands are low 0–1, middle 2 and top 3–4. A refused term is counted apart and named, as before.

## 3. The marks

| mark | met when |
|---|---|
| **H1** | the top band's agreement rate is at least 25 points above the bottom band's, with at least 3 answered terms in each band |
| **H2** | the top band is worth reading: at least two thirds of its answers agree, and it holds at least 3 terms |
| **H3** | the score orders: agreement falls strictly top > middle > low, each band holding at least 3 answered terms |
| **H4** | the grade is reported: every answered term carries the score and its parts, 22 of 22 |
| **H5** | the corpus-order control: the same three bands cut by the answer's address have a top-minus-bottom gap of at most 10 points |

## 4. What would count against

H1 or H3 missed means the score does not order agreement, even though it can reach its top band. H2 missed means the top band is not trustworthy. H4 missed means the score is not carried by every answer. H5 missed means the order is the corpus position, not the score. A miss is kept as a miss.

## 5. What this study does not claim

It does not widen the glossary beyond the 22 answered terms, and it does not take a fresh answer on a new corpus. The sample is small, agreement by 2 shared content words is a crude test, and no term is dropped. It does not change which answer `define` returns and does not print the grade on `corpus --ask`. It runs no held check, stored retake or Lean build (Q-002, Q-003) and claims no Lean verification.

## 6. Files and scope

The pre-registration touches only this study and its manifest. The later edit adds `knowledge/definition_grade_two.py` and its focused test, updates the study manifest, `WORK.yaml`, `STATUS.md`, `DIGEST.md` and the wiring census pins. It does not edit `definition_grade.py` or its stored measurement.
