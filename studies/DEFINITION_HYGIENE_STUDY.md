# Definition extraction hygiene on the wider glossary

## Tier 0 — the coarse read

**Question.** On the wider 37-entry held-out glossary, does a gloss-blind hygiene filter on `define`'s defining candidates recover agreement on the added terms and keep the context baseline?

**Verdict.** Four of 5 marks are met (H1, H2, H3, H4); H5 is missed. The hygiene filter removed 67 candidates (31 data file, 14 detached colon, 36 heading or title) and moved 5 of 25 first answers; agreement is 11 against baseline 10 and the own-gloss total is 35 against 32, but none of the three added terms agrees.

**Deciding figure.** 4 of 5 marks met (H1-H4); H5 missed: 37 rows, 25 answered, 19 sentences held out, 0 leaks; rule counts data file 31, detached colon 14, heading or title 36; removed 67; moved 5; agree 11 against baseline 10; own-gloss total 35 against baseline 32; control 35; mismatched 7; wins 11, losses 5; top-three agree 12; added terms 0 of 3 agree; 0 float sites; 4 tests pass in `test_definition_hygiene.py`.

**Recomputed by.** `glm_universal.knowledge.definition_hygiene.definition_hygiene_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 611; pre-registered in `f3bb2d4c` before any code or filtered measurement, then measured on the current corpus).*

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

## 8. Result

Measured 2 January 2027 on the current corpus under the wider hold-out; no stored measurement was overwritten. Four of the five marks are met: H1, H2, H3 and H4.

| figure | baseline (context) | hygiene filter |
|---|---:|---:|
| answered | 25 | 25 |
| agree | 10 | 11 |
| own-gloss total | 32 | 35 |
| mismatched total | 7 | 7 |
| first-mention control total | 35 | 35 |
| wins / losses | 10 / 12 | 11 / 5 |
| top-three agree | 11 | 12 |

* **H1 met.** All 37 entries have a row; 25 are answered and described, 12 are refused with names; 19 sentences are held out and leaks are 0.
* **H2 met.** The filter acts and leaves no artefact: rule D removed 31 candidates, rule C removed 14 candidates and rule T removed 36 candidates (67 candidates removed in total, because one candidate can fire more than one rule), and no kept first answer is a data-file source, detached-colon candidate or heading/title (0 artefact first answers).
* **H3 met.** All 25 baseline answered terms are still answered; the refused set is unchanged (7 supplied terms plus the 5 Appendix E refusals).
* **H4 met.** Agreement rises to 11 from 10, the own-gloss total rises to 35 from 32, and 35 is at least twice the mismatched total of 7.
* **H5 missed.** None of the three added terms agrees: `Heat`, `Rank` and `Observer` all stay at grade 0.
* **Moves.** The filter moved 5 of 25 first answers. `Escalation` improved from grade 0 to grade 2 and now agrees, because 20 JSON report candidates and 17 title candidates were removed and the state-document sentence `Escalation is not free ...` is first. `UBP` moved from a JSON report to a sentence of grade 1 (still not agreeing). `TAX` moved from a JSON report to a README sentence but stayed at grade 0. `Heat` moved from the analogy sentence `heat : temperature :: force : ?` to the docstring sentence ``heat`` is only a lexicon concept, still at grade 0; 14 detached-colon candidates were removed. `Observer` moved from the code-comment title `THE OBSERVER: ...` to a supplied notes sentence, still at grade 0; 4 title candidates were removed. `Rank` did not move: none of its 5 candidates fires any rule, and its first answer stays the statistical `A rank is one more than the readings above` at grade 0.
* **Reading.** Extraction hygiene improves the wider glossary result: agreement 11 against 10 and own-gloss total 35 against 32, with one new agreeing term (`Escalation`) and no baseline term lost. The added terms still add no agreement: their own defining sentences are held out, `Heat` keeps one non-defining candidate after the detached-colon rule, and `Rank` has only other senses in its candidate set. The default `define` stays unchanged; the filter is measured here only, and the declared miss H5 is kept.
* **Scope.** No held check, stored retake or Lean build ran; `answer.py`, `glossary.py`, `wide_glossary.py`, `grade_ranked_define.py` and the stored measurements were not edited.
