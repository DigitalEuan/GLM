# Definition extraction hygiene on the wider glossary

## Tier 0 — the coarse read

**Question.** On the wider 37-entry held-out glossary, does a gloss-blind hygiene filter on `define`'s defining candidates recover agreement on the added terms and keep the context baseline?

**Verdict.** Pre-registered, not yet measured. This document declares the candidate inspection for `Heat`, `Rank` and `Observer` and the gloss-blind extraction filter before any code or filtered measurement exists.

**Deciding figure.** Pre-registered only: no filtered measurement has run; the baseline is the Phase 609 context result of 25 answered, 10 agree and own-gloss total 32.

**Recomputed by.** `glm_universal.knowledge.definition_hygiene.definition_hygiene_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 611; pre-registered before any code or filtered measurement).*

## 1. The measure

The measure is Phase 155's and Phase 609's, unchanged. The wider glossary holds the same 37 entries as `WIDE_GLOSSARY_STUDY`: 27 from Appendix E, 5 thermomechanical terms and 5 dimension terms from supplied blocks. The same hold-out removes every sentence holding any wider gloss. An answer agrees with its gloss when it shares at least 2 content words with the gloss, with the term's own words left out.

The baseline is the context ranking of Phase 609: 25 of 37 terms answered, 10 agree, own-gloss total 32, first-mention control total 35, mismatched-gloss total 7, wins 10 and losses 12. This round runs the same `define` on the same held-out corpus, filters its candidates with a gloss-blind rule, keeps the context order among the survivors, and grades the first survivor. It does not edit `answer.py`, `glossary.py`, `wide_glossary.py`, `grade_ranked_define.py` or any stored measurement.

## 2. What the candidate inspection showed

Before declaring the rule, the candidates and first-mention controls of the three added answered terms were read on the held-out corpus.

* **Heat.** 647 held mentions and 15 defining candidates. The gloss is the supplied thermomechanical block entry, whose own sentence is held out. The top candidates are relation expressions of the form `heat : temperature :: force : ?`, matched by `gloss::` because a colon follows the term after a space; the first is a state-document sentence saying that expression is refused. The first-mention control is a table row in `CAPABILITY_ASSESSMENT.md` holding the same analogy. All 15 candidates share 0 content words with the gloss.
* **Rank.** 1,400 held mentions and 5 defining candidates. The gloss is the supplied dimension block entry, whose own sentence is held out. The candidates are other senses of the word: statistical rank ("A rank is one more than the readings above"), a ranking over a table, a resolved perspective, and an operational resolution level. The first-mention control is a table row in `DIGEST.md` that mentions "rank 1". All 5 candidates share 0 content words with the gloss.
* **Observer.** 850 held mentions and 8 defining candidates. The gloss is the supplied dimension block entry, whose own sentence is held out. The candidates are supplied spatial-arithmetic titles and code notes: the first is the code-comment line `THE OBSERVER: decode clusters, decode opcode, compute result ----`, and the next three are em-dash title lines such as `OBSERVER — Active Execution Engine`. The first-mention control is a table row in `DIGEST.md` from `WIDE_GLOSSARY_STUDY`. All 8 candidates share 0 content words with the gloss.
* **Related extraction artefacts.** The same inspection found `Escalation`'s first eight candidates are lines from stored JSON reports under `source_material/` (`escalation: survives every scale read, up to 100000; ...`), which `source_of` labels `archive or supplied` because the folder overrides the data-file extension. `TAX` and `UBP` also have first candidates from data files. `Refinement`'s first candidate is a Markdown heading line.

These findings name the extraction artefacts the rule below removes. They are read off the candidate text, address and pattern, never off the gloss.

## 3. The hygiene rule, declared first

For each term of the wider glossary:

1. Ask `define` under the context ranking and keep all its defining candidates in that order, with each candidate's text, address, pattern, strength, source and support.
2. Drop a candidate when **any** of these three gloss-blind rules fires:
   * **D — data-file source:** the candidate's document path is not prose (`.md`, `.markdown`, `.txt`), Lean (`.lean`) or Python (`.py`), so on extension it is a data file such as `.json` or `.csv`, even under `source_material/` or `archive/`. A stored measurement or data file reports an earlier answer and is not a definition source.
   * **C — detached colon:** the candidate's pattern is `gloss::` with a colon separator and whitespace stands between the term and the colon, as in `heat : temperature :: force : ?`. A colon separator must attach to the term as a label (`Term: gloss` or `**Term:** gloss`); a spaced colon belongs to a relation or analogy expression.
   * **T — heading or title:** the candidate's sentence is a Markdown heading (`glossary.is_heading`), **or** its pattern is a gloss separator (`gloss::`, `gloss:—`, `gloss:–`, `gloss:-`), its one-line text holds at most 12 tokens, and it has no sentence-ending punctuation (`.`, `!` or `?` after trailing emphasis or quotes). Such a line is a title or heading, not a defining sentence.
3. Keep the surviving candidates in their existing context order (support high to low, ties in define's order). The first survivor is the answer and the first three survivors are the top-three set for the top-three agreement count.
4. Grade the first survivor against its own gloss with the Phase 155 rule, and against the next term's gloss in the wider order. A term with no survivor is refused with the named reason `filtered: no definition candidate survived the hygiene rules` and scores 0. Each row records the baseline (unfiltered context) first grade, whether the first answer moved, and how many candidates each rule removed.

The rule reads only the term, the candidate's text, pattern and document path. It never reads the gloss.

## 4. The marks

| mark | met when |
|---|---|
| **H1** | the run covers all 37 entries in 37 rows, with 0 leaks across answers, top-three answers and first-mention controls, at least one sentence held out, every answered row described and every refused row named |
| **H2** | the filter acts and leaves no artefact: across the run, rule D removes at least 1 candidate, rule C removes at least 1 candidate and rule T removes at least 1 candidate, and no kept first answer is a data-file source, a detached-colon candidate or a heading/title |
| **H3** | the answered set is the same 25 terms as the Phase 609 context baseline (25 answered, no term lost) |
| **H4** | the filtered first answers agree on at least 11 of the answered terms and the own-gloss total is greater than the baseline 32 and at least twice the mismatched-gloss total |
| **H5** | at least one of the three added answered terms (`Heat`, `Rank`, `Observer`) agrees with its gloss |

The baseline figures are those recorded by Phase 609; the live run recomputes the baseline on the same rows as a guard and reports both.

## 5. What would count against

H1 missed means the run is incomplete or leaked. H2 missed means a declared artefact rule did not fire or an artefact first answer survived. H3 missed means the filter cost an answered term. H4 missed means agreement did not rise above the context ranking or the total did not beat both the baseline and the mismatched control. H5 missed means no added term agrees, so the wider glossary still adds no agreement. A miss is kept as a miss.

## 6. What this study does not claim

It does not change the default `define` extraction, `answer.py`, `corpus define`, or any stored measurement. It tests one declared hygiene filter on the wider list; it does not widen the glossary further or claim that a title rule is a full definition grammar. Agreement by 2 shared content words is a crude test, and the three added terms may still have no agreeing candidate in the held-out corpus because their defining sentences are held out. No held check, stored retake or Lean build runs (Q-002, Q-003) and no Lean verification is claimed.

## 7. Files and scope

The pre-registration touched only this study and its manifest. The later edit adds `knowledge/definition_hygiene.py` and its focused test, updates this study with the result, updates the manifest, `WORK.yaml`, `STATUS.md`, `DIGEST.md` and the wiring census pins. It reads `answer.py`, `glossary.py` and `wide_glossary.py` without editing them, writes no stored measurement, and does not edit any stored study measurement.
