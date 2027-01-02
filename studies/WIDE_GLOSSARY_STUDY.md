# Widening the definition glossary

## Tier 0 — the coarse read

**Question.** When the held-out definition glossary grows beyond the paper's Appendix E with two supplied glossary blocks, does `define` answer more than the 22 terms already answered, and keep the old 22?

**Verdict.** All five marks are met. The wider glossary holds 37 entries (27 from Appendix E and 10 from two supplied blocks); `define` answers 25 of 37: the old 22 are still answered and three terms are added (`Heat`, `Rank`, `Observer`). The three added answers all grade 0 and do not agree, so the glossary is wider in coverage, not in agreement. The wider hold-out removes 19 sentences and leaks 0.

**Deciding figure.** 5 of 5 marks met (W1–W5): 37 entries (27 + 10); 25 of 37 answered (22 old + 3 new: `Heat`, `Rank`, `Observer`); 10 agree of 37; 19 sentences held out; 0 leaks; 25 of 25 described; 0 float sites; 4 tests pass in `test_wide_glossary.py`.

**Recomputed by.** `glm_universal.knowledge.wide_glossary.wide_glossary_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 609; pre-registered in `117a4381` before any code or wider-glossary measurement, then measured on the current corpus).*

## 1. The measure

The measure is Phase 155's and Phase 208's, unchanged: an answer **agrees** with its gloss when it shares at least 2 content words with the gloss, with the term's own words left out. The held-out corpus, the context ranking and `define` are the same as `corpus define` uses.

This round widens the glossary beyond the 27 entries of Appendix E of `studies/GLM_ACADEMIC_PAPER.md` and asks `define` for every entry in the wider list once. It asks a fresh answer on the current corpus under the wider hold-out; it does not overwrite the Phase 208 stored measurement.

## 2. The wider glossary, declared first

The wider list has 37 entries in this order: the 27 Appendix E entries first, then two supplied glossary blocks of 5 entries each.

* **Appendix E** of `studies/GLM_ACADEMIC_PAPER.md`: the 27 entries `glossary.GLOSSARY` already reads (22 answer and 5 refuse under the current corpus).
* **Thermomechanical friction block** of `source_material/done/GLM_19OCT26_1.md`, section `## Part I — Thermomechanical Friction extension`: the 5 consecutive bullet entries `**Term:** gloss` there — `Heat`, `Actuation`, `Thermal expansion`, `Thermoelectric generation`, `Sintering`.
* **Dimension vocabulary block** of `source_material/ToDo/spatial_arithmetic_study/aristotle/05/DIMENSION_MAP.md`, section `## Vocabulary`: the 5 consecutive bullet entries `**Term:** gloss` there — `Dimension / ambient dimension`, `Rank`, `Projection / puncturing`, `Lens`, `Observer`.

The term is the text before the colon and the gloss the text after it; a term written with a slash is asked as written. The supplied files are read only and are not edited.

**The hold-out.** Every sentence of the corpus whose token sequence contains any of the 37 glosses as a contiguous run is removed before `define` is asked (`glossary.hold_out` with the wider entries). Nothing else is removed. A leak is an answer or control sentence holding a gloss run; the target is 0 leaks.

**The control.** Each term's first mention in the held-out corpus, and each answer graded against the next term's gloss in the wider order, are recorded as in Phase 155.

## 3. The marks

| mark | met when |
|---|---|
| **W1** | the wider list holds 37 entries: 27 from Appendix E and 10 from the two supplied blocks, in the declared order, with no duplicate terms |
| **W2** | `define` answers more than 22 terms of the wider list (at least 23 of 37) |
| **W3** | all 22 terms answered under Phase 208 are still answered under the wider hold-out (`Carrier`, `MOG`, `NRCI`, `TAX`, `TCT`, `UBP`, `GLM`, `Delta-Sigma`, `Golay code`, `Leech lattice`, `Griess algebra`, `Wobble signature`, `Escalation`, `Refinement`, `Deep hole`, `Register`, `Named refusal`, `Faculty`, `Tier 0`, `Inline figure`, `Sign-off ledger`, `Sandbox`) |
| **W4** | the hold-out is clean: 0 leaks across answers, top-three answers and first-mention controls, and at least one sentence is removed from the corpus |
| **W5** | every one of the 37 entries has a row: an answered term carries its address, grade, agreement and description parts, and a refused term is named with its mention count |

## 4. What would count against

W1 missed means the wider list was not the declared one. W2 missed means the wider list does not answer beyond the 22 terms already answered, so it is not a wider answered glossary. W3 missed means the wider hold-out cost an old answered term, and that loss is reported term by term. W4 missed means a gloss leaked into an answer or control. W5 missed means an entry was dropped or a row is incomplete. A miss is kept as a miss.

## 5. What this study does not claim

It does not change the Phase 208 stored measurement or its 22 rows, and it does not edit `glossary.py`. Adding 10 entries is a test of whether the glossary can widen at all, not a claim that the wider list is large or representative. Agreement by 2 shared content words is a crude test, and no term is dropped. It runs no held check, stored retake or Lean build (Q-002, Q-003) and claims no Lean verification.

## 6. Files and scope

The pre-registration touched only this study and its manifest. The later edit adds `knowledge/wide_glossary.py` and its focused test, updates this earlier pre-registration into the final result, updates the study manifest, `WORK.yaml`, `STATUS.md`, `DIGEST.md` and the wiring census pins. It reads the supplied glossary files without editing them and does not edit `glossary.py` or any stored measurement.

## 7. Result

Measured 2 January 2027 on the current corpus (5,906 documents, 362,864 sentences) under the wider hold-out; no stored measurement was overwritten.

| group | terms | answered | agree |
|---|---:|---:|---:|
| Appendix E | 27 | 22 | 10 |
| thermomechanical friction | 5 | 1 | 0 |
| dimension vocabulary | 5 | 2 | 0 |
| **total** | **37** | **25** | **10** |

* **W1 met.** The wider list holds 37 entries: 27 Appendix E entries and 10 supplied entries (5 friction, 5 dimension), in the declared order, with no duplicate terms. The parser joins wrapped bullet lines, so `Lens` keeps its full gloss.
* **W2 met.** `define` answers 25 of 37 terms, above the 22-term bar. The three added answered terms are `Heat` (friction), `Rank` and `Observer` (dimension). All three have grade 0 and `agrees=False`; the seven added refused terms are `Actuation`, `Thermal expansion`, `Thermoelectric generation`, `Sintering`, `Projection / puncturing`, `Lens` and `Dimension / ambient dimension`.
* **W3 met.** All 22 terms answered under Phase 208 are still answered under the wider hold-out; the original five Appendix E refusals (`TGIC`, `Construction A/B/C`, `Hull certificate`, `Query kind`, `Licensing`) stay refused. Appendix E agreement stays 10 of 22.
* **W4 met.** The wider hold-out removes 19 sentences (362,864 to 362,845) and leaks 0 across answers, top-three answers and first-mention controls.
* **W5 met.** All 37 entries have a row: 25 answered rows carry address, grade, agreement and description parts, and 12 refused rows are named with their mention counts; 25 of 25 described.
* **Overall figures.** Own-gloss total 32, first-mention control 35, mismatched-gloss total 7; wins 10, losses 12; 11 of 37 have an agreeing answer in their first three. The wider glossary meets the coverage aim (25 > 22), but the added answered terms add no agreement: the glossary is wider, not yet better graded.
* **Scope.** `glossary.py`, the Phase 208 stored measurement and the supplied glossary files were not edited. No held check, stored retake or Lean build ran.
