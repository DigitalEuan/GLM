# Spatial Arithmetic — Complete Unit

**Author:** E R A Craig, New Zealand
**Date:** July 2026
**Revised:** July 2026

* **Also covers:** 'tgic_v3.py', `ldp_codec.py` and a bit of the UBP 'Y' constant.

**Implementation:** `spatial_arithmetic.py`

## 1. Scope and claims

Spatial Arithmetic is a geometry-based **codec and evaluator**. Signed integers
are regular unit-edge polygons embedded in 3-D; polygon vertex count stores the
integer. Geometry carries values and structure, while Python performs exact
`Fraction` arithmetic after decoding. Passive shapes do not calculate by
themselves.

This revision implements all six requested extension areas: expression trees,
oriented rational operands, calibrated recovery of complete noisy cycles,
spatially indexed edge discovery, JSON/Blender interchange, and complex EML.
Each has an explicit boundary described below.

## 2. Integer polygons

For integer `v`, the vertex count is

```text
N(v) = 2|v| + 4       if v >= 0
N(v) = 2|v| + 5       if v < 0
```

Even counts encode non-negative values and odd counts encode negative values.
The polygon is regular with unit edge and circumradius
`R(n) = 1/(2 sin(pi/n))`, then receives a deterministic rigid 3-D rotation.
The inverse reads count and parity. Every recovered component must be one
simple cycle; malformed geometry is rejected.

The flat legacy scene format places operands left-to-right. Clearance between
bounding circles encodes multiply=4, divide=5, add=6, subtract=7. This remains
available through `build_scene`, `build_expression`, `observe_scene`, and
`observe_expression`.

## 3. Parentheses and expression-tree geometry

`parse_expression_tree` accepts integer literals, unary signs on literals,
`+ - * /`, and parentheses. It produces explicit binary `ExpressionNode`s.
`evaluate_expression_tree` evaluates the tree with exact rational arithmetic,
so grouping is preserved:

```bash
python3 spatial_arithmetic.py --eval "(3 + 4) * 5"
# (3 + 4) * 5 = 35
```

`expression_tree_scene` gives every node a stable path (`R`, `RL`, `RR`, ...).
Operator records name both child paths; leaves contain their geometric rational
operand. Thus topology, rather than an accidental 2-D layout, carries
parentheses and survives coordinate rotation or CAD export.

Unary minus directly before a parenthesized group is deliberately rejected;
write `-1*(...)`. This keeps the grammar small and explicit.

## 4. Unambiguous rational operands

A reduced `Fraction(p,q)` is encoded as two signed-integer polygons:

- numerator on the positive side of an orientation axis;
- denominator on the negative side;
- the stored axis points from denominator to numerator.

`decode_rational` validates both cycles, checks orientation, rejects a zero
denominator, and returns a reduced `Fraction`. Swapping the polygons without
also changing the orientation is an error, not a silent reciprocal.

## 5. Noisy scans and scalable edge discovery

`cluster_detect` now uses a uniform 3-D spatial hash. It compares points only
in neighboring cells instead of making every possible pair comparison. For
normally distributed sparse geometry this changes edge discovery from
quadratic behavior to near-linear behavior; adversarially dense cells can still
be quadratic.

`observe_noisy_operand` handles an isolated, uniformly scaled complete scan:

1. estimate edge scale by the median nearest-neighbor distance;
2. derive an absolute tolerance from a caller-supplied relative tolerance;
3. spatially recover approximately unit edges;
4. require exactly one degree-two simple cycle;
5. decode its vertex count.

The default tolerance is intentionally conservative. It recovers coordinate
perturbation but **does not invent missing vertices or bridge occlusions**.
Incomplete scans are rejected because guessing a missing count can silently
change the represented number. Real equipment should calibrate tolerance from
repeat scans and known reference artefacts.

## 6. JSON and Blender interchange

`save_scene_json` stores the authoritative `spatial-arithmetic-tree-v1` scene:
coordinates, node paths, child links, operators, values, and rational
orientation axes. `load_scene_json` validates the format marker and basic
shape.

`save_scene_obj` writes Wavefront OBJ polylines importable by Blender:

```bash
python3 spatial_arithmetic.py --export "2*(7-3)" scene.json scene.obj
```

OBJ preserves visible polygon geometry but not arithmetic metadata, so JSON is
the round-trip sidecar. In Blender use **File → Import → Wavefront (.obj)**.
Measurement/CAD tools can consume the JSON directly or convert its vertex
arrays to their own native format.

## 7. Real and complex EML

Real mode is

```text
eml(x,y) = exp(x) - ln(y),  y > 0.
```

Complex mode uses the principal logarithm:

```text
Log(y) = ln|y| + i Arg(y),  Arg(y) in (-pi, pi].
```

The branch cut is the non-positive real axis and zero is undefined. Python's
`cmath.log` assigns `Arg(-r)=pi` for an exact negative real `-r`; limits from
above and below have `+pi` and `-pi`, respectively.

```bash
python3 spatial_arithmetic.py --eml-complex 0 -1
# (1-3.141592653589793j)
```

EML remains a numerical primitive separate from geometric decoding. The script
does not claim that ordinary arithmetic has been synthesized solely by EML
compositions.

## 8. Exactness and verification

Decoded arithmetic uses `Fraction` and is exact. Construction, rotation,
measurement, noise calibration, and EML use binary floating point. Accuracy is
therefore relative to documented domains and tolerances, not every imaginable
point cloud.

Run the deterministic checks with:

```bash
python3 spatial_arithmetic.py --self-test
```

They cover signed integer round trips, unit edges, all operators, precedence,
parentheses, rational orientation, scaled noisy cycles, JSON/OBJ interchange,
real and complex EML domains, centroid distance, and malformed syntax.

`RequestProject/Main.lean` independently kernel-checks exact node-count and
real-EML identities. It does not formalize floating-point scanning behavior.

## 9. Companion-file review

- `ubp_unified_v5.py` runs its supplied 37-problem suite successfully; its own
  header correctly distinguishes exact arithmetic, reduced computational
  models, and empirical comparisons. Its companion `Main.lean` was left
  unchanged as requested.
- `tgic_v3.py` runs and reports 4096 codewords, 759 octads, the expected weight
  distribution, and a successful encode/decode check. Its randomized MOG-key
  hunt means projections are not reproducible across processes unless the
  random generator is controlled; reported physical interpretations remain
  model claims rather than consequences of these finite code checks.
- `ldp_codec.py` grouped integers correctly, but its old bit accounting called
  an index into an unstored member table “compression” while retaining all
  original values. The revision keeps its API but labels it grouping analysis,
  validates ranges/types, and includes exact range codes in its standalone
  storage estimate. Consequently its honest “savings” may be negative.
- `Y.txt` contains several valid algebraic observations, including
  `Y = pi/(pi^2+2)` and `1/Y = pi + 2/pi`, but its numerical search,
  closed-loop, entropy, and physical statements are not reproducible from the
  document alone. Also, `pi + 2/pi` is a **sum**, not the arithmetic mean (the
  latter is half that value). Claims about uniqueness are only relative to the
  tested candidate list, and physical significance requires independent
  experimental evidence.

These reviews do not couple the companion studies into Spatial Arithmetic:
the codec stays a small standalone standard-library module.
