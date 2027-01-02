# Gloss-blind definition shapes for the added terms

## Tier 0 — the coarse read

**Question.** On the wider 37-entry held-out glossary, do two gloss-blind extraction shapes (an extended colon subject and a colon-introduced "X as Y" phrase) added to `define`'s candidates and filtered by the Phase 611 hygiene rules give an agreeing candidate for Heat, Rank or Observer and keep the hygiene baseline?

**Verdict.** Pre-registered, not yet measured. This document records the inspection of why the three added terms still have no agreeing candidate under the hygiene filter, and declares two gloss-blind extraction shapes and the marks before any code or shape measurement exists.

**Deciding figure.** Pre-registered only: no shape measurement has run; the baseline is the Phase 611 hygiene result of 25 answered, 11 agree and own-gloss total 35, and the Phase 609 context baseline of 25 answered, 10 agree and own-gloss total 32.

**Recomputed by.** `glm_universal.knowledge.definition_shape.definition_shape_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 612; pre-registered before any code or shape measurement).*

## 1. The measure

The measure is Phase 155's, Phase 609's and Phase 611's, unchanged. The wider glossary holds the same 37 entries as `WIDE_GLOSSARY_STUDY`: 27 from Appendix E, 5 thermomechanical terms and 5 dimension terms from supplied blocks. The same hold-out removes every sentence holding any wider gloss. An answer agrees with its gloss when it shares at least 2 content words with the gloss, with the term's own words left out.

The baseline is the Phase 611 hygiene result: 25 of 37 terms answered, 11 agree, own-gloss total 35, mismatched total 7, first-mention control total 35. This round keeps the Phase 611 hygiene filter, adds candidates from two new gloss-blind sentence shapes before ranking, and grades the first survivor. It does not edit `answer.py`, `glossary.py`, `wide_glossary.py`, `definition_hygiene.py`, `grade_ranked_define.py` or any stored measurement.

## 2. What the candidate inspection showed

Before declaring the shapes, the kept candidates of the three added terms were read on the held-out corpus under the Phase 611 hygiene filter.

* **Heat.** The gloss is the supplied thermomechanical block entry, whose own sentence is held out. Of 15 defining candidates, the hygiene filter removes 14 detached-colon analogy lines (`heat : temperature :: force : ?` and its relatives) and keeps one docstring line, ```heat`` is only a lexicon concept ...`, at grade 0. All 15 candidates share 0 content words with the gloss. In the held corpus, 4 mentions have grade 2 or more; one is a real gloss phrase in `studies/GLM_ACADEMIC_PAPER.md` (grade 2, sharing `concentration` and `disagreement`): "... through a thermomechanical analogy: heat as concentration or disagreement, and an actuation that answers it." `define` skips it because `heat` stands after a colon and is followed by `as`, which no declared pattern matches.
* **Rank.** The gloss is the supplied dimension block entry, whose own sentence is held out (in both supplied copies). The 5 candidates all survive the hygiene filter and are other senses of the word (statistical rank in the fold machine, a ranking over a table, a resolved perspective, an operational resolution level); all 5 are grade 0 and share 0 content words with the gloss. In the held corpus, 14 mentions have grade 2 or more; one is a real definition that opens with the term (grade 2, sharing `number` and `image`): `rank of map G -> F2^len : number of distinct images` in `source_material/ToDo/dimensions_aristotle/lattice_studies/experiments/design/tag_vectors.py`. `define` skips it because its `gloss::` pattern requires the colon directly after the term, not at the end of a short subject phrase.
* **Observer.** The gloss is the supplied dimension block entry, whose own sentence is held out (in both supplied copies). Of 8 defining candidates, the hygiene filter removes 4 titles or headings (`THE OBSERVER: ...`, `OBSERVER — ...`) and keeps 4 lines about the spatial-arithmetic observer algorithm and the active engine; all 8 are grade 0 and share 0 content words with the gloss. In the held corpus, 8 mentions have grade 2 or more, but none defines the gloss sense; the closest is the long line `**Observer-lens symmetry:** a statistic retains only code symmetries ...` (grade 2), a symmetry statement whose clause after the colon is far longer than a short gloss, so the extended-colon shape below does not admit it.
* **Why the hygiene filter alone cannot recover them.** After the hygiene filter every kept candidate of the three terms has grade 0, so no ordering or selection among those candidates can produce agreement. The missing piece is extraction of the two held-out shapes above, not further filtering.
* **Own sources are not evidence.** This study document, its module and its test quote the inspection sentences above, so a first live read caught those self-quotes as candidates (recorded here before any result). The candidate pool for every term excludes the three files this study creates (`studies/DEFINITION_SHAPE_STUDY.md`, `knowledge/definition_shape.py`, `tests/test_definition_shape.py`) before the context and hygiene baselines are computed. The exclusion reads only the candidate's document path, never the gloss.

These findings are read off the candidate text, address, position and pattern, never off the gloss.

## 3. The shapes, declared first

For each term of the wider glossary:

1. Ask `define` under the context ranking and keep all its defining candidates in that order, with each candidate's text, address, pattern, strength, source and support.
2. Extract two further gloss-blind shapes from the held-out corpus:
   * **S — extended colon gloss (`gloss:ext-colon`).** The sentence holds the term at `define`'s own opening position (first tokens, after one determiner, or after a leading list number); a colon `:` stands after the term with at most 12 tokens between the end of the term and the colon and no sentence-ending punctuation (`.`, `!`, `?`) before it; the text after the colon holds at least 1 and at most 12 tokens and is not a label by `answer._is_label`; the sentence is not a heading and not a table row of more than two cells. The gloss is the text after the colon.
   * **A — colon-introduced "X as Y" gloss (`gloss:as`).** A colon stands before the term in the sentence and the term is the first word of the clause after that colon, ignoring emphasis marks and whitespace; the next token after the term is `as`; the text after `as` holds at least 1 and at most 12 tokens; the sentence is not a heading and not a table row of more than two cells.
3. Before any baseline or ranking, drop candidates from the three files this study creates (`studies/DEFINITION_SHAPE_STUDY.md`, `knowledge/definition_shape.py`, `tests/test_definition_shape.py`), whose inspection quotes would otherwise supply the shape examples themselves. Each shape candidate has strength 4 and its source rank from `answer.source_of`; its context support is counted with `answer.support` against the term's sentence-scale context words from `answer.context`. A shape candidate whose token sequence is already a `define` candidate is dropped (the better order by source rank, strength and corpus order is kept).
4. Rank the combined candidates by context support high to low, then `define`'s own order (source rank, pattern strength, corpus order); then apply the Phase 611 hygiene filter (rules D data file, C detached colon, T heading or title) unchanged.
5. The first survivor is the answer and the first three survivors are the top-three set. Grade the first survivor against its own gloss with the Phase 155 rule, and against the next term's gloss in the wider order. Record whether any kept candidate agrees, whether the first answer moved from the Phase 611 hygiene first answer and from the context baseline, and how many candidates each shape added.

The shapes and the filter read only the term, the candidate's text, pattern and document path. They never read the gloss.

## 4. The marks

| mark | met when |
|---|---|
| **S1** | the run covers all 37 entries in 37 rows, with 0 leaks across answers, top-three answers and first-mention controls, at least one sentence held out, every answered row described and every refused row named |
| **S2** | both shapes act: across the run, the extended-colon shape adds at least 1 candidate and the colon-as shape adds at least 1 candidate, and no kept first answer fires a Phase 611 hygiene rule |
| **S3** | the answered set is the same 25 terms as the Phase 611 hygiene baseline (25 answered, no term lost) |
| **S4** | at least one of the three added terms (`Heat`, `Rank`, `Observer`) has an agreeing candidate in its kept candidate list (grade at least 2 against its own gloss) |
| **S5** | the first answers do not fall below the hygiene baseline: agree at least 11, own-gloss total at least 35, and own-gloss total at least twice the mismatched-gloss total |

The baseline figures are those recorded by Phase 611 and Phase 609; the live run recomputes the context and hygiene baselines on the same rows as guards and reports them.

## 5. What would count against

S1 missed means the run is incomplete or leaked. S2 missed means a declared shape did not add a candidate, or a hygiene artefact survived as a first answer. S3 missed means the added candidates cost an answered term. S4 missed means none of the added terms gains an agreeing candidate even after the shapes. S5 missed means the shapes lower agreement or the own-gloss total below the hygiene baseline or the mismatched control. A miss is kept as a miss.

## 6. What this study does not claim

It does not change the default `define` extraction, `corpus define`, `answer.py` or `definition_hygiene.py`. It tests two declared shapes on the wider list; a short colon gloss and a colon-introduced "as" phrase are not a full definition grammar. Agreement by 2 shared content words is a crude test, and Observer may still have no agreeing sentence in the held-out corpus because its gloss sense is held out and its other mentions use another sense. No held check, stored retake or Lean build runs (Q-002, Q-003) and no Lean verification is claimed.

## 7. Files and scope

The pre-registration touched only this study and its manifest. The later edit adds `knowledge/definition_shape.py` and its focused test, updates this study with the result, updates the manifest, `WORK.yaml`, `STATUS.md`, `DIGEST.md` and the wiring census pins. It reads `answer.py`, `glossary.py`, `wide_glossary.py` and `definition_hygiene.py` without editing them, writes no stored measurement, and does not edit any stored study measurement.
