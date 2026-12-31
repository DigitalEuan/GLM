# The leechlean representation diagnostic — a held-out next-part ablation

## Tier 0 — the coarse read

**Question.** On a held-out split of the current tree's Lean files, how do plain text, raw 24-integer features, the current Leech codebook, the current 24-bit class words, and a unique 24-bit class assignment compare at next-part prediction, and does a random permutation of the class words fall away?

**Verdict.** Plain text has the most hits: 95,937 of 232,997 held-out transitions (41.2 %). Raw 24-integer features score 79,339 (34.1 %), the current Leech codebook 78,878 (33.9 %), current class words 73,242 (31.4 %), the unique class assignment 73,242 (31.4 %), and the random-class control 76,516 (32.8 %). The current codebook is 461 hits behind the raw features and 17,059 behind plain text. The class collisions are few: the unique repair changes 602 of 39,992 parts (7 in the context set) and no hit count. The random permutation has 3,274 more hits than the current class words. All eight marks B1-B8 are met; no application gain is claimed.

**Deciding figure.** 8/8 marks B1-B8 met; 442 files (74 held-out, 368 train); 1,289,449 training transitions; 232,997 evaluated held-out transitions; 1,024 context parts; plain text 95,937 (41.2 %), raw features 79,339 (34.1 %), current codebook 78,878 (33.9 %), current class 73,242 (31.4 %), unique class 73,242 (31.4 %), random class 76,516 (32.8 %).

**Recomputed by.** `glm_universal.reasoning.leech_ablation.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 21 December 2026 by the diagnostic round of Phase 434 (directives D7 and D13): the pre-registration of the small leechlean representation diagnostic, written before the module of the round exists.*

## 0. What this document is

A **pre-registration** for one small diagnostic on the current tree. The supplied item `leechlean` has been read through the part lexer and codebook (`LEECH_LEAN_PARTS_STUDY.md`), folder `3_leech_bridge/` (`LEECH_BRIDGE_STUDY.md`), folder `leechlean/leechlean/` (`LEECH_ENGINE_STUDY.md`) and folder `demo/` (`LEECH_DEMO_STUDY.md`). Those rounds refuse the supplied float SVD embedding as an exact law and make no application gain claim. This round asks the cheapest question that can guide the next step: does any part of the current address or class representation carry next-part signal beyond plain text, and does removing the 602 class collisions help?

The supplied files under `source_material/ToDo/leechlean/` stay byte-identical. Their stored measurements are not retaken. The diagnostic runs on the current 442-file `src/lean` tree and reads the supplied codebook as data only, through `reasoning.leech_lean.load()`.

## 1. What the diagnostic compares

All six schemes are scored on the **same held-out next-part transitions**. A transition is a pair `(u, v)` of consecutive token parts in one Lean file, where both `u` and `v` are token parts held by the supplied codebook.

1. **`plain_text`** — the exact bigram baseline over part keys. Given the current part `u`, predict the next codebook token part `v` with the highest training transition count from `u`; ties break by part key ascending; if `u` has no training outgoing transitions, predict the most frequent next part in training, ties by part key ascending.
2. **`raw_features`** — each part in the context vocabulary has an exact 24-integer vector: 8 role counts and 16 landmark co-occurrence counts, built from **training files only** (§4.2). Rank neighbours by squared Euclidean distance over the 24 integers.
3. **`current_codebook`** — each part uses its supplied 24-integer Leech address from `data/codebook.json`. Rank neighbours by squared Euclidean distance over the 24 addresses (the Leech integer norm).
4. **`current_class`** — each part uses the 24-bit class word `leech2.class_of(address)`. Rank neighbours by Hamming distance, the popcount of the XOR of the two 24-bit words.
5. **`unique_class`** — an injective 24-bit class assignment over all 39,992 codebook parts, made by repairing the current class-word collisions (§4.3). Rank neighbours by the same Hamming distance.
6. **`random_class`** — the **random-class control**: the exact multiset of `unique_class` words, permuted among the 39,992 codebook parts by the fixed seed (§4.4). The uniqueness and bit balance are kept; the part-word pairing is destroyed. Rank neighbours by the same Hamming distance.

The representation schemes use the same predictor: for a test current part `u`, take the `K = 5` nearest **other** parts `u'` in the declared context vocabulary under the scheme's distance, ties by part key ascending, pool the training transition counts out of those five neighbours, and predict the next part with the largest pooled count, ties by part key ascending. Self is excluded so the schemes are tested for what their geometry generalises, not for identity lookup. `plain_text` is the strong exact baseline over identities.

## 2. The questions

1. What is the exact held-out file split, context vocabulary, and evaluated transition set on the current 442-file tree?
2. Are the raw 24-integer features exact integers built only from training files, with 8 role coordinates and 16 landmark co-occurrence coordinates?
3. Are the current codebook addresses valid and distinct, are the current class words as previously recorded (39,390 occupied classes), and does the unique assignment make all 39,992 words distinct while the random control keeps the exact same word set?
4. What are the exact top-1 hit counts and hit rates of all six schemes on the same test transitions?
5. Does plain text beat the representation schemes, do the raw features and current codebook stay close, does the current class representation differ from a random permutation of its words, and does the unique assignment change the current-class result?
6. Are the supplied files, stored measurements, held checks and Lean obligations left untouched, and does the new module contain no float site?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **B1** | corpus, split and hygiene | 442 `.lean` files are lexed by `reasoning.lean_parts.tokenize`; test files are exactly those whose relative POSIX path meets `int(sha256(rel).hexdigest(), 16) % 5 == 0`; the split is disjoint, covers all 442 files and has exact file counts; the tree digest is unchanged before and after; the supplied codebook digest and `source_material/ToDo/leechlean/` cache status are unchanged; no held check ran |
| **B2** | raw 24-integer features | the context vocabulary has exactly `min(1024, available)` token parts; every vocabulary part has one 24-integer vector; coordinates 0-7 are the 8 role counts and 8-23 the 16 landmark co-occurrence counts; all values are integers; every input file used to build the features is a training file; no test file is read for feature construction; the module has no float site or certain float division |
| **B3** | codebook and class controls | the supplied codebook has 39,992 entries, 39,992 distinct Leech addresses, every address in `leech2.in_leech`, every energy `norm2 // 8`; current class words have 39,390 occupied classes with occupancy `{1:38801, 2:577, 3:11, 4:1}`; the unique assignment has 39,992 distinct 24-bit words and keeps the current word for the first part key (ascending) of every occupied class; the random control has the same word multiset as the unique assignment and differs from it; all context-vocabulary parts have codebook addresses |
| **B4** | exact prediction | all six schemes run on the same evaluated test transitions; every scheme returns one prediction for every evaluated transition; hit counts and totals are integers and hit rates are exact `Fraction`s; ties are broken by part key ascending; the evaluated transitions are exactly the held-codebook token pairs in test files whose first part is in the context vocabulary; the stored move models of the old 442-file snapshot are not read or retaken |
| **B5** | comparison result | the report records all six hit counts, totals and exact fractions, plus exact pairwise differences against `plain_text` and against `current_class` for `unique_class` and `random_class`; the verdict states only what the measured counts show; no application or speed gain is claimed |
| **B6** | controls, refusals and perturbations | the supplied codebook bytes, the Lean tree digest and the supplied item's cache status are unchanged; no held check runs; no Lean verification is claimed; three perturbations are refused: a changed test transition count, a duplicate unique class word, and a random-class assignment that differs only by relabelling but is reported unequal to the unique assignment |
| **B7** | exactness | `exactness.module_float_sites` is `{}` and `exactness.module_certain_float_divisions` is `()` for the new module; it imports no supplied module and no NumPy/SciPy/random module |
| **B8** | GLM surface and tests | `tool leech ablation [topic]` with the declared topics and English routes, `tools leech-ablation [what] --json`, focused tests, the study manifest and the tree records put the measured result on the answering path |

## 4. Exact protocol

### 4.1 Files, split and evaluation set

The corpus is every `.lean` file under `C.LEAN_SOURCE_DIR` (`src/lean`), 442 files at the measurement date. For each file, `rel` is its POSIX path relative to that directory. A file is a **test file** when the first integer value of `sha256(rel.encode("utf-8"))` is divisible by 5 (remainder 0). Every other file is a **training file**. The rule is fixed before the code; the measured counts are recorded in §8.

Transitions are consecutive token pairs `(keys[i], keys[i+1])` from `reasoning.lean_parts.tokenize(text)`, where both keys are token parts in the supplied codebook (`granularity == "token"`). Training transition counts count all such held-codebook token transitions in the training files. The **context vocabulary** `C` is the `min(1024, number of distinct first parts)` token parts with the largest training outgoing transition count, ties by part key ascending.

The evaluated test transitions are all held-codebook token transitions in test files whose first part is in `C`. For `plain_text`, the prediction uses the training counts out of the exact first part. For the five representation schemes, the neighbour pool is `C` with the test part itself excluded; the five nearest other parts are selected by the scheme's distance with tie by part key ascending; the scheme's prediction is the next part with the highest sum of the five parts' training outgoing counts, ties by part key ascending; if the pool has fewer than five parts, all available are used; if the pooled counts are empty, the prediction falls back to the training-wide most frequent next part, ties by part key ascending.

### 4.2 Raw 24-integer features

For each training file, lex the tokens with `reasoning.lean_parts.tokenize`. Roles use the supplied item's lexical mode machine (`role_stream` in `source_material/ToDo/leechlean/leechlean/lean_parts.py`, ported in the new module): 8 channels `import, doc, decl_head, binder, statement, tactic, term, other`. Comments are `doc`; whitespace carries the current mode (`term` if a body is pending); a top-level declaration keyword opens `decl_head`; inside its parentheses the role is `binder`; a top-level `:` switches to `statement`; `:=` opens a pending body, and the next structural token sets `tactic` for `by` or `term` otherwise; other top-level keywords set `other`.

The **16 landmarks** are the 16 most frequent structural token keys (kind not `ws` or `comment`) across the training files, ties by key ascending. For each occurrence of a vocabulary part `p` (only occurrences of parts in `C` are accumulated), add 1 to its role coordinate, and for every structural token position in the ±40 structural-token window around the occurrence add 1 to the coordinate of that structural token's key if it is a landmark:
* if the occurrence is structural and has structural index `k`, the window is structural indices `max(0, k-40)` through `min(n-1, k+40)`, excluding `k` itself;
* if the occurrence is not structural and `k` structural tokens precede it, the window is the previous `max(0, k-40)` through `k-1` structural positions and the next `k` through `min(n-1, k+39)` structural positions.

No test file is read for feature construction. All counts are integers.

### 4.3 Unique 24-bit class assignment

Start with the current 24-bit class words `leech2.class_of(part.address)` for all 39,992 codebook parts. Process the parts in ascending part-key order. If its current word is unused, keep it. Otherwise search the 24-bit words in increasing Hamming distance from the current word (distance 1, then 2, and so on), with ties by smaller integer word, and assign the first unused word; mark it used. Every part then has a distinct 24-bit word; the first part key of each current class keeps the current word. All 24-bit words are valid classes of `Lambda / 2 Lambda`.

### 4.4 Random-class control

Fix `SEED = 20261221`. Order the 39,992 codebook part keys ascending as `parts`. Order a copy of them by `(sha256(f"{SEED}:{key}"), key)` ascending as `sources`. Give `parts[i]` the unique class word of `sources[i]`. This is a permutation of the unique words: the exact word set, uniqueness and bit balance are kept, and the part-word pairing is broken deterministically.

### 4.5 Distances and scoring

* `raw_features`: `sum((a_i - b_i)^2 for i in range(24))` over the 24 integer coordinates.
* `current_codebook`: `leech2.norm2([a_i - b_i for i in range(24)])` over the 24 integer addresses.
* `current_class`, `unique_class`, `random_class`: `bin(a ^ b).count("1")`, the Hamming distance on 24 bits.
* Prediction counts are summed as integers; no weight is a float; tie breaks are lexicographic on part keys.
* Hit = the predicted part key equals the true next part key. Hit rate = `Fraction(hits, total)`; printed percentages, when shown, are exact decimal roundings to one decimal place.

The pre-registered comparison does not set a win bar for any scheme. All six numbers are reported; the result section states which scheme has the most hits on the same transitions and by how many.

## 5. Controls and refusals

* **Split control.** A test path with `sha256 % 5 == 0` is held out; the split is checked disjoint and complete.
* **Feature control.** Feature vectors use only training files; any test file in the feature input list fails B2.
* **Codebook control.** Every address is checked by `leech2.in_leech` and `leech2.norm2 // 8 == energy`, not by a supplied module.
* **Collision control.** The current class occupancy and the unique assignment's distinctness are checked before prediction; every duplicated word fails B3.
* **Random-class control.** The control has the exact same word multiset as the unique assignment, is a different assignment, and is scored by the same Hamming-neighbour predictor.
* **Perturbation controls.** A changed evaluated-transition count, a duplicated unique class word, and a control assignment that equals the unique assignment are each refused.
* **Supplied-material control.** The codebook bytes, the item folder cache status and the Lean file digest are read before and after; no supplied file is written, no supplied module is imported, and no stored measurement is retaken.
* **Refusal control.** The supplied float SVD/PPMI embedding, the old 442-file stored move models, wall-clock timing and any held check are not used; the new module is scanned for float sites and certain float divisions.

## 6. Lean obligations

No Lean file is created or changed this round. The diagnostic is finite integer arithmetic and exact `Fraction` scoring; it claims no Lean verification. The owner-side build for `2_LEECHLEAN_STUDY/` remains open.

## 7. Files

* The supplied item and codebook: `source_material/ToDo/leechlean/data/codebook.json` and the sibling supplied folders (read only).
* The current tree corpus: `src/lean/**/*.lean` (read only).
* The new module: `src/glm_universal/reasoning/leech_ablation.py`.
* The new test file: `src/glm_universal/tests/test_leech_ablation.py`.
* The GLM surface: `src/glm_universal/runtime/toolbox.py` (`tool leech ablation`) and `src/glm_universal/tools.py` (`tools leech-ablation`).
* The study: this file and `studies/LEECH_ABLATION_STUDY.yaml`.
* The records: `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`, `studies/LEECHLEAN_STUDY.md` and `source_material/INTAKE.yaml` as needed.

## 8. The result

**Measured 21 December 2026 (Phase 434); recomputed 31 December 2026 (Phase 543) on the 442-file tree.** **B1, B2, B3, B4, B5, B6, B7 and B8 met.** All eight marks are met 8/8. The supplied item and the Lean tree are unchanged; no held check ran, no stored measurement was retaken and no Lean verification is claimed.

* **Corpus and split (B1).** The current Lean tree has 442 `.lean` files; every one lexes back to its exact text (368 of 368 training files and 74 of 74 test files). The declared SHA-256 path rule gives 368 training files and 74 test files, disjoint and complete. The training files hold 1,289,449 held-codebook token transitions. The supplied codebook bytes, the Lean tree digest and the supplied item's cache status are unchanged before and after; the codebook digest is `e1a3ad26b91a9d43b8e42b6ba0091048cc17c80edd5904183e4aa129bfe833b0`.
* **Raw features (B2).** The context vocabulary is the top 1,024 token parts by training outgoing transition count. Every one has a 24-integer vector: 8 role coordinates and 16 landmark co-occurrence coordinates with window 40. The training files supply 729,473 structural tokens; the top landmarks begin `sym:,` (52,002), `sym:(` (51,133) and `sym:)` (51,133). All vectors are 24 integers, and no test file is read to build them.
* **Codebook and classes (B3).** The codebook has 39,992 parts, 39,992 distinct Leech addresses, every address in `leech2.in_leech`, and every energy equals `norm2 // 8`. The current class words occupy 39,390 classes with occupancy `{1:38801, 2:577, 3:11, 4:1}`. The unique assignment has 39,992 distinct 24-bit words, keeps the first part key of each current class, and changes 602 parts from the current words (7 of them in the 1,024-part context set). To keep every first owner's word, all current class words are reserved before a colliding part takes a word outside the current occupied set; only 7 repaired words touch the context vocabulary, and none changes a prediction. The random control has the same word multiset and differs from the unique assignment.
* **Prediction (B4, B5).** On the same 232,997 held-out transitions the exact top-1 results are:

| scheme | hits | total | exact hit rate | 1dp |
|---|---:|---:|---:|---:|
| `plain_text` | 95,937 | 232,997 | `95937/232997` | 41.2 % |
| `raw_features` | 79,339 | 232,997 | `79339/232997` | 34.1 % |
| `current_codebook` | 78,878 | 232,997 | `78878/232997` | 33.9 % |
| `current_class` | 73,242 | 232,997 | `73242/232997` | 31.4 % |
| `unique_class` | 73,242 | 232,997 | `73242/232997` | 31.4 % |
| `random_class` | 76,516 | 232,997 | `76516/232997` | 32.8 % |

  The exact differences are: raw features minus plain text `-16598`; current codebook minus plain text `-17059`; current class minus plain text `-22695`; unique class minus plain text `-22695`; random class minus plain text `-19421`; unique class minus current class `0`; random class minus unique class `+3274`. Plain text has the most hits. The current codebook has 461 fewer hits than the raw features and 5,636 more than the current class words. The unique repair changes no hits here, though it changes 7 context words. The random-class control has 3,274 more hits than the current class words; therefore this Hamming class geometry does not carry the current class placement, and the random control is not the floor on this task. The only claim made is the measured comparison above.
* **Controls, refusals and exactness (B6, B7).** The three declared perturbations are refused: a changed transition count, a duplicate unique class word, and a random control that equals the unique assignment. The stored old-corpus move models are not read, no stored measurement is retaken, no held check runs and no Lean verification is claimed. The new module has 0 float sites, 0 certain float divisions, no supplied import and no NumPy, SciPy, random, statistics or decimal import. The supplied files are unchanged and no cache exists under the supplied item.
* **Answering path and tests (B8).** `tool leech ablation [topic]` has the topics `diagnostic`, `schemes`, `result` and `refusals`, with four English routes; `tools leech-ablation [what] --json` answers in text and JSON; 8 focused tests in `tests/test_leech_ablation.py` pass. The result answers the user's diagnostic question without claiming an application or speed gain.

**What this says about the next step.** On this held-out next-part task, plain text is the strongest of the six. The current codebook is close to the raw 24-integer features (461 hits behind) and well ahead of the current class words. The class layer is not carrying more predictive signal than a random permutation of its words on this test, and making the class words unique does not change the result because the collisions are few and none of the 7 context repairs changes a prediction. A next attempt should not treat the current class words as a useful semantic space; it should test deliberate class placement on a task that uses the algebra (XOR, pairing, batch comparison), not assume that uniqueness alone helps.

*Last altered 21 December 2026 (Phase 434: §8 result and Tier 0 completed; marks B1-B8 met).*

*Last altered 31 December 2026 (Phase 543: §8 and Tier 0 recomputed on the 442-file tree after the four `dimensions_aristotle` modules were installed; split 368 train / 74 test; all eight marks B1-B8 met).*
