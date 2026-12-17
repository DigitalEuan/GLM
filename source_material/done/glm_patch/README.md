# GLM patch — a way to clarify and direct building

*A drop-in patch for the repository/system. It does one thing: give every future round a
**precise aim** and an **efficient way to steer toward it** — grow the `derive` faculty,
widen language `reach`, never answer `confident-wrong`. Prepared 14 December 2026 from an
external read of the tree.*

---

## The problem it solves

Building in this repository is rigorous but sprawling: many intake items, many studies, a
large to-do. Without a single measurable aim, rounds can tidy up without moving the one
capability that matters. The research found the gap precisely: the machine mostly **recalls**
(table lookup / geometric addressing) and rarely **derives** (works out an answer no
register holds — `faculty.derived_count = 2`). This patch makes that aim explicit, gives it
two headline metrics, and adds one command that measures it — so every round knows what to
move and can prove whether it moved it.

---

## What's in the patch

| file | what it is | goes to |
|---|---|---|
| [`AIM.md`](AIM.md) | the aim stated precisely — the two metrics + guardrails + definition of done (incl. the **buried-stack reframe**) | `GLM/AIM.md` (new) |
| [`BUILD_ORDER.md`](BUILD_ORDER.md) | the leverage-ordered, gated route — **#1 is unify & surface, not build** | `GLM/BUILD_ORDER.md` (new) |
| [`CAPABILITY_MAP.md`](CAPABILITY_MAP.md) | the inventory of the **buried derivation/planning stack** this dig found | `GLM/CAPABILITY_MAP.md` (new) |
| [`D23_DERIVE_DIRECTIVE.md`](D23_DERIVE_DIRECTIVE.md) | the new directive + the one-line wiring into `AGENTS.md` / `ITERATE.md` / `STATUS.md` | fold into `PROJECT_DIRECTIVES.md` etc. |
| [`derive_dashboard.py`](derive_dashboard.py) | the read-only instrument: round ledger **+ live derivation census** + reach | `src/glm_universal/derive_dashboard.py` |

---

## Apply it (5 minutes)

1. **Copy three new documents to the repo root:**
   ```
   AIM.md            →  GLM/AIM.md
   BUILD_ORDER.md    →  GLM/BUILD_ORDER.md
   CAPABILITY_MAP.md →  GLM/CAPABILITY_MAP.md
   ```
2. **Copy the instrument into the package:**
   ```
   derive_dashboard.py  →  GLM/src/glm_universal/derive_dashboard.py
   ```
   Confirm it runs (this is the current standing):
   ```
   cd GLM && PYTHONPATH=src python3 -m glm_universal.derive_dashboard
   ```
   Expected: `DERIVED 2 · addressed 3 · table 1`, `probe correct 2/20`, `probe wrong 1/20`.
3. **Add directive D23** to `PROJECT_DIRECTIVES.md` (text in
   [`D23_DERIVE_DIRECTIVE.md`](D23_DERIVE_DIRECTIVE.md) §a) and its row to the directive
   table so `report directives` reads 23 rules / 0 defects.
4. **Add the three one-line pointers** (§b of the same file) to `AGENTS.md`, `ITERATE.md`
   and `STATUS.md`.
5. **Run the gate** (§d): `report directives` = 23/0, the dashboard prints, the pointers are
   in place. Done — every session now inherits the aim.

*Optional, if you want the dashboard under the tier-0 contract:* give it a "Recomputed by:
`glm_universal.derive_dashboard.report`" block (like `REASONING_CAPABILITY.md`) and register
it with the corpus check. Not required to run.

---

## What it changes about how building is directed

Before: work is picked from a large to-do; a round's value is argued in prose.

After (the D23 loop):
```
read AIM.md → run derive_dashboard → take the highest-leverage open item
  → build under a declared perturbation → measure derive / reach / confident-wrong
  → assign each result derive|address|table → record, update BUILD_ORDER
```
- **One precise aim** instead of many goals: *grow derive, widen reach, never confident-wrong.*
- **One command** (`derive_dashboard`) that says where the machine stands and what to move.
- **One route** (`BUILD_ORDER`) ordered by leverage on the aim — cheap derivations that
  compose existing facts first, large new registers later.
- **Honest scoring:** a round that moves neither derive nor reach is a *cleanup round* and
  says so; negative results are kept.

---

## Verified

This patch was built against a fresh clone of `DigitalEuan/GLM` (main, 7,786 files) and the
dashboard was **run against that tree** — it reproduces the figures above exactly, reading
only existing machinery (`reasoning.blockers.faculty_ledger()`, the cached
`reasoning/_data/blockers.json`, and `evaluation.harness` under `--eval`). It is read-only:
it writes nothing to the tree.

---

## Scope note — refined after a deeper dig

A deeper pass through the tree changed the framing. The machine **already derives** —
`reasoning/derivation_planner.py` passes a 30-task benchmark (6/6 exact, 24/24 controls
refused), and `runtime/stepwise.py` composes multi-step chains that *stitch in* unasked
intermediates (`V=12, R=4 → P=36` via current=3). Yet the round ledger reports
`faculty.derived_count = 2`, because these faculties are fragmented, sit behind fallbacks
and the `tool` query kind, and are not counted as `derive`. See [`CAPABILITY_MAP.md`](CAPABILITY_MAP.md).

So this patch is **not** "build a derivation planner" (much of it exists). It is about
directing the build efficiently toward: **unify & surface** the buried stack behind one
`derive` door + one honest ledger (#1), **widen reach** so ordinary questions arrive (#2),
**prove it** with held-out derive-vs-recall evaluation (#3), then **deepen** (#4). The patch
makes that legible and steerable; `BUILD_ORDER.md` is the work it steers.

**Next step if you want to start building:** BUILD_ORDER **#1 (unify & surface)** — wire the
`derive` facade over `derivation_planner` + `stepwise` + `semantic_plan` + `is_derivable`, and
fold their outputs into the derive ledger. Cheapest, highest-leverage move, and it makes the
metric honest before any new derivation is written.
