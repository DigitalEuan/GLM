# The exact-rational decision lattice: a decision that refuses when its cap cannot force it

## Tier 0 — the coarse read

**Question.** What does the supplied `pirg_lattice` package give the GLM that the tree does not already hold?

**Verdict.** It gives a **budgeted decision**. `decide(x, boundary, N)` answers `cert_event` or `cert_not_event` with a Farey bracket as the witness when the bracket forces the answer, and `inconclusive` when a declared denominator cap is too coarse to force it. The tree already holds the Farey witness (`rational_approx.farey_certificate`) and exact comparison, so the new part is the cap and the modular reconstruction from one residue. Its own application test passes 26 of 26 groups in place.

**Deciding figure.** 26 of 26 groups; five battery cases; margins of 2^-60 decided; cap 3 returns `inconclusive` where the exact comparison still decides; the witness determinant is 1; `reconstruct_mod` recovers 1/3 from one residue mod 2^24.

**Recomputed by.** `glm_universal.reasoning.rational_approx.farey_certificate`

The tree's own witness check is the recompute; the item's own test is run in
place, §5.

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being true.*

**Code:** `source_material/ToDo/hiding_in_floats/pirg_lattice` (byte as supplied)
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

All four marks hold. G4 holds as a *negative* finding: the witness is the
tree's own `farey_certificate` condition (`bc − ad = ±1`, denominators summing
past the bound), and the tree already uses it in `tool_machine` and states it
in Lean as `GLM.NearestFraction.farey_certificate`.

## 4. What it gives the machine

* **Gives:** a decision that refuses when its declared cap cannot force it, and
  exact ratio recovery from a single residue mod `m`.
* **Reaches:** nothing yet. The item is read in place and measured; the tree
  does not import it, and no lane is wired.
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
cd source_material/ToDo/hiding_in_floats
python3 -m pirg_lattice.app_test
```

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `core/` | 4 Python files | named |
| `expand/` | 4 Python files | unread |
| `results/` | 4 JSON result files | no code |
| `spec/` | 2 markdown specifications | no code |

*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*
