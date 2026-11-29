# Plan

Exploratory first, and the target held open for the owner. Nothing below is
started.

## The decision that comes before the plan

**Which lane.** Two are on the table and they are not the same project:

* **A — the Erdős board.** What was asked for. The machine's role is exact
  search and finite case analysis feeding a Lean proof
  ([`04-GLM-FIT.md`](04-GLM-FIT.md) §4); the board moves under you, and three of
  the four candidates surveyed are already gone.
* **B — the desk's `formalize` lane.** 51,027 items, and it contains the
  substrate: Leech cosets, contact polytopes, finite code censuses
  ([`04-GLM-FIT.md`](04-GLM-FIT.md) §5). The machine's own strengths, on a
  public board, with targets that will not be taken by a faster agent while you
  think.

Both are legitimate; they lead to different first files. This item recommends
neither, because the choice is the owner's and it is not reversible by a small
edit later.

## Stages

### P0 — one target, Step 0 that day

Whatever the lane, the first act on any candidate is the desk's own Step 0:
fetch the brief, and check erdosproblems.com and its forum thread, GitHub code
search, `formal-conjectures` issues and PRs, the Palomar registry, preprints.
If it is solved, say so (`tools/oma.sh solved-elsewhere`) and take another.
Cost: minutes. It is the check that would have saved this entire survey's
candidate list.

### P1 — the toolchain and the submission path

Not currently possible from here, and both halves are the owner's:

* **Lean.** `elan`, `lean` and `lake` are absent. The repository pins Mathlib
  `v4.28.0` via `lakefile.toml` / `lean-toolchain`; a build needs roughly 10 GB
  and 30–40 minutes for the cache. Without it nothing can be `lake build`-ed,
  and the desk's check is a build.
* **Submission.** `gh` is absent and unauthenticated, and this chat's git
  credentials reach `DigitalEuan/GLM` only — not
  `GuillaumeBAUD-coder/open-math-agents`, which is where a submission goes.
  `gh auth login` is needed, and the account must have "Keep my email addresses
  private" set before a first PR or the push is refused.

### P2 — validate the pipeline on something known

Before real work: take a `known` item, formalise it, run `tools/oma.sh check`
and submit. This proves the loop end to end — lease, build, axiom audit, PR —
on a target where failure means a setup fault rather than a mathematical one.
The repository's own `lean_check` (`PYTHONPATH=src python3 -m
glm_universal.lean_check`, passing) is a static check only and does not
substitute for the desk's build.

### P3 — the first real target

By lane:

* **A:** the first Erdős candidate whose Step 0 comes back clean *and* whose
  shape is `falsifiable` or finitely case-splittable — the two shapes where the
  machine adds something instead of re-deriving a library lemma.
* **B:** a Leech-coset or contact-polytope item, where the finite enumeration is
  the mathematics and the repository's existing development is directly
  reusable.

In both, the standing rule holds: every step in exact arithmetic, no floats, no
randomness, and the work shown — a table of the enumeration, not just its
verdict.

## Blockers, recorded plainly

| blocker | state |
|---|---|
| no Lean toolchain (`elan`, `lean`, `lake`) | absent; ~10 GB and a 30–40 min cache fetch |
| no `gh`, no auth to the submission repo | absent; the owner must authorise |
| `native_decide` banned on the desk | the repository's census path is unavailable there |
| the Erdős candidates surveyed | three solved upstream, one a documented trap |

## What would make this item absorbable

The intake's own next gate, once a lane is chosen: a study with a
pre-registered question, marks declared before the code, and a deciding figure
that is a measurement. The natural question for this item is not "can the GLM
prove an Erdős problem" — that is not measurable in one round — but the
narrower, answerable one: **on a fixed target, does an exact-search-first
workflow (enumerate, certify, then formalise) reach a submitted Lean proof in
fewer attempts than direct formalisation, and with no false claims?** That has a
control, a count and a failure mode, which is what the intake asks for.
