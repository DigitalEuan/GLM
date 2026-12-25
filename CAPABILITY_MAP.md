# Buried capability map — the derivation & planning stack

## Tier 0 — the coarse read

**Question.** Where does the GLM's derivation and planning stack really live, and what does that mean for the aim?

**Verdict.** Derivation is not missing — it is buried: the GLM's reasoning is a stack of capable, tested engines that are fragmented, sit behind fallbacks and the tool query kind, and are not counted as derive.

**Deciding figure.** The 30-task benchmark passes: 6/6 solvable exact, 0 confident-wrong, 24/24 controls refused at their first precondition.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block added so the tier contract holds).*

*What the deeper dig found. The GLM's "reasoning" is not one module — it is a **stack of
capable, tested engines that are fragmented, sit behind fallbacks and the `tool` query
kind, and are not counted as `derive`.** This map is the argument for BUILD_ORDER #1
(unify & surface) over "build a derivation planner" — most of that planner already exists.
Status marked **[verified]** means it was run in this dig; otherwise the named study is the
source. Companion to `AIM.md` and `BUILD_ORDER.md`.*

**Created 14 December 2026. Last altered 14 December 2026** (placed at the
repository root by directive D24; the dashboard it points at is
`glm_universal.reasoning.derive_dashboard`).

---

## The core derivation engines

| capability | file | what it actually does | status | how it's reached today |
|---|---|---|---|---|
| **Typed derivation planner** | `reasoning/derivation_planner.py` (882 ln) | Reads premises, checks 4 ordered preconditions (law → data → unit → unknowns), computes the answer exactly (`Fraction`), or refuses at the first failing precondition and names it | **[verified]** 30-task benchmark passes: **6/6 solvable exact, 0 confident-wrong, 24/24 controls refused at their first precondition** | `tools derivation` (its benchmark door); `tool derive` is the wheel query, not this planner |
| **Stepwise chain planner** | `runtime/stepwise.py` (3041 ln) + `stepwise_two/three/four/five.py` | Executes a *chain* of typed steps; searches backwards from a target through the formula wheels' axioms; **stitches in unasked intermediates**; narratives (`find A, then B` with deferral/retry); follow-ups (`then…`, `why?`); each step has 3 columns + a fresh-interpreter re-check | **[verified]** `V=12, R=4 → P=36` by stitching current=3 — composition, not lookup | router **fallback** only (consulted when the main planner refuses) |
| **One-step typed planner / bridge** | `runtime/semantic_plan.py` (2,290 ln) | Turns a question into typed **plans** (frames → typed slots → grounding → licensing); a plan is licensed only if it solves; two disagreeing plans → refuse as ambiguous | present **[verified import]**; the reach bridge | `GeometricSession.ask` / planner |
| **Formula-wheel derivability** | `engineering/wheels.py` (`is_derivable`, `_solve`) | Is a target in the **span** of a set of axioms — derivability with a certificate (distinct from mere dimensional consistency); solves linear systems over `Fraction` | **[verified]** `is_derivable` callable | `tool derive … in W16`, engineering queries |
| **Hypothesis engine** | `reasoning/hypothesis_engine.py` + `hypothesis_tools.py` (Rule 30 v18) | Induces a rule / conjecture from examples; the Rule 30 study's engine taken into the package | present **[verified import]** | `tool conjecture`, `tool rule30` |
| **Equation checking (solve target)** | `reasoning/operation_escalation.py` | Verifies `dim(a) = dim(b)+dim(c)` over recovered exponent vectors — the named "extend to *solve*, emit the third vector" fix | present; the cheap `derive` extension | verify queries |

## The physics / engineering derivation programs

`runtime/derivation_frames.py`, `derivation_report.py`, `derivation_scripts.py` and
`derivation_three_*`, `derivation_four_*` — genuine derivations,
each with a column-3 re-derivation script (studies `DERIVATION_STUDY`, `DERIVATION_TWO`,
`_THREE`, `_FOUR`):

- derive **equations of motion** for Q1, Q2[, small oscillations] from `L = …`
- derive **transfer functions** from U1, U2 to Y1
- derive **rate-distortion functions** (Hamming; where the Shannon lower bound stops)
- derive **maximum-entropy density** on a support with constraints
- derive **transmission coefficient** for `V(x) = …`
- derive **decimation-in-frequency FFT** for N = …

These are already "work things out" — they belong behind the same `derive` door.

## Supporting / adjacent machinery

| capability | file | note |
|---|---|---|
| Fold machine | `reasoning/fold_machine.py` (`FOLD_MACHINE_STUDY`) | folds declared columns exactly |
| Planner ladder | `reasoning/planner_ladder.py` (`PLANNER_LADDER_STUDY`) | the typed ladder behind `ask_planned` |
| Reverse-call / planner loop | `runtime/planner_loop_report.py`, `evaluation/planner_loop_cases.py` | symbolic solver seed: `solve for x: 3x−1 == x+4` → RELAYED; `x² == 4` → NONLINEAR |
| Carried read / fork | `reasoning/carried_read.py`, `carried_fork.py` | carried values through a chain |
| Batch machine / speech | `reasoning/batch_machine.py`, `batch_speech.py` | batched derivation |
| TCT engine | `runtime/tct_engine.py`, `python_tct.py` | the TCT core |
| Toolbox faculties | `runtime/toolbox.py` | `tool derive`, `tool conjecture`, `tool rule30`, `tool arc` (plan search), `tool induce`, `tool compile`, `tool frame`, `tool kappa`, `tool majority`, `tool evidence` |

## The four query surfaces these hide behind

1. `tool …` — one of 32 query kinds; powerful but not how people naturally ask.
2. The **router fallback** — `stepwise` only runs when the primary planner refuses.
3. The **formal grammar** — `field atomic_weight_u of carbon` answers where *"what is the
   atomic weight of carbon?"* is refused (the `semantic_plan` bridge exists to fix exactly
   this, but its coverage is the 2/20 probe).
4. **Study instruments** — `derivation_planner`, `fold_machine`, etc. run as benchmarks, not
   as a user-facing faculty.

---

## What this means for the aim (the reframe)

- **Derivation is not missing — it is buried.** `derivation_planner` alone passes a 30-task
  benchmark; `stepwise` composes multi-step chains. Yet `faculty.derived_count = 2`.
- **The gap is coherence, not capability:** one `derive` front door that routes to all of
  this, one live ledger that counts it, and reach so ordinary questions arrive.
- **BUILD_ORDER #1 (unify & surface)** is therefore the highest-leverage, cheapest move: it
  is wiring and measurement over existing engines, and it makes the metric honest before any
  new derivation is written. #2 (reach) then feeds it; #4 (deepen) grows it.

The dashboard's **section 2 (live derivation census)** is a read-only snapshot of this map —
run `PYTHONPATH=src python3 -m glm_universal.derive_dashboard` to see it against the tree.
