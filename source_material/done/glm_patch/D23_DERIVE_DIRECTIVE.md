# D23 — the Derive directive (drop-in patch)

*How to make every future session build toward the aim efficiently. This file is a
**patch**: it contains (a) the new directive to add to `PROJECT_DIRECTIVES.md`, and (b) the
one-line wiring that points `AGENTS.md`, `ITERATE.md` and `STATUS.md` at it. Nothing else
in the tree changes. Companion documents: `AIM.md` (the why) and `BUILD_ORDER.md` (the
what-next).*

**Created 14 December 2026.**

---

## (a) Add this as directive D23 in `PROJECT_DIRECTIVES.md`

Place it after D22 in the directives list, and add its row to the directive table the
`reasoning.directives` report counts (so `report directives` reads **23 rules, 0 defects**).

> **D23 — Build toward the derive faculty.** Every round is directed by one aim: grow
> `derive`, widen `reach`, never `confident-wrong`. The aim, its two headline metrics and
> its guardrails are stated once in [`AIM.md`](AIM.md); every round reads that before it
> starts and reads the derive dashboard before it closes.
>
> 1. **Score the round by what it moved.** Assign every measured result to `derive`,
>    `address` or `table` by its *mechanism* (the D15 ledger), and record whether the round
>    moved `faculty.derived_count`, the language reach, or neither. A round that moves
>    neither is a cleanup round and says so in those words.
> 2. **Order work by leverage.** Take the item that most raises `derive` first; a cheap
>    derivation that composes existing facts outranks a large new register. Price an
>    instrument before building it (`PROBE_ORACLE_STUDY`); when a priced instrument is
>    `table` rather than `derive`, say so rather than claiming the target.
> 3. **Widen reach without untyped guesses.** Coverage counts only when the answer rests on
>    a typed plan the solver licenses. A parser that answers more by guessing is a
>    regression, not an improvement.
> 4. **Keep the guardrails.** `confident-wrong = 0` always; exactness throughout (D7);
>    constants in `constants.py` (D21); new material through the intake (D22); every
>    `derive` re-derived in a fresh interpreter (the column-3 check).
> 5. **Make it visible.** The round's closing record carries the dashboard's figures. The
>    route is [`BUILD_ORDER.md`](BUILD_ORDER.md); the destination is the definition of done
>    in [`AIM.md`](AIM.md).

---

## (b) Wiring — three one-line pointers

These make the aim the first thing any session sees. Add the line to each file where the
note says; nothing else is removed.

**`AGENTS.md`** — in the "if you are a session working here" start block, next to the
`tools brief` line:

> … and read [`AIM.md`](AIM.md) — the aim this repository is built toward, and
> `PYTHONPATH=src python3 -m glm_universal.derive_dashboard` — where the machine stands on
> it (directive D23).

**`ITERATE.md`** — in §0 (how a round is picked up), one line at the top:

> **Direct every round by the aim** (D23): read [`AIM.md`](AIM.md), run the derive
> dashboard, and take the item that most raises `derive` or `reach`. [`BUILD_ORDER.md`](BUILD_ORDER.md)
> is the leverage-ordered route.

**`STATUS.md` §2 (To Do)** — one line above the list:

> Ordered by the aim (D23). The dashboard is `PYTHONPATH=src python3 -m
> glm_universal.derive_dashboard`; the leverage-ordered route is [`BUILD_ORDER.md`](BUILD_ORDER.md).

---

## (c) The one instrument the directive needs

Copy `derive_dashboard.py` (this folder) to `src/glm_universal/derive_dashboard.py`. It is
**read-only** and reuses machinery the package already has:

* the round ledger — `reasoning.blockers.faculty_ledger()` (live),
* the **live derivation census** — `reasoning.derivation_planner.planner_report()` and the
  presence of `runtime.stepwise`, `runtime.semantic_plan`, `engineering.wheels.is_derivable`,
  `reasoning.hypothesis_engine` (this is what the ledger undercounts),
* the probe figures — the cached `reasoning/_data/blockers.json`,
* safe coverage / confident-wrong — `evaluation.harness` under `--eval` (slow).

Verify it runs (this exact output is the current standing):

```
$ PYTHONPATH=src python3 -m glm_universal.derive_dashboard
1. The round ledger (D15 accounting)
  table (recall)               1
  addressed (geometric recall) 3
  DERIVED (works it out)       2   target: rises toward the live census below
  derive share                 2/6 (33%)
2. The live derivation census -- derivation already in the tree
  derivation_planner (tool derive) 6/6 solvable exact, 24/24 controls refused -- PASSES
  stepwise chain planner         present -- composes chains, stitches intermediates (V=12,R=4->P=36)
  typed planner (semantic_plan)  present
  wheel derivability (is_derivable) present
  hypothesis engine (tool conjecture/rule30) present
3. Language reach
  probe correct 2/20 (target >=10)   probe wrong 1/20 (<=1)   probe refused 17/20
```

The point of section 2 beside section 1: the ledger counts `derived = 2` while the stack
already composes answers. **BUILD_ORDER #1 closes that gap** — route the facade's outputs into
the ledger so `faculty.derived_count` reflects reality.

*(If the house style wants the dashboard under the tier-0 contract, give it a "Recomputed
by: `glm_universal.derive_dashboard.report`" block like `REASONING_CAPABILITY.md` has, and
register it with the corpus check. Until then it is an instrument, not a claim — so it
needs no tier registration to run.)*

---

## (d) Gate that closes the patch

The patch is applied and working when:

1. `report directives` reads **23 rules, 0 defects** (D23 counted);
2. `PYTHONPATH=src python3 -m glm_universal.derive_dashboard` prints the standing above;
3. the three one-line pointers are in `AGENTS.md`, `ITERATE.md` and `STATUS.md`;
4. the next round's record carries the dashboard figures and a `derive`/`address`/`table`
   assignment for each measured result.

After that, every session inherits the aim automatically — it reads `AIM.md`, sees where
the machine stands, and takes the highest-leverage item. That is the "direct building more
efficiently" you asked for: one precise aim, one command that measures it, and one route
ordered by leverage toward it.
