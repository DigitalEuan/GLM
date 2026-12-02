This project was edited by [Aristotle](https://aristotle.harmonic.fun).

To cite Aristotle:
- Tag @Aristotle-Harmonic on GitHub PRs/issues
- Add as co-author to commits:
```
Co-authored-by: Aristotle (Harmonic) <aristotle-harmonic@harmonic.fun>
```

# Golay, MOG, Leech mapping, and TGIC experiments

This project was edited by [Aristotle](https://aristotle.harmonic.fun).

## MOG/Golay/Leech 24-coordinate investigation

[`MOG_GOLAY_LEECH.md`](MOG_GOLAY_LEECH.md) gives the new investigation of the
shared 24-coordinate system, the user's four six-bit semantic layers, Golay
error correction, octad incidence, and Leech-lattice addresses.

`mog_leech.py` implements reversible row-major cell addresses, exhaustive
weight-at-most-three correction checks, octad/layer statistics, a standard
integral Golay congruence test for Leech points, and generation of all 196,560
minimal vectors. Reproduce the checked JSON report with:

```bash
python mog_leech.py --self-test --json mog_leech_results.json
```

The documentation distinguishes a coordinate address from a complete Leech
lattice point and distinguishes the chosen application layer meanings from
intrinsic coding/lattice structure.

## Dimension map

The refined study is documented in [`DIMENSION_MAP.md`](DIMENSION_MAP.md).
Run `python dimension_mapping.py --self-test` to regenerate the exhaustive
prefix-operation, nearest-codeword, coset-descent, fixed-observer, and symmetry
results in `dimension_mapping_results.json`. The study treats physical language
as optional analogy: its validated outputs are finite code, metric, projection,
and Boolean-operation measurements.

## TGIC v3: Golay filter and optional 3-6-9 node simulator

`tgic_v3.py` now keeps two different jobs available without conflating them:

1. **Top-down single-state analysis** — Golay `[24,12,8]` codeword checks,
   syndrome calculation and correction, octad/dodecad access, and the existing
   experimental GF(4) projection.
2. **Bottom-up multi-node simulation** — the useful 3-6-9 RuneCube rules from
   `ubp_tgic_engine.py`, integrated against the working engines in
   `ubp_unified_v5.py`.

The old `ubp_tgic_engine.py` is retained as source material. It cannot evaluate
non-empty states by itself in this checkout because its optional import
`ubp_core_v5_3_merged` is absent; the old fallback leaves names such as
`LEECH_ENGINE` undefined. Use the integrated classes in `tgic_v3.py` instead.

## What “3-6-9” means in this implementation

These numbers name explicit software rules, not independently established laws
of physics:

- **3 axes:** a 24-bit state is divided into 8-bit X, Y, and Z blocks. The axis
  score is maximal when each pair has Hamming distance 4.
- **6 directed faces:** three symmetric Boolean face transforms are counted in
  both directions: XY uses AND, XZ uses XOR, and YZ uses OR. Optionally, a result
  is corrected to a Golay codeword when the decoder certifies that it is within
  its correction radius.
- **9-neighbour limit:** after nine *other* nodes within Hamming distance 8,
  each additional neighbour contributes a pressure penalty. The target no
  longer accidentally counts itself.

The local interaction cost preserves the older nine terms at each of eight bit
positions. All score and energy arithmetic uses `fractions.Fraction`.

## Relational simulation

A node is an immutable `RuneNode(bits, phase)` stored at an integer coordinate:

```python
from tgic_v3 import RuneNode, TGICSimulator, get_all_codewords

words = get_all_codewords()
state = {
    (0, 0, 0): RuneNode(tuple(words[1])),
    (1, 0, 0): RuneNode(tuple(words[2])),
}

simulator = TGICSimulator()
print(simulator.total_energy(state))       # exact Fraction
next_state, metadata = simulator.step(state)
print(metadata)
```

Relational pull now uses both the integer-grid separation and state similarity:

```text
(24 - HammingDistance) / (24 * (1 + squaredSpatialDistance)) * Y/2
```

This is a bounded inverse-distance scoring rule (zero for complementary states),
**not Newtonian gravity**.
A step deterministically proposes one bit flip using a digest of the complete
state and compares the old and candidate **whole-system** energies. The caller's
input dictionary and immutable nodes are not mutated.

## Single-state filtering

```python
from tgic_v3 import analyze_cycle

report = analyze_cycle([0] * 24)
print(report["is_golay_codeword"])
print(report["correction"])
```

The Golay code enumeration and weight counts are exact finite computations. The
GF(4)/MOG permutation search is only a deterministic bounded heuristic; its
“Hodge” and “holomorphic balance” labels are analogies, not a Hodge-theory
proof.

## Validation

Run the deterministic integrated checks and example with:

```bash
python tgic_v3.py
```

Or invoke just the assertions:

```bash
python -c "from tgic_v3 import run_self_tests; print(run_self_tests())"
```

The checks cover the Golay count and weight distribution, encoding round trip,
3-axis score, face transforms, all eight possible local XYZ triples, spatial
and Hamming behaviour of relational pull, the 9-neighbour boundary,
deterministic transitions, empty states, and malformed-vector rejection.

To cite Aristotle:
- Tag `@Aristotle-Harmonic` on GitHub PRs/issues.
- Add `Co-authored-by: Aristotle (Harmonic) <aristotle-harmonic@harmonic.fun>`.
