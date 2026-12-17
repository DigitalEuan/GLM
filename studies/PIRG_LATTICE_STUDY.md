# The exact-rational decision lattice: a decision that refuses when its cap cannot force it

## Tier 0 — the coarse read

**Question.** What does the supplied `pirg_lattice` package give the GLM that the tree does not already hold?

**Verdict.** It gives a **budgeted decision**. `decide(x, boundary, N)` answers `cert_event` or `cert_not_event` with a Farey bracket as the witness when the bracket forces the answer, and `inconclusive` when a declared denominator cap is too coarse to force it. The tree already holds the Farey witness (`rational_approx.farey_certificate`) and exact comparison, so the new part is the cap and the modular reconstruction from one residue. Its own application test passes 26 of 26 groups in place.

**Deciding figure.** 26 of 26 groups; five battery cases; margins of 2^-60 decided; cap 3 returns `inconclusive` where the exact comparison still decides; the witness determinant is 1; `reconstruct_mod` recovers 1/3 from one residue mod 2^24; all 8 of 8 marks G1–G4 and W1–W4 hold.

**Recomputed by.** `glm_universal.reasoning.rational_approx.farey_certificate`

The tree's own witness check is the recompute; the item's own test is run in
place, §5.

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being true.*

**Code:** `source_material/done/pirg_lattice` (byte as supplied)
**Created 11 December 2026.**

---

## 1. What the item is

The package is the companion machinery of the hiding-in-floats study. Its core
is small and its discipline is the point:

1. **`decide(x, boundary, N)`** — the event is `x < boundary`. A Stern–Brocot
   bracket `[a/b, c/d]` with `cb − ad = 1` localises `x` under a denominator
   height cap `N`. A certificate is issued only when the bracket lies wholly on
   one side of the boundary; a bracket that straddles returns `inconclusive`.
   The bracket is the witness: it forces the answer, and a second party can
   check it without the value.
2. **`terminates(n, d)`** — whether `n/d` has a terminating radix expansion,
   decided in pure integers (`gcd(d_perp, base) = 1`).
3. **`orbit(n, d)`** — the exact remainder sequence, its digits, and the
   pre-period and period on repetition (`1/7 → 142857`, period 6).
4. **`reconstruct_mod(xhat, m, hb)`** — the exact ratio from one residue mod
   `m`, by continued fractions.
5. **`Anchor`** — square Hensel anchors, with `None` for a split prime: not
   defined here, never a false residue.
6. **`visible_points(N)`** — the exact coprime count, checked against
   `2·Σφ(d) − 1`.

Its application test replays the soundness contracts and the saved E5b
cap-step law. It is `Fraction` and `int` from top to bottom.

## 2. The bar, declared before any measurement

Four marks, written in `WHITEBOARD.md` before the battery ran.

| mark | what it claims |
|---|---|
| **G1** | The item's own application test passes in place: 26 of 26 groups. |
| **G2** | Its `decide` agrees with the exact comparison on a battery down to margins of 2^-60, and its witness satisfies `bc − ad = ±1`. |
| **G3** | At a coarse cap it returns `inconclusive` where the exact comparison still decides. |
| **G4** | The Farey witness is the tree's own condition, so the witness is not new; the gain is the cap and the modular reconstruction. |

The study fails as a whole if any mark fails.

## 3. The measurement

The item's own test, run in place:

```
26/26 groups passed in 0.00s
```

The battery, run in place with the item's own code:

| case | cap | answer | witness |
|---|---|---|---|
| `1/3 < 1/2` | 100 | `cert_event` | `[0/1, 1/3]`, determinant 1 |
| `1/3 < 1/3 + 2^-60` | 2^30 | `cert_event` | `[0/1, 1/3]` |
| `1/3 < 1/3 − 2^-60` | 2^30 | `cert_not_event` | `[0/1, 1/3]` |
| `1000001/1000003 < 1/2` | 3 | `cert_not_event` | `[2/3, 1/1]` |
| `9/20 < 2/5` | 3 | `inconclusive` | `[1/3, 1/2]` |

The last row is the capability: at cap 3 the bracket `[1/3, 1/2]` straddles
`2/5`, so the oracle refuses. The tree's own exact comparison decides the same
question at once, because it holds the exact value. The oracle's answer is
sound, and it is *weaker* than the tree's — deliberately, because it answers a
different question: what can be certified from a bounded denominator height
alone.

`reconstruct_mod` recovers `(1, 3)` from one residue mod 2^24; `terminates`
gives `True` for `1/8` and `False` for `1/3`; `orbit(1/7)` gives period 6.

G1, G2, G3 and G4 met; all four marks hold. G4 holds as a *negative* finding: the witness is the
tree's own `farey_certificate` condition (`bc − ad = ±1`, denominators summing
past the bound), and the tree already uses it in `tool_machine` and states it
in Lean as `GLM.NearestFraction.farey_certificate`.

## 4. What it gives the machine

* **Gives:** a decision that refuses when its declared cap cannot force it, and
  exact ratio recovery from a single residue mod `m`.
* **Reaches:** since Phase 315, the capped comparison lane `tool compare capped
  <N> <a>, <b>` and two English routes through `reasoning/pirg_decide.py`;
  the uncapped comparison and its five marks are unchanged (§7).
* **Shows:** 26 of 26 groups, the five-case battery, the witness determinant,
  and the reconstruction.
* **Does not give:** a new decision. The tree's `exact_compare` decides every
  case the oracle decides, and the Farey witness is already in
  `rational_approx`. The new part is the cap and the reconstruction; the
  item's value to the GLM is the *shape* — a budgeted answer with a witness and
  an honest refusal — which the packing method's bracket track and the elf's
  `undecided_within_budget` already carry.

The honest reading is that the item confirms a pattern the tree has arrived at
three times this week: a decision is worth more when it carries its witness and
its budget, and a refusal is a result. It does not add a fourth lane.

## 5. Re-running it

```bash
cd source_material/done
python3 -m pirg_lattice.app_test
```

## 6. The folder `expand/`, taken: the Hensel square anchors

**Declared before the reading (D13), 13 December 2026.**

| mark | what it claims |
|---|---|
| **W1** | The item's own ladder runs here: `1/3` at 97, three squarings, every residue congruent to the value. |
| **W2** | A split modulus returns `None` and never a false residue; over 59 moduli the residue exists for 39 and is refused for 20, exactly when the denominator is not invertible. |
| **W3** | The audit accepts the true residue at every level and refuses a wrong one. |
| **W4** | The level that is certified is the last one that works; the item's own rule names the first that fails. |

**The system.** `expand/anchor.py` is the most developed thing in the folder.
It takes an exact rational into a modulus (`embed`), squares the modulus level
by level (`m -> m^2`), keeps the residue at each level, and audits a claimed
residue against the value. Its own reason is the package's D9 point turned
around: *precision is a budget, modulus is a certificate*. A split modulus
returns `None` -- not defined there, never a false residue -- and that refusal
is the discipline, not a gap.

**Measured here, in the item's own code.**

| level | modulus | residue of `1/3` |
|---|---|---|
| 0 | 97 | 65 |
| 1 | 9,409 | 6,273 |
| 2 | 88,529,281 | 59,019,521 |
| 3 | 7,837,433,594,376,961 | 5,224,955,729,584,641 |

Three lifts reach `97^8`, the item's own figure in `spec/THEOREM_LEDGER.md`
("97 -> 9409 -> 88,529,281 -> 7.84e15 certifies in 3 lifts"). Every residue
satisfies `m | (n - xhat d)`. Over the 59 moduli from 2 to 60 the residue exists
for 39 and is refused for 20, and the refused set is exactly the moduli that
share a factor with the denominator 3. The audit accepts the true residue at
all four levels and refuses a residue one away at all four.

**The defect.** The item's `Anchor.certified_upto` returns
`self.levels[self.hats.index(None)]`: the first level that **fails**, not the
last one that works. With `x = 1/3` and `m0 = 6` it reports "certified up to
6" when nothing is certified. `reasoning/residue_anchor.py` takes the corrected
rule (the last level whose residue exists, `None` when none does) and measures
the difference as W4. The error can only appear at the first rung, because a
modulus coprime to the denominator squares to another coprime modulus, so a
ladder that works once works all the way up.

**Not ported, and why.** `depth.py` holds one helper, `step_digit`, that steps
the radix fibre by one digit; the package never calls it, and its docstring
hands the exact-remainder identity to a caller that does not exist. `extent.py`
holds `visible_points` and its closed form `2 sum phi(d) - 1` (named in §1 and
tested by the item's group 5) and a `dilate` that returns its input unchanged;
a dilation that does nothing is not taken. Neither is a reading this round.

**Marks.** W1, W2, W3 and W4 met. All 8 of 8 marks hold. `reasoning/residue_anchor.py` is the reader;
`tools residue-anchor` is its front door; `tests/test_residue_anchor.py` holds
six tests, and the tool reads 4 of 4 marks.

**What it gives the machine.** A certificate that a rational holds at a
modulus far above anything written out, from one small residue and a squaring
ladder -- and an honest `None` where the modulus splits. It joins the Farey
bracket of §3 as a second witness kind: the bracket bounds the value between
two rationals, the anchor pins it in a residue class. The audit is the part the
tree can use on any claimed residue it is given.

The supplied `pirg_lattice` item is completed through the intake ladder on
17 December 2026 (Phase 322), absorbed into `reasoning/pirg_decide` and
`reasoning/residue_anchor` and filed in
`source_material/done/pirg_lattice`.

## 7. The capped comparison lane (Phase 315)

Declared 17 December 2026 in `EXACT_COMPARE_STUDY.md` §11 before code.
`reasoning/pirg_decide.py` carries the supplied `decide(x, boundary, cap)`
condition as a comparison lane:

* `tool compare capped 100 1/3, 1/2` returns `cert_event` with the Farey
  witness `[0/1, 1/3]` and determinant 1.
* `tool compare capped 3 9/20, 2/5` returns `inconclusive` with `[1/3, 1/2]`,
  because the bracket straddles the boundary; at cap 20 the same pair is
  certified `cert_not_event` with `[4/9, 9/20]`.
* The English routes `is 9/20 below 2/5 at cap 3` and `compare 1/3 and 1/2 at
  cap 100` reach the lane.

All six marks C1-C6 in `EXACT_COMPARE_STUDY.md` §11 hold, including a
6,400-decision soundness grid with 0 wrong certificates and 0 bad witnesses.
The supplied source brackets non-negative values only; the port refuses a
negative value by name rather than give a wrong answer. Ordinary `tool
compare` still holds its five D marks. No new report subject was added, and
no held check ran.

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `core/` | 4 Python files | named; `decide.py` and the bracket of `pirg_core.py` taken in §7 |
| `expand/` | 4 Python files: `anchor.py` (the Hensel anchors), `depth.py` (one helper with no caller), `extent.py` (the coprime count and a `dilate` that returns its input) | taken in §6 |
| `results/` | 4 JSON result files | no code |
| `spec/` | 2 markdown specifications | no code |

*Last altered 17 December 2026 (Phase 322: all eight marks G1–G4 and W1–W4 are met in the manifest and the study states its criterion and result; the supplied `pirg_lattice` item is completed through the intake ladder and filed in `source_material/done/pirg_lattice`).*

*Last altered 17 December 2026 (Phase 315: §7 carries the capped comparison lane as `reasoning/pirg_decide.py` and `tool compare capped`; six marks C1-C6 in `EXACT_COMPARE_STUDY.md` §11 hold).*

*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*

*Last altered 13 December 2026 (Phase 258: §6, the folder `expand/` taken by its most developed system, `anchor.py`'s Hensel square anchors, marks W1 to W4 declared before the reading and met; the item's `certified_upto` names the first failing level and the corrected rule is taken).*
