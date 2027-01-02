# Definition grade, second pass — a score that can reach its top band

## Tier 0 — the coarse read

**Question.** Can a definition-grade score that can reach its top band — built from the answer's own declared parts of strength, source and context support — predict agreement with the held-out glossary better than the equal-weight score of Phase 208?

**Verdict.** Yes, it reaches its top band and orders agreement, with one mark missed. The 0–4 score puts 12 of the 22 answered terms in its top band (7 agree, 58.3%), 7 in the middle (3 agree, 42.9%) and 3 in the low band (0 agree, 0.0%). H1, H3, H4 and H5 hold: the top-minus-low gap is 58.3 points, the bands fall strictly top > middle > low, all 22 terms carry the score and its parts, and the corpus-order control gap is −19.6 points. H2 misses: the top band agrees 7 of 12 (58.3%), below the declared two-thirds bar, so the top band is not yet worth reading on this small sample.

**Deciding figure.** 4 of 5 marks met (H1, H3, H4, H5); H2 missed: scores 0 for 1 term, 1 for 2, 2 for 7, 3 for 12, 4 for none; bands low 0 of 3, middle 3 of 7, top 7 of 12; top-minus-low gap 58.3 points; control top-minus-low gap −19.6 points; 22 of 22 terms described; 0 float sites; 4 tests pass in `test_definition_grade_two.py`.

**Recomputed by.** `glm_universal.knowledge.definition_grade_two.definition_grade_two_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 608; pre-registered in `cc3c9267` before any code or new score measurement, then measured on the current stored rows).*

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

The pre-registration touched only this study and its manifest. The later edit adds `knowledge/definition_grade_two.py` and its focused test, updates the study manifest, `WORK.yaml`, `STATUS.md`, `DIGEST.md` and the wiring census pins. It does not edit `definition_grade.py` or its stored measurement.

## 7. Result

Measured 2 January 2027 on the current fresh stored Phase 208 rows; no fresh corpus answer was asked.

| score | terms | agree |
|---|---|---|
| 0 | 1 | 0 |
| 1 | 2 | 0 |
| 2 | 7 | 3 |
| 3 | 12 | 7 |
| 4 | 0 | 0 |

| band | terms | agree | rate |
|---|---|---|---|
| low 0–1 | 3 | 0 | 0.0% |
| middle 2 | 7 | 3 | 42.9% |
| top 3–4 | 12 | 7 | 58.3% |

* **H1 met.** The top band is 58.3% against the low band's 0.0%, a gap of 58.3 points, above the 25-point bar; both bands hold at least 3 terms (12 and 3).
* **H2 missed.** The top band agrees 7 of 12 (58.3%), below the declared two-thirds bar (8 of 12); 12 terms meet the floor of 3.
* **H3 met.** Agreement falls strictly top 58.3% > middle 42.9% > low 0.0%, with 12, 7 and 3 terms.
* **H4 met.** All 22 answered terms carry the score and all three parts; the 5 refused terms (`TGIC`, `Construction A/B/C`, `Hull certificate`, `Query kind`, `Licensing`) stay named apart.
* **H5 met.** Cutting the same three bands by the answer's address gives control rates 4 of 7 (57.1%), 3 of 7 (42.9%) and 3 of 8 (37.5%); the top-minus-bottom gap is −19.6 points, under the 10-point ceiling.
* **Reading.** The score can reach its top band and its bands fall in the declared order, so the conjoined base plus two parts corrects the Phase 208 inversion. The top band is not yet trustworthy: 7 of 12 is below two thirds. The top band is made mostly of the stronger-pattern bonus (10 of 12 terms) and only 2 written-source terms; the score's separation is therefore a pattern-strength reading on this small sample, not a validated grade.
* **Scope.** `definition_grade.py` and its stored measurement were not edited; the 22 rows come from the fresh stored digest. No held check, stored retake or Lean build ran.
