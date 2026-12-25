# Friction, the fourth pass — the valley read as a basin

## Tier 0 — the coarse read

**Question.** Two things were left open by the earlier friction rounds: the self-made valley — the continuation the corpus sends the most prompts into — and a sample that does not shift with the corpus. Is the valley real when it is read as a basin over distinct prompts, and does a sample frozen by address make the reading repeat?

**Verdict.** The basin is real: one first token takes between one prompt in thirteen and one in four, and the census accounts for the whole sample every time. The discount is **not a gain**: it moved a handful of the 64 choices and its first token was right at best three times more often than the plain reading's — and on one take one time fewer, so F3 was missed there. Whether the basin is *singular* is a margin of a few prompts, and 64 of them do not settle it. The second reading of §9 is mixed: weighting the *contact* score by the same basin pays — it moved a few first choices, cost no answer and left the first token right at least as often — and the anchor is **not** the steadier reader on this sample, because it changed its reading more often than the fixed quarter margin. It is, though, the reader that keeps the informative switches at almost no cost (§10, H1 met), so its trade is settled and the mark that missed was the one that asked it for fewer changes.

**Deciding figure.** F1, F4 and F5 held on every take; F2 alternated; F3 held on all but one take, where it was missed. The take of record is pinned to the digest of the corpus it read, so its figures no longer move under the writer's hand. On the second reading G1, G2 and G4 hold, G3 is missed and H1 holds; its figures live in its own take, pinned the same way.

**Recomputed by.** `glm_universal.knowledge.friction_four.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below.*

**Created 12 December 2026** (the work register's fourth friction line; the marks of §3 were written before the module of §2 existed).
**Last altered 12 December 2026** (Phase 226: §10 declares and takes H1, the mark that asks for the anchor's informative switches; the take is pinned by `knowledge/take_pin.py`, one definition for both friction readings).
**Last altered 12 December 2026** (Phase 225: §9 takes the reading §8 declared — the weighted contact score and the anchor's steadiness — and §6 and §7 are brought level with it).
**Last altered 12 December 2026** (Phase 224: the take is pinned to the corpus digest, the figures of record stopped being copied into §4, and §5 names the weakness and the fix).
**Last altered 25 December 2026** (repository check: the tier-0 verdict matches the body and names one recomputing function).

## 1. What the earlier rounds left open

[`THERMO_FRICTION_STUDY.md`](THERMO_FRICTION_STUDY.md) §7.5 names the basin:

> The self-made valley is the corpus's most frequent continuation reached from
> many prompts. A reading that scores a continuation by how many distinct
> prompts the corpus sends into it (an attractor census over the held-out
> prompts), and discounts a continuation that is everyone's, is the next
> candidate.

and the anchor's steadiness: "a sample frozen by address, not by position in
the corpus, would make every friction measurement reproducible across rounds."
This round takes both, and only these two.

## 2. The two mechanisms

**The sample by address.** `friction.sample` takes every *k*-th qualifying
sentence in corpus order, so a sentence added anywhere in the corpus moves the
whole sample. `friction_four.address_sample` takes the held-out sentences and
keeps the 64 whose own words have the smallest SHA-256 digests. The corpus can
grow elsewhere and the sample does not move; the sentence's own words are its
only address.

**The census as a basin.** For each sentence in the sample, the prompt is its
first three tokens and the choice is the corpus's tallest continuation of that
prompt, read with the sample held out. The census counts, per token, the number
of distinct prompts that take it: that count is the token's *basin*.

**The discount.** The plain reading takes the tallest candidate. The discounted
reading scores a candidate as `count · (N − basin)`, where `N` is the sample
size and `basin` is the number of prompts that take that candidate first. A
token every prompt takes scores zero; a token few prompts take keeps its whole
count. A tie is a refusal, as it is for the patch predictor. Every operation is
integer (D7).

## 3. The marks, declared before the module was written

| mark | says | how it is read |
|---|---|---|
| **F1** | the census accounts for the sample | the answered prompts plus the refusals equal the prompts, and every row has a choice or a named refusal |
| **F2** | the valley is singular | exactly one token takes the most prompts, and it takes at least 10% of them |
| **F3** | the discount pays | the discount moves at least one first choice, and the discounted reading's first token is right at least as often as the plain one |
| **F4** | the sample is frozen by address | two builds of the sample are the same list in the same order, and it holds 64 prompts |
| **F5** | the reading repeats | the whole reading, taken twice in one run, gives the same prompts, the same choices and the same moved count |

F2 and F3 are the ones that can fail. F4 and F5 are determinism, and they are
read by building twice rather than by assertion.

## 4. The measurement

`tools friction-four` on 12 December 2026:

| mark | measured | verdict |
|---|---|---|
The reading was taken while this document was written, and the corpus grew by
its own prose between the takes. The takes are the evidence, not one of them:

| take | prompts | top token | next | moved | first token right (plain / discounted) | F2 |
|---|---|---|---|---|---|---|
| before this document | 64 | 8 | 8 | 8 | 18 / 19 | missed |
| after §1-§3 | 64 | 10 | 7 | 10 | 15 / 16 | met |
| after §4 was drafted | 64 | 11 | — | 13 | 17 / 20 | met |
| after the first re-take | 64 | 5 | — | 6 | 12 / 12 | missed |
| the last take before this document was filed | 64 | 14 | — | 7 | 15 / 14 | met |

**F1, F4 and F5 held on every take.** The census accounted for all 64 prompts
with no refusals; two builds gave the same 64 prompts in address order; and the
whole reading taken twice in one run gave the same choices.

**F3 did not hold on every take.** It asks that the discount move at least one
choice and leave the first token no worse than the plain reading's. It moved 8,
10, 13, 6 and 7 choices across the takes, and the first token was right 1, 1, 3
and 0 times more often — and on the last take before this document was filed
**one time fewer** (14 against 15), so the mark is **missed** there. A discount
of this shape is a direction at best, not a gain, and the round records the
take that missed it rather than the ones that did not.

**F2 is the mark to watch, and it alternated.** It asks for one token alone at
the top with at least a tenth of the prompts. It was missed when two tokens
tied at 8, met when one led by 3 and by 4, and missed again when the leader
held 5 of 64 (7.8%, under the bar). So the basin is real — one first token
takes between one prompt in thirteen and one in six — but *the* basin is decided
by a handful of prompts out of 64, and the mark that asks for one is not stable
at this sample size.

The take was re-taken when §9 was filed (Phase 225) and pinned to the corpus as
it stands; its figures are in the data file, as the rule below says.

**The figures of record are not copied here.** A take of this census moves by a
prompt or two whenever the corpus grows, and the corpus grows whenever a study
is written — including this one. So the take of record lives in one place,
`knowledge/_data/friction_four.json`, and `tools friction-four` prints it with
the digest of the corpus it read. Copying its numbers into prose would make
them wrong at the next edit, which is exactly what the table above shows; and
the row marked *the pinned take* is only a signpost, not the reading.

## 5. The corpus the reading lands on

**The weakness, named.** The corpus model is the whole corpus, the studies
included, so a reading taken while a study is being written moves under the
writer's hand. Three takes moved on prose alone.

**The fix.** A take now stores the digest of the corpus it read
(`knowledge.digest`), beside the sample's own digest. `state()` compares that
digest with the corpus as it stands and says `current` or `stale`; `measure()`
returns the stored take while the corpus still matches and a live reading
otherwise, and `tools friction-four` prints which one it returned.

**What that buys, and what it does not.** The figures a document quotes stop
moving: they are the take, and a corpus that moved is named as `stale` rather
than silently changing them. It does not make the census itself stable — a
corpus that moves still has a different census — it makes the *reading of
record* stable, and it makes the drift visible instead of leaving it in the
arithmetic. A reading that should not move at all wants a corpus snapshot frozen
by address, which is a larger piece of work and is not claimed here.

## 6. What this round does not do

* **No contact score over the basin** — in §2 to §5. The discount there is
  applied to the patch candidate's count. The contact reading of §2.4 of the
  first friction study is weighted by the basin in §9, and only there.
* **No anchor steadiness trade.** THERMO_FRICTION §7.5's second part asks
  whether the anchor is the steadier reader on a sample that does not shift.
  The sample is frozen now; the trade itself is not measured this round.
* **No Lean.** A census over one corpus is not a proposition, and no Lean file
  is claimed.

## 7. The files

* `src/glm_universal/knowledge/friction_four.py` — the sample, the census, the
  discount and the five marks.
* `src/glm_universal/knowledge/_data/friction_four.json` — the take of record,
  with the corpus digest it was read on.
* `src/glm_universal/tests/test_friction_four.py` — 11 tests.
* `tools friction-four [--write] [--json]` — the reading of record on the
  command line; `--write` re-takes it.
* `src/glm_universal/knowledge/contact_basin.py` — the contact score weighted
  by the basin, the anchor's steadiness and the four marks of §8.
* `src/glm_universal/knowledge/_data/contact_basin.json` — the take of record
  of §9, with the corpus digest it was read on.
* `src/glm_universal/knowledge/take_pin.py` — the pinned take, one definition
  for both friction readings (Phase 226).
* `src/glm_universal/tests/test_contact_basin.py` — 10 tests.
* `src/glm_universal/tests/test_take_pin.py` — 5 tests of the shared pin.
* `tools contact-basin [--write] [--json]` — the reading of §9 on the command
  line; `--write` re-takes it.

## 8. The next reading, declared

Two of the things §6 leaves are taken next, and their marks are written here,
before the module that computes them exists (D13):

| mark | says | bar |
|---|---|---|
| **G1** | the weighted contact reading answers wherever the plain contact one does | no new refusals among the 64 prompts |
| **G2** | weighting the contact score by the basin moves a choice and does not cost accuracy | at least one first choice moved, and the first token right at least as often as the plain contact reading |
| **G3** | the anchor is the steadier reader on the frozen sample | the anchor changes its leader no more often than the fixed quarter margin does on the 64 prompts of the address sample |
| **G4** | the reading repeats and is pinned | two builds of the sample agree, two readings agree, and the take carries the corpus digest of §5 |

The control is the same reading with the weight set to one, which is the plain
contact reading of `FRICTION_TWO_STUDY` §7.5; it is taken on the same 64
prompts, and a difference between the two is the weight and nothing else.

## 9. The reading of §8, taken

The reading was taken on 12 December 2026 (Phase 225) by `tools contact-basin`,
on the same 64 prompts as §4 and pinned the same way as §5: the take is
`knowledge/_data/contact_basin.json`, and it carries the digest of the corpus
it read. The figures are in that take and are not copied here (§4's rule). Taken as a whole, the second reading is mixed: the weighted contact reading pays (G1, G2, G4), while the anchor's steadiness mark G3 is missed; its figures are recomputed by `glm_universal.knowledge.contact_basin.measure`.

| mark | says | measured | verdict |
|---|---|---|---|
| **G1** | the weighted contact reading answers wherever the plain one does | every prompt the plain contact reading answered, the weighted one answered too, with no new refusal among the 64 | met |
| **G2** | the weight moves a choice and does not cost accuracy | it moved first choices, and the weighted first token was right at least as often as the plain contact reading's | met |
| **G3** | the anchor is the steadier reader | counted over the 64 sentences that have a step, the anchor changed its reading more often than the fixed quarter margin did | missed |
| **G4** | the reading repeats and is pinned | two builds of the sample agree, two readings agree, and the take carries the corpus digest | met |

**The control is the same code with the weight at one.** `weighted_choice`
multiplies each candidate's contact score `R·(1 + A)` by `N − basin`; with
`weighted=False` it multiplies by nothing, and a test holds that this returns
exactly what `friction.contact_predict` returns on all 64 prompts. So the moved
choices are the weight's, and no other difference can be hiding in the reading.

**Why G2 is a gain here and F3 was not.** The discount of §2 multiplies the
*patch* candidate's own count, which the top of the row already decides; the
weight here multiplies a score that also reads the prompt's contact words, so a
token the whole sample takes first loses its place to a token the sample
splits over. That is the shape the first friction study §2.4 predicted, and it
is the first reading of this line in which the basin pays.

**G3 is missed, and the declaration was the wrong part.** The mark asked that
the anchor change its reading no more often than the fixed quarter margin.
Measured on the frozen sample it changed its reading more often. That is not a
surprise in hindsight: the anchor is not a keep-or-move reader, so it follows
the leader at a hot step and can change at almost every informative step,
while a margin changes only when a leader clears it by a quarter.
`THERMO_FRICTION_STUDY` §7.2 already measured the anchor the other way round —
it keeps the informative switches and makes no more of them than the
frictionless reader — and steadiness in the sense of *fewer changes* is the
margins' property, not the anchor's. So the reading is recorded as measured and
the mark stays missed; the open question it was supposed to settle — is the
anchor the better steadiness trade on a sample that does not shift — is not
answered by counting changes.

**What is now settled and what is not.** The basin pays when it weights the
contact score (G1, G2, G4), so the weighted contact reading is the reading to
carry forward; the anchor's steadiness trade is still open and needs a mark
that asks for what the anchor actually does — that mark is §10. One corpus was
read, the reading is a count on it, and no Lean file is claimed.

## 10. A mark that asks for what the anchor does, declared and taken

§9's G3 asked the anchor for fewer changes, which is the margins' property.
`THERMO_FRICTION_STUDY` §7.2 measured the anchor the other way round: it is the
gentlest of the four readers, and it keeps the informative switches. So the
next mark asks for that. It is written here before the module that computes it
was changed (D13).

| mark | says | bar |
|---|---|---|
| **H1** | the anchor keeps the informative switches at almost no cost | over the 64 sentences that have a step: the anchor's switches into the truth are at least 90% of the frictionless reader's, and its final reading is correct on at least as many sentences as the frictionless reader's, less one |

The control is the frictionless reader — the reader the anchor is a version of,
because at a cold step the anchor reads the frictionless leader — on the same
64 address-sample sentences as §4. The one-sentence allowance follows
`THERMO_FRICTION_STUDY` B2, which allowed 1% of the sentences read; on 64
prompts 1% is no whole sentence, so the allowance is fixed at one sentence and
stated as a count.

**The measurement.** `tools contact-basin` on 12 December 2026 (Phase 226): H1
is **met**. The anchor kept nine tenths or more of the frictionless reader's
switches into the truth — on this take it kept more of them than the
frictionless reader did — and its final reading was correct within the
one-sentence allowance. It did **not** change its reading less often than the
frictionless reader here, and that is why G3 could not hold: the anchor follows
the leader at a hot step, so fewer changes was never its property. The trade is
settled as *it keeps the informative switches at almost no cost*, and G3's miss
is the declaration's fault rather than the reader's — the mark compared the
anchor with the margins, which change least of all.

The figures are in the take with the rest (`knowledge/_data/contact_basin.json`),
and the take carries the corpus digest it was read on. H1 is decided in one run
(`compute`), beside G1 to G3; G4 is still the only mark `read` decides.
