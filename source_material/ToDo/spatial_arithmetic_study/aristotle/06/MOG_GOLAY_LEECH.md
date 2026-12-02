# MOG, Golay correction, and 24-dimensional Leech addresses

## Executive result

The three objects align through **one shared set of 24 coordinate labels**, but
they are not interchangeable:

1. The **MOG** is a structured 4×6 display of the 24 labels, designed to make
   Golay-code combinatorics visible.
2. The **extended binary Golay code** is a set of 4,096 binary words on those
   labels. Its octads (weight-eight words) form a highly regular design.
3. The **Leech lattice** consists of integer-congruence-controlled points in
   24-dimensional Euclidean space. Golay supports determine which coordinate
   residue patterns are allowed.

Therefore a bit can be assigned a stable 24D **coordinate address**, but one bit
alone is not a Leech-lattice point. A valid lattice address is a complete
24-coordinate tuple satisfying global parity, Golay, and sum constraints.

The executable investigation is `mog_leech.py`; its reproducible output is
`mog_leech_results.json`.

## 1. The address convention used here

The user's layers are retained as the rows of an explicit row-major 4×6 lens:

| Row | Bits | Layer | Application meaning |
|---:|---:|---|---|
| 0 | 0–5 | Mirrors | colour fingerprint |
| 1 | 6–11 | Information | position topology |
| 2 | 12–17 | Activation | spatial context |
| 3 | 18–23 | Potential | relational fingerprint |

For bit `i`, write

```text
row = i // 6
column = i % 6
address = (bit=i, row, column, layer, meaning)
```

`address(i)` and `bit_at(row, column)` implement the two directions. This is a
clean, reversible application address. It should be described as a **MOG lens**
unless a specific Curtis/Conway MOG labelling and hexacode convention has been
chosen and its 24-coordinate permutation published. Merely reshaping an
arbitrary 24-bit order into 4×6 does not create all of the MOG's incidence
rules.

## 2. How Golay error correction maps to it

A 24-bit payload is a point of the ambient cube `GF(2)^24`. Only 4,096 of the
`2^24` words are extended Golay codewords. The code has parameters
`[24,12,8]`:

- 24 transmitted coordinates;
- 12 independent information bits;
- minimum Hamming distance 8.

Consequently it uniquely corrects every pattern of up to three flipped bits.
The program checks every weight-0, 1, 2, and 3 error pattern around zero:

```text
1 + 24 + C(24,2) + C(24,3) = 2,325 patterns
```

Linearity makes this the same local test around every codeword. At distance
four uniqueness fails: previous exhaustive work in this project established
that 1,771 syndrome classes are deep holes, each with six equally nearest
codewords. Thus correction must report ambiguity rather than silently choose a
meaning when the received word is four errors from the code.

### Encoding the four semantic layers

The four six-bit rows are **not four independent protected channels**. A
systematic `[I₁₂ | B]` encoder in the current code convention treats bits 0–11
as the 12 message coordinates and computes bits 12–23 as parity coordinates.
Under the user's semantic names, this means Mirrors+Information can be direct
payload, while Activation+Potential are parity-dependent if strict systematic
Golay encoding is used.

There are three honest choices:

1. **Reliable 12-bit record:** store 12 independent bits and let the other 12
   be Golay parity. Attach semantic interpretations after encoding.
2. **Constrained 24-bit semantic state:** permit only layer combinations that
   already form a Golay codeword.
3. **Unconstrained 24-bit payload plus nearest-codeword projection:** preserve
   the original separately, because projection changes bits and is ambiguous
   in distance-four deep-hole classes.

A Golay code cannot provide 12 bits of redundancy while also carrying 24
independent semantic bits in one 24-bit block. For 24 independent bits with
comparable protection, use two 24-bit Golay codewords (48 transmitted bits).

## 3. The octad structure surrounding each address

The 759 weight-eight codewords are the **octads**. Exhaustive enumeration in
`mog_leech.py` gives:

- every one of the 24 coordinates belongs to exactly **253 octads**;
- every unordered coordinate pair belongs to exactly **77 octads**.

These numbers are forced by the Steiner system `S(5,8,24)` and provide a useful
answer to “what system surrounds an individual bit?” A bit is not isolated: it
is one point in a uniform incidence geometry of octad contexts. Your layer
labels add semantics to these coordinates, while the octads supply the
coordinate-spanning relations. The generated JSON also lists every observed
four-layer octad intersection profile `(Mirrors, Information, Activation,
Potential)` for this exact row partition.

## 4. How the Leech lattice enters

Use integer numerators `x = (x₀,…,x₂₃)` and interpret the Euclidean point as

```text
x / sqrt(8).
```

One standard Golay construction used in the investigation accepts exactly the
integer tuples satisfying:

1. all `xᵢ` have the same parity;
2. the binary word whose 1s occur where `xᵢ mod 4` is 2 or 3 is an extended
   Golay codeword;
3. `sum(xᵢ) ≡ 4x₀ (mod 8)`.

This is implemented by `is_leech_numerator`. The first coordinate in the sum
condition is a convention; coordinate symmetries can move the distinguished
role when all accompanying conventions are transformed consistently.

The program independently generates and checks all **196,560 minimal vectors**:

| Integer numerator shape | Count | Construction |
|---|---:|---|
| `(±4, ±4, 0²²)` | 1,104 | choose a coordinate pair and signs |
| `(±2⁸, 0¹⁶)` | 97,152 | choose an octad and an even sign pattern |
| `(∓3, ±1²³)` | 98,304 | choose a Golay sign word and distinguished coordinate |
| **Total** | **196,560** | |

Every generated numerator passes the lattice congruence test, every one has
integer squared norm 32 (actual squared norm 4 after division by `sqrt(8)`),
and all 196,560 are distinct.

This makes the Golay-to-Leech bridge concrete: octads directly support the
97,152 minimal vectors of the second type, and complete Golay words control the
signs of the 98,304 third-type vectors.

## 5. What a “24D address for an individual bit” should mean

Use two levels rather than conflating them.

### Coordinate address

```text
A(i) = (i, row=i//6, column=i%6, semantic layer)
```

This identifies the axis `eᵢ` of 24D space and the matching MOG cell. It is a
coordinate address, not a lattice element. In particular `eᵢ` fails the Leech
membership constraints.

### Lattice-state address

A full state should record:

```text
LeechAddress = {
  numerator: (x0, ..., x23),
  scale: 1/sqrt(8),
  mog_convention: explicit coordinate permutation/version,
  golay_residue_word: c in G24,
  semantic_schema: versioned meanings for rows/cells
}
```

The value attached to bit/cell `i` is `xᵢ`, but validity belongs to the whole
24-tuple. Useful derived relations for cell `i` include:

- whether it is in the support of the residue codeword;
- the 253 octads containing it;
- its octad co-incidence count 77 with every other coordinate;
- its coordinate value, sign, and contribution `xᵢ²/8` to squared norm;
- its row-layer interpretation and column relation under the chosen lens.

This separates three notions cleanly: **where** a coordinate is, **which valid
Golay/Leech state** occupies all coordinates, and **what application meaning**
the observer assigns to the coordinate.

## 6. Recommended data workflow

1. Version the semantic schema and the exact 24-coordinate MOG permutation.
2. Validate 24 independent semantic bits before any correction or projection.
3. If using Golay as a codec, encode only 12 independent bits per codeword.
4. On receipt, store syndrome, correction distance, changed coordinates, and
   ambiguity status; never hide a distance-four tie.
5. Convert a corrected Golay word to Leech points only through an explicit
   construction (for example octad support plus an even sign mask), not by
   calling the binary word itself a lattice vector.
6. Preserve the full integer numerator and global scale. A per-bit coordinate
   is insufficient to reconstruct or validate a lattice state.
7. Treat Mirrors/Information/Activation/Potential as application semantics,
   not intrinsic names imposed by Golay theory or the Leech lattice.

## 7. Running the investigation

```bash
python mog_leech.py --self-test --json mog_leech_results.json
```

The test exhaustively checks the 4,096 codewords, 759 octads, 2,325 guaranteed
error patterns, all octad incidences, and all 196,560 minimal vectors. It uses
integer arithmetic for all membership and norm checks. The JSON records the
coordinate table, layer profiles, correction results, incidence counts, and
Leech-vector totals.

## Scope

The finite coding/lattice calculations above are reproducible mathematical
claims. The four semantic labels are a useful data model chosen by the user;
they are not consequences of Golay theory. Likewise this investigation does
not assign physical meaning to coordinates or infer a physical 24-dimensional
zone from the existence of a 24-dimensional lattice.
