# The sextet atlas — the Golay code's six-way split, on the answering path

## Tier 0 — the coarse read

**Question.** The intake item `dimensions_aristotle` states the sextet structure of the Golay code: 1,771 ways to split the 24 coordinates into six tetrads, the octad profile 15 / 384 / 360, a 23-cycle acting as 77 orbits of 23, and Lemma EIO. The 8 December round re-derived all of it inside a test file. What does it give the machine, and can the machine be asked?

**Verdict.** It gives answers about the code's own six-way structure, computed from the code's octads and nothing else: the census (759 octads, 10,626 tetrads each in five octads, 1,771 classes of six, the profile 15 / 384 / 360 on every class, EIO on 10,626 of 10,626, 77 orbits of 23), and for any four coordinates the class they belong to — its six tetrads, the five octads that carry it, and its profile. That is now `tool sextet`, and it holds all six declared marks in 3,399
milliseconds. The derivation moved out of the test into `reasoning/sextet_atlas`, so the module and the test cannot drift apart.

**Deciding figure.** 1,771 classes, 10,626 tetrads, 759 octads, the profile 15 / 384 / 360 on every class, EIO on 10,626 of 10,626, 77 orbits of 23, and 50 of 50 tetrad queries answered with 4 of 4 wrong-sized subsets refused.

**Recomputed by.** `glm_universal.reasoning.sextet_atlas.atlas_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`sextet_atlas.py`](../src/glm_universal/reasoning/sextet_atlas.py), reached as `tool sextet`
**Supplied item:** `source_material/ToDo/dimensions_aristotle` (byte as supplied)
**Created 10 December 2026.**
**Last altered 12 December 2026** (Phase 221 changed the timing: mark S6 reads
whole milliseconds, not seconds; Phase 222 re-took the reading in §4).

---

## 1. What was already taken, and what was not

The 8 December round re-derived the atlas in `tests/test_sextet_atlas.py`
(14 tests), and `DIMENSIONS_ARISTOTLE_STUDY` records it as mark I3. That is a
measurement, not a faculty: nothing in the package could answer a question
about a sextet, because the derivation lived inside a test.

## 2. The bar, declared before any measurement

Six marks. The study fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **S1** | The atlas is derived from the code alone: 759 octads, 10,626 tetrads each in exactly five octads, 1,771 classes of six tetrads, and every class a partition of the 24 coordinates. |
| **S2** | Every class has the octad profile (15, 384, 360), and the totals over the classes are the profile times 1,771: 26,565 / 680,064 / 637,560. |
| **S3** | Lemma EIO holds on 10,626 of 10,626 tetrads. |
| **S4** | The 23-cycle acts on the classes as 77 orbits of 23, with no fixed class. |
| **S5** | A tetrad query answers with its six tetrads, its five octads and its profile on 50 of 50 sampled tetrads, and four wrong-sized subsets are refused by name. |
| **S6** | The census is quick enough to answer a question: under 10 seconds. |

Declared before the run: no figure of the supplied item is read — the item's
numbers are the claim and the module's are the re-derivation; and the orbit
count is a fact of the cyclic labelling of the same code, because a 23-cycle
does not preserve this labelling's octads.

## 3. What the machine answers

```
sextet atlas: 759 octads; 10626 tetrads, each in 5 octads; 1771 classes of 6
tetrads; the octad profile 15 / 384 / 360 on every class, totalling (4,4) 26565,
(3,1,1,1,1,1) 680064, (2,2,2,2) 637560; every octad is a pair union in 35
classes; Lemma EIO holds on 10626 of 10626 tetrads; and the 23-cycle acts as
77 orbits of 23.
```

One tetrad, `{1,2,3,4}`, as the tool answers it:

```
the six tetrads are {0,17,21,23}; {1,2,3,4}; {5,7,15,18}; {6,11,16,19};
{8,9,13,20}; {10,12,14,22}; the five octads that carry it are
{0,1,2,3,4,17,21,23}; {1,2,3,4,5,7,15,18}; {1,2,3,4,6,11,16,19};
{1,2,3,4,8,9,13,20}; {1,2,3,4,10,12,14,22}; its octad profile is (15, 384, 360).
```

That is the whole structure in one answer: the tetrad's five octads are the
five ways the code carries it, their complements are the other five tetrads of
its class, and the class is one of the 1,771.  The derivation moved out of the
test into the module, so the two cannot drift apart, and the test now asserts
against the module's own figures.

## 4. The measurement

`atlas_report()` takes 3,399 milliseconds (3.4 seconds) on this machine, timed
in whole milliseconds:

| mark | declared | measured |
|---|---|---|
| **S1** | 759 / 10,626 / 1,771, every class a partition | 759 / 10,626 / 1,771, 1,771 partitions |
| **S2** | profile (15, 384, 360) everywhere | one profile on all 1,771; totals 26,565 / 680,064 / 637,560 |
| **S3** | EIO on 10,626 of 10,626 | 10,626 of 10,626 |
| **S4** | 77 orbits of 23, none fixed | 77 orbits, every length 23 |
| **S5** | 50 answered, 4 refused | 50 of 50 answered, 4 of 4 refused |
| **S6** | under 10 seconds | 3,399 milliseconds |

All six hold; `holds` is true.

## 5. Against the GLM

* `tool sextet` answers through `runtime.toolbox`, and `GLM.py -q "what is the
  sextet atlas"` reaches it through the sentence router.
* `tool sextet 1,2,3,4` answers one class; `tool sextet orbits` answers the 77
  orbits of 23.
* A three-subset, a five-subset, a repeated coordinate and an out-of-range
  coordinate are each refused with the reason.
* 20 tests pass in `tests/test_sextet_atlas.py`: the 14 the 8 December round
  wrote, now asserting against the module, and 6 for the tool.

## 6. What it gives the machine

* **Gives:** the sextet atlas of its own Golay code, computed from the code's
  octads and nothing else — the census, and for any four coordinates the class
  they belong to with its six tetrads, its five octads and its profile.
* **Reaches:** `tool sextet [four coordinates | orbits]` on the answering path,
  through `reasoning/sextet_atlas`.
* **Shows:** the six marks of §4 and the 20 tests.
* **Does not give:** the 2^24 census of the item (9,523,200 uniquely decodable,
  7,254,016 six-way ambiguous), which the 8 December round re-ran
  byte-identically but which is not a question this tool answers; and the Lean
  marks I1 to I6, which stay the item's debt.
* **Open:** Lean, as everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import sextet_atlas as sa; import json; print(json.dumps(sa.atlas_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool sextet 1,2,3,4'))"
PYTHONPATH=src python3 src/GLM.py -q "what is the sextet atlas"
```
