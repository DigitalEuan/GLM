# The Golay MOG in 3D — cubes, hexagrams, the full structure, and what it gives the GLM

## Tier 0 — the coarse read

**Question.** Does reading the Golay MOG as a 3D structure — three `2×2×2` bricks of eight coordinates, their 18 faces and 36 edges, the four I Ching hexagrams of the `4×6` frame, the octads, sextets, trios and hexacode — give the GLM something exact and useful that its flat 24-bit code does not already give it?

**Verdict.** **Yes as an exact read, and no as a decoder gain.** The three validity checks of the 31 December 2026 discussion record accept exactly the 4,096 Golay codewords, and check 1 is redundant: the pair (column parity equals the parity of the top row, column labels form a hexacode word) already accepts exactly the code. The I Ching read is exact: each MOG row is one of 64 hexagrams, each row shows every hexagram exactly 64 times among the codewords, all four rows of a codeword have the same parity, any three rows determine the codeword (4,096 distinct triples) while any two leave two candidates (2,048 distinct pairs). The 3D read is exact: three cubes have 18 faces and 36 edges; the 18 face parities give 24 distinct signatures for the 24 single-bit errors and so locate any one-bit error by its three cube faces. It does **not** improve correction: at weight 2 only 213 of 276 face signatures are distinct (largest class 4) and at weight 3 only 872 of 2,024 (largest class 7), while the 12-bit syndrome is injective at weights 1, 2 and 3 (24, 276 and 2,024 classes of one). The 759 octads split as 3 brick octads, 84 of profile `(4,4,0)` and 672 of profile `(4,2,2)` on the three cubes; only 27 are unions of two cube faces and 15 are unions of two MOG columns. The record's counts of 759 octads, 1,771 sextets, 3,795 trios, 64 hexagrams, 64 hexacode words, 42,504 five-subsets and 35 octad split pairs all verify; two of its wordings do not: a `4×4` square has 16 points, not the 15 of `PG(3,2)`, and "12 cube edges" is the edge count of one cube, not of the three (36).

**Deciding figure.** **4,096 accepted words from the record's validity checks equals the 4,096-word Golay code; 24 of 24 single-bit errors have distinct cube-face signatures, while 63 of 276 weight-2 errors share a signature and the 12-bit syndrome has none.** All counts are exact integers, with no float on the path (D7); marks M1-M5 are met 5 of 5.

**Recomputed by.** `glm_universal.substrate.mog_cube.cube_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 546: the MOG cube 3D study; the claims of the MOG CUBE + I CHING BINARY DISCUSSION RECORD of 31 December 2026 checked against the tree's own `substrate/mog.py` alignment; marks M1-M5 declared and measured in one round).*
*Last altered 31 December 2026 (Phase 547: `tool mog cube` in `runtime/toolbox.py` makes the I Ching and cube-face read reachable from the GLM; the study's marks M1-M5 are unchanged and the focused tests now include the tool route).*

## 0. What this document is

A study of one reading of the tree's own Golay code: the Miracle Octad Generator (MOG) as a 3D structure. The starting material is the discussion record of 31 December 2026, which states an I Ching binary basis (broken line = 0, solid line = 1; six lines to a hexagram; 64 hexagrams), a `4×6` MOG mapping, a folding into `2×2×2` and `4×4×4` cubes, a list of "unmentioned" structures (sextet, trio, Steiner system, hexacode, 35 projective lines, Klein quadric) and three validity checks. Some work towards this already exists in the tree: `src/glm_universal/substrate/mog.py` owns the Golay code, the GF(4) hexacode, the verified `4×6` alignment, the trio, the sextet and the `(brick, x, y, z)` cube addressing; the Lean files `GolayMOG.lean` and `Cube/Surface.lean`, `Cube/Stabiliser.lean`, `Cube/Tax.lean`, `Cube/Three.lean`, `Cube/HexTiles.lean` hold the code, the hexacode and the cube surface.

This round adds no new constant and no new code. The read-only module `src/glm_universal/substrate/mog_cube.py` imports the tree's alignment and derives the cube and hexagram views; `studies/MOG_CUBE_3D_STUDY.yaml` is its manifest. No held check, retake or Lean build ran (Q-002, Q-003). No Lean verification is claimed.

## 1. The record's claims, checked on the tree's alignment

The tree's alignment is `substrate.mog.ALIGNED_BITS`; all counts below are on that alignment and not on the record's flat template. A "word" is a 24-bit mask; the four MOG rows are rows 0 to 3 of `frame(mask)`.

| record claim | result on the tree's alignment |
|---|---|
| 24 bits as `4×6`, 4 rows of 6 | true: a bijection `2^24 ↔ (6-bit)^4`; the module round-trips all 4,096 codewords |
| each row is one I Ching hexagram (6 bits) | true: `hexagram_rows` reads four hexagrams; see §3 |
| 64 hexagrams; 4 hexagrams side by side = 24 bits | true: 64 values per row, 4 rows; see §3 |
| Golay code is length 24, dimension 12, distance 8, 4,096 words | true: 4,096 words, weights `0/8/12/16/24` (1/759/2,576/759/1), minimum distance 8 |
| 759 octads; weight-8 words | true: 759 octads |
| MOG = 3 bricks side by side | true: the trio bricks are three octads partitioning the 24 coordinates; each brick is a `2×2×2` cube of eight vertices under `(brick, x, y, z)` |
| vertices 8, edges 12, faces 6 for one brick | true for one brick: 8 vertices, 12 edges, 6 faces of 4 cells; the three bricks together give 24 vertices, **36 edges**, **18 faces** |
| "24 face-centres" on 6 faces | true as a model: one `2×2×2` cube of eight subcubes has 6 faces × 4 subsquares = 24 exposed face-centres; it is isomorphic to the three-cube read: a coordinate is a face-centre `(axis, x, y, z)`, the three bricks are the three axis classes of 8, and each MOG column is one big face of 4 |
| the 24 MOG cells are the face centres; octads interpenetrate | the count holds; the octads are subsets of the 24 face-centres, classified in §5 |
| right `4×4` of MOG is a `1×4×4` slice of a `4×4×4` cube | true as a count: the 4 right-hand columns hold 16 cells = two bricks; a `4×4×4` cube has 64 cells = `2^6` = the 64 points of `AG(6,2)`, and 63 nonzero points of `PG(5,2)` |
| the `4×4` square = `AG(4,2)`, also `PG(3,2)` | `AG(4,2)` has 16 points, true; `PG(3,2)` has **15 points**, so the "also" misses by one; see §6 |
| 35 partitions = 35 lines of `PG(3,2)` = 35 points of the Klein quadric | the counts 35, 35 and 35 agree (35 unordered splits of an octad into two tetrads; 35 lines of `PG(3,2)`; 35 points of the Klein quadric); the record supplies no map, so this is a count identity, not a derived bijection |
| Steiner system `S(5,8,24)`: any 5 points in a unique octad | true: 42,504 five-subsets, all in exactly one octad; see §6 |
| sextet: partition into 6 tetrads; trio: partition into 3 octads | true: 1,771 sextets, 3,795 trios; the six MOG columns are the sextet of the frame, and the three bricks are one trio |
| hexacode check: columns with `(0,1,0,ω)` must form a hexacode word | true: the six GF(4) column labels of every one of the 4,096 codewords form one of the 64 hexacode words |
| validity check 1: total weight mod 4 = 0 | true for all 4,096 codewords; redundant given checks 2 and 3 |
| validity check 2: column weight parity = top row parity | true when read as: every column parity equals the parity of the top row (the top hexagram); see §3 |
| validity check 3: hexacode condition satisfied | true; the two-check form (2 and 3) accepts exactly the code |

## 2. The full 3D structure

The tree's `mog.py` fixes the coordinate map
`cube_coordinates(i) = (brick, x, y, z)` with `brick ∈ {0,1,2}` and `x, y, z ∈ {0,1}`. The full geometry derived in `mog_cube.py` is:

* **0D.** 24 coordinates, each a vertex of one of the three cubes.
* **1D.** 36 cube edges (12 per cube; two coordinates differing in one of `x`, `y`, `z`). The record's "12 cube edges" is one cube's count.
* **2D.** 18 cube faces (6 per cube, each 4 cells). Six of them — the `x = 0` and `x = 1` faces of each brick — are exactly the six MOG columns, the frame's sextet. Each face is a 4-subset, so it lies in a unique sextet and in 5 octads.
* **3D.** three `2×2×2` cubes (the bricks, one trio); equivalently one `2×2×2` cube of 8 subcubes with 24 exposed face-centres `(axis, x, y, z)`, where the three bricks are the three axis classes and the six columns are the six big faces. The `4×4×4` ambient cube has 64 cells = `2^6` as a set, which is the point count of `AG(6,2)` and one more than the 63 points of `PG(5,2)`; the right `4×4` of the MOG is its `1×4×4` slice, 16 cells = bricks 1 and 2.
* **Algebraic structure.** The Golay code on the 24 coordinates, its 759 octads, 1,771 sextets, 3,795 trios and 64 hexacode words.

No new structure is invented: every set above is a function of the tree's alignment and the code's own masks.

## 3. The I Ching read and the three validity checks (M1, M2)

**Hexagram rows (M1).** Reading bit `c` of row `r` as line `c` of a hexagram (column 0 bottom), a word is four hexagrams:

| figure | count |
|---|---|
| words whose 4 rows round-trip to the same 24-bit mask | 4,096 of 4,096 codewords |
| distinct hexagram values in each row | 64 of 64 |
| codewords per hexagram value in a row | 64 |
| row-parity patterns of a codeword | `(0,0,0,0)` 2,048; `(1,1,1,1)` 2,048 |
| distinct pairs of rows over the code | 2,048 (each pair value has two codewords) |
| distinct triples of rows over the code | 4,096 (every three-row choice) |

So each row shows every hexagram exactly 64 times; every codeword is four hexagrams of equal parity; any three hexagrams determine the fourth and the codeword; any two leave two candidates. **M1 met.**

**The three validity checks (M2).** Check 1 is total weight ≡ 0 mod 4. Check 2 is read as: every column parity equals the parity of the top row. Check 3 is: the six column labels form one of the 64 hexacode words. Each 4-bit column has four preimages for each GF(4) label, so the 64 hexacode words times `4^6` covers all 262,144 words that satisfy check 3; every other word fails check 3 by construction. The exhaustive census over that set:

| quantity | count |
|---|---|
| words satisfying check 3 (hexacode shadow) | 262,144 |
| ... check 1 (weight mod 4 = 0) | 67,584 |
| ... check 2 (column parity = top-row parity) | 4,096 |
| ... checks 1 and 2 | 4,096 |
| accepted by all three checks | 4,096 |
| accepted set equals `GOLAY_SET` | yes |
| accepted by checks 2 and 3 alone | 4,096 |
| accepted per hexacode shadow | 64, for all 64 shadows |
| weights mod 4 of accepted words | `{0}` |

Every codeword passes all three checks. **Check 1 adds nothing to checks 2 and 3 on the hexacode-shadow set**, so the minimal exact pair is: check 2 and check 3. The check is exact and cheap (a 4×6 grid and six GF(4) labels). **M2 met.**

## 4. Cube-face localisation of errors, and its limit (M3)

The 18 face parities are linear forms on the 24 bits; their rank over GF(2) is 12. On the code they take only 8 values, each 512 times: all 18 even, six with all six x-faces (the MOG columns) odd, and six more patterns of weight 8 or 14 on the face pairs. On single-bit errors:

| error weight | distinct face signatures | of | largest class |
|---|---|---|---|
| 1 | **24** | 24 | 1 |
| 2 | 213 | 276 | 4 |
| 3 | 872 | 2,024 | 7 |

The 24 single-bit errors have 24 distinct signatures, and the signature names the flipped coordinate exactly: each single bit flips three faces (one x-face, one y-face and one z-face of its brick), and the `(brick, x, y, z)` read is recovered. So the 3D view locates a one-bit error by its cube faces.

It does not improve correction beyond the syndrome. The tree's 12-bit syndrome is injective on all errors of weight at most 3 (24, 276 and 2,024 distinct classes of one), which is why `golay_decode.py` corrects up to three errors. Face parities collide at weight 2 (63 of 276 errors share a signature; largest class 4) and at weight 3 (largest class 7). **M3 met**, and its limit is recorded: the face read is a localisation/blame reading of one-bit errors, not a decoder.

## 5. Octads on the three cubes (M4)

Each of the 759 octads meets the three bricks in even weights (0, 2, 4 or 8 cells). The profiles:

| bracket on the three bricks | count type | total |
|---|---|---|
| `(8,0,0)` and its two permutations | 3 phases | **3** (the trio bricks themselves) |
| `(4,4,0)` and its three permutations | 28 each | **84** |
| `(4,2,2)` and its three permutations | 224 each | **672** |
| | | **759** |

Unions of cube faces: **27** octads are the union of two cube faces (the 3 bricks, each the union of two opposite faces, plus 24 pairs of disjoint faces), and **15** are unions of two MOG columns (the 3 bricks plus 12 cross-brick column pairs). The count of faces contained in each octad is: 0 faces 708, 1 face 24, 2 faces 24, 6 faces 3. So the cube faces generate only a small part of the octads; most octads (708 of 759) contain no whole cube face. **M4 met.**

## 6. The unmentioned structures and the record's counts (M5)

| structure | count verified |
|---|---|
| Golay codewords | 4,096; weights 0/8/12/16/24 = 1/759/2,576/759/1 |
| octads | 759 |
| sextets (partitions into 6 tetrads) | 1,771; the six MOG columns are one |
| trios (partitions into 3 octads) | 3,795; the three bricks are one |
| hexagrams | 64; 64 hexacode words; every codeword's column labels form a hexacode word |
| `S(5,8,24)` | 42,504 five-subsets of octads, all distinct and equal to `C(24,5) = 42,504`; every 5 points lie in exactly one octad |
| `4×4` right half of the MOG | 16 cells = bricks 1 and 2 |
| `AG(4,2)` points | 16 |
| `PG(3,2)` points | **15** |
| `PG(3,2)` lines | 35 |
| octad split into two tetrads | 35 |
| one cube | 8 vertices, 12 edges, 6 faces |
| three cubes | 24 vertices, 36 edges, 18 faces |

All counts verify against the tree's own `substrate/mog.py`. Two record wordings need correcting as written. First, `PG(3,2)` has 15 points, so a 16-point `4×4` square cannot be `PG(3,2)` without naming a point to remove or a hyperplane at infinity. Second, "12 cube edges" counts one cube; the full three-cube structure has 36 edges (12 per cube). The "35 partitions × 35 lines × 35 points of the Klein quadric" claim is a count identity: the 35 splits of an octad, the 35 lines of `PG(3,2)` and the 35 points of the Klein quadric all have the same count; the record gives no map, so no bijection is claimed here. The record's "4 hexagrams side by side = 24 bits; valid only if one of the 4,096 codewords" is the hexagram read of §3. **M5 met.**

## 7. What this gives the GLM, and what it does not

**What it gives.**

* an **exact membership test from two geometric checks** — column parity equals top-row parity, and the six column labels form a hexacode word — with 4,096 accepted words equal to the code, and the record's weight-mod-4 check shown to be implied;
* an **I Ching hexagram read** of any 24-bit word: four hexagrams, equal row parity on codewords, any three rows determining the codeword, and a read of `64 × 64 = 4,096` codewords as a 2-row information / 2-row parity structure at the level of counts;
* a **cube-face blame** for any single-bit error: 24 distinct face signatures, naming the brick and vertex; and the octad profile on the three cubes (3 / 84 / 672) with the face-union counts (27 / 15);
* a checked inventory of the unmentioned structures — sextet, trio, Steiner system, hexacode, the `4×4×4` and `PG(3,2)` counts — with the two record wording errors named;
* a **GLM query**: `tool mog cube [word]` answers the I Ching and cube-face read directly from this module. No argument gives the marks and key counts; a 24-bit word as decimal, `0x` hex, `0b` binary or four comma-separated hexagram values (each 0–63, rows top to bottom) gives `cube_text` (hexagrams, three validity checks, brick profile, 18 face parities and single-bit face location). English openings route `show the mog cube`, `read the i ching hexagrams of <word>` and `show the cube face parities of <word>` to it.

**What it does not give.**

* **No decoding gain.** The 18 face parities are rank 12 and collide at weights 2 and 3; the 12-bit syndrome is already injective on errors of weight ≤ 3 and the Golay decoder is optimal (tree Lean `GolayOptimal.lean`). The face read is a localisation, not a replacement for decoding.
* **No new measure and no float.** All figures are exact integer counts; no new constant, module-level table or stored measurement is added.
* **No proved `PG(3,2)`/Klein bijection.** The record's count identities are verified; no map is constructed, so no algebraic identification is claimed.
* **No Lean verification.** The Lean files already in the tree hold the code, the hexacode and the cube surface; the new finite claims here (two-check characterisation, three-row determinacy, face-signature injection on single bits) are stated as the study's Lean obligation and are not proved in Lean this round. The static `lean_check` is unchanged.

## 8. Marks

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| M1 | the four-row hexagram read of the 4,096 codewords: row uniformity, equal row parity, pair and triple determinacy, round trip | 64 values × 64 occurrences per row; parity 2,048/2,048; 2,048 pairs and 4,096 triples; 4,096 round trips | **met** |
| M2 | the discussion record's three validity checks over the 262,144 hexacode-shadow words | 4,096 accepted = the 4,096 Golay words; minimal pair of checks 2 and 3 also exact; check 1 implied | **met** |
| M3 | the 18 cube-face parities: rank, codeword image, single-bit and multi-bit localisation against the 12-bit syndrome | 18 faces, 36 edges, rank 12; 8 face patterns of 512; 24/24 single-bit distinct; face collisions at weights 2 and 3; syndrome injective at weights 1-3 | **met** |
| M4 | the 759 octads on the three cubes: profiles, face unions, column unions | 3 brick + 84 split + 672 mixed octads; face histogram 708/24/24/3; 27 two-face unions, 15 two-column unions | **met** |
| M5 | the record's counts and the unmentioned structures: sextets, trios, Steiner S(5,8,24), hexacode, `4×4`/`PG(3,2)`/35, cube edges and faces | 759, 1,771, 3,795, 64, 64, 42,504 five-subsets, 16, 15, 35, 35, 12 vs 36, 6 vs 18 all verified; two record wording mismatches named | **met** |

Marks M1-M5 are met 5 of 5.

## 9. Files and commands

| what | where |
|---|---|
| the study | `studies/MOG_CUBE_3D_STUDY.md` and `studies/MOG_CUBE_3D_STUDY.yaml` |
| the read-only module | `src/glm_universal/substrate/mog_cube.py` |
| the focused tests (18) | `src/glm_universal/tests/test_mog_cube.py` |
| the GLM tool route | `src/glm_universal/runtime/toolbox.py` (`tool mog cube`) |
| the tree's alignment and code | `src/glm_universal/substrate/mog.py` |
| the exactness XOR inventory row | `src/glm_universal/reasoning/combiner.py` |
| the existing Lean coverage | `src/lean/RequestProject/GLM/GolayMOG.lean`, `src/lean/RequestProject/GLM/Cube/Surface.lean` |

```bash
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_mog_cube.py
PYTHONPATH=src python3 -c "from glm_universal.substrate.mog_cube import cube_report; print(cube_report()['marks'])"
PYTHONPATH=src python3 src/GLM.py -q "tool mog cube 0x000001"
PYTHONPATH=src python3 src/GLM.py -q "tool mog cube 1, 0, 0, 0"
PYTHONPATH=src python3 src/GLM.py -q "show the cube face parities of 0x000001"
```

## 10. What this round did not do

* No held check, corpus check, cache census, pinned take or sign-off gate ran (the owner holds them; Q-002).
* No Lean build ran and no Lean verification is claimed (Q-003).
* No supplied material was altered, moved or copied (D22); the discussion record is cited as context, not filed.
* Phase 546 added no GLM tool surface; the module was read-only and was reached by calling `cube_report` or `cube_text`. Phase 547 adds `tool mog cube` in `runtime/toolbox.py`, which calls `cube_report` and `cube_text` directly and keeps the module read-only.
* No new decoding algorithm was claimed or shipped.
