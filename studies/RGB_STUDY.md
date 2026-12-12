# The RGB study — a certified frontier and a byte contract, and what of it the GLM can take

## Tier 0 — the coarse read

**Question.** Does the supplied item `rgb_study` — an exact 256 × 256 × 256 RGB working space with candidate-frontier certificates, byte accounting, a model-use gate and reversible read perspectives — offer the GLM a claim it does not already make, and what exactly can be taken from it?

**Verdict.** Not yet measured on the GLM, and the look is done: partly, and the part is named. The certificate and the byte contract transfer: the GLM's nearest lists are exact but do not say so per query, and no stored take carries a byte cost. The item's own numbers refuse the other two claims — it promotes no compression (10 of 98 rows accepted) and shows that RGB distance is not a semantic metric on audio (19 of 256 against 95 of 256 for the native distance).

**Deciding figure.** No mark is taken on the GLM yet; the draft rests on the item's own measurements: 28,726 of 28,726 certificate queries reproduced the exhaustive candidate list, 10 of 98 storage rows passed the conservative gate, and the declared audio delta view raised relation hits from 826 to 23,062 of 75,000 while its payload grew by 36,748 bytes.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 12 December 2026 by `python3 -m glm_universal.intake scaffold rgb_study` (directive D22), and written the same day from the item's two documents and its scripts. The marks of §3 are fixed before any code of the GLM's round exists.*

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
* It does not write GLM code. The marks of §3 are a pre-registration for the
  round that takes the certificate onto the answering path.
* It does not absorb anything: the item stays in `ToDo/` until its tests run
  and its help is measured.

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

Not yet taken. None of R1 to R4 has been measured on the GLM; this document is
the declaration the round that takes them will be judged against.
