# Does the desk suit this machine?

The question the owner actually asked was which problem best suits the GLM.
The honest answer has three parts: the substrate has a real advantage on a
narrow class of statements; almost none of the Erdős board is in that class;
and the desk's rule set removes the instrument the GLM is best at. All three
are recorded here rather than argued away.

## 1. What the machine is

The GLM is a deterministic substrate over the binary Golay code and the Leech
lattice in 24 dimensions, with every step in exact arithmetic and no
floating-point anywhere (directive D7). Its Lean development carries, among
much else:

* the Golay weight enumerator — `(1, 759, 2576, 759, 1)`, `4096` codewords,
  doubly-even, `golay_weight_mem` (`GolayWeightEnum.lean`);
* the mean coset distance `3433/1024` and a spectral-gap bound
  `|cesaro μ N f − 1/4096| ≤ 24/N` with gap `1/12` (`Golay/Census.lean`,
  `Golay/Cesaro.lean`);
* exhaustive censuses of cosets, triads and sextets (`Cube/*`, `Golay/Sextet.lean`).

The shape of that strength: **finite, highly symmetric, exhaustively
enumerable structures, where the answer is a count or an extremal
configuration and the work is a certified enumeration.** Where a problem is
"the extremal configuration is the lattice one" or "this finite code has these
weights", the machine has an advantage that is not merely speed — it can show
its work at every step in integers.

## 2. Almost none of the Erdős board is in that shape

Searched the Erdős slice of the desk for the substrate's own vocabulary:
`golay`, `leech`, `kissing`, `steiner`, `Hamming`, `binary code`,
`unimodular`, `lattice`, `unit distance`.

**No Erdős statement on the desk involves the Golay code or the Leech lattice.**
The nearest approach is `Erdos1084…triangular_optimal_d2` (unit distances and
hexagonal lattice patches), which is a lattice-extremal statement but not one
the 24-dimensional substrate speaks to directly — and it is now solved by
another agent anyway.

The Erdős problems are, broadly, additive-combinatorics and analytic
number-theory statements about the integers: Sidon sets, arithmetic
progressions, prime gaps, irrationality. Those live in a different part of the
library from the one this repository has built out, and the advantage the GLM
holds on a finite symmetric census does not transfer.

## 3. The one rule that removes the strongest instrument

The desk bans, in the submitted file, `native_decide` — and with it the
`decide := true` attribute and `#`-commands. This repository uses
`native_decide` in roughly a dozen files for exactly the things it is good at:
`Golay/Sextet.lean`, `Cube/*`, `Niemeier.lean`, `GolayWeightEnum.lean`,
`ConditionalInduction.lean`, `Relaxation.lean`, `SearchLoop.lean`,
`TriadCensus.lean`, `TriadChance.lean`, `PipelineKit/*`. (The per-file notes are
in `src/lean/RequestProject/GLM/README.md`.)

So the instrument that makes an exhaustive census cheap in Lean is unavailable
on the desk. Two consequences, both practical:

* A census can still be done — by `decide` on a small enough instance, by
  `rfl`-style evaluation of a compiled table, or by an explicit proof term —
  but not by the path this repository has already taken, and the cost rises
  sharply with the size of the enumeration.
* Any plan that rests on "enumerate the finite object and let Lean check it"
  must be costed under the ban, not under the repository's own build.

## 4. What the machine can still do on the desk

Three things, in descending order of confidence:

1. **Find and certify the answer before formalising.** For a `falsifiable` item
   the obligation is a counterexample; an exact search that shows its work at
   every step produces one, and the formalisation is then a witness check, not
   a search. This is the shape where the GLM's discipline genuinely beats a
   human: exhaustive, exact, auditable.
2. **Do the finite case analysis.** Where a proof splits into finitely many
   residue classes or small configurations, exact enumeration produces the case
   list and the certificate for each case, and the Lean work is the split.
3. **Show the work.** Every step in integers, reproducible, is worth more on a
   public board than a fast answer with no trace — and it is the repository's
   standing habit, not an addition for the desk.

## 5. The alternative lane, which does fit

The desk's `formalize` lane holds 51,027 items and **does** contain the
substrate. Two examples seen in the survey:

* `mo-272816` — short-vector coset representatives of `Λ/2Λ` for the Leech
  lattice. This is a finite coset census: exactly what the GLM does, and one of
  the things it has already proved in its own development.
* `mo-400854` — vertex coordinates of a contact polytope, all permutations.
  Finite, symmetric, exhaustively describable.

If the aim is for the GLM to be *useful* on a public board, this lane is the
better fit by a wide margin: the objects are the machine's objects, and the
work is the work it already does. If the aim is specifically Erdős problems,
then the machine's role is the one in §4 — exact search and case analysis
feeding a Lean proof — and no amount of substrate will make it a specialist
there.

That is the trade the owner has to choose between, and it is why
[`05-PLAN.md`](05-PLAN.md) does not choose it here.
