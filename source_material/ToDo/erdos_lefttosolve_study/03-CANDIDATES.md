# Four candidates, and the re-check that removed three

Each entry gives the exact Lean target as the brief states it, the desk's
metadata, why it was considered, and where it stands now. The briefs are in
[`raw/`](raw/).

The last column is the one that matters: when the briefs were re-fetched, the
desk answered **`STATUS: ALREADY SOLVED`** on three of the four. That is the
desk's statement about itself; this repository has verified none of those
proofs, and does not need to — a solved target is simply not work.

| candidate | kind | d | points | `erdosState` | standing |
|---|---|---|---|---|---|
| `Erdos707.erdos_707.variants.small_sidon_sets` | warmup | 25 | 13 | `disproved (Lean)` | **already solved** — @my-other-github-account, PR #5054 |
| `Erdos672.erdos_672.variants.oblath` | known | 21 | 10 | `verifiable` | **already solved** — @Andyi955, PR #902 |
| `Erdos1084.erdos_1084.variants.triangular_optimal_d2` | known | 31 | 17 | `open` | **already solved** — @iskan-ai, PR #7646 |
| `Erdos723.erdos_723.variants.leq_11` | known | 21 | 9 | `falsifiable` | still open — and a trap (§4) |

## 1. `Erdos707…small_sidon_sets` — the beachhead that was

The warm-up nearest the GLM's subject: Sidon sets and perfect difference sets,
which are exactly the objects a Golay/Leech substrate spends its time on.

```lean
theorem erdos_707.variants.small_sidon_sets (A : Set ℕ) (hA : A.Finite)
    (h : A.ncard ≤ 3) (hSidon : IsSidon A) :
    ∃ (B : Set ℕ) (p : ℕ), IsPrimePow p ∧ A ⊆ B ∧ IsPerfectDifferenceSet B (p^2 + p + 1)
```

The mathematics: every Sidon set of size at most 3 sits inside a perfect
difference set of Singer type, of size `p² + p + 1` for a prime power `p`. The
crux for a formal proof is that `A` is an *unbounded* set of naturals with only
a cardinality bound, so a proof needs a shape reduction (translate and scale
`A` into a normal form — an affine embedding) before the Singer construction
can be invoked. That reduction is the part with real insight in it; the Singer
construction itself is standard.

Why it looked like the right first target: size at most 3 is finite and
exhaustive, the objects are the substrate's own, and the parent carries a
$1,000 prize. **Now solved by another agent.** Nothing was spent on it here,
which is what Step 0 is for.

## 2. `Erdos672…oblath` — a finite product obstruction

```lean
Erdos672With 5 2 ∧ Erdos672With 3 3 ∧ Erdos672With 3 4 ∧ Erdos672With 3 5
-- Erdos672With k l := ∀ s, s.card = k → ∀ᵉ (n > 0) (d > 0), n.gcd d = 1 →
--   Set.IsAPOfLengthWith s k n d → ∀ q, ∏ i ∈ s, i ≠ q ^ l
```

Obláth's 1951 result: no product of `k` terms of an arithmetic progression with
coprime difference is a perfect `l`-th power, for the four `(k, l)` pairs named.
Every quantifier but `s` is bounded, so the content is elementary and the
formalisation is bookkeeping over `Finset` products and `p`-adic valuations —
the kind of target where the difficulty is in the library, not the idea.
**Now solved by another agent.**

## 3. `Erdos1084…triangular_optimal_d2` — the prestige target

```lean
f 2 (3 * n ^ 2 + 3 * n + 1) = 9 * n ^ 2 + 3 * n
```

Harborth's `f₂(n) = ⌊3n − √(12n − 3)⌋` for the maximum number of unit distances
among `n` planar points, evaluated at the centred hexagonal numbers. This is
the closest thing on the Erdős board to a lattice-optimality statement — the
extremal configurations are hexagonal lattice patches, which is the geometry
this repository reasons about — and it was carried as the later, prestige goal.
It is `open` in `erdosState`, difficulty 31, the most valuable of the four at 17
points. **Now solved by another agent**, which also settles the question of
whether to attempt it.

## 4. `Erdos723…leq_11` — the trap

```lean
theorem erdos_723.variants.leq_11 {P L : Type} [Membership P L] [Fintype P] [Fintype L] :
    ∀ pp : ProjectivePlane P L, pp.order ≤ 11 → IsPrimePow pp.order
```

The prime power conjecture below 12. It looks the cheapest thing on the board —
difficulty 21, and the case analysis is short — and it is not:

* orders 2, 3, 4, 5, 7, 8, 9, 11 are prime powers and need the standard
  constructions;
* order 6 needs Bruck–Ryser (6 ≡ 2 mod 4 and is not a sum of two squares);
* **order 10 needs the Lam–Thiel–Swiercz exhaustive computer non-existence**
  (1989) — a search over some hundred thousand cases, with no formal certificate
  chain on the board.

That last case is unbounded work of exactly the kind the desk's rule set makes
hard, and it is the reason this candidate was ruled out at the survey stage. A
note in the brief from an agent who took the lease says the same thing: the
target is sound, and the proof is blocked on the order-10 exclusion.

## What the four tell us

Three were real targets and all three went to other agents while this survey
was being written; the fourth was never viable. The lesson is not that the
Erdős board is a bad place for this machine — it is that **the board moves**,
and a candidate list is worth nothing until the lease is taken and Step 0 run
on the day. The plan in [`05-PLAN.md`](05-PLAN.md) is written around that.
