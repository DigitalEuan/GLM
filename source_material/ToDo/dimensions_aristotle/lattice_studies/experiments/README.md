# Experiments (exploratory, not formally verified)

Everything here is a computation, not a proof. A search that finds nothing does not show
that nothing exists, and the LP scripts use floating point. Results that matter are either
proved in `RequestProject/GLM/*.lean` or labelled "[Exp]" / "[LP]" in the reports.

## `phase1-explorations/` (phase 1, see `reports/01-golay-optimality-report.md`)

| File | What it does |
|---|---|
| `extension_family.py` + `extension_family_output.txt` | all 4096 one-bit extensions of the \([23,12,7]\) code: silent weight-4 miscorrections and worst list size |
| `coset_list_search.c` + `coset_list_search_runs.txt` | simulated annealing over linear \([24,12]\) codes for a smaller worst coset list |

## `design/` (phase 2, see `reports/02-designed-substrate-study.md`)

| File | What it does | Output |
|---|---|---|
| `golay_common.py` | Golay code from the same generator as `Golay.lean`; octads | helper |
| `codetools.py` | span, minimum distance, dual basis for \([24,k]\) codes | helper |
| `linear_tabu.c` | tabu search over systematic \([24,12]\) codes minimising the worst number of weight-\(\le4\) words per coset (= mirror labels) | `logs/lt*_*.log` (13 runs) |
| `analyze_linear.py` | weight distribution and coset-list histogram of a code from `linear_tabu` | stdout |
| `nonlinear_sa.c` | simulated annealing over arbitrary 4096-word codes, with the exact radius-4 list size kept for all \(2^{24}\) received words | `logs/nl_*.log` (4 runs, 1500 s each; run 4 starts from Golay) |
| `lp_scout.py` | Delsarte LP, second-moment bound on the worst radius-4 list | `logs/lp_scout.out` |
| `lp_types.py` | point-type LP relaxation (is a worst list of 4/5/6 ruled out?) | `logs/lp_types.out` |
| `lp_A.py` | Delsarte LP bounds on \(A(n,d)\) (tag-class sizes) | `logs/lp_A.out` |
| `tag_subcode.py` | finds a \([24,5,12]\) subcode of Golay (kernel of a 7-bit linear tag) | `logs/tag_subcode.out` |
| `tag_vectors.py` | finds 7 tag masks (the ones proved to work in `Tag.lean`) | stdout |
| `tag_design.py` | attempted search for codes with a cheaper sender-side tag (did not finish within its time limit) | — |
| `awgn_ml.c` + `awgn_codes.txt` | Monte-Carlo block error rate on the AWGN channel, soft ML vs hard decoding, for four codes | `awgn_results.txt` |

## `mirror5/` (phase 3, see `reports/03-cheaper-mirror-study.md`)

All code properties are computed with integer arithmetic only. The one exception to determinism: `qc_search.c` stops on a CPU-time limit, so how far a run gets depends on the machine. Its arithmetic is still integer-only.

| File | What it does | Output |
|---|---|---|
| `qc_enum.c` | deterministic exhaustive enumeration of circulant (`1`) and \(2\times2\) block-circulant (`2`) codes; reports codes whose worst coset list is \(\le T\) | `logs/fam1.log`, `logs/fam2_*.log` |
| `bdc_enum.c` | deterministic exhaustive enumeration of bordered double-circulant codes | `logs/bdc_enum.log` |
| `qc_search.c` | fixed-seed tabu search over block-circulant codes (optional minimum-distance constraint) | `logs/T4_*.log`, `logs/T5D6_*.log` |
| `ambig.py`, `analyze.py` | census of a code given by the 12 columns of \(A\): list size per error weight, weight distribution | `logs/mirror5_census.txt` |
| `wd.py` | weight distributions of codes printed by the C programs | stdout |

Build the C programs with `gcc -O2 -o NAME NAME.c -lm`. Binaries are not committed.
The Python LP scripts need `numpy` and `scipy`.

### Phase 4 additions (see `reports/04-triggered-mirror-and-open-items.md` §2.2)

| Log | What |
|---|---|
| `mirror5/logs/T5D6_m{2,3,4,6}_s3*.log` | `qc_search m 5 seed 1200 6`: worst list 5 *and* minimum distance \(\ge6\), block sizes 2, 3, 4, 6, fixed seeds 31–36. All stop at 6 [Exp] |

## Phase 5 (see `reports/05-hpskl-free-space-and-open-items.md`)

| File | What it does | Output |
|---|---|---|
| `hpskl/hpskl_tables.py` | contact counts of the Leech and GLM phase codebooks (exact integers); Bures and trace distances after depolarizing noise from the closed-form formulas (floating point) | `hpskl/hpskl_tables.out` |
| `soft-free/gated_free.py` | AWGN Monte Carlo (numpy, fixed seed): hard + labels (A), certificate gate (B), ungated free choice (C), posterior gate (D), soft ML | `soft-free/gated_free.out` |
| `open-items/lp3.py` | point-type LP with third moments and triple-configuration counts | `open-items/logs/relaxations_summary.out` |
| `open-items/schrijver.py` | Schrijver (2005) block diagonalisation, generic `n`; self-test on random small codes | stdout |
| `open-items/sdp3.py` | Schrijver triple SDP + point-type moments (cvxpy / Clarabel) | `open-items/logs/relaxations_summary.out`, `open-items/logs/sdp3_more.log` |
| `open-items/golay23_ext.py` | all 4096 one-bit linear extensions of the `[23,12,7]` code: distance and worst list (integers) | `open-items/logs/golay23_ext.out` |
| `open-items/golay23_ext_witness.py`, `cover.py`, `gen_lean_ext.py` | witnesses, a 75-witness cover, and generation of `RequestProject/GLM/GolayExtWitness.lean` (re-checked in Lean) | `golay23_ext_witness.txt`, `cover.out` |

The phase-5 Python scripts need `numpy`, `scipy` and (for `sdp3.py`) `cvxpy`.
