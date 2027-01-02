# Grade-ranked definition answers on the wider glossary

## Tier 0 — the coarse read

**Question.** On the wider 37-entry held-out glossary, can ordering `define`'s defining candidates by the Phase 608 0–4 score make the first answer agree more often and make at least one added term agree?

**Verdict.** Only 2 of 5 marks are met (R1, R2). Ordering candidates by the Phase 608 score moved 7 of 25 first answers, but agreement is 9 against baseline 10 and the own-gloss total is 27 against baseline 32; all three added terms still agree 0. The ranked rule does not order candidates better than context ranking, and the declared miss is kept.

**Deciding figure.** 2 of 5 marks met (R1, R2); R3, R4 and R5 missed: 37 rows, 25 answered, 19 sentences held out, 0 leaks; ranked agree 9 against baseline 10; ranked total 27 against baseline 32; moved 7; wins 10, losses 7; control 35; mismatched 7; added terms 0 of 3 agree; 0 float sites; 4 tests pass in `test_grade_ranked_define.py`.

**Recomputed by.** `glm_universal.knowledge.grade_ranked_define.grade_ranked_define_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 610; pre-registered in `d024b5f0`, wording corrected in `d9256f36` before any code or ranked measurement, then measured on the current corpus).*

## 1. The measure

The measure is Phase 155's and Phase 609's, unchanged. The wider glossary has the same 37 entries as `WIDE_GLOSSARY_STUDY`: 27 from Appendix E, 5 thermomechanical terms and 5 dimension terms from supplied blocks. The same hold-out removes every sentence holding any wider gloss. An answer agrees with its gloss when it shares at least 2 content words with the gloss, with the term's own words left out.

The baseline is the context ranking of Phase 609: 25 of 37 terms answered, 10 agree, own-gloss total 32, first-mention control total 35, mismatched-gloss total 7, wins 10 and losses 12. This round runs the same `define` on the same held-out corpus but orders its candidate answers by a declared score. It does not edit `answer.py`, `glossary.py`, `wide_glossary.py` or any stored measurement.

## 2. The ranking rule, declared first

For each term of the wider glossary:

1. Ask `define` under the context ranking and keep all its defining candidates in that order, with each candidate's `strength`, `source` and `support`.
2. Score each candidate with the Phase 608 0–4 score: 2 points when `strength <= 2` and `support >= 2`; 1 point when `strength <= 1`; 1 point when `source` is written (`tier-0` or `state document`).
3. Order the candidates by score high to low, keeping the context order on equal scores. The first answer is the highest, and the first three in that order are the top-three set for the top-three agreement count.
4. Grade the first answer against its own gloss with the Phase 155 rule, and against the next term's gloss in the wider order.

The ranking reads only the candidate's own description, never the gloss. A refused term stays refused and scores 0. Each row also records the baseline (context-ranked) first grade and whether the ranked first answer moved from the context first answer.

## 3. The marks

| mark | met when |
|---|---|
| **R1** | the run covers all 37 entries in 37 rows, with 0 leaks, at least one sentence held out, and every answered row described |
| **R2** | the answered set is the same as the baseline's 25 terms (25 answered, no term lost) |
| **R3** | the ranked first answers agree on at least 11 of 25 answered terms (more than the baseline 10) |
| **R4** | at least one of the three added answered terms (`Heat`, `Rank`, `Observer`) agrees with its gloss |
| **R5** | the ranked own-gloss total is greater than the baseline 32 and at least twice the mismatched-gloss total |

The baseline figures are those recorded by Phase 609; the live run recomputes the baseline on the same rows as a guard and reports both.

## 4. What would count against

R1 missed means the run is incomplete or leaked. R2 missed means the ranking changed which terms answer, which it should not. R3 missed means agreement did not rise above the context ranking. R4 missed means no added term agrees, so the wider glossary still adds no agreement. R5 missed means the total did not beat the context ranking or the mixed-gloss control. A miss is kept as a miss.

## 5. What this study does not claim

It does not change the default `define` ranking or `corpus define`; it measures an experimental ordering on the wider list. It does not widen the glossary further and does not edit the stored Phase 208 or Phase 609 figures. The Phase 608 score is a small-sample description and its top band missed its own precision bar; using it to order candidates tests that score, not a proven grade. Agreement by 2 shared content words is a crude test. No held check, stored retake or Lean build runs (Q-002, Q-003) and no Lean verification is claimed.

## 6. Files and scope

The pre-registration touched only this study and its manifest. The later edit adds `knowledge/grade_ranked_define.py` and its focused test, updates this study with the result, updates the manifest, `WORK.yaml`, `STATUS.md`, `DIGEST.md` and the wiring census pins. It reads `wide_glossary.py` and `definition_grade_two.py` without editing them, writes no stored measurement, and does not edit `answer.py` or `glossary.py`.

## 7. Result

Measured 2 January 2027 on the current corpus under the wider hold-out; no stored measurement was overwritten.

| figure | baseline (context) | grade-ranked |
|---|---:|---:|
| answered | 25 | 25 |
| agree | 10 | 9 |
| own-gloss total | 32 | 27 |
| mismatched total | 7 | 7 |
| first-mention control total | 35 | 35 |
| wins / losses | 10 / 12 | 10 / 7 |
| top-three agree | 11 | 13 |

* **R1 met.** All 37 entries have a row; 25 are answered and described, 12 are refused with names; 19 sentences are held out and leaks are 0.
* **R2 met.** The answered set is the same 25 terms as the context baseline.
* **R3 missed.** The ranked first answers agree 9 of 25, below the declared 11 of 25 and one less than the baseline 10.
* **R4 missed.** None of the three added terms agrees: `Heat`, `Rank` and `Observer` all stay at grade 0 and are not moved by the score.
* **R5 missed.** The ranked own-gloss total is 27, below the baseline 32 (it is still at least twice the mismatched total 7).
* **Moves.** The score moved 7 first answers, all Appendix E terms: `Carrier`, `NRCI`, `Golay code`, `Leech lattice`, `Escalation`, `Register` and `Tier 0`. It lost two agreeing answers (`NRCI` 4 to 0, `Tier 0` 3 to 0) and gained one (`Escalation` 0 to 2); the other four kept their grade. The three added terms did not move.
* **Reading.** The Phase 608 score does not order candidates better than context ranking on this wider list: it lowers agreement and the total, and leaves the added terms without agreement. The declared miss is kept; the default `define` stays on context ranking, and no file of the earlier scoring modules or stored measurements was edited.
* **Scope.** No held check, stored retake or Lean build ran; `answer.py`, `glossary.py`, `wide_glossary.py`, `definition_grade_two.py` and the stored measurements were not edited. The pre-registration wording “last three” was corrected to “first three” before measurement in `d9256f36`.
