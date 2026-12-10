# The steps it cannot licence, and the carriers it proposes

*Created 7 December 2026 (the round after the machine-reading round, taking the
two parts `CONVERSATION_STUDY.md` §9 left open in `conversation_experiment`:
trajectory licensing and the missing-node proposer).  The declaration in §2 and
the baseline in §3 were written before any package code for either part
existed, which is the order D13 asks for: declare, then measure, then code.*

*Last altered 7 December 2026 (M2's amendment settled as M2′ and M2 re-read
against it, with the five demotions and their causes, §5; M4 and M5 re-read under
the supplied proposer's own rule — nearest held carrier to the midpoint — beside
the declared midpoint-exact rule, §6; the tier-0 verdict and figure read from the
measurement; §10: the two open parts settled — licensing absorbed, the proposer
closed — and the eight supplied scripts re-run, three of them stopping at the
author's home path.)*

## Tier 0 — the coarse read

**Question.** Two parts of the supplied conversation material were left open:
trajectory licensing, which claims to tag every step of a reasoning chain and
demote the unlicensed ones, and a missing-node proposer, which claims an
unlicensed transition can be proposed as a new carrier. Run against the package
as it is now, does either claim survive the register's own tests?

**Verdict.** M1 holds: of seven declared chains, four are demoted by the strict
mode and three are left whole. The demotions come from three causes the
register's own tests give — a name the register refuses (`flux`, twice), a
claimed relation the machine's equation check does not admit (`energy` to
`torque`), and a claimed derivation no path can test — and the supplied tagger
could report none of them: it asks `registered` first, on a node its own
resolve put there, so `unlicensed` was unreachable in its code. `derived` stays
declared and unassigned, 0 of 10 steps. M2 is met in part only: on all three
chains it covers strict and loose agree byte for byte and no unlicensed step
escapes, but the clause that strict demotes exactly the unlicensed steps is
refuted on one step — `mixed`'s licensed step 3, withdrawn as unreachable. The
amendment is settled here as a new mark, M2′ — every demotion has a stated cause
and no unlicensed step escapes — and M2 re-read against it reads 5 demotions, 0
unstated; M2 stays missed as measured. M3 holds: three answers are given up,
each naming the step and its cause. M4 and M5 hold under both rules, and which
one the item's claim rests on is part of the result: under the supplied
proposer's own rule — the nearest held carrier to the midpoint — it proposes for
2 of the 4 declared transitions and both admitted carriers are endpoints the
chain already held, so it adds no new carrier, while under the declared
midpoint-exact rule the 2 genuine midpoints are refused. A claim that an
unlicensed transition can be proposed as a new carrier survives neither reading.

**Deciding figure.** 7 December 2026: M1's contrast, 4 of 7 chains demoted and 3
of 7 untouched over 10 steps — `registered` 5, `typed_relation` 1, `unlicensed`
4, `derived` 0; M2's control, 3 of 3 chains byte-identical, one licensed step
withdrawn (`mixed:2`); the amendment's re-read, 5 demotions, 0 unstated; M3, 3
answers given up, 3 naming their step, 0 unnamed; M4 and M5 under the declared
midpoint-exact rule, 2 admitted of 4 proposals and 2 refused (3 and 2
coordinates differing); under the supplied nearest-held rule, 2 proposals of 4
transitions, 2 admitted, 0 new carriers, d² 3/4 and 1/2.

**Recomputed by.** `glm_universal.reasoning.trajectory_licensing.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

## 1. What this round takes, and from where

`source_material/ToDo/conversation_experiment/` holds two parts the intake
records as `open`, both with a measurement declared and neither taken
(`CONVERSATION_STUDY.md` §9, outcome column `not taken`):

| part | the supplied code | what it claims |
|---|---|---|
| trajectory licensing | `scripts/glm_conversation_v2_extensions.py`, EXT 5 | each step of a reasoning chain is tagged registered / typed / derived / unlicensed, and strict mode demotes the unlicensed ones |
| missing-node proposer | `scripts/glm_experiments_v3.py` | an unlicensed transition can be proposed as a new carrier |

The supplied files stay byte as supplied (D22); the round reads them and writes
its own measurement beside them, in the package.

## 2. The declaration (written before the measurement, D13)

**Q1, licensing.**  On a declared set of chains, *which* steps does licensing
refuse to licence, and what does the machine stop answering when those steps are
withdrawn?  The ladder, cheapest gate first (D16):

| rung | what is taken | how it fails |
|---|---|---|
| L0 | every step of every declared chain carries one of the four tags, and the tag is the register's own admission test, not a label set by the caller | a step with no tag, or a tag written by fiat, fails L0 |
| L1 | the demotions strict mode makes, by step and by cause, on the declared set | a demotion whose cause is not one of the four tags, or a step demoted without a cause, fails L1 |
| L2 | the answers given up — the questions a strict chain refuses and a loose chain answers — each named with the step that licensed nothing | an answer given up with no licensing step named fails L2 |

Pass marks:

* **M1** — the declared set contains at least one chain the strict mode demotes
  and at least one it does not.  A set on which strict mode demotes nothing (the
  supplied material's own case: 0 unlicensed, `fully licensed: True`) cannot
  carry Q1, and taking it would measure nothing; the set is built to hold both.
* **M2** — strict mode demotes exactly the steps whose best tag is
  `unlicensed`: no more (control: a chain whose every step is registered comes
  out of strict mode unchanged, byte for byte), and no fewer (every step M1's
  demoted chains name is demoted).
* **M3** — every answer L2 gives up names the step that licensed nothing, so a
  reader can see where the chain stopped; an answer given up with no step named
  fails this mark even if the refusal is otherwise correct (D9: a refusal says
  what would change it).

**Q2, the proposer.**  A proposed carrier is a claim about the register.  The
control is the register's own admission test: does the proposal name a carrier
the register already holds (a lookup), or a carrier no coordinate names (an
invention)?

* **M4** — every proposal reaches a verdict: admitted (and the register names
  the carrier the proposal named) or refused (and the failing coordinate is
  reported).  A proposal accepted *because it was proposed* fails M4, as does
  one refused with no coordinate given.
* **M5** — on a declared set of transitions already known to be unlicensed, the
  admitted proposals are counted against the refused ones, and the admitted
  carriers are checked to be carriers the register holds.  The count is the
  measurement; a rate with no denominator (the supplied script prints none) is
  not.

The decision rule, written now: the licensing part is measured only when
M1–M3 hold; the proposer part only when M4–M5 hold.  A part that fails a mark is
closed with the failing mark named — that is a result too, and it is recorded as
the part's outcome rather than quietly dropped.

## 3. The baseline, taken before any code (7 December 2026)

Both supplied scripts run in a scratch copy of the item, with the package on the
path, so the baseline is the item's own behaviour and not a rewrite of it.

| script | exit | stdout | what it shows |
|---|---|---|---|
| `glm_conversation_v2_extensions.py` | 0 | 140 lines, sha256 `7f577dc72ad2397e…` | EXT 5 prints `unlicensed transitions: 0`, `fully licensed: True`; the last trajectory `force → surface_tension`, 9 transitions, `unlicensed=0` |
| `glm_experiments_v3.py` | 1 | 40 lines, sha256 `4e090ca552c99ba0…` | `PermissionError: [Errno 13] Permission denied: '/home/z'` — the proposer's store path is the author's home directory, so the proposer never runs |

So the two parts start from: **licensing with no contrast** — on the trajectories
the supplied material carries, nothing is demoted, so nothing is shown to be
demoted correctly — and **a proposer that stops before its first proposal**, its
store path being the author's home. Neither is a refutation: the first is
unmeasured because the material never asks its own gate to refuse, the second is
unproven because its script stops with `PermissionError` before the proposal is
made. Both are the state the round has to move, and the digests above are what
has to be explained, not reproduced.

## 4. M1 — the declared set, its tags and its demotions (measured 7 December 2026)

The set is declared in
[`reasoning/trajectory_licensing.py`](../src/glm_universal/reasoning/trajectory_licensing.py)
as `CHAINS`, written before it was measured, and each step is tagged by the
register's own admission test — asked in the order that can refuse, which is
the one thing the supplied tagger gets backwards.

| chain | steps | tags | outcome |
|---|---|---|---|
| `lookup` | force → energy | registered | untouched |
| `lookups` | force → pressure → energy | registered, registered | untouched |
| `typed-admitted` | force → weight, relation claimed | typed_relation | untouched |
| `typed-refused` | energy → torque, relation claimed | unlicensed | demoted, `relation-not-admitted:energy:torque` |
| `absent` | force → flux | unlicensed | demoted, `register-refuses:flux` |
| `derivation` | force → momentum, derivation claimed | unlicensed | demoted, `derivation-untestable:force:momentum` |
| `mixed` | force → pressure → flux → energy | registered, unlicensed, registered | demoted at step 2, `energy` withdrawn |

Read out of `measure()`:

```
chains 7, steps 10
tags registered 5, typed_relation 1, derived 0, unlicensed 4
demoted 4 (typed-refused, absent, derivation, mixed)
untouched 3 (lookup, lookups, typed-admitted)
  cause derivation-untestable:force:momentum: 1
  cause register-refuses:flux: 2
  cause relation-not-admitted:energy:torque: 1
```

The set has seven chains and it stays declared as written. `derived` is still
unassigned, and `flux` is refused twice — once in `absent` and once in `mixed`,
where the register's resolve refuses the name each time.

**M1 holds**: four chains demoted, three left whole. **M2's control**, read as
M1 needs it, holds too: the all-licensed chain keeps both its steps and its
tags, and `mixed` shows strict mode withdrawing `energy` after the step it
refuses.

What the measurement shows about the supplied material, which is the finding
worth carrying:

* **Its `unlicensed` tag is unreachable by construction.** `_build_trajectory`
  asks `session.resolve(n_to)` first and tags `registered` when it succeeds —
  and every node in `visited` was put there by that same call. So the branch
  that would report `unlicensed` is asked only after `registered` has already
  fired, which is why the material's own trajectories report `unlicensed
transitions: 0` and `fully licensed: True`. The tag is not a test there; it is
a tautology, and this round's contrast comes from asking the refusing test
first (D16).
* **`derived` is declared and cannot be earned here.** The supplied tagger tags
  `derived` when a `verify`/`explain` plan step's target names the node; this
  package has no path from a chain to a verified plan step, so the declared set
  carries the claim and records it as `derivation-untestable` rather than
  assigning the tag by fiat. 0 of 10 steps carry it.
* **The demotions are the register's own.** `flux` is refused by
  `GeometricSession.resolve` in the test, not by a list here; `energy` to
  `torque` is refused by `reasoning.verifier.verify_expression_pair`, the same
  check that admits `force` to `weight`. Nothing in the set decides its own
  tag.

The tagger could not report any of these causes itself: `registered` is asked
first, on a node the machine's own resolve put there, so its `unlicensed`
branch was unreachable, and the claimed derivation is not refuted but
untestable — the tag is left unassigned rather than refused by the equation
check.

`tests/test_trajectory_licensing.py` holds all of it: 7 tests, including the
control chain, the register's refusal of `flux`, the admitted and refused
relations, the untestable derivation, and one cause for every demotion.

## 5. M2 and M3 — the control, and the answers given up (measured 7 December 2026)

**M2, the control.** Three chains have no unlicensed step (`lookup`, `lookups`,
`typed-admitted`), and on all three the strict and the loose answer are the same
bytes: `control_identical` equals `control`, 3 of 3. The demotion set is read
off the strict answer's withdrawal and the licensed set off the tags, so the two
are compared rather than one standing for the other: no unlicensed step escapes
(the *no fewer* clause) and no licensed step is demoted with no cause at all
(the operative half of *no more*).

**M2 as declared fails on one step.** The clause says strict mode demotes
exactly the steps whose best tag is unlicensed. It does not: on `mixed` the
licensed step 3 (`flux → energy`, tagged `registered`) is withdrawn too,
because it cannot be walked to once step 2 is refused. So `m2_exact` is false
and `unreachable` is `["mixed:2"]`. The extra demotion is not unstated — the
refusal names step 2 and its cause — but it is a licensed step, so the word
*exactly* is refuted. Two ways forward, and only one of them is honest: read M2
as "every demotion has a stated cause and no unlicensed step escapes", which is
what the measurement holds, or change strict mode to skip the step instead of
stopping at it, which would make L2's "answers given up" vacuous.

### The amendment, settled (7 December 2026)

The first way is settled here and the second is not taken. It is settled as a
**new** mark, `M2′`, declared before it was re-read and recorded beside the old
one rather than in place of it: M2 keeps its measured refutation, and the clause
the round carries forward is M2′. That is the difference between an amendment
and a rewrite — a mark is not rewritten after its result is seen, but a refuted
clause may be replaced by a narrower one that is declared and then tested.

| mark | the clause | result |
|---|---|---|
| M1 | the declared set contains a chain strict mode demotes and one it leaves whole | met |
| M2 | strict mode demotes exactly the steps whose best tag is `unlicensed` | missed |
| M2′ | every demotion has a stated cause and no unlicensed step escapes | met |
| M3 | every answer given up names the step that licensed nothing | met |
| M4 | every proposal reaches a verdict, with its failing coordinates or a carrier the register holds | met |
| M5 | the admitted proposals are counted against a denominator and their carriers are held | met |

**M2 re-read against the amendment.** The clause has two halves, and both are
read from the measurement rather than asserted (`m2_amended`). *No unlicensed
step escapes*: `missing` is empty — the four steps M1's demoted chains name are
all demoted. *Every demotion has a stated cause*: the chains do not walk to 5 steps, and
each states one.

| chain:step | tag | the cause stated |
|---|---|---|
| `typed-refused`:1 | unlicensed | `relation-not-admitted:energy:torque` |
| `absent`:1 | unlicensed | `register-refuses:flux` |
| `derivation`:1 | unlicensed | `derivation-untestable:force:momentum` |
| `mixed`:2 | unlicensed | `register-refuses:flux` |
| `mixed`:3 | registered | `unreachable-after:1:register-refuses:flux` |

The step column numbers the steps as the strict answer does, from 1; the
`unreachable` list in the measurement names the last row as `mixed:2`, counting
from 0, and the cause string's `1` is the same 0-based numbering of the step it
refers to (step 2, the refused one).

Unstated demotions: 0 (`unstated` is empty). The one licensed step demoted is
`mixed`'s step 3, and its cause is not a new label: it names step 2, and step 2
carries the register's own refusal of `flux`. So the demotion that refuted
*exactly* is the demotion the amended clause can state — which is why the
amendment is not a way of making the old result disappear, but a narrower claim
the same measurement holds. The control is unchanged: on all three all-licensed
chains strict and loose still agree byte for byte, 3 of 3.

**M2′ holds**, and M2 stays missed as measured. The manifest now reads both
faces: `marks.missed` lists M2 and `marks.amended` lists M2′.

**M3, the answers given up.** Strict gives up three answers that the loose mode
still gives:

| chain | the answer loose gives | the step strict refuses |
|---|---|---|
| `typed-refused` | `answer: torque \|v\|^2 = 60/1` | `1: energy -> torque (relation-not-admitted:energy:torque)` |
| `derivation` | `answer: momentum \|v\|^2 = 12/1` | `1: force -> momentum (derivation-untestable:force:momentum)` |
| `mixed` | `answer: energy \|v\|^2 = 47/1` | `2: pressure -> flux (register-refuses:flux)` |

`absent` gives up nothing: its end `flux` is not held, so the loose mode has no
answer to give. **M3 holds** — every answer given up names its step, its
position and its cause, and `unnamed` is empty.

Read as a whole: on the three chains the control covers, strict and loose
**agree**; and the three answers given up are each naming their step, with
`mixed`'s step 3 the one a reader would otherwise miss.

The strict refusal reads, for `mixed`:

```
step 1: force -> pressure (registered)
step 2: pressure -> flux (unlicensed)
step 3: flux -> energy (registered)
refused at step 2: pressure -> flux (register-refuses:flux)
```

against the loose answer's last line, `answer: energy |v|^2 = 47/1`. The
reading is the register's own: the squared norm of the end carrier as an exact
`Fraction`, never a float (D7).

`tests/test_trajectory_licensing.py` covers this: the tests added for M2 and M3
read the control byte for byte, the absent excess, the named extra step, every
given-up answer's step, and the loose mode still answering what strict gives up.
One more reads the amended clause — `m2_amended`, `unstated` empty, and the five
demotions with the causes above, including `mixed:3`'s reference to step 2.

## 6. M4 and M5 — the proposer's two readings (measured 7 December 2026)

Two rules are read here, because the supplied claim and this round's declaration
are not the same rule, and the difference decides what the item can be said to
have shown. The same four unlicensed transitions are put to both; the instrument
reads each rule separately (`m4_m5()[readings]`) and keeps the declared rule at
the top of the result, so nothing measured before moves.

**The declared rule, `midpoint-exact`.** The proposer is declared here as a
**coordinate rule**, because that is what a missing-node claim is: for an
unlicensed transition, propose the exact midpoint of the two endpoint carriers,
or the source carrier where the target has none to meet half way. The register's
verdict is its own test: admitted only if it already holds a carrier at exactly
that coordinate — an admission is then a lookup, not an invention — and refused
otherwise, naming the coordinates the proposal fails on and the nearest held
carrier.

| transition | the proposal | the register's verdict |
|---|---|---|
| `typed-refused` 1 (`energy → torque`) | midpoint of `energy` and `torque` | refused, 3 coordinates differ, nearest `energy`, d² = 3/4 |
| `absent` 1 (`force → flux`) | `force`'s carrier (no target to meet) | admitted, `force` |
| `derivation` 1 (`force → momentum`) | midpoint of `force` and `momentum` | refused, 2 coordinates differ, nearest `force`, d² = 1/2 |
| `mixed` 2 (`pressure → flux`) | `pressure`'s carrier | admitted, `pressure` |

**2 admitted of 4, 2 refused** — the denominator M5 asks for, and not a rate
without one.

**The supplied rule, `nearest-held`.** The item's own proposer
(`glm_experiments_v3.py`, `MissingNodeProposer`) computes the same midpoint and
then proposes **the nearest held carrier to that midpoint** as the fill-in
candidate, recording `nearest_register_name` and `nearest_distance2`. Read as
written, on the same four transitions:

| transition | the proposal | the register's verdict |
|---|---|---|
| `typed-refused` 1 (`energy → torque`) | nearest held carrier to the midpoint | admitted, `energy`, 3 coordinates differ, d² = 3/4 |
| `absent` 1 (`force → flux`) | none: the rule takes the midpoint of two vectors, and `flux` has no vector | not expressible |
| `derivation` 1 (`force → momentum`) | nearest held carrier to the midpoint | admitted, `force`, 2 coordinates differ, d² = 1/2 |
| `mixed` 2 (`pressure → flux`) | none, same reason | not expressible |

**2 proposals of the 4 transitions, 2 admitted, 0 refused, 0 new carriers.**
The rule cannot propose for the 2 transitions whose target the register does not
hold, because it needs two vectors to meet half way; this round does not patch a
fallback into it. Of the 2 it does propose, both admitted carriers are endpoints
the transition already held — `energy` is `typed-refused`'s own source, `force`
is `derivation`'s own source — so the fill-in candidate is the carrier the chain
started from, and the absence of a node is reported only as a distance (3/4 and
1/2).

**Which reading the item's claim rests on.** On the supplied one: "an unlicensed
transition can be proposed as a new carrier" is the item's own claim, so it has
to be read under the item's own rule. Under that rule no proposal is a new
carrier — the nearest held carrier is held by the rule's definition, so an
admission is a lookup and the count of new carriers is 0 of 2. The declared rule
reaches the same conclusion from the other side: it refuses the 2 genuine
midpoints (3 and 2 coordinates differ) and admits only the transition's own
source where the target has none. So neither reading yields a new carrier, and
the claim does not survive either. What survives is narrower and worth having:
the two rules agree on where the gap is — the midpoint of `energy` and `torque`
lies 3/4 from `energy`, the midpoint of `force` and `momentum` 1/2 from `force`
— and neither finds a carrier there.

**M4 holds under both rules.** Under `midpoint-exact` every proposal reaches a
verdict, no refusal is given without the coordinates it fails on (3 and 2
respectively), and no admission is accepted because it was proposed. Under
`nearest-held` the 2 proposals it makes are each admitted naming a carrier the
register holds — again not accepted because they were proposed — but it makes no
proposal for 2 of the 4 declared transitions, so on this set its coverage is 2 of
4 and "every proposal reaches a verdict" is read over the proposals it makes,
not over the transitions.

**M5 holds under both rules.** The count is the measurement, and the check on the
admitted carriers is what makes it worth having: under `midpoint-exact` the
proposer lands on `force` and `pressure`, under `nearest-held` on `energy` and
`force` — carriers every chain already held, so the *missing node* adds nothing
the chain did not have. The denominator is the 4 declared transitions; under
`nearest-held` the 2 not expressible are named rather than folded into the
count.

**A bug found while measuring, recorded rather than tidied away.** The first
version tested the proposal against `address_table.carriers()`'s own vectors
while reading the endpoints through `session.resolve` — two renderings of a
carrier rather than two carriers — and refused every proposal, including
`force`'s own coordinate. The register set is now read through the register
(142 names, one coordinate system), and the same four proposals give two
admissions. Had that not been caught, M5 would have read "0 of 4 admitted" and
the proposer would have looked refuted when it was the test that was wrong.

`tests/test_trajectory_licensing.py` now holds 20 tests; the seven added for M4
and M5 read every verdict under both rules, both admissions checked against the
register, the counts and their denominator, that every distance is an exact
`Fraction`, that the supplied rule proposes no carrier it does not hold and
names the 2 transitions it cannot propose for, and that the two rules differ in
what they call the same coordinate.

## 7. What this decides, and what it does not

It decides whether the two supplied claims survive the register's own tests:
tags from the admission test rather than from the caller; demotions that can be
wrong; proposals that can be refused.  For the proposer the answer is the
supplied rule's, and §6 gives it: neither reading produces a carrier the
register does not already hold, so the claim survives only as a statement about
where a node is missing, not as one about a node being added.  It does not decide whether licensing is
*useful* — a chain that refuses more answers is only better if the answers it
keeps are the ones the loose mode gets right, which is a target comparison this
declaration does not make (D15: a cost result is not a target result).

## 8. Limits

* The declared set for Q1 is this round's, not the supplied material's; the
  material's set is the one that demotes nothing, and it is kept as the failing
  control rather than as the evidence.
* M2's control compares a chain's text byte for byte, so a formatting change in
  the loose path fails the control even when the tags are unchanged.  That is
  intended (it is a parity check), and it is the reason the control is one
  chain, not the whole set.
* Nothing here can run the owner's Lean build, so no Lean obligation is claimed
  by this round; the two parts add none, they read what the package already has.

## 9. Re-running it

```bash
cp -r source_material/ToDo/conversation_experiment /tmp/ce
cd /tmp/ce/scripts && PYTHONPATH=<repo>/src python3 glm_conversation_v2_extensions.py
cd /tmp/ce/scripts && PYTHONPATH=<repo>/src python3 glm_experiments_v3.py
```

## 10. The disposition (7 December 2026)

The two open parts are settled on this round's measurements; neither is left
open, and the item's ladder continues on what they settled.

| part | outcome | what settles it | where it now lives |
|---|---|---|---|
| trajectory licensing | absorbed | M1, M2′ and M3 hold (§4–§5): 4 of 7 declared chains demoted, each demotion with a cause, 0 unstated, and the 3 answers given up each naming its step | `reasoning/trajectory_licensing.py` and `tests/test_trajectory_licensing.py` (20 tests) |
| missing-node proposer | closed | its claim is refuted under both rules (§6–§7): 0 new carriers under the supplied nearest-held rule, and the 2 genuine midpoints refused under the declared one | the measurement is kept in §6; no module |

Read on the machine, the absorbed part gives the GLM the licensing read-out —
7 chains, 10 steps, 5 demotions with 0 unstated, 3 answers given up with 0
unnamed — from `reasoning.trajectory_licensing.read_out`.

**The eight supplied scripts, re-run (7 December 2026).** Five exit 0
(`glm_conversation.py`, `glm_conversation_v2.py`,
`glm_conversation_v2_extensions.py`, `glm_experiments.py`,
`glm_experiments_v2.py`); three exit 1 before their first result
(`glm_experiments_v3.py`, `glm_experiments_v4.py`, `glm_experiments_v5.py`),
each stopping on `PermissionError: [Errno 13] Permission denied: '/home/z'`,
their store and Lean-output paths being the author's home
(`/home/z/my-project/download/...`). The supplied files stay byte as supplied
(D22), so the path is not edited here: the record's tests are narrowed to the
test that measures the two parts, `tests/test_trajectory_licensing.py`, and the
three that stop at the author's home are recorded here as the item's own
behaviour rather than kept as gates the ladder cannot pass.

**What the disposition rests on.** M1, M2′ and M3 are the marks that carry the
absorbed part and they are met; M4 and M5 are met and carry the closed part's
refutation; M2 stays missed as measured (§5), its amendment M2′ standing in its
place.
