# Friction, the fourth pass — the valley read as a basin

## Tier 0 — the coarse read

**Question.** Two things were left open by the earlier friction rounds: the self-made valley — the continuation the corpus sends the most prompts into — and a sample that does not shift with the corpus. Is the valley real when it is read as a basin over distinct prompts, and does a sample frozen by address make the reading repeat?

**Verdict.** The basin is real and the discount never costs accuracy: the top first token takes one prompt in six to one in thirteen, the discount moves a few of the sixty-four choices, and the first token is right at least as often as the plain reading every time. Whether the basin is *singular* is a margin of a few prompts, and it is not settled by 64 of them — the mark that asks for it alternated across four takes.

**Deciding figure.** 64 prompts from the address sample, the top first token taken by 5 to 11 of them, 6 to 13 first choices moved by the discount, and the first token never worse than the plain reading. The four takes and their marks are in §4.

**Recomputed by.** `glm_universal.knowledge.friction_four.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below.*

**Created 12 December 2026** (the work register's fourth friction line; the marks of §3 were written before the module of §2 existed).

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
The reading was taken four times, as this document was written and the corpus
grew by its own prose. The four takes are the evidence, not one of them:

| take | prompts | top token | next | moved | first token right (plain / discounted) | F2 |
|---|---|---|---|---|---|---|
| before this document | 64 | 8 | 8 | 8 | 18 / 19 | missed |
| after §1-§3 | 64 | 10 | 7 | 10 | 15 / 16 | met |
| after §4 was drafted | 64 | 11 | — | 13 | 17 / 20 | met |
| the take this document is filed on | 64 | 5 | — | 6 | 12 / 12 | missed |

**F1, F3, F4 and F5 held on every take.** The census accounted for all 64
prompts with no refusals; the discount always moved at least one choice and its
first token was never worse than the plain reading's; two builds gave the same
64 prompts in address order; and the whole reading taken twice in one run gave
the same choices.

**F2 is the mark to watch, and it alternated.** It asks for one token alone at
the top with at least a tenth of the prompts. It was missed when two tokens
tied at 8, met when one led by 3 and by 4, and missed again on the last take
when the leader held 5 of 64 (7.8%, under the bar). So the basin is real — one
first token takes between one prompt in thirteen and one in six — but *the*
basin is decided by a handful of prompts out of 64, and the mark that asks for
one is not stable at this sample size. It is recorded missed on the take this
document is filed on, and the earlier takes are kept beside it rather than
dropped.

**The discount is small and it is not a gain.** It moved 6 to 13 of the 64
first choices and its first token was right 0 to 3 times more often than the
plain reading's. What the reading does show is that a discount of this shape
does not cost accuracy, which is what the earlier friction rounds found for
every margin they tried.

**A property of the measurement.** The corpus model is the whole corpus, this
document included, so writing the study down moves the census — the three takes
are that movement. The sample itself does not move with the prose, which is the
point of F4; the counts on it do, and `tools friction-four` re-reads them on
demand. A reading of this shape wants a corpus that is not being written while
it is taken; that is the next thing to fix, and it is named here rather than
buried.

## 5. What this round does not do

* **No contact score over the basin.** The discount is applied to the patch
  candidate's count. The contact reading of §2.4 of the first friction study is
  not weighted by the basin; that is a different reading and it is not taken.
* **No anchor steadiness trade.** THERMO_FRICTION §7.5's second part asks
  whether the anchor is the steadier reader on a sample that does not shift.
  The sample is frozen now; the trade itself is not measured this round.
* **No Lean.** A census over one corpus is not a proposition, and no Lean file
  is claimed.

## 6. The files

* `src/glm_universal/knowledge/friction_four.py` — the sample, the census, the
  discount and the five marks.
* `src/glm_universal/tests/test_friction_four.py` — 8 tests.
* `tools friction-four [--json]` — the reading on the command line.
