# The RGB study — a certified frontier and a byte contract, and what of it the GLM can take

## Tier 0 — the coarse read

**Question.** Does the supplied item `rgb_study` — an exact 256 × 256 × 256 RGB working space with candidate-frontier certificates, byte accounting, a model-use gate and reversible read perspectives — offer the GLM a claim it does not already make, and what exactly can be taken from it?

**Verdict.** Not yet finished, and the first use answers. The space stores the machine's own 4,096 24-bit objects in 12,288 bytes and replays them digest-equal; it certifies a 16-nearest list on 64 queries with no mismatch against brute force; and its distance puts the RGB-nearest neighbours of 3,372 of 4,096 codewords all at the code's own least weight of 8, against 281 of 4,096 for a structureless control of the same size. The item's own numbers still refuse the compression and semantic-distance claims.

**Deciding figure.** The bound reads 464 of 9,654 addresses to certify `address of seven`'s list and 5 of 142 carriers to certify the nearest list, with 0 disagreements to a full scan on 97 sampled words; on the codewords, 3,372 of 4,096 (82.3%) have every RGB-nearest neighbour at Hamming 8 against 281 of 4,096 (6.9%) for the control, and all 16,777,216 addresses round-trip.

**Recomputed by.** `glm_universal.reasoning.rgb_space.rgb_space_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 12 December 2026 by `python3 -m glm_universal.intake scaffold rgb_study` (directive D22), and written the same day from the item's two documents and its scripts. The marks of §3 are fixed before any code of the GLM's round exists.*

*Last altered 17 December 2026 (Phase 329: §22 -- U4 met after the targeted `queryesc` refresh; `report-query-escalation` passes 1/1, so the pinned set holds on all 245 cases).*

*Last altered 17 December 2026 (Phase 324: the square-table submission path follows the absorbed `squares_in_squares` item into `source_material/done/squares_in_squares`).*

*Last altered 17 December 2026 (Phase 323: the supplied elf paths follow the absorbed `hiding_in_floats` item to `source_material/done/hiding_in_floats`).*

*Last altered 15 December 2026 (Phase 292: §20 -- U4 re-taken on the current tree; 244 of 245 CLI cases pass, one pinned case stopped by the held corpus measurement).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, and the answer to
what it offers this machine. No mark of §3 has been taken on the GLM: the
figures quoted here are the item's own, recorded in its `Whiteboard.md` and its
`working/` artifacts, and they are quoted, never re-measured.

The item is [`source_material/ToDo/rgb_study`](../source_material/ToDo/rgb_study)
(kind: code); its record is `rgb_study` in
[`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it
stands at *triaged* until this study is accepted as drafted.

## 1. What the item offers, and what is taken from it

The item is a research programme, not a library. Its object is a 24-bit RGB
space in which a packed colour is an address; its first application is image
address prediction; and its later steps test the same space on real stereo
PCM16 audio and 1,000 real puzzle rows. Twenty-seven scripts sit in
`scripts/`, every result in `working/` carries its SHA-256, and each step
records its negative controls.

### 1.1 Four things it offers

**(a) A certificate on a bounded search.** `tct_phase5_rgb_retrieval_certificate.py`
walks populated bins in Chebyshev shells around a query, keeps a frontier of
256, and returns one of four states: `certified_complete` when the strict
unvisited-shell lower bound is beyond the frontier cutoff, `certified_tie_complete`
when the same bound also excludes equal-distance tie changes, `exact_exhaustive`
when every populated bin was inspected, and `inconclusive` when an
equal-distance unvisited shell remains possible. On 28,726 queries over three
real images it reproduced the exhaustive candidate list exactly, zero
mismatches, and every query reached `certified_tie_complete`.

**(b) An exact byte contract.** From Step 36 on, every storage claim is counted
in bytes with a named rule: 3 bytes per literal address, 1 byte per rank, a
miss bitmap of `ceil(transitions / 8)`, 7 bytes per frequency-table entry and
10 bytes per relation edge, with model bytes charged separately from payload
bytes and never folded into a ratio. On that contract only 10 of 98 strict
rows passed the conservative gate (Step 39), and 11 of 98 under the
bitmap-framed view (Step 40); every accepted row was the structured OtOb
image. No photographic image, audio stream or puzzle row passed.

**(c) A reversible read perspective, as a declared representation.** Step 41
refuses an unreported change of view: a perspective is accepted only when it is
declared, reversible, boundary-preserving and compared with the original. On
real stereo audio the declared temporal-delta view raised relation hits from
826 to 23,062 of 75,000 and global-frequency hits from 911 to 30,105, with the
absolute view kept as the ablation. Step 42 then made the view a persisted
wire format with an exact inverse, and Step 44 shrank its model from 458,870 to
227,687 bytes while the total stayed 229,039 bytes above raw.

**(d) A conservative model-use gate.** A stored model is used only when the
model-inclusive total beats raw storage under both byte views, in a strict
stream-local scope; pooled rows are diagnostics, never evidence. This is the
discipline the GLM's stored takes do not have.

### 1.2 What is taken, and what is left

**Taken — the certificate, on the GLM's own nearest lists.** The GLM's address
search (`reasoning/lean_address.py`) already returns the exact nearest points,
and it prunes with lower bounds that it does not report; nothing per query says
*complete*, *tie-complete*, *exhaustive* or *inconclusive*. A nearest list from
`nearest_address.py`, or the `corpus address of seven` answer, can carry that
state and be checked against `nearest_points_exhaustive`, which the tree
already has. This is the item's clearest transfer: the claim is about the list
the GLM returns, and the oracle to check it is already in the tree.

**Taken — the byte contract, on one stored take.** The tree stores takes with a
digest and no cost. The contract gives a take a payload count and a model count
under a rule declared before the count, compared with the raw size. One take is
enough to show the shape; the item's own result is a warning to expect a miss,
not a saving.

**Taken — the reversible-perspective rule.** A view of a sequence must be
declared, invertible and boundary-preserving, and compared with the view it
replaces. This costs nothing to state and is the rule that turned a losing
audio representation into the item's one strong result.

**Left — the RGB space itself.** The GLM's addresses are Leech points decoded
from 24 counted features, not 24-bit colours. Copying a colour geometry onto
word counts would import a metric with no evidence in this tree. The item's own
negative control is the warning: on real audio, RGB proximity recalled 19 of
256 targets where the native absolute-amplitude distance recalled 95 of 256,
and on puzzles both recalled 0 of 256. A distance that orders addresses is not
a distance that means anything.

**Left — the compression claim.** The item is explicit that its storage work is
accounting, not a wire codec, and that its persisted path is net-negative at
every horizon it tested. The GLM takes the accounting contract, not the claim.

## 2. The questions

* **Q1.** Can the GLM's nearest lists carry a certificate state that agrees
  with its own exhaustive oracle on every query?
* **Q2.** Can a stored take be charged in bytes under a rule declared before
  the count, so that a take that costs more than raw is visible?
* **Q3.** Can a declared, invertible read perspective be measured against the
  view it replaces, with both views exact?
* **Q4.** Does any of this move a pinned answer, a stored digest or a passing
  test?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **R1** | the certificate on the GLM's address read: every list returned for the whole address table carries one of the four states, and each state is checked against `nearest_points_exhaustive` | 0 disagreements over the whole table, and every list labelled; an `inconclusive` is reported where a tie can change a list, or the write-up says none occurs |
| **R2** | the byte contract on one stored take: payload bytes, model bytes and their sum, against a raw baseline | the arithmetic closes exactly (no rounded figure, no hidden bytes), the rule is stated before the count, and the total is compared with raw |
| **R3** | one declared read perspective on a GLM sequence: the inverse rebuilds every element, and the transformed view is measured against the untransformed one | the inverse is exact on every element, the boundary is preserved, and the declared figure (hits or cost) is reported for both views — a loss is recorded as a loss |
| **R4** | no regression | every pinned answer is byte-identical, the stored take's digest is unchanged, and the package's tests pass |

**Why these bars, declared now.** R1 is only worth taking if it is checked
against the tree's own oracle over the whole table, not a sample: a certificate
that is right on a sample is a claim about the sample. R2 asks for exact arithmetic and an honest comparison, not for a saving — the item's own record
says the saving is the exception. R3 allows a loss, because the item's own
audio result is one: exactness is the bar, the figure is the measurement. R4 is
the tree's standing rule.

## 4. Controls

* **The exhaustive oracle** (`reasoning/lean_address.nearest_points_exhaustive`)
  for R1: the certificate is scored against brute force, not against itself.
* **The raw baseline** for R2: the same addresses at 3 bytes each, counted the
  same way, with no model.
* **The untransformed view** for R3: the same sequence, same split, no
  perspective — the ablation the item keeps for its own audio result.
* **A negative control for the metric**: where a nearest list is read as
  meaning, a native baseline must be measured beside it, as the item did on
  audio (19 of 256 against 95 of 256). No lattice distance is called semantic
  without one.

## 5. Lean obligations

No Lean file is named yet. The item's claims are measurements of real data, not
finite statements about a structure; the one finite claim its certificate
makes — that a returned frontier equals the exhaustive frontier or is labelled
`inconclusive` — is checked by the tree's oracle over the whole table (R1),
which is a test and not a proof. Whether R1's lower-bound rule is worth a Lean
statement is a question for the round that implements it; the two Lean stages
stay unowned until then, and this study cannot be closed with Lean owed nothing
while that question is open.

## 6. What this round does not do

* It does not run the item's scripts. They need Pillow, a real image, real
  PCM16 audio and `puzzles.csv`, and the item ships none of these; the image
  path also expects files under an absolute path of the author's machine. The
  figures of §1 are quoted from the item's stored artifacts, not re-taken here.
* It does not prove the item's own claims. It reads them, names the two that
  transfer, and refuses the two that its own record refuses.
* It does not run the item's scripts, and writes no item code. The one module
  of the use round (`reasoning/rgb_space.py`, `tools rgb-space`) was written
  from §9, not copied from the item.
* It does not put the certificate on the answering path: the tool answers when
  asked, and no corpus answer carries a state yet (R1 stays open).
* It does not absorb anything: the item stays in `ToDo/` until its own tests
  run and its help is measured.

## 7. Files

* The item, `source_material/ToDo/rgb_study`: `README.md`, `Whiteboard.md`, 27
  scripts in `scripts/`, and 121 stored artifacts in `working/` (the
  certificate, storage, perspective and persistence results quoted above; the
  step 30 plan; the shell capacity sweeps and pilots). The full list is the
  item's own.
* The intake record: `source_material/INTAKE.yaml`, id `rgb_study`.
* The GLM files the marks name: `src/glm_universal/reasoning/lean_address.py`
  (`nearest_points`, `nearest_points_exhaustive`),
  `src/glm_universal/reasoning/nearest_address.py` (the reading that would
  carry the state), and the stored take chosen for R2.

## 8. The measurement

The first use (§9) is taken on the machine's own 4,096 codewords.
`python3 -m glm_universal.tools rgb-space --write` stores the take in
`reasoning/_data/rgb_space.json`, digest-guarded; the take runs in about a
minute.

| mark | result | met |
|---|---|---|
| **U1** | the identity holds on all 16,777,216 addresses; 4,096 words are 12,288 bytes and replay digest-equal | met |
| **U2** | 64 queries, every frontier equal to the exhaustive one, 0 mismatches; 64 of 64 `certified_tie_complete` | met |
| **U3** | the code: 3,372 of 4,096 RGB-nearest sets entirely at Hamming 8 (56 tie sets, at most 2 members); the control: 281 of 4,096; a disagreement is named (word 81,158, RGB distance 258, weight 12) | met |
| **U4** | not taken: the corpus is not re-asked this round, and 150 supplied files joined it since the pinned answers were last read | not taken |

**Three of the four marks, and the fourth not taken rather than claimed.**

The space replays the 4,096 words digest-equal and certifies the 16-nearest list on the 64 queries; the study is not yet finished, and the item's own numbers still refuse the compression and semantic-distance claims. Its distance beats a structureless control of the same size: 3,372 of 4,096 codewords (82.3%) have every RGB-nearest neighbour at Hamming 8 against 281 of 4,096 (6.9%).

**What the figures say.** The space's distance is not the code's metric — it is
built from byte differences and the code from bit differences — yet on the
machine's own words it lands on the code's least weight eight times in ten,
against seven times in a hundred on a control of the same size with no code
structure. So the RGB order carries part of the code's structure without being
derived from it, and the certificate says exactly when a bounded list is the
complete one. The storage claim is the plain one: three bytes an address, an
exact inverse, and a digest that catches a changed blob.

**What is not shown.** No corpus answer carries a certificate state (R1), no
stored take carries its byte cost (R2), no read perspective is measured (R3),
and the item's own scripts still do not run here. The use above is a tool the
machine can call, not yet a change to what it answers.

## 10. What the machine can do with it now

```bash
PYTHONPATH=src python3 -m glm_universal.tools rgb-space          # the take
PYTHONPATH=src python3 -m glm_universal.tools rgb-space --json   # the record
```

`reasoning/rgb_space.py` holds the exact store (`store`, `replay`), the
certified frontier (`frontier`, checked against `exhaustive_frontier`), the two
geometries (`neighbour_sets`) and the take (`measure`);
`tests/test_rgb_space.py` holds them with 17 tests.

## 11. The certificate on the answer (12 December 2026)

The first mark to reach the answering path. `corpus address of seven` now ends
with a statement about its own list:

> … The nearest list is exact: all 9655 of the book's 9655 addresses were
> measured.

**How it is made.** `word_address.nearest_certified` orders the book's distinct
addresses by the coordinate with the widest spread and walks outward from the
word's own value. The squared difference on that one coordinate is a lower
bound on the squared distance, so the walk can stop as soon as the bound
reaches the k-th word's distance: nothing unvisited can then be nearer. The
state is read from the bound against the cutoff, using the three definitions of
`reasoning/rgb_space.py` — one definition, two spaces (D21).

**What the tree's book says.** `exact_exhaustive`: the positional
distances reach 6,640 at the fence and the coordinates spread over about
fourteen values, so the bound cannot pass the cutoff before every address is
measured. The certificate still pays for itself — the answer now states its
list's completeness and the count of addresses behind it, at no extra scan —
but on this book it cuts nothing. `certified_tie_complete` and
`certified_complete` are reachable and tested on hand-made books
(`tests/test_word_address.py`); they do not occur on the tree's.

**What is still open.** R1 asked for every list over the whole table; one
answer carries the state. The certificate is not yet on `nearest-address`'s
list or on the evaluation's other address readings.

## 12. Every address reading, and a bound that cuts (12 December 2026)

§11's one-coordinate bound could not pass the cutoff on this book, so the
state was always `exact_exhaustive` and the certificate bought nothing. This
round widens the bound and puts the state on every address reading.

**The bound, in one place.** `reasoning/certificate.py` buckets the points by
their coordinates on the eight widest dimensions, in cells four wide. A cell's
lower bound is the squared distance from the query to the cell's box on those
dimensions, summed; every point inside is at least that far. The cells are
visited in increasing bound and the walk stops when the least remaining bound
reaches the k-th distance found: nothing still outside can then be nearer.
The three states are defined there once, and `rgb_space` and
`word_address` both read them (D21).

**On the book it cuts.** `address of seven` now reads *"The nearest list is
certified tie-complete: 464 of 9,654 addresses were measured and no unmeasured
one can be as near as the last word (bound 6648)."* — 4.8% of the book. On a
sample of 97 words (every 200th of 19,373) the certified list equals the full
scan's on every word, 0 disagreements; 56 came out `certified_complete` (an
unmeasured address may tie the last listed distance) and 41
`certified_tie_complete`; 309,096 of 936,438 addresses were measured, 33.0%.

**On the nearest list it cuts further.** `nearest to C moved 8 by 1/2` ranks
142 carriers and now ends with a completeness step: 5 of 142 measured,
`certified_tie_complete`, bound 386 259 554 901 121/1 000 000 against a cutoff
of 364 117 217 710 452 956 041/1 000 000 000 000.

**On the evaluation's address cases.** `corpus-address`,
`nearest-address-moved`, `nearest-address-point`,
`nearest-address-uncertified` and `nearest-address-junction` each pass 1 of 1;
the added sentence and step are inside their declared pins.

**What the states say, and what they do not.** `certified_complete` is weaker
than `certified_tie_complete`: it proves no unmeasured address is nearer, not
that none ties. The cell width of four is what leaves 56 of the 97 words in
that weaker state; a narrower cell would trade a larger heap for more ties
proved, and that is a measurement for the next round, not a claim here.

## 13. The whole book, and what a narrower cell costs (declared 12 December 2026)

§12 sampled 97 words. This round takes all of them and asks whether a narrower
cell proves the ties. The marks are declared before the measurement (D13).

* **T1** — every word of the book, at cell width 4, is given the same list
  `nearest` gives. Pass: 0 disagreements. The control is the full scan, which
  shares no code with the walk.
* **T2** — every word's state is recorded at cell widths 4, 2 and 1, and the
  report names how many `certified_complete` states each width leaves.
  Expected, not guaranteed: a narrower cell proves more ties.
* **T3** — the cost is stated, not guessed: addresses measured and cells
  visited per width, as totals over the book.

The instrument is `reasoning/word_certificate_study.py`, which calls the same
`Bucketed` cut the answers call (`tools word-certificate`). The measurement
runs in four parts over disjoint word slices and is merged before it is
stored.

**Result (12 December 2026, all 19,375 words, book of 9,658 addresses).**

* **T1 met.** At width 4 every word gets the full scan's list: **0
disagreements** over 19,375 words. The control is the scan, which shares no
code with the walk.
* **T2 taken, and the expected direction holds only in part.**

| cell | `certified_tie_complete` | `certified_complete` | addresses measured | cells visited |
|---|---|---|---|---|
| 4 | 8,531 (44.0%) | 10,844 (56.0%) | 62,991,090 of 187,123,750 (33.7%) | 8,843,839 |
| 2 | 10,494 (54.2%) | 8,881 (45.8%) | 60,950,356 (32.6%) | 9,122,199 |
| 1 | 12,008 (62.0%) | 7,367 (38.0%) | 60,109,480 (32.1%) | 8,905,871 |

  Narrowing the cell from 4 to 1 turns **3,477 words** (18% of the book)
  from `certified_complete` into `certified_tie_complete`. It does not turn
  them all: 7,367 words (38%) stay tie-incomplete at width 1. The reason is
  the unit width: at width 1 a cell's bound is the exact distance to the
  nearest *integer* point of that cell, and the k-th distance is usually
  realised by lattice points that hold no word, so the bound lands exactly on
  the cutoff. A finer grid cannot separate the words from the empty lattice.
* **T3 stated, and the surprise is the cost.** A narrower cell does **not**
  cost more here: width 1 measures 60,109,480 addresses against width 4's
  62,991,090, **4.6% fewer**, and visits 0.7% more cells (8,905,871 against
  8,843,839). The tighter box prunes more than the extra cells add. Wall
  clock: four parts over disjoint slices, about 12 minutes each, in parallel;
  one part is the whole book at one width, so a full single-process pass is
  about 48 minutes of CPU.

The stored take is `reasoning/_data/word_certificate.json`, taken under the
source digest of `reasoning/word_certificate_study.py`, `certificate.py`,
`word_address.py` and `model.py`; `tools word-certificate` prints it.

**What this does not say.** The weaker state is not a failure of the
certificate: it is the true statement that an unmeasured word may tie the last
listed distance. The measurement shows that a narrower cell buys
`certified_tie_complete` for a third of the words and costs nothing in
addresses measured; it does not show that any width proves every tie.

## 15. The item's own gate, on real data (12 December 2026)

The intake's open item was that the item's own scripts wait on data it does not
ship. The owner notes that real images and audio can be fetched, and that a
submission CSV sits in
`source_material/done/squares_in_squares/workspace/submission/submission.csv`.
So this round runs the item's promoted path from its own `scripts/`, with the
output written outside the tree.

* **Source.** A real 256 × 256 JPEG
  (`https://picsum.photos/seed/glm/256/256.jpg`, sha256
  `cab312de8b57b604…`), read by Pillow 13.0.0. Nothing was written into `source_material/`: `git
  status` is clean after the run.
* **The gate.** `scripts/tct_phase5_deployment_pipeline.py` exits **0** with
  `all_checks_pass: true`, and every one of its seven checks is true: exact
  round-trip, relation-record equality, rank frontier, record count, production
  variant, precomputed tuple cache, same-image reference count. Relation record
  mismatches: **0**.
* **The figures.** 32,768 test pixels; 19,325 rank records (59.0%) and 13,443
  literal records (41.0%); maximum rank 256; record sha256
  `71755bc836a6fc9f…`, the same hash the same-image reference pass gives. The
  reference pass took 94.8 s and the promoted pass 89.9 s (**1.05×**), at a peak
  RSS of 435,148 KiB. The item's 1.2× on its own dpisha image does not carry to
  this one.
* **The certificate on real data.** 11,172 RGB queries, **11,172 certified**
  and 0 exhaustive, at a maximum shell radius of 13. That is the item's own
  bound doing on one image what §12-§14 do on the address book.
* **What was still open after that run.** The audio and puzzle paths of steps
  41-42 want an uncompressed PCM16 WAV and a puzzle table with `starting_values`
  and `targets`. §16 takes both, on real files.
* **A name that is not one file.** The squares submission CSV is real data in
  the tree, but its schema is `id,n,square_id,x,y,angle`, so it is not the
  puzzle file. A file named `submission.csv` also sits in the elf item
  (`source_material/done/hiding_in_floats/elf/`), where it holds 1,000 programs
  and its `1_submission.csv` holds the 196,967 instructions the elf study
  counts. So the name `submission.csv` names more than one item's file, and the
  squares one must be named by its folder. The puzzle table the item's step 41
  reads is `hiding_in_floats/elf/puzzles.csv`, whose columns are exactly
  `starting_values` and `targets`.

*Last altered 12 December 2026 (Phase 216: §15 names the puzzle table and the
ambiguity of the name `submission.csv`; §16 follows).*

## 16. One walk per reading, the word's own point, and the audio path on real data (12 December 2026)

After §14 three things were still loose: the answer walked the book twice, the
own-point rule at a cutoff of zero was unstated, and the item's audio and puzzle
paths had never run on real files. This round closes all three.

**1. One reading, one walk.** `address of seven` cut the book, walked it inside
`word_address.locate`, then cut and walked it again inside
`spatial_read.read`. Now `locate` takes the index and the cell cut it is given,
and `read` takes the walk `nearest_certified` returned (`walk=`), so the answer
costs one cut and one walk. A test counts the calls:
`test_the_address_answer_is_one_walk` patches `nearest_certified`, asks
`corpus address of seven`, and sees exactly one call.

**2. Does the word's own point count at distance zero?** Stated now, in one
rule: at a cutoff above zero the word's own point stands at distance zero and
is *not* in the tie set; at a cutoff of zero other words stand on the word's own
point, so that point *is* in the set, and the word itself is counted on the
listed side too. One point, every name on it, and both sides of
`listed > points` count the same words. The rule changes no type of §14 (a
zero cutoff already reads `shared_point`), and it is measured: **8,658 of the
19,471 words (44.5%) have a cutoff of zero**, so nearly half the book stands on
a point that at least ten other words stand on. The zero cutoff is not a corner
case here; it is the common case, and it is what the name ties of §14 are.

**3. The measurement, taken again (12 December 2026).** Cell width 4, 10
nearest, book of 9,691 addresses in 3,348 cells. V1: 204 words by full scan,
**0 mismatches**. V2: **0 geometry failures**. V3: the four types sum to 19,471.

| tie type | words | share |
|---|---|---|
| `no_tie` | 6,225 | 32.0% |
| `shared_point` | 10,781 | 55.4% |
| `shell` | 920 | 4.7% |
| `cross_over` | 1,545 | 7.9% |

`certified_complete` 10,820, `certified_tie_complete` 8,651,
`exact_exhaustive` 0; 1,189 of the 10,820 `certified_complete` words (11.0%)
hold a real tie at their cutoff, 731 of them a cross-over. **The counts moved
from §14** (19,377 words, 9,657 addresses) because the corpus is the documents
of the tree: §15's prose is in the book that was measured. This section's own
prose is not: a take is of the corpus as it stood when it was taken, and
`tools spatial-read --write` takes it again.

**4. The audio path, on a real PCM16 WAV.** The item's steps 41 and 42 read a
real stereo 48 kHz 16-bit recording (`https://www.kozco.com/tech/LRMonoPhase4.wav`,
7,442,284 bytes, source sha256 `d3fbaf013c2aa45e…`, first 300,000 frames used,
raw PCM sha256 `525c0fac23cb5d70…`), with nothing written into `source_material/`.

* **Step 42, the persisted replay.** Exit **0**, `all_checks_pass: true`:
  **14 of 14 views** round-trip exactly (7 checkpoints × 2 perspectives),
  **14 of 14** reject a tampered model hash, a truncated payload, the wrong
  perspective, the wrong orientation and the wrong position axis. 13.2 s, peak
  RSS 84,596 KiB.
* **Step 41, the two read perspectives.** Exit **0**, `all_checks_pass: true`,
  both mappings invert exactly.
* **What the perspectives show on this recording.** The delta view recalls more
  than the absolute view at every checkpoint, and it is smaller:

  | checkpoint | absolute hits / 75,000 | delta hits / 75,000 | absolute payload | delta payload |
  |---|---|---|---|---|
  | 1/8 | 38,252 (51.0%) | **42,236 (56.3%)** | 157,922 B | **149,954 B** |
  | 7/8 | 69,473 (92.6%) | **73,725 (98.3%)** | 95,480 B | **86,976 B** |

  With the frozen model counted, the block at 7/8 is 1,315,936 bytes for the
  absolute view and 746,944 for the delta view against 225,000 raw address
  bytes. So on this recording the temporal-delta perspective does **not** lose;
  it wins on both counts. The item's own caution still governs the reading: a
  relation gain belongs to the declared representation, and this is one
  recording, not a claim about audio.

**5. The puzzle path, on real puzzles.** The item's puzzle table is
`source_material/done/hiding_in_floats/elf/puzzles.csv` (1,000 rows, columns
`starting_values`, `targets`; source sha256 `b0c70d849eca…`, 27,554 distinct
values). Both mappings invert exactly **and the perspective reads nothing**: at
checkpoint 1/8 the ordinal view has **0** relation hits, **0** contexts and
**0** global hits of 3,786 transitions, and the row-local gap view has **0**
relation hits, 73 contexts and 39 global hits. A row holds 4 starting values
and about 32 targets, so 8 checkpoints leave about 4 transitions per block: the
ladder of the item's step 41 is built for a long stream, and a puzzle row is
not one. That is a fact about the item's own perspective, not about the elf
puzzles: read as a stream of rows the mapping would be measurable, and step 41
does not read it that way.

**6. A file name that names two items.** `submission.csv` sits in the squares
item (500,500 rows of `id,n,square_id,x,y,angle`) and in the elf item (1,000
programs; its `1_submission.csv` holds the 196,967 instructions the elf study
counts). So a CSV called `submission.csv` may be the elf study's file, and the
squares one must be named by its folder. Neither is the puzzle table step 41
wants; `hiding_in_floats/elf/puzzles.csv` is.

**What this does not say.** The one-walk change is a cost change; it does not
say the reading was wrong before. The zero-cutoff rule makes the side counts
comparable; it does not say which name on a shared point is the better answer.
The audio figures are one recording, and the puzzle figures say the item's
transition ladder does not fit a puzzle row, not that the perspective is wrong.

*Last altered 12 December 2026 (Phase 216: §16 -- one walk per reading, the
own-point rule, and the audio and puzzle paths on real files).*

## 17. One read perspective on the GLM's own sequence (12 December 2026)

The item's step 41 makes one claim that is not about colour: a read of a
sequence can be changed by an invertible perspective, and the changed read can
be measured against the untransformed one. §16 ran it on real audio, where it
won. This section carries it onto the machine's own sequence. The instrument is
`reasoning/read_perspective.py` (`tools read-perspective`); the marks are R3 of
§3, declared there before any of this code.

**The sequence.** The corpus's words in reading order: every token of every
sentence of every document, each read as the rank of its address among the
book's distinct points. A word with no address reads as the declared null rank.
So the stream is 6,318,156 elements, drawn from 19,480 words on 9,693 points,
with a null rank of 9,693. The take was re-taken after Phase 219 simplified the
module; the corpus moved with §18's prose, and these are the re-taken figures.

**The two views.** `absolute_index` is the rank itself: the untransformed view
and the control. `temporal_delta` keeps the first rank absolute and reads every
later element as `current - previous + 65,535`, the item's own shift. Both stay
inside the 24-bit space: the largest element is the null rank, the largest
delta is that rank plus the shift.

**R3 met, all four.**

* **P1, the inverse is exact.** Both views rebuild the whole sequence, element
  for element: 0 differences over 6,318,156 elements each.
* **P2, the boundary is preserved.** Both views hold 6,318,156 elements and
  split at the same seven positions. They are not the same view: 6,318,155 of
  the 6,318,156 elements differ.
* **P3 and P4, the figure is reported for both.** Every checkpoint reports
  hits, misses, bytes and the global-frequency control; inside every block
  `hits + misses = transitions`, and each view's seven blocks chain from the
  first split to the last with no gap and no overlap (Phase 219 replaced the
  hollow per-row fields with that tiling check).

**The result is a loss, recorded as a loss.**

| view | hits of 5,528,387 | share | payload | against raw |
|---|---|---|---|---|
| `absolute_index` | 3,656,139 | 66.1% | 9,963,937 B | 16,585,161 B |
| `temporal_delta` | 3,051,178 | 55.2% | 11,173,859 B | 16,585,161 B |

At the last checkpoint the absolute view recalls 593,873 of 789,770 and the
delta view 556,042; the global-frequency control, which needs no relation at
all, reaches 511,491 against 257,185.

**Why it loses, in the one number that names it.** The absolute view holds
9,694 distinct elements; the delta view holds 19,380. The relation rule reads
repetition: the more often an element recurs, the more successors it has. A
delta turns every repeated rank into `+65,535`, and that is a repeat too, but
a delta between two *different* words scatters across as many values as the
book has points, so a large share of elements is seen once and never predicted.
The perspective that wins on audio wins there because nearby samples are
nearby values; word ranks in reading order are not nearby, and the item's own
caution applies: a relation gain belongs to the declared representation.

**What this does not say.** It does not say a delta view is useless — §16
measured it winning on real audio with the same rule. It does not say the
absolute view is best: another sequence (a document's own order, a table row)
has another answer. And it claims nothing about meaning: the figure is recall
of the item's rule, not a semantic distance.

*Last altered 12 December 2026 (Phase 217: §17 -- R3, one read perspective on
the GLM's own sequence, taken and met, with the loss recorded).*

## 19. The perspective module, reviewed and cut (12 December 2026)

A review with fresh eyes found nothing wrong with the figures of §17 and five
things wrong with the code around them.

1. **A guard read the whole stream to learn two numbers.** `_check_range` walked
every element of both views -- 12.6 million checks -- to find the smallest and
the largest. `_checked` reads `min` and `max` now.
2. **The two views were two hand-written dictionaries.** They are one
`_ENCODERS` table now, which is the same thing `VIEWS` names (D21).
3. **Two fields could not fail.** Each row carried `counts_add` and
`covers_block`, and both were true by construction: `misses` *is*
`transitions - hits`, and a block's size *is* its length. Mark P4 was reading
its own construction. P4 is now a real check: the seven blocks of each view
must chain from the first split to the last, with no gap and no overlap.
4. **A mark searched the rows once per checkpoint.** It counts the
`(view, checkpoint)` pairs now.
5. **The report read "the last row" with a list comprehension.** It looks the
row up by name now.

**Not cut:** the sequence, the two views, the item's rule, the candidate limit,
the seven checkpoints, the four marks and the public API. The module is **393
lines against 376**: the marks check is longer because it now checks something
that can fail. The take was re-taken after the change and all four marks hold;
§17 carries the figures it gives.

**What this does not say.** The review found no wrong figure. It found claims
that could not fail, which is worse than a wrong figure: a check that cannot
fail reads like a check.

*Last altered 12 December 2026 (Phase 219: §19 -- the review and what it cut).*

## 18. U4: the pinned answer set, re-taken (12 December 2026)

U4 of §9.1 asks that the tree's pinned answers hold after this line's work. The
whole evaluation was run: **245 cases, 240 passed** in one run (189 answered
correctly, 51 refused as expected, 0 unexpected refusals), and the five
failures were read one by one.

* **Four were errors, and the cause was load, not the cases.**
  `report-measure`, `report-denotations`, `report-relay` and
  `report-anonymous` each timed out at 300 s while two other jobs ran beside
  them. Each passes alone: **220.4 s, 149.1 s, 201.6 s, 177.4 s**.
* **One was a real drift, and it was already there.** `report-capabilities`
  pinned *"33 probes"* while the report gives **36**: three vision probes
  ported on 9 December 2026 (commit `936953a4`) took the count to 36 and the
  pin was not moved with them. The pin now carries 36 and the case passes.
  Nothing in this line touches the probe census.
* **The address answers moved by design, and their pins hold.** `corpus`
  5 of 5, including `corpus-address`, whose pin asks for the Leech point, the
  exact read-back and the number words, all still present after §14-§17.

So the pinned set is clean: every case passes. That is a statement about the
cases, not about one run: four of them pass only when they are run alone.

**R4, read honestly.** R4's literal clause is that *every pinned answer is
byte-identical*. That cannot hold while the address answer is the answer this
line extends: since §14 it carries the place, the bearing and the tie. What
holds is that every pin still passes and every test still passes, which is what
U4 measures. So R4 is **amended, not met**, and the amendment is stated here
rather than in a pin: the answer was changed on purpose, and the pins were
written to survive it.

**What this does not say.** It does not say the tree is current: the corpus
gate is locked by the owner's decision, 21 stored takes are stale under it,
and no sign-off is recorded.

*Last altered 12 December 2026 (Phase 218: §18 -- U4 re-taken).*

## 14. Where the answer stands: a spatially oriented read, and the ties measured (declared 12 December 2026)

§12 and §13 put the item's completeness certificate on a word's nearest list,
but the reading stayed abstract: it gave distances and a state, and said
nothing about where the words lie. The item's space is a *space*, so this
round makes the read literal. The marks are declared before the measurement
(D13).

* **V1** — every tie set found through the cut equals the full scan's set over
the same book, on every 97th word. Pass: 0 mismatches. The full scan shares no
code with the cut.
* **V2** — the geometry adds up on every word: the bearing's squared offsets
sum to the listed distance, the nearest word is not past the cutoff, and the
raised, lowered and level coordinates count the point's own length. Pass: 0
failures.
* **V3** — every word of the book is classified into the four tie types, and
the four counts sum to the word count. Each `certified_complete` word is also
checked for a real tie — a point at exactly the cutoff that the list does not
hold — and the count is reported.
* **V4** — the census is reported as counts, with no direction claimed: the
measurement says what the end of each list is, not what it means.

The instrument is `reasoning/spatial_read.py`; the tie set is
`certificate.Bucketed.at_distance`, which walks the cells in bound order and
stops past the distance, so it cannot miss a point at it and it does not
measure the book to find one (`tools spatial-read`).

**The four readings of the end of a list**, declared before the measurement:

`no_tie`
    nothing but the last word stands at the last distance;
`shared_point`
    two listed words stand on one point, so the tie is a name tie;
`shell`
    every point at the last distance lies inside the ball that distance draws;
`cross_over`
    two points at the last distance are farther from each other than from the
    word, so the tie joins two separate neighbourhoods.

**Result (12 December 2026, all 19,377 words, book of 9,657 addresses, cell
width 4, 10 nearest).**

* **V1 met.** 200 words checked against a full scan, **0 mismatches**. **V2
met:** 0 geometry failures over 19,377 words. **V3 met:** the four types sum
to 19,377.

| tie type | words | share |
|---|---|---|
| `no_tie` | 6,168 | 31.8% |
| `shared_point` | 10,703 | 55.2% |
| `shell` | 927 | 4.8% |
| `cross_over` | 1,579 | 8.1% |

* **A tie is usually one point with several names.** 10,703 of the 13,209
tied ends (81%) are words standing on one address, not two words racing for
the last place. For these the certificate's weaker state was never about
missing a word: the space itself puts several words on one point.
* **Where the end is a distance tie, it is mostly a crossing.** 1,579 of the
2,506 distance ties (63%) are `cross_overs`: two points at the last distance
are farther from each other than from the word. The widest such pair over the
book is 37,632 squared. A tie is therefore not read as an error of the bound;
it is a place where two neighbourhoods meet.
* **The weaker state is mostly a safe overstatement.** 1,194 of the 10,860
`certified_complete` words (11.0%) hold a point at exactly the cutoff that the
list does not carry, and 734 of those (61%) are cross-overs. For the other
89% the state's warning is empty: no unmeasured point ties, the bound simply
lands on the cutoff.
* **The reading names the geometry, on the answer.** `address of seven` now
says *"Where it stands: each of its 24 coordinates runs 0 to 12 around a
middle of 6, and it lies 373 from that middle squared, with 4 coordinates
raised and 18 lowered (highest 'the _' at 8, 'to _' at 8, '_ of' at 7); the
nearest word 'ten' lies 3408 away on the lattice, reached along '_ to' +36,
'_ 0' +26, '1 _' -18; the end of the list: nothing else stands at the last
distance."*

The stored take is `reasoning/_data/spatial_read.json`, taken under the digest
of `reasoning/spatial_read.py`, `certificate.py`, `lean_address.py`,
`word_address.py` and `model.py`; `tools spatial-read` prints it.

**A defect the round found and closed.** `expected` has carried
`certificate`, `compared` and `bound` since §12, but `_recheck_address` never
recounted them, so `test_recheck_equals_expected` failed from that round on.
The recount now runs the reading on a book built from the corpus as it stands,
so a book that has moved shows in column 3, and the test passes (`5` of `5`
address keys recounted).

**What this does not say.** The census is a description, not a claim about
meaning: it says which end each list has, and it does not say that a cross-over
is a semantic ambiguity. It also does not say a narrower cell would move these
counts; width 4 is the shipped cut, and the widths of §13 are a separate
measurement.

## 9. The GLM's use of the space, declared (12 December 2026)

The machine already holds 24-bit objects: the substrate's Golay code is 4,096
masks, and a mask is exactly the size of an address in the item's space
(`substrate/mog.GOLAY_MASKS`). So the space is native to the machine in a way
the colour metaphor is not. This round tests a use that needs no item code and
no item data:

* **Store** the machine's own 24-bit objects exactly — 3 bytes each, replayed
  to the same list and the same digest — and prove the map is an identity on
  the whole space.
* **Retrieve** near neighbours of a stored address under a bounded frontier
  that carries a completeness certificate, checked against brute force.
* **Read** the two geometries against each other on the machine's own data:
  the space's squared RGB distance and the code's Hamming distance. Does the
  space's order respect the structure the machine already trusts?

No speed is claimed and no comparison with a fast codec is attempted. The
question is whether the tool is exact, native, and tells the machine something
about its own data.

### 9.1 The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **U1** | exact storage of the machine's own addresses | `pack`/`unpack` is the identity on all 16,777,216 addresses, and the 4,096 codewords replayed from 3-byte records equal the input list with the same digest |
| **U2** | the certificate on the machine's points | on 64 declared queries (every 64th codeword), the bounded frontier equals the exhaustive frontier value for value, every query carries one of the states, and the states are counted |
| **U3** | the two geometries on the same data | all 4,096 codewords scored: the RGB-nearest set and its Hamming weights reported exactly, ties counted conservatively, the agreement rate stated, and at least one disagreeing word named (or the report says none exists) |
| **U4** | no regression | the corpus's pinned answers are byte-identical and the new tests pass |

**Why these bars, declared now.** U1 is a claim about the whole space, not a
sample: 2²⁴ values is small enough to check every one. U2 is checked against
brute force, not against its own bound, and the certificate is worth nothing if
it is right only on easy queries. U3 asks for a rate and a witness, not for a
direction: either answer — the two geometries agree or they do not — is the
finding. U4 is the tree's standing rule.

### 9.2 The controls

* **The exhaustive frontier** for U2: the same k nearest by full sort.
* **The Hamming metric** for U3: the code's own distance, which the machine
  already trusts (`GLM.Golay24`), read on the same 4,096 words.
* **A set that is not a code** for U3: 4,096 masks from a deterministic integer
  permutation (`(i × 2 654 435 761) mod 2²⁴`), so the agreement rate is read
  against a control with the same size and no code structure.

## 19. The space reached by a question (13 December 2026)

The item's record was taken in order to be checked, and nothing said the machine
had ever been run on it: no `glm_use`, and `rgb_space` was declared
measurement-only in the wiring census, because `tools rgb-space` read it and no
question did. This round gives it one road from a question.

**What was built.** `tool rgb space` in the runtime's toolbox, one English
opening (`what is the rgb space`), and the answer assembled from the module's
own report (§9): the marks first, then the addresses, the bytes, the frontiers
and the two geometries. No figure is quoted; each is recomputed when asked.

**The answer, seen.** `GLM.py -q "what is the rgb space"` prints
`SURFACE toolbox (phrased, after the planner refused)` and

> rgb space: marks 3/3 taken are met, U4 not taken (the corpus is not
> re-asked); 16777216 addresses, identity True, 4096 values in 12288 bytes,
> replay True; 64 frontier queries, 0 mismatches, 64 of 64 certified
> tie-complete; RGB-nearest sets all at Hamming 8 on 3372 of 4096, the control
> 281 of 4096

**The take was re-taken first.** The stored one had been taken under other
code (stored `ef96c16fad79`, live `92059747259e`), so
`tools rgb-space --write` ran (about a minute) and the figures above are the
live take's. U4 stays not taken: the corpus is not re-asked, and this round
says so rather than claiming the mark.

**The census.** `rgb_space` is no longer declared measurement-only; the census
reads 229 of 288 reasoning modules reached and 59 declared, with `undeclared`
and `stale_declarations` empty.

**What it does not say.** The certificate is still not on the corpus's own
address answer for this space (R1 stays as §11 left it), and no byte cost is
carried by a stored take (R2). What changed is only the road: a question now
reaches the space.

*Last altered 13 December 2026 (Phase 249: §19 -- the space reached by a
question, and the take re-taken).*

## 20. U4 re-taken on the current tree (15 December 2026)

U4 of §9.1 asks that the tree's pinned answers hold after this line's work.
The answer set was run again on the current tree, after the wobble instrument
was wired and the work register was aligned:

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.evaluation --jobs 4
```

**The run, seen.** 245 CLI cases: **244/245 passed** (193 answered correctly,
51 refused as expected, 0 unexpected refusals, 1 confidently wrong, 0 errored)
in 807.8 s. Every query kind is full except `report` (69 of 70); `corpus` is
5/5, `tool` 9/9 and `derive` 4/4. The four load timeouts of §18 did not recur.

**The one failure is the held corpus measurement.**
`report-query-escalation` is scored wrong because its answer refuses to quote
figures: *the stored measurement is stale, so no figure is reported rather
than one taken from code that has moved; run `python3 -m
 glm_universal.tools queryesc --write` to re-take it*. The stored measurement
predates code that has moved, and the corpus checks that refresh it are held by
the owner's decision (`AGENTS.md` §0); this round ran neither that tool nor any
corpus check. The case's pin expects the re-taken figures (*245 evaluation
cases*, *no answer moves*, *4 of 18 declared probes*), so it cannot pass while
the hold stands.

**U4 is not met (15 December 2026).** The pinned set reads 244 of 245 on the
current tree, not clean: one case is stopped by the held state and is not a
regression from this line. `corpus` 5/5, the address pins and every other
answer hold. R4 stays amended (§18), not met.

**What this does not say.** It does not say the tree is current: the corpus
gate is held, and no sign-off is recorded.

*Last altered 15 December 2026 (Phase 292: §20 -- U4 re-taken; 244 of 245
cases pass, one pinned case stopped by the held corpus measurement).*

## 21. R2: the byte contract on one stored take (17 December 2026)

R2 of §3 asks for the byte contract on one stored take: payload bytes, model bytes and their sum, against a raw baseline. The rule is stated here before the count, and the count is taken on one stored take only: `reasoning/_data/read_perspective.json`, the read-perspective take of §17, at its final checkpoint `7/8` and in both declared views.

**The rule, stated before the count.**

* A literal address costs 3 bytes, a hit rank 1 byte, and the miss bitmap `ceil(transitions / 8)` bytes.
* Payload bytes are `rank bytes + literal bytes + bitmap bytes`.
* The model is the declared global-frequency table: one 7-byte entry for each distinct value in the view (`views[view].distinct`), zero relation edges at the contract's 10 bytes per edge because this declared method uses no relation table, and one 32-byte model digest.
* Model bytes are `frequency-table bytes + relation-edge bytes + model-digest bytes`.
* Total bytes are `payload bytes + model bytes`; raw bytes are `3 × transitions`.
* The arithmetic is exact integers, with no rounding and no hidden component, and the comparison is total against raw, not a ratio.

**The count, taken under that rule.** `reasoning/read_perspective.py`'s `take_byte_contract()` reads the stored take's final row for each view and applies the rule above:

| view | transitions | global hits | payload bytes | model bytes | total bytes | raw bytes | raw − total |
|---|---|---|---|---|---|---|---|
| `absolute_index` | 789,770 | 511,491 | 1,445,050 | 67,890 | 1,512,940 | 2,369,310 | 856,370 |
| `temporal_delta` | 789,770 | 257,185 | 1,953,662 | 135,692 | 2,089,354 | 2,369,310 | 279,956 |

Both rows close exactly: `511,491 + 3 × 278,279 + 98,722 = 1,445,050` payload bytes and `9,694 × 7 + 32 = 67,890` model bytes, summing to `1,512,940`; and `257,185 + 3 × 532,585 + 98,722 = 1,953,662` payload bytes and `19,380 × 7 + 32 = 135,692` model bytes, summing to `2,089,354`. Both totals are below the raw baseline on this final block. This is one stored take's final checkpoint and one declared global-frequency model; it is not a compression claim for the stream, and the relation method's larger model is not charged here. `take_byte_contract()['marks']['R2']` is true, and `tests/test_read_perspective.py` checks the closure and the rule.

**What this does not say.** It does not amend §17's relation-method loss, which counted payload without model bytes; charging the model under this declared method is a separate reading of the stored take. It does not put a byte cost line into every stored take, and it does not change a pinned answer.

*Last altered 17 December 2026 (Phase 325: §21 -- R2 met, the exact byte contract on the stored read-perspective take).*

## 22. U4 met after the targeted refresh (17 December 2026)

U4 of §9.1 and §20 asks that the tree's pinned answers hold. The Phase 292 245-case run left one failure: `report-query-escalation`, whose stored measurement was stale and whose corpus refresh was held by the owner's decision. The owner approved one targeted `tools queryesc --write` refresh (D-005). The refresh completed and wrote `src/glm_universal/reasoning/_data/query_escalation.json`; the stored answers now quote the current figures (36 capability probes with 23 holding, 9,845 Lean declarations and 24 directives).

**The verification, seen.**

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.evaluation --case report-query-escalation
```

It reports `1 CLI cases: 1/1 passed (1 answered correctly, 0 refused as expected), 0 unexpected refusals, 0 confidently wrong, 0 errored`, with `report` 1/1, in 3.9 s.

**U4 is met (17 December 2026).** The only failing case of §20 now passes, so the pinned set holds on all 245 cases: 244 cases passed in the Phase 292 run and this one passes now. The full 245-case evaluation was not run again this round; `corpus` 5/5, `tool` 9/9 and `derive` 4/4 are unchanged from §20. The corpus gate remains held and no sign-off is recorded.

*Last altered 17 December 2026 (Phase 329: §22 -- U4 met after the targeted refresh; `report-query-escalation` passes 1/1).*

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `scripts/` | 32 Python scripts | taken |
| `working/` | 116 files: 112 JSON, 2 Python, 2 markdown | taken |

*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*

*Last altered 21 December 2026 (Phase 427: folder `scripts/` moves from `named` to `taken`; read in [`RGB_SCRIPTS_STUDY.md`](RGB_SCRIPTS_STUDY.md); `working/` stays `named`).*

*Last altered 21 December 2026 (Phase 428: folder `working/` moves from `named` to `taken`; read in [`RGB_WORKING_STUDY.md`](RGB_WORKING_STUDY.md)).*
