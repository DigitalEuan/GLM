# Erdős left-to-solve — Lane A on the four surveyed candidates

## Tier 0 — the coarse read

**Question.** What does the GLM produce on the four surveyed `erdos_lefttosolve_study` candidates under Lane A — exact enumerations, candidate verdicts and shown work — and what refusals, stalls, wrong results and traps does it meet?

**Verdict.** Yes, as a bounded exact workbench and refusal log, not as a proof engine. On the supplied four-candidate set the GLM gives 113 finite Sidon sets of size 1..3 in 0..8 and checks the classical Singer sets at (7,3) and (13,4); checks 556 coprime arithmetic-progression products across the four `(k,l)` pairs with 0 perfect powers; gives the exact Harborth identity and 12 centred-hexagonal lattice cases with matching point and unit-edge counts; and classifies orders 2..11, where Bruck–Ryser excludes order 6 only and order 10 passes with `10 = 1^2 + 3^2` and stalls. The three solved candidates are reported as already solved upstream (PR #5054, #902, #7646), the fourth remains open on the desk with the order-10 trap, and the log holds 4 refusals, 1 stall, 1 trap and 0 wrong results.

**Deciding figure.** 4 candidates read, 6 of 6 marks A1–A6 met, 113 Sidon sets, 556 arithmetic-progression product checks with 0 perfect powers, 12 centred-hexagonal lattice cases with 12 matches, 8 prime-power orders plus 2 non-prime-power orders (6 excluded by Bruck–Ryser, 10 stalled), 4 refusals, 1 stall, 1 trap, 0 wrong results and 8 tests.

**Recomputed by.** `glm_universal.reasoning.erdos_lane_a.lane_a_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 17 December 2026 (Phase 330) after the owner's Lane A direction D-006. §3 was written before the module, tool route and tests existed.*

## 1. What the item supplies, and what Lane A takes

`source_material/ToDo/erdos_lefttosolve_study/` holds the desk rules, the survey, four candidate briefs and the fit analysis. Three briefs report their target as `STATUS: ALREADY SOLVED` in Step 0: `Erdos707…small_sidon_sets` (PR #5054), `Erdos672…oblath` (PR #902) and `Erdos1084…triangular_optimal_d2` (PR #7646). The fourth, `Erdos723…leq_11`, has no solved status; its brief records the order-6 exclusion by Bruck–Ryser and the order-10 gap (Lam–Thiel–Swiercz).

Lane A takes the four candidates as a finite exact exercise and a log of limits. It does not take the `open-math-agents` submission pipeline, does not write a Lean proof and does not claim any statement is proved. The supplied files are read only. Each candidate gets an exact computation in a declared finite box, a verdict quoted from its brief, and its refusals or stall/trap recorded in `reasoning/erdos_lane_a.py`.

## 2. The questions

* **Q1.** What does the supplied candidate set say, and which candidates are already solved upstream?
* **Q2.** What finite exact enumeration does the GLM give for `Erdos707` and `Erdos672`?
* **Q3.** What exact identity and finite lattice values does the GLM give for `Erdos1084`?
* **Q4.** What can exact arithmetic decide for `Erdos723`, and where is the order-10 trap?
* **Q5.** Is Lane A useful to the GLM if made available, and what are its limits?

## 3. The marks, declared before the code

| mark | what must hold | how it is read |
|---|---|---|
| **A1** | the four supplied raw briefs are read and keep their Step 0 verdicts: 707/672/1084 solved upstream with PRs #5054/#902/#7646, 723 not solved | all four briefs exist, each `STATUS: ALREADY SOLVED` agrees with the survey and each PR is seen in its brief |
| **A2** | the finite Sidon box 0..8 has 9 size-1, 36 size-2 and 68 size-3 sets (113 total), and the Singer checks at (v,k)=(7,3) and (13,4) hold | exact difference check and ordered-difference residue cover |
| **A3** | the four `(k,l)` pairs `(5,2),(3,3),(3,4),(3,5)` each check 139 coprime APs at `n <= 40`, `d <= 5` (556 total) with 0 perfect `l`-th power products | exact integer products and exact integer roots |
| **A4** | for `n = 1..12` the exact identity `3N - sqrt(12N - 3) = 9n^2 + 3n` holds, the hexagonal ball has `N = 3n^2 + 3n + 1` points and its unit-edge count equals `9n^2 + 3n` | exact integer square root and explicit triangular-lattice ball |
| **A5** | orders 2..11 give prime powers 2,3,4,5,7,8,9,11 and non-prime-powers 6,10; Bruck–Ryser excludes 6 only, 10 passes with `10 = 1^2 + 3^2` and stalls; the log holds 4 refusals, 1 stall, 1 trap and 0 wrong results | direct classification, exact sum-of-two-squares check and structured log |
| **A6** | `tool erdos lane` and its English routes answer, and the module has no float site or certain float division | tool route and phrase tests plus the exactness census of the module |

The study fails as a whole if any mark fails. No Lean verification is claimed; no submission is made and no held check is run.

## 4. Controls

* The brief checks read the supplied text; the module does not alter any file under `source_material/`.
* The Sidon check uses distinct positive differences, so `(0,1,2)` is not a Sidon set even though its distinct-pair sums are different; the Singer check requires the ordered differences mod `v` to cover each nonzero residue exactly once.
* The AP check uses integer arithmetic only: `integer_nth_root` is a binary search and `is_perfect_lth_power` compares an exact `root ** l` with the product. The control `120` is not a square; `64` is; `27` is a cube.
* The Harborth check uses `math.isqrt` on the exact square `(6n+3)^2` and counts only unit-distance pairs in the explicitly generated axial-coordinate ball; the first and last rows are pinned to 7/12 and 469/1332.
* The order-10 control checks that Bruck–Ryser is a condition for `n = 1 or 2 (mod 4)` and not a sum of two squares: it excludes 6 and does not exclude 10. The trap log names this limit.
* A negative control makes `is_perfect_lth_power` report 120 as a square. The report then records one `wrong_result` event, fails A3 and A5 and does not hold.
* The tool check runs `tool erdos lane` and the two English routes; an unknown tool remains refused by the existing toolbox.

## 5. Lean obligations

No Lean obligation is added this round. The four surveyed targets are not formalized or verified here: 707, 672 and 1084 are already solved upstream, and 723 remains open on the desk at order 10. Lean is not installed in this environment, so no Lean kernel build or axiom audit is claimed.

## 6. What this round does not do

* It does not prove any universal Sidon, Obláth, Harborth or prime-power statement.
* It does not submit to `open-math-agents`, take a lease, run `tools/oma.sh` or claim a desk contribution.
* It does not run the Lam–Thiel–Swiercz order-10 search or build a SAT/LRAT certificate.
* It does not edit the supplied files, move the item to `done/`, or run held checks.
* It does not claim Lean verification or a full Erdős-catalogue reading.

## 7. Files

* The supplied item: `source_material/ToDo/erdos_lefttosolve_study/` (read only).
* The round's code: `src/glm_universal/reasoning/erdos_lane_a.py`, `src/glm_universal/runtime/toolbox.py` (`tool erdos lane`, two English routes), `src/glm_universal/tests/test_erdos_lane_a.py`.
* The study: `studies/ERDOS_LANE_A_STUDY.md` and `studies/ERDOS_LANE_A_STUDY.yaml`.
* The intake record: `source_material/INTAKE.yaml`, id `erdos_lefttosolve_study`.

## 8. The measurement

`lane_a_report()` recomputes marks A1–A6 from the supplied briefs and the exact routines; all 6 of 6 marks hold and `test_erdos_lane_a.py` holds 8 tests.

| candidate | status read | exact work shown | verdict |
|---|---|---|---|
| `Erdos707…small_sidon_sets` | already solved upstream, PR #5054 | 113 Sidon sets in 0..8 (9/36/68 by size), sample starts `(0,1,3),(0,1,4),…`; Singer sets `(0,1,3)` mod 7 and `(0,1,3,9)` mod 13 cover every nonzero difference | finite workbench only; universal embedding refused |
| `Erdos672…oblath` | already solved upstream, PR #902 | four pairs, 139 coprime APs each, 556 checks, 0 violations; sample `(5,2)` at `n=1,d=1` gives `1·2·3·4·5 = 120`, not a square; `(3,3/4/5)` gives `1·2·3 = 6` | finite box only; universal product statement refused |
| `Erdos1084…triangular_optimal_d2` | already solved upstream, PR #7646 | `N(n)=3n^2+3n+1`, `12N-3=(6n+3)^2`, so `3N - sqrt(12N-3) = 9n^2+3n`; for `n=1..12` the lattice ball has `N` points and `9n^2+3n` unit edges (7/12 up to 469/1332) | identity and finite lattice values; universal optimality refused |
| `Erdos723…leq_11` | open on the desk (no solved status) | prime powers 2,3,4,5,7,8,9,11; non-prime-powers 6,10; Bruck–Ryser excludes 6 (6 is not a sum of two squares); 10 passes because `10 = 1^2 + 3^2` and stalls | order-10 gap; no universal proof |

| candidate | kind | what is logged |
|---|---|---|
| `Erdos707` | refusal | the universal embedding of every natural Sidon set of size at most 3 is not proved; the finite enumeration is a sample and the verdict is quoted from PR #5054 |
| `Erdos672` | refusal | no universal statement about every coprime AP product is proved; the 556 checks are finite and the verdict is quoted from PR #902 |
| `Erdos1084` | refusal | universal optimality is not proved; the exact identity and 12 lattice cases are shown and the verdict is quoted from PR #7646 |
| `Erdos723` | refusal | the theorem `order <= 11 -> IsPrimePow` is not proved or formalized; no Lean file is written or verified |
| `Erdos723` | stall | order 10 is not excluded: Bruck–Ryser passes with `10 = 1^2 + 3^2`; no projective-plane search or Lam–Thiel–Swiercz certificate exists here |
| `Erdos723` | trap | Bruck–Ryser excludes order 6, not order 10; treating non-prime-power or not-a-sum-of-two-squares as an exclusion is a wrong reason for order 10 |
| all | wrong result | none: 0 wrong results on the real run; every failed finite check becomes a `wrong_result` event (tested by the injected-violation control) |

**Usefulness.** Yes, with a boundary. Lane A gives the GLM a reproducible exact finite instrument over all four surveyed candidates and a testable answering route (`tool erdos lane`, phrase routes), and it separates what exact arithmetic settles from what must be refused: it finds no perfect power in 556 AP products, matches 12 lattice cases, excludes only order 6 by Bruck–Ryser, and names the order-10 stall instead of inventing an answer. The boundary is equally part of the result: no Erdős statement on this shelf involves the Golay code or Leech lattice, no universal proof or Lean verification is produced, three candidates are already solved upstream and the fourth is blocked at order 10, so the value is useful shown work and an honest refusal log, not progress on an open Erdős target. The workbench is bounded and exact, not a proof engine: it checks the 556 arithmetic-progression products, the classical Singer sets, the centred-hexagonal lattice cases with matching counts, and classifies orders 2..11; the four-candidate reading is reported with the three solved candidates quoted from upstream.

## The folders, one at a time

The D23 register for this item reads the folders of `source_material/ToDo/erdos_lefttosolve_study/`.

| folder | what it holds | verdict |
|---|---|---|
| `raw/` | 5 supplied files: four agent briefs fetched verbatim from the desk (`Erdos707`, `Erdos672`, `Erdos723`, `Erdos1084`) plus `README.md`; the four briefs are read in §8 and their Step 0 verdicts are check A1 | taken in §8 |

*Last altered 21 December 2026 (Phase 418: the missing D23 register row for `raw/` is added; `tools item-depth` reaches 3/3).*

*Last altered 17 December 2026 (Phase 331: review pass derives the log and tool text from the report, removes duplicate boxes and adds the injected-violation control; 8 tests; A1–A6 still met).*
