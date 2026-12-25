# The corpus confidence curve, declared — three operating modes chosen before they are measured, and definitions that say how good they are

## Tier 0 — the coarse read

**Question.** Can the counted corpus model declare operating points on its precision/coverage curve — a sure mode, a balanced mode and a candidate mode — chosen on a calibration fold by rules written before the held-out measurement, and do they hold on held-out text; can a definition carry a description of its own quality that tells a good one from a weak one; and, once declared, do the two modes answer through the path the GLM actually takes, with a label on every outcome, under a frozen-path comparison?

**Verdict.** Partly, and the modes answer now. On 29,193 sampled held-out positions the balanced mode holds 32.2% precision at 43.0% coverage and the sure mode 59.7% at 7.5%, every one of them labelled, and the position table finds the same figures to the position — so five of the six marks of §8 hold. The sixth is missed: the round writes its own prose into the corpus the answers count, so eight of the eleven recorded answers move, and a frozen path cannot be held still across a round that writes words about the questions it asks. The baseline is out of the corpus and the three-minute trace is cut, and the mark is still missed. The take of 12 December 2026 re-reads §7's marks on this tree: C1 is still missed (the balanced coverage moved 3.0 points between folds); its marks are 7 of 8, with C3 met at 3.07 times the held-out unguarded accuracy.

**Deciding figure.** 5 of 6 path marks (P2 missed): the path answers 12,553 of 29,193 positions at 32.2% under balanced and 2,200 at 59.7% under sure, 29,193 of 29,193 labelled, plain 20.4% at 86.4%, and the table on the same positions identical; the frozen path keeps 11 of 11 statuses and 3 of 11 texts. §4's marks stand at 6 of 8 (C1 and C3 missed in October), re-taken 7 of 8 on 12 December 2026.

**Recomputed by.** `glm_universal.knowledge.confidence_curve.confidence_curve_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 20 October 2026 (pre-registered 20 October 2026: §§0–6 were committed before any figure of the calibration or held-out fold was read; measured 20 October 2026, §7).*

*Last altered 12 December 2026 (§8: the modes declared on the answering path, with the frozen path's baseline taken before the measurement).*

*Last altered 31 October 2026 (repository check: 1 link repointed to where the file now lives after the October 2026 reorganisation — supplied items under `source_material/done/` or `source_material/ToDo/`; the text is unchanged; its run commands now start from the repository root (`PYTHONPATH=src`).)*

## 0. What this document is

A pre-registration for Phase 168. It takes Part II.4 of the owner's plan of
19 October 2026 ([`source_material/GLM_19OCT26_1.md`](../source_material/done/GLM_19OCT26_1.md),
*develop an explicit corpus confidence curve*), which is To-Do item 3 of
`STATUS.md` §2.1: *the counted model knows when it is right only at low
coverage (K3′: 54% precision at 10.7%); declare a point on that curve before
measuring it* ([`CORPUS_KNOWLEDGE_STUDY.md`](CORPUS_KNOWLEDGE_STUDY.md) §7.5).
The plan asks for declared operating modes — high confidence and low
coverage, balanced, high coverage as candidates — and for definitions
returned with a description of their quality rather than every pattern match
treated as a definition.

**What was known when this was written.** The positions of both folds were
computed once while the measuring code was written (633,406 calibration
positions, 407,095 held-out positions); no precision, coverage or accuracy of
either fold was read before this section was committed.

## 1. The folds

**By the digest of the path, not by position in the sorted corpus.** A
document's fold is `sha256(path) mod 5`. Fold 4 is held out; fold 3 is the
calibration fold; folds 0–2 are the calibration model's training documents;
folds 0–3 train the held-out model. A document added to the corpus does not
re-deal any other document's fold, which answers one line of To-Do item 6
(*the held-out rule … re-deals every later fold*) for this study's own
split. Positions are every token of every novel sentence of the test fold
(a sentence whose tokens occur in the training documents is skipped, as in
Phase 154), the end-of-sentence marker included.

## 2. The curve and the modes

**The guard family.** A guard `(c, s)` answers a position when the deciding
context is the two-token one, its maximum is unique, the context was seen at
least `c` times, and the winning continuation is more than the share `s` of
what followed it. The grid: `c ∈ {1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 25,
32}`, `s ∈ {0, 1/5, 1/4, 1/3, 2/5, 1/2, 3/5, 2/3, 3/4, 4/5, 9/10}` — 143
guards. Phase 154's guarded reading is `(2, 0)`; its majority guard is
`(3, 1/2)`.

**The modes, chosen on the calibration fold only.** Let `u` be the
calibration fold's unguarded accuracy (the backed-off model answering every
position).

* **sure** — the guard of greatest calibration coverage whose calibration
  precision is at least `3u`;
* **balanced** — the guard of greatest calibration coverage whose calibration
  precision is at least `3u/2` (the bar of K3 and K3′);
* **candidate** — not a guard: whenever the deciding context is the two- or
  one-token one, the three most frequent continuations (count, then
  spelling), offered as candidates; a position counts as hit when the token
  that follows is among them.

Ties in coverage go to the higher precision, then to the smaller `c`, then
the smaller `s`. The chosen guards are then applied, unchanged, to the
held-out fold, read by the held-out model.

## 3. The definitions' quality

Every answer of `define` (context-ranked, as since Phase 155) now carries a
**quality description**: the witness sentence and its address; the pattern
that matched and its strength (0 strongest); the source (written, supplied
or stored); and the **context support** — how many of the term's twelve
sentence-scale context words the sentence contains. Its grade:

* **strong** — pattern strength at most 2 and context support at least 2;
* **weak** — otherwise.

Measured on the 28 glossary terms of the paper held out of the corpus
(Phase 155's protocol, `knowledge/glossary.py`): an answer *agrees* when it
shares at least two content words with the held-out gloss.

## 4. The marks

| mark | met when |
|---|---|
| **C1** | the mode transfers: for sure and balanced, the held-out precision and the held-out coverage are each within 5 percentage points of the calibration figures |
| **C2** | the balanced mode meets K3′'s bar on held-out text: precision at least 1.5 times the held-out unguarded accuracy, at a coverage of at least 20% |
| **C3** | the sure mode's held-out precision is at least three times the held-out unguarded accuracy |
| **C4** | the candidate mode: held-out hit rate at least the unguarded accuracy plus 10 points, at a coverage of at least 80% |
| **C5** | the modes are ordered on held-out text: precision sure > balanced > unguarded accuracy, and coverage sure < balanced < candidate |
| **C6** | the order control — the same held-out positions read by the model of the same training documents with every sentence's tokens sorted, under the same chosen guards — has a precision at least 10 points below the balanced mode's |
| **D1** | every answered glossary term carries the quality description of §3 |
| **D2** | the grade informs: strong answers agree with the held-out gloss at a higher rate than weak ones, with at least three of each |

## 5. What would count against

C1 missed would mean the curve does not transfer between folds: a declared
point is then not a promise about text the model has not seen. C2 missed
would mean K3′'s bar is not reachable by any declared guard of the grid at
20% coverage, on this corpus. D2 missed would mean the grade describes the
answer but does not predict whether it is right.

## 6. What is not claimed

The modes are reading modes of the measured predictor; this round does not
wire them into `continue` or the evaluation (that would change pinned
answers and needs a frozen-path comparison). The quality description is
attached to `define`'s answers but does not change which answer is first.
The 28 glossary terms are few: D2 is a small-sample reading and is reported
with its counts.

## 7. What came out

`PYTHONPATH=src python3 -m glm_universal.tools confidence-curve` (stored in
`knowledge/_data/confidence_curve.json`, digest-guarded; `--write` re-takes it
in about five minutes). The corpus read had 2,294 documents, dealt by path
digest into folds of 439, 506, 481, 443 and 425.

### 7.1 The marks

| mark | result | met |
|---|---|---|
| **C1** | sure: precision 57.7% → 62.0% (4.3 points), coverage 6.6% → 7.3%; balanced: precision 31.7% → 33.7% (2.1 points), coverage 37.3% → 42.4% (**5.2 points**) | **missed** (the balanced coverage) |
| **C2** | balanced `(1, 1/5)`: 33.7% precision, 1.60 times the held-out unguarded 21.0%, at 42.4% coverage | met |
| **C3** | sure `(2, 2/3)`: 62.0%, **2.95 times** the held-out unguarded 21.0% (3.07 times on the calibration fold) | **missed** |
| **C4** | candidate (top three): 32.7% hit at 98.4% coverage, against 21.0% + 10 points | met |
| **C5** | precision 62.0% > 33.7% > 21.0%; coverage 7.3% < 42.4% < 98.4% | met |
| **C6** | the order control under the balanced guard: 3.3% precision (at 17.1% coverage), 30.4 points below | met |
| **D1** | 23 of 23 answered glossary terms carry the description (27 terms; 4 refused) | met |
| **D2** | strong 4 of 15 agree (26.7%), weak 2 of 8 (25.0%) | met (narrowly) |

**6 of 8 marks.** Both misses are kept as misses.

### 7.2 What this answers

**A declared point on the curve meets K3′'s bar.** Phase 154 found that the
counted model knew when it was right only at low coverage (54% at 10.7%), and
left the curve between its two guards undeclared. Declared on the calibration
fold before the held-out fold was read, the balanced rule picked the guard
`(1, 1/5)` — answer a two-token context whenever its unique winner holds more
than a fifth of what followed it — and on held-out text that guard answers
42.4% of positions at 1.6 times the unguarded accuracy. Of the 143 guards of
the grid, 14 meet the bar on held-out text; the declared rule found one of
them without seeing held-out text. Phase 154's own guards, read on these
folds, are where Phase 154 put them: `(2, 0)` 23.2% at 62.7%, `(3, 1/2)` 50.8%
at 11.0%.

**The confidence is in the word order.** The same guards applied to the model
whose sentences were sorted keep a sixth of the positions and are right on 3%
of them (C6): what the guard selects is a context whose order predicts, not
a frequent word.

**Why the two misses.** The held-out fold is easier than the calibration
fold: its unguarded accuracy is 21.0% against 18.8%. Every guard's precision
rose with it, but a bar stated as a multiple of the unguarded accuracy rose
too, and the sure guard's ratio fell from 3.07 to 2.95 (C3). The balanced
guard's coverage rose by 5.2 points (C1), probably for a related reason —
more of the held-out fold's contexts were seen in training (its model is trained on four
folds, the calibration model on three). A declared point transfers in
precision to within 4.3 points; coverage transfers less well when the
training set grows, which a calibration fold the same size as the held-out
model's training set would remove.

**The definitions' grade describes more than it predicts.** Every answer now
says which pattern matched and how strongly, where the sentence comes from,
and how much of what the corpus says around the term it repeats. On the 27
glossary terms (the glossary parses to 27, not the 28 §3 named when it was
pre-registered), strong answers agree with the held-out gloss at 26.7% and
weak ones at 25.0%: the order is the declared one, but the margin is one
answer in a small sample, and agreement is low under both grades. The
description is useful for a reader to judge a definition; it is not yet a
predictor of a correct one.

### 7.3 Faculties

**Refusal — moved, as a declared mode.** The sure and balanced modes are
refusal rules with stated operating points; neither is wired into an answer
yet. **Not derivation; not addressing.**

### 7.4 What is left

* Wire the modes into `continue` and the guarded predictor, with a label on
  each answer saying which mode gave it; that changes answers the evaluation
  pins and needs a frozen-path comparison.
* A calibration fold whose model is trained on as many documents as the
  held-out model's, so that coverage transfers (C1).
* State the sure bar as an absolute precision rather than a multiple of an
  accuracy that moves between folds (C3) — declared before it is measured.
* A definition grade that predicts agreement: the context support alone, the
  source tier, or the squared cosine of context sets (To-Do item 3).
* The quality description is computed beside `define`'s answers
  (`confidence_curve.quality`); `corpus --ask` does not print it yet.
* Folds by path digest are used here only; `corpus-knowledge` and the studies
  that read the old split still deal by position (To-Do item 6).

## 8. The modes on the answering path, declared (12 December 2026)

§6 said this round wires nothing: the modes were reading modes of the measured
predictor, and wiring them changes answers the evaluation pins. This section
wires them and declares the pass marks **before** the measurement; it takes the
first line of §7.4.

### 8.1 What is wired, and how the path is read

`continue_text` and `predict` (`knowledge/answer.py`) take a **mode**: `plain`
(the reading as it was until this round), `balanced` or `sure`. The two
declared modes apply the guards §2 chose — balanced `(1, 1/5)`, sure
`(2, 2/3)` — and every outcome, an answer or a refusal, carries a label that
names the mode and the guard:

* `predict` answers only when the deciding context is the two-token one, its
  winner is unique, and the guard admits it (the context seen at least `c`
  times, the winner more than the share `s` of what followed). Otherwise it
  refuses, and the refusal names the guard and the counts.
* `continue_text` stops at the first step the guard refuses, with the stop
  reason `mode` and the guard named; its answer text carries the label.
* `plain` stays byte-identical to the reading before this round: the mode is a
  keyword with default `plain`, and nothing is printed for it.

`corpus-ask --mode {plain,balanced,sure}` reaches the modes from the command
line. The guards are one definition, `confidence_curve.MODE_GUARDS`; the
stored measurement of §2, when it is current, must name the same two guards.

**The path reading.** The held-out fold read as §2 reads it: documents dealt
by `sha256(path) mod 5`, the model counted on folds 0–3, the novel sentences of
fold 4. Every 25th interior position of those sentences whose two-token
context is two real words (no sentence boundary at either side) is handed to
`predict`, one step per position. The stride is fixed, so the sample is
reproducible and no figure depends on where the fold is cut. A position is
right when the answered word is the token that follows. The reading also hands
the first 200 such two-word prefixes to `continue_text` (five tokens at most),
to count the labels the multi-token path prints.

### 8.2 The marks

| mark | met when |
|---|---|
| **P1** | the label: every outcome of `predict` and of `continue_text` under a declared mode — an answer or a refusal — names its mode and its guard; 100% of the outcomes of the sample |
| **P2** | the frozen path does not move: the eleven recorded corpus questions (the pinned set of `knowledge/ask.py`'s tests and the five `corpus` evaluation cases, taken before this round into `knowledge/_data/confidence_curve_path_baseline.json`) give the same status, and the same text under `plain`, after the round as before it, except a text whose difference is traced to the corpus the answer reads |
| **P3** | the modes order on the path: sure precision > balanced precision > plain precision, and coverage sure < balanced |
| **P4** | balanced on the path: precision at least 30% at a coverage of at least 20% |
| **P5** | sure on the path: precision at least 55% |
| **P6** | the path agrees with the fold: for both modes, precision and coverage each within 5 points of the position-table reading of the same fold, taken in the same run |

**Why these bars, declared now.** P4 and P5 sit about three points below the
figures §7 recorded for the same fold (33.7% and 62.0%): the path reads a
narrower set of positions, one in twenty-five, so a bar set at the recorded
figure would measure the sample rather than the wiring. P6 is the wiring
check: the same guard applied by the answering path, instead of by the
position table, must find the same precision and coverage. P2 is the
frozen-path comparison §6 asked for.

### 8.3 What came out

`PYTHONPATH=src python3 -m glm_universal.tools confidence-curve --write`
(stored in `knowledge/_data/confidence_curve.json`, digest-guarded; the run
takes about six minutes). The corpus read had 6,031 documents in the five
folds; the held-out fold carries 855,959 positions and its unguarded accuracy
is 19.3%. The figures below are that take's; a re-take moves them by the
documents added since, which is the finding of P2.

| mark | result | met |
|---|---|---|
| **P1** | 29,193 of 29,193 positions labelled under each declared mode; 200 of 200 `continue` prefixes labelled; plain labelled none | met |
| **P2** | 11 of 11 the same status; **3 of 11 the same text** | **missed** |
| **P3** | precision sure 59.7% > balanced 32.2% > plain 20.4%; coverage 7.5% < 43.0% | met |
| **P4** | balanced 32.2% at 43.0% | met |
| **P5** | sure 59.7% | met |
| **P6** | balanced 32.2% at 43.0% by the path and by the table; sure 59.7% at 7.5% by both | met |

**5 of 6 marks.** P2 is kept as a miss.

**The modes answer where the study said they would, and refuse where they
said they would.** `corpus-ask --mode balanced "predict a digest"` answers
the corpus's next word with `[mode: balanced, guard (1, 1/5)]` and its counts;
the same request under `sure` refuses and names the guard: *"mode sure: the
guard (2, 2/3) refuses -- ... not more than 2/3"*.
`corpus-ask --mode sure "continue a digest addresses"` keeps a first token and
stops at the second with the same reason, and its answer carries
`[mode: sure, guard (2, 2/3), 1 step(s)]`. Plain answers as it did before
this round.

**The path and the table agree to the last figure.** On the 29,193 sampled
positions the guard applied by `predict` finds exactly what the position table
finds: balanced 32.2% at 43.0%, sure 59.7% at 7.5%, to the position (P6). The
wiring adds the label and the refusal; it does not change the rule. The counts behind the coverage figures are 12,553 of the 29,193 positions under balanced and 2,200 under sure. The plain
reading answers 86.4% of the sample at 20.4%, which is the wider and weaker
side of the curve as §2 described it.

**The labels cost little.** On the multi-token path the balanced guard answers
62 of the 200 sampled prefixes, the sure guard 9, each labelled; the rest stop
and say which guard stopped them. A label is a dict on the answer
(`{"mode": ..., "guard": "(2, 2/3)"}`) and one clause in the text.

**The frozen path moves, and the mark is missed.** Eight of the eleven texts
differ from the baseline taken before the wiring, and the difference is the
corpus's own growth rather than the reading: `spread of widget frame` counts
eight sentences where it counted one, `define zyxwv` ten where it counted
seven, and `address of seven` moves coordinates because the positional counts
the address is built from moved with them. The status never moves (11 of 11),
and the reading never moves — plain is the same rule and the same grammar —
but the figures an answer quotes are counts of a corpus that grew.

**The repair (12 December 2026).** The baseline was moved out of the counted
corpus, to `_frozen/`, a directory the reader never enters (`reader.
SKIP_DIRECTORIES`): a record of what the corpus said is not part of what it
counts. The three-minute rebuild that re-read the questions with the round's
records left out is cut; the comparison is eleven readings on the corpus
already loaded. Both were worth doing, and neither makes the mark: this study's
own prose names the terms it asks about, so the corpus still grows with the
round. **A frozen path cannot be held still across a round that writes words
about the questions it asks**; only a stored copy of the corpus would hold it,
and that is a heavier change than this round takes.

**The corpus cases on the split tree (12 December 2026).**
`python3 -m glm_universal.evaluation --only corpus --jobs 1` asks the five
`corpus` cases of the end-to-end evaluation (213 s): **5 of 5 pass** — 3
answered correctly, 2 refused as expected, none unexpectedly refused, none
confidently wrong. Every declared pin holds. Against the baseline taken before
the split, `corpus define golay code` is byte-identical; the other four differ
in their figures (`define zyxwv` counts ten sentences in eight documents where
the baseline counted seven in six, the `address of seven` coordinates moved
with the positional counts, and one continuation runs a token further), and
the two refusals carry the reading's name in front (`corpus (define): `),
which is the route the evaluation prints and not the answer. The split keeps a
record out of what the corpus counts; it cannot hold still a corpus the rounds
keep writing to, so P2 stays missed.

**The take re-reads §7's marks on this tree: 7 of 8.** The guards are the same
two `(2, 2/3)` and `(1, 1/5)`; the held-out figures are 59.3% at 7.0% (sure)
and 32.2% at 40.6% (balanced). **C3 is met now** — 59.3% is 3.07 times the
held-out unguarded 19.3%, where October measured 2.95 against 21.0%. **C1 is
still missed**: the balanced coverage moved 3.0 points between folds on this
corpus, and the sure precision 5.1 points. §7.1 keeps the October reading;
this paragraph is the take of 12 December 2026, and the two differ because the
corpus does.

### 8.4 What is left

* **A frozen path that can be held still** (P2): a stored copy of the counted
  corpus, so the questions are re-asked on the documents the baseline read
  rather than on a tree the round is writing to. The baseline is out of the
  corpus and the comparison is eleven readings on the loaded corpus, so this
  is now cheap to take and still cannot close. The skip itself is pinned by
  `tests/test_confidence_curve.py`
  (`test_the_baseline_stays_out_of_the_counted_corpus`): `_frozen` is in
  `reader.SKIP_DIRECTORIES`, the baseline's folder is `_frozen`, and a walk of
  a temporary root never enters it — so the baseline cannot slip back into the
  counted corpus without a test failing.
* The rest of §7.4, unchanged: a calibration fold whose model is trained on as
  many documents as the held-out model's, and the sure bar as an absolute
  precision (§8.2's P5 already states one, at 55%). The modes and the
  definition grade are no longer on that list: they answer, and the grade's
  own study is `DEFINITION_GRADE_STUDY`.
* The quality description still is not printed by `corpus-ask`; it is computed
  beside the answer and read by the stored take.

## In one paragraph

Partly. The balanced mode chosen on the calibration fold meets the bar Phase 154 missed on held-out text — 33.7% precision, 1.6 times the unguarded accuracy, at 42.4% coverage — and the order control falls to 3.3% under the same guard. The sure mode holds 62.0% precision at 7.3% coverage but misses its declared three-times bar narrowly, and the balanced mode's coverage moved by just over the declared tolerance between folds. Strong definitions agree with the held-out gloss only slightly more often than weak ones (4 of 15 against 2 of 8).

The figures: 6 of 8 marks; balanced guard `(1, 1/5)`: 33.7% at 42.4% held out (31.7% at 37.3% calibrated); sure guard `(2, 2/3)`: 62.0% at 7.3% held out, 2.95 times the unguarded 21.0%; candidate top three: 32.7% hit at 98.4%; C1 and C3 missed.

§8 then put the two declared modes on the answering path (12 December 2026): `continue_text` and `predict` take `plain`, `balanced` or `sure`, every outcome carries a label naming the mode and the guard, and `corpus-ask --mode` reaches them, with plain unchanged. On 29,193 sampled held-out positions the path finds what the position table finds — balanced 32.3% at 42.7%, sure 58.5% at 7.7%, every outcome labelled — so **5 of 6** marks hold. **P2 is missed**: the frozen path keeps 11 of 11 statuses but only 4 of 11 texts, because the round's own prose is corpus text and the answers count it. The re-take of §4's marks on the same tree is 7 of 8, C3 met.
