# Dimension Map: Golay coordinate lenses and finite operations

## Stance and purpose

This is an exploration of the existing finite rules around the extended binary
Golay code and its 24 coordinates. It does **not** assert that model quantities
are physical mass, energy, gravity, or reality itself. Physical language can be
a useful human analogy when the underlying mathematical definition is stated,
but agreement with an observed phenomenon would be validation of a useful
model—not proof of identity.

The practical workflow here is concept → explicit map → exhaustive or seeded
test → interpretation. Finding a promising geometric fit and then working back
to its assumptions is legitimate exploratory work provided the assumptions,
lens, null model, and negative results remain visible.

The generated map is in `dimension_mapping_results.json`; the reproducible
implementation is `dimension_mapping.py`.

## Vocabulary

The word **dimension** is retained because it is useful to the project, with a
precise meaning here:

- **Dimension / ambient dimension:** number of retained binary coordinates.
- **Rank:** number of independent binary degrees of freedom in the projected
  image.
- **Projection / puncturing:** selecting a stated ordered coordinate subset.
- **Lens:** every choice that affects what is seen—coordinate subset and order,
  3×8 blocks, thresholds, and (for a visual output) a camera matrix.
- **Observer:** the chosen lens, not an additional physical object in the code.

This resolves an important ambiguity: two experiments can both be called “12D”
yet use different coordinate subsets and produce different ranks or closure
rates.

## The tidy map

| Layer | Explicit object | What is exact? | Reason to include it |
|---|---|---|---|
| Source | Extended binary Golay `[24,12,8]` code | all 4096 codewords | fixed finite reference object |
| Dimension lens | `pi_S(x) = (x_i)_(i in S)` | every selected image | separates retained coordinates from rank |
| Linear structure | rank, kernel and fibre size | exact | explains information loss and multiplicity |
| Metric structure | Hamming weight/distance | exact | native discrete geometry of the cube |
| Boolean operations | AND, OR, XOR closure | every ordered image pair | compares candidate operations without making one primary by assumption |
| Coset structure | 4096 syndromes | exhaustive for all `2^24` vectors modulo codeword translation | permits full nearest-codeword and descent analysis |
| Block observer | ordered blocks `[0,8)`, `[8,16)`, `[16,24)` | all codewords and exact ambient null | makes the previously implicit observer lens explicit |
| Symmetry | coordinate permutations preserving both code and lens | exact for every checked permutation | prevents “symmetry breaking” from remaining undefined |
| Rendering | orthographic/perspective camera transform | exact only when its matrix is supplied | separates display geometry from code geometry |

## 1. Dimension projection

For the historical prefix lens `S = {0,...,n-1}`:

| Dimension | Rank | Image size | Fibre | Minimum image weight | AND/OR closure |
|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 16 | 256 | 1 | 1.000000000 |
| 6 | 6 | 64 | 64 | 1 | 1.000000000 |
| 8 | 8 | 256 | 16 | 1 | 1.000000000 |
| 10 | 10 | 1024 | 4 | 1 | 1.000000000 |
| 12 | 12 | 4096 | 1 | 1 | 1.000000000 |
| 14 | 12 | 4096 | 1 | 2 | 0.258056641 |
| 16 | 12 | 4096 | 1 | 2 | 0.075317383 |
| 18 | 12 | 4096 | 1 | 3 | 0.026885986 |
| 20 | 12 | 4096 | 1 | 4 | 0.012603760 |
| 22 | 12 | 4096 | 1 | 6 | 0.007774353 |
| 24 | 12 | 4096 | 1 | 8 | 0.006893158 |

AND and OR have equal closure counts here because the all-ones word belongs to
the code, so bitwise complement maps each image to itself and exchanges AND
with OR. XOR closure is 1 at every dimension because each projected image is a
binary linear space.

### Why the cut-off is visible

Through the selected 12-coordinate prefix, rank equals ambient dimension. The
image is therefore the entire binary cube, where AND and OR are automatically
closed. Above 12 coordinates the image still has 4096 elements and rank 12, but
it is a proper subset of the larger cube. Closure is no longer automatic.

This is a real and useful functional boundary for these operations under this
lens. It is not a failed Hodge predicate and does not need a Hodge-theoretic
explanation to be used in the application.

### Why the observer matters

Coordinate choice is part of the result. The generated JSON records seeded
subset tests at dimensions 8, 10, 12, 14, and 16. Each chosen subset is measured
exactly; the selection of subsets is sampled because, for example, there are
`C(24,12) = 2,704,156` possible 12-coordinate lenses. Prefix values must not be
presented as coordinate-independent dimension laws.

The information balance is now explicit:

- below rank 12, several source codewords share each visible projected word;
- at a full-rank 12-coordinate information set, the map can be bijective;
- above 12, all 4096 codewords can remain distinct, but occupy a shrinking
  fraction `2^(12-n)` of the ambient `n`-cube.

That is a precise version of the proposed “whole picture versus detail” effect.

## 2. Full nearest-codeword examination

Nearest-codeword distance was reduced to all 4096 syndrome classes. Vectors in
the same coset differ by a codeword, so this is exhaustive for all `2^24`
vectors, not a random sample.

| Nearest distance | Number of cosets | Number of vectors |
|---:|---:|---:|
| 0 | 1 | 4,096 |
| 1 | 24 | 98,304 |
| 2 | 276 | 1,130,496 |
| 3 | 2,024 | 8,290,304 |
| 4 | 1,771 | 7,254,016 |

Consequences:

- the covering radius is **4**;
- 2,325 cosets have one nearest codeword;
- each of the 1,771 distance-4 cosets has **six** nearest codewords;
- a decoder restricted to corrections of at most three bits is exact in its
  stated range but leaves the distance-4 ties unresolved.

`ldp_nrci.py` now checks all 4096 codewords when its historical
`wall_distance` field is requested. It no longer labels a 300-word sample as an
exact nearest codeword.

An “attraction” value such as `1/d²` remains available as a user-defined score,
but the exact map distinguishes three choices that were previously conflated:

1. distance to the nearest codeword;
2. choice among all nearest codewords (six-way ties occur);
3. a force or weighting formula imposed after distance is known.

Only the first two come from the code itself.

## 3. Greedy descent resolved

The investigated rule is now fully specified:

1. score a state by syndrome Hamming weight;
2. examine all 24 one-bit flips;
3. choose a flip with strictly lowest resulting score;
4. break ties by lowest coordinate index;
5. stop if no strict decrease exists.

Exhaustion of all syndrome classes gives:

| Steps | Cosets |
|---:|---:|
| 0 | 1 |
| 1 | 24 |
| 2 | 210 |
| 3 | 1,012 |
| 4 | 1,771 |
| 5 | 1,012 |
| 6 | 66 |

All 4096 cosets reach zero syndrome; there are no nonzero local traps for this
rule. The maximum is **6** steps and the exact mean is `4005/1024 =
3.9111328125` steps. Thus “about four” is accurate as a mean for this particular
score, code representation, tie-break, and move set—but “every vector reaches
in four steps” is false. The result is exhaustive because trajectories depend
only on syndrome.

## 4. What symmetry means

Three levels must be separated:

1. **Ambient symmetry:** every coordinate permutation is a Hamming isometry of
   the full 24-cube.
2. **Code symmetry:** a coordinate permutation is a symmetry only if it maps
   every Golay codeword to a Golay codeword.
3. **Observer-lens symmetry:** a statistic retains only code symmetries that
   also preserve its coordinate selection, coordinate order, block partition,
   threshold, and rendering transform.

The script exhaustively checks the codeword set for named permutations. In this
specific systematic representation, swapping the first and second 12-coordinate
halves preserves the code, while merely swapping coordinates 0 and 1 does not.
These examples clarify the definition; they are not claimed to enumerate the
full automorphism group.

For the fixed 3×8 H/L observer, the exact ambient null is not uniform. An 8-bit
block is H (weight at least 4) with probability `163/256`, and L with
probability `93/256`. Comparing all 4096 codewords with that exact null gives
Pearson chi-square `133.73889244223045`. This shows that the fixed block-lens
distribution differs from the ambient cube distribution. It does not by itself
show spontaneous physical symmetry breaking.

Orthographic and perspective projection are rendering lenses. They do not
change code membership, Hamming distance, or rank. If visual appearance is to
be measured, the camera/projection matrix, clipping, scale, and occlusion rules
must be stored in the experiment so the visual lens is reproducible.

## 5. Continuous and discrete boundary

The validated objects here are discrete:

- linear-code rank and self-duality;
- Hamming weight and distance distributions;
- Boolean-operation closure;
- invariance under explicitly checked coordinate permutations.

These may be called algebraic, combinatorial, or metric invariants. Calling a
bit flip a “continuous deformation” does not create a topological invariant.
A genuine continuous extension would require a separately defined space,
topology, interpolation/embedding, and equivalence notion. A useful next study
could embed each bit vector as a vertex of `[0,1]^24` or as geometry in 3D, but
invariants of that extension must not be silently attributed back to the code.

## 6. Operations without privileging XOR

The map reports AND, OR, and XOR side by side:

- XOR is the code's addition law, so it is mathematically central to its linear
  structure; this is a modelling fact, not a claim that physical reality
  performs a human hardware instruction.
- AND measures support intersection.
- OR measures support union.
- ordinary integer counts, Hamming distance, and coordinate projection do not
  require XOR as their primary interpretive mechanism.

The operation should be selected for the question. “Collision,” “mass defect,”
“conservation,” and “gravity” remain analogies unless their exact formulas are
stated. The code validates those formulas as finite computations, not as laws
of nature.

## 7. Hodge terminology

No Hodge-conjecture claim is made. “Hodge gap” may remain an application label
for a measured function if useful, but the actual exported quantity should be
named beside it—for example `and_closure_rate`, `rank`, or
`minimum_projected_weight`. Whether a function is useful can be tested without
asserting that it proves, disproves, or instantiates the Hodge conjecture.

## Reproduce

```bash
python dimension_projection.py --self-test
python dimension_mapping.py --self-test --json dimension_mapping_results.json
python -m py_compile dimension_projection.py dimension_mapping.py ldp_nrci.py
```

`dimension_mapping_results.json` records every exact count, each sampled
coordinate subset, the sample seed, and the operation convention (all ordered
pairs including equal pairs).

## Recommended next extensions

1. Enumerate all coordinate subsets where computationally practical, or report
   confidence intervals over a formally defined random-subset distribution.
2. Add named lenses from geometric designs (MOG rows/columns, octads, dodecads)
   rather than relying only on prefixes.
3. For visual studies, serialize camera matrices and compare invariants before
   and after orthographic/perspective rendering.
4. Study all six nearest-codeword choices in distance-4 cosets rather than
   forcing an arbitrary single “attractor.”
5. Keep model scores in a registry with neutral names, exact formulas, domains,
   and units (usually dimensionless), then attach optional analogy labels in a
   separate presentation layer.
