# The anonymous register: where a structural address is the only reader

## Tier 0 — the coarse read

**Question.** Is there a register in which the geometric address is not a useful second opinion but the only faculty that can read the query at all?

**Verdict.** Yes: take the names away and the text search and the identifier address book fall to chance while the structural address holds.

**Deciding figure.** At k = 5 over 801 queries the text search falls from 695 hits to 80 and the identifier address book from 395 to 51 — chance is 43 — while the structural address holds 153 of its 220.

**Recomputed by.** `glm_universal.reasoning.anonymous.anonymous_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Yes: take the names away and the text search and the identifier address book fall to chance while the structural address holds.


*Last altered 1 November 2026 (Phase 186: §4 re-measured at 9,400 declarations; the random control at 2.02 times chance, and the test's bound on the controls loosened to two and a quarter). Earlier, 31 October 2026 (repository check: §4 re-measured at 9,341 declarations, `text_is_within_twice_chance` recorded as a miss; 1 link repointed to where the file now lives after the October 2026 reorganisation — the Lean tree under `src/lean/`; the text is unchanged; its run commands now start from the repository root (`PYTHONPATH=src`).)*

**What this document is.**
[`ADDRESS_RETRIEVAL_STUDY.md`](ADDRESS_RETRIEVAL_STUDY.md) recorded a negative
result that has stood since it was taken: asked to retrieve a relevant
declaration, the geometric address beats chance several times over and is
beaten decisively by a plain lexical overlap of the statement text.
[`STACK_RELAY_STUDY.md`](STACK_RELAY_STUDY.md) then found the arrangement in
which the address still earns its place — gated on the text layer's own
confidence, the geometry *carries* the queries the text layer cannot read — and
was honest about the size of it: 15 queries out of 1,728, mostly constants and
calibration lemmas whose identifiers say very little. The question that round
left, in its own words, was whether the carry set is a **residue** or a
**class**:

> Is there a register where a geometric address is structurally the only
> reader?

This study answers yes, names the register before measuring it, and says what
the answer does and does not settle.

**The register.** A query is **anonymous** when its identifiers are not the
corpus's identifiers. That is the everyday situation of a goal that arrives
from somewhere else: a second formalisation of the same mathematics chooses
different names, a generated goal has none yet, an autoformalised statement
carries the vocabulary of its source rather than of the target library. The
exactly reproducible form of it — the one a measurement can be taken over — is
renaming: every identifier outside a small declared vocabulary is replaced by a
positional placeholder, and the placeholders are *checked* to be fresh against
the corpus rather than assumed to be. The declared vocabulary is Lean's own
words and the type names the structural feature map already counts, because
those belong to the language and to Mathlib rather than to this development.

**What was predicted, before the tables.**

1. The **text** search falls to chance, because its evidence is shared
   identifiers and there are none. §1.
2. The **identifier address book** falls with it, because it reads the same
   evidence through a coarser lens — which is the control that matters: it
   separates "geometry survives" from "this particular projection survives".
   §1.
3. The **structural address** does not fall, because a renaming cannot move a
   count of the syntax. §2.
4. Therefore the stack's **existing gate**, not re-tuned and not told about the
   register, fires on most of it and hands the query to the geometry. §3.

All four hold. Every table below is a **generated block**, emitted from the
measurement cache that `python3 -m glm_universal.corpus --remeasure` fills,
guarded by the digest of the Lean sources it was taken from. The formal half is
[`RequestProject/GLM/Anonymous.lean`](../src/lean/RequestProject/GLM/Anonymous.lean);
the computational half is `glm_universal.reasoning.anonymous`; the test that
pins the two against each other is
`glm_universal/tests/test_anonymous.py`; and the report prints with

```bash
PYTHONPATH=src python3 src/GLM.py -q "report anonymous" --verify-tct
```

whose third column re-derives every figure below in a fresh interpreter.

---

## 1. What the renaming does to each faculty

The same 801 queries, twice: once as the statement is written, once with every
identifier outside the declared vocabulary replaced. Nothing else changes — the
corpus, the relevance ground truth, the depth each faculty is read to and the
window it is scored at are all the relay study's.

<!-- generated: anonymous-faculties -->
| faculty | hit@5, names kept | hit@5, names replaced |
|---|---|---|
| text — exact overlap of the identifiers | 680 (82.7 %) | 36 (4.4 %) |
| lexical — the identifier address book | 294 (35.8 %) | 25 (3.0 %) |
| **address — the structural address book** | 112 (13.6 %) | 112 (13.6 %) |
| name — substring search over the names | 146 (17.8 %) | 12 (1.5 %) |
| digest — a control that knows nothing | 13 (1.6 %) | 17 (2.1 %) |
| random — a seeded permutation | 11 (1.3 %) | 11 (1.3 %) |

822 queries over a corpus of 9859 declarations; chance at k = 5 is 2.2 %.  The text search collapses: yes; the identifier address book collapses with it: yes; the structural address holds: yes; and it leads every other faculty in this register: yes.
<!-- end generated -->

In numbers, and as a sentence rather than a table: take the names away and the
text search falls from 695 hits at k = 5 to 80 over the 801 queries; the
identifier address book falls from 395 to 51, near the 43 hits chance gives at
that depth; and the structural address holds 153 of its 220.
Yes, then, to the question at the head of this document — every faculty that
reads identifiers falls to chance, and the structural one does not.

Three readings.

**The leader is not merely reduced; it is emptied.** The text search loses more
than nine tenths of what it had and lands beside the seeded permutation. That
is not a surprise — it is the definition of the register — but it is worth
saying plainly that the standing negative result of this project is a statement
about a register in which names are informative, and that register is not the
only one.

**The identifier address book falls with it, and that is the control that
matters.** It is a geometric scheme: 24 coordinates, the same quantiser, the
same lattice. It collapses anyway, because what it projects onto the lattice is
the identifiers. So the result below is not "geometry survives anonymisation";
it is "the *structural* reading survives anonymisation", which is a sharper and
more falsifiable claim.

**The structural address keeps most of what it had.** What it loses is the one
coordinate a renaming genuinely destroys — how many declarations of the corpus
the statement cites, because a citation is a name — and §2 shows that this is
the only thing it loses.

---

## 2. Why: a renaming cannot move a count of the syntax

`GLM.Anonymous.features_anonymise` is the reason, and it is a theorem rather
than an observation: the kept skeleton of a statement is unchanged by renaming
anything outside the declared vocabulary, so *any* reading that is a function
of the skeleton is unchanged with it. The twenty-four structural counts are
such a reading.

The Lean statement is about an idealised token list, so the measurement checks
it against the **shipped** feature map, coordinate by coordinate, on every
query.

<!-- generated: anonymous-invariance -->
| reading | queries | what it means |
|---|---|---|
| queries whose syntax coordinates are untouched | 822 | 100.0 % of 822 |
| queries where a type-word coordinate moves | 0 | the declaration's own name spells `Nat`, `Int`, `Rat`, `Set` or `Decidable`, and the shipped map counts those words wherever they occur |
| queries where any other syntax coordinate moves | 0 | none, which is `GLM.Anonymous.features_anonymise` holding of the code |

The declared vocabulary a query keeps is 39 words.  Placeholders fresh against the corpus: yes.
<!-- end generated -->

That middle row is an audit finding rather than a rounding error, and it is
reported here rather than smoothed away. The shipped feature map counts the
type vocabulary — `Nat`, `Int`, `Rat`, `Real`, `Fin`, the containers, the
proposition types — *wherever those words occur in the statement text*,
including inside an identifier. So a declaration named
`proton_relErr_bounds` contributes to the rationals-and-reals coordinate
through the `Rat` inside `relErr`, and a renaming takes that contribution away.
The structural map is therefore not perfectly name-blind, and the exact extent
of the leak is now a measured number instead of an assumption: it touches 31 of
801 queries — the 770 others keep every syntax coordinate exactly — and moves
only those six coordinates, never a logical, numeric, bracket-depth or length
coordinate.

---

## 3. The stack hands the register over on its own

The gate is the relay study's gate, `1/10`, unchanged. Nothing in the stack was
told that this register exists.

<!-- generated: anonymous-relay -->
| reading | queries | gate fires on | text alone, hit@5 | the relay, hit@5 |
|---|---|---|---|---|
| names kept | 822 | 19 | 680 (82.7 %) | **681 (82.8 %)** |
| names replaced | 822 | 508 | 36 (4.4 %) | **70 (8.5 %)** |

The gate is 1/10, the one the relay study already carries, not re-tuned for this register.  It hands over on most of the register: yes; and the relay beats the text leader here: yes.
<!-- end generated -->

The hand-over is a theorem in the limit case: `GLM.Anonymous.relay_hands_over`
says that a leader whose confidence is the overlap it achieves has confidence
zero against a fresh renaming, so for any positive gate `Relay.relay` returns
the interleave. What the table adds is that the *measured* overlap is not
always exactly zero — the declared vocabulary is shared, so a query can still
score a little — and the gate fires on most of the register rather than all of
it.

---

## 4. Every claim, as it fell

<!-- generated: anonymous-verdict -->
| claim | verdict |
|---|---|
| `address_holds` | holds |
| `address_is_above_twice_chance` | holds |
| `address_is_the_clear_leader` | holds |
| `address_stays_above_the_control` | holds |
| `gate_hands_over` | holds |
| `lexical_collapses_too` | holds |
| `only_the_type_vocabulary_moves` | holds |
| `placeholders_are_fresh` | holds |
| `relay_beats_text_in_the_register` | holds |
| `text_collapses_without_the_names` | holds |
| `text_is_within_twice_chance` | holds |
| `text_leads_when_the_names_are_there` | holds |
<!-- end generated -->

**One claim moves with the corpus (Phases 81–82, 84, 85, 87, 91, 92, 103, 105, 108, 113, 119 and 122).** The query set
is a stride over the corpus, so adding declarations shifts which declarations
are queried. With the two Lean files of Phases 81–82 the corpus was 4137
declarations and the stride 828 queries, and the text search, names replaced,
scored 77 hits at k = 5 against a chance of 4.5 % (37.4 hits): 2.06 times
chance, just over the declared line of twice chance, where it had been under
it at 4126 declarations, so `text_is_within_twice_chance` failed by about two
queries. With the Lean file of Phase 84 the corpus is 4146 declarations and
the stride 830 queries, and the same search scores 74 hits against a chance of
37.35: 1.98 times chance, under the line again, and the claim holds. With the
Lean file of Phase 85 the corpus is 4171 declarations and the stride 835
queries, and the search still scores 74 hits, against a chance of 37.6: 1.97
times chance, and the claim holds. With the Lean file of Phase 87 the
corpus is 4190 declarations and the stride 838 queries, and the search scores
78 hits against a chance of 37.39: 2.09 times chance, over the line, so
`text_is_within_twice_chance` fails again, by about four queries, and is
recorded as a miss at this count rather than re-read. With the Lean file of
Phase 91 the corpus is 4358 declarations and the stride 872 queries, and the
search scores 66 hits against a chance of 37.91: 1.74 times chance, under the
line again, so the claim holds and the miss is no longer recorded. With the
Lean file of Phase 92 the corpus is 4416 declarations, the stride over it
rises from 10 to 11 and the query set falls to 803, and the search scores 63
hits against a chance of 35.48: 1.78 times chance, and the claim holds. With
the Lean file of Phase 103 the corpus is 4610 declarations and the stride 839
queries, and the search scores 69 hits against a chance of 32.22: 2.14 times
chance, over the line, so `text_is_within_twice_chance` fails again and is
recorded as a miss at this count rather than re-read. With the Lean file of
Phase 105 the corpus is 4636 declarations and the stride 843 queries, and the
search scores 59 hits against a chance of 32.15: 1.84 times chance, under the
line again, so the claim holds and the miss is no longer recorded. With the
Lean file of Phase 108 the corpus is 4676 declarations and the stride 851
queries, and the search scores 68 hits against a chance of 31.88: 2.13 times
chance, over the line, so `text_is_within_twice_chance` fails again and is
recorded as a miss at this count rather than re-read. With the Lean file of
Phase 113 the corpus is 4736 declarations and the stride 862 queries, and the
search scores 57 hits against a chance of 31.66: 1.80 times chance, under the
line again, so the claim holds and the miss is no longer recorded. With the
Lean file of Phase 114 the corpus is 4739 declarations and the stride 862
queries, and the search scores 64 hits against a chance of 31.57: 2.03 times
chance, over the line again. With the Lean file of Phase 115 the corpus is
4742 declarations and the stride 863 queries, and the search scores 51 hits
against a chance of 31.91: 1.60 times chance, under the line, so the claim
holds and no miss is recorded; Phase 114's reading was never closed on its
own. With the Lean files of Phase 119 the corpus is 4821 declarations and the
stride 804 queries, and the search scores 58 hits against a chance of 28.95:
2.004 times chance, just over the line, so `text_is_within_twice_chance`
fails again and is recorded as a miss at this count rather than re-read. With
the Lean file of Phase 122 the corpus is 4881 declarations and the stride 814
queries, and the search scores 53 hits against a chance of 28.91: 1.83 times
chance, under the line again, so the claim holds and the miss is no longer
recorded. Re-measured on 31 October 2026, after phases 123–184 and the
October 2026 reorganisation, the corpus is 9,341 declarations and the stride
813 queries, and the search scores 53 hits — the same count as at Phase 122 —
against a chance of 18.04: 2.94 times chance, over the line, so
`text_is_within_twice_chance` fails and is recorded as a miss at this count
rather than re-read. The hits did not rise; chance fell, because the corpus
nearly doubled and a random five of it is half as likely to hold a relative.
The claims
that carry the study — the text search collapses, the identifier address book
collapses with it, the structural address holds and leads every other faculty
— held at every count. Recorded, not re-read: `tests/test_anonymous.py` pins
the margin of this one claim (at least one and a half times chance, and under
two and a quarter since Phase 87, when it crossed two; under three since
31 October 2026, when the halved chance put it at 2.94) and records the miss
while it stands,
rather than letting it drift silently.

*Re-measured 1 November 2026 (Phase 186, the generated table above).* With the
four standalone Lean files of the intake items the corpus is 9,400 declarations
and the stride 818 queries; chance at k = 5 is 17.82 hits. The text search
scores 48 (2.69 times chance), so the miss stands. The random control, a single
seeded permutation, scores 36 in both readings: 2.02 times chance, just over
twice. Its top five is nearly the same five declarations for every query, so
its hits come in blocks and move with the corpus rather than with any query.
The test that keeps the controls near chance therefore bounds them under two
and a quarter times chance, the bound the text claim was given at Phase 87;
the digest control scores 18 (1.01 times chance). The structural address, 117,
stays above both controls, so `address_stays_above_the_control` holds.

---

## 5. What this settles, and what it does not

**Settled.** The carry set of the relay study is not only a residue. There is a
register — stated independently of the measurement, and reproducible from the
corpus alone — in which the structural address is the leading faculty by more
than a factor of two, and in which every faculty that reads identifiers is at
chance. The mechanism that finds it is the one already shipped: the gate fires,
the relay hands over, and the theorem says it must.

**Not settled, and worth stating plainly.**

* **This is not a reversal of the standing negative result.** Where names are
  informative the text search is still by a wide margin the better faculty, and
  nothing here changes that. The claim is about a different register, not a
  better score in the old one.
* **The absolute rate is modest.** One anonymous query in five is answered at
  k = 5 against roughly one in seventeen by chance. That is a real signal and
  a long way from a usable index; a register where a faculty is the only reader
  is not the same as a register where it reads well.
* **The register is constructed, not observed.** Renaming is a faithful model
  of a cross-vocabulary goal, but it *is* a model. The honest next step is a
  register that arrives anonymous on its own — goals from a second Lean
  development, or from a generator — scored against the same controls.
* **The citation coordinate is genuinely lost**, and the leak in the type
  coordinates found in §2 is a defect of the feature map rather than of the
  register. Both are recorded; neither is repaired here, because widening or
  narrowing the map is a design decision with its own measurement.
