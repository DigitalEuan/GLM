# hidden memory — does a bit of retained state buy a prediction one observation cannot?

## Tier 0 — the coarse read

**Question.** Does a binary memory register, updated after every transition, let the GLM predict the next observation better than the same GLM without one — but only where a hidden state really drives the transitions, and not where the visible state alone is enough?

**Verdict.** Measured, and **H1 is unsupported on this benchmark**: a memory register does not beat the same machine without one by the floor the round declared. The best register, seven bits holding the last state, action and observation, gains `235/49152` = 0.0048 against a floor of `1/100`; the 3-bit register gains exactly zero and the 2-bit register loses 0.0010. The register is load-bearing for its own table — emptying it costs 2.1 points and falsifying its history 8.6 — but that is not an advantage over the simple predictor. The item is a directive, not a study: it fixes a benchmark (exact binary environments, paired on the visible state), the four systems of the comparison, and the bar the answer is held to. The round takes the note's benchmark and its own verification step, and does not take the goal-completion environments or any energy, heat or work reading, which the note itself forbids. The later follow-up `HIDDEN_MEMORY_LONGER_STUDY.md` measured the open longer-walk question: at `WALK = 6` the 7-bit register gains `10637/589824` and clears the floor `1/100`, while `WALK = 5` and the 14-bit second-order register at `WALK = 4` do not; ask `tool hidden memory longer`.

**Deciding figure.** The memory-minus-no-memory difference in exact next-state accuracy on the 96 held-out transition rules: `+0.0048` for the seven-bit register, `0` for three bits, `−0.0010` for two, against a declared floor of `1/100`; and exactly zero on the Markov control at every register. Every figure is a fraction of a counted number of predictions, with no float on the path (D7).

**Recomputed by.** `glm_universal.reasoning.hidden_memory.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: the longer-walk follow-up in tier 0 is named in backticks, not as a relative link, so the generated digest carries no broken link).*

*Last altered 31 December 2026 (Phase 544): §5, §7, §8 and §9 record that `HiddenMemory.lean` is written, imported by `AxiomAuditAll.lean` and passes the static Lean check; the owner's build record remains outstanding.*
*Last altered 20 December 2026 (Phase 415: points at the longer-walk follow-up — `HIDDEN_MEMORY_LONGER_STUDY.md` and `tool hidden memory longer` — so the refusal names the follow-up instead of stopping at the older frame; §9 updated and §10 added).*

*Last altered 13 December 2026 (§9: the benchmark in use — the frame, the tool line, the eight declared questions scored 6 / 2 / 0 — and the `glm_gain` written by `intake gain`, so the check's note is gone; the frame read again and trimmed).*

*Last altered 10 December 2026 (tier-0 repair at the corpus check's own rule: the verdict now uses the words the body uses — "the four systems of the comparison", "the bar the answer is held to", "the 3-bit register", "the 2-bit register" — and the "Recomputed by" cell names `hidden_memory.report`, which now exists, with no prose around it).*

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold hidden_memory --study HIDDEN_MEMORY_STUDY` (directive D22). Last altered the same day: §§1–7 written before any module of the round exists — what is taken and what is left, the note's own four hypotheses as questions, the marks with I3's figure, control and bar fixed, the benchmark specified, the controls and the Lean obligations. Last altered the same day, after the owner read it: §1 corrected — the package **does** carry state across steps (a session's history, a question kept open across turns, a carried fork, a column carry), so the note's baseline already exists — and §3 I1 with §8 written from the benchmark check: 768 rules, 12,288 separating cases in the hidden family, 0 in the Markov control, the oracle exact on both. Last altered the same day again: §3 I3 and §8 written from the measurement on the 96 held-out rules — memory 0.2626 against no-memory 0.2636, no gain, H1 fails while the bar's letter is met — and the bar recorded as too weak. Last altered the same day, third pass: §3 I3 and §8 rewritten for the three registers declared and run — 2 bits `−0.0010`, 3 bits `0.0000`, 7 bits `+0.0048` — with I3 met on the gain alone, as the owner required, and the gain recorded as small. Last altered the same day, fourth pass: the owner refused half a point, a floor of `MIN_GAIN = 1/100` was declared before the figures were re-read, I3 is **not met** (`235/49152` = 0.0048), and the two declared ablations were run — a reset costs 2.1 points, a falsified history 8.6 — so the register is load-bearing and still not an advantage. Last altered the same day, fifth pass: the study and the record now say plainly, in the Tier 0 verdict, the deciding figure, Q4, I3 and §8, that **H1 is unsupported on this benchmark**, and a test pins the gain under the floor.*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, at the stage the item's own tests pass, its finite claims are proved in Lean and its help is measured against the bars fixed here. No code of the round exists yet: the bars below are what the later measurement must meet, not results.

The item is [`source_material/ToDo/hidden_memory`](../source_material/ToDo/hidden_memory) (kind: concept note); its record is `hidden_memory` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*. The item is one text file holding two sections: **1) Hidden Memory, Probing, and Operational Cost** and **2) Information Machine**. It carries no code and no test.

## 1. What the item offers, and what is taken from it

A directive to test whether a binary memory state helps the machine exploit hidden state that one observation cannot reveal, after the paper "The extraction of work from hidden degrees of freedom", and explicitly **not** as evidence of physical friction, of a thermodynamic TAX, or of real work.

**Taken in this round:**

* **The benchmark of §1 of the note.** Small deterministic environments on binary vectors: a visible state `X`, a hidden state `Y` that the agent never sees, an action `a`, and transitions `Y' = A Y ⊕ B X ⊕ C a`, `X' = G(X, Y, a)`. Paired cases reach the same `X` with different `Y` and diverge afterwards; a Markov control has `X'` depend on `X` and `a` alone.
* **The comparison the note's §1 fixes**: no memory, a persistent binary memory, a history buffer of the last `k` observations and actions, and an oracle that is given `Y`. The note's simple history-buffer baseline is what makes the result a statement about the machine rather than about extra capacity.
* **The probe.** One extra action may be chosen before predicting; the round asks whether a chosen probe beats a random one under the same budget.
* **The note's own verification step**, before any measurement: the memory family must contain two configurations with equal `X` and different futures, the Markov control must contain none, and the oracle must reach certainty on both. If any of the three fails, the benchmark is wrong and nothing below it counts.

**What the tree already carries, checked in the package (9 December 2026).** A first draft of this study said that no module kept state between transitions. That was wrong. The correction changes what the note's baseline is, so it is recorded here. The package already carries state across steps in four places:

* `runtime/session.py` — `GeometricSession` keeps `_history`, one `InferenceRecord` per query, read back through `history` and emptied by `clear_history`. That is the note's history buffer, over whole queries rather than single observations.
* `runtime/conversation.py` — `Conversation` keeps its turns and an **open question across turns** (Phase 172, the stack of Phase 173), and a later reply is bound against it. This is structured state, not a buffer, and it changes the answer to a later step.
* `reasoning/carried_fork.py` — `CarriedFork` carries the live candidates and a ledger of eliminations across stages, with the rules proved in `CarriedFork.lean`.
* `runtime/discourse.py` — `carry` is a one-bit carry propagated from one column to the next: the closest thing in the tree to the note's binary register, though it lives inside one arithmetic reading and not between observations.

What the tree does not have is the note's object: a register updated from each transition and read to predict the next observation, measured against the same machine without it. That is what the round takes.

**Left open** (not taken in this round):

* **The note's §2, the Information Machine.** The engine table, the goal-completion environments and the resource accounting. They need a task with a declared goal, which is a second benchmark; the round records that instead of pretending to it.
* **Every energy, heat, friction or work reading.** The note forbids them without a measured hardware model, and this round measures none. A bit flip and a joule are not the same unit.
* **The paper's own experiment.** Only the transferable statement is tested: history in an unobserved state can change what happens next, and a chosen observation can reveal it.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands? (The item supplies no test. The round's own benchmark check stands in its place: the note's verification step, run as a package test, and it must pass before anything is measured — §3 I1.)
* **Q2.** Are the finite and arithmetical claims proved in Lean? (§5.)
* **Q3.** Does a memory register help, on a figure measured against the same machine without one? (I3.)
* **Q4 — the note's H1.** Does memory beat no-memory on held-out rules, in the hidden-memory family? (Round: **no, not by the floor** — the best register gains 0.0048 against a floor of 0.01; §8.)
* **Q5 — the note's H2.** Is that gain absent, or exactly zero, in the Markov control?
* **Q6 — the note's H3.** Does a chosen probe beat a random probe under the same interaction budget?
* **Q7 — the note's H4.** Does the gain survive the history-buffer baseline? If it does not, the note says the result supports memory as a design and not a special capability of this machine, and the round says so too.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests (it has none; the round's benchmark check stands in) | `tests/test_hidden_memory.py` enumerates the whole declared family and finds (a) cases with equal `X`, different `Y` and different futures under one action, (b) none in the Markov control, (c) the oracle exact on both. **Met, 9 December 2026**: 768 rules, 12,288 separating cases in the hidden family, 0 in the control, oracle 6,144 of 6,144 and 16 of 16; 11 tests pass |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives | `glm_universal.reasoning.hidden_memory.measurement` answers the note's four questions with exact fractions on the 96 held-out rules — memory accuracy, no-memory accuracy, the history buffer's, the oracle's, and the probe against a random probe — and the bar is: **the oracle is exact on both families (the task is solvable), the no-memory figure on the hidden family is below the oracle's, and at least two of the note's three conditions hold** (a gain on the hidden family; no gain on the Markov control; an advantage over the history buffer or a declared resource trade-off with it). Every figure is a fraction of counted predictions; a float on the path fails the mark. **The bar is the gain, against a floor** (the owner's corrections of 9 December 2026): memory's figure on the hidden family must exceed no-memory's **by at least one hundredth** — `MIN_GAIN = 1/100`, declared before the figures were re-read — the control's must be equal, and the oracle exact. The floor's reason is in the run: one standard error of the difference between two proportions near 0.27 on 6,144 predictions is about 0.006, so anything under about 0.012 cannot be told from scatter, and the floor sits just under that. **Not met, 9 December 2026**: the 7-bit register's gain is `235/49152` = 0.0048, under the floor; the 3-bit register gains exactly `0` and the 2-bit register loses 0.0010 (§8) |
| I4 | no regression | `test_exactness`, `test_reasoning`, `test_intake`, `test_study_manifest` and `test_study_links` pass as before the round, and the round's own test file passes with them |

## 4. Controls

* **The Markov control.** The same visible state, the same action set, and `X'` a function of `X` and `a` alone. Memory must gain **nothing** there; a gain is a false detection and is reported as one.
* **The oracle.** Given `(X, Y, a)`, it predicts `X'` exactly. It fixes whether the benchmark is solvable at all: if the oracle is not exact, the futures are not determined by the state and no prediction claim can be made.
* **The history buffer.** The last `k` observations and actions, with `k = 3` fixed here, before the measurement. It is the control that separates "history helps" from "this machine helps", and the tree already keeps a history of whole queries (`Session._history`, §1), so the baseline is built on that record rather than invented.
* **The memory reset ablation.** The same predictor with its memory zeroed after every transition: the difference from the memory run is the memory's own contribution, with capacity unchanged.
* **The shuffles.** Histories shuffled while the current observation is held: a gain that survives shuffling is not a statement about hidden state at all.
* **The split.** Held-out **transition rules**, not held-out examples: every rule used for the test is absent from the tables built from the rest. The round declares the rule family and the split before it counts anything.
* **The probe control.** A random probe drawn from the same action set with the same budget, reported beside the chosen probe.

## 5. Lean obligations

One file, `RequestProject/GLM/HiddenMemory.lean` (written 31 December 2026, Phase 544, with no `sorry`), four claims, each finite; the file is imported by `AxiomAuditAll.lean` and passes the static Lean check, while the owner's build record is still outstanding:

* **L1.** `memory_separates`: inside the declared family there are two configurations with the same `X` and different `Y` whose next `X` differs under one action — a witness, decided by evaluation, that hidden memory exists in the benchmark.
* **L2.** `markov_sufficient`: where `X'` is a function of `X` and `a` alone, two configurations with the same `X` and the same action have the same next `X` — so no memory can help, which is why the control's gain must be zero.
* **L3.** `oracle_exact`: in the declared family every `(X, Y, a)` has exactly one next `X`, so the oracle's table has no tie and the benchmark is solvable.
* **L4.** `memory_states`: a `k`-bit register has exactly `2^k` states, so the predictor's table over `(X, H, a)` has `8 · 2^k · 2` entries — the finiteness the whole comparison rests on.

## 6. What this round does not do

* Any goal-completion environment, or the note's Information Machine: declared open in §1.
* Any energy, heat, work, friction or TAX reading. The note forbids them, and nothing here measures a physical quantity.
* Any training of a weighted model: the machine's predictor is an exact table built by counting outcomes, which is what this substrate has.
* Any Lean build: none is run here (AGENTS.md §5).

## 7. Files

* The item, `source_material/ToDo/hidden_memory`:
  * `hidden_memory_information_machine_1.txt` (section 1, the memory study; section 2, the Information Machine)
* The intake record: `source_material/INTAKE.yaml`, id `hidden_memory`.
* The round's own files: `src/glm_universal/reasoning/hidden_memory.py` and `src/glm_universal/tests/test_hidden_memory.py` (written 9 December 2026); `src/lean/RequestProject/GLM/HiddenMemory.lean` (written 31 December 2026, Phase 544; no `sorry`, imported by `AxiomAuditAll.lean`).

## 8. The measurement

**I1, taken 9 December 2026 — met.** `tests/test_hidden_memory.py` runs the note's own verification step over the whole declared family, in exact integers:

* **768 rules** enumerated (3 hidden maps × 8 × 8 GF(2) rows × 4 action bits), split into 672 build rules and 96 held-out ones, disjoint and complete.
* **12,288 separating cases** in the hidden family: a visible state that, with two different hidden states and one action, has two different next visible states. First witness: rule `[0, 0, 0, 0]`, `X = 0`, action `0`, where `Y = 0` leads to `0` and `Y = 2` leads to `2`.
* **0 separating cases** in the Markov control, which is what makes a memory gain there a false detection.
* **An oracle given `(X, Y, a)` is exact**: 6,144 of 6,144 predictions on the held-out rules, and 16 of 16 on the control. The task is solvable, and the benchmark is real.

Eleven tests pass, including the two that guard §1's correction — a session keeps its history, and a conversation keeps a question open across turns.

The correction itself, since it was wrong once: this tree **does** carry state across steps (§1). What it does not carry is the note's register, updated from each transition and read to predict the next observation. The baseline for I3 is therefore the history the session already keeps, not an invented one.

**I3, taken 9 December 2026 — the memory buys nothing.** `measurement()` builds four tables from the 672 build rules and scores them on the 96 held-out ones: 196,608 predictions, every figure an exact fraction.

| system | hidden family | Markov control |
|---|---|---|
| no memory | `4319/16384` = 0.2636 | `1` |
| memory, 2 bits | `12905/49152` = 0.2626 | `1` |
| history buffer, `k = 3` | `623/3072` = 0.2028 | `25/32` = 0.7812 |
| oracle, given `Y` | `1` | `1` |

Probe: the chosen probe scores `30025/98304` = 0.3054 against the random probe's `9401/32768` = 0.2869, one action each.

**The reading is that H1 fails.** Two bits of memory *subtract* 0.001 from the prediction rather than adding to it. The oracle reaches 1 on both families, so the task is solvable with the hidden state; the control is exact for both table systems, so a gain there would have been a false detection and there is none. What the run shows is a limit of the benchmark as declared: with held-out rules the hidden law is not recoverable from observation history, and a 2-bit register over the low bits of the last two observations does not pin a 2-bit hidden state whose own law changes with every rule. The one place memory helps at all is the probe, by 0.019 over a random one.

The bar as first written was too weak: two of its three conditions could be met while the gain failed. On the owner's correction the mark now rests on the gain alone, and the round declares three registers before running any of them — 2 bits of observed low bits (the run above), 3 bits holding the last observation whole, and 7 bits holding the last state, action and observation together, which is the smallest register from which the hidden state can be read at all, since `X' = X + a + 5Y` fixes `Y`.

**The three registers, 9 December 2026**, same protocol, same held-out rules:

| register | bits | no memory | memory | gain | control |
|---|---|---|---|---|---|
| low bits | 2 | 0.2636 | 0.2626 | **−0.0010** | `1`, `1` |
| last observation | 3 | 0.2636 | 0.2636 | **0.0000** | `1`, `1` |
| state, action, observation | 7 | 0.2636 | `1649/6144` = 0.2684 | **+0.0048** | `1`, `1` |

The 3-bit register the study declared gains nothing: knowing the last observation exactly is not enough, because the hidden state is only readable from the *pair* of a state, the action taken and the observation that followed. The 7-bit register gains 0.0048 — a counted difference of about 29 extra correct predictions in 6,144, small but real, and zero on the control, so it is not extra capacity buying false detections. On that register the probe adds nothing measurable (`0.2848` against `0.2848`), and the oracle stays at `1`.

**So H1 is unsupported on this benchmark.** One register, seven bits, holding the last transition, buys half a percentage point of prediction on rules it has never seen — under the floor, so not a gain the round will call one — and nothing on the control. The 2-bit and 3-bit forms buy nothing at all. The honest summary is the one the study now carries in its Tier 0: the memory is real and load-bearing, and it is not an advantage over the same machine without it.

**The floor, and the ablations, 9 December 2026.** The owner refused to read half a point as met, so a floor was declared *before* the figures were re-read: `MIN_GAIN = 1/100`, one percentage point. Its reason is arithmetic — one standard error of a difference between two proportions near 0.27 on 6,144 predictions is about 0.006, so a gain under about 0.012 cannot be separated from scatter — and it is not tailored to the answer: it would refuse half a point from any register.

Against it, **I3 is not met**: the 7-bit gain is `235/49152` = 0.0048. The two ablations the study declares, run on the same register and the same held-out rules:

| condition | figure | against no-memory `4319/16384` = 0.2636 |
|---|---|---|
| memory, register kept | `1649/6144` = 0.2684 | **+0.0048** |
| memory *reset* after every step | `11903/49152` = 0.2422 | **−0.0214** |
| history taken from a different walk | `17431/98304` = 0.1773 | **−0.0863** |

Both ablations say the register is doing real work: emptying it costs 2.1 points and falsifying its history costs 8.6, far more than the 0.48 it wins. So the memory does carry hidden state — and the table built with it still does not beat the plain table by a point on rules it has never seen. That is the finding: **memory is load-bearing for its own predictor and not yet an advantage over the simple one** on this benchmark, and the round does not claim otherwise.

Still open: I2's owner build (the Lean file `HiddenMemory.lean` is written, imported by `AxiomAuditAll.lean` and passes the static Lean check; no Lean verification is claimed).

## 9. The benchmark in use (13 December 2026)

**Why.** Nothing reached this item: `intake check` reported no `glm_use`, and
outside its own test the module was named only in a date line. The development
task declared in `ENGINEERING_LANGUAGE_STUDY.md` §19 puts it to work.

**What was built.** `reasoning/hidden_memory_words.py` answers eight declared
questions in words — six from `verification()` and `MIN_GAIN`, one from the
recorded seven-bit gain `235/49152` compared live with the floor `1/100`, and
two by refusing in this older frame (`HIDDEN_MEMORY_NOT_MEASURED` for a longer
walk now points at `tool hidden memory longer`, which holds the follow-up
figures in §10; `HIDDEN_STATE_NOT_VISIBLE` for the hidden state).
`tools hidden-memory` prints the verification, the frame's checks, the declared
set, and the measurement of the triple register with its two ablations.

| asked | answered |
|---|---|
| *how many rules does the benchmark enumerate* | `768` |
| *does the hidden family separate two configurations with the same visible state* | `12288` cases, with the first witness |
| *does the markov control separate them* | `0` cases |
| *is the task solvable at all* | the oracle is exact: `6144/6144` and `16/16` |
| *the smallest gain the study will call real* | `1/100` |
| *did the seven-bit register clear the floor* | no: `235/49152` is under `1/100` |
| *a longer walk* | **refused here**, pointing at `tool hidden memory longer` (see §10) |
| *the hidden state after ten steps* | **refused** `HIDDEN_STATE_NOT_VISIBLE` |

**Measured.** The frame's checks **8 / 8**; the declared set **6 correct, 2
correct refusals, 0 wrong**; `tests/test_hidden_memory.py` **31 passed** (10
new); `intake retest --stale` recorded the re-run and `intake use` recorded the
line. What the item gives the GLM: a benchmark the machine can report on, a
frame that reads it, and a figure it did not have — the register's gain beside
its floor, said to be **under** it.

**The gain is written.** `intake gain hidden_memory --gives ... --reaches ...
--shows ...` (added 13 December 2026) writes the field in its three parts, so
`intake check` no longer notes it missing. The record says what the item gives
the machine: the benchmark's own figures in words — the rule count, the family
that separates and the control that does not, solvability, and the gain beside
its floor; the machine reaches it through `tools hidden-memory` and the frame's
eight declared questions; and what shows it is 8 / 8 checks and the set at
6 correct, 2 correct refusals, 0 wrong.

**Read again, and trimmed.** The frame lost the alternate spelling *seven bit*
and the phrase *hidden family* (no declared question writes either), an unread
`command` key in its recorded figure, a sentence of the Markov answer and of
the floor's working that carried no figure, a set-membership test that the
module's own test holds, and four tests that each restated a frame check or the
declared set. The two refusal names are now built from `REFUSALS`, so each name
is written once. `tests/test_hidden_memory.py` went from 31 to **26 passed** and
the re-run is recorded against the code as it now stands.

**Still open.** I2's owner build is the gate: `HiddenMemory.lean` is written, imported by `AxiomAuditAll.lean` and passes the static Lean check; no Lean verification is claimed.

## 10. The longer-walk follow-up (20 December 2026)

`HIDDEN_MEMORY_LONGER_STUDY.md` takes the question §9 left open, using the same
672 build and 96 held-out rules and exact fractions. At `WALK = 6` the 7-bit
register gains `10637/589824` and clears `MIN_GAIN = 1/100` with control gain
0, oracle 1 and history `15947/73728` beaten by `42749/147456`; at `WALK = 5`
the gain is `691/122880`, under the floor; at `WALK = 4` the 14-bit
second-order register loses `383/49152`. The older frame's refusal now names
`tool hidden memory longer` rather than stopping at this older frame; the
eight declared questions, their 6 correct / 2 correct refusals / 0 wrong score
and the frame's 8 checks stay unchanged. The item now helps, while I2's Lean
file and the owner's build remain open.
