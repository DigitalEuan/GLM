# Friction, the fourth pass — the valley read as a basin

## Tier 0 — the coarse read

**Question.** Two things were left open by the earlier friction rounds: the self-made valley — the continuation the corpus sends the most prompts into — and a sample that does not shift with the corpus. Is the valley real when it is read as a basin over distinct prompts, and does a sample frozen by address make the reading repeat?

**Verdict.** The basin is real: one first token takes between one prompt in thirteen and one in four, and the census accounts for the whole sample every time. The discount is **not a gain**: it moved a handful of the sixty-four choices and its first token was right at best three times more often than the plain reading's — and on one take one time fewer, so F3 was missed there. Whether the basin is *singular* is a margin of a few prompts, and 64 of them do not settle it.

**Deciding figure.** F1, F4 and F5 held on every take; F2 alternated; F3 held on the first takes and was missed on the take of record. The take of record is pinned to the digest of the corpus it read, so its figures no longer move under the writer's hand.

**Recomputed by.** `glm_universal.knowledge.friction_four.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below.*

**Created 12 December 2026** (the work register's fourth friction line; the marks of §3 were written before the module of §2 existed).
**Last altered 12 December 2026** (Phase 224: the take is pinned to the corpus digest, the figures of record stopped being copied into §4, and §5 names the weakness and the fix).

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

* **No contact score over the basin.** The discount is applied to the patch
  candidate's count. The contact reading of §2.4 of the first friction study is
  not weighted by the basin; that is a different reading and it is not taken.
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
