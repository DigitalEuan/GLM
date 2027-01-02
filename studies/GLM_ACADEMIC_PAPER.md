# The Geometric Language Machine: A Unified Substrate for Exact Computation, Physical Calibration, and Semantic Reasoning

https://github.com/DigitalEuan/GLM

## Tier 0 — the coarse read

**Question.** What is the GLM, stated as a paper rather than as a repository?

**Verdict.** The system rejects floating-point arithmetic entirely, operating instead with exact rational arithmetic.

**Deciding figure.** A working paper over the whole system — the substrate studies of the supplied archive and the machine built on them, <!--figure:registers-->8 registers<!--/figure--> reached through <!--figure:query-kinds-->32 query kinds<!--/figure--> and checked by <!--figure:lean-files-->441 Lean files<!--/figure--> — kept beside the studies it draws on.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 23 October 2026.*

*Last altered 31 October 2026 (repository check: 3 links repointed to where the files now live after the October 2026 reorganisation — the Lean tree under `src/lean/`; §20.57 (Phase 184) and §20.58 (Phase 185, the repository check, the intake and the absorbed wheels) added; later the same day §20.43 notes the Phase 185 re-take of the evidence census.)*

*Last altered 1 November 2026 (Phase 186: §20.59, the intake items absorbed where they measurably help — the Rule 30 hypothesis engine, the formula wheels' derivability engine and the sequence wheel's next-term reading, measured with and without them on ARC, Rule 30 and five domains.)*

*Last altered 14 November 2026 (Phase 187: §20.60, the chat surface — one echo per query, `:kinds` from the parser's own table, and a refusal that says why; the studies table gains its row.)*

*Last altered 14 November 2026 (Phase 188: §20.61, the iteration lane — the machine's 8 CPUs, the evaluation's own default worker count, the cheap lane and the close order; the studies table gains its row.)*

*Last altered 2 January 2027 (Phase 619, GROUP_BLOCK_DERIVATION_STUDY measured: `runtime/semantic_plan.py` gains the `group-block` plan deriving an element's `group_block` category from its declared atomic number `z` through `periodic_table.position_of` and the exact lanthanide/actinide and staircase rule, with the existing `group_block` field plan agreeing; all six marks G1-G6 met after the projected counts were checked against the baseline before pre-registration; live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, readers unchanged typed planner 30 / nl composition 2 / grammar 1, `by_faculty` derive 26 / table 4, `plans_named` 31/31, held-out language live split 87 answers derive 60 / table 20 / no plan 7, 3 refused (89/90 with only the iron catch wrong); §25.3 item 37 records the result; stored scored sets, fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` and wider rows unchanged).*

*Last altered 2 January 2027 (Phase 618, RETURNS_DERIVATION_STUDY measured: `runtime/semantic_plan.py` gains the `returns-derive` plan deriving the field names returned by each declared function surface directly from the return mapping written in that function's source, without executing it, with the existing `returns` field plan agreeing; all six marks R1-R6 met after the projected counts were checked against the baseline before pre-registration; live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, readers unchanged typed planner 30 / nl composition 2 / grammar 1, `by_faculty` derive 25 / table 5, `plans_named` 31/31, held-out language live split 87 answers derive 54 / table 26 / no plan 7, 3 refused (89/90 with only the iron catch wrong); §25.3 item 36 records the result; stored scored sets, fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` and wider rows unchanged).*

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY measured: `runtime/semantic_plan.py` gains the `rung-count` plan deriving the number of the norm family's rungs by counting the generated `norm_family.family_rungs()` keys from the declared bases and scaling rule, with the existing `count`/`rungs` field plan agreeing; all six marks P1-P6 met after the projected counts were checked against the baseline before pre-registration; live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, readers unchanged typed planner 30 / nl composition 2 / grammar 1, `by_faculty` derive 24 / table 6, `plans_named` 31/31, held-out language live split 87 answers derive 51 / table 29 / no plan 7, 3 refused (89/90 with only the iron catch wrong); §25.3 item 35 records the result; stored scored sets, fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` and wider rows unchanged).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY measured: `runtime/semantic_plan.py` gains the `dimension-derive` plan deriving the SI7 dimension of a named physical quantity from its declared unit string through the declared base-unit definitions and exact unit parser, with the existing `dimension` field plan agreeing and non-unit rows kept without a plan, and `runtime/router.py` skips the natural-language composition reader only for an answered licensed dimension plan; 5 of 6 marks met (P1, P2, P3, P5, P6) and P4 missed on the pre-registered paraphrased reader split (declared 31/1, live 30/2, kept as a miss); live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, `by_faculty` derive 23 / table 7 on both sides, `plans_named` 31/31, and the held-out language live split is 87 answers: derive 48 / table 32 / no plan 7, 3 refused (89/90 with the iron catch test the only wrong); §25.3 item 34 records the result; stored scored sets, fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` and wider rows unchanged).*

*Last altered 2 January 2027 (Phase 615, TYPED_PLANNER_ORDINARY_STUDY measured: `runtime/semantic_plan.py` gains the `prime-limit` derive plan from a positive rational or a named interval's declared ratio through the exact factorisation certificate, with the field plan agreeing and non-positive values refused, and the `law-derivation` plan for the seven answered derivation-law operations through the same gated question-frame reading with an identical body; `runtime/router.py` sends only answered law readings to the planner before the frames surface and leaves refused law readings on frames; all six marks O1–O6 are met, live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, canonical `by_faculty` is derive 22 / table 7 and paraphrased derive 22 / table 8, `plans_named` 30/31, and the held-out language live split is 87 answers: derive 43 / table 33 / no plan 11, 3 refused (89/90 with the iron catch test the only wrong); §25.3 item 33 records the result; stored scored sets, fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` and wider benchmark rows unchanged).*

*Last altered 17 December 2026 (Phase 325: §20.78 records I5 met in `DIMENSIONS_ARISTOTLE_STUDY.md` §9, R2 met in `RGB_STUDY.md` §21, and the four unevaluated `cent_compiler_v12` parts evaluated and closed in `CENT_OPEN_PARTS_STUDY.md`; the census and full retake stay locked).*

*Last altered 17 December 2026 (Phase 324: §20.77 records the supplied `squares_in_squares` item completed and absorbed into `reasoning/square_table`, `reasoning/placement` and `reasoning/rotated_frame`, 5 of 5 S marks, 9 of 9 P/B marks, 6 of 6 F marks, and the YAML tags census T1 bucket amendment after the 31-file filing move; the paper table lists the study).*

*Last altered 17 December 2026 (Phase 323: §20.76 records the supplied `hiding_in_floats` item completed and absorbed into its eight reasoning modules, 23 of 23 marks D1–D5, M1–M6, X1–X6 and C1–C6; the paper table lists the absorption).*

*Last altered 17 December 2026 (Phase 322: §20.75 records the supplied `pirg_lattice` item completed and absorbed into `reasoning/pirg_decide` and `reasoning/residue_anchor`, 8 of 8 marks G1–G4 and W1–W4; the paper table lists the study).*

*Last altered 17 December 2026 (Phase 321: §20.74 records the supplied forty questions item completed and absorbed into `evaluation/school_forty` and `reasoning/school_forms`, 12 of 12 marks S1–S12; the paper table lists the study).*

*Last altered 17 December 2026 (Phase 320: §20.73 records the supplied school facts item completed and absorbed into `reasoning/science_facts` and `runtime/semantic_plan`, 4 of 4 marks I1–I4; the paper table lists the study).*

*Last altered 17 December 2026 (Phase 319: §20.72 answers `Q-004` with the YAML tags census over all 50 supplied YAML files — 0 explicit tag events and 0 parse errors, 7 of 7 positive and 5 of 5 negative controls, no record added, marks T1–T6 in `YAML_TAGS_STUDY.md` §1 — and the paper table lists the study; the supplied `ARC_AGI` item is completed and absorbed into `reasoning/arc_relation_graph` and `runtime/toolbox`).*

*Last altered 17 December 2026 (Phase 318: §20.71 records YAML non-scalar nodes below the root of the supplied `LEECHLEAN_STUDY.yaml` — 40 `yaml:non-scalar` records with kind, child count and emptiness, marks N1–N6 in `YAML_NODES_STUDY.md` §1 — and the paper table lists the study).*

*Last altered 17 December 2026 (Phase 317: §20.70 records the structured work register, the active task card, decisions and open questions, and the `CURRENT TASK CARD` printed by `tools brief`).*

*Last altered 17 December 2026 (Phase 316: §20.69 records YAML anchors and aliases over a declared two-record slice of `INTAKE_snapshot.yaml`, marks A1–A6 in `YAML_ALIASES_STUDY.md` §1, and the paper table lists the study).*

*Last altered 17 December 2026 (Phase 315: §20.68 records the capped rational comparison from `pirg_lattice` as `tool compare capped`, marks C1–C6 in `EXACT_COMPARE_STUDY.md` §11, and the paper table updates the study's test count).*

*Last altered 17 December 2026 (Phase 314: `glm_vision_experiments_v14` is completed and absorbed with `lean_not_owed`, 11 of 11 marks and `tool vision grid`; §20.67 carries the ten cross-domain atlas witnesses as `report atlas`; §20.66 notes the absorption and Appendix A updates the supplied item's row).*

*Last altered 17 December 2026 (Phase 313: §20.66 records the grid half of `glm_vision_experiments_v14` at scale on the supplied ARC_50 tasks — 50 tasks, 600 proposals, 548 cut (137/150), 0 false cuts, 1 verified rule solving its test, 0 wrong and 49 refused, 6 of 6 V marks and `tool vision grid`; Appendix A lists the study).*

*Last altered 16 December 2026 (Phase 312: §20.65 records the supplied ARC_AGI item — the exact ARC_50 colour-relation graph as `tool arc graph`, the byte-identical 50-task check and the 04 folder set aside; Appendix A lists the study).*

*Last altered 16 December 2026 (Phase 311: §20.64 records the exact decimal recognizer and approximate-input floor of Phase 311, and Appendix A lists the study).*

*Last altered 16 December 2026 (Phase 310: §20.63 records the indefinite-integral school form of Phase 310, the 22 forms and the harvest's 1,583 records; Appendix A lists the ninth study).*

*Last altered 16 December 2026 (Phase 309: §20.63 records the spoken-power school-form reader of Phase 309 and the harvest's 1,581 records, and Appendix A lists the eighth study).*

*Last altered 16 December 2026 (Phase 308: §20.63 records the general YAML scalar-path grammar of Phase 308 and the harvest's 1,580 records, and Appendix A lists the seventh study).*

*Last altered 16 December 2026 (Phase 307: §20.63 records the later-paragraph prose shape of Phase 307 and the harvest's 1,518 records, and Appendix A lists the sixth study).*

*Last altered 16 December 2026 (Phase 306: §20.63 records the code-block prose shapes of Phase 306 and the harvest's 1,510 records, and Appendix A lists the fifth study).*

*Last altered 16 December 2026 (Phase 305: §20.63 records the language and prose harvest of Phases 302–305, and Appendix A lists the four studies).*

*Last altered 15 December 2026 (Phase 296: the probe and typed-planner markers follow the widened 34-question probe and its retaken plans cache: planner 26 correct, 0 wrong and 8 refused, grammar 2, 1 and 31, held-out 110 and plans questions 225).*

*Last altered 15 December 2026 (Phase 294: §17's reasoning-module marker follows the kernel's 313 modules and the Lean-file marker follows the 435 files, with the two Derivation certificates among them).*

*Last altered 15 December 2026 (Phase 293: §17's reasoning-module marker follows the kernel's 311 modules).*

*Last altered 15 November 2026 (the Squares in Squares probe: §20.62 — the working submission 22.218057 against the documented 22.642387, and two measured nulls, the public merge and the tighter clearance).*

## A Technical Documentation Paper

**Author:** Euan R. A. Craig (DigitalEuan), Auckland, New Zealand  
**Date:** 02 September 2026; revised 24 September 2026 (Phases 60 and 61) 26 September 2026 (Phases 62–66) 27 September 2026 (Phases 67–70) 1 October 2026 (Phases 71–88) 3 October 2026 (Phases 94–97) 4 October 2026 (Phases 98–101) 8 October 2026 (Phases 102–119) 9 October 2026 (Phases 120 and 121) 10 October 2026 (Phases 122–127), 11 October 2026 (Phases 128–132), 12 October 2026 (Phase 133), 13 October 2026 (Phases 134–136), 14 October 2026 (Phases 137–141), 15 October 2026 (Phases 142–145), 16 October 2026 (Phases 146–154) 17 October 2026 (Phases 155 and 156) 18 October 2026 (Phases 157–162), 19 October 2026 (Phases 163–166) 20 October 2026 (Phases 167–174), 21 October 2026 (Phases 175 and 176) 22 October 2026 (Phases 177–181) and 1 November 2026 (Phase 186)  
**Repository:** https://github.com/DigitalEuan/GLM  
**Status:** Working Paper — the whole system in one place: the substrate studies of the supplied archive (Parts I–IV) and the machine built on them through Phase 70 (Parts V–VI), with one ledger of what is proved, calibrated, measured, refuted and open (Part VII). Phase 61 brought the last small bodies of archive Lean under this repository's own build (`Distinction.lean`, `SeedRoles.lean`, `GolayMOG.lean`) and extended the supplied-material ledger of Appendix C to every part of the archive. The revision of 26 September adds what Phases 62–66 built: three certificate-carrying planner frames and the planner as the default path, the Python dialect, the carried fork at the Golay deep hole, and the connected machine — one question path to every surface, the eight modules nothing reached made into tools, and derivation across a declared union of formula wheels (§19.1–§19.2). The revision of 27 September adds Phases 67–70: reverse Three Column Thinking, in which the mathematics generates the language column and seven semantic operations are taken on it, widened to disjunction and a loop into the planner and then to an integer sort (§19.3); and native parity, in which every place a standard method tied or narrowly beat a Golay/Leech-native one was re-measured and the native method refined until it matched or beat it (§21.1). The revision of 2 October adds Phase 89's outside question sets (§19.6), Phase 90's typed operators (§19.7), Phase 91's frames from a declaration (§19.8), Phase 92's discourse state (§19.9) and Phase 93's register against the world (§19.10). The revision of 3 October adds Phase 96, second readings through a framed register, and Phase 97, which re-scored its two misses with argument unpacking in the dialect and the third view read on demand (§19.12), and Phases 94 and 95, the third sort and the imperative grammar (§19.11): the reverse grammar now speaks strings, tuples and ranges, and programs with state — assignment, loops, branches, functions and `match` — with every sentence read back, every value equal to CPython's and every trace replayed by a fresh interpreter; and it brings the synthesis of Part VII and the appendices up to date with Phases 89–95. The revision of 4 October adds Phase 98, symbolic parameters — answers that are formulas in letters, and one transcendental equation bounded exactly (§19.13); Phase 99, a register held in degrees Celsius and carried onto the kelvin through the scale table's first offset row (§19.14); Phase 100, the declared resampling that decides which of the retrieval figures' small leads are effects (§21.3); and Phase 101, which repaired the citation reader the address book and the retrieval relevance rest on — a bound variable `a` had been read as a citation of a declaration named `a` — checked it against the Lean elaborator's own graph, and built on the repaired graph a new question the machine answers with a checkable witness: *does one result rest on another* (§21.4). The revision of 1 October brings the paper up to Phase 88: the stepwise planner, which made the typed planner the executive of a chain of checked steps and then widened it round by round to units, register values, comparatives, folds over a column, bounds over a column with holes, kinds of quantity and a register of measurands (§19.4); the loop through the planner, in which a program in the Python dialect holds what the planner and the reverse surface derive, so that one surface's answer chooses the next question (§19.5); the complete integer decision behind reverse Three Column Thinking (§19.3); the retained UBP laws re-read, absorbed where they do work and retired where they do not (§18.4); confidence on the decoder's own readings, a hunted confidence floor and the bit-flip rate estimated from the reads (§20.5); native words (§21.2); and the iteration discipline and the merged order of work (§24.1). The revision of 8 October brings the paper from Phase 101 to Phase 119, and from it on the paper is updated in every development run (§24.2): equations in letters past linear — nonlinear elimination, cubics, the trigonometric form, quartic normal modes and roots proved to have no expression in radicals (§19.15); derivations with a checkable end, through Phase 119's copy lemma in Lean, chained copies, five-variable inequalities, rate distortion for any distortion matrix and Robin spectra at both ends and with a symbolic coefficient (§19.16); questions about the machine answered from its own documents (§19.17); what a stray-blind reading must conflate (§20.6); and the end of the retrieval round (§21.5). The revision of 9 October adds Phase 120: the outside questions that ask *why*, answered in the part a register or an exact derivation decides, over a new nuclide register read in from AME2020 and NUBASE2020, with the account refused by name (§19.18); and Phase 121: the separation criterion for the share-carrying rungs of the deep-hole ladder, read at ensembles sixteen times larger, with sorting proved non-expansive in L1 and a per-hole criterion that certifies eight of the ten reference holes (§20.7); and Phase 122: the configuration reading, which reads the affine diagram the arrival vertices form and certifies all ten, the 28-vertex pair included (§20.8). The revision of 10 October adds Phase 123: the configuration reading put into the deep-hole answering path with certified answers and absences, a reference centre for all 23 Niemeier types, and the empty norms of the power-of-two ladder tried with Construction A (§20.9); and Phase 124: a stopping rule for the certifying reading with a proved budget (§20.10); and Phase 125: the owner's DevOps ladder as a register and an old-style batch machine whose programs the machine says, reads and answers questions about with checkable scripts (§19.19); and Phase 126: inert variables, with which the batch machine certifies that a loop with a growing counter never halts (§19.20); and Phase 127: norm 256 and the hex colour (§20.11). The revision of 11 October adds Phases 128 and 129: the escalation ladder's answers certified to be the nearest carrier from two distances, first with the packing radius (safe but nearly silent, §20.12) and then with a radius stored per cell, which answers nothing wrongly on four query sets where the unguarded ladder answers up to 8 wrongly, and keeps 91 to 95 per cent of its correct answers (§20.13). It also adds Phase 130: counter lassos, with which the batch machine decides a loop past its step budget — *halts*, with the exact step count, outputs and exit code, by jumping the passes of a loop whose counters come back translated up to the first pass at which a comparison changes, or *never halts* when none ever does — each verdict proved sufficient in Lean and re-derived by a second interpreter (§19.21); and Phase 131: constant bounds and repeated output, with which it also jumps a pass that prints the same lines on every pass, stating the skipped lines exactly, and a pass whose counter is compared with a variable that is not a counter (§19.22); and Phase 132: passes that print a counter, written from a template at the translated counters, long output stated in run form, and the diagnosis of a refusal — the exact shape of the growth the machine does not jump, with the Non-Random Coherence Index reported beside it as a diagnosis that decides nothing (§19.23). The revision of 12 October adds Phase 133: the owner's separate study of whether the Golay–Leech substrate is optimal, brought in — the development now proves that no 4,096-word design in 24 bits, with any decoder, decodes correctly more often than the GLM's code on the bit-flip channel, that the six-way tie's negative space and its one-sixth cap belong to the parameters, and that a seven-bit sender tag and a soft certificate are sound new stages of the carried fork, the tag resolving every one of 680,064 tied reads (§20.14). The revision of 13 October adds Phase 134: a query kind that reads a carrier, the first that reads the substrate itself, answering through the carried fork and the stages a request supplies information for and refusing an unresolved tie or a contradicted read, and a sender tag protected by a code of its own, which absorbs two flipped tag bits where the seven-bit tag absorbs none and turns every wrong answer the decoder gives on up to seven flips into a refusal (§20.15); and Phase 135: the length of a tag bounded in the development, with the seven-bit tag proved the shortest that resolves every tie and the protected tags proved the shortest built on seven bits (§20.16); and Phase 136: the connected machine's second pass, in which the operations studies had measured but no question reached — certified continued fractions, Gosper's transform, role binding, reversible-gate distance, the tag floors, the law triage — were made tools, refused English questions were given declared openings to them, and every reasoning module was made either reachable from the answering path or declared measurement-only with its reason (§19.24).

> **Positioning.** This paper is written under the Positioning section of
> [`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md), which is the one place
> it is stated: the claim is not that the lattice generates the universe, but
> that there is an exact substrate — the Golay code, the Leech lattice and the
> arithmetic on them — and that reality maps onto it with a fidelity that is
> measured against a control wherever it is asserted.

**How the figures in this paper are kept.** A figure written between
`<!--figure:…-->` markers is emitted by the code that measures it and is
rewritten by `python3 -m glm_universal.corpus --refresh`; `corpus --check`
fails if one goes stale, so those numbers cannot age. Every other number in
Parts V–VII is quoted from the study named beside it, where it is recomputed;
the figures of Parts I–IV are those of the archive studies they summarise,
and where this repository has re-measured one the re-measurement is the one
given.

---

## Abstract

This paper documents the Geometric Language Machine (GLM), a cognitive architecture built on the Universal Binary Principle (UBP) — a 24-dimensional computational arrangement constructed from the extended binary Golay code and the Leech lattice. The system rejects floating-point arithmetic entirely, operating instead with exact rational arithmetic over ℚ²⁴, and achieves deterministic, reproducible, and formally verifiable computation.

The complete chain of reasoning from first principles: how a single binary distinction forces the existence of the Golay code at length 23, how the parity extension to 24 dimensions yields the Leech lattice through a three-tiered construction ladder, and how this geometric substrate supports a layered architecture of increasing resolution — from binary parity through integer, rational, Griess algebra, and universal perspectives. Each layer boundary is a theorem, not a design choice: information lost at a boundary is exactly equivalent to new expressive power gained above it.

The system's dynamic value layer represents irrational and transcendental numbers not as static approximations but as infinite processes — deterministic Delta-Sigma feedback loops that converge on the Leech lattice. A family of thermodynamic carrier engines optimises these processes, achieving up to 60-bit precision on exotic constants while maintaining exact arithmetic throughout.

Physical calibration studies anchor the substrate to measured reality: the electromagnetic scale function maps photon wavelengths to substrate units through a linear, Hamming-weight-dependent relationship; a refractive index law emerges from the substrate's symmetry tax without empirical parameters; and dimensionless ratios connecting substrate constants to particle mass ratios achieve precisions of 0.001% to 0.03% — agreements whose evidential worth the first-principles study prices, in bits, against what an arbitrary target would have received.

Application studies demonstrate that encoding chemical elements as 24-bit data objects in the Leech lattice produces element-property correlations exceeding r = 0.90 for electronegativity and boiling point, and that spatial arithmetic operations on these encodings predict bond energies and bond orders with measurable accuracy. A machine-checked semantics on the MOG cube surface builds a complete micro-language — words with physical dimension, true sentences, connectives with measured meanings, and conversation with memory — proved in the supplied archive's own Lean development.

On that substrate this repository has built and measured the machine itself: a pure-standard-library Python package holding <!--figure:registers-->8 registers<!--/figure--> of exact carriers, answering <!--figure:query-kinds-->32 query kinds<!--/figure--> (one of which dispatches <!--figure:report-subjects-->68 report subjects<!--/figure-->) as three-column answers whose third column re-derives the second in a fresh interpreter, and refusing — with a named reason — wherever an answer would have been a guess. Its faculties are measured rather than described: an end-to-end evaluation of <!--figure:evaluation-cases-->245 CLI cases<!--/figure--> with no confidently wrong answer, 33 capability probes of which 13 locate a boundary, five benchmark suites, pre-registered probes for language, conversation, ordering, extremum, scale conversion, typed question plans, engineering languages, a Python dialect and the router that reaches all of them from one question path, and escalation ladders read over the construction ladder and the norm family. The formal layer is a Lean 4 / Mathlib development of <!--figure:lean-files-->441 Lean files<!--/figure--> and <!--figure:lean-declarations-->9,992<!--/figure--> declarations with no `sorry`, and the repository is kept by <!--figure:directive-count-->24<!--/figure--> standing rules, each enforced by an instrument.

Since Phase 72 the machine also reasons in chains. A stepwise planner composes planner questions, derives a target from givens across the formula wheels, stitches the steps nobody asked for and carries every step's three columns, so that each answered chain is re-checked step by step in a fresh interpreter; it reads units, register values through what they measure, conversions through a stated efficiency, and folds and order statistics over a column, bounding an answer exactly where the register is silent and refusing by name where no bound holds. Since Phase 88 the Python dialect can hold what the planner and the reverse surface derive, so a program's own branches and loops choose the next question put to another surface — a reach no single surface has — and the program's script re-runs every sub-answer's own script before binding its value. The retained laws of the UBP knowledge base have been read against the running substrate: a handful are absorbed as computed facts, the rest retired or refuted by measurement.

Throughout, we distinguish carefully between what is proved, what is calibrated, what is measured, what is refuted, and what remains open. The paper serves as both a technical reference and an honest accounting of a research programme that spans pure mathematics, computational physics, and artificial intelligence.

---

## Table of Contents

**Part I — Foundations**
1. [Introduction and Scope](#1-introduction-and-scope)
2. [The Universal Binary Principle: From Distinction to Substrate](#2-the-universal-binary-principle-from-distinction-to-substrate)
3. [The Golay Code and Leech Lattice: The 24-Dimensional Foundation](#3-the-golay-code-and-leech-lattice-the-24-dimensional-foundation)
4. [The Layer Stack: Resolution, Boundaries, and Escalation](#4-the-layer-stack-resolution-boundaries-and-escalation)

**Part II — Dynamic Values, Carrier Engines, and Bit Dynamics**
5. [Dynamic Value Carriers: Irrationals as Processes](#5-dynamic-value-carriers-irrationals-as-processes)
6. [The Thermodynamic Carrier Engine Series](#6-the-thermodynamic-carrier-engine-series)
7. [Bit Dynamics and Reversible Computing](#7-bit-dynamics-and-reversible-computing)
8. [Higher Lattices: Beyond 24 Dimensions](#8-higher-lattices-beyond-24-dimensions)

**Part III — Physical Calibration, Chemistry, and Applications**
9. [Physical Calibration: The Electromagnetic Scale](#9-physical-calibration-the-electromagnetic-scale)
10. [The Speed-of-Light Calibration Study](#10-the-speed-of-light-calibration-study)
11. [Chemistry Applications: Spatial Arithmetic on Elements](#11-chemistry-applications-spatial-arithmetic-on-elements)
12. [The MOG Cube: Encoding and Semantics](#12-the-mog-cube-encoding-and-semantics)
13. [The Leech Lattice Shortcut](#13-the-leech-lattice-shortcut)

**Part IV — Formal Verification and First Principles**
14. [Formal Verification: The Lean Development](#14-formal-verification-the-lean-development)
15. [First-Principles Analysis](#15-first-principles-analysis)
16. [The Projection Sub-Study: Where Seeds Enter](#16-the-projection-sub-study-where-seeds-enter)

**Part V — The Machine**
17. [Architecture: One Carrier, Three Columns, Named Refusals](#17-architecture-one-carrier-three-columns-named-refusals)
18. [Registers and Meaning](#18-registers-and-meaning) — with [18.4 The retained laws, re-read](#184-the-retained-laws-re-read)
19. [The Answer Surface: From a Row to a Plan](#19-the-answer-surface-from-a-row-to-a-plan) — with [19.1 One path to every surface](#191-one-path-to-every-surface-phase-66) [19.2 Derivation across wheels](#192-derivation-across-wheels-and-what-naive-composition-gets-wrong), [19.4 The stepwise planner](#194-the-stepwise-planner), [19.5 The loop through the planner](#195-the-loop-through-the-planner), [19.13 Symbolic parameters](#1913-symbolic-parameters-phase-98), [19.14 A register in degrees Celsius](#1914-a-register-in-degrees-celsius-phase-99), [19.15 Equations in letters past linear](#1915-equations-in-letters-past-linear-elimination-cubics-and-radicals-phases-103104-108109-112116), [19.16 Derivations with a checkable end](#1916-derivations-with-a-checkable-end-phases-106-107-118-and-119) and [19.17 Questions about the machine itself](#1917-questions-about-the-machine-itself-phase-117) and [19.19 Old-style operations, learnt as a language](#1919-old-style-operations-learnt-as-a-language-phase-125)
20. [Escalation and Ladders](#20-escalation-and-ladders) — with [20.5 Confidence and the rate](#205-confidence-and-the-rate) and [20.6 What a reading blind to the strays must conflate](#206-what-a-reading-blind-to-the-strays-must-conflate-phase-110) and [20.7 The share-carrying rungs at larger ensembles](#207-the-share-carrying-rungs-at-larger-ensembles-phase-121) and [20.8 The configuration reading](#208-the-configuration-reading-phase-122) and [20.9 The lattice round](#209-the-lattice-round-the-reading-answers-all-23-types-the-empty-norms-phase-123) and [20.10 The probe budget](#2010-the-probe-budget-a-stopping-rule-for-the-certifying-reading-phase-124)
21. [Addressing: The Geometry as an Index](#21-addressing-the-geometry-as-an-index) — with [21.2 Native words](#212-native-words-phase-71), [21.3 The declared resampling](#213-the-declared-resampling-phase-100) [21.4 Citations in Lean's scope, and what rests on what](#214-citations-in-leans-scope-and-what-rests-on-what-phase-101) and [21.5 The end of the retrieval round](#215-the-end-of-the-retrieval-round-phases-102-and-105)
22. [Measured Capability](#22-measured-capability)
23. [The Negative Results](#23-the-negative-results)

**Part VI — Method**
24. [How the Repository Keeps Itself Honest](#24-how-the-repository-keeps-itself-honest) — with [24.1 The cost of an iteration, and the order of work](#241-the-cost-of-an-iteration-and-the-order-of-work) and [24.2 A To-Do list, one checklist, and this paper kept current](#242-a-to-do-list-one-checklist-and-this-paper-kept-current-phases-111-and-119)

**Part VII — Synthesis**
25. [Synthesis: Proved, Calibrated, Measured, Refuted, Open](#25-synthesis-proved-calibrated-measured-refuted-open)
26. [Conclusion](#26-conclusion)

**Appendices** — [A: every study](#appendix-a-every-study) · [B: the Lean development by theme](#appendix-b-the-lean-development-by-theme) · [C: the supplied material, and what is still left in it](#appendix-c-the-supplied-material-and-what-is-still-left-in-it) · [D: key constants](#appendix-d-key-constants) · [E: glossary](#appendix-e-glossary)

---

## 1. Introduction and Scope

### 1.1 What This Document Is

This paper synthesises GLM development research into a single coherent narrative, and since its revision in Phase 60 it is the document that keeps track of the GLM as a *whole*. The source material comprises:

- **The supplied archive** (`source_material/GLM-main.zip`): the physical calibration studies in `light/`, the encoding experiments and the MOG cube in `data_object/`, the first-principles and projection sub-studies, the `GMHGL` scripts, the Leech-lattice shortcut, the early `glm_lean` and `glm_machine` iterations and the ARC-era loop — together with the other supplied documents in `source_material/`. Parts I–IV summarise these, and Appendix C says, item by item, where each went.
- **The machine built in this repository**: the package under `glm_universal/`, its registers, operations, instruments and tests. Part V describes it and Part VI describes the discipline it is kept under.
- **The studies** in `studies/`, each of which measures one thing against a control and records the result, positive or negative. Appendix A lists every one.
- **The formal verification** in `RequestProject/GLM/`: a single Lean 4 / Mathlib development that builds with `lake build`, has no `sorry`, and is mirrored byte-for-byte in `glm_lean/`. §14 and Appendix B describe it.

The paper is not a copy-paste compilation. Each source document is read, its core claims extracted, and the connections between studies made explicit. Where studies contradict or correct each other, the correction is recorded. Where claims are later audited and found wanting, the audit verdict is given.

### 1.2 The Central Question

The GLM project asks: **Can a computational system built entirely on exact arithmetic over a 24-dimensional geometric substrate reason about physical reality, predict measurable quantities, and support formal verification — without ever resorting to floating-point approximation?**

The Positioning section of the directives breaks that into four questions that can each be answered by running something: can language, mathematics and program text be mapped onto the Leech lattice; can the GLM *reason* with what the mapping gives it; can it be *generative*; and can it produce results that are real, accurate and checkable. §22 gives the current measured answers.

The answer, as documented across the studies assembled here, is nuanced. The substrate's mathematical structure is genuine and deep. Its layer architecture is formally verified. Its physical calibrations achieve measurable precision. The machine answers a bounded but real range of questions exactly and refuses the rest with a reason. But the gap between calibration and derivation — between fitting constants and predicting them from first principles — remains the central open problem of the physics, and the gap between *addressing* an answer and *deriving* one remains the central open problem of the machine.

### 1.3 Reading Guide

Sections 2–4 establish the mathematical foundations: the binary substrate, the Golay/Leech construction, and the layer architecture. Sections 5–8 describe the dynamic machinery: how continuous values are handled, how computation is optimised, how bit-level operations preserve information, and what lies above 24 dimensions. Sections 9–13 present the applications from the archive: physical calibration, chemistry, the MOG cube language, and the Leech shortcut. Sections 14–16 document the formal verification and the first-principles analysis. Sections 17–23 describe the machine this repository built on the substrate — its architecture, registers, operations, escalation ladders, addressing, measured capability and negative results — and §24 the method that keeps it honest. Section 25 is the single ledger; §26 concludes.

A reader who wants the coarse picture and nothing else can read the tier-0 table in [`DIGEST.md`](../DIGEST.md), which states every document's verdict in one line; this paper is the long form of that table.

---

## 2. The Universal Binary Principle: From Distinction to Substrate

### 2.1 The Starting Point

The Universal Binary Principle (UBP) begins from a single axiom: **there exists a binary distinction, and it can be toggled.** Everything else is derived.

This is not a metaphor. The first-principles sub-study (`data_object/FirstPrinciples/FINDINGS.md`) traces the logical chain rigorously:

- **FP-1 to FP-7 (Stage 0):** From "there is a distinction" → the two-element field 𝔽₂ → the state space (ℤ/2ℤ)ⁿ → the toggle group → the Hamming metric. No choices are made; these are forced by the algebra of a two-element ring. Since Phase 61 this stage is machine-checked here too (`Distinction.lean`): the toggle is the only non-trivial reversible operation on a cell (`GLM.Distinction.perm_bool_eq`), every ring with two elements is `ZMod 2` (`GLM.Distinction.two_element_ring_is_zmod_two`), and a group in which every element is its own inverse is abelian, so commutativity is derived rather than assumed (`GLM.Distinction.self_inverse_forces_comm`).

- **FP-8 to FP-12 (Stage 1):** The Hamming metric yields the `2t+1` criterion for unique decoding, the sphere-packing bound, and — the sharpest result — the fact that a *perfect* three-error-correcting binary code can exist only at lengths 7 and 23. This is verified exhaustively for all lengths from 4 to 2,000 inside the Lean kernel (`perfect_triple_length`, `Packing.lean`; the arithmetic is set out in §15 of [`GLM_Complete_Number_Theory_Evidence.md`](GLM_Complete_Number_Theory_Evidence.md)).

- **FP-13 to FP-18 (Stage 2):** Ball counting yields the sphere-packing bound. The numbers 7 and 23 are forced, not chosen. The 24 of the "24-bit OffBit" is the parity extension, proved to raise an odd minimum distance by exactly one (7 becomes 8), added for self-duality rather than derived.

### 2.2 The Architectural Commitments

The UBP enforces a strict discipline on all code that operates within it:

| Commitment | Operational Ban |
|---|---|
| No floats (`fractions.Fraction` only) | No SHA-256 hashes |
| Exact arithmetic only | No XOR (except over 𝔽₂) |
| Standard library only | No random seeds |
| Re-derived (falsifiable) facts | |

In the shipped package each of these is a standing rule with an instrument
rather than a preference (§24): no floats is directive D7, checked by parsing
every module; exclusive-or and every other operation that is not the
substrate's own are allowed only at declared sites (D9, D11); and SHA-256 is
confined to one module, `glm_universal/integrity.py`, one level above the six
core sub-packages, where it addresses integrity and never meaning (D3).

These are not preferences but structural requirements. The iteration drift study (`source_material/GLM_Iteration_Study (1).pdf`) demonstrates why: under the accumulative recurrence X_{n+1} = (p+1)/p · X_n − 1/p, a standard IEEE-754 float64 loses all semantic information by step 200 for p = 3 (absolute error ≈ 7.5 × 10¹⁰), while display-truncated floats — simulating AI tool loops — explode to 6.0 × 10¹⁹. The drift is deterministic, not statistical: floating-point "hallucinations" in iterative systems are a hardware consequence, not a model failure.

### 2.3 Three Column Thinking (TCT)

Every runtime solution in the GLM is returned as a synchronised, three-column payload:

1. **Column 1 (Language):** The chain of conceptual reasoning in plain English
2. **Column 2 (Mathematics):** The identical logical steps as exact equations over ℚ, ℤ, or 𝔽₂
3. **Column 3 (Re-Derivation Script):** A dynamically generated Python script that re-executes Column 2 in an isolated subprocess with no shared state

A solution is reported as **VERIFIED True** if and only if the independent re-derivation matches perfectly. This is not testing — it is proof-carrying computation.

---

## 3. The Golay Code and Leech Lattice: The 24-Dimensional Foundation

### 3.1 The Extended Binary Golay Code

The extended binary Golay code is a [24, 12, 8] linear code over 𝔽₂. It has 4,096 codewords, minimum Hamming distance 8, and forms a Steiner system S(5, 8, 24) — meaning any 5 coordinates are contained in exactly one codeword of weight 8 (an *octad*). There are 759 octads.

The code is self-dual: it equals its own dual under the standard inner product. This property, combined with the Steiner structure, makes it one of the most symmetric objects in combinatorics, with automorphism group the Mathieu group M₂₄ of order 244,823,040.

### 3.2 The Leech Lattice via Construction A → B → C

The Leech lattice Λ₂₄ is the unique even unimodular lattice in 24 dimensions with no roots (no vectors of norm 2). It has 196,560 minimal vectors of norm √32, and its kissing number — the number of non-overlapping unit spheres that touch a central sphere — is 196,560.

The GLM constructs Λ₂₄ from the Golay code through a three-tiered congruence ladder over ℤ²⁴ scaled by √8:

**Construction A:** Coordinates are congruent mod 2 to a Golay codeword (x ≡ c mod 2). This yields a lattice of minimal norm 16 with kissing number 48 (the shape (±4, 0²³)).

**Construction B:** Adds the mod-4 even-parity condition (Σxᵢ ≡ 0 mod 4), eliminating the (±4, 0²³) short vectors. Minimum norm rises to 32, kissing number to 98,256 (shapes (±4², 0²²) and (±2⁸) on octads).

**Construction C:** Enforces the mod-8 sum condition (Σxᵢ ≡ 4·(x₀ mod 2) mod 8) and adjoins the odd glue coset (∓3, ±1²³), reaching the complete rootless kissing number of 196,560.

Each condition is proved strictly necessary: removing any one allows short vectors to slip below the minimal norm. The construction is implemented in `substrate/leech_construct.py` and verified in `RequestProject/GLM/HigherLattices.lean`.

### 3.3 The Code-to-Lattice Correspondence

The iteration study maps the broader landscape of error-correcting codes lifted to sphere packings:

| Dimension | Code | Lattice | Kissing | Method |
|---|---|---|---|---|
| 4 | Parity [4,3,2] | D₄ | 24 | Construction A |
| 8 | Ext. Hamming [8,4,4] | E₈ (Gosset) | 240 | Construction A |
| 12 | Ternary Golay [12,6,6] | K₁₂ (Coxeter-Todd) | 756 | Construction A over 𝔽₃ |
| 16 | Reed-Muller RM(1,4) | BW₁₆ (Barnes-Wall) | 4,320 | Construction A |
| **24** | **Ext. Binary Golay [24,12,8]** | **Λ₂₄ (Leech)** | **196,560** | **A → B → C** |
| 32 | Extremal QR [32,16,8] | Q₃₂ (Quebbemann) | 146,880 | Construction A |

The Leech lattice sits at the apex of this ladder in the dimensions that matter for the GLM.

### 3.4 Complete Syndrome Decoding

The GLM replaces legacy brute-force "snapping" with complete syndrome/coset decoding over the 4,096 Golay codewords:

- **Within the packing radius (d ≤ 3):** Unique nearest-codeword recovery with absolute certainty. Proved in `GolayBoundary.lean`: `snap_unique_of_le_three`.
- **At the deep-hole boundary (d = 4):** Exactly six equidistant nearest codewords (the six tetrads of a MOG sextet). The decoder refuses arbitrary choice, marking status as `AMBIGUOUS`. Proved: `snap_ambiguous_at_four`.
- **Beyond the covering radius (d ≥ 5):** By the Steiner system S(5,8,24), a weight-5 error lies at distance 3 from the *wrong* codeword. Silence is a theorem. Status: `UNCORRECTABLE`.

The boundary is a single integer: at weight 3 the substrate's repair is truth; at weight 4 it returns incompatible answers and the question must be escalated.

The Lean proofs in `GolayBoundary.lean` are stated for **any** code of minimum distance 8, not just the Golay code. The combined theorem `snap_boundary_at_three` packages both results: for any two codewords at distance 8, (1) every pattern within distance 3 of a codeword has a unique nearest codeword, and (2) there exists a pattern at distance 4 from both. The witness construction uses `flipOn` (flipping coordinates in a subset of the difference set) with a subset of size exactly 4.

---

## 4. The Layer Stack: Resolution, Boundaries, and Escalation

### 4.1 The Abstract Theory of Layers

The information loss study (`studies/INFORMATION_LOSS_STUDY.md`) formalises the thesis that a system is true up to a point, and past that point a different system takes over. The key insight is that a **layer** is a *resolution* — a function from carriers to views:

```
structure Layer (C : Type u) where
    View     : Type v
    perceive : C → View
```

Everything else derives from `perceive`:

| Notion | Definition | Reading |
|---|---|---|
| `Indist L a b` | `L.perceive a = L.perceive b` | the layer's verdict that two carriers are the same |
| `Refines L' L` | `∀ a b, L'.Indist a b → L.Indist a b` | L' distinguishes at least as much as L |
| `Visible L P` | `∀ a b, L.Indist a b → (P a ↔ P b)` | P is a proposition the layer can state |
| `Boundary L' L` | `{(a,b) | L.Indist a b ∧ ¬ L'.Indist a b}` | what the lower layer loses |
| `capacity L` | `Fintype.card L.View` | how much the layer can hold |

### 4.2 The Three Fundamental Theorems

**Part 1 — A layer is genuinely true within its reach.** `Layer.CongruentOn.mono`: if an operation is computable at a layer's resolution on a region T, it is computable on every subregion S ⊆ T. A law's reach shrinks, never grows; inside its reach it is exactly true.

The precise content of "a law holds at a layer" is the `CongruentOn` predicate: an operation `op` is *congruent* for a layer `L` on a region `S` when replacing operands by carriers the layer cannot tell apart does not change what the layer sees of the result. The theorem `descends_iff_congruent` proves that this is *equivalent* to the existence of a function on views that computes the operation entirely in the layer's own view space. This is the formal content of the GLM's `can_multiply` flag: a layer that cannot multiply is one for which the product is not a function of what the layer sees.

**Part 2 — Loss and gain are the same event.** `Layer.boundary_nonempty_iff_new_visible`: for L' refining L,

```
(Boundary L' L).Nonempty ↔ ∃ P, Visible L' P ∧ ¬ Visible L P
```

Information lost at a boundary is exactly new expressive power. There is no loss without a gain, and no gain without a loss. The proof constructs the witnessing property explicitly: `P(a) := L'.Indist a₀ a` for a boundary pair `(a₀, a₁)` — the property "indistinguishable from a₀ at the higher layer" is visible at L' but not at L.

**Part 3 — The ascent is forced.** `Layer.exists_indist_of_capacity_lt`: a layer whose capacity is smaller than the carrier space *must* conflate two distinct carriers. Loss is not a design defect; it is forced by the dimension count. The converse is also proved: a lossless layer has capacity at least the size of the carrier space (`card_le_capacity_of_lossless`).

**The cumulative guarantee.** `Visible.mono`: every proposition visible at a coarse layer stays visible at every finer layer that refines it. Nothing true below becomes false above, so long as it was expressible below. This is the precise sense in which the tower is cumulative rather than a sequence of revolutions. Combined with the refinement chain, this means any statement the substrate can make remains statable all the way up to the universal layer.

### 4.3 The GLM's Five-Layer Stack

The shipped system implements five perspectives over ℚ²⁴:

| Layer | Perceive | Sees | Capacity |
|---|---|---|---|
| Substrate | 24 parity bits (mod 2) | one bit of parity per coordinate | 2²⁴ = 16,777,216 |
| Integer | 7 SI exponents + substrate parity | integer part + structural bits | unbounded |
| Rational | the exact carrier q ∈ ℚ²⁴ | everything | unbounded |
| Griess | carrier + an axis of the partial Norton–Sakuma 2A algebra | algebraic structure on axes | the 2A product on axes; the 196,884-dimensional Griess algebra itself is not held |
| Universal | carrier + Griess + integer | everything available | unbounded |

Resolution rises monotonically. The rational layer's view *is* the carrier, so nothing above it can gain further resolution. The chain is proved a refinement in `LayerChain.lean`: `GLM.Info.glmChain_refines_of_le`. The specific refinement theorems for each step are:
- `glmIntegerLayer_refines_glmSubstrateLayer` — integer refines substrate
- `glmRationalLayer_refines_glmIntegerLayer` — rational refines integer
- `glmGriessLayer_refines_glmRationalLayer` — Griess refines rational
- `glmUniversalLayer_refines_glmGriessLayer` — universal refines Griess

The rational layer is proved lossless (`glmRationalLayer_lossless`), and the Griess and universal layers inherit losslessness via `cumulative_lossless_left`. The cumulative construction (`Cumulative.lean`) ensures that the integer layer is the **coarsest** reading that keeps both the substrate parity and the SI7 exponents (`glmIntegerLayer_least`): widening adds no resolution beyond what the two views already had.

### 4.4 The Refinement Defect and Its Repair

An earlier version of the integer layer read only the seven SI exponents, discarding the substrate's parity view. This created a refinement hole: the substrate separated a unit-on-coordinate-10 from the vacuum, but the integer layer conflated them. Escalating from substrate to integer *destroyed* a distinction the lower layer already had.

The fix was to **widen** the integer layer rather than narrow the substrate — the choice the project's own account of a cumulative ascent commits to. The shipped `LAYER_INTEGER` carries `substrate_bits` and `hamming_weight` beside the seven `exponents_SI7`. The rejected narrow reading is retained as `LAYER_INTEGER_RAW` to measure the cost: at register scale, the narrow reading conflates 11,176 pairs the substrate already separates.

The defect and its repair are proved as theorems on the real 24-coordinate carriers in `LayerChain.lean`:
- `si7_conflates_unitOutside` — the raw SI7 reading conflates the vacuum and a unit on coordinate 10
- `glmSi7Layer_not_refines_glmSubstrateLayer` — the defect, as a theorem: the raw reading does not refine the substrate
- `glmIntegerLayer_separates_unitOutside` — the repair: the cumulative integer layer separates the same pair
- `boundary_glmIntegerLayer_glmSubstrateLayer_nonempty` — the repair is genuine: the boundary still exists after widening

### 4.5 Escalation at Register Scale

The escalation study (`studies/ESCALATION_STUDY.md`) tests the layer stack on the machine's own data — one carrier per named object of every shipped register:

| Register | Entries |
|---|---|
| Physics | 726 |
| Chemistry | 118 |
| Molecules | 51 |
| Mathematics | 22 |
| Harmonics | 28 |
| Lexicon | 149 |
| **Total** | **1,094** |

Results:

| Layer | Resolves | Loses | Largest Class |
|---|---|---|---|
| Substrate | 469 / 1,094 | 625 | 142 |
| Integer | 598 / 1,094 | 496 | 118 |
| Rational | 811 / 1,094 | 283 | 78 |
| Griess | 811 / 1,094 | 283 | 78 |
| Universal | 811 / 1,094 | 283 | 78 |

The audit covers six of the eight registers (the spatial and economics registers are not in it). The ceiling is 811 distinct carriers under 1,094 named entries. The 283 unreachable entries are almost entirely in physics — 78 are dimensionless ratios (albedo, absorptance, etc.) that share identical 24-coordinate encodings because the register carries no coordinate for *provenance*. The escalation mechanism has nothing left to offer here; a seventh coordinate, not a sixth layer, is what would help.

### 4.6 The Dyadic Tower: An Infinite Ladder

The information loss study exhibits an explicit infinite tower: the *dyadic layers*, where layer n perceives a rational q as ⌊q · 2ⁿ⌋ — resolution 2⁻ⁿ. Three theorems establish its properties:

- **Cumulative:** Every layer refines every layer below it (`dyadic_refines_succ`)
- **Strictly increasing:** Every step has a non-empty boundary (`dyadic_boundary_nonempty`)
- **Exhaustive:** Any two distinct carriers are told apart at some finite level (`dyadic_separates`)

The witness pair at each level n is explicitly constructed in `Tower.lean`: 0 and (2^(n+1))⁻¹ are conflated at level n and separated at level n+1 (`dyadic_witness`). The theorem `dyadic_not_lossless` proves no layer of the tower is lossless.

The concrete three-layer stack (`Stack.lean`) demonstrates escalation on explicit examples:
- `escalate_zero_one`: 0 and 1 are separated at the substrate layer (parity differs)
- `escalate_zero_two`: 0 and 2 require the integer layer (same parity, different integer part)
- `escalate_zero_half`: 0 and 1/2 require the rational layer (both lower layers blind to the fractional part)

The GLM's digit stack (multi-MOG-cube) is the operational form of this tower: plane k is the k-th binary digit, which is the layer that perceives q as ⌊q · 2ᵏ⌋. The stack has no ceiling.

### 4.7 Operational Boundaries: Where Laws Stop Being True

The layer stack's most powerful property is not just that layers see less, but that *laws* stop being computable at certain layers.

**Addition on integer carriers.** On the region of integer-valued carriers `{q | ∃ k : ℤ, q = k}`, addition descends to both the substrate and integer layers (`substrate_congruent_on_integerCarriers`, `integer_congruent_on_integerCarriers`). Within its reach, the substrate is exactly right about addition.

**Addition on all rationals.** Once fractional carriers appear, the same law fails. The witness is a half: `⌊1/2⌋ + ⌊1/2⌋ = 0` but `⌊1/2 + 1/2⌋ = 1`. The substrate and integer layers take the integer part first, and integer-part does not commute with addition. Theorem `substrate_not_congruent_on_univ`: addition does not descend to the substrate on all of ℚ. Theorem `integer_addition_does_not_descend`: no function on integer views can reproduce addition of rational carriers — it is not merely inaccurate but *ill-defined*.

**The rational layer takes over.** `rational_congruent_on_univ`: at the rational layer, addition descends everywhere. `rational_addition_descends`: an explicit function on views exists. The same law, `a + b`, is exactly true at the substrate on integer carriers, ill-defined at the substrate on rational carriers, and exactly true again one layer up. The truth did not change; the domain of definition did.

**The concrete measurement.** On the region `{0, 1/2, 1, 2}` — four carriers chosen to exercise each handoff — the three lowest layers resolve 2, 3, and 4 classes respectively:

| Layer | Resolves | Loses | Boundary witness |
|---|---|---|---|
| Substrate | 2 (even/odd) | 2 | 0 and 2: same parity, different integer part |
| Integer | 3 (integer parts 0,1,2) | 1 | 0 and 1/2: same integer part |
| Rational | 4 (all distinct) | 0 | nothing left to lose |

The escalation examples from `Stack.lean` make this concrete:
- `escalate_zero_one`: 0 and 1 are separated at the substrate layer (parity differs) — no escalation needed
- `escalate_zero_two`: 0 and 2 require the integer layer (same parity, different integer part)
- `escalate_zero_half`: 0 and 1/2 require the rational layer (both lower layers blind to the fractional part)

### 4.8 The TAX Conservation Law

On binary carriers, the symmetry tax satisfies an exact conservation law:

```
TAX(a ⊕ b) + 2 · TAX(a ∧ b) = TAX(a) + TAX(b)
```

where TAX(v) = HW(v) · Y + ‖v‖²/8, with Y = 1/(π + 2/π) ≈ 0.2647.

This is proved from |s Δ t| + 2|s ∩ t| = |s| + |t| on supports (`card_symmDiff_add_two_mul_card_inter` in `TaxConservation.lean`). The support identities `support_bxor` (symmetric difference) and `support_band` (intersection) connect the bitwise operations to set operations. On binary carriers, TAX simplifies to `(#(support a) : ℝ) × Q` where Q = Y + 1/8 (`tax_ofBits`), so the conservation law reduces to the set-theoretic identity.

Raise the carriers from bits to naturals, keeping bitwise XOR and AND, and it fails irreparably. The witness: `w1 = (1)` and `w2 = (2)`, where `1 XOR 2 = 3` and `1 AND 2 = 0`. The left side gives `TAX(3) = Y + 9/8`; the right side gives `TAX(1) + TAX(2) - 2·TAX(0) = Y + 1/8 + Y + 4/8 = 2Y + 5/8`. These are equal iff `Y = 1/2`. Theorem `tax_conservation_at_integer_layer_iff`: conservation for this single pair holds *iff* Y = 1/2 — which is false, since `Y_lt_half` gives Y = 1/(π + 2/π) < 1/2. The boundary is sharp, not gradual: the only value of the GLM's own constant that would save the law is one the constant does not have.

The four coherence regimes are established in `Constants.lean` with exact tax boundaries:

| Regime | NRCI Bound | TAX Bound (proved) |
|---|---|---|
| OnBit | ≥ 0.8 | TAX ≤ 5/2 |
| Coherent | ≥ 0.5 | 5/2 < TAX ≤ 10 |
| Transitional | ≥ 0.3 | 10 < TAX ≤ 70/3 |
| Subcoherent | < 0.3 | TAX > 70/3 |

The vacuum is proved to be OnBit (`regime_zero`). Additional proved properties: Y > 1/4 (`Y_gt_quarter`), Q < 1 (`Q_lt_one`), NRCI is strictly decreasing in TAX (`nrci_lt_nrci_of_tax_lt`), perfect coherence is exactly the vacuum (`nrci_eq_one_iff`), and the zero carrier is the unique carrier of zero tax (`tax_eq_zero_iff`).
# Part II: Dynamic Values, Carrier Engines, and Bit Dynamics

## 5. Dynamic Value Carriers: Irrationals as Processes

### 5.1 The Problem of Continuous Values

A GLM carrier is a 24-tuple of exact rationals (q₀, q₁, ..., q₂₃) ∈ ℚ²⁴. This is a finite point-set carrying finite information. The cardinal geometry study (`source_material/cardinal_geometry_synthesis.md`) proves the wall: **no finite carrier can hold an irrational value.** Natural number addition is disjoint union of point-sets; multiplication is Cartesian product; signed integers emerge via the Grothendieck construction. But √2 cannot be reached by any finite construction of this kind.

The UBP's answer is not to approximate but to **represent irrationals as infinite processes** — limit-converging trajectories that participate in infinite structures without ever being stored statically.

### 5.2 The Delta-Sigma Modulator

The dynamic carrier wiggles around a target x* ∈ [0, 1] using a deterministic error feedback loop:

1. At step n, the error accumulator integrates: e[n] = e[n-1] + (x* − y[n-1])
2. The quantiser (the Golay snap function) forces the value back to the nearest discrete lattice state: y[n] = snap(e[n])
3. The running average (1/N)Σy[n] converges to the target at rate O(1/N), recovering exactly log₂(N+1) bits of precision

This is not an approximation scheme — it is a *representation*. The number is defined by its converging process, not by any finite truncation.

### 5.3 The Wobble as Computation: Beyond Representation

The noise experiment (`studies/NOISE_EXPERIMENT_STUDY.md`) demonstrates that the Delta-Sigma trajectory can do more than represent values — it can *compute*. The key results, all proved in `Cascade.lean` and `Feedback.lean`:

**A loop can chase a signal, not just a constant.** The three core theorems (`mState_mem_Ico`, `mSum_eq`, `mAverage_error_le`) hold for an arbitrary input sequence `u : ℕ → ℝ`, not just a fixed target. The accumulator stays in [0, 1) for *every* input, and the bits track the input's running mean to 1/N. Measured on `square(4, 1/8) + triangle(6, 1/6)` about 1/2 — two tones of different periods beating with period 12 — after 128 ticks: error = 7/1152 ≤ 1/128. The homeostasis does not depend on the target standing still.

**Closed orbits are decidable.** If the input is P-periodic and its sum over one period is a whole number, the accumulator is empty at the end of every period, so state and bits are exactly P-periodic (`mState_periodic`). Whether a wobble settles is a decidable question about the input, answered by deciding rather than by running and looking.

**Cascaded loops buy an order.** The cascade (MASH 1-1) feeds stage one's error into a second loop and recombines the outputs. The identity `casOut_error` shows the instantaneous error becomes a *second* difference of a bounded sequence. Each stage buys one order of convergence.

**Error feedback through a matrix.** `Feedback.lean` generalises the loop to a rational matrix, proving that the state stays bounded and the output tracks the input's running mean at rate ρ/N where ρ depends on the matrix's spectral radius.

### 5.4 The Three Containers of a Constant

Under the GLM, a number is not defined by its rounded decimal digits but by three active containers:

**The Algorithmic Container:** The rational generator and its exact step-complexity cost. Algebraic irrationals (Babylonian/Heron's method) converge quadratically — √2 reaches 50 bits in exactly 5 steps. Transcendental constants converge geometrically — π (Machin's arctangent series) reaches 50 bits in 9 steps at ≈ 2.32 bits/step. Exotic constants like Liouville's number reach 50 bits in 3 steps, while algorithmically random constants (Chaitin Ω surrogate) reveal exactly 1 bit per step and fail to reach 50 bits within 30 steps.

**The Temporal Container (Wobble Signature):** Running each target through a 10,000-step first-order Delta-Sigma modulator produces a unique "vibrational signature":

| Constant | Fractional Target | Wobble Entropy | Autocorrelation (lag 1) | Mean Run Length |
|---|---|---|---|---|
| Ω Surrogate | 0.567143 | 0.980 | −0.671 | 1.20 |
| √2 − 1 | 0.414214 | 0.979 | −0.657 | 1.21 |
| φ − 1 | 0.618034 | 0.959 | −0.528 | 1.31 |
| 1/3 Baseline | 0.333333 | 0.918 | −0.333 | 1.50 |
| e − 2 | 0.718282 | 0.858 | −0.127 | 1.77 |
| π − 3 | 0.141593 | 0.588 | +0.434 | 3.53 |
| Liouville | 0.110001 | 0.500 | +0.560 | 4.55 |
| α (fine-structure) | 0.007297 | 0.062 | −0.007 | 68.49 |
| e^π − π | 0.999100 | 0.011 | −0.001 | 500.00 |

Algebraic irrationals produce highly structured Sturmian word sequences with strong negative autocorrelation at lag 1, indicating rapid quasiperiodic alternation. The fine-structure constant's fractional part produces near-maximum run lengths (137), a signature of extreme structural regularity.

**The Geometric Container (Hull Certificate):** Projecting each constant into a 24-dimensional target vector and testing containment against 150 Leech minimal vectors reveals a sharp boundary. Leech minimal vectors have fixed norm √32 ≈ 5.66. Only Liouville's constant sits inside the hull (norm 0.56, margin −5.38). All other constants scale far beyond the packing boundary (√2: norm 7.16; π: norm 15.92; e: norm 13.77). The system generates an exact separating linear functional — a mathematical proof that no quantiser rule can ever converge to these targets on the substrate from within the hull.

### 5.5 The Digit Stack as the Dyadic Tower

The GLM's multi-MOG-cube (digit stack) is the operational form of the information loss study's dyadic tower. Each plane k is the k-th binary digit — the layer that perceives q as ⌊q · 2ᵏ⌋. The full stack of planes represents the exact rational value. The stack is infinite in principle: any rational can be stacked to arbitrary depth, and the mechanism has no ceiling.

### 5.6 How the GLM Works with Infinite Values

The cardinal geometry study proves that bare point-sets in ℝ³ can only hold non-negative, finite information. Natural number addition is disjoint union; multiplication is Cartesian product; signed integers emerge via the Grothendieck construction (a pair (P, Q) of non-negative point-sets, value = |P| − |Q|, sign emerging from which stockpile survives annihilation). But irrational numbers cannot be reached by any finite construction of this kind.

The GLM's carriers are not bare point-sets — they are *anchored* to infinite structures:

| Structure | Finite or Infinite? | What the Carrier's Participation Gives |
|---|---|---|
| Leech lattice Λ₂₄ | Infinite | Nearest lattice point, class, norm², is_2a_axis — one of 98,280 type-2 classes |
| Golay code [24,12,8] | Finite (4,096 words) | Plane-0 mask, Golay alignment, facet signature, Steiner system S(5,8,24) |
| Griess algebra V₂ | Finite (196,884 dims) | Projection onto a 2A axis, Griess norm, product with other carriers |
| Moonshine module V^♮ | Infinite | Grade (which Vₙ it lives in) — j-function coefficient |
| Dyadic tower (digit stack) | Infinite | Resolution at each depth — each plane is one layer of the tower |

**Irrationals as limits of the dyadic tower.** √2 cannot be any finite plane stack. But the *sequence* of plane stacks converges to it:

```
depth 1: ⌊√2 · 2¹⌋ = 2      → carrier ≈ 1.0
depth 2: ⌊√2 · 2²⌋ = 5      → carrier ≈ 1.25
depth 3: ⌊√2 · 2³⌋ = 11     → carrier ≈ 1.375
depth 4: ⌊√2 · 2⁴⌋ = 22     → carrier ≈ 1.375
depth 5: ⌊√2 · 2⁵⌋ = 45     → carrier ≈ 1.40625
```

The GLM doesn't store the limit; it stores the *process* (the stack mechanism). Each depth is a finite carrier; the sequence of depths IS the irrational.

**The Griess product as a non-associative tower.** *(A caution, from Phase 63, item E2: the runtime holds a partial Norton–Sakuma 2A axial algebra, meaning the product on axes, and not the Griess algebra. So the tower below describes the Griess algebra, not anything the runtime can climb yet.)* The Griess algebra's non-associativity — (a·b)·c ≠ a·(b·c) — generates an infinite tower of higher products:
- Level 1: the bilinear product a·b (the Sakuma relation)
- Level 2: the trilinear form ⟨u·v, w⟩ (operational since v0.5.3)
- Level 3: the quadrilinear form ⟨(u·v)·w, x⟩ (not yet computed)
- Level ∞: the vertex operator Y(u, z) = Σ uₙz⁻ⁿ⁻¹ (the VOA state-field map)

Each level is a *new operation* that the previous level cannot express — the information loss study's "boundary = new expressive power" in action.

**The Moonshine module as an infinite q-series.** V^♮ = V₀ ⊕ V₁ ⊕ V₂ ⊕ ... with graded dimensions 1, 0, 196884, 21493760, .... Each Vₙ is finite, but the series is infinite. The GLM has the first 11 coefficients (v0.6.0). The infinite lives in the fact that the series never terminates.

The cardinal geometry synthesis states this precisely: "The carrier (outside) is finite. The relationships (inside) are infinite." The carrier is a finite projection of an infinite structure. The digit stack is the bridge between them.

---

## 6. The Thermodynamic Carrier Engine Series

### 6.1 The Thermo-Dynamic Carrier Engine (TDCE)

To optimise the execution of Delta-Sigma loops, the GLM models computation as a physical, thermodynamic system. The baseline TDCE routes continuous targets through a four-stage mechanical analogue:

1. **Stage 1 — Delta-Sigma Accumulator:** An exact rational integrator capturing residual error displacement
2. **Stage 2 — Modular Escapements:** A 5-bit structural parity filter (residues at mod 2, 4, 8, 144, 256) representing the physical rings of the MOG, the Construction ladder, and the digit stack byte
3. **Stage 3 — Leech Lattice Snap:** Projects the coordinate vector to Λ₂₄, calculating local thermodynamic strain as TAX = d²/32
4. **Stage 4 — Escalation Trip-Lever:** Lifts the processing plane to a higher dimension when local strain overflows capacity

The TDCE achieves full 60-bit precision on exotic constants (Champernowne, Ω surrogate) where the naive baseline stalls at 21–22 bits — a 2.7× improvement. However, it is approximately 22× more expensive in integer arithmetic operations.

### 6.2 The Optimisation Stack

Three advanced stages resolve the TDCE's computational overhead:

**Radiator (Cooling):** A periodic heat-sink that bleeds off accumulated TAX strain every N steps, preventing premature escalation events. This reduces the TAX on a π run by 15,000×.

**Multi-Fuel (Parallel Generators):** Runs two distinct generators in parallel (e.g., Newton's method and continued fractions for √2) and dynamically swaps to the faster-converging path at each tick, utilising cached trajectories.

**Turbocharger (Adaptive Snapping):** Adapts the snapping strategy on the fly based on current strain:
- *Tight snap* (|e| < 1): evaluates the local space
- *Relaxed snap* (1 ≤ |e| < 4): evaluates a coarser grid
- *Skip snap* (|e| ≥ 4): bypasses search entirely, preserving CPU cycles

### 6.3 The Optimal Engine and Gearbox

The culmination integrates all six stages under a runtime **Gearbox Classifier** that identifies the incoming target's class (Rational, Algebraic, Transcendental, or Exotic) and shifts configurations dynamically. The Optimal Engine achieves **100% TCT verification** — all 15 complex workloads (including π + e and √2 × φ) pass independent re-derivation in a fresh subprocess, with 10 of 15 reaching full 60-bit precision.

### 6.4 The Refractive-Index Law

The engine series produces a concrete physical prediction. A region whose states carry TAX T needs 24 + T ticks per cell, yielding:

```
v(T) = 27c / (24 + T)       n(T) = (24 + T) / 27
```

Causality forces the vacuum TAX to be the minimum of the tax spectrum. On the Golay layer, the octads uniquely minimise the codeword tax at 8Y + 1 = 3.1174, giving the "24 bits + 3 TAX = 27 ticks" structure.

The law is falsifiable: if TAX is bounded by 24, then n ≤ 16/9 = 1.778. Water (T = 11.99), glass (T = 17.0), and sapphire (T = 23.7) satisfy this; diamond (T = 41.3) does not. This is the concrete experimental content of the idea.

---

## 7. Bit Dynamics and Reversible Computing

### 7.1 Standard Binary vs. Gray Code

Standard binary counting creates high-amplitude "transition cliffs" where multiple bits roll over simultaneously (e.g., 011 → 100). This generates massive local noise. The bit reversibility study compares standard binary against Binary Reflected Gray Code (BRGC) over 10,000 steps:

| Metric | Standard Binary | BRGC (Gray) | Ratio |
|---|---|---|---|
| Mean transitions per step | 1.9946 bits | 1.0000 bit | 1.99× reduction |
| Max transition cliff | 11 bits | 1 bit | 11× reduction |
| Transition Shannon Entropy | 1.9939 bits/symbol | 0.0000 bits/symbol | Complete collapse |
| Cumulative Symmetry TAX | 7,791.56 units | 3,896.75 units | ≈ 2:1 |

BRGC guarantees exactly one bit flip per step (`gray_step`: consecutive Gray codes differ by a power of two, proved in `Reversible.lean`), and zero transition entropy. **Correction:** The claim that Gray "dissipates exactly half" is **false at every finite width**. The sharp statement, proved as `gray_two_mul_eq`, is `2 * grayCycleFlips w = binaryCycleFlips w + 2`: Gray costs one step more than half, and exactly half only in the limit. The theorem `gray_not_exactly_half` confirms this for all finite w. It remains the mathematically optimal read channel.

### 7.2 Logically Reversible Gates

Classical logic gates (AND, XOR) are lossy, permanently erasing state information and dissipating a minimum of kT ln 2 of heat under Landauer's Principle. The GLM enforces reversibility by partitioning the 24-coordinate MOG frame into eight vertical 3-bit sub-registers and running bijective, self-inverse gates:

- **Toffoli Gate (CCNOT):** [c₁, c₂, c₃] ↦ [c₁, c₂, c₃ ⊕ (c₁ ∧ c₂)] — proved involutive (`toffoli_involutive`, verified by `decide`) and bijective (`toffoli_bijective`)
- **Fredkin Gate (CSWAP):** [c₁, c₂, c₃] ↦ [c₁, c₃, c₂] if c₁ = 1 — proved involutive (`fredkin_involutive`) and bijective (`fredkin_bijective`)

**Important detail from the Lean proofs:** The composition `round = fredkin ∘ toffoli` is **not** an involution (`round_not_involutive`). Instead, it has order 3: `round³ = id` (`round_cubed`). This means a run of rounds must be undone by the inverse round (`roundInv = toffoli ∘ fredkin`), not by repeating itself. The inverse satisfies `roundInv ∘ round = id` and `round ∘ roundInv = id` (both proved). The 100-operation test runs forward rounds then inverse rounds, returning a final Hamming distance of **exactly 0** — byte-identical starting state. The Refined NRCI and Golay syndrome weight are perfectly conserved throughout.

### 7.3 Topological Defect (Soliton) Storage

Information can be encoded as topological defects — solitons or phase kinks — propagating along 1D cyclic lattice strings rather than as static coordinates:

- **Kink definition:** A boundary where adjacent coordinates differ (vᵢ ≠ vᵢ₊₁, with cyclic wrap)
- **Conservation:** Across 20 random vectors, the kink count is perfectly conserved (20/20 PASS) under 9 cyclic rotations (shifts of 1, 3, 5, 7, 11, 13, 17, 19, and 23 coordinates)
- **Soliton injection:** A single coordinate bit flip moves the kink count by an even amount in `{-2, 0, +2}`. **Correction:** The claim of "exactly ±2" is too strong. The Lean theorem `kinks_flip_le` proves `kinks(flipAt v j) ≤ kinks(v) + 2`, and `le_kinks_flip` proves the reverse bound. The theorem `kinks_flip_unchanged` exhibits a concrete case (on `0001`, flipping coordinate 0) where a flip changes nothing at all — it destroys one kink and creates another. The theorem `kinks_flip_drops_two` exhibits the case where the count drops by 2. The kink count is always even (`kinks_even`), so the change is always even, but it can be zero.

This makes the represented meaning immune to coordinate-level rotational noise — the kink count is a topological invariant under rotation (`kinks_rotate`), and it is always even.

### 7.4 Persistent Homology of Perturbations

Mapping birth/death times of topological features (loops, voids, cavities) around lattice perturbations on persistence diagrams clusters 100 random carriers (50 physics, 50 chemistry) into their correct semantic domains with **100% classification accuracy**. The topological signature of a carrier is sufficient to determine its domain without reading its raw coordinates.

---

## 8. Higher Lattices: Beyond 24 Dimensions

### 8.1 The Question

Everything spatial in the GLM lives in 24 dimensions. The higher-lattice study (`studies/HIGHER_LATTICE_STUDY.md`) asks: what is above it, and is anything up there useful?

### 8.2 The 32-Dimensional Barnes-Wall Lattice

Construction A over a binary code always contains 2eᵢ (norm 2), so a single-level binary lift can never have minimum 4 in 32 dimensions. The fix is a *two-level* lift — Construction D — over a nested pair of Reed-Muller codes RM(1,5) ⊂ RM(3,5):

```
x = 4a + 2b + c     c ∈ RM(1,5),  b ∈ RM(3,5),  a ∈ ℤ³²
```

The minimum is 16 (extremal for dimension 32), the kissing number is 146,880, and the lattice is unimodular.

**What 32 dimensions buy:** A Leech address is flat — the mod-2/mod-4/mod-8 sieve is a membership test that cannot be decomposed into usable resolutions. Construction D is different: its three levels are genuinely nested lattices, each an honest quotient of the next:

```
4ℤ³²  <  4ℤ³² + 2·RM(3,5)  <  4ℤ³² + 2·RM(3,5) + RM(1,5)
```

Truncating to the first k levels gives exactly the nearest point of the k-th nested lattice. This provides **three usable resolutions** where Λ₂₄ provides one — a coarse address that is usable on its own and refinable later.

### 8.3 The 48-Dimensional Ternary Lattice

Binary runs out at 48 dimensions. The fix: move to 𝔽₃. The Pless symmetry code C(23), generated by [I₂₄ | S] with S the bordered Jacobsthal matrix of the prime 23, is self-dual and doubly even with minimum distance 15.

A four-step ladder produces an even unimodular lattice with minimum 6 (extremal for dimension 48) and centre density exactly (3/2)²⁴ — approximately **16,834 times** more dense per unit cell than the Leech lattice. This number is the whole motivation for the climb, and it is an exact rational.

The cost: no Golay code, no MOG, no octads — an 𝔽₃ code and a neighbour step instead. The binary picture is abandoned entirely.

### 8.4 Delta-Sigma Against a Shell

The Delta-Sigma machinery always emits from a small alphabet. What happens when the alphabet is 196,560 points on a sphere?

**Rule 1 — Nearest, over the whole lattice:** With a quantiser of covering radius ρ, the running mean tracks any target at ρ/N. The Leech lattice covers, so nothing is out of reach. Measured: error |mean − t|² = 1/9 ≤ bound 1/9.

**Rule 2 — Matched, over one shell:** Emit the shell point the accumulator points at hardest (the argmax of the support function). The replacement for a covering radius is a *margin* μ: the support function beats the target by μ‖s‖ in every direction. Then the accumulator never leaves the ball of radius D²/(2μ) + D, and the error falls as B/N. Measured: error falls as 1/N, accumulator is bounded while N grows.

**The wall:** For a target outside the hull (5e₀), the support function h(e₀) = 4 < ⟨e₀, t⟩ = 5. This is a one-line exact separating certificate that no rule emitting from the shell can ever reach the target. The accumulator grows linearly at exactly the predicted rate of 1 per tick.

**Temperature without randomness:** The hard snap is replaced with a temperature-weighted Gibbs ensemble among candidates, realised not by sampling but by the same error-feedback accumulator. The trajectory *is* the distribution: visit frequencies converge to Gibbs weights at rate (m−1)/N. At t = 1 the frequencies are exactly uniform; as t rises the ensemble concentrates on the nearest candidate.
# Part III: Physical Calibration, Chemistry, and Applications

## 9. Physical Calibration: The Electromagnetic Scale

### 9.1 The Scale Function

The UBP substrate does not have a single scale number — it has a scale **function** that maps each photon's wavelength (continuous) through its Hamming weight class (discrete) to a substrate-unit-to-meters conversion. The EM calibration study (`light/EM_calibration_1/`) establishes:

```
S(λ, HW) = λ / [HW × (Y + 1/8)]

where Y = 1/(π + 2/π) ≈ 0.2647

  HW=8:   S = λ / 3.1174   (gamma/X-ray/EUV regime)
  HW=12:  S = λ / 4.6761   (optical/IR/microwave regime)
  HW=16:  S = λ / 6.2348   (radio/ELF regime)
```

This is not curve-fit. It is derived from the substrate's definition: the symmetry tax of a Golay codeword of weight w is TAX = w × (Y + 1/8), and the scale factor converts substrate units to real meters through this tax.

### 9.2 Five Confirmation Tests

**Test 1 — Linearity (EXACT):** Within each HW class, S = k × λ is confirmed to machine precision. S/λ = 1/TAX_HW is exactly constant for all photons in each class. This is a mathematical identity.

**Test 2 — Scale constants derived:**
- HW=8: k = 0.3208 (1 substrate unit = λ/3.12 meters)
- HW=12: k = 0.2139 (1 substrate unit = λ/4.68 meters)
- HW=16: k = 0.1604 (1 substrate unit = λ/6.23 meters)

**Test 3 — Invertibility:** The scale is invertible for HW=16 (radio/ELF), where codeword_index correlates with log₂(f) at r = −0.71. For HW=8 and HW=12, the encoding saturates and the scale is not invertible from substrate alone.

**Test 4 — Continuous within HW=16:** The radio/ELF regime has a continuous scale within the HW class — 7 of 8 photons have distinct codewords, and the codeword index tracks log₂(f). This means for radio frequencies, the substrate has a continuous (not just discrete) scale.

**Test 5 — Anchor validation:** The 190 kJ/mol anchor matches three visible-light photons (HeNe at 188.98 kJ/mol, Na D2 at 203.08, H-alpha at 182.28) — all in the regime where visible photon energy (~200 kJ/mol) matches chemical bond energies, explaining why visible light drives photochemistry.

### 9.3 What the GLM Can Do with EM Data

For any encoded EM photon, the GLM can:
1. Determine HW class → regime (gamma / optical / radio)
2. Look up the scale constant k = 1/TAX_HW
3. Compute the scale S = k × λ → meters per substrate unit
4. For HW=16 (radio): use codeword_index to estimate λ from substrate alone
5. For HW=8, 12: the scale is discrete (3 levels) but linear within each level

---

## 10. The Speed-of-Light Calibration Study

### 10.1 The Chain

The lightspeed study (`light/aristotle_01/`) constructs a chain from chemistry data through quantum mechanics to a cell length:

1. **Work energy:** E₁(κ) = κ/N_A, where κ = 190 kJ/mol (fitted from 114 element pairs)
2. **Tick:** τ(κ) = h/E₁(κ) = h·N_A/κ — the Planck-Einstein period of a quantum of energy E₁
3. **Tick budget:** ν(T) = 24 + T (24 bit-shifts plus T ticks of TAX overhead)
4. **Cell duration:** T_cell = ν(T)·τ
5. **Cell length:** ℓ_cell = c · T_cell = (24+T)·c·h·N_A/κ

At κ = 190 kJ/mol, the one-work-unit photon is red visible light (λ₁ = 629.6 nm), and the cell is 27 of its wavelengths: ℓ_cell = 17.0 μm.

### 10.2 What Is Proved and What Is Not

The study's headline claim — "the speed of light is not an input constant, it's an output" — is **false**. Theorem 2 (circularity): ℓ_cell/T_cell = c identically, for every κ and every tick budget. A quantity returned unchanged whatever the inputs were is not being predicted.

Theorem 3 (dimensional no-go): there are no integers a, b with a·(1,2,−1) + b·(1,2,−2) = (0,1,−1). An action and an energy determine a time, not a speed. The chain would become a genuine derivation of c if and only if the substrate predicted ℓ_cell independently of c. It does not.

**What survives:** The refractive-index law n(T) = (24+T)/27 contains no κ, no h, no N_A, no c — it is purely a statement about the substrate's tick accounting, and it is falsifiable. Causality forces T₀ to be the minimum TAX (Theorem 6), and on the Golay layer the octads uniquely minimise the codeword tax at 8Y + 1 = 3.1174 (Theorem 8).

### 10.3 The Alignment Points

Re-measured with exact rational arithmetic and machine-checked in Lean:

| Point | Formula | Value | Target | Relative Error |
|---|---|---|---|---|
| P2 | 169/WOBBLE | 206.708 | 206.768 | 0.02938% |
| P7 | 220 − 83 + L | 137.063 | 137.036 | 0.01962% |
| P8 | 1836 + 2L_s | 1836.152 | 1836.153 | 0.0000374% |
| P4 | Y²·WOBBLE·24⁴·29⁴·hΔν_Cs/c² | 9.109×10⁻³¹ kg | 9.109×10⁻³¹ | 0.00919% |

**Corrections to the original synthesis:**
- P4's residual is 0.00919%, not 0.007% as originally quoted
- P6 (MONAD/13 = 1 + L) is a tautology — it is the definition of L rewritten
- P5 holds on the Golay layer only; among Leech minimal vectors, class A (∓4², 0²²) has lower tax than octads

### 10.4 The Honest Statement

The substrate supplies dimensionless numbers; the SI supplies the dimensions. Every alignment point has the form: measured quantity ≈ (dimensionless substrate number) × (SI-defined unit). The lightspeed chain is a *calibration*, not a derivation, and it is only as good as the 190 kJ/mol fit.

### 10.5 The Archive's Twenty-Phase Audit

Before the Lean audit above, the archive's own twenty-phase audit
(`light/reports/`, with its floating-point scripts in `light/scripts/` and its
synthesis in `light/reports/LIGHTSPEED_STUDY_SYNTHESIS.md`) had already closed
four routes, and they are recorded here so that nobody reopens them. The
figures are the archive's and are not re-run here.

- **The direct c-formula is numerology.** Its false-positive rate against random integers was 39 %: random targets were matched about as well as `c`.
- **The dimensional anchors carry no substrate structure.** The caesium frequency Δν_Cs = 9,192,631,770 Hz has the prime factor 44,351, which no substrate count produces, and the gravitational constant fails the null model.
- **The gravitational coupling fit has the signature of numerology.** The formula for α_G works with the archive's approximate π and fails with the true π: the approximation error was cancelling the formula's error.
- **The muon pattern does not generalise.** `169/WOBBLE` for m_μ/m_e has no analogue for m_τ/m_e.

What the audit kept — the charge anchor, the octad as the minimum-tax photon, the two mass formulas and their shared scale — is the calibrated core of §10.3 and §25.2, re-measured here with exact arithmetic.

---

## 11. Chemistry Applications: Spatial Arithmetic on Elements

### 11.1 The Encoding

The encoding experiment (`data_object/encoding_definition_attempt_04.08.26/`) tests whether 118 chemical elements can be encoded as 24-bit data objects in the Leech lattice, and whether spatial arithmetic operations on these encodings predict real chemistry.

Each element is encoded using four properties mapped to the MOG grid:
- Electronegativity (EN × 10)
- Boiling Point (BP ÷ 40)
- Melting Point (MP ÷ 40)
- Density (Rho × 10)

### 11.2 Element Property Prediction

The encoding preserves element identity with high fidelity:

| Property | Correlation (r) | Verdict |
|---|---|---|
| Electronegativity | 0.92 | Excellent |
| Boiling Point | 0.95 | Excellent |
| Melting Point | 0.87 | Strong |
| Density | 0.82 | Strong |

### 11.3 Bond Energy Prediction

The core problem: element Data Objects are fixed per element. O=O and O-O produce identical codewords because the encoding captures element identity, not bond context. The solution is **bond order warping** — modifying the codeword based on bond order using Golay column permutations, creating distinct spatial sectors in the 24D lattice for single, double, and triple bonds.

**The warping mechanism:**
- Bond Order 1 (single): codeword unchanged
- Bond Order 2 (double): swap MOG columns 2↔3 in each row
- Bond Order 3 (triple): swap MOG columns 2↔3 AND 4↔5 in each row

This ensures that O-O (single) and O=O (double) land on different sectors of the 24D lattice, while preserving Golay structure (column swaps are valid MOG operations).

**The flip_activation strategy** (flipping bits 12-17, the Activation row, for multi-bond pairs) proved most effective. The Activation row encodes melting point (MP); flipping these bits for double/triple bonds creates a distinct geometric signature because higher bond orders correlate with different melting point patterns.

Testing 114 element pairs with 5-fold cross-validation:

| Method | Bond Energy r | Bond Order Accuracy | Notes |
|---|---|---|---|
| Linear (no features) | 0.01 | — | No signal |
| Linear (with BO feature) | 0.74 | — | BO as feature works |
| Random Forest (identity) | 0.10 | 81.6% | Baseline |
| Random Forest (column swap) | 0.31 | 83.3% | Warping helps |
| Random Forest (flip activation) | 0.44 | 86.8% | Best single warp |
| **rotate_3 + flip** | **0.55** | **86.8%** | **Best combined warp** |

### 11.4 The Activation Row as Bond Formation Layer

The strongest single feature in the entire experiment is `diff_A` (Activation row difference) at r = 0.50. The Activation row encodes melting point — elements with different melting points form stronger bonds. This is not a statistical artefact; it is a structural property of how the MOG grid encodes physical processes.

**The snap energy signal** is a key finding. The snap process — where a mid-point between two element codewords resolves to the nearest Golay codeword — behaves differently for different bond types:

| Bond Order | Mean Snap Energy | Interpretation |
|---|---|---|
| 1 (single) | −0.171 | **Releases** energy |
| 2 (double) | +0.117 | **Absorbs** energy |
| 3 (triple) | +0.234 | **Absorbs** more energy |

Single bonds release energy when snapped; triple bonds absorb it. This is a real, monotonic signal. The snap process is part of the interaction mechanism, not just post-processing.

Additional features carry independent signal:
- **Tortuosity** (path winding through Leech space): r = 0.36, partial r = 0.33 independent of mass
- **Geometric work** (path integral of settlement dynamics): r = 0.35
- **overlap_A** (Activation row overlap): r = −0.35 for bond energy
- **cross_strength** (element interaction strength): r = −0.22

**The three-column diagnostic** (`geometric_work.py --diagnose SYM_A SYM_B BO`) outputs aligned Language/Math/Script columns for any bond:
```
Step 1: PERCEPTION — element codewords and properties
Step 2: WARPING — graduated Activation flip based on BO
Step 3: INTERACTION — AND/XOR metrics with warped codeword
Step 4: SETTLEMENT — geometric work (path integral)
Step 5: PREDICTION — calibrated to kJ/mol
```

### 11.5 The 190 kJ/mol Scale Factor: Status, Limits, and Open Issues

The constant κ = 190 kJ/mol is the **only empirical number** in the entire calibration chain. Every downstream quantity — the tick duration (τ = h·N\_A/κ), the cell length (ℓ\_cell = 27·c·h·N\_A/κ), and the EM scale constants — is exactly proportional to 1/κ. This makes κ the single most load-bearing assumption in the physical calibration, and its status deserves careful, unsentimental statement.

**What κ is.** Fitted from 114 chemical element pairs against tabulated bond dissociation data. The fit assigns one unit of "geometric work" (the path integral through Leech space during bond settlement) to approximately 190 kJ/mol of real bond energy. The supporting dataset is not in this repository, so the fit itself could not be independently re-run, and — critically — the thermodynamic convention used for the 114 pairs (0 K dissociation energy D₀, 298 K enthalpy ΔH₂₉₈, or a mixture) has not been stated.

**The 190-vs-193 question is a convention issue, not a residual.** The commonly quoted Br₂ bond dissociation enthalpy at 298 K is ΔH₂₉₈ ≈ 192.8 kJ/mol. The bond dissociation energy at 0 K is D₀ ≈ 190.2 kJ/mol. The two differ by the thermal correction, ≈ 2.6 kJ/mol — which is exactly the discrepancy previously reported as a "1.6% miss." If the 114-pair fit was performed against D₀ values, then κ = 190 coincides with the 0 K Br–Br dissociation energy to within rounding, and the original claim of near-exact agreement was closer to correct than the softening suggested. If the fit used 298 K enthalpies throughout, then every comparison in this section is off by a small but systematic thermal offset. Either way, the fix is the same: state which convention the dataset uses and compare like with like. Until that is done, no percentage agreement quoted against a single tabulated number is meaningful.

**The reference data are not homogeneous.** O=O (498 kJ/mol) and N≡N (946 kJ/mol) are genuine diatomic dissociation energies: well-defined, directly measurable quantities. C–C (347 kJ/mol) and C=O (799 kJ/mol) are *mean bond enthalpies* — model-dependent bookkeeping averages over many molecular environments. The actual C–C dissociation enthalpy in ethane is ≈ 377 kJ/mol, and C=O ranges from ≈ 532 kJ/mol per bond in CO₂ to ≈ 1072 kJ/mol in carbon monoxide. Fitting a single multiplicative constant across both diatomic dissociation energies and mean bond enthalpies mixes a measurement with an averaging convention, introducing a systematic of order 5–10% — larger than the ±5% uncertainty the calibration chain worries about. The 114-pair dataset should state, for each entry, which kind of number it is.

**What is not known, and what the downstream numbers actually are.** The fit uncertainty on κ has not been published. Because every downstream quantity is proportional to 1/κ, a ±5% uncertainty on κ propagates as ±5% on τ, ℓ\_cell, and the EM scale constants. But the deeper point is that τ and ℓ\_cell contain no information beyond κ and the integer 27. Numerically: κ = 190 kJ/mol is 1.969 eV per particle, corresponding to a photon wavelength of ≈ 630 nm. Then τ = h·N\_A/κ = 2.10 fs and ℓ\_cell = 27·c·τ = 27 × 630 nm ≈ 17.0 μm. These are the calibration energy re-expressed in time and length units; they are not independent physical predictions. Nothing can be tested by τ or ℓ\_cell that is not already a test of κ. Switching to κ = 193 kJ/mol moves ℓ\_cell from 17.0 μm to 16.7 μm — a 1.6% shift with no new content. Publishing the fit methodology, the full 114-pair dataset with thermodynamic conventions, and a residual-scatter confidence interval on κ would strengthen the entire chain.

**What does not depend on κ.** The refractive-index law n(T) = (24+T)/27 contains no κ, no h, no N\_A, no c. It is a statement about the substrate's tick accounting and is κ-free by construction. However, being κ-free also makes it a definitional accounting statement rather than a calibration claim; its empirical content rests entirely on whether the refractive indices it predicts match measurement, and that comparison should be stated and assessed separately. The EM scale's *linearity* (S = k × λ within each HW class) is exact by construction and independent of κ. The bond-order warping results (r = 0.55, 86.8% accuracy) depend on the encoding structure, not on the absolute energy scale, and survive revision of κ. Two caveats apply to the bond-order numbers: they require a sample size n, a confidence interval, and a stated base rate before "86.8% accuracy" is interpretable; and a label-shuffle control — the same null comparison used elsewhere in this project — would settle cheaply whether the accuracy exceeds chance.

**The productive framing, with a necessary split.** The energy scale is genuinely molecular and optical: κ ≈ 2 eV per particle, visible-light photon energies, the range of chemical bond strengths. That part of the "molecular scale" characterisation is fair and is the reason the substrate maps well to structural chemistry. The derived *length* scale is not molecular: ℓ\_cell = 17 μm sits in the mid-infrared, roughly five orders of magnitude above a typical bond length (~0.1 nm). Saying "the substrate operates at the molecular scale" is supported for the energy and contradicted for the length; the two should not be conflated. The 190 kJ/mol calibration is best understood not as a prediction of bond energies from first principles, but as an **empirical conversion factor** between the substrate's geometric work metric and real thermodynamic quantities. Whether the geometric work carries genuine signal about relative bond strengths is the open question; the absolute calibration is, by construction, empirical.

### 11.6 The Combined Picture

No single method fully explains everything, but they all point to the same physical picture: bond formation is a geometric process in the Activation row of the MOG grid, and the structural changes during settlement (geometric work) predict bond strength. The data flow is:

```
Element properties → 24-bit Data Objects → Warped encodings →
AND/XOR interaction metrics → Geometric work (path integral) →
Calibrated predictions (kJ/mol)
```

Note, XOR is not generally considered a suitable function in the UBP or GLM systems as it destroys rather than carries information.

### 11.7 The Discrete Layer, Machine-Checked

The one Lean file of the spatial-arithmetic experiments
(`data_object/encoding_definition_attempt_03-08.26/`) was retrieved in Phase 61
as `GolayMOG.lean`. It does not touch the correlations above; it proves what
is true of the encoding whatever the chemistry says, and five of its results
are negative:

| result | what it says | kind |
|---|---|---|
| `GLM.GolayMOG.identityAddress_injective` | the 12-bit Gray identity addresses of the 118 elements decode back to the atomic number, so no two collide | positive |
| `GLM.GolayMOG.consecutive_identity_oneBitApart` | consecutive atomic numbers are one bit apart: the Gray layer makes the table's order local | positive |
| `GLM.GolayMOG.mogCoordinate_bijective`, `GLM.GolayMOG.octadZoneCoordinate_bijective` | the fixed MOG cell assignment loses no coordinate, and its three column-pair regions partition the 24 | positive |
| `GLM.GolayMOG.leechAddress_sqNorm`, `GLM.GolayMOG.leechMinimalClass_counts` | the 24 stored Leech addresses are minimal vectors, and the three shape families count 1104 + 97152 + 98304 = 196560 | positive |
| `GLM.GolayMOG.binaryTax_mono` | on a binary vector TAX is a monotone function of Hamming weight alone, so it orders nothing the weight does not | negative |
| `GLM.GolayMOG.binaryNRCI_above_half` | below weight 16 an NRCI above one half is automatic whenever Y < 3/16, so that threshold selects nothing | negative |
| `GLM.GolayMOG.element_relativeCoherent_seventy_percent` | under the observed score bounds the "retain 70 % of a peer's score" rule is passed by every element | negative |
| `GLM.GolayMOG.yTwin_injective` | the "virtual Y twin" is injective only because it keeps the original coordinates; it adds no information | negative |
| `GLM.GolayMOG.projection24to3Q_not_injective` | the published 24-to-3 Walsh view is lossy: two coordinate basis vectors share an image | negative |

The archive's own training benchmarks for the same data objects
(`data_object/BENCHMARKS.md`, iteration 11) point the same way and are recorded
for that reason: three-body NRCI passes, but element-pair geometry correlates
at r = +0.05 and molecule geometry at r = 0.00 under the baseline
specification. Those are the archive's figures, not re-run here.

---

## 12. The MOG Cube: Encoding and Semantics

### 12.1 The Cube Surface as MOG

The MOG cube study (`data_object/mog_cube_1/` in the supplied archive) establishes that the surface of a cube — 6 faces × 4 cells = 24 cells — is a natural physical realisation of the MOG (Miracle Octad Generator) grid. It is also the largest Lean development in the archive: 43 files. **Where each result below is checked matters, and it is stated per subsection.** The geometric half (§12.1) was retrieved into this repository's development as `Cube/Surface.lean`, `Cube/Tax.lean`, `Cube/Stabiliser.lean`, `Cube/Three.lean`, `Cube/HexTiles.lean` and `Golay/CubeMirror.lean`, and is rebuilt by every `lake build`. The language half (§12.2–§12.6) — the integer cube, the measured words, the dialogue, the discourse corpus, cube thought and the capstone — was **not** retrieved: it is proved in the archive's own development and is quoted here from it, and Appendix C lists it as the largest body of verified material still left in the archive. The key geometric results, proved in the development:

- **24 surface cells = 6 faces × 4 quadrants = the MOG grid** (`CubeMOG.IsMog`)
- **Three-layer factorisation:** 2²⁴ → 2¹⁸ → 2¹² (`fibre_card`, `hexpass_card`, `mog_card`)
- **Weight distribution:** 1, 759, 2576, 759, 1 (`CubeMOG.mog_weight_enumerator`)
- **Minimum distance:** 8 (`CubeMOG.mog_min_weight`)
- **One erased face:** always repaired (`CubeMOG.face_erasure_correctable`)
- **Any two erased faces:** always ambiguous (`CubeMOG.two_face_ambiguous`)
- **Repair cost:** at most 4·Q, and 4·Q is attained (`CubeTax.tax_le_four_Q`, `covering_radius_le_four`, `covering_radius_ge_four`)
- **Free cube symmetries:** 12 of 48 (the tetrahedral group) for canonical placement; all 24 rotations for a better placement

### 12.2 The Precision Wall and How It Was Breached

The parity (XOR) cube accepts 1,758 sentences of which only 356 are true — **20% precision**. The reason is proved: `MeasuredWords.xor_encoding_is_mod_two` — any encoding whose composition is XOR sees exponents only mod 2, so `E = mc⁴` is accepted because 4 ≡ 2 (mod 2). No rearrangement of the code fixes this.

The fix is **keeping the integer content**. The integer cube uses a ripple-carry adder wired across each face (`IntegerCube.addG`), achieving **precision 1.00**: the accepted set is *the same list* as the true set, not merely the same length (`IntegerCube.integer_accepts_eq_equations`). XOR is this adder with the carry wire cut (`IntegerCube.xor_is_add_without_carry`); the carry is exactly the information XOR was throwing away.

The cost: an integer record is essentially never a codeword (`IntegerCube.phrase_codeword_count = 0`), though it is still at most 4·Q from one. The honest architecture is two-layer: **integers for meaning, the code for protection and transport**, with a proved exchange rate between them.

### 12.3 Language on the Cube

Given a micro-world of three things (water, stone, lamp) with a temperature and mass each — 512 possible worlds — the system:

- **Holds measurable content on the cube.** A word's physical dimension (exponents of L, M, T, I, Θ, N) is carried on the 24 cells, one dimension per face.
- **Composes by arithmetic, not by hashing.** Multiplying two quantities is adding their cubes, cell by cell.
- **Judges equations exactly.** Over 156 phrases and every ordered pair, it accepts exactly the 356 that are dimensionally true, and no others.
- **Says true things about a world**, answers questions — *is it…? why…? which is hotter…? what if we heat it?* — and refuses false premises.
- **Joins clauses with `and`, `but`, `so`**, where the choice is a measured property of the remaining possible worlds, not a decoration.
- **Holds a conversation** that remembers its topic and commitments, and can never contradict something it has already said.
- **Says what to do**: given a goal it returns a shortest action sequence, and narrates what changed at each step.

A ten-turn transcript, produced by the Lean definitions themselves:
```
> tell me about the water       the water is frozen
> tell me more                  and it is not heavy
> tell me more                  and it is not hotter than the stone
> is it warm?                   the water is not warm
> why is it warm?               as I said, the water is not warm because the water is frozen
> tell me about the stone       the stone is not frozen
> tell me more                  but it is not hotter than the lamp
> tell me more                  but it is heavier than the lamp
> is it hotter than the water?  the stone is hotter than the water
> tell me more                  and it is not boiling
```

Every reply is true in every state, utterance and world (`Dialogue.reply_true`). A conversation never contradicts itself (`Dialogue.run_no_contradiction`).

### 12.4 The Verified Connectives

Each connective has a proved semantic meaning:
- **`and` is news** (`and_is_informative`): it adds information the listener didn't already have
- **`but` is contrastive** (`but_is_contrastive`): it signals a reversal of expectation
- **`so` is a deduction** (`so_is_a_deduction`): it follows logically from what came before

The corpus: 1,536 paragraphs, 9,216 clauses (4,824 `and`, 1,512 `but`, 2,880 `so`), every one valid (`Discourse.corpus_facts`). Paragraphs that change subject: 512 paragraphs, 3,072 clauses, 2,524 subject changes, 330 cross-subject deductions (`WideDiscourse.wcorpus_facts`).

### 12.5 Thought on the Cube

Stage 4 made the cube *think*, not just store:
- **Inference is addition on the surface:** the conclusion record is the premise record plus a fixed law word (`CubeThought.apply_law`)
- **Denial is one universal translation**, the same word for all 48 literals (`negation_is_a_translation`)
- **An inference survives three damaged cells** (`inference_survives_damage`)
- **78 entailing pairs, 27 distinct law words** (`laws_are_sound_on_the_surface`, `law_words_counted`)
- **Clauses, links and dimensions stored as records on one surface:** 4,096 records, 1,024 per role, any two differing in at least 8 cells (`ClauseStore.role_capacity`, `rec_min_distance`)

### 12.6 Stage 5: Learning and Scaling

The capstone development closes four of five open items:

- **Learning:** The 78-entry law table is *fitted*, not written. Version-space elimination over 2,256 hypotheses. Recall is 1 at every corpus size (`laws_are_never_missed`). Twelve chosen worlds suffice (`teaching_set_learns_the_table`); no corpus of three or fewer can ever do it (`teaching_lower_bound`). From the complete corpus the learner returns exactly the same 78 pairs the package used to write by hand.
- **Scaling:** `3n + 3n²` contentful atoms, `6n + 6n²` contingent literals, every one of the 18ⁿ worlds described by exactly `3n + 3n²` facts, for all n (`Scaling.lean`).
- **Continuous quantities:** Integer degrees and kilograms, graded comparatives that recover the exact difference, substrate window proved sharp at [−8, 7] on one face and [−128, 127] on two (`Continuous.lean`).
- **Relative clauses:** Conservativity, monotonicity, duality, exactly 12 law schemas valid at every world size (`Relative.lean`).
- **Golay enumerator:** 759 octads and the weight enumerator 1, 759, 2576, 759, 1 proved for every code with the four defining properties. Uniqueness up to equivalence is still quoted, not proved.

**The capstone** (`Capstone.lean`): 78 English conditionals learned from twelve observed worlds, each passing the system's own test for a law, no law of the lexicon left unsaid, and the *why*-answers licensed by the same learning. The half-trained failure is recorded beside it — after sixteen worlds 1,099 sentences stand, of which 1,021 are false.

### 12.7 The Theorem Index

The archive's MOG-cube development comprises 43 files with 1,310 top-level declarations (574 definitions, 736 theorems), zero `sorry`, and no added axioms; `Package.lean` there re-checks the axioms behind every headline result in one place, including all of Stage 5, and 103 of its finite searches are discharged by `native_decide`, so those additionally trust Lean's compiler rather than the kernel alone. These figures are the archive's own and describe that development, not this repository's: of its 43 files, the six named in §12.1 were retrieved and are rebuilt here, and the rest are not (Appendix C). This repository's development is described in §14.

---

## 13. The Leech Lattice Shortcut

### 13.1 The O(1) Formula

The Leech lattice shortcut (`leech_lattice/`) provides a metric shortcut — not an arithmetic one. The most direct utility is the ability to calculate the 24-dimensional distance between any two integers using just three machine instructions:

```
d² = popcount(gray(a XOR b))
```

This allows instant metric evaluation without walking the interval between integers or enumerating lattice octads.

### 13.2 Structural Integrity

The corrected method guarantees that every transition, when doubled (2Δv), is a genuine Leech lattice vector. For researchers studying the geometric distribution of integers or primes, this provides a mathematically rigorous coordinate system where d² = 8 steps are guaranteed minimal (kissing-sphere) hops in 24D space.

### 13.3 Advanced Scoring: TGIC 3-6-9

The system provides a framework for evaluating the "stability" of integers through node metrics:
- **NRCI (Non-Random Coherence Index):** Measures structural coherence against random expectation
- **TGIC stability:** Evaluates symmetry tax and neighbour pressure within the 24D manifold

### 13.4 The Observer/Read Quantum Study

The "I am Y" study (`light/aristotle_01/Y_STUDY_CLEAN_RESTATEMENT.md`) examines the cost of observation in the substrate. The vacuum is the zero state; the activation quantum is the minimum nonzero tax (8Y + 1 = 3.1174). The loop-as-syndrome interpretation connects the Delta-Sigma feedback loop to error-correction syndrome decoding, and the regime bands (tight/relaxed/skip) correspond to the turbocharger's adaptive snapping strategy.
# Part IV: Formal Verification and First Principles

## 14. Formal Verification: The Lean Development

### 14.1 Scope

There is one Lean development in this repository: `RequestProject/GLM/`, built from the repository root by `lake build` against Mathlib for Lean 4.28.0. It holds <!--figure:lean-files-->441 Lean files<!--/figure--> and <!--figure:lean-declarations-->9,992<!--/figure--> top-level declarations, contains no `sorry` and no `admit`, declares no axiom, and is mirrored byte-for-byte in `glm_lean/RequestProject/GLM/` so that the package's figures and its Lean citations read the same tree (`diff -r -x README.md RequestProject/GLM glm_lean/RequestProject/GLM` is empty; Phase 60 found and repaired the one time it was not).

The development grew in three ways, and Appendix B lists every file under the theme it belongs to:

| origin | what it contributed | where it is recorded |
|---|---|---|
| **the early `glm_lean`** of the archive (`GLM.lean`, `GLM2.lean`, `GLM3.lean`) | the foundations, the second and third generations of the core — ported whole | `Foundations.lean`, `Gen2.lean`, `Gen3.lean` |
| **retrieval from the archive** | the Leech shortcut, the lightspeed chain, the first-principles packing and fit-capacity results, the projection cost and seed layers, the geometric half of the MOG cube, the Golay weight enumerator and Steiner system, the GMHGL scripts' surviving claims; and, in Phase 61, the Stage 0 distinction chain, the seeds' roles, the hull and trace fibres, the φ-cheapest results and the spatial-arithmetic data object's discrete layer (`Distinction.lean`, `SeedRoles.lean`, `GolayMOG.lean`) | [`RETRIEVED_LEAN_STUDY.md`](RETRIEVED_LEAN_STUDY.md), [`SOURCE_SALVAGE_AUDIT.md`](SOURCE_SALVAGE_AUDIT.md), [`SOURCE_SALVAGE_SECOND_PASS.md`](SOURCE_SALVAGE_SECOND_PASS.md) |
| **written in this repository** | one file per mechanism the machine relies on — the layer chain, the escalation loop, the operations and their refusals, the conversation layer, the planner, the engineering surface | the study of the round that built it (Appendix A) |

One body of the archive's Lean is proved there and not rebuilt here: the language half of the MOG cube (§12), about thirty files. The two first-principles files and three projection files that the Phase 60 revision listed as left, and the spatial-arithmetic study's `GolayMOG.lean`, were retrieved in Phase 61; the archive modules they imported are not in the supplied archive, so their numerical bounds were re-derived from `FitCapacity.lean`, and the irrationality of `e`, which they assumed, is now proved (`GLM.SeedRoles.eSeed_irrational`). Where this paper quotes a theorem that is not rebuilt it says so, and Appendix C lists what remains.

### 14.2 The Verification Discipline

The GLM enforces a strict separation between what is proved, what is recomputed, and what is recorded:

**Proved in Lean:** Theorems that hold under the standard axioms. Examples: `GLM.Info.glmChain_refines_of_le` (the layer chain is a refinement), `GLM.Lightspeed.substrate_c_is_circular` (c is recovered identically, so the chain cannot predict it), `GLM.SeedLayers.transcendental_not_trace_of_finite_order` (no finite symmetry produces a transcendental number).

**Recomputed exactly, every call:** Numerical results regenerated by Python with exact rational arithmetic. Examples: the code's self-duality, weight divisibility, determinant certificates, kissing number censuses.

**Recomputed only when asked (exhaustive):** Results requiring brute-force enumeration (e.g., ternary minimum distance 15 by exhausting an information set, full-weight census by 2²³ Gray-code steps). The default report flags these as `exhaustive: false`, and the sign-off release runs them.

**Not computed at all:** Results not attempted here (e.g., the kissing number in 48 dimensions, reported as `null` with `kissing_source: "not computed here"` rather than quoting a literature value).

**Where Lean and Python disagree, Lean is the specification** (directive D8). Every `GLM.…` name written anywhere in the package is looked up against the development's declaration index by `tests/test_lean_address.py`, so a module cannot cite a theorem that is not there.

### 14.3 Key Machine-Checked Results

A selection, grouped by domain; every name is a declaration in `RequestProject/GLM/`.

**Layer architecture** (`Layers.lean`, `LayerChain.lean`, `Cumulative.lean`, `Tower.lean`, `Stack.lean`):
- `GLM.Info.glmChain_refines_of_le` — the five-layer chain is a refinement (nothing true below becomes false above)
- `GLM.Info.entryResolution_mono` — resolution rises with the layer, for any register
- `GLM.Info.entryResolution_le_distinct` — no layer resolves more entries than there are distinct carriers
- `GLM.Info.substrate_addition_not_congruent` — addition does not descend below the rational layer

**Tax conservation** (`TaxConservation.lean`, `Constants.lean`):
- `tax_conservation` — TAX(a ⊕ b) + 2·TAX(a ∧ b) = TAX(a) + TAX(b) on binary carriers
- `tax_conservation_fails_at_integer_layer` — the law fails irreparably above binary
- `Y_lt_half` — Y = 1/(π + 2/π) < 1/2, so no repair is possible

**Golay boundary and code** (`GolayBoundary.lean`, `Golay/Sextet.lean`, `GolayWeightEnum.lean`, `Steiner.lean`):
- `snap_unique_of_le_three`, `snap_ambiguous_at_four`, `snap_boundary_at_three` — 3 is exactly the largest radius for uniqueness
- `ties_card_eq_six` — the tie at distance four is exactly six
- `golay_weight_enumerator`, `unique_octad`, `card_octads_through_four` — the enumerator 1, 759, 2576, 759, 1, the Steiner system S(5, 8, 24), and λ₄ = 5

**Speed of light and calibration** (`Lightspeed.lean`, `Calibration.lean`):
- `speed_not_from_action_and_energy` — no integers a, b give (0,1,−1) from (1,2,−1) and (1,2,−2)
- `cellLength_div_cellDuration` — ℓ_cell/T_cell = c identically (circularity)
- `octad_min_tax` — octads minimise the codeword tax (on the code layer)
- `refIndex_strictMono` — n(T) is strictly increasing in T

**First principles** (`Packing.lean`, `FitCapacity.lean`):
- `perfect_triple_length` — for 4 ≤ n ≤ 2000, a perfect three-error-correcting binary code has length 7 or 23
- `ball3_closed_form` — Σ_{i≤3} C(n,i) = (n³ + 5n + 6)/6
- `parityExt_min_distance` — the parity extension raises an odd minimum distance by one
- `fit_capacity` — N candidate formulas match a target set of measure at most 2Nδ
- `GLM.Distinction.two_element_ring_is_zmod_two`, `GLM.Distinction.perm_bool_eq` — the arithmetic and the toggle are forced by a two-state carrier

**Projection** (`SeedLayers.lean`, `StepCost.lean`):
- `transcendental_not_trace_of_finite_order` — no finite symmetry produces a transcendental invariant
- `lattice_character_ne_pi` — unconditionally, no lattice symmetry has π as a character value
- `phi_is_trace_of_order_ten` — φ is literally the trace of a rotation of order 10
- `nrci_gauge_independent` — the coherence ladder does not depend on the value of Q

**The seeds** (`SeedRoles.lean`, Phase 61):
- `GLM.SeedRoles.eSeed_irrational` — e is irrational (Fourier's argument), so `GLM.SeedRoles.lattice_character_ne_eSeed_unconditional` holds with no hypothesis
- `GLM.SeedRoles.seeds_not_ratio_of_counts` — no seed is a ratio of integers, so the seeds are an input to the binary principle
- `GLM.SeedRoles.phi_unique_positive_root`, `GLM.SeedRoles.pi_least_positive_zero`, `GLM.SeedRoles.e_unique_unit_growth_base` — each seed is forced by its role
- `GLM.SeedRoles.hull_alternatives`, `GLM.SeedRoles.three_monomials_give_thirteen`, `GLM.SeedRoles.thirteen_not_invertible` — the combining rule is free and 13 cannot be run backwards
- `GLM.SeedRoles.quadratic_pisot_ge_phi`, `GLM.SeedRoles.plastic_lt_phi`, `GLM.SeedRoles.phi_badly_approximable` — φ is the least quadratic Pisot number, not the least Pisot number, and is badly approximable
- `GLM.SeedRoles.pi_mul_e_dichotomy`, `GLM.SeedRoles.monad_irrational_of_pi_mul_e_transcendental` — the two branches of the π·e question, neither asserted

**The machine's own guarantees** (one file per mechanism; §19–§21 give the context):
- `GLM.Conversation.resolve_bound_licensed`, `tie_is_refused`, `most_recent_mention_is_not_the_antecedent` — a bound antecedent is always a licensed one, a tie between licensed candidates is refused, and recency alone would have chosen wrongly
- `GLM.CoordinateOrder.naive_order_is_not_scale_free`, `order_scale_invariant` — why two readings on different scales are refused
- `GLM.ColumnExtremum.extremum_over_present_is_not_the_extremum` — why a column with a hole has no extremum
- `GLM.ScaleConversion.orderWith_conservative` — a declared conversion adds answers only where the table speaks
- the files `RoleBinding.lean` and `PlanStore.lean` — the parity binding inverts unconditionally, and a stored plan replays what it stored
- `GLM.SemanticPlan.accept_perm`, `disagreement_is_ambiguous`, `planned_conservative`, `first_licensed_order_dependent` — the planner's answering rule does not depend on the order plans are tried, refuses whenever two licensed plans disagree, only adds to what the grammar answers, and the obvious alternative (take the first plan that works) does depend on order
- `GLM.Engineering.ohm_power_derivable`, `smith_round_trip`, `ds_rational_period_iff` — wheel derivability, the Smith map, and the least period of a delta–sigma stream
- `GLM.Anonymous.overlap_anonymise_eq_zero` and the file `Relay.lean` — the anonymous register shares no identifier with the corpus, and what the relay's gate guarantees

**Proved in the archive and not rebuilt here** (quoted in §12): the MOG-cube language results (`Dialogue.reply_true`, `IntegerCube.integer_accepts_eq_equations`, `laws_are_never_missed`). The floor and Pisot results this paragraph listed before Phase 61 are now rebuilt, under `GLM.SeedRoles`. Earlier drafts of this paper cited one of these under a name no development contains; the name used for the perfect-code result is now the one in `Packing.lean`.

### 14.4 The Axiom Audit

Every headline theorem is audited with `#print axioms`. The kernel-checked theorems depend only on `propext`, `Classical.choice` and `Quot.sound`; the finite searches discharged by `native_decide` additionally depend on `Lean.ofReduceBool` and `Lean.trustCompiler`, which is the compiler-trust boundary the audit makes visible rather than hides. No theorem rests on an added `axiom` declaration: hypotheses such as "π is transcendental" are arguments to theorems, never axioms. "e is irrational" was one such hypothesis, because the pinned Mathlib does not carry it, until Phase 61 proved it (`GLM.SeedRoles.eSeed_irrational`). The per-file audit is recorded in [`glm_lean/RequestProject/GLM/README.md`](../src/lean/RequestProject/GLM/README.md).

---

## 15. First-Principles Analysis

### 15.1 What Is Forced, What Is Chosen

The first-principles sub-study (`data_object/FirstPrinciples/`) starts from the framework's own logical beginning — "there is a binary distinction and it can be toggled" — and asks at each step: what is forced, what is chosen, and what had to be brought in from outside?

The chain divides into three parts:

**Part 1 (Stages 0–2) is genuinely first-principles and genuinely works.** From "there is a distinction" you get, with no further input: the two-element field, the state space (ℤ/2ℤ)ⁿ, the toggle group, the Hamming metric, the 2t+1 criterion for unique decoding, the sphere-packing bound, and the fact that a perfect three-error-correcting binary code can exist only at lengths 7 and 23. This is the honest core of the UBP architecture.

**Part 2 (Stage 3) is where the framework stops being first-principles.** Every quantity produced by Part 1 is an integer. Each of π, φ, e is irrational. Therefore no seed is obtainable from the substrate by any rational expression in its counts (FP-19): the seeds are an **input**, not an output, of the binary principle. Each seed is forced by the rôle it is given — φ by self-similarity, π by rotational closure, e by unit growth rate — but the step that multiplies them into ℳ = πφe and reads off the integer 13 is a free choice. All of this is now under this repository's build: `GLM.SeedRoles.seeds_not_ratio_of_counts`; `GLM.SeedRoles.phi_unique_positive_root`, `GLM.SeedRoles.pi_least_positive_zero` and `GLM.SeedRoles.e_unique_unit_growth_base` for the three roles; and `GLM.SeedRoles.hull_alternatives` for the free choice — ⌊πe/φ⌋ = 5, ⌊πφ²e⌋ = 22 and ⌊πφe²⌋ = 37 are exactly as simple as ⌊πφe⌋ = 13.

**Part 3 (Stage 4) measures the evidence.** A formula of the shape "integer plus a multiple of a small constant" is an arithmetic progression, and a progression of spacing s lands within s/2 of *any* target. Applying this to the three headline fits:

| Fit | Generic Guarantee | Achieved | Ratio |
|---|---|---|---|
| α⁻¹ = 137 + L | 2.3×10⁻⁴ for any target ≥ 137 | 1.96×10⁻⁴ | < 1.2× |
| m_μ/m_e = 169/w | 2.97×10⁻³ for any target ≥ 206 | 2.94×10⁻⁴ | ≈ 10× |
| m_p/m_e = 1836 + 2Lσ | 1.5×10⁻⁶ for any target ≥ 1836 | 3.74×10⁻⁷ | ≈ 4× |

The fine-structure agreement is essentially not evidence at all. The muon fit is worth about one decimal digit of surprise. The proton fit about a factor of four.

### 15.2 The Bit-Score Ledger

The projection sub-study converts these findings into a ranked development queue:

| Fit | Bits of Evidence | Verdict |
|---|---|---|
| α⁻¹ = 137 + L | < 1 bit | Not evidence — pursue other targets |
| m_p/m_e = 1836 + 2Lσ | 2–3 bits | Worth pursuing |
| m_μ/m_e = 169/w | 3–4 bits | Most promising single fit |

Doubling the number of candidate formulas costs exactly one bit. The general statement — a family of N candidate formulas can match a target set of measure at most 2Nδ — is FP-30.

---

## 16. The Projection Sub-Study: Where Seeds Enter

### 16.1 The Layer Theorem

The projection sub-study (`data_object/Projection/`) proves a fundamental constraint on where each seed can enter the framework:

**Theorem (L-5):** No finite symmetry produces a transcendental number — in any dimension, over ℂ. A linear map of finite order has only roots of unity as eigenvalues, so character values are sums of roots of unity, hence algebraic.

**Theorem (L-7):** Unconditionally (using only irrationality, not transcendence): no lattice symmetry has π or e as a character value. Lattice symmetries are integer matrices; their character values are integers.

This forces a clean separation:

| Layer | What It Produces | Which Seed Lives There |
|---|---|---|
| 0 — Counting | Naturals, rational ratios | None (proved) |
| 1 — Finite symmetry | Algebraic numbers in cyclotomic fields | φ |
| 2 — Flows | Period and flow-time constants | π, e |

### 16.2 φ Is Native to Layer 1

φ is literally the trace of a rotation of order 10: φ = ζ + ζ⁻¹ for a primitive 10th root of unity, lying in a cyclotomic field. But φ is **not** an eigenvalue of any finite-order map (eigenvalues have modulus 1, and φ > 1). It enters as a *character value*, never as a scaling.

**Correction:** The framework's "φ shears" is wrong. The Fibonacci matrix is a *stretch* (hyperbolic, eigenvalue φ > 1), not a shear (parabolic, eigenvalue 1). Exponential beats linear: this is proved.

### 16.3 What Projection Destroys

The trace map on SL(2,ℤ) has infinite fibres: two matrices with the same trace, determinant, and characteristic polynomial are not conjugate over ℤ. The floor function ⌊·⌋ over 13 has a fibre of measure 1, and three different seed monomials land in it: πφe = 13.817..., πφ³ = 13.308..., π⁴/e² = 13.182.... "Run 13 backwards to the seeds" is impossible, and that is a theorem (`GLM.SeedRoles.trace_fibre_infinite`, `GLM.SeedRoles.same_trace_not_conjugate`, `GLM.SeedRoles.floor_fibre_measure`, `GLM.SeedRoles.three_monomials_give_thirteen`, `GLM.SeedRoles.thirteen_not_invertible`). Every seed's number forgets something in the same way: 2π forgets the winding number (`GLM.SeedRoles.period_fibre_infinite`), and e, the time-one value of the flow f′ = f (`GLM.SeedRoles.flow_time_one`), forgets the clock (`GLM.SeedRoles.e_flow_fibre`). Which kind of motion a number comes from is decided by the trace alone (`GLM.SeedRoles.sl2_trichotomy`): elliptic for π, parabolic for the shear, hyperbolic for φ.

### 16.4 Q Is a Gauge, Not an Observable

Once the coherence budget is calibrated to the quantum, the NRCI ladder is 8/(8+n) whatever Q is. No statement about coherence can depend on the value of Q. This is proved: `nrci_gauge_independent`.

### 16.5 What Is Out of Reach

The study is explicit about what it cannot prove:
- Algebraic independence of π and e (open problem)
- Necessity of the modelling choices (sufficiency is provable, necessity never)
- The icosian construction of the Leech lattice in full
- "Meaning", "Time", "resonance" as physics (not mathematics)

### 16.6 In What Sense φ Is Cheapest

The framework calls φ "the cheapest self-similarity an integer lattice
supports". That is right in two dimensions and wrong in general. φ is a
quadratic Pisot number (`GLM.SeedRoles.phi_isQuadPisot`), and no quadratic Pisot
number is smaller (`GLM.SeedRoles.quadratic_pisot_ge_phi`, by a two-line integer
case analysis). The plastic number ρ ≈ 1.3247, the real root of x³ = x + 1, is
smaller (`GLM.SeedRoles.plastic_lt_phi`), and it is a Pisot number: its two
complex conjugates lie strictly inside the unit disc
(`GLM.SeedRoles.plastic_conjugates_inside_disc`). The property that actually
makes φ extremal in packing and stability arguments is a different one: φ is
badly approximable, |φ − p/q| ≥ 1/(3q²) for every rational p/q
(`GLM.SeedRoles.phi_badly_approximable`; the sharp constant is 1/√5), and so it
is not a Liouville number (`GLM.SeedRoles.phi_not_liouville`).

### 16.7 The Two Branches of the Independence Question

Whether π·e is transcendental is open, and the framework's claim that no seed
is derivable from the others depends on it. What is not open is that there
are exactly two branches (`GLM.SeedRoles.pi_mul_e_dichotomy`). If π·e is
transcendental, the monad, the wobble and the leak are all irrational
(`GLM.SeedRoles.monad_irrational_of_pi_mul_e_transcendental`,
`GLM.SeedRoles.wobble_irrational_of_pi_mul_e_transcendental`). If π·e is
algebraic, a rational monad would *force* that, which is an algebraic relation
between π and e (`GLM.SeedRoles.pi_mul_e_isAlgebraic_of_monad_rat`). Both are
stated with the transcendence status as a hypothesis; neither is asserted.

---

# Part V: The Machine

Parts I–IV are the substrate and what can be proved or calibrated about it.
This part is the machine built on it in this repository — the package
`glm_universal/`, reached through `GLM.py` — and what it has
been measured to do. It is written in the present tense: what the machine *is*
now, with the study that measured each part named beside it. What each round
*did* is the phase record in [`MASTER_PLAN.md`](../MASTER_PLAN.md); where the
work stands is [`STATUS.md`](../STATUS.md).

## 17. Architecture: One Carrier, Three Columns, Named Refusals

### 17.1 The package

`glm_universal` is pure Python standard library with exact arithmetic and no
randomness anywhere a result is computed. Its eleven sub-packages are layered
strictly — `substrate`, `data_objects`, `reasoning`, `semantics`, `recipe`,
`language`, `runtime`, `migration`, `benchmarks`, `capabilities`,
`evaluation` — with the Phase 59 `engineering` surface beside them as an
opt-in package, the `sandbox` holding what is not yet relied on, `signoff` and
`corpus` holding the repository's own instruments, and `integrity.py` holding
every SHA-256 use one level above the core. The reasoning kernel alone is
<!--figure:reasoning-modules-->385<!--/figure--> modules.

### 17.2 The carrier

Every object the machine holds — a physical quantity, an element, a molecule, a
musical interval, a price, a word, a Lean declaration — is one shape: a
24-tuple of exact rationals, the **carrier** of §4.3, read at the resolution of
whichever layer is asking. The 24-bit word, the syndrome, the MOG cell, the
Leech point and the shell are projections of it at stated resolutions, and the
layer chain of §4 is what licenses reading it at more than one.

### 17.3 The substrate, as shipped

Complete syndrome decoding with no silent tie-break (§3.4); the full Leech
lattice in place of Construction A (kissing number 196,560); the exact 2A
Sakuma product in place of the XOR shortcut, proved non-associative in
`Sakuma.lean`; the six-facet orthogonal decomposition (`Facets.lean`); and a
quantiser that decodes through the LLVQ class table — a 16-entry column table, the
64 hexacode words, 128 classes of 32 — rather than by scanning the code, which is
exact and is what makes a whole-corpus measurement affordable
([`LLVQ_TABLE_STUDY.md`](LLVQ_TABLE_STUDY.md)). No substrate table is stored:
the last one was replaced by twelve parity checks against 36 bytes, proved
equivalent ([`ZERO_STORAGE_V5_STUDY.md`](ZERO_STORAGE_V5_STUDY.md)).

### 17.4 The query, and the three columns

A question enters as one of <!--figure:query-kinds-->32 query kinds<!--/figure-->
— `verify`, `analogy`, `describe`, `nearest`, `product`, `cluster`, `spatial`,
`project`, `trilinear`, `coherence`, `report`, `angle`, `task`, `pi_groups`,
`meaning`, `real`, `compare`, `measure`, `comparative`, `derive`, `field`,
`ordering`, `extremum`, and `unknown` for what matches none — and `report`
dispatches <!--figure:report-subjects-->68 report subjects<!--/figure-->, each a
study that recomputes itself on demand. Every answer is the three-column
payload of §2.3: the reasoning in language, the same steps as exact equations,
and a generated script that re-derives the second column in a fresh
interpreter. An answer is reported verified only when the re-derivation
agrees.

### 17.5 Refusal is an answer

When the machine cannot answer it says so, and it says *why*: a named reason
from a declared set (an unknown row, a field the register records as missing,
two readings on different scales, a column with a hole in it, two licensed
readings that disagree). The evaluation scores this asymmetrically — an honest
refusal `+1`, a confidently wrong answer `−1` — so the machine is built to
prefer the first. Much of Part V is the story of refusals becoming answers one
declared case at a time, and of refusals that were kept because the answer
would have been a guess.

## 18. Registers and Meaning

### 18.1 The registers

<!--figure:registers-->8 registers<!--/figure-->, holding
<!--figure:binding-carriers-->1,143<!--/figure--> carriers between them:

| register | carriers | what a row is |
|---|---|---|
| physics | 726 | a quantity, with EXT10 exponents and a unit string cross-checked against each other |
| chemistry | 118 | an element, with its sparse measured fields and their provenance |
| molecules | 51 | a species or ion, every coordinate derived from the element register at load time |
| mathematics | 22 | a mathematical object |
| lexicon | 149 | a concept, with ten semantic primitives and explicit relation triples |
| spatial | 28 | a spatial configuration |
| harmonics | 28 | a musical interval as an exact rational frequency ratio |
| economics | 21 | a quoted price as an exact rational |

Beside them sits a 45-class comparison register for measure words
([`RELATIVE_MEASURE_STUDY.md`](RELATIVE_MEASURE_STUDY.md)) and a declared
energy-conjugate table for cross-register analogy
([`CONJUGATE_STUDY.md`](CONJUGATE_STUDY.md)).

### 18.2 A register is not allowed to invent

Sparse chemistry is decided rather than left blank: 9 fields take a rule that
beat the field's own mean out of sample, 185 cells are filled by labelled
estimate, and every cell still empty carries one of three stated reasons
([`ELEMENT_COMPLETION_STUDY.md`](ELEMENT_COMPLETION_STUDY.md)). Phase 93 added
a second gate — the rule must survive a nested holdout of its own selection —
which withdrew 98 of those estimates (§19.10). A new name is
admitted only when a stated route gives it coordinates computed from a register
the machine already checks ([`ADMISSION_STUDY.md`](ADMISSION_STUDY.md)); what an
undimensioned name denotes is a vocabulary decision, recorded as one
([`DENOTATION_STUDY.md`](DENOTATION_STUDY.md)); and a vague `related_to` triple
is routed through four declared routes of which only the last asks a person
([`VAGUENESS_STUDY.md`](VAGUENESS_STUDY.md)). A register can be regenerated
from its description with every measured figure unchanged
([`RECIPE_STUDY.md`](RECIPE_STUDY.md)).

### 18.3 Meaning, not spelling

The grounded graph holds 357 meanings, 1,705 notations and 12,859 edges, every
one re-derived on demand. The inherited ARC-era concept graph, which hashed a
spelling and snapped it near a codeword, was audited and demoted to evidence: a
hash of a spelling identifies a string and measures nothing about what the
string means (directive D3), and `tests/test_inherited_graph.py` walks the
imports of every module that answers a question to keep it out
([`Semantics/Meaning.lean`](../src/lean/RequestProject/GLM/Semantics/Meaning.lean),
[`Semantics/Grounding.lean`](../src/lean/RequestProject/GLM/Semantics/Grounding.lean)).
Torque and energy are the same in SI7 and different in EXT10, which adds plane
angle, solid angle and information; the projection between them is lossy
exactly where those exponents are nonzero, and the machine says which.

### 18.4 The retained laws, re-read (Phases 74, 75 and 83)

The UBP knowledge base supplied with the archive states its findings as
*laws*. Three rounds read them against the running substrate, under the
owner's rule that a law comes into the machine only if it does measurable
work ([`LAW_REGISTER_STUDY.md`](LAW_REGISTER_STUDY.md),
[`LAW_ABSORPTION_STUDY.md`](LAW_ABSORPTION_STUDY.md),
[`LAW_TRIAGE_STUDY.md`](LAW_TRIAGE_STUDY.md)).

* **The 65 retained laws (Phase 74).** Of the sixteen exact rows, 8 are
  structural, 2 overclaimed (`LOGIC_GEO_001` holds for XOR only — 15 of 379
  octad pairs have a codeword AND; `PATH_LEAST_ACTION` fails on 792 cosets), 3
  definitional, 2 arithmetic and 1 a near miss. The decoder is right exactly
  when the error has weight at most 3 (`unique_leader_iff`), so
  `LAW_STORAGE_HARDENED_001` is refuted. Of the 21 external numeric formulas
  run through a declared look-elsewhere test, 2 are admitted at p < 1/100 —
  and both miss the muon-to-electron mass ratio by many standard deviations,
  which the study records.
* **Absorption (Phase 75).** Not a second law subsystem: 11 laws are absorbed
  as facts computed live from the substrate (codewords, rate, weight counts,
  covering radius, decoding outcome probabilities, kissing number, …), and the
  typed planner answers 36 of 36 declared substrate questions through a new
  frame, citing the law each answer came from; 49 laws are retired. New and
  proved: an odd-weight error is never refused, and one of weight 5 or more is
  always miscorrected (`odd_error_never_refused`, `odd_heavy_miscorrected`).
* **The 106 unresolved laws (Phase 83).** None absorbed, 3 already served, 3
  refuted (the decoder is right with probability 0.9702 at a bit-flip rate of
  1/20, not 51 %; the carriers are codewords at least 8 apart; the Leech
  lattice has no norm-2 vector), 100 retired by declared reason — 42 of them
  because they could only be read through UBP pipelines the GLM does not
  implement.

## 19. The Answer Surface: From a Row to a Plan

The surface grew outward from a single register row, one declared operation at
a time, each measured on questions written before the code. Each step says of
itself whether it is `table`, `address` or `derive` (§22.3).

| operation | what it does | measured on its declared set | study |
|---|---|---|---|
| **field surface** | one named field of one named row, over <!--figure:fieldsurface-tables-->15<!--/figure--> tables, <!--figure:fieldsurface-rows-->23,644<!--/figure--> rows and <!--figure:fieldsurface-pairs-->135,428<!--/figure--> addressable pairs | answers <!--figure:fieldsurface-moved-->9<!--/figure--> of the <!--figure:fieldsurface-held-->10<!--/figure--> held-but-unreachable probe questions, exactly the <!--figure:fieldsurface-predicted-->9<!--/figure--> declared reachable | [`FIELD_SURFACE_STUDY.md`](FIELD_SURFACE_STUDY.md) |
| **ordering** | one coordinate off two rows, ordered exactly, refused across scales | answers <!--figure:ordering-answered-->4<!--/figure--> and refuses <!--figure:ordering-refused-->3<!--/figure--> of <!--figure:ordering-declared-count-->7<!--/figure-->, every one as declared | [`ORDERING_STUDY.md`](ORDERING_STUDY.md) |
| **extremum** | one coordinate over every row of a table, folded or refused | folds <!--figure:extremum-answered-->4<!--/figure--> and refuses <!--figure:extremum-refused-->4<!--/figure--> of <!--figure:extremum-declared-count-->8<!--/figure--> columns, every one as declared | [`COLUMN_EXTREMUM_STUDY.md`](COLUMN_EXTREMUM_STUDY.md) |
| **scale conversion** | a declared table of <!--figure:scales-rows-->10<!--/figure--> scales over <!--figure:scales-quantities-->4<!--/figure--> quantities | answers <!--figure:scales-answered-->7<!--/figure--> and refuses <!--figure:scales-refused-->5<!--/figure--> of <!--figure:scales-declared-->12<!--/figure-->; relates <!--figure:scales-bridged-->8<!--/figure--> of <!--figure:scales-pairs-->8,128<!--/figure--> scale pairs and refuses the rest | [`SCALE_CONVERSION_STUDY.md`](SCALE_CONVERSION_STUDY.md) |
| **conversation** | a follow-up bound to an earlier turn by licensing, not recency | binds <!--figure:conversation-answered-->8<!--/figure--> and refuses <!--figure:conversation-refused-->7<!--/figure--> of <!--figure:conversation-declared-count-->15<!--/figure--> follow-ups; a session with no memory answers <!--figure:conversation-alone-->0<!--/figure--> | [`CONVERSATION_STUDY.md`](CONVERSATION_STUDY.md) |
| **role binding and plan store** | a typed relation as one 24-bit word; a resolved follow-up kept under a digest of the whole conversation | the filler's name recovered for <!--figure:binding-recovered-->6<!--/figure--> of <!--figure:binding-declared-count-->12<!--/figure--> bindings and refused for <!--figure:binding-refused-->6<!--/figure-->; all <!--figure:planstore-replayed-->15<!--/figure--> follow-ups replay unchanged, licensing trials <!--figure:planstore-trials-first-->27<!--/figure--> → <!--figure:planstore-trials-replayed-->0<!--/figure--> | [`SUPPLIED_PORTS_STUDY.md`](SUPPLIED_PORTS_STUDY.md) |
| **typed question plans** | <!--figure:plans-frames-->29<!--/figure--> frames read an English question into typed plans over the operations above; answered only when every licensed plan agrees | the frozen language probe <!--figure:plans-probe-correct-->26<!--/figure--> correct, <!--figure:plans-probe-wrong-->0<!--/figure--> wrong, <!--figure:plans-probe-refused-->8<!--/figure--> refused; held-out <!--figure:plans-held-correct-->87<!--/figure--> correct and <!--figure:plans-held-correct-refusal-->22<!--/figure--> correct refusals of <!--figure:plans-held-total-->110<!--/figure-->, <!--figure:plans-held-wrong-->1<!--/figure--> wrong | [`SEMANTIC_PLAN_STUDY.md`](SEMANTIC_PLAN_STUDY.md) |
| **engineering languages** | formula wheels as exact exponent-vector relations, the Smith chart over the Gaussian rationals, mechanical–electrical analogy, delta–sigma modulators | 63 pre-registered questions: 53 correct, 10 correct refusals, 0 wrong, where both earlier paths answered none; wheels 41 / 41, Smith chart 16 / 16, force–voltage analogy 9 / 9 each way | [`ENGINEERING_LANGUAGE_STUDY.md`](ENGINEERING_LANGUAGE_STUDY.md) |
| **certificate frames** (Phase 63) | interval consistency at a register's held precision; the simplest fraction a decimal or a delta–sigma window pins down, answered only with a uniqueness certificate; dimensional derivation solved exactly as unique, impossible or undetermined | 26 of 33 declared questions answered and the other 7 refused as declared, 0 wrong, where the grammar answers none | [`SUBSTRATE_NATIVE_COGNITION_STUDY.md`](SUBSTRATE_NATIVE_COGNITION_STUDY.md) |
| **Python dialect** (Phase 64) | a deterministic subset of Python evaluated on the substrate — `Fraction` on a carrier coordinate, `int` on the dyadic tower, bitwise operations as reversible gate programs, `match` by Golay coset decoding — with a column-3 script re-run in a fresh `python3 -I` | 83 of 83 programs equal CPython in type and value, 26 of 26 refusals named, every script `VERIFIED True` and every mutated claim caught; 0 wrong over a 7,128-expression battery | [`PYTHON_SPEECH_STUDY.md`](PYTHON_SPEECH_STUDY.md) |
| **framed register** (Phase 96) | one codeword stored in views rotated by 0, 1, 3 and read through all of them, so the second reading is produced by the runtime | three views resolve 680,064 of 680,064 common-mode four-error reads, 0 wrong; the composition with the declared cases 658,258 of 658,812, 0 wrong; the Leech escalation on the views' soft reading adds nothing (proved); 7 of 9 marks met | [`SECOND_VIEW_STUDY.md`](SECOND_VIEW_STUDY.md) |
| **carried fork** (Phase 65) | the six equidistant candidates of a deep-hole Golay read carried with a ledger until a later decision resolves them | 0 wrong from every certified stage: 592,268 of 658,812 declared-case reads, 4,224 of 4,224 second readings, 3,840 of 3,840 unsure-set reads; 1,771 of 1,771 ties lift to a certified A₁²⁴ Leech deep hole; two declared marks missed (85.8 % against 90 % at 32 cases; the soft estimate 512 of 768) | [`CARRIED_FORK_STUDY.md`](CARRIED_FORK_STUDY.md) |
| **across wheels** (Phase 66) | the ten formula wheels solved together, a shared name one variable only across a declared junction | the 3 laws among 161 cross-wheel formulas answered and the 158 wrong ones refused, 0 wrong; 105 of 105 in-wheel derivations unchanged | [`CONNECTED_MACHINE_STUDY.md`](CONNECTED_MACHINE_STUDY.md) |
| **reverse TCT** (Phase 67) | column 1 generated from column 2: an exact term or statement over ℚ realised as English by a declared prefix-first grammar and read back; `say`, `equivalent`, `paraphrase`, `negate`, `solve`, `entails`, `bounds` taken on the mathematics | 176,617 of 176,617 battery terms round-trip, 0 collisions where the infix realiser has 5,684; every declared case as declared, 0 wrong, where the default path answered 0 of 58; 94 of 94 scripts `VERIFIED True`, 69 of 69 mutated certificates rejected | [`REVERSE_TCT_STUDY.md`](REVERSE_TCT_STUDY.md) §0–§6 |
| **reverse TCT, round two** (Phase 68) | floor quotient, remainder, `abs`, `min`, `max`, bitwise operators, Golay masks as a second sort; disjunction, so negation is closed under De Morgan; `relay:` into the planner and back | 216,723 widened and 18,500 mask terms round-trip with 0 collisions; 650 of 650 double negations certified; 20 of 20 relay cases as declared, 0 disagreements; 92 of 92 scripts `VERIFIED True`, 84 of 84 mutants rejected | [`REVERSE_TCT_STUDY.md`](REVERSE_TCT_STUDY.md) §7–§9 |
| **the integer sort** (Phase 69) | `entails over the integers:` and `bounds over the integers of x:` — floor quotient and remainder split by residue, elimination tightened over ℤ, a refutation certified by its derivation | 29 of 29 entailment and 10 of 10 bounds cases as declared, 0 wrong; 34 of 34 scripts `VERIFIED True`, 34 of 34 mutants rejected; 116 battery questions agree with brute force; `INTEGER_UNDECIDED` named where rounded elimination stops | [`REVERSE_TCT_STUDY.md`](REVERSE_TCT_STUDY.md) §10–§12 |

Three things about this table are worth stating outright.

* **Every refusal it lists was declared before the run**, and most are
  *proved* to be the right answer: `naive_order_is_not_scale_free` exhibits a
  rescaling that flips a comparison of raw numbers;
  `extremum_over_present_is_not_the_extremum` exhibits a column whose extremum
  over its filled rows is a different value at a different row; the
  conversation layer refuses the fourteen-way tie at the top of the lexicon's
  `abstract_concrete` column rather than choose a referent.
* **The planner is the default path** since Phase 63 (`--grammar` asks the
  grammar alone), and since Phase 66 one path, `GLM.py --ask`, reaches the
  engineering surface, the Python dialect and the toolbox as well without a
  flag (§19.1). `-q` still reads through the planner and the grammar.
* **Their wrong answers are named.** The planner's one held-out error is the
  element register holding iron's atomic weight as `55.84` where the answer key
  uses `55.845`: a precision fault in a register, not in the planner. The
  engineering stress set's first run is frozen at 27 correct, 1 wrong and 10
  correct refusals, and its one "wrong" answer is a formatting mismatch of the
  same value.

### 19.1 One path to every surface (Phase 66)

Until Phase 66 each surface was reached by its own flag, so a question the
machine could answer was refused whenever the caller chose the wrong one: the
default path answered none of the 53 answerable engineering questions and
none of the 83 Python programs. The **router** (`runtime/router.py`) tries
the surfaces of a declared catalogue (`runtime/toolbox.py`) in order —
the toolbox, the Python dialect, the engineering surface, the typed planner —
and gives the text to the first that *reads* it; that surface's answer or
refusal is the verdict, and `GLM.py --ask` prints its name beside it.

Two design points carry the result. First, a surface in front of another
changes a verdict only for text it reads (`route_prefix_none` in
`RequestProject/GLM/ConnectedMachine.lean`), so "the router leaves the
planner's answers alone" is a count, and the count is 0 of the 177 contract
cases diverted. Second, English can parse as Python — *what is 2 + 2* is a
comparison of a name `what` with `2 + 2` — so the Python reader asks for a
program whose loaded names are all bound, not just for a parse. Measured over
the four declared sets (382 questions), the router answers 136 more correctly
than the planner alone and adds no wrong answer.

The same round made the eight tested reasoning modules that nothing reached
(the wiring audit of §24) into **tools**: `tool moonshine`, `llvq`, `pcgs`,
`salvage`, `salvage second`, `deep dive`, and `tie break` and `stability` for
one named Lean declaration. Each names its Lean specification and study, and
the audit now reads 96 of 96 reasoning modules reached. This is reach and
wiring, not a new faculty, and the study records it as that.

### 19.2 Derivation across wheels, and what naive composition gets wrong

The engineering surface derived inside one formula wheel at a time, and so
refused hydraulic power from pressure and volume flow rate, which needs the
linear-dynamics wheel and the fluid wheel together. Taken naively, the union
of all ten wheels licenses 161 two-input formulas no single wheel does — and
by physics labels declared before the mode was built, only 3 of them are laws.
The other 158 go through an identification that is false: 79 equate a massive
body's kinetic energy and momentum with a photon's (the naive union derives
`energy = 2 * mass * speed_of_light^2`, proved in `emc2_naive`), 70 equate DC
resistance with AC impedance, and the rest equate kinetic energy with stored
heat. The algebra is exact every time; what is wrong is treating a shared
name as one measurand.

The *across wheels* mode splits every shared name into one copy per wheel
except where a declared **junction** identifies it (force and velocity
between the linear-dynamics and fluid wheels, and four more, each argued in
the study). It answers exactly the 3 laws, each naming the wheels and the
junction it crossed, and refuses the 158 with the naive answer and the
identification it would need; the 105 in-wheel derivations are unchanged.
Splitting is sound (`licensed_sound`: forgetting the copies is a linear map,
so a split derivation is a naive one), and a linear functional certifies that
the split union does not derive the photon conflation
(`emc2_refused_split`). The junction table is the first declaration in the
system that is argued rather than looked up: it declares **measurands**, which
§25.5 item 5 asked for in another form.

The new Lean file also moved the measurements that read the Lean corpus, as
every added file has (3,838 → 3,859 declarations; the relay's goal set 853 →
858 queries). The stack relay of §21 now carries 19 queries against 0 lost and
is strict on all five gates of its declared band, to 1/4, where after Phase 65
it stopped at 1/5; this is recorded as measured, not as a gain of the round.

### 19.3 Reverse Three Column Thinking: the language column generated from the mathematics (Phases 67–69)

Forward Three Column Thinking wrote column 1, the English caption, as a
template filled in by the step that ran; nothing could read it back, so
nothing could check it. Phase 67 reversed the direction on the owner's
instruction: column 2, an exact term or statement over ℚ, *generates* column 1
through a declared prefix-first grammar (`the sum of A and B`, `the negation
of A`, `the fraction P over Q`), and a declared reader parses the sentence
back. `ReverseTCT.lean` proves the realisation uniquely readable
(`render_injective`, `renderStmt_injective`) and the natural infix realiser
not; over a battery of 176,617 terms the round trip is exact with 0
collisions, where the infix realiser has 5,684. With language that reads back
exactly, semantic operations can be taken on the mathematics and spoken back:
`equivalent` and `paraphrase` by polynomial normal form, `negate` exactly,
`solve for x`, and `entails` and `bounds of x` by Fourier–Motzkin elimination
with Farkas multipliers as certificates. Each answer's column-3 script
re-reads column 1 in a fresh interpreter and re-checks the certificate; a
mutated certificate is rejected every time.

Phase 68 widened the fragment (floor quotient, remainder, `abs`, `min`, `max`,
bitwise operators, Golay masks as a second sort with count-first literals),
added disjunction so that negation is closed under De Morgan, and closed a
loop: `relay:` hands what column 2 holds to the planner as a question in the
planner's language and realises the answer back as sentences
(`ReverseTCTTwo.lean`: the widened and clause grammars uniquely readable, case
splits exact, Python's floor-remainder convention). Phase 69 added the integer
sort: a floor quotient or remainder of a variable by a constant is split into
one case per residue, each case decided by elimination with every row
tightened over ℤ, and where rounded elimination stops the answer is the named
refusal `INTEGER_UNDECIDED` (`ReverseTCTThree.lean`: the residue split exact
and exhaustive, the tightenings exact, the derivation sound). Over ℚ the same
29 integer questions get 20 refusals and 9 different answers — `x > 2` does
not entail `x ≥ 3` there — which is the measured reason the sort is declared
in the question rather than guessed.

Phase 79 completed the integer decision
([`INTEGER_DECISION_STUDY.md`](INTEGER_DECISION_STUDY.md)): where round three's
elimination and witness search both left a case open, the Omega test — exact
equality elimination, the real and dark shadows and the splinters — now
decides it, returning an integer point or a refutation tree that the column-3
script checks by arithmetic alone (`IntegerDecision.lean`). All 22 declared
questions that round three refused are answered as declared, 0 wrong, and a
300-system battery agrees with enumeration of the box; `INTEGER_UNDECIDED` is
kept only past a declared search limit.

### 19.4 The stepwise planner

The typed planner answers one question with one plan. It held the atomic
number of iron and it decided primality, yet *is the atomic number of iron
prime?* was refused, because that is two steps. Phase 72 made the planner the
**executive of a chain** ([`STEPWISE_PLANNER_STUDY.md`](STEPWISE_PLANNER_STUDY.md)):
a compound question is read at its operator words, function forms, predicates
and *then*; every bracketing is a reading, every leaf one planner question,
and the answer is given only when every licensed reading agrees. A goal —
*given voltage = 12 and resistance = 4, what is the power?* — is read over the
axioms of the formula wheels; every derivation from the givens to the target
is computed, the givens must be consistent and every derivation must agree
(`INCONSISTENT_GIVENS`, `DERIVATIONS_DISAGREE`), and the steps nobody asked
for are marked *stitched*. Every step carries its own three columns and is
admitted only through a step gate; the chain's column-3 script reads both
columns of every step back with its own readers and recomputes each value in
a fresh interpreter. `StepwisePlanner.lean` proves the admissible derivation
evaluates to the model's value, that disagreement refutes every model, and
that the fallback is conservative — the stepwise planner is consulted only
after the planner refused, so it never changes an answer the planner gave.
All eight marks were met on the first reading, with the first-found control
answering the cases the veto refuses.

The rounds that followed widened what the chain reads, each with its corpus
and marks declared before its code, each with 0 wrong answers:

| phase | what the chain learned to read | study |
|---|---|---|
| 73 | *how many more*, parity, means; givens with units through a declared exact unit table; register values feeding a wheel; offset and inexact units refused by name | [`STEPWISE_TWO_STUDY.md`](STEPWISE_TWO_STUDY.md) |
| 76 | a register value's stated precision carried to the answer as an exact interval, and *exact* said only when a held value cancels | [`HELD_PRECISION_STUDY.md`](HELD_PRECISION_STUDY.md) |
| 84 | comparatives through a declared register field, *how many more* electrons, tera and pico, sums, means and parity counts over every element or a declared class | [`STEPWISE_THREE_STUDY.md`](STEPWISE_THREE_STUDY.md) |
| 85 | the median, the ends and the rank of a column; over a column with holes, the exact interval every completion lands in, or `COLUMN_HOLE` for a side no bound closes | [`HOLE_FOLDS_STUDY.md`](HOLE_FOLDS_STUDY.md) |
| 86 | kinds of quantity beside dimensions (a hertz is not an angular velocity, a newton metre not an energy); Celsius and Fahrenheit read as a level or a difference; the SI's exact `h` and `c` supplied | [`MEASURANDS_STUDY.md`](MEASURANDS_STUDY.md) |
| 87 | a register of measurands: a first ionization energy read as the energy of the photon that ionizes the atom; a power carried across a motor, generator, pump or turbine only through a stated efficiency in (0, 1]; the elementary charge exact | [`MEASURAND_REGISTER_STUDY.md`](MEASURAND_REGISTER_STUDY.md) |

Two findings of these rounds are corrections, and are kept as such. Phase 86
found that five declared answers of round two fed a melting point — a
temperature level — to `energy = mass · specific heat · temperature`, which
reads a difference; they are amended to `LEVEL_AS_DIFFERENCE`, and one mark of
the held-precision study, whose two witnesses were that conflation, is no
longer met. And Phase 87's naive control — a conversion read as an identity,
the efficiency dropped — answers 7 declared conversion cases, every one of
them wrongly. The facts the planner quotes are proved: the mean order-free
and bounded and a monomial law unit-invariant exactly when it is
dimensionally homogeneous (`StepwiseFrames.lean`), the hole bounds attained
and the open side genuinely open (`HoleBounds.lean`), a level fed as a
difference dependent on the zero of the scale (`MeasurandKinds.lean`), and a
declared conversion never giving out more than it takes in
(`MeasurandRegister.lean`).

### 19.5 The loop through the planner

Every surface of §19.1 answered its question alone. A question whose second
step depends on the *value* of the first answer — keep asking until the
answer crosses a bound; solve this equation for the quantity just derived —
had no reader: the router sends a question to one surface. Phase 88
([`PLANNER_LOOP_STUDY.md`](PLANNER_LOOP_STUDY.md)) built the bridge in both
directions. The Python dialect gained three builtins that call the rest of
the machine and return exact values — `derive(target, (name, value), …)`
(the stepwise planner's goal mode), `ask(question)` (one stepwise question:
a register lookup, a composition, a comparative) and `solve(var, equation,
…)` (the reverse surface's linear solve) — and a declared frame (*what does
`E` return*, *is `E` true*) hands a question about a Python expression to
the evaluator. The loop is then the program's own control flow:

```python
r = 1
while derive("current", ("voltage", 12), ("resistance", r)) >= 1:
    r = r + 1
r
```

answers 13 after thirteen goal derivations; a branch on a derived power
chooses which reverse equation is solved; a solved voltage feeds a derivation;
a register value feeds a wheel. The program's column-3 script trusts none of
it: for each call it re-runs the sub-answer's **own** script in a fresh
interpreter, checks the value is bound to that record (and, for a solve,
substitutes the value into the equation and checks it is the only root),
writes the checked answers into a table and re-runs the program under CPython
against the table. `PlannerLoop.lean` proves why that is enough
(`run_eq_of_agree`: a table agreeing with the oracle on every asked key gives
the same verdict) and that no answer rests on a refused call
(`run_eq_none_of_refused`). 44 of 44 declared cases as declared, 0 wrong;
through the router 29 of 29 answer cases are answered where 0 were before; all
66 declared mutations — a lie in a returned value, a consistent lie in a
sub-answer's record, a changed final claim — are rejected, each at the check
written for it. The same questions asked in English are answered by none of
the surfaces, which is the first measured instance of the reach that item 9 of
the open list asked about (a tool a problem-driven front end reaches and the
kind-driven dispatcher does not); the supplied reverse-call planner is still
not promoted.

### 19.6 Questions written outside the project (Phase 89)

Every corpus above was written by the project. Phase 89 took two sets the
owner supplied ([`QUESTION_SET_B_STUDY.md`](QUESTION_SET_B_STUDY.md)): Set B,
14 items each with an expected status and refusal code, and Outside O1, 112
engineering, physics, chemistry, signal-processing, information-theory,
element, nuclear, logic and meta questions written to find boundaries. As
written, the router read none of the 126. Declared question frames, each
answer re-derived by its own column-3 script before it is printed (a reading
whose script fails is refused), now read all 14 Set B items — 14 of 14 by
audit, protocol +10 — and 27 of the 112 outside questions, answered or
correctly refused exactly, with **0 confidently wrong**. The audit disputes
one of the file's own expectations: for `3x + 5y = 1` it expects the integer
procedure to give up, where `gcd(3, 5) = 1` decides it (`x = 2, y = −1`;
`int_linear_solvable_iff` in `QuestionSetB.lean`). The other 85 outside
questions are located boundaries, classed in a Capability Failure Matrix:
explanations (32), derivations and proofs (18), questions about the GLM's own
engineering (18), answers that are formulas in letters (13), designs (3) and
one transcendental equation needing arctan. In the same round `GLM.py -q` was
routed through the multi-surface router, and all 177 contract questions give
identical output through it and through the typed planner's old path.

### 19.7 Typed operators (Phase 90)

A formula wheel is a monomial, so `power = voltage * current` multiplies
magnitudes. That is right for direct current only. Phasors carry three
powers of one dimension, and vectors carry a dot product and a cross product
of one dimension. Phase 90 ([`TYPED_OPERATORS_STUDY.md`](TYPED_OPERATORS_STUDY.md))
computes them exactly over the Smith chart's Gaussian rationals.

* Complex power is `S = V conj(I)`, or `|I|^2 Z` through an impedance. Its
  real part is the real power in watts, its imaginary part the reactive
  power in vars, and its magnitude the apparent power in volt-amperes. The
  power factor comes with its sense, lagging or leading.
* The power triangle is solved from any two sides. The sign of the reactive
  power is refused (`PF_SENSE_UNDECLARED`) when neither *lagging* nor
  *leading* is stated.
* The work and the mechanical power are dot products. The torque is the cross
  product.
* The watt, the var and the volt-ampere are kind-restricted names, as the
  joule and the newton metre became in Phase 86.

43 of 43 declared questions came out as declared, with 0 wrong. The router
answered none of them before the round. A monomial control answers 15 of
them wrongly. The facts the round rests on (the triangle, the power factor's
range, the undetermined sign, Lagrange's identity, and when a product of
magnitudes is right) are proved in `TypedOperators.lean`.

### 19.8 Frames from a declaration (Phase 91)

Every widening of the stepwise planner before Phase 91 was a hand-written
frame. Phase 91 ([`DECLARED_FRAMES_STUDY.md`](DECLARED_FRAMES_STUDY.md))
generates the fold frames from one declaration: a table of frame entries,
each a template with typed slots, the vocabularies its slots accept, the
scopes it may be read over and the tree it builds. Restricted to the entries
of the earlier rounds, the generated reader reads 638 of 638 texts exactly as
the hand-written readers did.

The widenings are entries in the declaration: the `k`-th largest and
smallest value and the quartiles (bounded under holes by the order-statistic
rule of round four), superlatives and the top `k`, the bounds on a sum, a
mean or a parity count over a column with holes, the present-rows parity
count, *the metals* and *the rare earths*, the remaining exact SI prefixes,
and *heavier* and *lighter* over the molecule table. A sum or a mean is
bounded only through a declared physical range of its column, and each range
is argued (the Pauling electronegativity in `[0, 3.98]`, the first ionization
energy in `[0, 24.587]` eV). A column with no declared range is refused
`RANGE_UNDECLARED`.

54 of 54 declared questions came out as declared, with 0 wrong. Removing the
new entries gives every case its earlier verdict back. Through the router
the machine answered 5 of the 54 before and 41 after. The bounds and their
sharpness are proved in `DeclaredFrames.lean`.

### 19.9 Discourse state (Phase 92)

The conversation layer of Phase 55 bound a follow-up to one substituted name
or refused, and its sharpest refusal was a tie: fourteen rows attain the top
of the lexicon's `abstract_concrete` column, and *describe it* has fourteen
equally good referents. Phase 92
([`DISCOURSE_STATE_STUDY.md`](DISCOURSE_STATE_STUDY.md)) states what *the
answer for several rows at once* is before building it: a fold whose end is
attained by several rows produced a set, a later *it* or *them* names the
set, and the answer is the column of the rows' own answers, each given by the
asker that would answer it written out. A row that does not answer is a hole
and refuses the column, as a hole refuses a fold. The same layer reads *the
one before that*, the plurals *them* and *both of them*, and *why?*, which
explains the turn before from the record and computes nothing. Its licence is
the multi-surface router, so a follow-up whose rewritten question only the
typed or the stepwise planner reads is bound, and a text the machine answers
as written is answered as written.

29 of 29 declared follow-ups came out as declared, with 0 wrong; Phase 55's
layer gives 0 of the 20 new-behaviour cases as declared, and the session
alone as the licence 0 of the 5 surface answers. Every column cell equals the
answer its row gets asked alone. `DiscourseState.lean` proves the operation a
conservative extension of Phase 55's — on a conversation in which no turn
produced a set the two coincide — and that a column is a produced set every
row of which answers.

### 19.10 The register against the world (Phase 93)

The planner's one known wrong answer had been the element register holding
iron's atomic weight as `55.84` against the standard `55.845`, found because
one question happened to reach it. Phase 93
([`REGISTER_WORLD_STUDY.md`](REGISTER_WORLD_STUDY.md)) reads the whole register
against two outside sources, fetched once and frozen with their URL, date and
digest — the CIAAW 2024 standard atomic weights and the NIST Atomic Spectra
Database's first ionization energies and ground configurations — at the
precision each side is held to, and never writes to the register. Each of the
354 cells gets one of six verdicts: it agrees, it agrees only at the
register's stated precision (some value both allow exists), it is
discrepant, or one side or both are silent. Every atomic weight with a
standard agrees (73 outright, 11 at stated precision); 24 ionization energies
and one configuration (lawrencium) are discrepant. 24 of 24 declared
questions came out as declared, with 0 wrong, where the machine answered 2
before, and 186 of 186 injected errors are caught.

The same round made the chemistry completion gate survive its own selection:
a rule is admitted only if it still halves the error when the choice of rule
is held out too. The covalent-radius rule is demoted and the
electron-affinity rule narrowed to the main group, so the completed view of
§18.2 holds 1,344 cells rather than 1,442. `RegisterWorld.lean` proves the
verdict an exact reading of interval overlap (a correct rounding is never
discrepant), that a molecule is discrepant only if an element is, that a
configuration's occupation ignores the order of its subshells, and that a
stricter gate fills no cell a looser one left empty.

### 19.11 The third sort and the imperative grammar (Phases 94 and 95)

Reverse Three Column Thinking (§19.3) spoke terms over numbers and Golay
masks, and `let` programs; of the 83 Phase 64 value programs it could say 36.
Round 7 of the order of work added the two things the rest were made of.

**The third sort** (Phase 94, [`THIRD_SORT_STUDY.md`](THIRD_SORT_STUDY.md)).
Strings, tuples and ranges became terms, each literal spelled with its count
before its items (*the string of five characters capital g, small o, …*),
with slices, items, concatenation, repetition, `len`, `sum`, `ord`, `chr`,
`min` and `max`, an exact evaluator of its own (CPython's slice clamping
written out, code-point arithmetic) and a column-3 script. 28 of 28 declared
sentences were said as declared, where 0 were before, and a battery of 1,116
terms reads back with 1,116 distinct sentences. The Python dialect was
widened in the same round — string methods over code points, refused
`OUTSIDE_SUBSTRATE` where Unicode's tables would be needed, and lists and
dicts admitted as immutable snapshots with every in-place change refused by
name — and 63 of 63 declared programs equal CPython in type and value.
`ThirdSort.lean` proves count-first literals uniquely readable for any item
spelling that is, and that a range's membership, length and total and
CPython's slice indices are what the evaluator says.

**The imperative grammar** (Phase 95,
[`IMPERATIVE_GRAMMAR_STUDY.md`](IMPERATIVE_GRAMMAR_STUDY.md)). Seven Phase 64
programs had state — a loop, a `while`, two functions, a conditional
expression, two `match`es — and no sort could say them. The imperative
grammar spells every construct head first with every list counted: *the
program of two steps: set together two names a, b to one thousand
seventy-one, four hundred sixty-two; while b is nonzero, do one step: set
together two names a, b to b, the remainder of a and b. the result is a.*
A name that is a word of the grammar is spelled *the variable total*, and
only such a name, so every program has one sentence. The program runs on an
interpreter with CPython's semantics for the fragment — simultaneous
assignment, function-local names, `match` with guards — with every step
counted and every call's depth bounded; past either limit the answer is a
named refusal (`STEP_LIMIT`, `DEPTH_LIMIT`), as are a function that returns
nothing (`NO_RESULT`), a name read before assignment (`UNBOUND`) and a call
of the wrong arity (`ARITY`). Whether `+` is a sum or a concatenation is
decided before the program runs, by a pass over its assignments; where it
cannot be, the numeric head is written and a string reaching it is refused,
so a sentence never says *the sum* of two strings. Column 1 carries the
program, a trace of its first 24 assignments as sentences (*the variable
total equals the fraction one over two*, *… two over three*, …), the final
values and the result, and the column-3 script replays the program with an
interpreter of its own and checks all of them.

All 7 Phase 64 programs with state are now said, read back and equal to
CPython, as are 13 of 13 declared sentences word for word and 21 of 21
further programs; 41 of 41 scripts verify and 41 of 41 mutants are rejected;
a battery of 1,412 programs reads back with 1,412 distinct sentences; and a
post-hoc battery of 600 generated programs has 450 imperative answers, 0
wrong (that battery also exposed a crash on a value too large to speak; values
are now bounded at 4096 bits or characters and refused `SIZE_LIMIT` past it). Multiplying both limits by ten changes none of the 41 answers. One
mark was not met as declared: a refusal of Phase 68 (`a, b = b, 1`) is now
refused `UNBOUND` instead of `NOT_IN_FRAGMENT` — more specific, still a
refusal — and the record says so. The first code also answered `k / 2` as an
exact quotient where CPython gives a float; that was found by the
no-regression mark and true division is now refused. `ImperativeGrammar.lean`
proves the general fact behind both rounds' readability — any grammar whose
every construct is a head with a counted list of parts is uniquely readable
(`decT_encT`, `encT_injective`) — that a step limit only withholds
(`exec_mono`, `exec_agree`), and three of the Phase 64 programs themselves:
the Euclid loop returns the gcd, the accumulation telescopes to `n/(n+1)`,
and the recursion returns `n!`.

### 19.12 Second readings: a framed register (Phase 96)

Phase 65 carried the six candidates of a deep-hole Golay read as a fork and
resolved it, among other ways, by a second read of the same carrier, but only
a caller who held two reads could ask for it. Round 8 of the order of work
([`SECOND_VIEW_STUDY.md`](SECOND_VIEW_STUDY.md)) made the runtime produce the
second view itself. A **framed register** stores a codeword in views rotated
by `0, 1, 3`. A burst on the same stored positions of every view is read
through view `k` as the burst rotated by `k`, and a read carries the fork of
view 0 and prunes it by every further view.

The structure is a theorem (`SecondView.lean`). The fork of a four-error read
`c ⊕ e` is `c` and the `c ⊕ o` for the five octads `o` through `e`, so several
views allow exactly `c` and the `c ⊕ o` for the octads through the union of
their errors. One second frame can never be enough, for any permutation of
the coordinates: some four-set meets its image in three points, and any five
points lie in an octad. Three frames `(0, 1, 3)` are enough, because no octad
contains `e ∪ (e+1) ∪ (e+3)` for any four-set, which is a finite check over
the 10,626 four-sets. Measured on X1's 64 probe codewords:
* two views leave 174 bursts open, each with exactly two live candidates, as
  predicted on all 680,064 reads;
* three views resolve 680,064 of 680,064, 0 wrong;
* on weight-5 bursts outside the declared fault model, a single view is wrong
  on every read and three views refuse every read.

The composition of the declared cases with a second view, post hoc in
Phase 65, was declared and run on a fresh probe. It answers 658,258 of 658,812
with 0 wrong and leaves open exactly the reads the theorem predicts. The Leech
escalation on a soft channel built from the machine's own views is closed in
the negative. The squared distance from the views' mean to a codeword is
half the summed view distance less a constant of the read. The summed distance
is at least 8, with equality exactly on the intersection, and the likelihood
at every rate below one half falls with it. So the escalation picks the
intersection, as it did on 46,728 of 46,728 reads, and adds nothing. Seven of
nine marks were met: X1's own probe through two views resolved 4,160 of
4,224, because the register's second view reads a rotated error, and one
declared program used argument unpacking, which the dialect did not then
admit.

**The two misses re-scored (Phase 97).** Both misses were misses of the
declaration, and the next round re-declared them
([`UNPACKING_RESCORE_STUDY.md`](UNPACKING_RESCORE_STUDY.md)). The dialect now
admits argument unpacking — `f(*xs)` at a call, `def f(a, *rest)` at a
definition, each a named step re-derived in column 3 — and the refused
program is answered equal to CPython as a fresh declared case, beside 21
further programs and 10 refusals as declared, with none of 311 earlier
declared programs moved. Under independent faults the frame cannot help two
views at all: for every first error exactly 346 of the 10,626 second errors
leave the read open, whatever permutation the second view applies, which is
proved; three views resolve 84,480 of 84,480 independent reads on a fresh
probe with 0 wrong. And a register need not read all three views: reading the
third only while the fork is open gives the three-view answer on all 680,064
common-mode reads for 1,371,264 view reads instead of 2,040,192 — at the
measured price, outside the fault model, of the two-view register's 384
wrong answers on weight-5 bursts. Twelve of twelve marks were met.

### 19.13 Symbolic parameters (Phase 98)

Of the 85 boundaries the outside question set located (§19.6), the commonest
kind asked for an answer that is a formula in letters, not a number
([`SYMBOLIC_PARAMETERS_STUDY.md`](SYMBOLIC_PARAMETERS_STUDY.md)). The machine
now carries exact polynomials and rational functions over named parameters —
a multivariate gcd with a sound certificate that a gcd is trivial, radicals
and `sin`, `cos`, `tan`, `exp`, `ln` as named atoms with declared relations —
and the operation `solve symbolically for T in terms of P: EQ; EQ`, by
declared substitution or, for square linear systems of four or more, Cramer's
rule over Bareiss determinants. Every answer is gated in column 3 by
substituting it back and checking the identity exactly. The 13 class-S
outside questions are answered through the router, 0 wrong; 18 of 18
declared systems, 13 of 13 variants and 8 of 8 refusals as declared; 44 of 44
mutated answers are rejected once a control that altered nothing was made to
alter something. The one transcendental equation of the set,
`0.5ω + arctan ω = π`, is bounded exactly: ω in [3.6731, 3.6732]. A post-hoc
battery of 90 random systems found two faults no declared case reached — a
gcd that grew for twenty minutes, and a printer that wrote a numeric factor
before an unbracketed sum — and both were repaired (87 of 87 verified).
`SymbolicParameters.lean` proves the closed forms the frames answer in and
the Cramer step. Eight of eight marks were met.

### 19.14 A register in degrees Celsius (Phase 99)

Every register before Phase 99 held a ratio-scale quantity. The fourteen
ITS-90 defining fixed points with an assigned temperature are now a register
holding `temperature_C` only
([`CELSIUS_REGISTER_STUDY.md`](CELSIUS_REGISTER_STUDY.md)), and the scale
table's first offset row (factor 1, offset 273.15) carries all fourteen onto
ITS-90's own kelvin column exactly. The ordering and extremum operations
compare a Celsius reading with the element register's kelvins, and the
stepwise planner reads a Celsius value as a level, refusing it
(`LEVEL_AS_DIFFERENCE`) where a law reads a difference. 10 of 10 ordering,
3 of 3 column and 9 of 9 planner cases as declared, 0 wrong; with the offset
dropped three ordering verdicts flip and six of six planner answers are
wrong. Reported beside it: the element register's aluminium melting point is
0.036 K below ITS-90's value, left for the owner. `CelsiusRegister.lean`;
eight of eight marks were met.

### 19.15 Equations in letters past linear: elimination, cubics and radicals (Phases 103–104, 108–109, 112–116)

Phase 98 refused `NONLINEAR` any system in which an unknown appears in a
product or in two powers. Phase 103 added a second layer behind that refusal
([`NONLINEAR_ELIMINATION_STUDY.md`](NONLINEAR_ELIMINATION_STUDY.md)):
isolation through a coefficient free of unknowns, the roots of a quadratic
with their branch conditions, and elimination by resultants. It answered 9 of
the 10 declared systems with exactly the declared branches and refused the 5
declared refusals by name; its planted battery found a defect that lost
solutions, repaired before the marks were taken, and then answered only 19
of 60 random systems — most random pairs of conics leave a cubic. Phase 104
took that cubic ([`CUBIC_RADICAL_STUDY.md`](CUBIC_RADICAL_STUDY.md)): cubics
and higher numeric polynomials are answered as exact bracketed algebraic
numbers, Cardano's root in letters when the cubic has one real root, nested
square roots as towers, and a positive-root reading gives every real solution
with the substitution reading kept beside it (the owner's rule: keep both
tracks, default to the stronger). Phase 108 answered the cubic in letters with
three real roots by the homogeneous route and Viète's trigonometric form
([`CUBIC_TRIG_STUDY.md`](CUBIC_TRIG_STUDY.md)), which gave the identical triple
pendulum and three masses on four springs their squared frequencies. Phase 109
carried the normal modes to four degrees of freedom by Ferrari's resolvent
(`QuarticResolvent.lean`), named the roots from five on, decided the sign of a
discriminant by square-free factorisation (`SignFactor.lean`), and made every
route choice visible (`report routes`).

Phases 112–116 turned "no answer" into a proved negative. Numeric
polynomials up to degree 24 are factored by Zassenhaus's algorithm
([`QUINTIC_RADICAL_STUDY.md`](QUINTIC_RADICAL_STUDY.md)), and a root is said
to have **no expression in radicals**, with the theorem cited, when one of
five certificates reaches it: an irreducible factor of prime degree at least 5
with exactly two non-real roots (Phase 112); a factorisation modulo a prime
whose cycle shape no affine map has, by Galois's theorem on groups of prime
degree ([`FROBENIUS_RADICAL_STUDY.md`](FROBENIUS_RADICAL_STUDY.md), Phase 113
— it reaches `x^5 - x - 1` and Trinks's septic); an `(n - 1, 1)` element
with a power that is a transposition or a 3-cycle, by Jordan's theorem
([`PRIMITIVE_RADICAL_STUDY.md`](PRIMITIVE_RADICAL_STUDY.md), Phase 114); a
composition whose outer polynomial has none
([`COMPOSED_RADICAL_STUDY.md`](COMPOSED_RADICAL_STUDY.md), Phase 115); and, in
a degree that is not a prime power, one `(n - 1, 1)` element alone, because a
solvable primitive group has prime-power degree
([`PRIMITIVE_DEGREE_STUDY.md`](PRIMITIVE_DEGREE_STUDY.md), Phase 116). Each
step is proved in Lean (`QuinticRadicals`, `FrobeniusRadicals`,
`PrimitiveRadicals`, `ComposedRadicals`, `PrimitiveDegree`); across the
rounds the statement was given to none of the 141–201 polynomials with
solvable groups each control set held. One step is used and not proved:
Dedekind's theorem, which turns a factorisation modulo a prime into a group
element. The quintic in letters stays refused, but its refusal names a
rational point where no root is expressible in radicals.

### 19.16 Derivations with a checkable end (Phases 106, 107, 118 and 119)

Track P of the outside question set asked for derivations. Phase 106
([`DERIVATION_STUDY.md`](DERIVATION_STUDY.md)) added propositional proof
search (a terminating G4ip prover, sound and complete on its battery),
Euler–Lagrange equations, transfer functions and boundary value profiles.
Phase 107 ([`DERIVATION_TWO_STUDY.md`](DERIVATION_TWO_STUDY.md)) added eight
operations — linear information inequalities of up to four variables (an
exact Shannon-type certificate or a counterexample of linear functions of
fair bits), unique decodability and prefix codes, Hamming rate distortion
where the Shannon lower bound is tight, maximum-entropy densities, eigenvalue
problems with Dirichlet, Neumann or periodic ends, transmission coefficients,
the FFT, and the rate posterior — and answered eleven outside questions that
had been refused, keeping 29, 39 and 96 (accounts, not derivations) refused.
Every answer of these rounds carries a column-3 script that re-decides it in a
fresh interpreter and rejects a mutated claim.

Phase 118 ([`DERIVATION_THREE_STUDY.md`](DERIVATION_THREE_STUDY.md)) moved
past three of those limits: a four-variable inequality the Shannon cone leaves
undecided is tried against the Zhang–Yeung inequality (each instance
certified by one copy) and against a pool of rational distributions whose
entropies are compared exactly (the Ingleton inequality is refuted this way,
by `2·log 3 − 3·log 2 > 0`); Hamming rate distortion is answered on the whole
range by a rational test channel and a rational dual point that meet exactly;
and an eigenvalue problem with one Robin end is answered with its
characteristic equation, one root per declared interval and certified
enclosures (`NonShannon.lean`).

Phase 119 ([`DERIVATION_FOUR_STUDY.md`](DERIVATION_FOUR_STUDY.md)) closed what
Phase 118 left. **The copy lemma is now proved** for every finite distribution
(`CopyLemma.lean`: Shannon's inequalities for every entropy function, the copy
law `p(ω₁)p(ω₂)[b(ω₁) = b(ω₂)]/P(b = b(ω₁))` with its marginals and its
conditional independence, and Zhang–Yeung for every four variables with
nothing assumed). On that footing, a claim Zhang–Yeung does not decide is tried
against **chains of copies** — a copy of one variable over a set, then a copy
of the same variable over the set and the first copy (Matúš's construction) —
with an exact certificate over six variables; Matúš's inequality is proved
that way. **Five variables** are read: the exact search, the Zhang–Yeung
instances on every four of the five, and the rational laws lifted to five.
**Rate distortion for any finite distortion matrix** is enclosed rigorously:
the upper bound is a channel whose distortion is checked to be at most `D`,
the lower bound a dual point whose every exponential is a power of one
rational, both bracketed in integer fixed point, and the value printed to six
decimals only when both ends round alike. **Robin spectra** are answered at
both ends (`(ab − k²)·sin(kL) + k(a + b)·cos(kL) = 0`, one root in each
`((n − 1)π/L, nπ/L)`), with a symbolic coefficient (the spectrum given case by
case in the sign class of `h` or `hL`), with a negative coefficient on a
symbolic interval (cases in `L`), and on a symbolic interval with closed-form
bounds `(n − ½)π + arctan(hL/(nπ)) < k_nL < (n − ½)π + arctan(hL/((n − ½)π))`
(`RobinBoth.lean`).
Every declared case came out as declared (9 inequalities, 6 sources, 10 Robin
problems, 6 refusals), 25 of 25 answers verify by their scripts and 25 of 25
mutated claims are rejected, the three batteries are sound, and 10 of 10 marks
were met. What stays out of reach is counted: 8 of 40 random five-variable
claims and all 3 of Phase 118's undecided claims are still `NOT_SHANNON`.

### 19.17 Questions about the machine itself (Phase 117)

Eighteen outside questions ask about the GLM's own engineering (track M).
Phase 117 ([`META_QUESTIONS_STUDY.md`](META_QUESTIONS_STUDY.md)) answers each
from the project's documents at read time: quotes found in the studies, Lean
declarations found in the stored address book, and the premises the documents
contradict disputed in their own words; a moved quote or a renamed theorem
turns the reading into the refusal `CITATION_MOVED`. Six of the seven marks
were met: one rewording is read by an earlier frame (correctly), and one
held-out rewording is read by none.

### 19.18 Why questions, answered in the part that is decided (Phase 120)

Thirty-two outside questions ask for an explanation (track E) — why helium is
inert, why technetium has no stable isotope, why beryllium-8 falls apart, why
material implication is called paradoxical — and three more (29, 39 and 96)
were refused by Phase 107 as accounts. Phase 120
([`EXPLANATION_ANCHOR_STUDY.md`](EXPLANATION_ANCHOR_STUDY.md)) does not
produce explanations. It answers the part of each question that is decided:
measured values read from the element register or from a new nuclide register
(the AME2020 mass table and NUBASE2020, 3558 ground states frozen with the
digests of the raw files, mass excesses exact), quantities computed from them
exactly (a Q-value, a separation energy, a Slater effective charge), and
closed statements derived and, where general, proved
(`ExplanationAnchors.lean`: the RLC circuit above resonance, a filtered
derivative's bounded gain, Kripke countermodels, downward Löwenheim–Skolem,
and two certificates over register rows — beryllium-8 lies 91.84 keV above two
alpha particles, and every measured technetium isotope is heavier than a
neighbouring isobar). The account the question asks for is stated in the
answer as refused `EXPLANATION`, three premises the registers contradict are
disputed, and every answer's script embeds the rows it read and fails when a
row or the claim is altered. All ten marks were met; five of thirty-five
held-out rewordings were read, none by a wrong topic.

### 19.19 Old-style operations, learnt as a language (Phase 125)

The owner asked for operations the machine could use to *work things out* —
a sandbox, but held as a language it can reason with — starting from a note
that lays out a ladder of DevOps terms from `command` and `exit code` up to
`value stream`. Phase 125
([`OPERATIONS_LADDER_STUDY.md`](OPERATIONS_LADDER_STUDY.md)) took the note's
97 terms as a register in ten tiers, each term a declared composition of
lower ones, which the machine reads for *part of* (`pipe` is a part of
`feedback loop`, through `pipeline`), shared parts and ground overlap, and
projects onto the Geometric–Cybernetic ladder; fourteen cross-overs tie its
terms to objects the machine already held — `drift` to the exact-against-
rounded drift, `idempotence` to its fixed point, `rollback` to the reversible
gates' backward round, `retry` and `SLO` to the probe budget of §20.10,
`pipeline` to the connected router. The note's two lowest tiers became
GLM-BAT, a declared fragment of the old batch language with a machine over
an in-memory file system. Every instruction is one English sentence and back,
so a program may be written in English; the machine answers what a program
prints, leaves or exits with, whether it is idempotent, which lines are
unreachable, and whether it halts — by its trace, or by a repeated control
state, which `OperationsLadder.lean` proves sufficient
(`never_halts_of_projected_repeat`) — and refuses `UNDECIDED_WITHIN_BUDGET`
otherwise. Each answer carries a third column, a transpilation into a
standalone Python script run in a fresh interpreter, whose mutations fail.
All nine marks were met: 25 of 25 runs, 18 of 18 questions and 6 of 6 English
programs as declared with none wrong, 41 of 41 scripts verified and 158 of
158 mutations rejected. The note's suggestion that its ladder projects onto
the Geometric–Cybernetic one held edge by edge (185 of 242 composition edges
monotone, against 3/4) but not tier by tier.

### 19.20 Inert variables: halting past the control state (Phase 126)

Phase 125's machine could certify that a program never halts only by a
repeated control state, so the simplest unending loop with a counter —
`SET /A N=0`, a label, `SET /A N=N+1`, a jump back — was refused: the counter
is part of the state, and the state never recurs. Phase 126
([`INERT_COUNTER_STUDY.md`](INERT_COUNTER_STUDY.md)) forgets such a counter.
A set of variables is *inert* when every line that mentions one of them is a
lone assignment to one of them that cannot fail; then the next line, the
files, the exit code and whether there is a next step at all depend only on
the rest of the state, and `InertCounter.lean` proves that a recurrence of
the rest certifies non-termination (`never_halts_of_inert_repeat`, Phase 125's
projected-repeat theorem with the projection that forgets the store). The
machine uses it only when its first reading is undecided, so no verdict it
already gave can move except to replace a refusal. The answer names what was
forgotten — "with N forgotten (no instruction reads it except to update a
forgotten variable), the control state before step 2 recurs before step 4" —
and its third column re-checks the closure from the program text with its
own reading before re-running the forgetful recurrence. All seven marks were
met: 10 of 10 battery programs and 9 of 9 questions as declared, 8 of 8
scripts verified with 40 of 40 mutations rejected, every earlier answer kept
but the counter loop's, and no certified program halting within 200000
steps, while a loop that does halt after 40003 steps — its counter read by
an `IF` — is refused rather than certified. The rule is conservative: a
counter that only the output reads, or one read on a line no path reaches, is
still refused.

### 19.21 Counter lassos: halting and non-termination past the budget (Phase 130)

Both earlier certificates are recurrences, so neither can say *halts* for a
loop that runs past the machine's budget of 10,000 steps, and neither can say
*never* for a loop whose growing counter some line reads. Phase 130
([`COUNTER_LASSO_STUDY.md`](COUNTER_LASSO_STUDY.md)) reads such a loop as a
*lasso*: the state repeats except for its *counters* — the names some line
updates as `SET /A V=V+k` — and they come back translated by a fixed step
`d`. If every line of the pass is a counter update, a comparison of counters
and integer literals, or a line that reads no counter, then
`CounterLasso.lean` proves that the pass can be repeated from every translate
for as long as no comparison on it changes outcome (`lasso_iterate`), that
`K` passes are one jump of `K` times the pass's length (`lasso_accelerate`),
that a pass no comparison ever changes means the machine never halts
(`never_halts_of_lasso`), and that a run which halts after the jump halts
from the start after exactly the summed steps (`halts_of_jump`). The first
changing pass is computed exactly: a comparison of `e₀ + b·m` with zero keeps
its outcome between any two passes where it agrees
(`linear_neg_stable`, `linear_nonneg_stable`, `linear_zero_unique`), so it
changes first at pass 1 or at one of the two integers just past `−e₀/b`. That
comparison is a linear ranking function for the loop. The machine reads a run
this way only when both earlier readings are undecided. Asked *does it halt?*
of `SET /A N=0 / :UP / SET /A N=N+1 / IF %N% LSS 20000 GOTO UP / ECHO done`,
it now answers "yes, it halts after 40003 steps with exit code 0 (the pass
from step 2 to step 4 adds 1 to N, and was taken 19999 times in one jump,
until IF %N% LSS 20000 GOTO UP changed)", and the program's output, its
variables and its exit code are answered from the jumped run. The third
column's second interpreter re-derives the counters, every masked recurrence,
the admissibility of every line, every first change and every jump with its
own reading of the lines. All seven marks were met: 12 of 12 battery
programs and 17 of 17 questions as declared, among them loops of 40,003 to
2,000,003 steps answered *halts* and two answered *never* (one whose counter
only the output reads, one whose odd counter never reaches the zero it is
compared with); 20 of 20 scripts verified and 112 of 112 mutations rejected;
every earlier verdict kept but two refusals replaced, and every one of the
299 generated programs the earlier readings decided unchanged, while the one
they left undecided is now certified never to halt; and every verdict agrees
with a plain run of up to 2,500,000 steps. A loop whose pass writes output
and must be jumped, one whose counter is compared with a variable that is not
a counter, and one whose pass multiplies its counter by one are still
refused, and all three do halt; so is a loop whose variable grows by another
variable, which never halts.

### 19.22 Constant bounds and repeated output (Phase 131)

Two of the loops Phase 130 refused do halt: one prints a line on every pass,
and one compares its counter with a variable that is not a counter. Phase 131
([`CONSTANT_BOUND_STUDY.md`](CONSTANT_BOUND_STUDY.md)) reads both.
`ConstantBound.lean` collects the lines a run writes (`wrun`, which is the
plain run once the lines are forgotten, `wrun_fst`) and proves that a pass
whose steps commute with the translation and whose written lines read no
counter writes the first pass's block on every pass, so `K` passes write it
`K` times over (`wrun_pass`, `lasso_output`, `halts_of_jump_output`). A
translation never moves the part of the state that is not a counter
(`shift_fst`), so a bound read from it at one step of a pass is the same at
that step of every pass, and a comparison against it is Phase 130's linear
form with the bound folded into the constant term (`testC_equivariant`,
`const_bound_linear`). The machine now jumps a writing pass when no line on it
writes a counter and the output stays within 100,000 lines, appending the
skipped blocks, and reads `%L%` as the literal of `L`'s value at that step
when `L` is not a counter and holds an integer. Asked *what does it print?* of
a loop that prints `tick` fifty thousand times and then its counter, it
answers "it prints "tick" (50000 times), "50000"", the end of a run of
150,004 steps of which the jumped reading executed ten. The study declared ten programs by hand before the code
existed: all ten have the declared verdict, step count, outputs and exit code,
but for two of them the declared jump named the wrong pass — the hand
computation looked for the first recurrence at the loop's label, while the
masked state first recurs one line later — so the battery mark was missed
and recorded as such. Every other mark was met: 15 of 15 questions, 18 of 18
scripts verified and 112 of 112 mutations rejected, every earlier answer kept
except the two refusals the round set out to replace, every generated program
unchanged, and every new *halts* equal to a plain run. A pass that prints its
counter, an output past the bound, and a comparison of text are still
refused; the first two halt, the third does not.

### 19.23 Passes that print a counter, long output, and the diagnosis of a refusal (Phase 132)

Phase 131 left two halting loops refused — one prints its counter on every
pass, one would print half a million lines — and every loop whose growth is
not a translation refused without a reason. Phase 132
([`AFFINE_OUTPUT_STUDY.md`](AFFINE_OUTPUT_STUDY.md)) reads the first two and
explains the third. `AffineOutput.lean` drops Phase 131's hypothesis on what a
step writes: a pass from a translate writes the first pass's lines as read
from the translated states (`wrun_pass_shifted`, `lasso_output_affine`,
`halts_of_jump_affine`), and a line written from a template fills each hole
with `x_i + m·d_i` (`render_hole`, `templated_block`), so the skipped output
of a pass that prints `%N%` is an arithmetic progression in closed form. The
machine reads each `ECHO` as such a template and jumps the pass; the loop
that prints 1 to 20000 now *halts after 60,002 steps*, answering *what does it
print?* with `"1" … "20000" (20000 lines; the number steps by 1)`. Output past
100,000 lines is claimed in run form — blocks repeated with their integers
advancing by fixed steps — so the half-million-line loop halts after
1,500,004 steps with a claim of 208 bytes that the second interpreter decodes
itself. A refused run can now be asked *why is it undecided?*: the answer
names the loop head, the exact shape of each changing variable over its last
32 visits (translation, quadratic, geometric, irregular or text), the reason
no jump was taken, and — at the owner's suggestion — the Non-Random Coherence
Index of a straight line through each variable that is not a translation.
That figure is reported and read by nothing, and the measurement shows why:
on the quadratic counter `B = B + A` it is 0.999993, so as a gate it would
have accepted a counter that `quadratic_not_translation` proves is not a
translation, while as a description it separates near-linear growth from
geometric (0.12–0.18) and Fibonacci (0.25) growth. The exact shapes have
closed forms in Lean (`const_second_diff_closed_form`,
`const_ratio_closed_form`) and predicted the next 32 visits of all eight
shaped variables. Seven of nine marks were met: the battery of ten exactly,
the eight diagnoses exactly, every earlier answer and every generated program
unchanged, every new *halts* equal to a plain run. The two misses are in the
hand-worked expectations: one printed text, where the encoder found a
two-copy block of sixteen lines the hand computation did not consider, and a
script-size clause that forgot the checker every script carries.

### 19.24 The connected machine, second pass (Phase 136)

Phase 66 made the eight modules nothing reached into tools (§19.1). By Phase
135 the wiring audit still found every reasoning module reached, but only
because it counted the measurement command line as an entry point. Taking the
closure from the answering path alone, 24 of the 177 reasoning modules were
reached by no question. Phase 136
([`CONNECTED_MACHINE_TWO_STUDY.md`](CONNECTED_MACHINE_TWO_STUDY.md)) wired in
the four that carry an operation a caller can ask for, through six new tools
and the law register. `tool continued fraction` emits a term of a written
real only when both ends of an interval around it agree on that term.
`tool mobius` streams the expansion of `(aX + b)/(cX + d)` from those terms
by Gosper's rule and checks it against the direct expansion. The other new
tools bind a typed relation into one word and read the filler back (`tool
bind`), count reversible-gate distance (`tool gates`) and state the proved
tag floors (`tool tag length`). The law register now answers the triage fate
of the 106 unresolved laws. Both stream rules are theorems:
`GLM.CertifiedStreams.cfPrefix_certified` shows that a value inside an
interval whose ends share `n` terms shares them, and `gosper_emit_sound`
shows that an emitted term is the same for every unread tail. Checked
against references that share no code with the tools, the stream tools
agree on 43 of 43 surds, on pi, e and phi, and on 12 of 12 transforms of
quadratic irrationals. A rational written as an expression gets its
certified prefix and a refusal for the rest; the routine it replaced never
returned on such a value. Eleven declared English openings reach a tool only
after every surface has refused, and only if the tool answers. None of the
404 declared questions matches one, and the evaluation is unchanged. The
other 20 unreached modules are declared measurement-only, each with its
reason, and a test fails on any module that is neither reached nor declared.
All 8 marks were met.

### 19.25 Tool values: a tool's answer as a number in a chain (Phase 137)

Phase 136 made the tools reachable one question at a time, but a tool's
answer was not something the planner could use. *Twice the third term of the
continued fraction of pi* was refused because the stepwise planner (§19.4,
Phase 72) asks every non-numeric part of the question of the typed planner,
and the typed planner holds no continued fraction. Phase 137
([`TOOL_VALUES_STUDY.md`](TOOL_VALUES_STUDY.md)) gives the stepwise planner a
new kind of leaf. A part the typed planner refuses is read as one number a
tool computes: ten declared noun-phrase patterns cover continued-fraction
terms and folds, convergents and their parts, the nearest fraction under a
denominator bound, a gate distance, the kissing number, Leech shell counts and
moonshine dimensions. Each pattern names the tool and a selector over the
tool's figures. The step goes through the same step gate as any planner step,
and the chain's column-3 script re-runs the tool and applies the selector in
a fresh interpreter. Two new tools answer with a fraction:
`tool convergent` and `tool best approximation`. The second picks the nearer
of the last convergent and the semiconvergent by the side of their midpoint
the value lies on, and, up to a bound of 20,000, checks the result by trying
every denominator, with no continued fractions. `GLM.ToolValues` proves that
selecting from a certified prefix is sound (`select_certified`,
`fold_certified`), that the convergent recurrence gives the value of the
finite expansion in lowest terms (`cfValue_eq_conv`, `conv_det`,
`conv_coprime`), and the rules the nearer-fraction choice and its exhaustive
check use (`closer_iff_midpoint`, `nearer_of_margin`,
`farther_than_candidate`). The classical best-approximation theorem itself is
not proved. All 8 marks were met: 17 of 17 composed questions as declared,
13 of 13 chains verified and 65 of 65 mutants caught, 100 of 100 nearest
fractions equal to the exhaustive search, and no declared question or
stepwise case changed. Of twelve held-out rewordings, 10 were read and all 10
were right. Three values on the hand-written answer sheet were wrong, and
each was re-derived independently.

### 19.26 Tool verdicts, a conditional, an unrolled search, and the nearest fraction without a bound (Phase 138)

Phase 138 ([`TOOL_VERDICTS_STUDY.md`](TOOL_VERDICTS_STUDY.md)) lets a tool's
yes/no answer steer a chain. A question one tool decides — a gate target
reachable from a source, a reasoning module reached by a query, a tool value
equal to a stated number — becomes a step valued `True` or `False`, re-run by
the chain's column-3 script; a gate target the tool proves unreachable is a
`False` that carries the tool's proved reason, not a refusal. *If A, B,
otherwise C* is a new `choose` step over any verdict step, and only the
branch the test selects is built, so the other branch may name a value no
tool gives. *The first convergent of X whose denominator is above N* is
unrolled into tool-value and comparison steps closed by a `first` step that
checks every earlier test failed and the last held. The search has no
iteration cap: it is admitted because convergent denominators grow like the
Fibonacci numbers (`GLM.NearestFraction.conv_denominators_fib`,
`search_terminates`). The same file proves the classical closest-fraction
theorem (`nearest_fraction_candidates`): the nearer of the last convergent
within N and the semiconvergent below the next is a nearest fraction among
all with denominator at most N. With it and the Farey certificate
(`farey_certificate`: Farey neighbours whose denominators add past N, with
the value between them), the nearest-fraction tool checks a certificate on
every answer for every bound, and its 20,000 bound is gone. All 6 marks were
met: 14 of 14 held-out verdict questions as expected, 12 of 12 chains
verified and 53 of 53 mutants caught, and on a fresh held-out set of sixteen
rewordings 12 were read and all 12 right; Phase 137's two misses are read by
two general rules. The four still unread are left for the next fresh set.

### 19.27 Primality certificates: the primality step without a ceiling (Phase 139)

Phase 139 ([`PRIMALITY_CERTIFICATE_STUDY.md`](PRIMALITY_CERTIFICATE_STUDY.md))
removes the stepwise planner's last size ceiling on primality. Up to 10^12
the `prime` step is trial division, as before; above it the step carries a
certificate whose check costs a few modular exponentiations at any size: a
proper factor (`GLM.PrimalityCertificate.factor_witness`), a Fermat witness
that names no factor (`fermat_witness`), or a Pratt certificate — a flat list
of entries, each giving a prime, a witness of full order and the factored
`p - 1`, every factor certified by an earlier entry (`pratt_sound`, by
Lucas's theorem). The step gate checks the certificate with the runtime's
checker, which mirrors the Lean definitions line for line, and the chain's
column-3 script checks it again with its own reader. Two instances above the
old ceiling are checked by the Lean kernel (`prime_10_12_39`,
`not_prime_10_12_1`). Finding a Pratt certificate means factoring `p - 1`,
which is bounded by a declared work budget: when it runs out the step is
refused `NO_CERTIFICATE` and names the cofactor not split, so the refusal is
about work, never about the size of the number, and never a guess. All 6
marks were met: 17 of 17 held-out questions as expected (including Mersenne
primes up to `2^127 - 1`, a Carmichael number and `2^521 - 1`, refused by the
budget), 14 of 14 chains verified with 56 of 56 mutants and 41 of 41
tampered certificates caught, and 300 of 300 numbers above 10^12 agreeing
with trial division.

### 19.28 Pocklington and N+1 certificates: primes whose `p - 1` will not split (Phase 140)

Phase 140 ([`POCKLINGTON_CERTIFICATE_STUDY.md`](POCKLINGTON_CERTIFICATE_STUDY.md))
takes the refusal Phase 139 left: a prime whose `p - 1` will not factor within
the work budget. Two certificate kinds are added, each proved sound in Lean
before it was used. A Pocklington entry needs only a factored part `F` of
`p - 1` with `p < (F + 1)^2`, one witness per prime of `F`
(`GLM.PrimalityCertificate.pocklington_sound`); it certifies `2^521 - 1`,
which the kernel checks (`prime_2_521_sub_one`). On the round's first held-out
set it certified none of the five primes the old certifier refused — `33! - 1`,
`94! - 1`, `166! - 1`, `317# - 1`, `337# - 1` — because their `p - 1` has no
structure for factoring to find, and that pre-declared mark is recorded as
missed. All five have `p + 1` made of small primes, so an N+1 entry was added:
with `p + 1` fully factored, `X` of order exactly `p + 1` in
`(Z/p)[X]/(X^2 - P X + 1)` forces `p` prime, since modulo the least prime
factor `r` the units number fewer than `r^2` (`lucas_prime`; the mixed chain,
`mixed_sound`; `33! - 1` checked by the kernel). Because it was chosen from
the first set's refusals, it was scored on a second set written before it:
13 of 13 primes certified (`3·2^n - 1`, `p# - 1`, `n! - 1` up to 800 digits),
0 wrong. No answer the old certifier gave moved. 6 of 7 marks were met.

### 19.29 Elliptic-curve certificates: primes where neither `p - 1` nor `p + 1` splits (Phase 141)

Phase 141 ([`ELLIPTIC_CERTIFICATE_STUDY.md`](ELLIPTIC_CERTIFICATE_STUDY.md))
takes the refusal Phase 140 left: a prime for which neither `p - 1` nor
`p + 1` factors within the work budget. A third kind of entry uses the group of
an elliptic curve `y^2 = x^3 + a x + b` modulo `p`. The entry gives a point,
a cofactor `k` and a prime `q`, certified earlier, with `4p < (q - 1)^2`. It
is accepted when `k` times the point is an affine point and `q` times that is
the point at infinity, with every division checked. The proof
(`GLM.PrimalityCertificate.elliptic_prime`) needs only the trivial bound: a
curve over `ZMod r` has at most `2r + 1` points (`card_point_le`). Modulo the
least prime factor `r` of `p`, the arithmetic is Mathlib's Weierstrass group
law (`rep_ecAdd`, `rep_ecMulF`), so a point of prime order `q` exists and
`q <= 2r + 1`, which a composite `p` cannot meet. The run-time search finds
curves by complex multiplication: Cornacchia's algorithm, class polynomials
computed in fixed-point integer arithmetic, and a recursive descent. Nothing
in the search is trusted, because a wrong curve only fails the check. The
chain mixing all the kinds is `elliptic_sound`, and the kernel checks
`2^255 - 19` (`prime_2_255_sub_19`).

On a held-out set of 17 published numbers, written before the search existed,
it certified all 6 primes Phase 140 refused, among them the Curve25519,
Ed448 and secp256k1 field primes, both 100-digit boundary primes and the
repunit `R317`, with 0 wrong verdicts. No earlier answer moved. 5 of 6 marks
were met. The missed mark is a tampered certificate (the cofactor raised by
one) that is in fact valid: on the secp256k1 prime the search found
secp256k1's own curve, of prime order, where doubling the point keeps its
order.

### 19.30 Quadratic lassos: jumping a pass whose step grows (Phase 142)

Phase 142 ([`QUADRATIC_LASSO_STUDY.md`](QUADRATIC_LASSO_STUDY.md)) takes the
jump Phase 132 left open (§19.23): a loop whose variables do not come back
translated, because a line adds a counter to them. In
`SET /A B=B+A` with `A` a counter, `B` is an *accumulator*; each pass adds one
more to it than the pass before. The batch machine now masks accumulators
beside the counters. Pass `m` moves the state by `d + m·g`, so `K` passes move
it by `K·d + C(K, 2)·g` (`GLM.QuadraticLasso.drift_succ`,
`quadratic_accelerate`), and a comparison read along the passes is
`e₀ + b·m + c·C(m, 2)`. Its differences `b + c·m` are linear, so it is
monotone on each side of one turning pass; on a monotone stretch its sign,
once changed, never returns (`sign_change_persists`), and each comparison sees
only that sign (`cmp_of_sign`). The machine therefore finds the first pass at
which the loop's test changes by bisection on at most two stretches, jumps
there (`halts_of_quadratic_jump`), or — when no test ever changes — certifies
that the loop never halts (`never_halts_of_quadratic_lasso`). Column 3 finds
the first change by another route, from the integer neighbours of the
quadratic's real roots. One correction was made before any code: inside a pass
the linear coefficient of an accumulator depends on how many of its lines come
before the point read.

All 12 programs of a battery declared before the code came out as declared:
`sum += i` loops halt with their exact step counts and outputs (to 50,005,000
after 30,004 steps; a falling-then-rising sum that is zero again only at pass
5998), L12 — refused since Phase 130 — and two others never halt, and an
accumulator that passes 50 without equalling it is not mistaken for one that
reaches it. Geometric and cubic growth stay refused. Every earlier answer, and
all 300 generated programs, are unchanged; every verdict agrees with a plain
run; on 90,882 small quadratics the first change equals a brute-force scan. 7
of 8 marks were met; the missed one counted 20 questions where its list held
21.

## 20. Escalation and Ladders

§4 proves that loss at a layer boundary is exactly gain above it. The machine
uses that as an operating rule: when a reading at one layer cannot decide, it
escalates to a finer one, declared before it is taken and costed (directive
D13).

### 20.1 The construction ladder and the norm family

The ladder from ℤ²⁴ through D₂₄ and Constructions A, B and C, generated from
their conditions with the scalings that fill the gaps, is eleven rungs; an
escalated reading over it names **462** of 568 declared queries correctly with
**0** wrong, against **327** for the five rungs the supplied note proposed and
**283** for the best single rung
([`CONSTRUCTION_LADDER_STUDY.md`](CONSTRUCTION_LADDER_STUDY.md)). Indexed by
minimum squared norm it becomes a family of
<!--figure:normfamily-rung-count-->25<!--/figure--> rungs over
<!--figure:normfamily-norms-->12<!--/figure--> norms; the complete family is
*not* safe — it answers <!--figure:normesc-family-wrong-->1<!--/figure--> query
wrongly — so the declared retirement rule removes the rung at fault, and the
repaired <!--figure:normesc-rungs-->10<!--/figure-->-rung ladder names
<!--figure:normesc-correct-->467<!--/figure--> of
<!--figure:normesc-queries-->568<!--/figure--> with
<!--figure:normesc-wrong-->0<!--/figure--> wrong
([`NORM_FAMILY_STUDY.md`](NORM_FAMILY_STUDY.md), `NormFamily.lean`).

### 20.2 Operations other than retrieval, and the second reading

<!--figure:opesc-count-->7<!--/figure--> operations other than retrieval were
escalated under the same discipline against substrate-removed controls; every
one gains, and one — program text — answered
<!--figure:opesc-program-wrong-->14<!--/figure--> of
<!--figure:opesc-program-queries-->576<!--/figure--> queries wrongly and was
reported unsafe ([`OPERATION_ESCALATION_STUDY.md`](OPERATION_ESCALATION_STUDY.md)).
Requiring a second reading at another layer to agree removes all thirteen:
`<!--figure:secondread-shipped-->strict+margin<!--/figure-->`, the
<!--figure:secondread-adopted-->1<!--/figure--> of
<!--figure:secondread-configurations-->6<!--/figure--> declared configurations
that met all four pre-registered marks, answers
<!--figure:secondread-program-correct-->422<!--/figure--> correctly and
<!--figure:secondread-program-wrong-->0<!--/figure--> wrongly, at a counted
cost of <!--figure:secondread-given-up-->105<!--/figure--> answers given up
([`SECOND_READING_STUDY.md`](SECOND_READING_STUDY.md), `SecondReading.lean`).

### 20.3 Escalation inside the query loop

Escalation is a step of the ordinary query loop, not a separate tool: over the
whole evaluation set no answer moves and no principled refusal is converted,
while four of the declared probes are resolved above the first rung
([`QUERY_ESCALATION_STUDY.md`](QUERY_ESCALATION_STUDY.md), `EscalationLoop.lean`).
Stalled results are registered and ranked before the next re-reading rather
than after it ([`REVIEW_SWEEP_STUDY.md`](REVIEW_SWEEP_STUDY.md)), and a layer
family ships only with its refinement check — declared edges verified,
declared non-edges witnessed (directive D12,
[`CUMULATIVITY_STUDY.md`](CUMULATIVITY_STUDY.md)).

### 20.4 The deep holes

The Niemeier deep holes of the Leech lattice were classified from the
trajectories of a walk, pre-registered against controls including a
vertex-count baseline fixed in advance: the trajectory statistic beat every
control (15 of 44 against 11 for the vertex count), and the round stopped
itself because its sanity check kept only 3 of 10 labels under a bare seed
change ([`DEEP_HOLE_STUDY.md`](DEEP_HOLE_STUDY.md)). Read one layer up and
escalated over layer × budget cells, the same question passes the sanity check
10 of 10 and names 40 of 44 at the joint reading
([`DEEP_HOLE_ESCALATION_STUDY.md`](DEEP_HOLE_ESCALATION_STUDY.md)); the four
remaining failures are near misses at rank 2 and share one mechanism with the
unmet separation criterion
([`DEEP_HOLE_FAILURE_STUDY.md`](DEEP_HOLE_FAILURE_STUDY.md)). The census of the
23 root systems is searched for rather than tabulated (`Niemeier.lean`).

### 20.5 Confidence and the rate (Phases 77 and 80–82)

The complete decoder says *which* codeword; four rounds made it say *how
sure*. Phase 77 attached the absorbed decoding law to the decoder's own
readings ([`DECODER_CONFIDENCE_STUDY.md`](DECODER_CONFIDENCE_STUDY.md)):
`decode_confidence` and `agree_confidence`, computed in integers and checked
against brute-force sums over 2,112 reads with 0 disagreements, refusing `TIE`
at a deep hole (`DecoderConfidence.lean`). Phase 80 hunted for a confidence
floor that works ([`CONFIDENCE_FLOOR_STUDY.md`](CONFIDENCE_FLOOR_STUDY.md)),
with *works* declared first: the promise `P(wrong | answered) ≤ 1 − t` kept
and at least nine tenths of the right answers kept, over an exact channel
census rather than a sample. The working threshold is 9999/10000 up to a
bit-flip rate of 1/50, 999/1000 at 1/20 and none at 1/10; where none works the
machine gives a graded confidence instead of a refusal. Phase 81 gave the
second reading an exact channel measure — 164,051,805 resolved pairs reduced by
verified code automorphisms to 28 rate-independent histograms — and found that
it has a working threshold at 1/10 where the decoder alone has none
([`AGREE_CHANNEL_STUDY.md`](AGREE_CHANNEL_STUDY.md)). Phase 82 stopped asking
the caller for the rate: an exact posterior over a declared grid with a guard
point estimates it from the reads, refusing `RATE_GRID_EXCEEDED` when the guard
is most probable ([`RATE_POSTERIOR_STUDY.md`](RATE_POSTERIOR_STUDY.md)). The
soft floor keeps its promise on the prior average in 35 of 35 cells; at a
fixed true rate 37 of 525 cells break, 35 of them above the hunted grid, so
the declared expectation that the promise holds on the grid failed and is
recorded as failed. Phase 86 measured the named repairs; adopting the one that
removes the on-grid breaks is a change of contract left to the owner. Phase 89
decided it with the owner's 4-way matrix
([`CONTRACT_MATRIX_STUDY.md`](CONTRACT_MATRIX_STUDY.md)): the control, the
upper-credible rule, the session-marginal confidence and both, over 525 exact
cells in two frames. Only the upper-credible rule alone and the combined
change break no on-grid cell in either frame; the combined change keeps more
right answers (mean on-grid retention 0.6881 against 0.5562) and is the
production contract. The breaks at 1/5 remain under every variant.

### 20.6 What a reading blind to the strays must conflate (Phase 110)

A reading of distances alone at a deep hole sees the arrivals, all at the one
covering radius, and the stray spectrum
([`STRAY_BLIND_STUDY.md`](STRAY_BLIND_STUDY.md)). `StrayBlind.lean` proves that
two equal-size records are conflated by such a reading exactly when their stray
spectra agree, whatever the hole types; a reading blind to the strays as well
conflates every deep hole. On the ladder's own ensembles the predicted pairs
are the measured pairs at all four sizes — the one pair `A_1^24`/`A_2^12`, the
only two stray-free holes — and a conflated pair makes the separation
criterion fail at every spread, so the `L₃` rung cannot reach `ρ < 1` at any
measured size. That is its bearing on the open separation item of §25.5.

### 20.7 The share-carrying rungs at larger ensembles (Phase 121)

The two rungs of the ladder that carry the arrival shares, `L₂` and `L₄`,
separate `A_1^24` from `A_2^12`, so §20.6 does not settle them; at the
ladder's best cell the ratio was `ρ = 2.5943`
([`SHARE_SEPARATION_STUDY.md`](SHARE_SEPARATION_STUDY.md)). Phase 121
extended the ensembles from 1920 to 30720 starts at both seeds (614,400
exact decodes, stored as sufficient statistics) and read them with the
ladder's own statistics, reproducing its sixteen cells exactly first.
`ShareSeparation.lean` proves that sorting never increases an L1 distance, so
the share part's seed shift is bounded by the vertex-matched shift (the bound
held at all 80 measured instances), and a per-hole form of the criterion.

The pre-registered prediction — `ρ` falling by `1/√2` per doubling, to about
0.65 at 30720 starts — failed: no share-carrying cell reaches `ρ < 1`, and
the least ratio is 2.3508. The separation falls with the spread. The starts
lie far inside the covering radius, so each vertex's share tends to a
near-equal fraction `1/k`, and a sorted profile comes to read mostly the
vertex count; holes with equal counts converge on each other, and at every
extension cell the closest pair of references has equal counts. The per-hole
criterion certifies 8 of the 10 holes at 15360 and 30720 starts and leaves
exactly the two 28-vertex holes, `E_6^4` and `D_6^4`. The gate the ladder
recorded at `(L₄, 1920)` is not stable at larger ensembles (9 of 10 at 3840,
7680 and 15360 starts), which is why a gate without the criterion is reported
as an observation.


### 20.8 The configuration reading (Phase 122)

§20.7 left one pair, `E_6^4` and `D_6^4`: 28 vertices each, so once every
share is near `1/28` a sorted share list has nothing left to compare. Phase 122
([`CONFIGURATION_READING_STUDY.md`](CONFIGURATION_READING_STUDY.md)) added a
rung, `L₅`, that keeps what sorting discards. The arrival vertices are joined
as the hole's affine Dynkin diagram — one edge at squared distance `3r²`, two
at `4r²`, read from the emitted points alone — each vertex is keyed by its
component size and degree, and the arrival shares are pushed forward along the
key. `ConfigurationReading.lean` proves the pushforward non-expansive in L1
(so the seed shift is again bounded by the vertex-matched shift), computes the
uniform-limit profiles of `Ẽ_6` and `D̃_6` from their edge lists, `4/7` apart,
and proves a separation floor: the pair is at least `4/7 − δ_E − δ_D` apart
whatever the shares, with `δ` each hole's departure from uniform.

Read over §20.7's stored ensembles, the rung met all six pre-registered
marks. Every arrival set read back its declared diagram; `ρ = 0.1261` at
30720 starts and below 1 at every size from 1920; the per-hole criterion
certifies all ten reference holes. The separation no longer falls with the
spread: it climbs towards its uniform limit (`B` 0.4351 at 30720 against
`4/9` for the closest pair, `E_8^3`/`D_8^3`), and the 28-vertex pair sits
0.5768 apart. Post hoc, the uniform limits of all 23 Niemeier types are
pairwise apart (least `4/9`), so lattice item 7, once it supplies centres,
has a reading with a positive floor waiting for it.

### 20.9 The lattice round: the reading answers, all 23 types, the empty norms (Phase 123)

Phase 123 ([`LATTICE_COMPLETION_STUDY.md`](LATTICE_COMPLETION_STUDY.md)) took
three lattice items as one round under fourteen pre-registered marks, and met
ten. **The reading answers.** `L5` was put into the deep-hole answering path
under a declared rule: answer the nearest reference only when the query lies
inside half that reference's distance to the next, which
`LatticeCompletion.lean` proves makes the answer the strict nearest, and
otherwise refuse. On the escalation round's 44 queries it answers all 44
correctly with no refusal, where the joint reading of §20.4 named 40. Every
other type further than its certified radius is issued as an absence — the
per-type absence of §20.4, instantiated for the first time — which is a
theorem under a faithfulness hypothesis the held-out queries test: all 44 read
inside their own radius, so none of the 396 absences is false. A frozen-path
comparison kept the status of all 178 earlier evaluation cases. **All 23
types.** The declared walk reached the thirteen types the first round's centres
had not, within 1,280 walks, but three of its centres could not be finished by
the census's second certifying reading at the first round's patience, so 20 of
23 are certified as declared. A post-hoc re-reading with four times the
patience certifies the other three, and over all 23 the reading recognises
every type under a seed change with `ρ = 0.1929` at 7680 starts; the eight
holes whose components are all `A_n` read with zero spread, as predicted.
**The empty norms.** Construction A over short binary codes, whose minimum norm
the Lean file proves to be `min 4 d`, fills norm 2 with `D12^2` without
retiring a rung; at norm 256 both candidates answer six queries wrongly and
are retired, as predicted, so that norm stays empty.

### 20.10 The probe budget: a stopping rule for the certifying reading (Phase 124)

The census of §20.9 left three centres uncertified because its certifying
reading stopped after 60 starts without a new vertex, one vertex short of the
certificate. Phase 124 ([`PROBE_BUDGET_STUDY.md`](PROBE_BUDGET_STUDY.md))
replaced the patience with a rule: since the probe already stops the moment
the completeness certificate can be issued, a barren stop only ever ends a
reading early, so the rule has none, and stops instead on a budget fixed in
advance. `ProbeBudget.lean` proves the arithmetic: if every vertex of a hole
with `k` vertices is reached with probability at least `c/k`, the union bound
on an unseen vertex after `B ≥ (k/c) log (k/δ)` starts is at most `δ`; the
requirement grows with `k`; every deep hole has at most 48 vertices; so with
`c = 1/2` and `δ = 1/1000` a budget of 1056 serves every type. The share
hypothesis holds on every stored ensemble (least `k · p_min` 101/160). Under
six pre-registered marks, all met, the rule certified all 23 reference
centres and every deep hole reached by 256 held-out walks, never using more
than 254 starts, where the 60-start patience missed 4 of the 256.

### 20.11 Norm 256 and the hex colour (Phase 127)

Phase 123 left norm 256 empty. Phase 127
([`NORM_256_HEX_STUDY.md`](NORM_256_HEX_STUDY.md)) tried three constructions
other than the scaled `√2`-lattices, prompted by the owner's note that norm 256
could align with hex colour: one channel of a colour has `256 = 16²` values, a
minimum norm of 256 is a minimum distance of one hex digit, and a hex colour's
`16⁶ = 2²⁴` values are exactly the classes of the Leech lattice modulo twice
itself. `HexRung.lean` builds the Leech lattice rotated by `√2`: a
fixed-point-free involution of the coordinates that is a Golay automorphism,
with signs on a dodecad that meets each of its pairs once, squares to `-1`,
keeps the lattice, and makes `1 + rot` a similarity of ratio `√2`, so
`(1 + rot)(2Λ₂₄)` has minimum norm 256 and inherits the Leech quantiser. It
answered 2 of the 568 escalation queries wrongly and was retired, as was the
nearest-hex-digit rung `16ℤ²⁴` (4 wrong). The rung kept is the reading that
keeps the first hex digit of each coordinate, the coset `16ℤ²⁴ + 8`: it answers
nothing wrongly on the 568 or on 568 held-out queries, but it refuses most of
them and adds no answer on the 568. The hex colour does give a shortcut,
which held on all 2,000 points checked: the rotated rung picks out a totally
singular subspace of 4096 colours, and a point of `2C` lies on the rung exactly
when the colour of its half is one of them — twelve parity checks on six hex
digits. The round's held-out set also found what no earlier round had looked
for: the ladder Phase 123 left answers 8 of 568 new queries wrongly, with or
without the new rung, so its safety had been read on one perturbation set only.
Seven of eight pre-registered marks were met.

### 20.12 The cell guard: a ladder answer certified nearest (Phase 128)

Phase 127's held-out set found the ladder Phase 123 left answering 8 of 568
new queries wrongly. Phase 128
([`CELL_GUARD_STUDY.md`](CELL_GUARD_STUDY.md)) asked whether a rung could be
made to answer only when its answer is provably the nearest carrier, using
two distances it already has. `CellGuard.lean` proves that it can: if the
cell a query falls in holds a single carrier `c_i`, and the query's distance
to `c_i` plus its distance to the cell's centre is below the packing radius,
then `c_i` is strictly nearer to the query than every other carrier — every
other carrier lies in another cell, so at least the packing radius from the
centre. Two guarded rungs therefore never disagree, and a guarded ladder is
order-independent; the test is decided exactly, with no square root, by
`√A + √B < √R ⇔ A + B < R ∧ 4AB < (R − A − B)²`. On the standard set, the
held-out set and a third set generated after the pre-registration, the
guarded ladder answered nothing wrongly, but kept only 30, 12 and 12 of the
ladder's 467, 435 and 426 correct answers. The reason is in the carriers, not
the perturbations: a carrier outside the inscribed ball of its own cell can
never pass the guard, and at most rungs only a handful of the 142 are inside
it and alone in their cell. The third set reproduced Phase 127's finding —
the unguarded ladder answered one query wrongly — and the retirement rule,
read on two sets instead of one, retired every fine rung and left a
coarse-only ladder that was safe on the third. Eight of nine marks were met.

### 20.13 The placement guard: a certified-nearest ladder that keeps its answers (Phase 129)

The cell guard's proof needed the packing radius only as a lower bound on
how far every other carrier is from the cell's centre. Phase 129
([`PLACEMENT_GUARD_STUDY.md`](PLACEMENT_GUARD_STUDY.md)) stores that distance
itself, once per cell — the distance from the centre to the nearest other
carrier — and answers when the same two distances sum to less than it.
`PlacementGuard.lean` proves the answer is then the strictly nearest carrier
with no hypothesis on the quantiser at all, that the stored radius is at
least the packing radius for a nearest-point quantiser (so every cell-guard
answer is kept), and that the guarded ladder is order-independent. On four
query sets — the standard one, Phase 127's held-out set, Phase 128's third
set and a fourth generated after this pre-registration — where the unguarded
ladder answers 0, 8, 1 and 2 queries wrongly, the placement-guarded ladder
answered **none** wrongly, with 445, 402, 393 and 402 correct: 91 to 95 per
cent of the ladder's correct answers. The nearest carrier read alone is wrong
1, 13, 7 and 14 times on those sets; none of those queries passes the guard.
The coarse-only ladder was safe on the fourth set too, with 386 correct. All
nine marks were met. The guard certifies the nearest carrier, not the right
one: what it buys is that the ladder never names a carrier while another
carrier is nearer to the query, and `guarded_correct_of_close` states when nearest is right — when the
perturbation is shorter than half the true carrier's distance to every other.
It is measured beside the answering path, not yet in it.

### 20.14 The designed substrate: is the Golay carrier optimal, and what resolves its ties? (Phase 133)

The owner supplied a separate study, *Designed Dimensions × GLM*, asking
whether the Golay–Leech substrate is optimal for the GLM or whether a designed
dimensional system could surpass it; it is kept as supplied in
`source_material/substrate_study/`. Phase 133
([`DESIGNED_SUBSTRATE_STUDY.md`](DESIGNED_SUBSTRATE_STUDY.md)) brought its
answer into the development, on the GLM's own code. `DesignedSubstrate.lean`
proves, for every finite set of 24-bit words and every decoder into it, that
the decoder's total channel weight is at most what filling the radius-3 balls
and spending the rest at distance 4 gives (`decoder_sum_le`), that the GLM's
code meets that bound (`golay_attains`), and so that no 4,096-word design,
linear or not, decodes correctly more often at any flip rate up to one half
(`golay_optimal`). Every such design leaves at least 7,254,016 of the 2²⁴
received words at distance 4 or more (`negative_space_floor_4096`), and one
that corrects three flips corrects at most one sixth of the four-flip
corruptions (`weight4_resolved_le_4096`): the six of the sextet is a volume
ratio. Eight declared one-bit extensions of the punctured `[23,12,7]` code tie
on the channel but silently miscorrect 2,695 to 4,480 four-flip corruptions
each, where the GLM's code miscorrects none.

What can be improved is how the tie is resolved, and two new certified stages
of the carried fork (§19.1) do it with information the hard word cannot
carry: a seven-bit **sender tag**, seven parities of the carrier stored beside
it (`tag_resolves`), resolves every one of 680,064 tied reads to the sent
codeword where the hard word alone resolves none; and a **soft certificate**
of radius 8 (`soft_certificate`, sharp) resolves every read of a gentle soft
ensemble with 0 wrong and refuses every read of the carried fork's K4b
ensemble, whose noise lies outside the radius. A tag with one bit flipped
resolves 4.1 per cent of reads wrongly, so the tag must arrive intact. Seven of
eight marks were met; the eighth expected one sixth on a 64-codeword sample,
which holds only over all 4,096 codewords together. The stages are measured
beside the fork, not yet reached from a query, and outside the bit-flip regime
of 24-bit carriers holding 12 bits the optimality theorem says nothing.

### 20.15 The carrier read and the protected tag (Phase 134)

Phase 133's stages were measured beside the carried fork and reached from no
question. Phase 134 ([`PROTECTED_TAG_STUDY.md`](PROTECTED_TAG_STUDY.md))
puts them in the answering path through a new query kind, `carrier` —
`carrier 0xca97a1 tag 0x54`, with an optional sender tag, protected tag or
soft reading of 24 exact values — the first kind that reads the substrate
itself. It answers only when one candidate survives every stage (the
codeword, its twelve message bits and the flips corrected, with a column-3
script that re-reads the word by brute force over all 4,096 codewords), and
refuses as a boundary an open six-way tie and a contradicted read. Nine
declared evaluation questions came out as declared.

The protected tag answers the weakness Phase 133 measured. Two candidates of
one fork differ by an octad, and a tag of parities is linear, so how many
flipped tag bits a stage absorbs is fixed by the least tag weight over the 759
octads (`GLM.Golay24.mtag_separation`). For the seven-bit tag it is 1, and
one flip can name the wrong candidate exactly (`tag7_one_flip_misleads`).
Appending to the seven bits the parities of a code on them raises it: 3 for
the shortened Hamming `[11,7,3]` code, 5 for the `[15,7,5]` BCH code, so the
fifteen-bit tag read at radius 2 corrects two flipped tag bits
(`tag15_corrects_two`), and radius 2 is sharp (`tag15_three_flips_mislead`).
Because a wrong codeword near a read of a carrier with up to seven flips is
also an octad from the sent one, an intact tag disagrees with every wrong
answer the decoder can give there (`tag_flags_miscorrection`). Measured on
Phase 133's 680,064 tied reads, both protected tags resolve every read with up
to their radius of flipped tag bits, 0 wrong, where the seven-bit tag with one
flip answers 28,096 wrongly; on 523,204 reads with five to seven carrier
flips the decoder alone answers 409,860 wrongly and both tags none — every one
becomes a refusal. Six of seven marks were met; the seventh declared a
three-flip pattern expected to mislead radius 2, and it never did (a
consecutive pattern, run post hoc, does, as the sharpness theorem allows).

### 20.16 The shortest tag (Phase 135)

Phase 134 chose its protected tags by construction and claimed nothing about
their length. Phase 135 ([`SHORTEST_TAG_STUDY.md`](SHORTEST_TAG_STUDY.md))
asks how many tag bits a tie needs, in the development first. A Plotkin step
— a closed, octad-free set of codewords avoiding one coordinate has at most
24 words (`GLM.Golay24.octadFree_avoiding_card_le`) — shows that every tag of
six parity bits sends some octad to zero, so a tag giving every octad tag
weight `D` has at least `D + 6` bits (`tag_length_floor`): the seven-bit
sender tag is the shortest that resolves every tie (`tag7_shortest`). Both
protected tags are parities of the seven tag bits, and a seven-bit tag that
is nonzero on octads takes all 127 values on them (`tag7_octads_onto`), so a
tag of that shape is a `[r, 7, D]` code: eleven bits for one flipped tag bit,
by sphere packing, and fifteen for two, because no `[14,7,5]` code exists
(`no_14_7_5`, proved in the development by the parity extension, a residual
of nine positions and the first moment). The protected tags are therefore the
shortest of their shape (`protected_tags_shortest_of_shape`). Between the
general floor (9 and 11 bits) and these lengths a tag of another shape is
neither found nor excluded: a deterministic search found none, but its
control reached the 15-bit length on no seed of three, so for two flipped
bits that absence is weak evidence. Five of six marks were met.

### 20.17 The address read (Phase 143)

Phases 128 and 129 certified the ladder's answers but no question could reach
them: no module a query loads imported the ladder (§20.13). Phase 143
([`ADDRESS_READ_STUDY.md`](ADDRESS_READ_STUDY.md)) builds the answering path
and guards it from its first line. A new query kind, `locate`, takes a
carrier's name, a name moved by a stated amount, or 24 coordinates, and reads
the ladder under the placement guard from a per-rung table of cells and radii
stored beside three digests — of its sources, of the carriers' exact
coordinates and of itself — so a table that has drifted from the registers is
refused rather than read. The development proves, with no hypothesis on the
quantiser, that every answer of a sound table is the strictly nearest carrier
and equals a full scan (`GLM.AddressRead.read_strict_nearest`,
`read_agrees_with_scan`), that the order in which the rungs are tried does not
matter (`read_order_independent`), that the stated margin is honest
(`margin_lower`), and that an answer whose known move plus distance lies
inside the radius names the query's origin (`read_origin`). On the four query
sets of Phase 129 the new kind answers query by query what the
measurement-only read answered (445, 402, 393 and 402 correct, 0 wrong); on a
fifth set generated after the pre-registration it answers 402 and refuses 166
with 0 wrong, where the unguarded ladder answers 4 wrongly. All 12 declared
tamperings of the table are refused, and the evaluation's earlier cases keep
their verdicts. The read refuses 17 of the 142 carriers themselves, 15 of them
because another carrier has exactly the same coordinates — a property of the
registers the guard makes visible. Ten of ten marks were met.

### 20.18 Register junctions: carriers that share coordinates (Phase 144)

The address read refused 15 of the 142 carriers because another carrier has
exactly the same coordinates (§20.17). Phase 144
([`COORDINATE_JUNCTION_STUDY.md`](COORDINATE_JUNCTION_STUDY.md)) takes them by
the owner's junction method — Phase 66's rule for formula wheels, under which
a name two wheels share is one quantity only where a declared junction says so
(§19.2) — carried over from names to coordinates. The carriers at one
coordinate vector form a **junction**. No function of the coordinates names
each of its members (`GLM.CoordinateJunction.no_read_separates`), so the read
answers the junction, from a second stored table of junction radii (the
distance from a cell centre to the nearest carrier whose coordinates differ)
kept beside five digests. On a junction-sound table an answer is strictly
nearer than every carrier off its coordinates and is exactly the set a full
scan finds at the least distance (`jread_junction_nearest`, `jread_scan`),
whatever the order of the rungs, alone inside its margin, and contains a moved
query's origin when the move is inside the margin (`jread_origin`); every
Phase 143 table is junction-sound, so no earlier answer can move
(`jsound_of_sound`). What the members *are* — one object filed twice, or
distinct objects the encoding does not separate — is a declaration, argued per
junction; all four junctions of the sample are declared distinct (absorptance
and albedo, for instance, are related for an opaque surface by absorptance =
1 − albedo, a conversion rather than an identity), and an undeclared junction
is read as distinct. On the six query sets of Phase 143 no earlier answer
changes and 193 refusals become junction answers, none missing the query's own
carrier. Thirteen of the fifteen duplicates are read; the zero word's junction
is not, because every cell that holds it also holds the two carriers refused
for crowding, and the three marks that counted it were missed. Over the six
registers in full there are 104 junctions covering 387 of 1,094 carriers, none
crossing a register, and in 87 of them the members differ only in name, symbol
and gloss: the physics carrier is a dimension vector with a domain code.
Six of nine marks were met.

## 21. Addressing: The Geometry as an Index

The second of the Positioning's four questions — can language, mathematics and
program text be mapped onto the lattice — is asked most sharply of the Lean
development itself, because it is a corpus whose ground truth is known.

* **The Lean address book.** Each of the
  <!--figure:lean-declarations-->9,992<!--/figure--> declarations gets a
  deterministic Leech address computed from 24 structural counts of its
  statement, read back exactly, with nearest-by-address sharing a source file
  far more often than a SHA-256 control or a seeded reshuffle does
  ([`LEAN_ADDRESS_STUDY.md`](LEAN_ADDRESS_STUDY.md)). Determinism: yes. Meaning:
  partly — and the two are not the same thing.
* **Against plain text it loses, and the loss is recorded.** Where the names
  are available, retrieval by address is a real index and is beaten decisively
  by text search ([`ADDRESS_RETRIEVAL_STUDY.md`](ADDRESS_RETRIEVAL_STUDY.md));
  the same holds for the documents of this repository, where the address
  contributes a shortlist complete up to a stated radius rather than a better
  ranking ([`CORPUS_ADDRESS_STUDY.md`](CORPUS_ADDRESS_STUDY.md)). Most Leech
  addresses in the development are not unique, and the tie class is enumerated
  exactly ([`TIE_BREAK_STUDY.md`](TIE_BREAK_STUDY.md)).
* **Where the names are taken away, it holds.** In the anonymous register — a
  goal written in another formalisation's vocabulary, modelled by renaming
  everything outside a declared vocabulary, and proved to share no identifier
  with the corpus (`overlap_anonymise_eq_zero`) — text search and the
  identifier address book fall to the hit rate chance gives while the
  structural address keeps most of what it had
  ([`ANONYMOUS_REGISTER_STUDY.md`](ANONYMOUS_REGISTER_STUDY.md)).
* **As a stack, it helps the leader.** Given a stated confidence gate and only
  the queries the leading text faculty cannot read, the geometry carries more
  queries than it loses (18 against 0 over 1,768 queries on the current
  corpus), where a digest-and-reshuffle relay under the same gate carries 2. The gain is
  strict on all three query sets on the current corpus — but that standing
  moves with the corpus: when Phase 59 added one Lean file the goal set fell
  level, and when Phase 61 added three it rose again, and the study records
  each move rather than the best figure
  ([`STACK_RELAY_STUDY.md`](STACK_RELAY_STUDY.md), `Relay.lean`).
* **Procedures are retrievable the way numbers are**: a search loop's hard gate
  admits exactly what it can check, and the ranking's limits are measured as a
  census ([`SEARCH_LOOP_STUDY.md`](SEARCH_LOOP_STUDY.md)); the propose–check–
  refuse loop re-verifies every returned plan and carries a proof with each
  refusal ([`CONTROLLER_STUDY.md`](CONTROLLER_STUDY.md)).

* **Native wherever it can be (Phase 70).** Where a standard method tied or
  narrowly beat a native one, the native method was kept and refined (§21.1).

### 20.19 Time and the question: a tie resolved by information that comes later (Phase 145)

Every tie above ends in a refusal: six equidistant Golay codewords, a
junction no function of the coordinates can separate. Phase 145
([`TIMED_QUESTION_STUDY.md`](TIMED_QUESTION_STUDY.md)) takes the owner's
intuition that such a tie needs *time* — information a later step brings —
and that the GLM should sometimes wait for it and sometimes ask for exactly
what it needs. A tie is held open with a ledger of time steps (waited,
asked, confirmed) and is resolved only when one candidate is left, never by
choosing. `GLM.TimedQuestion` proves the rules: information only removes and
its order does not matter; under truthful answers the truth survives and a
tie left with one candidate holds it, while a tie left with none proves an
answer false; waiting cannot help when every arriving observation is constant
on the tie, so no function of the coordinates ever resolves a junction
(`no_coordinate_question_resolves`); and halving yes/no questions resolve
`n` candidates in `Nat.clog 2 n` questions, which no adaptive strategy beats
(`optimal`). Measured on the 768 forks of Phase 65's probe, waiting on later
reports of correctly received coordinates resolves every fork to the
transmitted word after 8.71 reports on average; the GLM's own halving
questions take 2.66 and never more than 3, the proved minimum for six. On the
104 junctions of the full registers waiting removes nothing, and asking for
what the coordinates do not carry (an attribute, a word of the description)
resolves all 387 runs with 0 wrong, in 3.31 questions on average against a
`Nat.clog 2` mean of 3.03. A single false answer resolves wrongly every time
unless one confirming question is put, and then it is caught every time. At
this stage the developer answers; the interactive informant is the interface
a user will later answer through. At Phase 145 the question was not yet in
the answering path; Phase 146 (§20.20) puts it there.

### 20.20 The question in the answering path (Phase 146)

Phase 146 ([`ANSWERING_QUESTION_STUDY.md`](ANSWERING_QUESTION_STUDY.md))
moves the question of §20.19 from a study into the answering path. When a
locate request ends in a tie, the GLM no longer only refuses: it puts the
one question that splits the live candidates, and the reply comes back as a
`given` clause of the form `key is answer` (separated by `;`) that the same
request re-runs with. The syntax was first `key=answer`; the first
measurement showed the infix `verify` shape read `=` as an identity, and it
was changed before the marks were taken. A reply is refused, never guessed,
when it contradicts every candidate, names an unknown question, is not one
of the offered options, or is malformed; the trace engine re-derives each
reply and checks that the question was live and actually asked. The
conversation layer gains a fourth shape, `reply`, exempt from the
"whole request first" rule. `GLM.AnsweringQuestion` proves that a reply only
removes candidates (`reply_removes`, `after_reply`), that each splitting reply
removes at least one candidate, so a dialogue of truthful replies is shorter
than the tie (`dialogue_bound`, `dialogue_length_lt`), and that one confirming question
catches a single false reply (`confirm_yes`, `confirm_no`,
`confirm_catches`). Of ten pre-registered marks, eight were met: all 198
frozen answers keep their status, all 387 junction runs (1280 questions)
resolve with 0 wrong, and the new evaluation cases pass. Two marks were
missed honestly: two evaluation counts the pre-registration had not
declared moved by four (178→182, 198→202) although no status changed, and
the shape and discourse censuses moved (3→4 shapes; one new case note)
because the reply shape is itself new.

### 20.21 The budget rule in the answering path (Phase 147)

Phase 147 ([`BUDGET_READING_STUDY.md`](BUDGET_READING_STUDY.md)) moves the
stopping rule of Phase 124 into the answering path. The certifying reading of
a deep hole now stops on its completeness certificate or after a budget of
1056 starts, never after a run of barren starts. A new query kind, `hole`,
reads one hole on request — a walk by its index, the octad-pair midpoint, the
dodecad-triangle centroid, or 24 coordinates — and refuses a lattice point, a
point below the covering radius, an uncertified reading, a wrong dimension or
a malformed request; `report deep holes` reads under the same rule.
`GLM.BudgetReading` states both stopping rules as functions and proves that a
hole certified under a patience is certified under the budget with the same
vertex set (`budget_agrees`), that the budget reading is uncertified only
when no start inside the budget carries the certificate
(`budget_refuses_only_without_cert`), and, by a concrete instance, that the
converse fails (`patience_may_refuse`). On the 256 held-out walks of Phase
124 the walk's own patience reading certified 225 holes; under the rule all
256 are certified, with 0 disagreements on the 225, 0 type disagreements with
Phase 124's stored types, and no reading longer than 174 starts. All 202
frozen evaluation answers keep their status; 8 of 8 measured marks were met.

### 20.22 The guarded read in `nearest` (Phase 148)

Phase 148 ([`NEAREST_ADDRESS_STUDY.md`](NEAREST_ADDRESS_STUDY.md)) gives the
`nearest` kind a point no register holds: a carrier moved on some coordinates
by a stated step, or 24 exact coordinates. The point is ranked by exact
squared distance against the 142 carriers of the address table, and the
guarded junction read of Phases 143–144 certifies the head of the ranking,
the margin inside which no other carrier lies, and the origin when the move
is stated and inside the margin; when the read refuses, the answer says that
no margin is certified. `GLM.NearestAddress` proves that the head of any
distance ranking is the read's answer (`ranking_head_eq_read`), that every
later carrier is outside the certified margin (`ranking_tail_outside`), and
that a move inside the margin puts the origin at the head
(`ranking_head_origin`). On the six query sets (2,982 points) the read
certified 2,362, with 0 disagreements, 0 gap violations and 0 origin
violations. Read against the code, the escalation reports did not read the
construction ladder at all, and an audit of the whole evaluation found 0
calls of its unguarded readings. 7 of 7 measured marks were met; the
pre-registered count of certified points was wrong, having been copied from
a mis-summed Phase 143 total and from the plain read rather than the
junction read.

### 20.23 The configuration reading in the other deep-hole reports (Phase 149)

Phase 149 ([`HOLE_REPORTS_L5_STUDY.md`](HOLE_REPORTS_L5_STUDY.md)) asks the
configuration reading `L5` (§20.9, Phase 123) the
questions of the three earlier deep-hole rounds, whose reports had named a
hole only with their own readings. Each report is the record of a closed
round, so its answer is kept verbatim and an `L5` clause is appended. The
first round stopped because the same hole under a bare seed change was not
recognised; at `L5` all 10 seed queries are named as themselves, and all 44
queries are answered correctly under the answer rule. The escalation gate
passes at `L5` at every one of its 8 measured sizes, already at 240 starts,
where the joint reading needed 1920. The four failures of the joint reading
are all answered correctly, and at 1920 starts `L5` meets the separation
criterion for 10 of 10 types (ρ = 0.3048). `GLM.HoleReportsL5` proves that the
answer rule fires wherever the per-type criterion certifies
(`rule_fires_of_resolvesAt`), that the gate follows query by query from the
rule (`gate_of_rule`), and that the global criterion is sufficient but not
necessary (`criterion_not_necessary`). The last is why the gate holds at 480
starts, where `L5`'s ρ is above one. The whole evaluation keeps its 212
statuses, and only the three intended texts moved. Taking column 3 also found
that the `report hole ladder` script had never verified, because its template
missed one key; this is fixed. 6 of 6 measured marks were met.

### 20.24 The question at the `nearest` ties (Phase 150)

Phase 150 ([`NEAREST_QUESTION_STUDY.md`](NEAREST_QUESTION_STUDY.md)) gives
the second refusal at a tie a question and a reply turn, after the `locate`
junction of Phase 146. When the head of a `nearest` ranking holds two or more
carriers (a certified junction, or a tie the scan found where the guarded
read refuses), the answer now ends with the declared question that splits
the head, and replies given as `nearest to X given key is reply; …` are read
in order. `GLM.NearestQuestion` proves that a reply never moves the answer
off the scan's head (`after_least`), that a tie resolved by true replies
names the carrier meant when it is in the head (`resolved_is_meant`), and
that a carrier meant outside the head is never confirmed
(`outside_never_confirmed`). Over the 321 tied points of Phase 148's sets (18
distinct heads, 48 members), true replies confirmed the member meant in 48 of
48 runs with at most two replies and no wrong answer; one false reply ended
contradicted in 48 of 48; none of the 10 points whose origin is outside the
head confirmed a member. The evaluation keeps all 212 statuses; the junction
answer keeps its old text as a prefix. 8 of 8 measured marks were met.

### 20.25 The stepwise planner's chain as a batch program (Phase 151)

Phase 151 ([`PLANNER_LADDER_STUDY.md`](PLANNER_LADDER_STUDY.md)) gives the
stepwise planner the vocabulary of the operations ladder of Phase 125. Every
answered chain is said as a GLM-BAT program: a step the machine can compute
is computed from its own earlier values, a rational held as an integer pair
(`GLM.PlannerLadder.rep_add` … `rep_div`); a register value or a given is
carried as data. The planner's claims are the desired state and the
machine's files the actual state, so drift is a planner check, and a gated
pipeline with rollback admits the chain all or nothing. `GLM.PlannerLadder`
proves that a step drifts exactly when its claimed value is not the honest
one (`drift_eq_lies`), that the pipeline promotes exactly when nothing
drifts (`promoted_iff_no_drift`), and that rollback restores the files
however far a run got (`rollback_journal`). All 174 chains among the 283
recorded texts ran without drift and were promoted, so no answer moved; a
lie in the last computed step was found and not promoted in 87 of 87
chains. The machine checks what it computes, not what it carries: 2,314 of
the 2,494 steps are carried, and a lie in a carried step was seen only
downstream, in 87 of 168 chains. 7 of 7 measured marks were met.

### 20.26 `L5` at the first round's budget (Phase 152)

Phase 152 ([`L5_FIRST_BUDGET_STUDY.md`](L5_FIRST_BUDGET_STUDY.md)) re-profiles
the escalation round's 44 queries at 240 starts, the classifier round's
budget, where Phase 149 had measured `L5` only at 1920. A 240-start ensemble
is the first 240 starts of the 1920-start one (checked for all six seeds). At
240 starts `L5` names 43 of the 44 queries correctly, names none wrongly and
refuses the sibling centre of walk 6, which lies outside its own type's
certified radius; the 10 seed queries are all named as themselves. That
query also carries the one false absence among the 397 issued, so an absence
at 240 starts is not certified for every query. No answer reads `L5` at this
budget. 3 of 3 marks were met.

### 20.27 The machine reads what it carries (Phase 153)

Phase 153 ([`CARRIED_READ_STUDY.md`](CARRIED_READ_STUDY.md)) closes the gap
§20.25 left: the machine checked what it computed but trusted what it
carried. The session's registers are now written as files the machine holds,
one line `@row.field=value;` per scalar entry (8,408 entries in 11 tables),
and the question's numbers as a file of its own; a carried step becomes a
`FIND` of its line, so a register value is no longer data the planner hands
the machine but an entry the machine finds. `GLM.CarriedRead` proves that a
line is found exactly when the entry is in the register with that value
(`find_iff_eq`), that the machine is honest below the first lie
(`machine_honest_below`), and that the first lie drifts at its own step
(`first_lie_drifts`). Of the 2,314 steps Phase 151 carried, 2,189 are now read
and 33 more computed; 92 remain carried (folds needing a sort, tool answers,
and steps whose inputs are verdicts). A lie at a register read was found at
its step 121 of 121 times, at a question read 54 of 54 (three more chains
alter a value into another number of the same question and are not seen, as
declared). The typed planner's exact computations (42 plans) and the
session's scalar field answers (7,716) run through the same machine and gate,
with column 3 of Three Column Thinking as the second interpreter: every
honest answer admitted, every altered one refused, and 697 of 697 recorded
texts unchanged. 12 of 12 measured marks were met.

### 20.28 The corpus as what the GLM knows (Phase 154)

Phase 154 ([`CORPUS_KNOWLEDGE_STUDY.md`](CORPUS_KNOWLEDGE_STUDY.md)) takes the
repository itself — every study, Lean file, script, JSON and CSV string of
prose and the members of the supplied archive — as the machine's corpus, read
by rule into folder, document, paragraph, sentence and token, with the
tier-0 sentences marked (2,187 documents, 184,118 sentences, 2,655,147
tokens). What an LLM would learn by sampled gradient steps is here an integer
count: unigrams, one- and two-token contexts, document frequencies and window
co-occurrence. Nothing is drawn at random and nothing is a float; a prediction
is the unique maximum of a count, and a tie is refused. `GLM.CorpusKnowledge`
proves that training is additive (`train_append`) and independent of the order
of the documents (`train_perm`), that a context is known exactly when it
occurs (`train_pos_iff`), that the predictor answers exactly with a strict
maximum (`predict_some_iff`) and refuses a tie (`predict_eq_none_of_tie`), and
that the integer squared cosine used for similarity lies in `[0, 1]` and is 1
exactly for proportional vectors (`sqcos_eq_one_iff`). A new query kind,
`corpus` (*corpus define …*, *corpus continue …*, *corpus similar …*), answers
through Three Column Thinking with a brute-force recount as column 3.

Of nine pre-registered marks, seven were met. Next-token accuracy on novel
held-out sentences is 21.5 per cent against 6.9 per cent for always answering
*the* (K1), and 2.7 per cent on the order control that keeps every count of the
bag and destroys word order (K2), so the counts carry order, not vocabulary
alone. Accuracy rises as the corpus collects — 16.8, 18.4, 19.4, 21.5 per cent
at a quarter, half, three quarters and all of the training documents (K4) —
and the model of the corpus equals the sum of its halves and the model of the
documents reversed (K5). Positional neighbours of the number words are number
words 61 of 120 times (K6), a plural is among the ten neighbours of its
singular for 285 of 1,099 pairs (K7), and every backwards-spelled term is
refused (K9). Two were missed: the guarded reading (K3; its amended form K3′
reaches 54.0 per cent precision, 2.5 times the unguarded accuracy, but at 10.7
per cent coverage against the 20 declared), and `define` answered 52 of 80
terms with a definitional sentence against the 64 declared (K8; the amended
K8′ answered 45 of 60 of the corpus's own marked terms and refused 58 of 60
backwards spellings, two of which — *on*, *si* — are real words). The corpus
moves the faculty **refuse** and adds a large **table**; it does not move
**derive**: counted context is a reading of what the documents say, not a
derivation.

### 20.29 The corpus's definitions graded, and a word's place on the lattice (Phase 155)

Phase 155 ([`CORPUS_DEFINITIONS_STUDY.md`](CORPUS_DEFINITIONS_STUDY.md)) asks
whether what `corpus define` answers is a good definition rather than merely
a sentence that matches a definitional pattern. The paper's own glossary
(Appendix E, 27 terms) is held out of the corpus — every sentence carrying a
gloss as a contiguous run is removed, which `GLM.CorpusDefinitions` proves
complete (`heldout_clean`) and otherwise harmless (`heldout_keeps`) — and each
answer is graded by the content words it shares with the gloss, against the
term's first mention as the control. The pattern ranking ties that control (17
against 17); ranking the same candidates by how many of the term's corpus
context words they hold beats it (26 against 17, higher on 9 terms and lower on
5), so `corpus define` now answers that way. Against a mismatched gloss the
same answers score 1 and 9, so the agreement is about the term. Only 7 of the
27 first answers agree under the two-shared-word grade, and that is reported
as a miss.

The same round gives a word of the corpus a point on the Leech lattice: its
company directly before and after the corpus's 12 most frequent tokens, as
exact integer floor-logarithms of a lift (`coord_le_cap`, `coord_mono`),
quantised by the decoder that addresses the Lean declarations and read back
exactly for all 11,157 words. The twelve number words find number words for
64 of their 120 lattice neighbours, against 1 of 120 when the same addresses
are dealt to the wrong words; a plural is not placed beside its singular
(6 of 1,100). `corpus address of seven` returns the point and its
neighbours — *six, ten, fourteen, fifteen, four, five, eight* — with column 3
recounting the coordinates from the sentences. Three of eight marks and three
of six amended marks were met.

### 20.30 Friction: what holds when the question moves (Phase 156)

Phase 156 ([`FRICTION_STUDY.md`](FRICTION_STUDY.md)) took the owner's analogy
of friction — the tiny peaks and valleys of two surfaces interacting once there
is movement — as a lens for a round of experiments on what works functionally
in the GLM, each with declared marks and a control.

**The survey.** Every one of the 222 evaluation questions was moved a little by
seven declared perturbations (a question mark, a capital, doubled spaces, the
prefixes *please* and *can you tell me*, a transposed letter, a dropped *the*)
and each run scored *hold*, *stick* (a refusal where an answer was expected) or
*slip* (a wrong answer). Surface motion holds (625 of 650 runs); lexical motion
mostly sticks; and the machine's failure under motion is a refusal rather than
a guess. 19 of the 26 slips as declared were stepwise-planner refusals the
evaluation harness cannot read; of the 7 real slips, all came from *can you
tell me*, six of them reading the *me* as the dimension `M`. `GLM.py` now
settles a question before reading it (`settle_question`): runs of spaces become
one, and a leading *tell me* is a courtesy unless *about*, *whether* or *if*
follows. It returns every evaluation question unchanged, and afterwards 1,136
of 1,291 moved questions hold and none slips; the remaining friction is
lexical — a transposed letter sticks 155 of 196.

**Contact.** The counted model continues a phrase from its last two tokens.
Weighting each candidate by how many of the prompt's content words it is
associated with (`R(c)·(1 + A(c))`, after Bowden and Tabor's real area of
contact) lowers next-word accuracy on 1,000 held-out sentences (4,201 against
4,312), but every variant beats the same score driven by a mismatched prompt,
so the signal is real and small; loaded under the count (`R(c)·(8 + A(c))`) it
gains 203 correct predictions, with a lower precision. Its continuations leave
the corpus's deepest valley — the patch's four most common endings are all
*"… same way"* (109 of 1,000 prompts), contact's most common is on 24 — and
find new ones of their own.

**Stick-slip.** A word-by-word reading that commits to the folder a sentence
comes from, holding its reading until another beats it by a quarter, never
switches more than the frictionless reader — proved for any margin
(`GLM.Friction.held_switches_le`) — and removes its flip-flops (15 returns to 1
over 138 directories), but where the reading moves for a reason it costs
accuracy (232 against 272 final readings correct). Static friction is the tool
against noise, not against information. 5 of 12 marks, 5 of 9 amended marks
and 3 of 4 fix marks were met.

### 20.31 Domain wheels with their junctions, and friction, the rest (Phase 157)

Phase 157 took two requests of the owner's at once: whether the machine now
needs more wheels or domains, joined where they meet, and the four lines
Phase 156 left.

**Domains, chosen by what fails.** A declared census read every question the
evaluation asks for the names of the 726-quantity register no formula wheel
held; `density`, `length`, `time`, `speed`, `molar_mass`, `volume`, `period`
and `angular_frequency` led it. Five wheels were built for them — uniform
motion; density, volume and amount of substance; period and the mass-spring
oscillator; inductors and the LC circuit; charge and energy over time — and
joined to the ten wheels of Phase 59 only at ten declared junctions (a shared
name is one variable only where it names the same measurand of the same
object), with the non-identities declared beside them
([`DOMAIN_WHEELS_STUDY.md`](DOMAIN_WHEELS_STUDY.md)). The frame *derive X from
Y … across domains* answers 21 of 23 declared questions with the declared law
— momentum from a mass, a length and a time; the swept volume across three
wheels; the LC angular frequency — and refuses all 9 declared refusals, with
no wrong answer. The two misses are refusals: an energy from a power and a
time is also a capacitor's stored energy across the charge junction, and the
question does not say which. The census of the union showed the junction that
does most work: the oscillator's angular frequency made one with a rotating
body's angular velocity, a modelling choice whose consequences are true of a
rotating body but were not declared (54 of 200 gained answers are declared
laws). `GLM.DomainWheels` proves the oscillator conflation derivable over the
naive union and refused once `angular_frequency` is split.

**Friction, the rest** ([`FRICTION_TWO_STUDY.md`](FRICTION_TWO_STUDY.md)). A
transposed letter, which stuck 155 of 196 moved questions, is now read back:
a refused question is asked once more with each unknown word replaced by the
known word one edit away, the most frequent first, the word's place on the
lattice (Phase 155) deciding a tie, and the respelt answer replaces the
refusal only if it answers (`GLM.FrictionTwo.reread_keeps_answer`). 194 of 196
are restored with none turned into another question, 193 of 194 typo runs
hold with no slip, and no evaluation outcome moved. Use on its own did not
earn its place — given the whole weight it overturns a much more frequent
word — the lesson of Phase 156's contact read again in spelling. The harness
now reads a `REFUSED` line. Two readings did not do what was hoped: wear on
contact's touches leaves the self-made valley of its continuations in place,
because the two-token row carves it; and a sticking margin set from how often
the leader has changed removes the flip-flops (24 returns to 1) but still
costs final readings (258 to 231). 3 of 5 domain marks and 7 of 14 friction
marks were met, with 1 of 2 amended and 2 of 2 shipped.

### 20.32 The oscillator junction, tried four ways (Phase 158)

Phase 157's census showed that one junction did most of the new work: wave
kinematics and the mass-spring oscillator shared `frequency` and `angle`, and
through Phase 66's junction between rotational mechanics and waves this made
an oscillator's angular frequency the angular velocity of any rotating body,
so the union answered `angular_frequency = power / torque`. The owner expected
the right junction to take experimentation, and Phase 158
([`OSCILLATOR_JUNCTION_STUDY.md`](OSCILLATOR_JUNCTION_STUDY.md)) declared four
— the shipped junction, `frequency` only, none, and the shipped junction with
the rotating body left out — and one rule for choosing among them, before any
was measured. The rule came from an analogy with an established system, the
method the owner set out with the friction study and now written down
([`FRICTION_STUDY.md`](FRICTION_STUDY.md) §8): the reference circle, where an
oscillator's angular frequency is the angular velocity of its own phasor, not
of a flywheel it is not coupled to. Joining `frequency` only keeps all 21
declared answers, all 9 refusals and all 249 answers the frame gave on a
declared preservation set, and gives none of the 6 rotor-chain answers; leaving
the rotating body out keeps the reference-circle identity but loses 8 of Phase
66's shaft-power answers; keeping the wheels apart loses 4 declared answers.
`frequency` only now ships, and no evaluation answer moved. The measurement
also located the defect: both junctions read a wheel as *the wave's source*,
and junctions are transitive, so the rotating body and the oscillator became
one source; which body drives the wave is a fact about the question, and a
frame that names it is left open. `GLM.OscillatorJunction` proves the rotor
chain derivable under the old junction and refused under the two repairs.

### 20.33 Thermomechanical friction: a governor, a prompt anchor, and sintering (Phase 159)

The owner's plan of 19 October 2026 asked that friction become a signal for
recovery rather than only for refusal, through a thermomechanical analogy:
heat as concentration or disagreement, and an actuation that answers it.
Phase 159 ([`THERMO_FRICTION_STUDY.md`](THERMO_FRICTION_STUDY.md)) declared
three mechanisms, each with a control and marks, and judged them
independently. A **bimetallic governor** penalises a continuation that would
re-enter a recent bigram, but only when the row is hot (its top count holds
half of its five tallest): it rests where it should, but almost never acts —
12 of 2,335 hot rows had a repeating candidate — because the self-made valley
(*the same way*, 37 prompts) is a basin many prompts fall into once each, not
a phrase one continuation re-enters. A **thermoelectric anchor** counts the
prompt's folder evidence twice where the prompt and the later words disagree:
it is the steadiest of the readers at almost no cost (switches 810 against
838, 95.5% of the informative switches kept), but it recovers nothing where it
is hot (197 against 203), because there the later words name the right
directory more often than the prompt does (68 against 39); its declared
control leaked the answer, since neighbouring sample sentences share a
directory 886 times in 1,000, and the amended control (a prompt from another
directory) is weaker. **Sintering** opens a register lexicon (1,393 carrier
names and parts) only where the corpus respelling refuses, and never on a
protected token: it reads back 727 of 735 misspelt register words, answers the
survey's *mlilisecond* question, leaves ordinary misspellings no worse, and
stops the shipped respelling turning 45 correct register words into commoner
ones; it ships, and no evaluation outcome moved. `GLM.ThermoFriction` proves
the governor's rest, the anchor's agreement lemma and that the fallback never
takes the solid reading away. The round also showed that the corpus moves
under any measurement taken on it, because the corpus is the project's own
text: a friction sample frozen by address is left open.

### 20.34 The machine sorts: order folds, ranks and top rows by counting (Phase 160)

Phase 153 gave the batch machine its own copy of the registers, so a value the
stepwise planner looked up became an entry the machine finds; but 48 fold
steps stayed carried, because GLM-BAT has no arrays and no numeric sort, and
an order statistic had no reading in it. Phase 160
([`FOLD_MACHINE_STUDY.md`](FOLD_MACHINE_STUDY.md)), Part II.2 of the owner's
plan, closes them by **counting**: a reading is at position `q` of the sorted
column exactly when at most `q` readings lie below it and more than `q` lie at
or below it (`GLM.FoldMachine.kth_eq_iff`). Counting every reading's window
costs `n²` comparisons — 43,346 lines for one question over all the
elements — so the program offers a witness for each position and the machine
checks the witness's window, `n` comparisons a position; a wrong witness
stops the run and cannot move the value (`window_unique`; rotating the
witness in 32 chains stopped 29 runs and left 3 on readings of equal value).
The top rows are checked by their stable position, the rows above plus the
earlier rows equal (`stablePos_injective`); a rank is one more than the
readings above; the bounds on a fold with holes follow `GLM.HoleBounds`; and
every declared hole is read as an absence, `FIND "@row.field="` failing
exactly when the register holds no entry there (`absent_iff`). All 48 folds
are now computed, the carried steps fall from 92 to 44, a lie at each new fold
is found at its own step, a synthetic control of 3,000 columns (ties and holes
common) agrees with the planner on all 2,188 it answers and leaves the 812 it
refuses unwritten, and 702 of 702 recorded texts are unchanged. The first
measurement missed one mark: a declared hole that pushed a position past the
readings left the fold impossible, and the machine, unable to compute it,
carried the claim; impossible shapes now stop the machine, and the amended
mark is met. The round also found the gated pipeline running under a tenth of
the budget of the run it gates.

### 20.35 The study ledger: every study as one machine-readable row (Phase 161)

With 155 studies, what each one measured, which phase it belongs to, what it
built on and what it left had become readable only by reading. Phase 161
([`STUDY_LEDGER_STUDY.md`](STUDY_LEDGER_STUDY.md)), Part II.6 of the owner's
plan, reads all of it into one ledger, with nothing typed in: each study's
own file gives its tier 0, its phase, its links, its mark counts and missed
and amended marks; the plan gives the phases that link it; the To-Do list
gives its status and follow-ups, each section reference looked up; and the
measurement cache of its recomputing module gives the stored counts and
digests. A study's predecessors are the linked studies of a strictly earlier
phase, so the relation has no cycle whatever the links are
(`GLM.StudyLedger.no_cycle`, `ledgerPred_wellFounded`). The ledger is also a
check. At the owner's request it looks up every file the documents name:
4,254 names in 195 documents, of which 11 in 7 documents did not resolve —
three test files merged into one, a PDF named without its suffix, upstream
workflow files written as if they were here, and former locations — all
corrected, and no lost file of the repository's own work; it also found that
the supplied `GLM-main.zip` and two PDFs, cited throughout, are kept out of
version control by `.gitignore`. And it compares each deciding figure's mark
count with the stored measurement it names: 7 of 10 agree, and the three that
do not count a mark (the Lean build) that the stored file does not hold. The
rule proposed to explain such differences was missed, because the figures
count their marks in more than one way, so a mark count is still quoted, not
checked. 8 of 10 marks, 1 of 2 amended.

### 20.36 Source tiers: the corpus read tier by tier (Phase 162)

A corpus reading is only as good as what it was read from, and nearly half
the corpus is supplied material: the older scripts and studies of
`GLM-main.zip` and the other files under `source_material/`, which the
owner's standing rule calls the less reliable tier. Phase 162
([`SOURCE_TIERS_STUDY.md`](SOURCE_TIERS_STUDY.md)), Part II.7 of the owner's
plan, repeats the corpus experiments on five tiers — core documentation,
code, Lean, studies and reports, archived or supplied — and on the written
tier, the supplied tier and both. Because the counted model is additive, the
three slices are three readings of one model (`GLM.SourceTiers.train_filter_add`).
The supplied tier holds 1,036 of 2,268 documents and 39% of the tokens, but
for the system's own text it is worth far less than its size: leaving it out
costs the written test 1,971 right tokens where a blind draw of the same
number of documents costs 9,629. It is not noise, though — the prediction
that the written tier alone would do as well was refuted (80,274 against
82,245), and excluding the supplied tier lowers guarded precision on written
text from 56.4% to 54.5%. Of three declared ways to count it, down-weighting
moves the guard rather than the weighting (doubling the counts doubles the
guard's support) and loses precision even when the support is counted
unweighted, while admitting the supplied tier only as a candidate that the
written tier must confirm raises precision to 57.9% and keeps 94.5% of the
answers; every confirmed answer has a written witness and nothing resting on
the supplied tier alone is confirmed (`confirm_witness`,
`confirm_eq_none_of_no_written`). `define` answers 45 of 60 of the corpus's
own bold terms, 41 of them from written sentences. Nothing in the answering
path changed; the confirmed reading waits for a frozen-path comparison. With
this round the owner set two rules: the supplied zip and PDFs stay in the
project folder as supplied and outside version control, and every file a
round creates or alters carries its date (directive D17, `tools dates`).
7 of 8 marks, 0 of 1 amended.

### 20.37 The machine works the tools out: computing what it used to repeat (Phase 163)

After Phase 160, 44 steps of the stepwise planner's answered chains were still
carried — written into the GLM-BAT program as the planner's value, so the
machine repeated them: tool answers (convergents, continued-fraction terms,
nearest fractions, gate moves), a conversion, axiom steps whose inputs it did
not hold as numbers, and `choose` and `first` steps whose inputs are verdicts.
Phase 163 ([`TOOL_MACHINE_STUDY.md`](TOOL_MACHINE_STUDY.md)), the rest of Part
II.2 of the owner's plan, has the machine work each of them out, under the
owner's note that the GLM should reason rather than look up. A real is held as
an enclosure of two fractions — `e` summed by the machine with a proved error
bound, `√m` from an integer root it checks by squaring, `π` from Mathlib's
proved twenty-digit bounds — and Euclid's algorithm runs on both ends at once:
a term is written only while the two quotients agree, and then it is a term of
every number between them (`GLM.ToolMachine.lockstep_certified`). A nearest
fraction with a bounded denominator comes with a Farey certificate the machine
checks itself, and a gate count with a breadth-first search over bit masks.
No step of an answered chain is carried any more (44 → 0); a lie at each new
step is found at its own step; a moved witness only ever stops the run; and a
held-out control of 3,000 tool questions agrees with the tool on all 2,785 it
answers and stays silent on the 215 it refuses. The Leech kissing number,
which a tool used to supply, is now counted: given only the Golay code's
twelve generator rows, the machine walks its 4,096 codewords one row-flip at a
time, counts 759 octads, and forms `128·759 + 4·276 + 24·4096 = 196,560`
(`GLM.LeechMachine.leech_kissing_from_census`); the shells it does not count
stay carried. The first measurement missed its frozen-path mark because the
three corpus answers had moved with the documents committed between the
baseline and the measurement; asked with the switch off and on in the same
run, no answer moved. 8 of 9 marks, 1 of 1 amended.

### 20.38 The Leech shells from the lattice's definition: proved, counted, and a stored number corrected (Phase 164)

Phase 163 counted the Golay code and formed the kissing number by a shapes
rule it declared; the other shells were a stored table in the `llvq` tool.
Phase 164 ([`LEECH_SHELLS_STUDY.md`](LEECH_SHELLS_STUDY.md)) defines the Leech
lattice in Lean by Conway's construction from the Golay code and proves that
every minimal vector has one of the three shapes — eight coordinates `±2` on
an octad with an even number of minus signs, two coordinates `±4`, or one
`±3` and the rest `±1` on a codeword (`GLM.LeechShells.minimal_shape`,
`minimal_even_support`, `minimal_odd_pattern`). A counting procedure given
only the definition and the weight census it walks from the generator
(`1, 759, 2576, 759, 1`) counts every shell: the number of vectors on one
codeword depends on its weight alone, and is a coefficient of a product of
one-coordinate generating functions over the squared value and the sum mod 8.
The modular theta series `E₄³ − 720Δ`, which uses no Golay code, agrees on
every shell through norm 14 (8 of 8). The stored table had the norm-12 shell
as 34,408,430,950 where the lattice has 34,417,656,000, and the GLM answered
a question about it confidently wrong; the tool now answers from the derived
count, and raises if the two derivations ever disagree. 6 of 6 marks.

### 20.39 The Leech kissing number from the lattice's definition: the minimal shell proved both ways (Phase 165)

Phase 164 proved one direction about the minimal shell and left two steps
argued: the converse of the shapes theorem, and that the count
`759 · 128 + 276 · 4 + 4096 · 24` is the number of lattice vectors. Phase 165
([`LEECH_KISSING_STUDY.md`](LEECH_KISSING_STUDY.md)) proves both in Lean. The
minimal shell is built as the image of three parameter families — an octad
with an even set of minus signs, a pair of positions with any signs, a
codeword with the position of its `±3` — and proved to be exactly the set of
lattice vectors of squared length 32 (`GLM.LeechKissing.mem_minimalShell`).
The converse, `minimal_iff`, needs no sum condition for the odd shape: the
code is doubly even, so the sum is always right. The parameter maps are
injective and their images disjoint, so the shell has 196,560 elements
(`leech_kissing_number`), on the Golay census and nothing else. The same
families, enumerated in Python, give 196,560 distinct vectors, every one in
the lattice by the definition. 5 of 5 marks; no answer moved.

### 20.40 The machine sums π: Machin's formula and the arctangent series (Phase 166)

Since Phase 163 the batch machine computed `e` by summing its series and `√m`
by checking a root, but read π as a declared constant, Mathlib's two
twenty-digit decimals. Phase 166 ([`PI_MACHINE_STUDY.md`](PI_MACHINE_STUDY.md))
has it sum π too. Lean proves Machin's formula
`π = 16 arctan (1/5) − 4 arctan (1/239)` (`GLM.PiMachine.machin`), the
error bound of the arctangent series (`arctan_series_bound`), and that the
machine's Horner loop in two integers computes the series's partial sum
exactly (`atH_arctan_sum`); the four integers the machine forms enclose π for
every number of terms (`piEnds_enclose`). Run with 40 and 12 terms the machine
takes 335 steps and leaves an enclosure about 10⁻⁵⁷ wide, nested inside
Mathlib's decimals; it certifies 53 continued-fraction terms of π where the
constant certified 19, so 33 one-step π chains the machine used to refuse are
now admitted and none is lost. Machin's formula with 237 for 239 gives an
interval disjoint from Mathlib's decimals. 6 of 6 marks; no evaluation answer
moved.

### 20.41 Adversarial replies at the `nearest` ties (Phase 167)

Since Phase 150 a `nearest` tie can put a question and read the reply. Phase
167 ([`ADVERSARIAL_DIALOGUE_STUDY.md`](ADVERSARIAL_DIALOGUE_STUDY.md)) asks
what happens when the replies are false, contradictory, repeated, unanswered,
malformed or close to two options. Over 560 adversarial runs through the
conversation no reply ever made a carrier outside the ranking's head live, and
Lean proves it for any sequence of replies (`GLM.AdversarialDialogue.adversary_least`).
The limit is exact too: a lie is caught only when no member of the head is
consistent with every reply (`contradicted_iff_inconsistent`), so a consistent
liar is confirmed on the member impersonated (118 of 118), as
`consistent_lie_confirmed` says it must be. One defect was found and fixed: a
number repeated from the turn before was read as an option number of the
confirming question, recording a confirmation nobody gave (10 wrong
confirmations after a false first reply); a yes-or-no question is now answered
by its words only (10 → 1, the one left inside the proved limit). 13 of 13
marks; no evaluation answer moved.

### 20.42 The corpus confidence curve (Phase 168)

Phase 154 found that the counted corpus model knows when it is right only at
low coverage. Phase 168 ([`CONFIDENCE_CURVE_STUDY.md`](CONFIDENCE_CURVE_STUDY.md))
declares three operating points, each chosen on a calibration fold by a rule
written before the held-out fold was read. The balanced mode meets on
held-out text the bar Phase 154 missed: 33.7% precision at 42.4% coverage, 1.6
times the unguarded accuracy, where the same guard on a model of sorted
sentences is right 3.3% of the time — the confidence is in the word order. The
sure mode holds 62.0% at 7.3% but misses its declared three-times bar (2.95),
because the held-out fold is easier and the bar was a ratio to an accuracy that
moved; the balanced mode's coverage moved 5.2 points, over the declared
tolerance. Definitions now carry a description of their own quality, but strong
answers agree with a held-out gloss only slightly more often than weak ones (4
of 15 against 2 of 8). 6 of 8 marks; the modes are measured, not wired into an
answer.

### 20.43 One evidence and result model (Phase 169)

The planner, the grammar, the toolbox, the lattice reads, the corpus and the
conversation each returned their own kind of object. Phase 169
([`EVIDENCE_MODEL_STUDY.md`](EVIDENCE_MODEL_STUDY.md)) reads every one of the
223 evaluation answers and refusals into one `Result` with ten fields: answer
or candidate set, kind of evidence, witness, theorem, certification boundary,
cost, open tie, refusal reason, reply history, and whether it was replayed.
The model's status agrees with the evaluation on all 223, where the surfaces'
own solved flag alone disagrees on two. Reading each answer beside its
column-3 replay found two real defects the evaluation, which checks answers
and not replays, could not see: the trilinear template could not replay a
triple of axis labels, and the `report language` column 3 had drifted behind
its report. Both were repaired, and 171 of 171 replayable answers now verify.
9 of 9 marks on the re-take (7 of 9 on the first); no answer moved. Re-taken
on 31 October 2026 (Phase 185) on the reconstructed model, with every cited
theorem name checked against the 9,341 declarations of the Lean build tree:
9 of 9 marks over 227 questions, 173 of 173 replays verified, 21 cited names,
none undeclared.

### 20.44 Contextual domain frames (Phase 170)

The domain wheels (Phase 157) refuse to identify a shared name, such as
`energy` or `angular_frequency`, across wheels where the identification holds
only conditionally. Phase 170 ([`CONTEXT_FRAMES_STUDY.md`](CONTEXT_FRAMES_STUDY.md))
lets a question say the context: *the energy is delivered over a time*, *stored
in a capacitor* or *in an inductor*, which oscillator is meant, or that *a
rotating body drives the wave*. Energy from power and time is then answered as
`energy = power * time` delivered and as half of that stored in a capacitor;
with the rotating body the reference-circle identity and the rotor chain come
back for that question only. Lean proves that a pin never changes an answer
given without it (`GLM.ContextFrames.pin_same_answer`) and that without the
join the identity is refused (`reference_circle_split`); over 16,215 questions
no pin changed an answer, and each energy pin resolves the same twelve
ambiguities in opposite ways. 8 of 9 marks (one missed on a mis-written
expectation); no evaluation answer moved.

### 20.45 The evidence model in use (Phase 171)

Phase 169 read every evaluation answer into one result model, but the command
line still printed its own objects and the evaluation never ran an answer's
column 3. Phase 171 ([`EVIDENCE_IN_USE_STUDY.md`](EVIDENCE_IN_USE_STUDY.md))
puts the model to use in both places. `GLM.py -q … --result` prints any answer
or refusal as the ten-field result, and agrees with the Phase 169 census on
223 of 223 questions. `python3 -m glm_universal.evaluation --replay` runs every
case the evaluation expects answered through the command line with its
column 3 replayed: 171 replays verify and 6 answers have no column 3, in about
nine minutes on eight processes. Lean proves the gate's rule: a passing gate
leaves no failed replay, and one failed replay anywhere fails it
(`GLM.EvidenceInUse.gate_sound`, `gate_fails_of_failed`). The measurement was
taken five times, and what moved between the takes was never the reading: the
corpus had not been refreshed with the previous round's Lean files, a re-pin
made a stored measurement stale, the census held a stale answer while calling
itself current, and a refresh had not read the round's own Lean file. One of
the two evaluation pins that every new Lean file used to move is now pinned on
its claim. 7 of 7 marks on the fifth take; no answer moved.

### 20.46 The open tie kept across turns (Phase 172)

Since Phase 146 a reply to the question at a tie was read only when the turn
just before it had put the question; Phase 167 measured the consequence (an
unrelated turn, then the true reply: 0 of 48 read). Phase 172
([`RESUMED_DIALOGUE_STUDY.md`](RESUMED_DIALOGUE_STUDY.md)) keeps the question
open across turns that leave it alone: the newest question put is the open
one, a reply closes it, and any other turn is passed over. The reply is bound
to the turn that put the question and rewritten to that turn's query, so a
resumed reply gives exactly the answer an immediate one gives. Lean proves
that an unrelated turn is invisible to the replies read
(`GLM.ResumedDialogue.run_strip`), so every guarantee Phase 167 proved for
adversarial replies holds for interrupted dialogues (`resumed_least`).
Measured: a reply after one, two or three unrelated turns read 183 of 183
times at the `nearest` ties and the `locate` junctions, every dialogue ending
as uninterrupted; 243 of 243 adversarial runs unchanged by the interruption;
0 of 4,683 evaluation questions taken for a reply. The adversarial battery
reached the `locate` junctions for the first time and behaves there as at the
`nearest` ties. The same round pinned `report anonymous` on its claim, read
off the measurement, which showed one sentence of that report asserting more
than its measurement holds (the text search falls to more than twice chance,
not to chance); the sentence now says so. 9 of 9 marks.

### 20.47 Several open ties at once (Phase 173)

Phase 172 kept one question open across unrelated turns; a second question
still closed the first, and a question stayed open for ever. Phase 173
([`STACKED_DIALOGUE_STUDY.md`](STACKED_DIALOGUE_STUDY.md)) keeps every open
question in a stack, newest first: a reply is read against the newest open
question it fits, or against the turn it names (`turn N: <reply>`), and closes
that question only; a question closes after five unrelated turns, and a late
reply is said to be late. When a reply fits more than one open question the
answer says which it was read against and how to answer the other. Lean proves
the rule (`GLM.StackedDialogue`): the bound question is the newest the reply
fits (`bound_newest`), a reply closes exactly one question (`reply_erases`),
past the window nothing is open (`window_closes`), and when the newest
question fits nothing is read differently from Phase 172
(`newest_fit_agrees`). Measured over the 21 ties of Phase 172, each paired
with the next: two dialogues opened one after the other and answered in turn
ended as each ends alone in 61 of 61 runs, 0 of 258 replies bound to the
wrong turn; 23 of 23 replies that fitted both questions were bound to the
newer and named the older; 0 of 4,683 evaluation questions were taken for a
reply. 8 of 8 marks.

### 20.48 The answer censuses guarded by what their answers quote (Phase 174)

A cache is guarded by the digest of its sources, but a census that records
the system's answers also depends on every stored measurement those answers
quote, and could hold a stale answer while calling itself current. Phase 174
([`QUOTED_MEASUREMENTS_STUDY.md`](QUOTED_MEASUREMENTS_STUDY.md)) records,
while the evidence census (Phase 169) and the result census (Phase 171) run,
every stored measurement their answers open, and adds those files to their
digests; the close re-takes the two censuses last. The evaluation's replay
gate (Phase 171) became the sign-off instrument `replay`, so column 3 is run
for every answered case whenever what it reads has moved. All five marks were met: the evidence census quotes 110 stored measurements and the result census 111, each of which moves its census's digest when altered (110 of 110, 111 of 111); there is no cycle; the close re-takes the censuses last, in order; and the replay instrument signed passed, verifying column 3 for 171 of 171 replayable cases.

### 20.49 Rules induced from demonstrations: the owner's pipeline kit (Phase 175)

The owner's 9-iteration pipeline study, delivered on 21 October 2026 into
`source_material/GLM_Pipeline_Kit/`, ended in a small solver for tasks given
as demonstration pairs: keep every operator hypothesis consistent with all of
them, and answer only when they agree. Phase 175
([`PIPELINE_KIT_STUDY.md`](PIPELINE_KIT_STUDY.md)) brings it into the GLM as
`tool induce`, ran the kit's substrate bridge for the first time (0 failures in
2,000 words on `leech2`), and put its seven Lean files into the development.
Three additions close the kit's open lines: a region fill and a two-point path
writer (the open `flood_fill` and `bfs_shortest`, 0 → 49 of 50 each), every
two-step composition (the three two-step families 0 → 47, 50 and 50 of 50),
and one-row grids, so the same solver induces bit-string rules (50 of 50 on
each of four families). Reading single operators before compositions gave 12
wrong answers, all where a single operator happened to fit demonstrations made
by two; reading them as one tier gave 0 wrong in 2,250 queries at a cost of
129 refusals. `PipelineInduction.lean` proves why: the answer is the true
rule's whenever the true rule is in the tier read (`solve_sound`), and when two
fitting rules disagree any answer is wrong for one of them
(`ambiguous_forces_refusal`). All twelve marks were met.

### 20.50 Asking for the separating example, and the kit's late files (Phase 176)

A refusal forced by two fitting rules that disagree is only half an answer:
the other half is the question that would remove it. Phase 176
([`PIPELINE_ASK_STUDY.md`](PIPELINE_ASK_STUDY.md)) makes `tool induce` name,
when it refuses, an input grid on which the fitting hypotheses disagree,
chosen from a declared pool so that the worst reply leaves the fewest answers
to the query. With the true rule replying, 127 of Phase 175's 129 ambiguous
refusals became right answers after one ask and none became wrong; the two
left are path tasks whose demonstrations are adjacent cells, where most
hypotheses have no output on any candidate. `PipelineAsk.lean` proves that a
separating reply removes a fitting hypothesis, that the asking therefore stops
after at most |H| − 1 asks when the true rule is in the class, and that the
answer then given is the true rule's. The same round received the pipeline
kit's five late files: its 14 tests pass unchanged, its demo table is
reproduced exactly, and on the demo's 250 queries, drawn from the kit's own
generator, `tool induce` answers 235 right with 0 wrong where the kit answers
149 — while trailing it on two families, where its larger vocabulary sees ties
the kit cannot. The kit's axiom audit became a guard the build enforces over
every theorem of the development. All eight ask marks and four cross-check
marks were met.

### 20.51 Frame operators: Lorentz boosts in exact arithmetic, and the anchor κ (Phase 177)

The owner's `Lorentz boosts.pdf` reads a Lorentz boost as a puzzle move whose
invariant core is the rest mass, and proposes two studies: exact integrity of
rational boosts, and inference of a boost from examples within a mixed family
of operators. Phase 177 ([`FRAME_OPERATOR_STUDY.md`](FRAME_OPERATOR_STUDY.md))
runs both. `RationalBoost.lean` (26 theorems) proves the rational
parametrisation `a = (1+u²)/(1−u²)`, `b = 2u/(1−u²)` exact: invariance,
inverse, the composition law, the branch, and a diagonal form in light-cone
coordinates where composition multiplies Doppler factors. Every boost with
rational entries is in the family; no integer boost other than the identity
and its negative exists, so boosts run on `ℚ` and not on a lattice. Its
sharpest facts separate a change of frame from a change of units. Along one
light ray the two coincide; light from both directions, or a single massive
state, tells them apart. `tool frame` turns this into a method in three
layers: classify by the quadratic form each pair keeps, fit where the operator
acts by scaling, and answer only when every fitting family agrees and one of
them has been tested rather than merely solved for. Over 1,620 in-vocabulary
queries it gave 0 wrong answers and answered every refusal after one asked
example. The evidence guard was added after a first take in which a
two-parameter family, fitting anything on data confined to one line, gave 207
wrong answers outside the vocabulary; the second take gave none. One declared
mark was missed because the light-ray confound was predicted to be broader
than the theorem behind it. The anchor `κ = 190 kJ/mol` is a unit
(`KappaAnchor.lean`): every dimensionless output of the calibration chain is
free of it. It equals the Br₂ dissociation energy in the GLM's own register to
within ±0.3 kJ/mol, and its digits are the smallest of the four knobs that
limit the chain's precision. The largest is which tabulated quantity it names
(1.55 %), then the rounding of the tick budget `24 + 8Q` to `27` (0.43 %).
17 of 18 marks.

### 20.52 Colour grids, objects and the frame plane (Phase 178)

Phase 178 ([`COLOUR_INDUCTION_STUDY.md`](COLOUR_INDUCTION_STUDY.md)) carries
the agreement gate of `tool induce` from 0/1 grids to colour grids whose shape
may change, with the two rules the frame-operator study left: read the
invariant first, and count evidence by span. The vocabulary holds whole-grid
operators (symmetries, gravity, crops, scaling, tiling, mirrors, halves,
symmetry completion), their two-step compositions, and fitted families (a
colour map, object recolouring, enclosed fill, half logic). A colour map fits a
pair exactly when the output is a function of the input cell by cell
(`ColourInduction.lean`, `fit_iff_functional`), so a fit is no evidence: a
fitted family counts as tested only when leave-one-out reproduces the pair
left out. On 1,080 in-vocabulary synthetic queries the second take gave 683
right, 0 wrong and 397 refusals; the first take had given 10 wrong answers,
all because a fitted survivor whose parameter the query needed had been set
aside, which now forces a refusal (`unread_fitted_refuses`). Coverage at three
demonstrations was 302 of 360, below the declared 90 %, and once unread
survivors refuse the span rule prevented no further error on these families.
On the 50 stored ARC tasks the solver answered the same 2 tasks the vision
stack solves, with 0 wrong: 48 tasks lie outside the vocabulary, so on real
grids the vocabulary binds, not the gate. The same round widened `tool frame`
to 1+2 dimensions. Two boosts along different axes compose to a boost times a
rotation; `LorentzPlane.lean` proves the example `B_x(1/2) B_y(1/2)` is the
boost to `(25/9, −20/9, −4/3)` times the rotation `(15/17, −8/17)`. After a
span guard (a query outside the span of the demonstrations is answered only
when they span all three dimensions) the tool gave 0 wrong answers inside and
outside its families and read all 60 Thomas–Wigner queries with their exact
Wigner rotation. Colour 8 of 12 marks, frame plane 8 of 8.

Phase 179 declared the improper maps as families of the same tool
([`IMPROPER_FRAME_STUDY.md`](IMPROPER_FRAME_STUDY.md)). The Lorentz group in
1+2 dimensions has four components, by the sign of the determinant and
whether time is kept; `LorentzImproper.lean` proves every Lorentz map is a
proper orthochronous one times the identity, the reflection `py -> -py`, time
reversal or both, and that two demonstrations never fix the component: for
any Lorentz map and any two inputs with a non-null Minkowski cross product, a
map of the other determinant agrees with it on both (`plane_partner`). That
theorem is the reason for Phase 178's span guard, which had been argued from
a measurement. With the three improper components and the spatial
reflection declared, 361 of 720 improper queries were answered right where
Phase 178 answered 3, with 0 wrong anywhere, every improper answer named by
its component, and none of the 361 answers the earlier family set gives
changed. 8 of 8 marks.

### 20.53 Every Leech shell, counted and proved (Phase 180)

Phase 164 counted every shell of the Leech lattice by a generating-function
procedure — one-coordinate tables in (squared value, value mod 8), raised to
a codeword's weight and co-weight, the coefficient at `(16t, 4m)` weighted by
the census `1, 759, 2576, 759, 1` — on the argument that the count on a
codeword depends only on its weight; Phase 165 proved the minimal shell's
count by a bijection. Phase 180
([`LEECH_SHELL_COUNT_STUDY.md`](LEECH_SHELL_COUNT_STUDY.md)) proves the
procedure for every shell. In `LeechShellCount.lean` the generating functions
are Mathlib's monoid algebra over `ℕ × ZMod 8`; the product of the
coordinates' generating functions counts vectors (`coeff_prod`); over a
codeword pattern it depends only on the weight (`prod_pattern`, the argument
as a theorem); the shell splits over parity and codeword
(`card_shellSet`); and the array procedure computes the coefficients
(`rep_mul`, `rep_pow`). So for every `t` the number of lattice vectors of
squared length `16t` is the procedure's count (`shellArr_correct`), the Phase
164 procedure is the lattice's count on the shells it ran
(`shellCount_correct`), and the first eight shells — `1, 0, 196560,
16773120, 398034000, 4629381120, 34417656000, 187489935360` — are theorems
(`leech_shell_sizes`), agreeing with the Python count and the theta series.
6 of 6 marks; no answer moved.

### 20.54 Improper maps times a change of units (Phase 181)

Phase 179 left one improper case of `tool frame` refused: an improper Lorentz
map times a change of units. Phase 181
([`IMPROPER_UNITS_STUDY.md`](IMPROPER_UNITS_STUDY.md)) declares the three
improper components times units as families, completed as the proper
`lorentz_units` always was: the outputs' Minkowski Gram matrix is a positive
rational square `s²` times the inputs', and the outputs divided by `s` are
completed in the component. `LorentzUnits.lean` proves the change of units
divides out (`conformal_split`), that a positive scale keeps the signs the
component is read from, that the eight families exhaust the maps keeping the
form up to a positive square (`conformal_eight`), and that two
demonstrations still never fix the component (`scaled_plane_partner`). On
2,400 queries the tool answered 238 of 480 scaled improper queries right
where the Phase 179 family set answered none, 0 wrong anywhere, each answer
naming its component and scale, and none of the 717 Phase 179 answers
changed. 8 of 8 marks.

### 20.55 The Lorentzian lift of the ambiguous space (Phase 182)

The owner's `iter10_lorentzian.py` proposed resolving the ~40 % ambiguous part
of the 24-bit space by lifting the Leech lattice to II_25,1 and reflecting.
Phase 182 ([`LORENTZIAN_LIFT_STUDY.md`](LORENTZIAN_LIFT_STUDY.md)) identified
that part as the Golay decoder's tie space (1771 of 4096 cosets) and proved
every tie a deep hole of the Leech lattice at the covering radius
(`GolayDeepHole.lean`, `golay_tie_deep_hole`), of type A_1^24 on 128 of 128
sampled cosets. In the lift the nearest point becomes a linear maximisation
(`LorentzianLift.inner_lift_root`), a tie is a mirror, and the reflection in
it fixes the tied point and swaps the candidates, so no reflection-invariant
rule can break a tie (`reflection_invariant_tie`). Summed scores over further
readings do: two tied readings 586 right and 0 wrong of 600, and `tool
lorentz` answers or refuses with the certificate. 11 of 12 marks; the decoy
guard was not met. (Subsection added in Phase 183, which found it missing.)

### 20.56 The Lorentzian evidence space (Phase 183)

Phase 183 ([`LORENTZIAN_EVIDENCE_STUDY.md`](LORENTZIAN_EVIDENCE_STUDY.md))
asked whether the ambiguous space is of use for reasoning in general.
`LorentzianEvidence.lean` proves, in any dimension and for any weights, that
the cues of a reasoning step sum to one vector, the lifted consensus plus the
Weyl vector times their disagreement (`evidence_decomp`); that the Lorentzian
norm of the evidence is minus its disagreement (`evid_norm`), null exactly
when the cues agree (`evid_null_iff`); that analogy is evidence with weights
1, −1, 1 (`analogy_evidence`); and that a question settling a tie on disjoint
blocks needs one position in all blocks but one (`separates_iff`,
`card_ge_of_separates`): five bits for a Golay sextet. In use, three
refusals cost no right answer — the certificate guard in `tool lorentz` (the
Golay decoy 61 wrong → 27, and the 27 are indistinguishable from honest
readings, so no reading-only rule removes them), a conflict between examples
of a relation in `tool evidence` (0 wrong where the first example alone is
wrong 87 and 38 times), and a name the dimension layer cannot choose (10 wrong
names of 13 become class answers holding the expected name 12 times) — and a
single tie is answered after the five bits it asks for, 600 of 600. On the
semantic lexicon, whose relations are mostly not displacements, more examples
help little (5.5 % → 6.2 % right per query). 13 of 15 marks.

### 20.57 The declared majority rule (Phase 184)

Phase 184 ([`LORENTZIAN_MAJORITY_STUDY.md`](LORENTZIAN_MAJORITY_STUDY.md))
gave conflicting examples a declared rule with its own soundness condition.
`LorentzianMajority.lean` proves that at most one target holds a strict
majority of the weight (`majority_unique`), that the rule is never wrong while
the honest examples hold at least half the weight (`majority_never_wrong`),
that agreeing decoys below half carry it (`majority_misled`, so the condition
is tight), and that a wrong answer needs decoys weighing at least the answer's
own group (`majority_wrong_needs_decoys`). `tool majority` answers the decoy
conditions the dispersion guard refused (155 and 161 right, 0 wrong) and
refuses where a plurality vote is wrong 150 times. 8 of 8 marks; the Lean file
was among those lost in the October 2026 reorganisation and is recorded as
missing (`_lean_files_needed.md`), so a re-measurement reports the Lean mark
as not met until it returns.

### 20.58 The repository check, the intake and the absorbed wheels (Phase 185)

Phase 185 ([`INTAKE_PIPELINE_STUDY.md`](INTAKE_PIPELINE_STUDY.md)) repaired
the repository after its October 2026 reorganisation (code under `src/`,
studies as YAML and Markdown pairs, one wheels folder) and gave supplied
material a way in. The modules the reorganisation lost were rebuilt from their
studies and tests, each marked as reconstructed, and their measurements taken
again; where a figure moved, its study states both, and three baselines lost
with the code are marked lost rather than imitated. Thirteen lost Lean files
are recorded rather than replaced by placeholders. New material now enters
`source_material/ToDo/` and is absorbed only after a study, tests, Lean
verification and a measurement that it helps (directive D22). Two items passed
the gates in the same phase: the integer and Monster provision wheels
([`INTEGER_WHEEL_STUDY.md`](INTEGER_WHEEL_STUDY.md): 89 of 102 sequence and
sporadic-order questions right, 0 wrong, against 0 without them; the 26
sporadic orders and the uniqueness of the group of a given order proved in
`Wheels/SporadicOrders.lean`), and fifteen formula wheels of the owner's cent
compiler ([`CENT_WHEELS_STUDY.md`](CENT_WHEELS_STUDY.md): 63 of 64 laws
licensed and 0 of 51 not-a-laws, with every axiom's dimensional balance and
every verdict's certificate stated in `Wheels/CentWheels.lean`; ten supplied
axioms that fail the dimension check were not absorbed). The Lean files of
this phase were checked statically; their build is the owner's step. The
check also found that the upload had carried two column-3 templates from
before their Phase 169 repairs (§20.43's evidence model had first exposed
them); both were restored and every replayable answer of the evaluation
verifies again in a fresh interpreter.

### 20.59 The intake items absorbed where they measurably help (Phase 186)

Phase 186 ([`INTAKE_CAPABILITY_STUDY.md`](INTAKE_CAPABILITY_STUDY.md)) took
three intake items whose work answers questions the GLM had refused and put
them on the answering path: the Rule 30 study's hypothesis engine (`tool
rule30`, `tool conjecture`, and a plan search behind `tool arc` that takes
the stored ARC tasks the colour solver refuses), the cent compiler's formula
wheels as a derivability engine (`tool derive`: whether a formula is a law of
one wheel, with the rational combination of axioms or the separating
functional as the reason), and a `next` reading of the sequence wheel that
names a next term only when every stored sequence holding the terms and
running past them agrees. The same questions were put to the GLM with and
without them, under fourteen marks written before the study module's first
run. With them the GLM answers 9 of the 50 stored ARC tasks where it answered
2, 23 of 30 questions across five domains (Rule 30, number theory, physics,
sequences, ARC) where it answered 4, 16 of 39 Rule 30 sentences on the
answering path where it answered none, 63 of 64 formula laws and none of 51
not-a-laws, and 27 of 45 next-term questions where it answered 5 — with 0
wrong in every count. Twelve of the fourteen marks were met. Two were not: the
answering path reads 16 of the 39 Rule 30 sentences right against a bar of
20, and one of the thirteen negative controls of the next-term battery
(*1, 2, 4, 8, 16*) is answered 32, because only one stored sequence runs past
those terms. The ARC tasks are a development set, written against by the
engine's author, not a held-out one. The items' Lean (`IntakeChecks/`, four
files, 18 theorems, no `sorry`) was checked outside the project's build; by
the owner's decision of 1 November 2026 the items are absorbed ahead of that
build, and every answer resting on them says so until
`scripts/rebuild_lean.sh` and `intake confirm-build` confirm them. Absorbing
the engine also exposed one conflict with the blueprint: it drew its
synthetic puzzles from Python's `random`, which the Universal Binary
Principle bans from the core; it now draws from an exact integer generator of
its own, and `report blueprint` is back at 26 confirmed claims.

### 21.1 Native parity: keeping the native method and refining it (Phase 70)

The owner's instruction for Phase 70 was to retain a Golay/Leech-native method
wherever a standard method only equals or narrowly beats it, and to refine the
native method until it matches or beats the standard one, so that later
systems mesh on one substrate. Every measured native/standard pair in the
repository was put in one ledger (eight rows: three native ahead, one parity,
one standard narrowly ahead, three standard far ahead), and the middle two
classes were taken ([`NATIVE_PARITY_STUDY.md`](NATIVE_PARITY_STUDY.md)).

The refinement rests on one fact. At scale 9 a Leech address is `9f + e`,
with `f` the feature vector and each residue coordinate `|eᵢ| ≤ 4`, so the
address carries two layers and the read-back `round(p/9)` recovers `f`
exactly (`NativeParity.lean`, `readback_eq_leech`; measured exact on 3,976 of
3,976 stored addresses and 102 of 102 live goal addresses). The shipped native
rankings used only the raw address distance, which mixes the layers.

* **One book in two layers is a draw.** Ranking by the read-back first and
  the raw Leech distance second moves the declaration and goal figures by a
  query or three either way as the corpus grows. That is what
  `residue_congr` predicts: the residue is a function of the features, so a
  Leech tie-break is as arbitrary an order inside a tie as the alphabet.
* **Two books beat the raw features.** Reading the second native book (the
  identifier-letter Leech book) inside the ties of the first gives 83 hits at
  5 on 210 declaration queries against 80 for the raw structural features (MRR@10
  0.320 against 0.299), and 31 against 27 on 102 goal queries. It is
  identical, query for query, to the standard ranking that uses the same two
  vectors with no lattice — the native system loses nothing to the standard
  one because its read-back is lossless. `retrieval.retrieve` now defaults
  to it. (These are Phase 70's figures under the citation relevance of the
  time; re-taken under Phase 101's repaired relevance (§21.4) the two-book
  ranking has 91 hits at 5 on 209 declaration queries against 84 for the raw
  features, and is still identical to the like-for-like standard ranking.)
* **The controller's loss was the metric, not the information.** A scorer
  that counts moves on the read-back of each state's Leech address solves 24
  of 24 dimensional-derivation tasks, all minimal and verified, with exactly
  the exact scorer's proposals, where the shipped Leech scorer solves 18.
* **Documents.** On the document corpus the native rankings stay within one
  relevant section of the raw lexical vector, ahead or behind by that section
  as the documents they index are edited, and the live word-overlap ranking
  now breaks its exact ties by Leech distance at no cost. Where the standard method is far ahead (word overlap against any
  lexical address) the gap is a capacity result and is recorded, not taken.

### 21.2 Native words (Phase 71)

Word overlap was the one place a standard method was still far ahead of every
lexical address. Phase 71 computed it on substrate objects
([`NATIVE_WORDS_STUDY.md`](NATIVE_WORDS_STUDY.md)): a token's parts, each
part's 24-bit *letter word*, its Golay class from the complete decoder, and a
Golay *name* — letter word and index — that is injective by construction, so
it carries the token overlap exactly (`NativeWords.lean`: a Jaccard overlap is
unchanged by a relabelling injective on the union). The native word ranking
was ahead of the standard on both Lean query sets on the first reading and
level on the documents, and the live document ranking now runs on it. Later
rounds' Lean files moved the stride samples, and with them some of these
single-book marks; the re-readings are kept in the study rather than the
marks being re-pinned.

### 21.3 The declared resampling (Phase 100)

The native-parity and native-words studies re-read their small leads at
several later closes, and some flipped by a query as the corpus grew. Phase
100 asked which of them are results
([`CORPUS_RESAMPLE_STUDY.md`](CORPUS_RESAMPLE_STUDY.md)). Every declaration of
the Lean corpus was ranked once, as a declaration query and as a goal query,
under ten rankings; every sub-corpus that drops one Lean file and every
offset of the query stride was read off that one census, and the filter was
proved to commit with ranking (`CorpusResample.lean`). Under a rule declared
before the code — an effect holds in at least 95 % of both families — one
lead of eighteen is an effect: the two-book native ranking at least the raw
structural vector on the declaration queries. Every other reading is a draw,
the shipped word mark included, and the declared control (`native2` =
`features2`) failed: the two are a near identity, not an identity. Pricing
the addresses that the resampling holds fixed found a defect older than the
round, taken by Phase 101.

### 21.4 Citations in Lean's scope, and what rests on what (Phase 101)

The structural address of a declaration counts what it cites and what cites
it, and the retrieval studies count a citation in either direction as
relevance. The citation reader looked a token up by its short name whenever
that name was unique in the corpus, so a bound variable `a`, `A` or `e` was
read as a citation of one of the ten declarations with a one-letter name:
3,237 of 14,949 edges. Phase 101 replaced it with a reader that follows the
part of Lean's name resolution a line reader can see
([`CITATION_SCOPE_STUDY.md`](CITATION_SCOPE_STUDY.md)): comments and strings
stripped, every name the declaration binds excluded, and a short name
resolved through the enclosing namespaces and the file's `open` lines in
Lean's order. Both readers were then scored against the elaborator's own
constant graph, taken by a Lean metaprogram over the compiled library.

* **Precision.** 99.1 % of the repaired reader's 9,920 edges are confirmed by
  the elaborator, against 52.1 % of the legacy reader's 14,949; it finds
  90.9 % of the real edges visible in the source, against 71.9 %; edges into
  the one-letter declarations that the elaborator does not confirm fall from
  3,162 to 4.
* **The type words** of the address now count whole identifiers only, so no
  goal loses a structural coordinate when its names are taken away (41 of
  836 did before).
* **The figures, re-taken.** Every Lean-corpus retrieval figure was re-taken
  under the repaired relevance and the old ones kept as the record. The
  structural address gains most (hits at 1/3/5/10 on 209 declaration queries
  41/64/77/89 → 54/70/79/101); every qualitative verdict survives; the
  resampling's one effect still holds (95.3 % of file drops and 95.5 % of
  offsets), and the count of addresses a file drop would move falls from
  12,541 to 1,881.
* **A new question.** On the repaired graph the machine answers *does A rest
  on B*, *what does A rest on* and *what rests on A* about its own Lean
  development, each answer carrying a witness path that its column-3 script
  re-checks against the reference, and refusing an unknown name, an
  ambiguous one and a reference taken on another tree. As declared it
  answered 7 of 12 questions, 0 wrong, and refused 5 as ambiguous; reading an
  ambiguous name in the scope of the other name of the question, as Lean
  would, answered 12 of 12.

`CitationScope.lean` proves the resolution rule sound — a local name shadows
every declaration, a resolved name is a declaration and the first candidate
in Lean's order, binding more names only removes citations — gives the leak
as a counter-model the repaired rule does not have, and proves the
type-word count invariant under renaming where the old infix count is not.

### 21.5 The end of the retrieval round (Phases 102 and 105)

Two more retrieval candidates were measured against declared marks. The
document tree as a third native book
([`DOCUMENT_TREE_STUDY.md`](DOCUMENT_TREE_STUDY.md), Phase 102) cannot move the
document rankings past parity: the literal book reads the benchmark's
relevance relation (a leak, declared as the control), and the leak-free part
changes no hit, because the earlier books tie across the top-five boundary on
only 30 of 1,506 queries. The AST address as a retrieval key
([`AST_INDEX_STUDY.md`](AST_INDEX_STUDY.md), Phase 105) works where the Phase
64 address does not: a structural key finds a structurally equal site at rank
1 for every perturbed query (token overlap: 343 of 467), and a new operation
answers *where is this expression already computed*, in the live code and the
archive, with a script that re-decides every member of the bucket. At the
owner's direction (Phase 106) the remaining retrieval items were parked; every
operation the round built stays.

### 20.60 The chat surface (Phase 187)

The platform round of 13 November 2026 put the system's use in front of a
person as its own phase (P5 of seven). Phase 187
([`CHAT_SURFACE_STUDY.md`](CHAT_SURFACE_STUDY.md)) takes the two lines of it
that are defects of the surface rather than of the reading. The interactive
surface echoed every question twice — once itself, once from the answer path
that prints the query before an answer or a refusal — and now echoes it once,
from the answer path alone, which is where the Phase 146 reply rewrite is
known. It had no way to say which readings a question may have; `:kinds`
prints the parser's own table, 30 declared readings with `unknown` named apart,
so nothing is typed a second time. And a question matching no declared reading
was refused with the bare word `unrecognised query` while the machine's own
reading of that refusal — the sentence matched no classification rule — was
discarded: the interactive surface now says that much and points at `:kinds`,
and the batch line the evaluation pins is unchanged. 4 of 4 marks; the
evaluation answers 237 of 237 with no answer moved. The phase's third line,
*carriers the evaluation's questions name*, is a reading change and is left
until a fresh held-out set exists.

### 20.61 The iteration lane (Phase 188)

A round of this repository used to spend most of a session in gates rather than
in work. Phase 188 ([`ITERATION_LANE_STUDY.md`](ITERATION_LANE_STUDY.md))
measured why, and the answer was mostly method. The workspace offers eight
CPUs, the working notes said two and told the session to run `--jobs 2`, and the
evaluation's own default was four: the evaluation is one CLI process per case,
so eight cases took 64.4 s at one worker and 8.9 s at eight, and the whole set
237 of 237 in 248 s. The default is now the machine's usable CPUs, capped at
eight (`evaluation.harness.default_jobs()`), in the evaluation and in the
replay gate. What a round can do before any sign-off is written down as a cheap
lane — `corpus --check`, the touched test files, `--only KIND`, `--case` — and
the close as one order, with the two answer censuses last because they digest
`GLM.py`, the document address book and every measurement their answers quote.
What is left is not method: those censuses still re-run the evaluation by
design, and the sign-off ledger here holds no signature, so filling it once is
the one-off (about 67 minutes) that would make every later close pay only what
moved. 4 of 4 marks; no answer moved.

### 20.62 The Squares in Squares probe (November 2026)

The owner's other project — the Kaggle competition *Squares in Squares*, which
asks for n unit squares packed into the smallest axis-aligned square for every
n from 1 to 1,000, scored as Σ(L/√n − 1) — was brought into the intake as
`source_material/ToDo/squares_in_squares` (its commit `6d41e27`, "Run 38") and
measured with its own instruments rather than by inspection. Three figures came
out, and the first two correct the record. Its **working submission scores
22.218057** with no overlap failure; the 22.642387 its documents quote belongs
to `submission.run36.csv`, which reproduces exactly, so the working file is
0.424 ahead of its own documentation. The strongest public file at the time
(Minuii's merge, claiming 22.2569857) verifies here at 22.256986, and taking
the better packing of the two per puzzle leaves the score at 22.218056852:
the two files hold the same public best-knowns, and the merge is null. A second
candidate — re-opening the delivered 2e-9 contact clearance at the tightest
value that still verifies, 8e-11 for most puzzles and below 2e-11 for 32 —
moves the score by 1.8e-8, so clearance is not where this score lives either.
What remains is 0.1637 to the leader (22.0544), which needs packings outside
the public pool or a search find; the competition's ceiling is a geometric one,
and the GLM's exact-rational and interval machinery is the same layer its
verifier uses (a float SAT pass, then interval arithmetic to 500 digits) but on
its own has moved nothing. Two nulls, honestly measured, and the state written
down where the next session will find it.

### 20.63 The language and prose harvest: meanings and definitions read from the tree (Phases 302–310)

The wider natural-language composition task declared in `NL_COMPOSITION_STUDY.md` §2 built `reasoning/definition_harvest.py`, which holds 1,214 structured `Meaning` records from twelve source groups (726 physics, 118 chemistry, 51 molecules, 22 mathematics, 28 harmonics, 149 lexicon, 17 units, 2 laws, 22 forms, 4 facts, 64 measure words, 11 derivations). Each carries its source, facets and checks; `verify_harvest` re-derives the 11 declared derivations. `reasoning/nl_composition.py` answers meanings, relations, units, dimensions, chains and contextual measures, and refuses named gaps (`meaning incomplete` for `hot` without a context, `class mismatch` for the wrong quantity class). All 8 of 8 marks are met.

Follow-up rounds widened the harvest from structured tables to prose and YAML. Phase 303 read six definitions from the supplied canonical squares document (`PROSE_DEFINITIONS_STUDY.md`, 6 of 6 marks). Phase 304 added a second prose document read by bold-term bullets, every study manifest `studies/*.yaml` by its declared fields, and one supplied packing witness in exact rational arithmetic (`LANGUAGE_SOURCES_STUDY.md`, 6 of 6 marks). Phase 305 added two markdown definition tables — four object rows in `70-RELATIONAL.md` and eight term rows with symbols and examples in `TRANSFER_COMPILER_OBJECTIVE.md` — and three plain-term colon bullets in the declared `## Event definitions` section of `PREREGISTRATION.md`, read by `reasoning/prose_shapes.py` with line addresses and extra columns as facets (`PROSE_SHAPES_STUDY.md`, 6 of 6 marks). Phase 306 added a notation block in the supplied canonical squares document and three fenced equation blocks in two evidence READMEs, read by `reasoning/prose_codeblocks.py` and declared in `reasoning/prose_code_tasks.py` (`PROSE_CODEBLOCKS_STUDY.md`, 6 of 6 marks). Phase 307 added seven blockquoted labelled definitions continued across later quoted lines and paragraphs in the declared section of `SUBSTRATE_LIGHTSPEED_REPORT.md`, read by `reasoning/prose_paragraphs.py` and declared in `reasoning/prose_paragraph_tasks.py` (`PROSE_PARAGRAPHS_STUDY.md`, 6 of 6 marks). Phase 308 added a general YAML grammar over the supplied `LEECHLEAN_STUDY.yaml`, reading all 61 scalar leaves with mappings joined by `.`, sequences by `[i]`, the YAML path as term and address, and `yaml.BaseLoader` keeping every scalar exact with no float (`reasoning/yaml_grammar.py`, declared in `reasoning/yaml_grammar_tasks.py`; `YAML_GRAMMAR_STUDY.md`, 6 of 6 marks). Phase 309 closed a school-form gap found by random questions: ordinary English power phrases (`squared`, `cubed`, `to the fourth power` and `to the power 2`) were read by the shared expression reader in `reasoning/school_forms.py`, declared in `reasoning/school_phrase_tasks.py` (`SCHOOL_PHRASES_STUDY.md`, 6 of 6 marks), with no new form and the count still 21. Phase 310 added one school form, `indefinite-integral`, declared in `reasoning/indefinite_integral_tasks.py` (`INDEFINITE_INTEGRAL_STUDY.md`, 6 of 6 marks); it reads an integral of a polynomial in `x` without limits and answers with the exact antiderivative plus `C`, moving the form count from 21 to 22. At the close of Phase 310 the harvest holds 1,583 records: 1,214 structured, 45 prose and 324 YAML (262 study manifests including the phase's own manifest, one witness and 61 general scalar paths). All 1,583 pass the live source check; the earlier 1,581 records and the Phase 302 to 309 marks stay intact. No held check ran and no Lean verification is claimed.

### 20.64 Exact decimals recognized as quadratic surds and the approximate-input floor (Phase 311)

Phase 311 carried the `Process-Based Exact Arithmetic` follow-up named in `EXACT_COMPARE_STUDY.md` §8. `reasoning/exact_input.py` holds the supplied exact LLL reduction over a pure-integer basis, which lifts a decimal within a tolerance to a small quadratic surd `a + b*sqrt(s)` or answers `undetermined` when no unique candidate is found; it also holds the non-refinable approximate-input floor, which compares a fixed rational interval `[lo, hi]` with a written real, answers `below` or `above` with an exact certificate, `equal` for a point floor equal to its target, and `undecided` when the floor overlaps the target. `tool recognize` and `tool measurement` expose both, with three declared English routes. The study declares marks M1–M6 in §9: seven positive decimal controls lift to their surds, four controls stay undetermined, seven malformed inputs are refused by name, the floor controls answer as declared at budgets 16 and 96 (and a budget too small to separate the floor's bounds still does not claim an order), both tools answer and refuse, and no float is on the path. All 6 of 6 marks hold; `test_exact_input.py` has 18 tests, and the study holds 45 tests. No held check ran and no Lean verification is claimed.

### 20.65 The supplied ARC_AGI item: exact ARC_50 relation graph and the 04 folder (Phase 312)

Phase 312 read `ARC_AGI` folder by folder in `ARC_AGI_STUDY.md`, declaring marks G1–G6 before code. `reasoning/arc_relation_graph.py` reads `ARC_50/data/crg_state.json` with `parse_float=Fraction`: 161 unique nodes, 140 edges, total edge weight 2,022 reconciled across seven transform types, 92 colour pairs, 10 global colour mappings with 7 distinct values, and 68 position deltas plus 48 size ratios as exact values; `tool arc graph` exposes it with the English route `read the arc relation graph`. The 50 `ARC_50` task files are byte-identical to the existing `arc_agi_17/data/training` set; the existing solver answers 2 right, 0 wrong and 48 refused. The `04` encoding folder is read and set aside: its stored counts are 118 elements, 82 molecules and 36 bonds, while its symlink `scripts/ubp_unified_v5.py` points to an absent `GMHGL` file, its KB path is external, its README names a missing `mog_cube_1/`, and `encoding_spec.py` uses `float(`. All 6 of 6 marks hold; `test_arc_agi.py` holds 6 tests. The language harvest now holds 1,584 records (1,214 structured, 45 prose, 325 YAML including this round's manifest, 263 study manifests). No held check ran and no Lean verification is claimed.

## 20.78 Owner-free work on three blocked items (Phase 325)

Phase 325 takes the open work of blocked `source_material/ToDo` items that does not need the owner or held checks. In `DIMENSIONS_ARISTOTLE_STUDY.md` §9, mark I5 is met: `reasoning/sextet_atlas.label_budget()` derives 10,626 / 1,771 = 6 from the atlas's tetrad and class counts and Lemma EIO, then compares with `TIE_COUNT`; `test_sextet_atlas.py` has 23 tests. In `RGB_STUDY.md` §21, mark R2 is met: `reasoning/read_perspective.take_byte_contract()` charges the stored read-perspective take at checkpoint 7/8 under a rule stated before the count, with `absolute_index` total 1,512,940 bytes (payload 1,445,050 + model 67,890) and `temporal_delta` total 2,089,354 bytes (payload 1,953,662 + model 135,692), both against raw 2,369,310 bytes and arithmetic closed; `test_read_perspective.py` has 15 tests. `CENT_OPEN_PARTS_STUDY.md` evaluates the four unevaluated `cent_compiler_v12` parts in a scratch copy: 27 of 27 own suites and 1061 of 1061 checks pass with `GLM_CLI` set, `cent test` passes 7 of 7, `show_work.py` passes 22 of 22, all 22 netlists end `.END`, `test_all.py` is 14 of 15 with proposal 07 a declared dimensional check, and docs consistency passes; parts 5–8 close in the intake record, while the compiler's two known certificate gaps stay open work. The census and full retake stay locked; no held check ran and no Lean verification is claimed; `intake check` reports 0 errors.

## 20.77 The supplied squares in squares item completed (Phase 324)

Phase 324 completes the supplied `squares_in_squares` item through the intake ladder. `SQUARE_TABLE_STUDY.md` states its criterion "The study fails as a whole if any mark fails." and its result "S1, S2, S3, S4 and S5 met. All five of the five declared marks hold.", updates its supplied-item path to `source_material/done/squares_in_squares`, and gives its `workspace/` folder the verdict `taken`: its submission table is read exactly in §1 and §4, its 31 YAML sources enter the `yaml_tags` census, `s299_T263.yaml` is the language witness, and its numpy/float verifier `workspace/scripts/packlib.py` is set aside because the tree puts no float on the path (D7) and numpy is not installed in this workspace's `.venv`. `PACKING_METHOD_STUDY.md` states P1–P5 and B1–B4 met (9 of 9 marks) and `ROTATED_FRAME_STUDY.md` states F1–F6 met (6 of 6 marks). `lean_not_owed` is recorded against `SQUARE_TABLE_STUDY`, `glm_use` is its passing `the packing method` command, acceptance quotes the study with all 5 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/squares_in_squares`, absorbed into `reasoning/square_table`, `reasoning/placement` and `reasoning/rotated_frame`. The task paths follow the move in `reasoning/square_table.py`, `reasoning/prose_definition_tasks.py`, `reasoning/prose_code_tasks.py`, `reasoning/prose_shape_tasks.py` and `reasoning/language_tasks.py`. Because the move takes 31 supplied YAML files from `ToDo/` to `done/`, `YAML_TAGS_STUDY.md` and `reasoning/yaml_tag_tasks.py` amend T1's bucket floors from 33 `ToDo` and 16 `done` to 2 `ToDo` and 47 `done`; the total 50 files, line floor 78,890, 0 parse errors and 0 explicit tags are unchanged. All three named test files pass again at absorption; the language stored measurements are re-taken; `intake check` reports 0 errors. No held check ran and no Lean verification is claimed.

## 20.76 The supplied hiding in floats item completed (Phase 323)

Phase 323 completes the supplied `hiding_in_floats` item through the intake ladder. `EXACT_COMPARE_STUDY.md` states D1-D5 met beside M1-M6, X1-X6 and C1-C6, so all 23 of 23 declared marks hold in the manifest (none missed), quotes its criterion "The study fails as a whole if any mark fails." and its result "D1, D2, D3, D4 and D5 met, so all 23 of 23 declared marks D1-D5, M1-M6, X1-X6 and C1-C6 hold.", and updates its supplied-item path to `source_material/done/hiding_in_floats`. `lean_not_owed` is recorded against `EXACT_COMPARE_STUDY`, `glm_use` is recorded on `tool recognize`, acceptance quotes the study with all 23 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/hiding_in_floats`, absorbed into `reasoning/exact_compare`, `reasoning/exact_surd`, `reasoning/exact_input`, `reasoning/exact_bound`, `reasoning/exact_simplex`, `reasoning/elf_program`, `reasoning/reach_program` and `reasoning/cross_domain_atlas`. All 14 named tests pass again at absorption (92 pytest tests across the five test files and 9 item scripts); `reasoning/elf_program.py` reads the moved elf folder through `SOURCE_DONE_DIR`, and the second prose source moves with the item in `reasoning/language_tasks.py`. The language stored measurements are re-taken, `intake check` reports 0 errors, no held check ran and no Lean verification is claimed.

## 20.75 The supplied pirg lattice item completed (Phase 322)

Phase 322 completes the supplied `pirg_lattice` item through the intake ladder. `PIRG_LATTICE_STUDY.md` records all eight measured marks G1–G4 and W1–W4 as met in the manifest (all 8 declared marks are met, none missed), states its criterion "The study fails as a whole if any mark fails." and its result "All 8 of 8 marks hold.", and updates its supplied-item path to `source_material/done/pirg_lattice`. `lean_not_owed` is recorded against `PIRG_LATTICE_STUDY`, `glm_use` is recorded on the capped comparison lane (`tool compare capped 3 9/20, 2/5` answers `inconclusive` with its bracket; `tool compare capped 100 1/3, 1/2` certifies `cert_event` with determinant 1), acceptance quotes the study with 8 of 8 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/pirg_lattice`, absorbed into `reasoning/pirg_decide` and `reasoning/residue_anchor`. The named `pirg_lattice.app_test` runs again at absorption and passes 26 of 26 groups. The plain-term bullet source in `reasoning/prose_shape_tasks.py` moves with the item to `source_material/done/pirg_lattice/spec/PREREGISTRATION.md`, the `EXACT_COMPARE_STUDY.md` folder row for `pirg_lattice/` reads `moved out`, and the language stored measurements are re-taken. `intake check` reports 0 errors. No held check ran and no Lean verification is claimed.

## 20.74 The supplied forty questions item completed (Phase 321)

Phase 321 completes the supplied `40_questions` item through the intake ladder. `SCHOOL_FORTY_STUDY.md` records its twelve measured marks S1–S12 as met in the manifest (all 12 declared marks are met, none missed), states its criterion and result, and updates its supplied-item path and notes to `source_material/done/40_questions.txt`. `lean_not_owed` is recorded against `SCHOOL_FORTY_STUDY`, acceptance quotes the criterion "The study fails as a whole if any mark fails." and the result "All 12 of 12 marks hold." with marks S1–S12, and the item advances `tested -> measured -> absorbed` into `source_material/done/40_questions.txt`. It is absorbed into `evaluation/school_forty` and `reasoning/school_forms`; the two named test files (`tests/test_school_forty.py` with 25 tests and `tests/test_school_forms.py` with 69 tests) pass again at absorption. `tool school` asks the forty twice, as supplied and as the machine reads them: 25 answered as supplied and 26 as read, 0 wrong in either pass, 12 of 12 marks; the fourteen remaining reading refusals are walls and `school-20`'s supplied wording stays the one half-read refusal. `intake check` reports 0 errors. No held check ran and no Lean verification is claimed.

## 20.73 The supplied school facts item completed (Phase 320)

Phase 320 completes the supplied `school_facts` item through the intake ladder. `SCHOOL_FACTS_STUDY.md` records its four measured marks I1–I4 as met in the manifest and states its criterion and result; the manifest now holds 4 of 4 marks with status closed. `lean_not_owed` is recorded against `SCHOOL_FACTS_STUDY`, acceptance quotes the criterion "The study fails as a whole if any mark fails." and the result "All 4 of 4 marks hold." with marks I1–I4, and the item advances `tested -> measured -> absorbed` into `source_material/done/school_facts.txt`. It is absorbed into `reasoning/science_facts` and `runtime/semantic_plan`; the four facts (water's symbol `H2O`, pure water's pH `7` at 25 degrees Celsius, force's unit `newton`, and the `proton`) answer through the ordinary path, and the two named test files (`tests/test_science_facts.py` with 19 tests and `tests/test_school_forty.py` with 25 tests) pass again at absorption. The study notes the later school-form rounds: the forty now reads 25 answered as supplied and 26 as read, 0 wrong, 12 of 12 marks on `SCHOOL_FORTY_STUDY`. `intake check` reports 0 errors. No held check ran and no Lean verification is claimed.

## 20.72 The YAML tags census and the answer to Q-004 (Phase 319)

Phase 319 takes `Q-004` from the task card: how should YAML tags be read when the supplied documents carry no explicit tags? `YAML_TAGS_STUDY.md` §1 and `reasoning/yaml_tag_tasks.py` declare marks T1–T6 before code. `reasoning/yaml_tags.py` scans every supplied `.yaml` and `.yml` file under `source_material/` with `yaml.parse` and `yaml.BaseLoader`, so every scalar stays exact text and no float is built, and records every event whose `tag` is not `None` with its file, line, column, event and tag. All 50 supplied files are read (33 under `ToDo/`, 16 under `done/` and the ledger `INTAKE.yaml`; at least 78,890 lines) with 0 parse errors and 0 explicit tag events. The zero is measured, not a scanner failure: 7 of 7 positive controls yield their declared tags (scalar str and int, a local tag, sequence, mapping, mapping key and root mapping) and 5 of 5 negative controls yield no tag. The round adds no record — `extract_records()` is empty and the reserved pattern `yaml:tag` matches nothing — and its manifest raises the harvest to 1,704 records (1,214 structured, 45 prose and 445 YAML: 266 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes), all 1,704 passing the live source check. The four old answers stay kept, both unknown terms refuse `no harvested definition`, no float site is on the path, and the 302–310, 316 and 318 marks hold with stored measurements re-taken. `test_yaml_tags.py` has 30 tests. `Q-004` is answered: a tag reader waits until a supplied document carries a tag. No held check ran and no Lean verification is claimed.

The same round completes the supplied `ARC_AGI` item through the intake ladder: `lean_not_owed` is recorded, acceptance quotes `ARC_AGI_STUDY.md` §3 with all 6 marks G1–G6, and the item advances `tested -> measured -> absorbed` into `source_material/done/ARC_AGI/`, absorbed into `reasoning/arc_relation_graph` and `runtime/toolbox`. `intake check` reports 0 errors.

## 20.71 YAML non-scalar nodes below the root (Phase 318)

Phase 318 takes `Q-001` from the task card and closes the YAML non-scalar nodes gap left by `YAML_GRAMMAR_STUDY.md`, which read only scalar leaves. `YAML_NODES_STUDY.md` §1 and `reasoning/yaml_node_tasks.py` declare marks N1–N6 before code. `reasoning/yaml_nodes.py` reads the supplied `LEECHLEAN_STUDY.yaml` with `yaml.compose` and `yaml.BaseLoader`, so every scalar stays exact text and no float is built. Each mapping and sequence below the root becomes one record: 40 nodes in document order (14 mappings and 26 sequences, 18 of them empty sequences), with pattern `yaml:non-scalar`, gloss `mapping with N entries` or `sequence with N items`, address `<source>#<path>`, and facets for YAML path, node kind, child count and emptiness; the root document node is not a record and scalar leaves stay the 61 Phase 308 records. All 6 of 6 marks hold: the harvest holds 1,703 records (1,214 structured, 45 prose and 444 YAML: 265 study manifests including this round's manifest, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes); 1,703 of 1,703 records pass the live source check and a changed field fails; 8 of 8 questions answer with provenance (including `controls`, `file_refs.wheel` and `sections[0]`); both unknown terms refuse `no harvested definition`; 4 old answers stay kept; no float site is on the path; and the 302–310 and 316 marks hold with their stored measurements re-taken. `test_yaml_nodes.py` has 25 tests. `Q-001` is answered and YAML tags remain open as `Q-004`. No held check ran and no Lean verification is claimed.

## 20.70 The structured work register and current task card (Phase 317)

Phase 317 makes `WORK.yaml` a structured shared register for the active task, decisions and open questions. It adds the optional top-level sections `active_task`, `decisions` and `open_questions`; `session.task_card()` resolves the active row and its fields, and `session.validate_register()` checks that the active row exists, that focus and next action are present, that decision and question ids are unique, and that each entry has its required text, date and state. `tools brief` prints a `CURRENT TASK CARD` near the top with the active row, phase, focus, next action, files, checks, decisions and open questions; `brief --json` carries the same `task_card` object. An older register without the new fields still gets a card from its first ready row. The repository's own `WORK.yaml` names the active row `machine-reading`, decisions `D-001` to `D-003` and open questions `Q-001` to `Q-003`. This is a maintenance round and moves none of derive, address or refuse; `test_session.py` has 49 tests, and no held check ran and no Lean verification is claimed.

## 20.69 YAML anchors and aliases over a declared slice (Phase 316)

Phase 316 closed the YAML anchors-and-aliases gap named by `YAML_GRAMMAR_STUDY.md`. `YAML_ALIASES_STUDY.md` §1 declared marks A1–A6 before code. `reasoning/yaml_aliases.py` reads the declared two-record slice `items[11]` (`devops_ladder`) and `items[12]` (`GLM_Pipeline_Kit`) of the supplied `INTAKE_snapshot.yaml` with `yaml.compose` and `yaml.BaseLoader`, so every scalar stays exact text and no float is built. It records 75 unique scalar leaves once and records the 2 alias paths (`items[11].evidence` aliasing `items[11].studies` under `id001`, and `items[12].evidence` aliasing `items[12].studies` under `id002`) with their target paths and anchors; it does not descend into an alias, so the aliased scalars are not duplicated. All 6 of 6 marks hold: the harvest holds 1,662 records (1,214 structured, 45 prose and 403 YAML), 8 of 8 questions answer with provenance, both unknown terms refuse `no harvested definition`, 4 old answers stay kept, no float site is on the path, and the earlier 302–310 marks hold with stored measurements re-taken. `test_yaml_aliases.py` has 25 tests. No held check ran and no Lean verification is claimed.

## 20.68 The capped rational comparison from pirg_lattice (Phase 315)

Phase 315 carried the last open computation of `hiding_in_floats`: the `pirg_lattice` decision oracle as a comparison lane under the tool surface. `EXACT_COMPARE_STUDY.md` §11 declared marks C1–C6 before code. `reasoning/pirg_decide.py` ports the Stern–Brocot bracket and `decide(x, boundary, cap)`, returns `cert_event` or `cert_not_event` with a Farey bracket witness and determinant 1, or `inconclusive` when the cap cannot force the order. `tool compare capped <N> <a>, <b>` and the English routes `is 9/20 below 2/5 at cap 3` and `compare 1/3 and 1/2 at cap 100` answer. All five supplied battery cases match; a declared 6,400-decision grid over 16 non-negative rationals, 20 boundary values and caps 1–20 gives 0 wrong certificates and 0 bad witnesses; cap 3 is `inconclusive` for `9/20` against `2/5` while cap 20 certifies `cert_not_event`; malformed, non-rational and negative inputs are refused by name; no float site or certain float division sits in the module; and ordinary `tool compare` still holds 5 of 5 D marks. `test_pirg_decide.py` adds 9 tests. The paper study table records 62 tests for `EXACT_COMPARE_STUDY`. No new report subject was added, no held check ran and no Lean verification is claimed.

## 20.67 The ten cross-domain witnesses of the supplied exact-arithmetic atlas (Phase 314)

Phase 314 took the next open task of `hiding_in_floats`: the ten cross-domain witnesses of the supplied `atlas_of_exact-arithmetic_discoveries` folder (case studies 1–10), previously unread by the study and carried only as supplied scripts. `EXACT_COMPARE_STUDY.md` §10 declares marks X1–X6 before code and `reasoning/cross_domain_atlas.py` recomputes all ten in exact `Fraction` arithmetic: the Gauss map on `F_31/F_32` terminates in 30 steps with `[1]*29+[2]` by two paths and reconstructs; `H_12 x = 1` has solution all ones and the closed-form `H_4` inverse multiplies to the identity; the Cassini orient2d determinants are `-1, 1, -1` and 1,000 D'Hondt ties hold; the dead-ReLU pre-activation is `-1/10^8 < 0`, the simplex reduced cost `1/10^9 > 0`, and the branching witness has `R0 > 1` and positive survival; the PageRank solve sums to 1 with `pi[2] > pi[1]`; the `(3/5, 4/5)` rotation keeps squared length 1 over 100 steps and the audio step is 11; and the currency triangle returns its amount exactly. All 6 of 6 marks hold; `tool atlas` and the English route `read the cross-domain atlas` answer, a malformed argument is refused, and no float site or certain float division sits in the module. `test_cross_domain_atlas.py` adds 8 tests. It is carried as a tool census, not a new report subject, because the report-subject list and pinned report answers are held; case studies 11–14, the Lean files and the stored output files stay named. No held check ran and no Lean verification is claimed.

## 20.66 The grid half of glm_vision_experiments_v14 at scale on the supplied ARC_50 tasks (Phase 313)

Phase 313 closed the limit recorded in `VISION_INSPECTION_STUDY.md` §2: the supplied `glm_vision_experiments_v14` filter, understand and cross-domain passes were not measured at scale because the ARC puzzles were absent. The supplied `ARC_AGI/ARC_50` item now carries the 50 ARC training tasks byte-identical to `arc_agi_17`; §8 declared marks V1–V6 before code and `reasoning/vision_grid.py` applies the ported `vision_faculties.py` unchanged over those files. All 50 tasks are read (167 training pairs, 53 test pairs), `understand` proposes 600 candidates, the eight-dimension filter keeps 52 and cuts 548 (exact share 137/150, about 91.3 %), every cut has a named reason, and 0 verified candidates are cut (0 false cuts). One rule verifies on training — `rotate_90` on `1e0a9b12` — and predicts its stored test output exactly; 1 test pair is solved, 0 wrong, 0 ambiguous and 52 test pairs (49 tasks) are refused. `ae58858e` is not solved because this port leaves out the conditional recolour that `vision_stack.py` carries; that is the module's own recorded limit. `tool vision grid` and the English route `read the vision grid report` answer the census, the stored report is `reasoning/_data/vision_grid_study.json`, no float site or certain float division sits in the three grid modules, and `test_vision_grid.py` adds 7 tests beside the 14 existing vision-faculty tests. The self-inspection marks P1–P5 stay met; the study manifest holds 11 of 11 marks. On 17 December 2026 (Phase 314) the item was completed through the intake ladder: `VISION_INSPECTION_STUDY.md` §9 records that no Lean file is owed, `lean_not_owed` is recorded, `glm_use` is the `tool vision grid` route, acceptance quotes the study with all 11 marks, and the item advanced `tested -> measured -> absorbed` into `source_material/done/`, absorbed into `reasoning/substrate_inspection`, `reasoning/vision_faculties`, `reasoning/vision_grid` and `runtime/toolbox`. No held check ran and no Lean verification is claimed.

## 22. Measured Capability

### 22.1 The four instruments

| instrument | what it measures | result |
|---|---|---|
| end-to-end CLI evaluation | the command line in a fresh interpreter per question, scored asymmetrically | <!--figure:evaluation-case-count-->245<!--/figure--> cases: 149 answered correctly, 28 refused as expected, **0 confidently wrong** |
| capability probes | where the library stops, asked as user questions | 33 probes: 20 hold, 13 break — each break a located boundary, not a failure |
| benchmark suites | solver functions against curated and exhaustive task sets | 2,389 / 2,390 across 5 suites, every suite above its declared baseline |
| test suite | the package's own regression net | <!--figure:suite-->(not yet measured: suite)<!--/figure--> |

The thirteen probe breaks are the machine's measured edges, spread over nine
areas (algebra, carriers, dynamic carriers, layers, reals, scale, semantics,
substrate; every runtime probe holds). The four that matter most for a user,
in the probes' own terms: the repair radius is exactly 3 — at weight 4 six
codewords are equally near and at weight 5 the answer is unique, confident and
wrong, because the octads form `S(5,8,24)`; the Norton–Sakuma product is not
associative; the TAX law is exact on binary carriers and fails over the
naturals; and the vocabulary is exactly the registers
([`CAPABILITY_ASSESSMENT.md`](../CAPABILITY_ASSESSMENT.md) §3). Each is the
machine reporting a theorem of Parts I–IV back as behaviour.

### 22.2 The pre-registered language probe

The sharpest single measurement of what blocks fuller reasoning is a probe of
<!--figure:probe-questions-->34<!--/figure--> English questions with a declared
pass mark of <!--figure:probe-pass-mark-->17<!--/figure-->. Asked through the
default path it scores <!--figure:probe-correct-->2<!--/figure--> correct,
<!--figure:probe-wrong-->1<!--/figure--> wrong and
<!--figure:probe-refused-->31<!--/figure--> refused — a declared failure, kept
as one ([`BLOCKERS_STUDY.md`](BLOCKERS_STUDY.md)). Widening the lexicon to
<!--figure:probe-lexicon-held-->62<!--/figure--> of the probe's
<!--figure:probe-lexicon-words-->127<!--/figure--> content words moved nothing;
translating the first twenty questions into the query grammar by hand showed the refusals
are three different failures — <!--figure:oracle-parsed-->6<!--/figure-->
parsed, <!--figure:oracle-surface-->10<!--/figure--> held by a register but
unreachable, <!--figure:oracle-absent-->4<!--/figure--> absent
([`PROBE_ORACLE_STUDY.md`](PROBE_ORACLE_STUDY.md)). The field surface, the
ordering operation and the typed planner of §19 were built against exactly
that diagnosis, and through the planner the widened frozen probe now passes its
mark at <!--figure:plans-probe-correct-->26<!--/figure--> correct.

### 22.3 Which faculty moved

The standing target of the project is narrow: a round moves it when the system
**derives** (produces an answer no register holds), **addresses** (recovers an
answer from the geometry when the query is not the stored key) or **refuses**
(withholds an answer that would have been wrong) better than before, under a
perturbation declared in advance. [`BLOCKERS_STUDY.md`](BLOCKERS_STUDY.md) §1
separates the three mechanically, and on its own count only
<!--figure:probe-derived-->95<!--/figure--> measured results were derivation
rather than lookup or addressing when it was taken. Across the
<!--figure:plans-questions-->225<!--/figure--> questions asked both through the
grammar and through the typed planner, the
<!--figure:plans-gained-->169<!--/figure--> answers the planner gains sort into <!--figure:plans-gains-derive-->90<!--/figure-->
derived, <!--figure:plans-gains-table-->77<!--/figure--> looked up and
<!--figure:plans-gains-address-->2<!--/figure--> addressed
([`SEMANTIC_PLAN_STUDY.md`](SEMANTIC_PLAN_STUDY.md) §7). Derivation is the
scarce faculty and stays the one most worth a round.

### 22.4 The four questions, answered as measurements

1. **Mapping.** Yes for the registers (every carrier re-derived from its
   source on load) and for the Lean development (every declaration read back
   exactly from its address). For open English, only through declared frames
   (§19); for program text, the address is a real index that loses to text
   search when names are present and holds when they are not (§21).
2. **Reasoning.** Addressing and refusal are strong and measured; derivation
   is real but narrow — Buckingham-Pi from an exact nullspace, wheel
   derivations over declared axioms, exact arithmetic and conversion inside
   typed plans — and the probe of §22.2 is the measure of how narrow.
3. **Generation.** The machine works with what it holds rather than only
   recalling it wherever a declared operation composes rows (ordering,
   extremum, conversion, plans, wheels); it does not yet compose across a union
   of declared relations, and says so (the first candidate in `STATUS.md`
   §3.4).
4. **Real, accurate, checkable.** Every answer carries its own re-derivation;
   the evaluation has no confidently wrong answer; the known wrong value in a
   register is named rather than hidden.

## 23. The Negative Results

The Positioning calls a refuted claim a result, because it is the cheapest
thing the project produces and the most easily lost. These are the ones that
bear on the system as a whole; each is the verdict of the study named.

| claim tested | verdict | study |
|---|---|---|
| the harmonic register's intervals are distinctive on the lattice | not reproduced against an undecoded control | [`HARMONY_STUDY.md`](HARMONY_STUDY.md) |
| the economic register's prices are distinctive on the lattice | not reproduced; the control is not beaten | [`ECONOMICS_STUDY.md`](ECONOMICS_STUDY.md) |
| the fine-structure constant's wobble signature is structurally distinctive | too weak to spend on (B = 1.79 bits, below the pre-registered gate), so the landscape was not enumerated | [`WOBBLE_LANDSCAPE_STUDY.md`](WOBBLE_LANDSCAPE_STUDY.md) |
| a Leech address retrieves better than reading the words | no — beaten decisively by plain text; for documents, a complete shortlist but no better ranking | [`ADDRESS_RETRIEVAL_STUDY.md`](ADDRESS_RETRIEVAL_STUDY.md), [`CORPUS_ADDRESS_STUDY.md`](CORPUS_ADDRESS_STUDY.md) |
| the proposed zero-storage Leech sieve is complete | sound and 99.4 % incomplete, with the one-line repair stated | [`ZERO_STORAGE_STUDY.md`](ZERO_STORAGE_STUDY.md) |
| the supplied reverse-call planner earns promotion | safety gate holds, utility gate fails on the project's own evaluation set; not promoted | [`REVERSE_CALL_PLANNER_STUDY.md`](REVERSE_CALL_PLANNER_STUDY.md) |
| the elementwise product binding inverts | refuted: <!--figure:binding-product-zero-->1,133<!--/figure--> of the carriers read zero somewhere | [`SUPPLIED_PORTS_STUDY.md`](SUPPLIED_PORTS_STUDY.md) |
| the supplied conversational GLM's higher-order analogy adds a constraint | does not survive being re-run | [`CONVERSATION_STUDY.md`](CONVERSATION_STUDY.md) |
| the accumulator is a receipt of the history | the identity holds and the reading does not: it records the integral mod 1 and nothing else | [`NOW_RECEIPT_STUDY.md`](NOW_RECEIPT_STUDY.md) |
| the full norm family is a safe ladder | no — one wrong answer; the rung at fault is retired | [`NORM_FAMILY_STUDY.md`](NORM_FAMILY_STUDY.md) |
| program-text escalation is safe | no — 13 wrong answers, repaired only by a second reading | [`OPERATION_ESCALATION_STUDY.md`](OPERATION_ESCALATION_STUDY.md) |
| the deep-hole classifier is stable under a seed change | no at the first layer (3 of 10); yes one layer up (10 of 10) | [`DEEP_HOLE_STUDY.md`](DEEP_HOLE_STUDY.md) |
| nine claims in the archive's scripts | false, and proved false in the retrieved Lean | [`RETRIEVED_LEAN_STUDY.md`](RETRIEVED_LEAN_STUDY.md) |
| two questions the archive's deep dive asked | both negative, and both more useful than a positive | [`ARCHIVE_DEEP_DIVE_STUDY.md`](ARCHIVE_DEEP_DIVE_STUDY.md) |
| the pre-registered language probe passes on the default path | no — 2 / 1 / 17 against a mark of 10; passes only through the planner | [`BLOCKERS_STUDY.md`](BLOCKERS_STUDY.md) |
| the Golay/Leech encoding helps the engineering surface | no advantage found, and none claimed | [`ENGINEERING_LANGUAGE_STUDY.md`](ENGINEERING_LANGUAGE_STUDY.md) |
| naive composition of true formula wheels is safe | no — 158 of the 161 cross-wheel formulas it licenses are wrong (`energy = 2 * mass * speed_of_light^2` among them); a declared junction table removes all 158 and keeps the 3 laws | [`CONNECTED_MACHINE_STUDY.md`](CONNECTED_MACHINE_STUDY.md) |
| the carried fork's declared-case stage reaches 90 % at every case-set size | no — 85.8 % at 32 cases, with 0 wrong; and outside its closed world it misreads | [`CARRIED_FORK_STUDY.md`](CARRIED_FORK_STUDY.md) |
| escalating a deep-hole tie to the Leech lattice resolves it without new information | no — every tie lifts to a certified A₁²⁴ deep hole, and the soft estimate is right on 512 of 768 against a 90 % mark | [`CARRIED_FORK_STUDY.md`](CARRIED_FORK_STUDY.md) |
| the Leech escalation on a soft channel built from the machine's own views adds to the second reading | no — proved: it ranks the fork as the summed view distance, whose minimum is the intersection; equal on 46,728 of 46,728 reads | [`SECOND_VIEW_STUDY.md`](SECOND_VIEW_STUDY.md) |
| minimising the error measure (TAX) inside a coset is a new decoder | no — it is exactly the complete decoder, on 3,136 of 3,136 reads | [`SUBSTRATE_NATIVE_COGNITION_STUDY.md`](SUBSTRATE_NATIVE_COGNITION_STUDY.md) |
| the knowledge base's hardened-storage law (`LAW_STORAGE_HARDENED_001`) | refuted: the decoder is right exactly when the error has weight at most 3 (`unique_leader_iff`) | [`LAW_REGISTER_STUDY.md`](LAW_REGISTER_STUDY.md) |
| three of the knowledge base's unresolved laws (51 % decoding at rate 1/20; carriers closer than 8; a norm-2 Leech vector) | refuted: 0.9702, distance at least 8, no norm-2 vector | [`LAW_TRIAGE_STUDY.md`](LAW_TRIAGE_STUDY.md) |
| five declared answers of the stepwise planner's second round | wrong as declared: a temperature level fed as a difference; amended to `LEVEL_AS_DIFFERENCE`, one held-precision mark withdrawn | [`MEASURANDS_STUDY.md`](MEASURANDS_STUDY.md) |
| a conversion between measurands can be read as an identity | no — the naive control answers 7 declared conversion cases, every one wrongly | [`MEASURAND_REGISTER_STUDY.md`](MEASURAND_REGISTER_STUDY.md) |
| the soft confidence floor keeps its promise at every fixed rate on the hunted grid | no — 37 of 525 cells break, 2 of them on the grid; repairs measured, adoption left to the owner | [`RATE_POSTERIOR_STUDY.md`](RATE_POSTERIOR_STUDY.md) |
| the relay's gain is a stable property of the mechanism | no — it is a measurement of the current corpus: Phase 59's added file made it tie text on the goal set (2 carried, 2 lost) with the strict band ending at 1/5, and Phase 61's three files restored a strict gain on every set (13 carried, 0 lost) | [`STACK_RELAY_STUDY.md`](STACK_RELAY_STUDY.md) |

Parts I–IV carry their own negatives, which §25.4 collects: the fine-structure
fit worth less than one bit, the substrate unable to derive c, "φ shears"
wrong, the archive's "d² always even" and "exactly half" refuted, and the
floor over 13 not invertible.

---

# Part VI: Method

## 24. How the Repository Keeps Itself Honest

A research programme that spans this much fails most often not by being wrong
but by *ageing*: a figure typed into a document that the code has since moved,
a finding written nowhere, a round re-run in full because nothing recorded what
it depended on. The repository is built against that failure.

**Standing rules with instruments.** [`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md)
states <!--figure:directives-->24 standing rules<!--/figure-->, each naming the
instrument that enforces it, and `report directives` prints each instrument's
live verdict. Among them: no floats (D7), checked by parsing every module; an
operation that is not the substrate's own used only at declared sites (D9,
D11); where Lean and Python disagree, Lean is the specification (D8); a layer
ships with its refinement check (D12); an escalated re-reading is declared
before it is taken (D13); something not yet relied on lives in the sandbox with
a computed promotion checklist (D14); every round says which of derivation,
addressing and refusal it moved, or that it moved none (D15).

**Every figure generated.** Directive D6: every figure a document quotes is
generated by the code that reports it. `glm_universal/figures.py` writes
`FIGURES.md`, inline figure markers carry the live value into the prose
(as throughout this paper), generated blocks carry whole tables, and
`tests/test_figures.py` fails when a document and the code disagree.
[`GLM_Complete_Number_Theory_Evidence.md`](GLM_Complete_Number_Theory_Evidence.md)
goes further: its own test re-runs its generator and compares every table cell
by cell.

**A document is data.** Directive D10: every document is classified by rule,
carries a tier-0 block (question, verdict, deciding figure, the function that
recomputes it), is addressed, and is checked — the verdict must be grounded in
the document's own words, every link must resolve, and every current-state
document must be reachable from [`ENTRY.md`](../ENTRY.md). The corpus holds
<!--figure:corpus-documents-->421<!--/figure--> documents, of which
<!--figure:corpus-state-documents-->414<!--/figure--> describe the system as it
is and <!--figure:corpus-archive-documents-->7<!--/figure--> are records of a
round, and [`DIGEST.md`](../DIGEST.md) is their tier-0 reading, generated.

**Sign off only what moved.** Directive D16 and `glm_universal/signoff`: every
test file and instrument is signed against a digest of everything it depended
on — its import closure computed with `ast` — so a change re-runs what it
touched and nothing else, and a release runs everything with the exhaustive
cases on. The cost of that loop is itself measured
([`ITERATION_COST_STUDY.md`](ITERATION_COST_STUDY.md)).

**The round.** Orient from the whiteboard and the status document, take a
named candidate, declare the measurement before taking it, work against the
cheapest gate that could fail, write the finding where it belongs — the study,
the status document, the phase record, the Lean — and close with refresh,
check and release ([`ITERATE.md`](../ITERATE.md)). Fifty-nine phases are
recorded in [`MASTER_PLAN.md`](../MASTER_PLAN.md) and its archive, and the
discipline above was assembled over them rather than present from the start.

### 24.1 The cost of an iteration, and the order of work (Phases 78 and 87)

Two rounds ran out of time on checking rather than on work, and Phase 78
fixed the cause ([`ITERATION_COST_STUDY.md`](ITERATION_COST_STUDY.md) §5g):
one copy of the Lean development, built in place; unit closures that follow
what a unit actually reads, so a docstring is not a dependency; generated
figures masked from the digests of the units that only quote them; and one
closing command, `signoff --close`, that runs only what the release question
still calls stale. A median Lean edit now makes a few dozen units stale rather
than the whole suite.

Phase 87 read the open candidates together at the owner's request
([`ROADMAP_STUDY.md`](ROADMAP_STUDY.md)). The 49 open items reduce to seven
tracks — several were one piece of work under two or three letters — ordered so
that each round reads what the one before built: the measurand register
(taken by Phase 87), the loop through the planner (taken by Phase 88), typed
operators (taken by Phase 90), frames generated from declarations (taken by Phase 91), discourse state (taken by Phase 92), the register
against the world (taken by Phase 93), the third sort and the imperative grammar (taken by Phases 94 and 95), second readings (taken by Phase 96) and retrieval. Three items
wait on the owner's decision and three on material from outside the project.

### 24.2 A To-Do list, one checklist, and this paper kept current (Phases 111 and 119)

Phase 111 cut `STATUS.md` from 2,992 lines — a stack of "the round before"
paragraphs — to a To-Do list (the instrument table in one screen, the open
items grouped and each naming the study section that states it), and wrote the
close of a round down as one exact checklist (`ITERATE.md` §4): every edit in
one batch, then three commands. Phase 119 added one line to that checklist, at
the owner's direction: **this paper is updated in every development run**, as
the record of the GLM as a whole — a new subsection for what the round built,
the synthesis of Part VII and the appendices brought level with it. Before
Phase 119 the paper stood at Phase 101; that revision brought it to Phase 119,
Phase 120 added §19.18, Phase 121 added §20.7, Phase 122 added §20.8, Phase 123 added §20.9, Phase 124 added §20.10, Phase 125 added §19.19, Phase 126 added §19.20, Phase 127 added §20.11, Phase 128 added §20.12, and Phase 129 added §20.13.

---

# Part VII: Synthesis

## 25. Synthesis: Proved, Calibrated, Measured, Refuted, Open

### 25.1 The Proven Core

The following are established mathematical facts, machine-checked in Lean in this repository's development unless marked otherwise:

1. **The binary substrate is forced up to one choice.** From "there is a distinction" → 𝔽₂ → (ℤ/2ℤ)ⁿ → Hamming metric → perfect three-error-correcting codes exist only at lengths 7 and 23 (for n ≤ 2000, `perfect_triple_length`) → parity extension to 24 (`parityExt_min_distance`) → Golay code → Leech lattice via A → B → C. No choices are made in this chain until the parity extension, which is chosen for self-duality.

2. **The layer architecture is formally verified.** The five-layer stack is a refinement chain. Information lost at a boundary is exactly new expressive power gained. The ascent is forced by capacity constraints. The dyadic tower is infinite, strictly increasing, cumulative, and exhaustive.

3. **TAX conservation is exact on binary carriers and irreparably broken above.** The boundary is a single constant (Y = 1/(π + 2/π) ≠ 1/2), proved.

4. **The Golay snap radius is sharp.** Unique repair at distance ≤ 3, a six-fold tie at 4, uncorrectable at ≥ 5. The boundary is a single integer. The code's own numbers — the weight enumerator, `S(5,8,24)`, `λ₄ = 5` — are theorems about the development's code, not quotations.

5. **No finite symmetry produces a transcendental number.** φ enters as a character value; π and e must come from flows. For a lattice symmetry the statement needs only irrationality, and it now holds unconditionally for e as well as π, because e is proved irrational (`GLM.SeedRoles.lattice_character_ne_eSeed_unconditional`).

6. **The floor function is not invertible.** Three different seed monomials produce hull 13, so seed recovery is impossible (`GLM.SeedRoles.three_monomials_give_thirteen`, `GLM.SeedRoles.thirteen_not_invertible`; retrieved from the archive's projection development in Phase 61).

7. **The refractive-index law is falsifiable.** n(T) = (24+T)/27 with no empirical parameters. Diamond falsifies it (T > 24).

8. **Gray code is the optimal read channel.** Exactly one bit flip per step (`gray_single_bit`), and the jump between two states is `pop(gray(a XOR b))` (`d2_eq_pop_gray_xor`). **Correction:** "exactly half" is false at every finite width; the sharp statement is `2·gray = binary + 2` (`gray_two_mul_eq`).

9. **Reversible gates perfectly conserve state.** Toffoli and Fredkin are involutions and bijections. The composition has order 3 (`round_cubed`), not order 2. Inverse rounds undo forward rounds exactly. Kink count is rotation-invariant (`kinks_rotate`) and always even (`kinks_even`); single flips move it by {-2, 0, +2}, not exactly ±2.

10. **The delta–sigma stream is exactly characterised.** Its average converges at O(1/N) (`dsAverage_error_le`); its ones count is a floor (`dsOnes_eq_floor`); its least period is the denominator of a rational input and an irrational input never repeats (`ds_rational_period_iff`, `ds_irrational_aperiodic`); its accumulator records the integral mod 1 and nothing else (`acc_eq_iff_fract_eq`).

11. **The machine's refusals are theorems.** A comparison across scales is refused because a rescaling can flip it (`naive_order_is_not_scale_free`); a column with a hole has no extremum (`extremum_over_present_is_not_the_extremum`); the planner refuses when two licensed plans disagree and its rule is order-independent (`disagreement_is_ambiguous`, `accept_perm`); a conversation tie is refused (`tie_is_refused`).

12. **The MOG cube supports a complete verified micro-language** — words with dimension, true sentences, connectives, conversation, learning — proved in the archive's 43-file development; its geometric half is rebuilt here, its language half is not (§12, Appendix C).

13. **The seeds are forced by their roles and by nothing below them.** No seed is a ratio of counts (`seeds_not_ratio_of_counts`); φ, π and e are each the unique number playing its role (`phi_unique_positive_root`, `pi_least_positive_zero`, `e_unique_unit_growth_base`); φ is the least quadratic Pisot number but not the least Pisot number (`quadratic_pisot_ge_phi`, `plastic_lt_phi`).

14. **The machine's sentences read back.** Every grammar of the reverse surface is uniquely readable: the prefix-first terms (`render_injective`), count-first literals for any item spelling that is (`encLit_injective`), and any grammar whose every construct is a head with a counted list of parts (`GLM.ImperativeGrammar.encT_injective`); and a step limit on a program only withholds an answer, never changes one (`exec_mono`, `exec_agree`).

15. **Roots with no expression in radicals are proved so.** Five certificates — two non-real roots in prime degree, a Frobenius cycle shape no affine map has, Jordan's theorem through an `(n - 1, 1)` element, compositions, and primitivity in a degree that is not a prime power — each rest on a step proved in Lean (`QuinticRadicals`, `FrobeniusRadicals`, `PrimitiveRadicals`, `ComposedRadicals`, `PrimitiveDegree`), with one step used and not proved: Dedekind's theorem (§19.15).

16. **The information inequalities the machine proves are sound for every distribution.** Shannon's inequalities hold for every entropy function of finitely many finite variables (`GLM.CopyLemma.entropicFn_shannon`); the copy lemma holds for every finite distribution (`copy_lemma`); Zhang–Yeung therefore holds for every four variables with nothing assumed (`zhang_yeung_entropic`), and has no Shannon-type proof (`GLM.NonShannon.zhang_yeung_not_shannon`); the Ingleton inequality fails for an explicit law (`ingleton_violated`) (§19.16).

17. **Transcendental spectra are bracketed by theorems.** For one Robin end and for Robin at both ends a root lies in every declared interval (`robin_root_exists`, `robin_both_root_exists`) and the stated function is an eigenfunction there (`robin_eigenfunction`, `robin_both_eigenfunction`); on a symbolic interval each root is bounded in closed form by arctangents (`robin_root_bounds`); and the rate-distortion dual bound is a theorem (`rd_dual_lower_bound`) (§19.16).

18. **The Golay carrier is optimal in its regime, and its tie is forced.** No design of 4,096 words in 24 bits, with any decoder, decodes correctly more often on the bit-flip channel than the GLM's code (`GLM.Golay24.golay_optimal`); every such design leaves at least 7,254,016 received words at distance 4 or more (`negative_space_floor_4096`), and one correcting three flips corrects at most one sixth of the four-flip corruptions (`weight4_resolved_le_4096`); a seven-bit sender tag and a soft reading within squared distance 8 each resolve the tie soundly (`tag_resolves`, `soft_certificate`; Phase 133, §20.14). A tag absorbs as many flipped bits as the least tag weight over the octads allows (`mtag_separation`): none for the seven-bit tag (`tag7_one_flip_misleads`), two for the fifteen-bit protected tag (`tag15_corrects_two`, sharp), and an intact tag disagrees with every wrong decode on up to seven flips (`tag_flags_miscorrection`; Phase 134, §20.15). Every parity tag giving each octad tag weight `D` has at least `D + 6` bits, so the seven-bit tag is the shortest that resolves every tie, and the protected tags are the shortest built on seven bits (`tag_length_floor`, `tag7_shortest`, `protected_tags_shortest_of_shape`; Phase 135, §20.16).

19. **Continued-fraction streams are certified.** A value inside an interval whose two ends share `n` continued-fraction terms shares them (`GLM.CertifiedStreams.cfPrefix_certified`), and Gosper's homographic transform emits a term only when every tail of the input gives it (`gosper_emit_sound`); `tool continued fraction` and `tool mobius` emit by exactly these rules (Phase 136, §19.24).

20. **A tool's number may be composed without weakening it.** Entry `k` of a certified continued-fraction prefix is the `k`-th term of every value in the interval (`GLM.ToolValues.select_certified`), the convergent recurrence gives the finite expansion's value in lowest terms (`cfValue_eq_conv`, `conv_coprime`), and a reading within `ε` that separates two fractions by more than `2ε` decides the nearer (`nearer_of_margin`); the stepwise planner composes tool values by exactly these rules (Phase 137, §19.25).

21. **The nearest fraction is proved for every bound.** The nearer of the last convergent within `N` and the semiconvergent below the next is at least as near `x` as every fraction with denominator at most `N` (`GLM.NearestFraction.nearest_fraction_candidates`), and a run-time Farey certificate is enough to prove any one answer (`farey_certificate`); convergent denominators grow like the Fibonacci numbers, so the planner's search for the first convergent past a bound ends without a cap (`conv_denominators_fib`, `search_terminates`) (Phase 138, §19.26).

22. **Primality is certified at any size.** A proper factor or a Fermat witness shows a number is not prime (`GLM.PrimalityCertificate.factor_witness`, `fermat_witness`), and an accepted Pratt certificate shows it is prime (`pratt_sound`); the stepwise planner's primality step above 10^12 answers only with a certificate checked by exactly these rules (Phase 139, §19.27).

23. **Primality from part of `p - 1`, or from `p + 1`.** An accepted Pocklington certificate — a factored part `F` of `p - 1` with `p < (F + 1)^2` and a witness for each prime of `F` — shows its number prime (`GLM.PrimalityCertificate.pocklington_sound`), and so does an accepted N+1 entry, in which `X` has order exactly `p + 1` in `(Z/p)[X]/(X^2 - P X + 1)` (`lucas_prime`), or any chain mixing the two (`mixed_sound`); `2^521 - 1` and `33! - 1` are checked by the kernel (Phase 140, §19.28).

24. **Primality from an elliptic curve.** An accepted elliptic-curve entry — a point on `y^2 = x^3 + a x + b` modulo `p` with a nonzero discriminant, whose `k`-th multiple is affine and is killed by a prime `q` certified earlier with `4p < (q - 1)^2` — shows its number prime (`GLM.PrimalityCertificate.elliptic_prime`), from the bound of `2r + 1` points on a curve over `ZMod r` (`card_point_le`), and so does any chain mixing it with the Pocklington and N+1 entries (`elliptic_sound`); `2^255 - 19` is checked by the kernel (Phase 141, §19.29).

25. **Loops whose step grows.** If each pass of a loop moves its state by `d + m·g` — an accumulator adding a counter — then `K` passes move it by `K·d + C(K, 2)·g` and a run that then reaches a final state halts after exactly `i + K·p + n` steps (`GLM.QuadraticLasso.halts_of_quadratic_jump`); if every pass follows the first, it never halts (`never_halts_of_quadratic_lasso`); and the first change of a quadratic comparison may be found by bisection on its two monotone stretches (`sign_change_persists`, `cmp_of_sign`) (Phase 142, §19.30).

26. **A carrier read by its address.** Under a sound stored table — each entry's radius no larger than the distance from its centre to every other carrier — every answer of the guarded ladder is the strictly nearest carrier and equals a full scan (`GLM.AddressRead.read_strict_nearest`, `read_agrees_with_scan`), whatever order the rungs are tried in (`read_order_independent`), with an honest margin (`margin_lower`); and when the query's known move plus its distance lies inside the radius, the answer is the carrier the query was made from (`read_origin`) (Phase 143, §20.17).
27. **Junctions of carriers that share coordinates.** No function of the coordinates names each of two carriers with equal coordinates (`GLM.CoordinateJunction.no_read_separates`); under a junction-sound table — every carrier off an entry's coordinates at least the stored radius from its centre, which every sound Phase 143 table is (`jsound_of_sound`) — an answer of the read is strictly nearer than every carrier off its coordinates (`jread_junction_nearest`), its junction is exactly the scan's least-distance set (`jread_scan`), independent of the order of the rungs (`jread_order_independent`), and contains a moved query's origin when the move is inside the margin (`jread_origin`) (Phase 144, §20.18).

28. **Waiting and asking.** Information about a tie only removes candidates, in any order (`GLM.TimedQuestion.after_perm`); under truthful answers a tie left with one candidate holds the truth and one left with none proves an answer false (`resolved_eq_truth`, `contradicted_not_truthful`); observations constant on the tie never shrink it, so no function of the coordinates resolves a junction (`no_coordinate_question_resolves`); and `Nat.clog 2 n` halving yes/no questions resolve `n` candidates while no adaptive strategy of fewer always does (`optimal`) (Phase 145, §20.19).
29. **The question answered in the path.** A reply only removes candidates (`GLM.AnsweringQuestion.reply_removes`, `after_reply`); each splitting reply removes at least one candidate (`dialogue_bound`), so under truthful replies a dialogue has fewer replies than the tie has candidates (`dialogue_length_lt`); and one confirming question catches a single false reply (`confirm_catches`) (Phase 146, §20.20).
30. **Reading to the certificate.** A deep hole certified under a patience is certified under any budget at least as large, with the same vertex set (`GLM.BudgetReading.budget_agrees`); the budget reading is uncertified only when no start inside the budget carries the certificate (`budget_refuses_only_without_cert`); and a patience can stop uncertified where the budget reading certifies (`patience_may_refuse`) (Phase 147, §20.21).
31. **A ranking certified by the guarded read.** When the guarded read answers, the head of every distance ranking of the carriers is its answer (`GLM.NearestAddress.ranking_head_eq_read`), every later carrier lies outside a margin the head is strictly inside (`ranking_tail_outside`), and a query moved from carrier `t` by less than the margin has `t` at the head (`ranking_head_origin`) (Phase 148, §20.22).
32. **The gate from the rule.** The configuration reading's answer rule fires wherever the per-type criterion holds (`GLM.HoleReportsL5.rule_fires_of_resolvesAt`); if every re-read query satisfies the rule against its own reference, every reference recognises itself (`gate_of_rule`); and the global criterion `ρ = 2W/B < 1` is sufficient but not necessary for that gate (`criterion_not_necessary`) (Phase 149, §20.23).
33. **The tie held open.** Every member of a ranking's head, and so every member a history of replies leaves live, is at the least distance (`GLM.NearestQuestion.after_least`); true replies about a carrier in the head resolve the tie to it (`resolved_is_meant`), and a carrier outside the head is never confirmed (`outside_never_confirmed`) (Phase 150, §20.24).
34. **The chain run as a program.** With causal computed steps and honest carried steps, the machine's values are the honest values (`GLM.PlannerLadder.machine_eq_honest`); a step drifts exactly when its claim is not honest (`drift_eq_lies`); the gated pipeline promotes exactly when nothing drifts (`promoted_iff_no_drift`), and rolling back the journal restores the files however far the run got (`rollback_journal`) (Phase 151, §20.25).
35. **The machine reads what it carries.** A register said as lines `@row.field=value;` has a line found exactly when its entry holds that value (`GLM.CarriedRead.find_iff_eq`); below the first lie the machine's values are the honest values (`machine_honest_below`), and the first lie drifts at its own step (`first_lie_drifts`), so nothing drifts exactly when no claim lies (`no_drift_iff`) (Phase 153, §20.27).
36. **The corpus as what the GLM knows.** Counted on the repository's own documents, the integer model is additive and order-free (`GLM.CorpusKnowledge.train_append`, `train_perm`), predicts only from a strict maximum and refuses a tie (`predict_some_iff`, `predict_eq_none_of_tie`); measured (Phase 154), it predicts the next token of novel sentences at 21.5% against a 6.9% baseline and a 2.7% order control, improves as the corpus grows and refuses every backwards-spelled term; the guarded reading's coverage (K3, K3′) and `define`'s definitional rate (K8, K8′) missed their marks.
37. **Friction.** A reader that at each step keeps its reading or moves to the leader switches no more often than the leader (`GLM.Friction.held_switches_le`), the sticking reader stays within its margin (`held_within_margin`), and the contact score never overturns a lead larger than its factor (`contact_keeps_large_lead`); measured (Phase 156), the GLM's failure under small movements of a question is a refusal, not a guess — after `settle_question`, 1,136 of 1,291 moved evaluation questions hold and none slips.
38. **The machine sorts.** The `k`-th smallest reading is `v` exactly when `v` is a reading with at most `k` readings below it and more than `k` at or below it (`GLM.FoldMachine.kth_eq_iff`), so a witness's window checked by counting is an order statistic; the stable position of a row (rows above plus earlier equal rows) is injective (`stablePos_injective`); and `FIND "@k="` fails exactly when the register holds no entry at `k` (`absent_iff`) (Phase 160, §20.34).
39. **The study ledger.** A predecessor relation that links only to strictly earlier phases has no cycle, whatever the links are (`GLM.StudyLedger.no_cycle`), and every chase back through it stops (`ledgerPred_wellFounded`) (Phase 161, §20.35).
40. **Source tiers.** The model of the documents a predicate keeps plus the model of those it drops is the whole model (`GLM.SourceTiers.train_filter_add`); a positive common factor never changes the guarded prediction (`predict_smul`); the confirmed reading answers only what the whole corpus answers and the written tier has counted, so every confirmed answer has a written witness (`confirm_witness`) and a reading resting only on the supplied tier is refused (`confirm_eq_none_of_no_written`); measured (Phase 162), it is the one declared policy that raises precision on written text (§20.36).
41. **The Leech shells.** Every vector of squared length 32 in the Leech lattice, defined by Conway's construction from the Golay code, has one of the three shapes (`GLM.LeechShells.minimal_shape`); in the octad shape the support is an octad and the minus signs are even in number (`minimal_even_support`); the generating-function count on the Golay census gives 196,560, 16,773,120 and 398,034,000 (`shells_from_census`); measured (Phase 164), it agrees with the theta series through norm 14 and corrected a stored shell (§20.38).
42. **The Leech kissing number.** A vector is a minimal vector of the Leech lattice exactly when it is an octad vector with an even number of minus signs, a pair vector, or an odd vector on a codeword (`GLM.LeechKissing.minimal_iff`), and there are exactly 196,560 of them (`leech_kissing_number`), proved by an explicit bijection on the Golay census (Phase 165, §20.39).
43. **The machine's π.** `π = 16 arctan (1/5) − 4 arctan (1/239)` (`GLM.PiMachine.machin`); the machine's two-integer Horner loop computes the arctangent series's partial sums exactly (`atH_arctan_sum`), and the four integers it forms from them enclose π for every number of terms (`piEnds_enclose`) (Phase 166, §20.40).
44. **Every Leech shell.** For every `t`, the number of vectors of squared length `16t` in the Leech lattice equals the census-weighted generating-function count (`GLM.LeechShellCount.shellArr_correct`), because over a codeword pattern the product of the coordinates' generating functions depends only on the weight (`prod_pattern`); the first eight shells are theorems (`leech_shell_sizes`) (Phase 180, §20.53).
45. **Improper maps times units.** A map keeping the Minkowski form up to a positive square `s²` is `s` times a Lorentz map (`GLM.LorentzUnits.conformal_split`), hence `s · B · P^a · T^b` with `B` proper orthochronous (`conformal_eight`); two demonstrations never fix its component (`scaled_plane_partner`) (Phase 181, §20.54).
46. **The Lorentzian lift.** Every Golay tie, doubled, is at the Leech covering radius (`GLM.GolayDeepHole.golay_tie_deep_hole`); in the lift a tie is a mirror and no reflection-invariant rule breaks it (`GLM.LorentzianLift.reflection_invariant_tie`) (Phase 182, §20.55).
47. **The evidence space.** Weighted cues sum to `W · L(x̄) + (D/2) · w` (`GLM.LorentzianEvidence.evidence_decomp`), with `⟨V, V⟩ = −W · D` (`evid_norm`), null exactly when the cues agree (`evid_null_iff`); analogy is evidence with weights 1, −1, 1 (`analogy_evidence`); a question settling `m` candidates on disjoint blocks has at least `m − 1` positions (`card_ge_of_separates`) (Phase 183, §20.56).

### 25.2 The Calibrated Results

The following are empirical calibrations, internally consistent but not derived from first principles:

1. **The EM scale function** S(λ, HW) = λ/[HW × (Y + 1/8)] is validated against 48 EM references. It is derived from the substrate's definition, not curve-fit, but the substrate's definition itself contains a chosen constant, Y = 1/(π + 2/π), whose form is not derived.

2. **The mass scale** is internally consistent: m_e formula (0.00919% error), m_μ/m_e ratio (0.02938% error), cross-check m_e × ratio → m_μ (0.039% error). The WOBBLE cancels in the cross-check.

3. **The proton-to-electron mass ratio** m_p/m_e = 1836 + 2L_s achieves 0.0000374% error — the most precise alignment point, worth 2–3 bits of evidence.

4. **The 190 kJ/mol scale factor** is an empirical conversion between geometric work and bond energy, fitted over 114 element pairs whose thermodynamic convention is not stated (§11.5). It places the substrate's *energy* scale in the molecular and optical range; its derived *length*, 17 μm, is not molecular.

5. **Element property encoding** achieves r > 0.90 for electronegativity and boiling point from 24-bit Golay/Leech encodings.

6. **Bond energy prediction** reaches r = 0.55 with warping strategies, and bond order classification reaches 86.8% accuracy.

### 25.3 The Measured Machine

The following are measurements of the machine, each against a control or a declared set, each recomputed by the instrument named in Part V:

1. **No confidently wrong answer** in <!--figure:evaluation-cases-->245 CLI cases<!--/figure-->, 28 of them refusals the machine was expected to make.
2. **The language probe passes through the planner** (<!--figure:plans-probe-correct-->26<!--/figure--> of <!--figure:probe-questions-->34<!--/figure-->) and fails through the grammar alone (<!--figure:probe-correct-->2<!--/figure-->); the planner has been the default path since Phase 63.
3. **Every declared operation behaves as declared**: field surface, ordering, extremum, scale conversion and conversation each answer and refuse exactly the cases declared before the run.
4. **Escalation is safe where it is shipped**: 462 of 568 on the construction ladder and <!--figure:normesc-correct-->467<!--/figure--> on the repaired norm ladder, both with 0 wrong — on the queries they were chosen on: on three held-out perturbation sets the norm ladder answers 8, 1 and 2 wrongly, and the placement guard (§20.13) removes every one of those while keeping 91 to 95 per cent of the correct answers; the program-text operation made safe by a second reading at a counted cost.
5. **The engineering surface** answers 53 of 63 pre-registered questions and correctly refuses the other 10, with 0 wrong.
6. **Addressing** is deterministic and exact on the Lean corpus, loses to text search when names are present, and holds when they are not.
7. **The certificate frames** answer 26 of 33 declared questions and refuse the other 7 as declared, with 0 wrong (Phase 63).
8. **The Python dialect** equals CPython on 83 of 83 declared programs and names 26 of 26 refusals, every answer re-derived in a fresh interpreter (Phase 64).
9. **The carried fork** resolves deep-hole reads with 0 wrong from every certified stage (Phase 65).
10. **One question path** reaches every surface: 0 of 177 contract cases diverted, 136 more declared questions answered correctly than by the planner alone, 0 wrong added; and across wheels the licensed union answers 3 laws and refuses 158 wrong formulas, 0 wrong (Phase 66).
11. **Reverse Three Column Thinking** generates the language column from the mathematics with 0 collisions over 176,617 terms, and answers every declared entailment, solve, bounds and equivalence case as declared with a re-checked certificate, 0 wrong — over ℚ (Phase 67), with disjunction and a loop into the planner (Phase 68), and over ℤ (Phase 69).
12. **Native parity**: the two-book native ranking beats the raw features on both Lean query sets and equals the like-for-like standard ranking exactly; the read-back scorer solves 24 of 24 controller tasks where the shipped Leech scorer solves 18 (Phase 70).
13. **Native words**: a Golay name per token carries word overlap exactly, and the native word ranking was ahead of the standard on both Lean query sets on its first reading (Phase 71).
14. **The stepwise planner** answers compound questions and goals over the formula wheels only when every licensed reading or derivation agrees, and has been widened in six declared rounds — units, held precision, comparatives and class folds, holes, kinds of quantity, a register of measurands — each with 0 wrong (Phases 72–73, 76, 84–87).
15. **The retained laws** were read against the running substrate: 11 absorbed as live facts serving 36 of 36 declared questions, 3 refuted, the rest retired by declared reason (Phases 74, 75, 83).
16. **Confidence**: the decoder's confidence is exact and checked by brute force on 2,112 reads; a working floor is found where one exists, the second reading has one at a bit-flip rate of 1/10 where the decoder alone has none, and the rate is estimated from the reads (Phases 77, 80–82).
17. **The integer decision** answers all 22 questions round three of the reverse surface refused, 0 wrong, and agrees with enumeration on a 300-system battery (Phase 79).
18. **The loop through the planner**: Python programs that call `derive`, `ask` and `solve` answer 44 of 44 declared cases as declared, 0 wrong; the router answers 29 of 29 such questions where it answered 0 before; 66 of 66 declared mutations are rejected; and the same questions in English are answered by no surface (Phase 88).
19. **Typed operators**: real, reactive and apparent power, the power factor, the work and the torque answer 43 of 43 declared cases as declared, 0 wrong, where the router answered 0 before; a monomial control answers 15 of them wrongly (Phase 90).
20. **Frames from a declaration**: the stepwise planner's fold frames are generated from one declaration and read 638 of 638 texts as the hand-written readers did; the widenings written as entries in it answer 54 of 54 declared cases as declared, 0 wrong (Phase 91).
21. **Discourse state**: a fold's tie carried as a column of the rows' own answers, *the one before that*, *both of them* and *why?*, and follow-ups licensed by every surface answer 29 of 29 declared conversations as declared, 0 wrong, where Phase 55's layer gives 0 of the 20 new-behaviour cases as declared (Phase 92).
22. **The register against the world**: all 354 element cells of atomic weight, ionization energy and configuration are decided against frozen CIAAW and NIST values at stated precision, never overwriting the register; 24 of 24 declared questions as declared, 0 wrong, where the machine answered 2 before; and the completion gate now survives a nested holdout of its own selection (Phase 93).
23. **The third sort**: strings, tuples and ranges are said and read back, 28 of 28 declared sentences as declared where 0 were before, 1,116 battery terms with 1,116 distinct sentences; the dialect's string methods, lists and dicts equal CPython on 63 of 63 declared programs (Phase 94).
24. **The imperative grammar**: programs with state are said and read back — all 7 Phase 64 programs with state, 13 of 13 declared sentences, 21 of 21 further programs, each equal to CPython, each trace replayed by a fresh interpreter; 1,412 battery programs with 1,412 distinct sentences; 0 wrong of 450 on a post-hoc battery; one earlier refusal made more specific, so its no-regression mark is not met as declared (Phase 95).
25. **Second readings**: a register that stores a codeword in three rotated views resolves 680,064 of 680,064 common-mode four-error reads, 0 wrong, where one view leaves every one open; two views can never suffice, which is proved (Phase 96).
26. **Unpacking and the view on demand**: the dialect admits argument unpacking with none of 311 earlier programs moved; three views resolve 84,480 of 84,480 independent reads; reading the third view only while the fork is open gives the three-view answers on all 680,064 common-mode reads for about two thirds of the view reads (Phase 97).
27. **Symbolic parameters**: 13 of 13 outside questions whose answer is a formula in letters, 18 of 18 systems, every answer gated by substitution, 0 wrong; one transcendental equation bounded exactly (Phase 98).
28. **A register in degrees Celsius**: 10 of 10 ordering, 3 of 3 column and 9 of 9 planner cases as declared, 0 wrong, the offset carried exactly onto the kelvin (Phase 99).
29. **The declared resampling**: one retrieval lead of eighteen is an effect under a rule declared before the code; the rest are draws, and the declared control failed (Phase 100).
30. **Citations in Lean's scope**: 99.1 % of the citation reader's edges confirmed by the elaborator, against 52.1 % for the reader it replaced; every retrieval figure re-taken under the repaired relevance; and *does A rest on B* answered with a re-checked witness, 12 of 12 after a declared miss (7 of 12, 0 wrong) was repaired (Phase 101).
31. **Rules induced from demonstrations**: over 2,250 queries in fifteen grid and bit-string families the solver that answers only when every fitting operator hypothesis agrees gives 0 wrong answers at a cost of 129 refusals, where reading single operators first gives 12 wrong and answering without the agreement gate 19; the kit's two open families go from 0 to 49 of 50 (Phase 175).
32. **Asking for the separating example**: of 129 refusals forced by disagreeing fitting rules, 127 answered right after one asked example and 0 wrong, the asking proved to stop and its answer proved the true rule's; the pipeline kit's own tests and demo reproduced inside the GLM (Phase 176).
33. **Ordinary derivation reached the typed planner**: the prime-limit plan derives the largest prime dividing numerator and denominator from a positive rational or a named interval's declared ratio with the field plan agreeing (held-out rows 3, 3, 3 and 5; new positive rationals 7, 7, 5 and 1 exact, 0 wrong; non-positive values refused), and the seven answered derivation-law operations carry a typed law-derivation plan with the same question-frame body and gate (14 of 14 probe rows planner / typed planner / law-derivation / derive, 0 wrong; refused law reading stays on frames); live reach stays 33/34 with 0 wrong and 34/34 stable, typed planner reads 29 canonical and 30 paraphrased with 1 refused, by_faculty is derive 22 on both sides, plans are named 30 and 31, and the held-out language live split reads 43 derive / 33 table / 11 no plan / 3 refused without touching the stored scored sets (Phase 615).
34. **Ordinary dimensions derived from the declared unit**: the dimension-derive plan computes SI7 from a named quantity's declared unit string through the exact unit parser and the declared base-unit definitions, with the existing dimension field plan agreeing (five held-out rows L M T^-2 x3, L^2 M T^-2 and L^-1 M T^-2; four new rows L T^-1, L T^-2, L^2 M T^-3 and L^-3 M exact, 0 wrong; refusal controls silence and carbon keep no plan and stay refused); live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, typed planner reads 30 canonical and 30 paraphrased with 1 refused, nl composition reads 2 on both sides, by_faculty is derive 23 / table 7 on both sides, plans are named 31 and 31, and the held-out language live split reads 48 derive / 32 table / 7 no plan / 3 refused without touching the stored scored sets. Five of six pre-registered marks are met and P4 is missed because its paraphrased reader split was declared 31/1 while live is 30/2; the miss is kept (Phase 616).
35. **Ordinary norm-family rung count derived from generated rungs**: the rung-count plan counts the keys generated by `norm_family.family_rungs()` from the declared bases and scaling rule, with the existing count/rungs field plan agreeing (six declared target rows and four new wordings all 25, 0 wrong; refusal controls stay refused); the projected counts were checked against the baseline before pre-registration and all six marks P1-P6 are met: live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, readers stay typed planner 30 / nl composition 2 / grammar 1, by_faculty is derive 24 / table 6 on both sides, plans_named is 31/31, by_frame replaces count 1 with rung-count 1, and the held-out language live split reads 51 derive / 29 table / 7 no plan / 3 refused with 89/90 and only the iron catch test wrong (Phase 617).
36. **Ordinary returned fields derived from the function source**: the returns-derive plan reads only a declared function surface, parses its source without executing it, and takes the sorted string keys of every returned dictionary literal as the returned field names, with the existing returns field plan agreeing (five declared target rows and three new wordings — completeness 8 fields, molecules_report 11, coverage_table 7 — exact, 0 wrong; silence stays refused with no plan); the projected counts were checked against the baseline before pre-registration and all six marks R1-R6 are met: live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, readers stay typed planner 30 / nl composition 2 / grammar 1, by_faculty is derive 25 / table 5 on both sides, plans_named is 31/31, by_frame replaces returns 1 with returns-derive 1, and the held-out language live split reads 54 derive / 26 table / 7 no plan / 3 refused with 89/90 and only the iron catch test wrong (Phase 618).
37. **Ordinary element group-block categories derived from periodic position**: the group-block plan reads the element row's declared atomic number z through the field surface, derives period, group and block through `periodic_table.position_of`, applies the exact lanthanide/actinide ranges 57..71 and 89..103 and p-block staircase rule, and checks the stored group_block field for agreement (nine declared target rows and four new wordings — chlorine Halogen, sodium Alkali metal, neon Noble gas, iron Transition metal, carbon Nonmetal — exact, 0 wrong; rule matches all 118 element categories; triangle and silence stay refused with no plan); the projected counts were checked against the baseline before pre-registration and all six marks G1-G6 are met: live reach stays 33/34 with 0 wrong and 34/34 stable on both sides, readers stay typed planner 30 / nl composition 2 / grammar 1, by_faculty is derive 26 / table 4 on both sides, plans_named is 31/31, by_frame drops field from 4 to 3 and adds group-block 1, and the held-out language live split reads 60 derive / 20 table / 7 no plan / 3 refused with 89/90 and only the iron catch test wrong (Phase 619).

### 25.4 The Refuted Claims

Kept because a refuted claim is a result: the fine-structure fit is worth less than one bit of evidence; the substrate cannot derive c (it is recovered identically, `substrate_c_is_circular`); "φ shears" is wrong (the Fibonacci matrix is a stretch); the archive's "d² is always even" (`exists_odd_d2`) and "Gray flips exactly half" (`gray_two_mul_eq`) are false; the accumulator is not a receipt of its history (`receipt_collision`); walking a polygon is Euler's totient, not a new primality test (`subCycles_eq_zero_iff_prime`); the product binding does not invert; the harmony and economics correspondences are not reproduced against their controls; the fine-structure constant's wobble signature is too weak to spend on; the address does not beat plain text; nine claims of the archive's scripts are proved false (§23); the knowledge base's hardened-storage law is refuted (`unique_leader_iff`), as are three of its unresolved laws; and the project's own expectation that the soft floor keeps its promise at every rate on the hunted grid failed.

### 25.5 The Open Problems

**Of the substrate and its physics:**

1. **The mass residual (0.00919%).** The single most important open problem of the physics. If the residual is α² × (geometric factor), it would connect the UBP mass scale to QED. The corrected value (9.19×10⁻⁵, not 7.2×10⁻⁵) makes the α² hypothesis less clean (1.726α², not 1.35α²).

2. **Null model uniqueness.** 33 out of 50,000 random transcendental combinations match m_e within 0.01%. The formula is motivated (structural integers, precision-stable) but not proven unique.

3. **The missing length.** The substrate cannot derive c (Buckingham's Π theorem). It would need a predicted absorption or scattering length independent of c. Absent that, the correct claim is "the substrate calibrates to a 17 μm cell", not "the substrate derives c".

4. **The TAX spectrum.** Integer TAX (n ≤ 1.778) and codeword TAX (n ≤ 1.235) give different ceilings. The model must commit before it can be tested.

5. **Provenance.** The 275 unreachable physics entries of §4.5 need a coordinate for "of" — what a quantity is a measure *of* — not a new layer.

6. **The VOA beyond the Griess layer.** The state–field map Y(u, z) is now built on the 2A Sakuma algebra (`VOA.lean`), and Borcherds' commutator formula is proved to fail once the discarded modes are dropped; the rank-one Heisenberg vertex algebra is built over the exact rationals (`Heisenberg.lean`). What remains open is the Moonshine module itself: the operator on the 196,884-dimensional Griess algebra, of which these are the finite and the free-boson halves.

7. **Algebraic independence of π and e.** Open problem. The transcendence degree of ℚ(π,e) over ℚ is 1 or 2; both branches of its scalar shadow, whether π·e is transcendental, are formalised conditionally in `SeedRoles.lean` (§16.7).

8. **The κ fit uncertainty.** Every downstream number is proportional to 1/κ. A ±5% fit uncertainty is a ±5% uncertainty on the cell length.

**Of the machine** (the candidates named in [`STATUS.md`](../STATUS.md) §3.4, in the order of [`ROADMAP_STUDY.md`](ROADMAP_STUDY.md)):

9. **The loop read in English.** The register of measurands (Phase 87) and the loop through the planner (Phase 88) are built; what is open is reaching the loop from English — the same questions asked as Python are answered, asked as English they are answered by no surface (§19.5).
10. **Typed physical operators** — taken by Phase 90 (§19.7); what remains is that study's own limits.
11. **Routing `-q` itself** — taken at the owner's request by Phase 89: `-q` goes through the multi-surface router, with 177 of 177 contract verdicts identical.
12. **A held-out set nobody on the project wrote** — two were supplied and read by Phase 89 (§19.6); the 85 located boundaries of the outside set (symbolic parameters, derivations, meta questions, explanations) are open tracks.
13. **The register against the world** — taken by Phase 93 (§19.10); sources for the other fields and the owner's decision on writing any discrepancy back are open.
14. **Typed discourse state** — taken by Phase 92 (§19.9); handing a column to the planner's folds and an outside multi-turn set are open.
15. **The Lean still in the archive.** The MOG cube's language half (about thirty files) is proved in the archive and not rebuilt here, and so are the unported parts of the observer-Y file (Appendix C). The five first-principles and projection files named here before Phase 61 are now rebuilt. Retrieving the language half would put the results quoted in §12 under this repository's own `lake build`.
16. **Reverse Three Column Thinking, round four** — the third sort and the imperative grammar are taken by Phases 94 and 95 (§19.11); open are booleans as terms, Unicode's tables as a register, sets and comprehensions, `break` and closures, and handing a program with state to the planner as a sentence.
17. **Native past parity.** The native word ranking (Phase 71) is built; which of its leads are effects was decided by Phase 100 (§21.3), and the citation relevance under every Lean-corpus figure repaired by Phase 101 (§21.4). Beating the standard rankings on the document corpus (N2, N5) is open ([`NATIVE_WORDS_STUDY.md`](NATIVE_WORDS_STUDY.md)).
18. **Owner decisions.** Routing `-q` (item 11), adopting a repair of the soft floor's on-grid breaks (§20.5), and the outside material of item 12 wait on the owner.
19. **Questions about the development, named by description.** *Which of the lattice results use the Golay decoder?* needs a set of declarations named by a description rather than a name — the field surface's Lean table and the dependency operation composed — and the elaborator's reference read from the compiled library rather than re-taken by a Lean run after every edit ([`CITATION_SCOPE_STUDY.md`](CITATION_SCOPE_STUDY.md) §6).
20. **Derivations, the rest** (left by Phase 119). Six or more variables; claims that neither Zhang–Yeung nor chains of two copies decide; rate distortion with a symbolic source or for continuous sources; Robin conditions at both ends with coefficients of opposite sign (where the number of negative eigenvalues depends on `a`, `b` and `L` together); variable coefficients ([`DERIVATION_FOUR_STUDY.md`](DERIVATION_FOUR_STUDY.md) §6). Dedekind's theorem in Lean, for §19.15.
21. **Explanations, the rest** (left by Phase 120). Recognition of rewordings (30 of 35 held-out rewordings are read by no frame); *why* questions outside the declared 35; explanations themselves, still refused; excited states, isomers and abundances, which the nuclide register does not hold ([`EXPLANATION_ANCHOR_STUDY.md`](EXPLANATION_ANCHOR_STUDY.md) §5).
22. **The separation criterion for the 28-vertex pair** — taken by Phase 122 (§20.8), and the reading put into the answering path by Phase 123 (§20.9), which also reached all 23 Niemeier types (three post hoc) and filled norm 2. Phase 124 (§20.10) gave the certifying reading a proved stopping rule, under which all 23 are certified without a post-hoc step. Open: norm 256, the rule in the walk and the answering path, and the reading in the other deep-hole reports ([`LATTICE_COMPLETION_STUDY.md`](LATTICE_COMPLETION_STUDY.md) §7.6, [`PROBE_BUDGET_STUDY.md`](PROBE_BUDGET_STUDY.md) §7.4). Phase 127 (§20.11) filled norm 256 with the first-hex-digit reading and found the ladder answering 8 of 568 held-out queries wrongly, which became the sharpest open item of the lattice line ([`NORM_256_HEX_STUDY.md`](NORM_256_HEX_STUDY.md) §7.5). Phases 128 and 129 (§20.12, §20.13) took it: the placement guard answers nothing wrongly on four sets and keeps 91 to 95 per cent of the correct answers. Phase 143 (§20.17) put it in the answering path through the `locate` kind. Phase 144 (§20.18) let it answer carriers that share coordinates as junctions. Open: the guarded read for the escalation reports, the `nearest` kind and the evaluation's pinned cases ([`ADDRESS_READ_STUDY.md`](ADDRESS_READ_STUDY.md) §7.7).
23. **Operations, the rest** (left by Phase 125). The ladder in the planner and the session under a frozen-path comparison; more of the batch fragment (`2>&1`, `SORT` options, `FOR /F`); a ranking-function certificate so the machine can say *halts* without running a loop out ([`OPERATIONS_LADDER_STUDY.md`](OPERATIONS_LADDER_STUDY.md) §7.4). Phase 126 certified the never-halting side for counters no line reads; Phase 130 took both: counter lassos let the machine say *halts* past its budget with the exact step count, and *never* for a counter only the output reads or read on an unreachable line (§19.21); Phase 131 took passes that write output and counters compared with a constant variable (§19.22); Phase 132 took passes that print a counter and output past 100,000 lines, and diagnoses growth that is not a translation (§19.23); Phase 142 took quadratic growth, an accumulator adding a counter (§19.30); open are jumps over geometric and cubic growth and the rest of the fragment ([`QUADRATIC_LASSO_STUDY.md`](QUADRATIC_LASSO_STUDY.md) §7.5).
24. **The designed substrate, the rest** (left by Phase 133). Phase 134 put the sender-tag and soft-certificate stages in the answering path through the `carrier` query kind and protected the tag with a code of its own (§20.15). Phase 135 bounded the tag lengths (§20.16). Open: a tag of another shape between the floors (9–10 bits for one flip, 11–14 for two; [`SHORTEST_TAG_STUDY.md`](SHORTEST_TAG_STUDY.md) §7.5), the certificate on a soft reading the GLM produces itself, a guard for the carrier read like the ladder's ([`PROTECTED_TAG_STUDY.md`](PROTECTED_TAG_STUDY.md) §7.5), and the substrate study's other results — the four-label mirror, the 86–128-value Golay tag, the Delsarte bound — which are cited rather than re-proved ([`DESIGNED_SUBSTRATE_STUDY.md`](DESIGNED_SUBSTRATE_STUDY.md) §7.5).
25. **The connected machine, the rest** (left by Phases 136, 137 and 138). Since Phase 143 the two ladder guards are reached from the `locate` kind (§20.17). Since Phase 138 a tool's verdict steers a chain (§19.26), but verdicts come only from the two tools with a boolean figure and from equality with a tool value; the ladder's relations and a law's fate are not yet verdicts. The search reads one shape, whose measure is proved; a search without a proved measure is not admitted, since no cap is to be added. Four of sixteen fresh held-out rewordings are unread and wait for a fresh set ([`TOOL_VERDICTS_STUDY.md`](TOOL_VERDICTS_STUDY.md) §7).
26. **Friction, the third pass** (left by Phase 157). The self-made valley of contact's continuations is carved by the two-token row, not the touches, so wear does not move it; a margin from how much the leader's score moves is untested; the respelling's vocabulary does not know register names the corpus barely uses; use's share of the respelling's weight is not declared ([`FRICTION_TWO_STUDY.md`](FRICTION_TWO_STUDY.md) §7.7).
27. **The domain wheels, the rest** (left by Phase 157). A frame that names which energy is meant (stored or delivered) would answer the two refused domain questions; the oscillator-rotation junction's consequences are to be declared as laws or the junction narrowed, and the union census re-taken under a rule that matches its declared words ([`DOMAIN_WHEELS_STUDY.md`](DOMAIN_WHEELS_STUDY.md) §7.5).

---

## 26. Conclusion

### 26.1 What the GLM Is

The GLM is a mathematically rigorous 24-dimensional substrate with exact rational arithmetic, and a machine built on it, where:
- The charge scale is exact (vertex count → e/12)
- The velocity scale is exact (MONAD/13 → v/c = 0.339, but this is a definition, not a prediction)
- The mass scale is internally consistent (0.009% error, cross-checks pass)
- The photon as minimum-Tax octad is a mathematical fact on the Golay layer (`octad_min_tax`)
- The layer architecture, the code's arithmetic and the machine's refusals are formally verified in a development of <!--figure:lean-files-->441 Lean files<!--/figure--> with no `sorry`
- The encoding system predicts element properties at r > 0.90
- The machine answers <!--figure:query-kinds-->32 query kinds<!--/figure--> over <!--figure:registers-->8 registers<!--/figure-->, re-derives every answer it gives, and refuses with a named reason where an answer would be a guess

### 26.2 What the GLM Is Not

The GLM is **not** a theory that derives physical constants from first principles. The first-principles analysis proved this conclusively: the seeds (π, φ, e) are inputs, not outputs; the monomial producing 13 is a choice; and two of the three headline numerical agreements are within an order of magnitude of what an arbitrary target would have received.

Nor is it, yet, a general reasoner. It derives narrowly, addresses well where names are absent and poorly where they are present, answers open English only through declared frames, and loops only when the loop is written as a program. Those limits are measured, and the measurements are in §22.

### 26.3 The Productive Reframing

**Old:** "Can the substrate derive physical constants?" → No, by Buckingham's Π.

**New:** "Can substrate ratios + SI-defined anchors predict measured constants?" → Partially yes. The substrate supplies dimensionless numbers; the SI supplies the dimensions. This is calibration, not derivation, and it is only as good as the empirical anchors.

**And for the machine:** "Can an exact substrate carry a reasoner?" → It carries one that is never confidently wrong on what it has been asked, whose every answer is re-derivable, and whose every refusal names its reason — which is a narrower thing than a general reasoner and a rarer one.

### 26.4 The Path Forward

The most productive direction is not to chase exact derivations of constants the SI already defines. It is to keep building the **computational engine** — the calibrated substrate as a geometric stability evaluator, and the machine on it widened one declared, measured operation at a time. Derivation is the scarce faculty, and §25.5 items 9–14, 16 and 17 are the next steps toward it — Phase 66 showed on the formula wheels how composition gains a derivation and what it gets wrong without declared measurands, Phases 72–87 made the planner the executive of a chain, and Phase 88 let a program loop through it; item 15 brings the rest of the archive's verified material under this repository's own build.

### 26.5 The Honest Summary

The UBP has genuine mathematical structure that deserves honest acknowledgment. The dimensionless ratios pass null-model tests. The mass scale is internally consistent. The layer architecture is formally verified. The encoding system predicts real chemistry. The machine built on it is exact, checkable and conservative. These are real findings, not numerology.

But the gap between "the substrate has structure that correlates with physical reality" and "the substrate derives physical reality from first principles" remains the central tension of the programme, and the gap between addressing an answer and deriving one remains the central tension of the machine. The studies assembled here map both gaps precisely, and the formal verification ensures that nothing is claimed that cannot be checked.

---

## Appendix A: Every Study

Every document in `studies/`, grouped by the part of this paper it feeds. The
verdict of each, in one line, is in [`DIGEST.md`](../DIGEST.md); this table
says what each is *about* and where this paper uses it.

**The substrate, the layers and the values** (Parts I–II)

| study | subject | used in |
|---|---|---|
| [`INFORMATION_LOSS_STUDY.md`](INFORMATION_LOSS_STUDY.md) | what each layer boundary loses, pair by pair, and the theorems that loss is gain | §4 |
| [`ESCALATION_STUDY.md`](ESCALATION_STUDY.md) | the layer stack on the registers' own carriers, and the resolution ceiling | §4.5 |
| [`CUMULATIVITY_STUDY.md`](CUMULATIVITY_STUDY.md) | three layer families checked for refinement; declared non-edges witnessed | §20.3 |
| [`COMBINER_STUDY.md`](COMBINER_STUDY.md) | why XOR is the only coordinatewise combiner on the substrate, and what a wider output buys | §2.2, §24 |
| [`GEOMETRIC_AMBIGUITY_STUDY.md`](GEOMETRIC_AMBIGUITY_STUDY.md) | the six-fold Golay tie as a sextet, and collapse as a measurement | §3.4 |
| [`TIE_BREAK_STUDY.md`](TIE_BREAK_STUDY.md) | Leech addresses that are not unique, and what a tie-break cannot touch | §21 |
| [`INFINITE_VALUES_STUDY.md`](INFINITE_VALUES_STUDY.md) | irrationals as processes, and what the machine provably cannot do with them | §5 |
| [`NOISE_EXPERIMENT_STUDY.md`](NOISE_EXPERIMENT_STUDY.md) | the wobble as computation: cascades, closed orbits, dither, error feedback | §5.3 |
| [`NOW_RECEIPT_STUDY.md`](NOW_RECEIPT_STUDY.md) | the accumulator as the integral mod 1, and why it is not a receipt of history | §23, §25.1 |
| [`WOBBLE_LANDSCAPE_STUDY.md`](WOBBLE_LANDSCAPE_STUDY.md) | is the fine-structure constant structurally distinctive? pre-registered; too weak | §23 |
| [`HIGHER_LATTICE_STUDY.md`](HIGHER_LATTICE_STUDY.md) | the 32-dimensional Barnes–Wall and 48-dimensional ternary rungs | §8 |
| [`CONSTRUCTION_LADDER_STUDY.md`](CONSTRUCTION_LADDER_STUDY.md) | the eleven-rung ladder from ℤ²⁴ to Λ₂₄, escalated | §20.1 |
| [`NORM_FAMILY_STUDY.md`](NORM_FAMILY_STUDY.md) | the ladder indexed by minimum norm, the unsafe rung retired | §20.1 |
| [`LLVQ_TABLE_STUDY.md`](LLVQ_TABLE_STUDY.md) | the quantiser's scan replaced by a class-table lookup | §17.3 |
| [`ZERO_STORAGE_STUDY.md`](ZERO_STORAGE_STUDY.md) | generating the substrate's tables instead of storing them; the sieve's incompleteness | §23 |
| [`ZERO_STORAGE_V5_STUDY.md`](ZERO_STORAGE_V5_STUDY.md) | the last stored table removed; Golay membership as twelve parity checks | §17.3 |
| [`HEXCOLOUR_STUDY.md`](HEXCOLOUR_STUDY.md) | a hexcolour as a rendering of a carrier, and an address as not a measurement | §21 |

**The audits of supplied material** (Parts III–IV)

| study | subject | used in |
|---|---|---|
| [`GLM_UNIFICATION_BLUEPRINT_AUDIT.md`](GLM_UNIFICATION_BLUEPRINT_AUDIT.md) | every testable sentence of the blueprint given a verdict | Appendix C |
| [`GLM_STUDY_CATALOG_AUDIT.md`](GLM_STUDY_CATALOG_AUDIT.md) | the external findings catalogue as a live claim ledger | Appendix C |
| [`GLM_COMPANION_STUDIES_AUDIT.md`](GLM_COMPANION_STUDIES_AUDIT.md) | the two companion preprints, claim by claim | Appendix C |
| [`SOURCE_SALVAGE_AUDIT.md`](SOURCE_SALVAGE_AUDIT.md) | eleven retrieved Lean files, every number recomputed | §14.1 |
| [`SOURCE_SALVAGE_SECOND_PASS.md`](SOURCE_SALVAGE_SECOND_PASS.md) | eight more results retrieved | §14.1 |
| [`RETRIEVED_LEAN_STUDY.md`](RETRIEVED_LEAN_STUDY.md) | 25 files of Lean from the archive; nine claims found false | §14.1, §23 |
| [`ARCHIVE_DEEP_DIVE_STUDY.md`](ARCHIVE_DEEP_DIVE_STUDY.md) | two questions asked of the archive; both negative | §23 |
| [`PCGS_STUDY.md`](PCGS_STUDY.md) | six systems admitted against six criteria | Appendix C |
| [`GLM_Complete_Number_Theory_Evidence.md`](GLM_Complete_Number_Theory_Evidence.md) | the number-theoretic substrate: every table generated and tested | §2.1, §24 |

**Registers and meaning** (§18)

| study | subject | used in |
|---|---|---|
| [`ELEMENT_COMPLETION_STUDY.md`](ELEMENT_COMPLETION_STUDY.md) | sparse chemistry decided cell by cell | §18.2 |
| [`ADMISSION_STUDY.md`](ADMISSION_STUDY.md) | the door a new name comes in by | §18.2 |
| [`DENOTATION_STUDY.md`](DENOTATION_STUDY.md) | what the undimensioned names denote | §18.2 |
| [`VAGUENESS_STUDY.md`](VAGUENESS_STUDY.md) | a router for vague `related_to` triples | §18.2 |
| [`NAME_COORDINATE_STUDY.md`](NAME_COORDINATE_STUDY.md) | a coordinate for the name, and the control that decides what does the work | §18 |
| [`RELATIVE_MEASURE_PROPOSAL.md`](RELATIVE_MEASURE_PROPOSAL.md) | measure words as relative measures (the proposal) | §18.1 |
| [`RELATIVE_MEASURE_STUDY.md`](RELATIVE_MEASURE_STUDY.md) | the comparison-class register, measured | §18.1 |
| [`CONJUGATE_STUDY.md`](CONJUGATE_STUDY.md) | cross-register analogy through an energy-conjugate table | §18.1 |
| [`ANALOGY_LAYER_STUDY.md`](ANALOGY_LAYER_STUDY.md) | A : B :: C : D, and why a relation is not always a displacement | §22.1 |
| [`HARMONY_STUDY.md`](HARMONY_STUDY.md) | the harmonic register; universality not reproduced | §23 |
| [`ECONOMICS_STUDY.md`](ECONOMICS_STUDY.md) | the economic register; not reproduced | §23 |
| [`RECIPE_STUDY.md`](RECIPE_STUDY.md) | a register regenerated from its description | §18.2 |
| [`LANGUAGE_STUDY.md`](LANGUAGE_STUDY.md) | the question's shape as an object; parser branches deleted | §19 |
| [`LAW_REGISTER_STUDY.md`](LAW_REGISTER_STUDY.md) | the knowledge base's 65 retained laws read against the substrate | §18.4, §23 |
| [`LAW_ABSORPTION_STUDY.md`](LAW_ABSORPTION_STUDY.md) | 11 laws absorbed as live facts behind a planner frame, 49 retired | §18.4 |
| [`LAW_TRIAGE_STUDY.md`](LAW_TRIAGE_STUDY.md) | the 106 unresolved laws triaged by declared reason | §18.4, §23 |
| [`MEASURANDS_STUDY.md`](MEASURANDS_STUDY.md) | kinds of quantity beside dimensions; levels and differences | §19.4, §23 |
| [`MEASURAND_REGISTER_STUDY.md`](MEASURAND_REGISTER_STUDY.md) | a register of measurands; conversions through a stated efficiency | §19.4, §23 |

**The answer surface and the conversation** (§19)

| study | subject | used in |
|---|---|---|
| [`BLOCKERS_STUDY.md`](BLOCKERS_STUDY.md) | what blocks fuller reasoning; the pre-registered language probe | §22.2 |
| [`PROBE_ORACLE_STUDY.md`](PROBE_ORACLE_STUDY.md) | what a refusal is evidence of | §22.2 |
| [`FIELD_SURFACE_STUDY.md`](FIELD_SURFACE_STUDY.md) | one field of one row, over every declared table | §19 |
| [`ORDERING_STUDY.md`](ORDERING_STUDY.md) | two readings ordered, or refused across scales | §19 |
| [`COLUMN_EXTREMUM_STUDY.md`](COLUMN_EXTREMUM_STUDY.md) | a column folded, or refused for a hole or a second scale | §19 |
| [`SCALE_CONVERSION_STUDY.md`](SCALE_CONVERSION_STUDY.md) | the declared table of conversions | §19 |
| [`CONVERSATION_STUDY.md`](CONVERSATION_STUDY.md) | the turn that refers back, licensed rather than guessed | §19 |
| [`SUPPLIED_PORTS_STUDY.md`](SUPPLIED_PORTS_STUDY.md) | role binding and the plan store shipped; the product binding refuted | §19, §23 |
| [`SEMANTIC_PLAN_STUDY.md`](SEMANTIC_PLAN_STUDY.md) | typed question plans, pre-registered held-out sets | §19, §22 |
| [`ENGINEERING_LANGUAGE_STUDY.md`](ENGINEERING_LANGUAGE_STUDY.md) | formula wheels, the Smith chart, analogy, delta–sigma | §19 |
| [`SUBSTRATE_NATIVE_COGNITION_STUDY.md`](SUBSTRATE_NATIVE_COGNITION_STUDY.md) | nine experiments in substrate-native cognition, and the certificate frames they left | §19, §23 |
| [`PYTHON_SPEECH_STUDY.md`](PYTHON_SPEECH_STUDY.md) | the GLM evaluating a declared dialect of Python on the substrate | §19 |
| [`CARRIED_FORK_STUDY.md`](CARRIED_FORK_STUDY.md) | the six deep-hole candidates carried until a later decision | §19, §23 |
| [`SECOND_VIEW_STUDY.md`](SECOND_VIEW_STUDY.md) | a framed register that reads one carrier through its own views | §19.12 |
| [`CONNECTED_MACHINE_STUDY.md`](CONNECTED_MACHINE_STUDY.md) | one question path to every surface, the unreached modules as tools, derivation across wheels | §19.1, §19.2, §23 |
| [`REVERSE_TCT_STUDY.md`](REVERSE_TCT_STUDY.md) | the language column generated from the mathematics; semantic operations over ℚ, with disjunction and the relay, and over ℤ | §19, §19.3 |
| [`INTEGER_DECISION_STUDY.md`](INTEGER_DECISION_STUDY.md) | the Omega test deciding what round three left `INTEGER_UNDECIDED` | §19.3 |
| [`STEPWISE_PLANNER_STUDY.md`](STEPWISE_PLANNER_STUDY.md) | the planner as the executive of a chain; goals over the wheels | §19.4 |
| [`STEPWISE_TWO_STUDY.md`](STEPWISE_TWO_STUDY.md) | units, register values and parity through the chain | §19.4 |
| [`HELD_PRECISION_STUDY.md`](HELD_PRECISION_STUDY.md) | a register value's precision carried as an exact interval | §19.4 |
| [`STEPWISE_THREE_STUDY.md`](STEPWISE_THREE_STUDY.md) | comparatives, prefixes and class folds through the chain | §19.4 |
| [`HOLE_FOLDS_STUDY.md`](HOLE_FOLDS_STUDY.md) | order statistics and folds over a column with holes | §19.4 |
| [`PLANNER_LOOP_STUDY.md`](PLANNER_LOOP_STUDY.md) | programs that call the planner; the loop and its checked table | §19.5 |
| [`TYPED_OPERATORS_STUDY.md`](TYPED_OPERATORS_STUDY.md) | real, reactive and apparent power, and the dot against the cross product | §19.7 |
| [`DECLARED_FRAMES_STUDY.md`](DECLARED_FRAMES_STUDY.md) | the planner's fold frames generated from one declaration, and the widenings as entries | §19.8 |
| [`DISCOURSE_STATE_STUDY.md`](DISCOURSE_STATE_STUDY.md) | a tie carried as a column, further follow-ups, follow-ups on every surface | §19.9 |
| [`REGISTER_WORLD_STUDY.md`](REGISTER_WORLD_STUDY.md) | the element register read against frozen outside values | §19.10 |
| [`THIRD_SORT_STUDY.md`](THIRD_SORT_STUDY.md) | strings, tuples and ranges in the reverse grammar; the dialect widened | §19.11 |
| [`IMPERATIVE_GRAMMAR_STUDY.md`](IMPERATIVE_GRAMMAR_STUDY.md) | programs with state in the reverse grammar, replayed by a fresh interpreter | §19.11 |
| [`SYMBOLIC_PARAMETERS_STUDY.md`](SYMBOLIC_PARAMETERS_STUDY.md) | answers that are formulas in letters; one transcendental equation | §19.13 |
| [`CELSIUS_REGISTER_STUDY.md`](CELSIUS_REGISTER_STUDY.md) | the ITS-90 fixed points held in degrees Celsius, and the scale table's offset row | §19.14 |

**Escalation, addressing and the loop** (§20–§21)

| study | subject | used in |
|---|---|---|
| [`OPERATION_ESCALATION_STUDY.md`](OPERATION_ESCALATION_STUDY.md) | seven operations escalated; program text unsafe | §20.2 |
| [`SECOND_READING_STUDY.md`](SECOND_READING_STUDY.md) | the second reading that makes program text safe | §20.2 |
| [`QUERY_ESCALATION_STUDY.md`](QUERY_ESCALATION_STUDY.md) | escalation as a step of the query loop | §20.3 |
| [`REVIEW_SWEEP_STUDY.md`](REVIEW_SWEEP_STUDY.md) | stalled results ranked before the next re-reading | §20.3 |
| [`DEEP_HOLE_STUDY.md`](DEEP_HOLE_STUDY.md) | Niemeier deep holes classified from trajectories | §20.4 |
| [`DEEP_HOLE_ESCALATION_STUDY.md`](DEEP_HOLE_ESCALATION_STUDY.md) | the same question read one layer up | §20.4 |
| [`DEEP_HOLE_FAILURE_STUDY.md`](DEEP_HOLE_FAILURE_STUDY.md) | the four remaining failures, one mechanism | §20.4 |
| [`LEAN_ADDRESS_STUDY.md`](LEAN_ADDRESS_STUDY.md) | Leech addresses for the Lean declarations | §21 |
| [`ADDRESS_RETRIEVAL_STUDY.md`](ADDRESS_RETRIEVAL_STUDY.md) | retrieval by address, beaten by plain text | §21, §23 |
| [`ANONYMOUS_REGISTER_STUDY.md`](ANONYMOUS_REGISTER_STUDY.md) | take the names away and the structural address holds | §21 |
| [`STACK_RELAY_STUDY.md`](STACK_RELAY_STUDY.md) | the faculties as a stack with a stated gate | §21 |
| [`CORPUS_ADDRESS_STUDY.md`](CORPUS_ADDRESS_STUDY.md) | the repository's own documents, addressed | §21 |
| [`SEARCH_LOOP_STUDY.md`](SEARCH_LOOP_STUDY.md) | a procedure retrieved the way a number is | §21 |
| [`CONTROLLER_STUDY.md`](CONTROLLER_STUDY.md) | propose, check, refuse — six heuristics on 24 tasks | §21 |
| [`NATIVE_PARITY_STUDY.md`](NATIVE_PARITY_STUDY.md) | where a standard method ties a native one, the native one refined to match or beat it | §21.1 |
| [`NATIVE_WORDS_STUDY.md`](NATIVE_WORDS_STUDY.md) | word overlap computed on Golay names of the tokens | §21.2 |
| [`CORPUS_RESAMPLE_STUDY.md`](CORPUS_RESAMPLE_STUDY.md) | every file drop and stride offset: which retrieval leads are effects | §21.3 |
| [`CITATION_SCOPE_STUDY.md`](CITATION_SCOPE_STUDY.md) | citations read in Lean's scope, checked against the elaborator; what rests on what | §21.4 |
| [`DECODER_CONFIDENCE_STUDY.md`](DECODER_CONFIDENCE_STUDY.md) | the decoder's exact confidence, and `TIE` at a deep hole | §20.5 |
| [`CONFIDENCE_FLOOR_STUDY.md`](CONFIDENCE_FLOOR_STUDY.md) | the hunt for a confidence floor that keeps its promise | §20.5 |
| [`AGREE_CHANNEL_STUDY.md`](AGREE_CHANNEL_STUDY.md) | the second reading's exact channel measure | §20.5 |
| [`RATE_POSTERIOR_STUDY.md`](RATE_POSTERIOR_STUDY.md) | the rate estimated from the reads; where the soft floor breaks | §20.5, §23 |
| [`REVERSE_CALL_PLANNER_STUDY.md`](REVERSE_CALL_PLANNER_STUDY.md) | the supplied planner, sandboxed and not promoted | §23 |
| [`ITERATION_COST_STUDY.md`](ITERATION_COST_STUDY.md) | what a round costs, and the cache that stops it repeating work | §24 |
| [`ROADMAP_STUDY.md`](ROADMAP_STUDY.md) | the open items read together and ordered into tracks | §24.1, §25.5 |
| [`QUESTION_SET_B_STUDY.md`](QUESTION_SET_B_STUDY.md) | the two outside question sets, the declared frames and the Capability Failure Matrix | §19.6 |
| [`CONTRACT_MATRIX_STUDY.md`](CONTRACT_MATRIX_STUDY.md) | candidate P's two contract changes tested four ways | §20.5 |
| [`GLM_ACADEMIC_PAPER.md`](GLM_ACADEMIC_PAPER.md) | this paper | — |

**Derivation, algebra and questions about the machine** (§19.15–§19.17, §20.6–§20.10, §21.5)

| study | subject | used in |
|---|---|---|
| [`DOCUMENT_TREE_STUDY.md`](DOCUMENT_TREE_STUDY.md) | the document tree as a third native book; closed in the negative by its ceiling | §21.5 |
| [`NONLINEAR_ELIMINATION_STUDY.md`](NONLINEAR_ELIMINATION_STUDY.md) | systems in letters substitution cannot isolate | §19.15 |
| [`CUBIC_RADICAL_STUDY.md`](CUBIC_RADICAL_STUDY.md) | cubics, nested square roots and the positive-root dual track | §19.15 |
| [`AST_INDEX_STUDY.md`](AST_INDEX_STUDY.md) | the AST address as a retrieval key | §21.5 |
| [`DERIVATION_STUDY.md`](DERIVATION_STUDY.md) | proof search, Euler–Lagrange, transfer functions, boundary value profiles | §19.16 |
| [`DERIVATION_TWO_STUDY.md`](DERIVATION_TWO_STUDY.md) | the rest of track P: eight operations | §19.16 |
| [`CUBIC_TRIG_STUDY.md`](CUBIC_TRIG_STUDY.md) | a cubic in letters with three real roots | §19.15 |
| [`STRAY_BLIND_STUDY.md`](STRAY_BLIND_STUDY.md) | which pairs a stray-blind reading must conflate | §20.6 |
| [`SHARE_SEPARATION_STUDY.md`](SHARE_SEPARATION_STUDY.md) | the separation criterion for the share-carrying rungs at 30720 starts | §20.7 |
| [`CONFIGURATION_READING_STUDY.md`](CONFIGURATION_READING_STUDY.md) | the configuration reading: the 28-vertex pair and every reference hole certified | §20.8 |
| [`LATTICE_COMPLETION_STUDY.md`](LATTICE_COMPLETION_STUDY.md) | the lattice round: the configuration reading answers, all 23 types reached, the empty norms tried | §20.9 |
| [`PROBE_BUDGET_STUDY.md`](PROBE_BUDGET_STUDY.md) | a stopping rule for the certifying reading: no barren stop, a proved budget | §20.10 |
| [`OPERATIONS_LADDER_STUDY.md`](OPERATIONS_LADDER_STUDY.md) | the DevOps ladder as a register; GLM-BAT, an old-style machine said, read and answered with certificates | §19.19 |
| [`INERT_COUNTER_STUDY.md`](INERT_COUNTER_STUDY.md) | inert variables: a non-termination certificate past the control state | §19.20 |
| [`COUNTER_LASSO_STUDY.md`](COUNTER_LASSO_STUDY.md) | counter lassos: *halts* past the budget with the exact step count, and *never* for a translated counter | §19.21 |
| [`CONSTANT_BOUND_STUDY.md`](CONSTANT_BOUND_STUDY.md) | constant bounds and repeated output: a writing pass jumped with its blocks repeated, a counter compared with a constant variable | §19.22 |
| [`AFFINE_OUTPUT_STUDY.md`](AFFINE_OUTPUT_STUDY.md) | passes that print a counter written from a template, long output in run form, and the diagnosis of a refusal with the NRCI as a diagnosis only | §19.23 |
| [`QUADRATIC_LASSO_STUDY.md`](QUADRATIC_LASSO_STUDY.md) | quadratic lassos: accumulators, the first change of a quadratic comparison by bisection on two monotone stretches, and *never* over a growing step | §19.30 |
| [`QUINTIC_RADICAL_STUDY.md`](QUINTIC_RADICAL_STUDY.md) | past degree six; roots with no expression in radicals | §19.15 |
| [`FROBENIUS_RADICAL_STUDY.md`](FROBENIUS_RADICAL_STUDY.md) | the radical-free statement from one Frobenius element | §19.15 |
| [`PRIMITIVE_RADICAL_STUDY.md`](PRIMITIVE_RADICAL_STUDY.md) | composite degree through Jordan's theorem | §19.15 |
| [`COMPOSED_RADICAL_STUDY.md`](COMPOSED_RADICAL_STUDY.md) | compositions whose outer polynomial has no root in radicals | §19.15 |
| [`PRIMITIVE_DEGREE_STUDY.md`](PRIMITIVE_DEGREE_STUDY.md) | primitive groups in a degree that is not a prime power | §19.15 |
| [`META_QUESTIONS_STUDY.md`](META_QUESTIONS_STUDY.md) | questions about the machine answered from its own documents | §19.17 |
| [`DERIVATION_THREE_STUDY.md`](DERIVATION_THREE_STUDY.md) | past the Shannon cone, rate distortion on the whole range, one Robin end | §19.16 |
| [`DERIVATION_FOUR_STUDY.md`](DERIVATION_FOUR_STUDY.md) | the copy lemma in Lean, chained copies, five variables, any distortion matrix, Robin at both ends and with a symbolic coefficient | §19.16 |
| [`EXPLANATION_ANCHOR_STUDY.md`](EXPLANATION_ANCHOR_STUDY.md) | why questions answered in the part a register or a derivation decides; the nuclide register | §19.18 |
| [`NORM_256_HEX_STUDY.md`](NORM_256_HEX_STUDY.md) | norm 256 filled by the first-hex-digit reading; the `√2`-rotated Leech rung and its 4096-colour shortcut; the ladder on held-out perturbations | §20.11 |
| [`CELL_GUARD_STUDY.md`](CELL_GUARD_STUDY.md) | a ladder answer certified nearest from two distances and the packing radius; the retirement rule read on two sets; a third query set | §20.12 |
| [`PLACEMENT_GUARD_STUDY.md`](PLACEMENT_GUARD_STUDY.md) | the certified-nearest ladder with a radius stored per cell: 0 wrong on four query sets, 91–95 per cent of the correct answers kept | §20.13 |
| [`DESIGNED_SUBSTRATE_STUDY.md`](DESIGNED_SUBSTRATE_STUDY.md) | the owner's substrate study brought in: Golay optimal for every 4,096-word design, the tie forced, a sender tag and a soft certificate as new fork stages | §20.14 |
| [`PROTECTED_TAG_STUDY.md`](PROTECTED_TAG_STUDY.md) | the `carrier` query kind, and a sender tag with a code of its own that absorbs two flipped tag bits and flags every wrong decode on up to seven flips | §20.15 |
| [`COORDINATE_JUNCTION_STUDY.md`](COORDINATE_JUNCTION_STUDY.md) | register junctions: carriers that share exact coordinates answered as one junction under Phase 66's junction rule, 193 refusals answered with 0 wrong and 0 earlier answers changed | §20.18 |
| [`TIMED_QUESTION_STUDY.md`](TIMED_QUESTION_STUDY.md) | time and the question: a tie held open until a later step's information resolves it — waited for, or asked for; halving questions at the proved minimum, junctions resolved by asking where waiting cannot | §20.19 |
| [`ANSWERING_QUESTION_STUDY.md`](ANSWERING_QUESTION_STUDY.md) | the question in the answering path: a tie answered by a `key is answer` reply, refused when contradicted or malformed; 8 of 10 marks, 198 statuses unchanged | §20.20 |
| [`BUDGET_READING_STUDY.md`](BUDGET_READING_STUDY.md) | the budget rule in the answering path: a deep hole read to its certificate by the `hole` kind; 256 of 256 held-out walks certified (225 under the walk's patience); 8 of 8 measured marks, 202 statuses unchanged | §20.21 |
| [`NEAREST_ADDRESS_STUDY.md`](NEAREST_ADDRESS_STUDY.md) | the guarded read in `nearest`: a moved carrier or 24 coordinates ranked and certified; 2,362 certified points of 2,982, 0 disagreements; 0 unguarded ladder readings; 7 of 7 measured marks | §20.22 |
| [`HOLE_REPORTS_L5_STUDY.md`](HOLE_REPORTS_L5_STUDY.md) | `L5` in the other deep-hole reports: each round's answer kept verbatim, its question asked of the configuration reading; seed queries 10/10, gate at 8/8 sizes from 240 starts, 4/4 failures correct; 6 of 6 measured marks, 212 statuses unchanged | §20.23 |
| [`CARRIED_READ_STUDY.md`](CARRIED_READ_STUDY.md) | the machine reads what it carries: the registers as files found by `FIND`, the typed planner and the field answers through GLM-BAT; 12 of 12 measured marks, 697 texts unchanged | §20.27 |
| [`CORPUS_KNOWLEDGE_STUDY.md`](CORPUS_KNOWLEDGE_STUDY.md) | the corpus as what the GLM knows: the repository read by rule into folder → document → paragraph → sentence → token, integer context counts, `define`/`continue`/`similar`/`related`, the `corpus` query kind; 7 of 9 marks met (K3, K8 and their amended forms missed) | §20.28 |
| [`CORPUS_DEFINITIONS_STUDY.md`](CORPUS_DEFINITIONS_STUDY.md) | the corpus's definitions graded against the held-out glossary (context ranking 26 against 17 for the first mention, adopted by `corpus define`) and a word's Leech address from its positional counts (number words 64/120 lattice neighbours against 1/120); 3 of 8 marks, 3 of 6 amended | §20.29 |
| [`FRICTION_STUDY.md`](FRICTION_STUDY.md) | friction as a lens: the 222 evaluation questions moved by seven perturbations (surface motion holds, lexical motion sticks; 7 real slips, all from *can you tell me*, settled by `settle_question`, after which 1,136 of 1,291 hold and 0 slip), contact over the whole prompt (a real but small signal; loaded, +203 correct), and a sticking reader (no more switches, proved; flip-flops removed, informative changes kept only without friction); 5 of 12 marks, 5 of 9 amended, 3 of 4 fix marks | §20.30 |
| [`FRICTION_TWO_STUDY.md`](FRICTION_TWO_STUDY.md) | friction, the rest: a did-you-mean by spelling and use (194 of 196 transposed-letter questions read back, none changed; typo runs holding 41 → 193 of 194, 0 slip, no evaluation outcome moved; use alone loses to count), the harness reading `REFUSED`, wear (does not move the self-made valley) and a noise-set margin (returns 24 → 1, final readings 258 → 231); 7 of 14 marks, 1 of 2 amended, 2 of 2 shipped | §20.31 |
| [`DOMAIN_WHEELS_STUDY.md`](DOMAIN_WHEELS_STUDY.md) | five domain wheels chosen by a census of the evaluation's questions, joined to the ten at ten declared junctions: 21 of 23 declared questions answered across domains, 9 of 9 refused, 0 wrong; the two misses ask for an energy the question does not name; 54 of 200 gained union answers declared laws; 3 of 5 marks | §20.31 |
| [`OSCILLATOR_JUNCTION_STUDY.md`](OSCILLATOR_JUNCTION_STUDY.md) | the junction between wave kinematics and the oscillator tried four ways under one declared rule, read through the reference circle: `frequency` only keeps 21 of 21 declared answers, 9 of 9 refusals and 249 of 249 shipped answers, and gives 0 rotor-chain answers where the old junction gave 6; it ships; 4 of 4 marks for the chosen variant | §20.32 |
| [`THERMO_FRICTION_STUDY.md`](THERMO_FRICTION_STUDY.md) | friction as a signal for recovery, three mechanisms judged independently: the heat-gated governor almost never acts (the valley is a basin, not a loop), the prompt anchor is steadier but not more accurate, and sintering a register lexicon reads back 727 of 735 misspelt register words and ships; 13 of 19 marks, 1 of 1 amended | §20.33 |
| [`FOLD_MACHINE_STUDY.md`](FOLD_MACHINE_STUDY.md) | the machine sorts: the 48 folds Phase 153 carried (median, quartiles, k-th largest, rank, top rows, present-row folds, bounds) computed in GLM-BAT by checking a witness's window by counting, holes read as absences; carried steps 92 → 44, 174/174 chains admitted, 702/702 texts unchanged; 8 of 9 marks, 1 of 1 amended | §20.34 |
| [`STUDY_LEDGER_STUDY.md`](STUDY_LEDGER_STUDY.md) | the study ledger: every study as one machine-readable row read from the files (phase, predecessors, marks, amendments, frozen path, digests, status, follow-ups), the predecessor relation acyclic by construction; the files the documents name looked up (11 names corrected, 3 supplied files outside version control); 7 of 10 stored mark counts agree with their figure; 8 of 10 marks, 1 of 2 amended | §20.35 |
| [`SOURCE_TIERS_STUDY.md`](SOURCE_TIERS_STUDY.md) | corpus source tiers: every corpus experiment read on five tiers and on the written tier, the supplied tier and both; the split exact; the supplied tier worth far less than its size for written text but not noise; of three declared policies only the confirmed reading raises precision on written text (57.9% against 56.4%); 7 of 8 marks, 0 of 1 amended | §20.36 |
| [`LEECH_SHELLS_STUDY.md`](LEECH_SHELLS_STUDY.md) | the Leech shells from the lattice's definition: the minimal shapes proved in Lean; every shell counted from the Golay census and checked against the theta series (8 of 8 through norm 14); the stored norm-12 shell corrected; 6 of 6 marks | §20.38 |
| [`LEECH_KISSING_STUDY.md`](LEECH_KISSING_STUDY.md) | the Leech kissing number from the lattice's definition: the minimal shell proved both ways and its 196,560 proved by a bijection with three parameter families; the same families enumerated in Python and tested against the definition; 5 of 5 marks | §20.39 |
| [`LEECH_SHELL_COUNT_STUDY.md`](LEECH_SHELL_COUNT_STUDY.md) | every Leech shell counted and proved: the generating-function procedure proved correct for every shell in Lean, the Phase 164 procedure proved on the shells it ran, the first eight shells as theorems; 6 of 6 marks |
| [`IMPROPER_UNITS_STUDY.md`](IMPROPER_UNITS_STUDY.md) | improper Lorentz maps times a change of units as families of `tool frame`: 238 of 480 scaled improper queries right, 0 wrong, 0 of 717 earlier answers changed; `LorentzUnits.lean`; 8 of 8 marks |
| [`LORENTZIAN_LIFT_STUDY.md`](LORENTZIAN_LIFT_STUDY.md) | the owner's `iter10_lorentzian.py` audited and repaired: every Golay tie an A_1^24 deep hole named by a null vector of II_25,1, no reflection-invariant rule breaking a tie, summed scores over further readings resolving ties; 11 of 12 marks |
| [`LORENTZIAN_EVIDENCE_STUDY.md`](LORENTZIAN_EVIDENCE_STUDY.md) | the lift as an evidence space for reasoning in general: the decomposition, the norm as disagreement, analogy as evidence, the settling question; the certificate guard 61 → 27 decoy errors with 0 right answers lost; 13 of 15 marks |
| [`PI_MACHINE_STUDY.md`](PI_MACHINE_STUDY.md) | the machine sums π: Machin's formula, the arctangent series's error bound and the machine's Horner loop proved in Lean; GLM-BAT's enclosure about 10⁻⁵⁷ wide, 53 certified terms against 19, 80 of 80 one-step π chains admitted; 6 of 6 marks | §20.40 |

| [`ADVERSARIAL_DIALOGUE_STUDY.md`](ADVERSARIAL_DIALOGUE_STUDY.md) | adversarial replies at the `nearest` ties: false, contradictory, repeated, unanswered, malformed and near-option replies; 0 members outside the head ever live over 560 runs, proved for any replies; a consistent liar cannot be told from a truthful informant (proved); an echo no longer read as a confirmation by number; 13 of 13 marks | §20.41 |
| [`CONFIDENCE_CURVE_STUDY.md`](CONFIDENCE_CURVE_STUDY.md) | the corpus confidence curve: sure, balanced and candidate modes declared on a calibration fold; definitions carry a quality description; 6 of 8 marks | §20.42 |
| [`EVIDENCE_MODEL_STUDY.md`](EVIDENCE_MODEL_STUDY.md) | one evidence and result model: every evaluation answer read into one ten-field result; two column-3 replays repaired; 9 of 9 marks on the re-take | §20.43 |
| [`CONTEXT_FRAMES_STUDY.md`](CONTEXT_FRAMES_STUDY.md) | contextual domain frames: which energy, which oscillator and which body drives the wave as declared contexts a question may name; a pin never changes an answer given without it (proved) | §20.44 |
| [`EVIDENCE_IN_USE_STUDY.md`](EVIDENCE_IN_USE_STUDY.md) | the evidence model in use: `GLM.py --result` and the evaluation's replay gate (171 of 177 cases replayed and verified); 7 of 7 marks on the fifth take | §20.45 |
| [`RESUMED_DIALOGUE_STUDY.md`](RESUMED_DIALOGUE_STUDY.md) | the open tie kept across turns: a reply after unrelated turns read 183 of 183 times, every dialogue ending as uninterrupted; an unrelated turn proved invisible to the replies read; the adversarial battery at the `locate` junctions; `report anonymous` pinned on its claim; 9 of 9 marks | §20.46 |
| [`STACKED_DIALOGUE_STUDY.md`](STACKED_DIALOGUE_STUDY.md) | several open ties at once: a reply read against the newest open question it fits or the turn it names, closing that one only, within a window of five unrelated turns; two dialogues interleaved ending as each alone 61 of 61, 0 of 258 replies misbound; 8 of 8 marks | §20.47 |
| [`QUOTED_MEASUREMENTS_STUDY.md`](QUOTED_MEASUREMENTS_STUDY.md) | the answer censuses guarded by the stored measurements their answers quote, re-taken last by the close; the replay gate as the sign-off instrument `replay`; 5 of 5 marks | §20.48 |
| [`PIPELINE_KIT_STUDY.md`](PIPELINE_KIT_STUDY.md) | the owner's pipeline kit in the GLM: its bridge on `leech2`, its seven Lean files, and `tool induce` — rules induced from demonstrations, answered only when every fitting hypothesis agrees; 0 wrong in 2,250 queries; 12 of 12 marks | §20.49 |
| [`INTAKE_PIPELINE_STUDY.md`](INTAKE_PIPELINE_STUDY.md) | the repository check and the intake: every supplied item filed open (`ToDo/`) or finished (`done/`) with one ledger record, and moved towards absorption only when each stage's evidence exists; 0 check errors | §20.58 |
| [`INTEGER_WHEEL_STUDY.md`](INTEGER_WHEEL_STUDY.md) | the owner's integer and Monster provision wheels: 89 of 102 sequence and sporadic-order questions right, 0 wrong, against 0 without them; 28 of 28 negative controls refused | §20.58 |
| [`CENT_WHEELS_STUDY.md`](CENT_WHEELS_STUDY.md) | the cent compiler's formula wheels: 15 of 16 new wheels sound; 63 of 64 laws and 0 of 51 not-a-laws licensed, against 1 law with the fifteen wheels alone | §20.58 |
| [`ITERATION_LANE_STUDY.md`](ITERATION_LANE_STUDY.md) | the iteration lane: the machine's 8 CPUs and the evaluation's default worker count (8 cases 64.4 s → 8.9 s; 237 of 237 in 248 s), the cheap lane and the close in one order with the censuses last; 4 of 4 marks | §20.61 |
| [`CHAT_SURFACE_STUDY.md`](CHAT_SURFACE_STUDY.md) | the chat surface: one echo per query, `:kinds` printing the parser's own table (30 declared readings), and a refusal that says the sentence matched no declared reading; the batch line unchanged; 4 of 4 marks | §20.60 |
| [`INTAKE_CAPABILITY_STUDY.md`](INTAKE_CAPABILITY_STUDY.md) | the intake items absorbed where they measurably help: the Rule 30 hypothesis engine, the derivability engine and the next-term reading, with and without them — ARC 9 of 50 tasks (2 before, a development set), 23 of 30 across five domains (4 before), 0 wrong; 12 of 14 marks | §20.59 |
| [`NL_COMPOSITION_STUDY.md`](NL_COMPOSITION_STUDY.md) | wider natural-language composition over 1,214 harvested meanings, contextual measures and named refusals; 8 of 8 marks | §20.63 |
| [`PROSE_DEFINITIONS_STUDY.md`](PROSE_DEFINITIONS_STUDY.md) | six prose definitions from the supplied canonical squares document, each with sentence, address and live check; 6 of 6 marks | §20.63 |
| [`LANGUAGE_SOURCES_STUDY.md`](LANGUAGE_SOURCES_STUDY.md) | a bold-term bullet prose document, every study manifest and one packing-witness YAML read as language records; 6 of 6 marks | §20.63 |
| [`PROSE_SHAPES_STUDY.md`](PROSE_SHAPES_STUDY.md) | two definition tables and plain-term colon bullets with extra columns and symbols join the prose harvest; 6 of 6 marks | §20.63 |
| [`PROSE_CODEBLOCKS_STUDY.md`](PROSE_CODEBLOCKS_STUDY.md) | a notation block and fenced equation blocks join the prose harvest as 11 records; 6 of 6 marks | §20.63 |
| [`PROSE_PARAGRAPHS_STUDY.md`](PROSE_PARAGRAPHS_STUDY.md) | seven blockquoted labelled definitions continued across later paragraphs join the prose harvest as 7 records; 6 of 6 marks | §20.63 |
| [`YAML_GRAMMAR_STUDY.md`](YAML_GRAMMAR_STUDY.md) | a general YAML grammar reads 61 scalar paths from one supplied document as exact meaning records; 6 of 6 marks | §20.63 |
| [`YAML_ALIASES_STUDY.md`](YAML_ALIASES_STUDY.md) | YAML anchors and aliases over a declared two-record slice of `INTAKE_snapshot.yaml`: 75 scalar leaves and 2 alias paths without duplicated scalars; 6 of 6 marks, 25 tests | §20.69 |
| [`YAML_NODES_STUDY.md`](YAML_NODES_STUDY.md) | YAML non-scalar nodes below the root of `LEECHLEAN_STUDY.yaml`: 14 mappings and 26 sequences (18 empty) with their paths, child counts and emptiness; 6 of 6 marks, 25 tests | §20.71 |
| [`YAML_TAGS_STUDY.md`](YAML_TAGS_STUDY.md) | the YAML tags census over all 50 supplied YAML files: 0 explicit tag events and 0 parse errors, 7 of 7 positive and 5 of 5 negative controls, no record added; 6 of 6 marks, 30 tests; T1 bucket floors amended in Phase 324 to 2 `ToDo` and 47 `done` after the `squares_in_squares` filing move | §20.72, §20.77 |
| [`SQUARE_TABLE_STUDY.md`](SQUARE_TABLE_STUDY.md) | the supplied square table read exactly (`tool squares`), the packing method (`PACKING_METHOD_STUDY.md`: P1–P5, B1–B4) and the exact rotated frame (`ROTATED_FRAME_STUDY.md`: F1–F6); 5 of 5 S marks, 21 tests; completed and absorbed 17 December 2026 into `reasoning/square_table`, `reasoning/placement` and `reasoning/rotated_frame` | §20.77 |
| [`SCHOOL_PHRASES_STUDY.md`](SCHOOL_PHRASES_STUDY.md) | spoken English power phrases in the school forms: `squared`, `cubed`, `to the fourth power` and `to the power 2` read without a new form; 6 of 6 marks | §20.63 |
| [`SCHOOL_FACTS_STUDY.md`](SCHOOL_FACTS_STUDY.md) | the supplied school facts: four register rows, two read from existing registers, moving four of the forty questions; 4 of 4 marks I1–I4, completed and absorbed into `reasoning/science_facts` and `runtime/semantic_plan` | §20.73 |
| [`SCHOOL_FORTY_STUDY.md`](SCHOOL_FORTY_STUDY.md) | the forty supplied school questions asked twice, as supplied and as the machine reads them: 22 school forms, 25 answered as supplied and 26 as read, 0 wrong, 12 of 12 marks S1–S12, completed and absorbed into `evaluation/school_forty` and `reasoning/school_forms` | §20.74 |
| [`PIRG_LATTICE_STUDY.md`](PIRG_LATTICE_STUDY.md) | the supplied pirg_lattice decision oracle: the budgeted Farey-bracket decision and the capped comparison lane (`tool compare capped`), the Hensel square anchors in `reasoning/residue_anchor`, and the item's `certified_upto` defect; 8 of 8 marks G1–G4 and W1–W4, completed and absorbed into `reasoning/pirg_decide` and `reasoning/residue_anchor` | §20.68, §20.75 |
| [`INDEFINITE_INTEGRAL_STUDY.md`](INDEFINITE_INTEGRAL_STUDY.md) | the indefinite-integral school form: an integral of a polynomial in `x` without limits answered with the exact antiderivative plus `C`; 6 of 6 marks | §20.63 |
| [`EXACT_COMPARE_STUDY.md`](EXACT_COMPARE_STUDY.md) | exact comparison of written reals (`tool compare`), the exact-input follow-up (`tool recognize`, `tool measurement`), the ten cross-domain atlas witnesses (`tool atlas`), and the capped rational comparison (`tool compare capped`); 5 of 5 D marks, 6 of 6 M marks, 6 of 6 X marks, 6 of 6 C marks, 62 tests; the item is completed and absorbed 17 December 2026 into `reasoning/exact_compare`, `reasoning/exact_surd`, `reasoning/exact_input`, `reasoning/exact_bound`, `reasoning/exact_simplex`, `reasoning/elf_program`, `reasoning/reach_program` and `reasoning/cross_domain_atlas` | §20.64, §20.67, §20.68, §20.76 |
| [`ARC_AGI_STUDY.md`](ARC_AGI_STUDY.md) | the supplied ARC_AGI item: the exact 161-node, 140-edge ARC_50 colour-relation graph (`tool arc graph`), 50 tasks byte-identical to `arc_agi_17`, and the 04 encoding folder set aside; 6 of 6 marks, 6 tests; absorbed 17 December 2026 into `reasoning/arc_relation_graph` and `runtime/toolbox` | §20.65 |
| [`VISION_INSPECTION_STUDY.md`](VISION_INSPECTION_STUDY.md) | the self-inspection of `glm_vision_experiments_v14` (`tool inspect`) and its grid half at scale on the supplied ARC_50 tasks (`tool vision grid`): 5 of 5 P marks and 6 of 6 V marks, 10 + 14 + 7 tests | §20.66 |

---

## Appendix B: The Lean Development by Theme

Every file of `RequestProject/GLM/`, grouped by what it is about. The
statements are in the files; §14.3 names the headline theorems.

| theme | files |
|---|---|
| foundations and the core's generations | `Foundations`, `Gen2`, `Gen3`, `Computable`, `Permutation`, `Reachable` |
| constants, calibration, physics | `Constants`, `Calibration`, `Lightspeed`, `AlignmentPoints`, `ReadQuantum`, `StepCost`, `Stability`, `TaxConservation`, `DimensionCarrier`, `MeasureView`, `Comparative`, `Denotation` |
| layers and escalation | `Layers`, `LayerChain`, `Cumulative`, `CumulativityRule`, `Tower`, `Stack`, `Escalation`, `EscalationLoop`, `Irrational`, `ConstructionLadder`, `ScaledLadder`, `NormFamily`, `HullExpansion`, `SecondReading` |
| the Golay code and its decoding | `DesignedSubstrate`, `ProtectedTag`, `DecoderConfidence`, `ConfidenceFloor`, `Agree`, `RatePosterior`, `RateRepair`, `GolayMOG`, `Golay/Code`, `Golay/Census`, `Golay/Cesaro`, `Golay/Dynamics`, `Golay/Sextet`, `Golay/CubeMirror`, `GolayBoundary`, `GolayWeightEnum`, `SecondView`, `OnDemandView`, `Steiner`, `LDP`, `Relaxation`, `Endianness`, `TieBreak`, `Combiner`, `Facets`, `ZeroStorage`, `ZeroStorageV5`, `LLVQTable` |
| the Leech lattice, higher lattices and the algebra above | `Shortcut/Substrate`, `Shortcut/Golay`, `Shortcut/GolayWeights`, `Shortcut/GrayCode`, `Shortcut/Leech`, `LeechShells`, `LeechKissing`, `Shortcut/Decoder`, `Shortcut/FactorMap`, `Shortcut/Shortcut`, `GrayJump`, `HigherLattices`, `ShellSigma`, `Niemeier`, `DeepHoleClassifier`, `DeepHoleEscalation`, `DeepHoleFailure`, `Extraspecial`, `Sakuma`, `VOA`, `Heisenberg`, `Superposition`, `ModeAlgebra` |
| the MOG cube (geometric half) | `Cube/Surface`, `Cube/Tax`, `Cube/Stabiliser`, `Cube/Three`, `Cube/HexTiles` |
| values, streams and number theory | `DeltaSigma`, `Sturmian`, `Mantissa`, `Wobble`, `WobbleLandscape`, `Feedback`, `Cascade`, `NowReceipt`, `Transcendental`, `Reversible`, `LogBucket`, `Harmony`, `Totient`, `SpatialArithmetic`, `GridTension` |
| first principles and projection | `Distinction`, `Packing`, `FitCapacity`, `SeedLayers`, `SeedRoles`, `Triad`, `TriadCensus`, `TriadChance`, `Platonic`, `PCGS` |
| semantics and language | `NativeWords`, `LawRegister`, `LawAbsorption`, `Semantics/Grounding`, `Semantics/Meaning`, `Question`, `QuestionNested`, `Recipe`, `Admission`, `Completion`, `Conjugate`, `Vagueness`, `NameCoordinate`, `Corpus` |
| the loop, search and addressing | `ReasoningLoop`, `SearchLoop`, `Controller`, `ConditionalInduction`, `Address`, `Retrieval`, `Relay`, `Anonymous`, `NativeParity`, `CorpusResample`, `CitationScope` |
| the answer surface and the conversation | `FieldSurface`, `ProbeOracle`, `CoordinateOrder`, `ColumnExtremum`, `ScaleConversion`, `Conversation`, `RoleBinding`, `PlanStore`, `SemanticPlan`, `EngineeringWheels`, `SubstrateCognition`, `CognitionRoundTwo`, `PythonSpeech`, `CarriedFork`, `ConnectedMachine`, `ReverseTCT`, `ReverseTCTTwo`, `ReverseTCTThree`, `IntegerDecision`, `ThirdSort`, `ImperativeGrammar`, `DiscourseState`, `RegisterWorld` |
| the stepwise planner and the loop | `StepwisePlanner`, `StepwiseWiden`, `StepwiseFrames`, `HeldPrecision`, `HoleBounds`, `MeasurandKinds`, `MeasurandRegister`, `DeclaredFrames`, `PlannerLoop`, `QuestionSetB`, `QuestionSetBAnswers`, `QuestionSetBMatrix`, `TypedOperators`, `SymbolicParameters`, `CelsiusRegister` |
| equations in letters and radicals | `NonlinearElimination`, `CubicRadicals`, `CubicTrig`, `QuarticResolvent`, `SignFactor`, `QuinticRadicals`, `FrobeniusRadicals`, `PrimitiveRadicals`, `ComposedRadicals`, `PrimitiveDegree` |
| derivations and information theory | `Derivations`, `DerivationsTwo`, `NonShannon`, `CopyLemma`, `RobinBoth` |
| retrieval, the lattice ladder and questions about the machine | `DocumentTree`, `AstIndex`, `StrayBlind`, `ShareSeparation`, `ConfigurationReading`, `LatticeCompletion`, `ProbeBudget`, `HexRung`, `CellGuard`, `PlacementGuard`, `AddressRead`, `CoordinateJunction`, `TimedQuestion`, `MetaAnswers` |
| why questions, anchored in the registers | `ExplanationAnchors` |
| the corpus as what the GLM knows | `CorpusKnowledge`, `CorpusDefinitions` |
| the study ledger | `StudyLedger` |
| corpus source tiers | `SourceTiers` |
| friction: stick-slip readings and contact | `Friction`, `FrictionTwo`, `ThermoFriction` |
| domain wheels and their junctions | `DomainWheels`, `OscillatorJunction`, `ContextFrames` |
| the batch machine and its halting certificates | `OperationsLadder`, `InertCounter`, `CounterLasso`, `ConstantBound`, `AffineOutput`, `QuadraticLasso`, `PlannerLadder`, `CarriedRead`, `FoldMachine`, `ToolMachine`, `ToolValues`, `LeechMachine`, `PiMachine` |
| the question at a tie and the dialogue | `AnsweringQuestion`, `NearestAddress`, `NearestQuestion`, `AdversarialDialogue`, `ResumedDialogue`, `StackedDialogue` |
| the evidence model | `EvidenceInUse` |
| rule induction from demonstrations, and the owner's pipeline kit | `PipelineInduction`, `PipelineKit/Golay`, `PipelineKit/Leech`, `PipelineKit/Lattices`, `PipelineKit/Pless`, `PipelineKit/Fields`, `PipelineKit/Analogy`, `PipelineKit/Permutation` |
| certificates and certified streams | `CertifiedStreams`, `ShortestTag`, `NearestFraction`, `PrimalityCertificate`, `PocklingtonCertificate`, `LucasCertificate`, `EllipticCertificate` |
| the budget rule and the other deep-hole reports | `BudgetReading`, `HoleReportsL5` |
| frame operators and the Lorentz group | `RationalBoost`, `KappaAnchor`, `LorentzPlane`, `LorentzImproper`, `LorentzUnits` |
| colour induction and asking for the separating example | `ColourInduction`, `PipelineAsk` |
| every Leech shell | `LeechShellCount` |
| the Lorentzian lift and the evidence space | `LorentzianLift`, `GolayDeepHole`, `LorentzianEvidence` |
| the axiom audit | `AxiomGuard`, `AxiomAuditAll` |

---

## Appendix C: The Supplied Material, and What Is Still Left in It

This appendix is the answer to *has anything useful been left behind?* For each
part of the supplied archive and each other supplied document it says where the
material went. "Retrieved" means its content is in the package or the Lean
development and is rebuilt and tested here; "audited" means its claims were
restated and given verdicts; "left" means it has not been brought in, with the
reason where one was recorded.

### C.1 The archive, `source_material/GLM-main.zip`

| part | what it is | status | where |
|---|---|---|---|
| `glm_lean/` | the first Lean-backed GLM (`GLM.lean`, `GLM2.lean`, `GLM3.lean`) | retrieved whole | `Foundations.lean`, `Gen2.lean`, `Gen3.lean` |
| `GLM.py`, `README.md` (archive root) | the archive's entry point and overview | superseded by `GLM.py` and the repository's own documents | [`README.md`](../README.md) |
| `glm_machine/`, `glm_3.1/`, `glm_universal/` | the earlier machine scripts (`glm_machine` is GLM v37) and the earlier package | folded into the package in the early phases — `glm_machine` into the runtime layer — with the frame bridge and state migration in `glm_universal/migration/` | [`archive/PACKAGE_README_ARCHIVE.md`](../archive/PACKAGE_README_ARCHIVE.md), [`archive/MASTER_PLAN_ARCHIVE.md`](../archive/MASTER_PLAN_ARCHIVE.md) |
| `light/aristotle_01/` | EM scale calibration, the lightspeed chain, the observer-Y study, the shortcut | retrieved: `Lightspeed.lean`, the `Shortcut/` files, `ReadQuantum.lean`, and the constants and mass-scale bounds of `SubstrateConstants.lean` in `AlignmentPoints.lean` and `FitCapacity.lean`; **left in part**: `ObserverY.lean` — its tax, NRCI and regime results are rebuilt under other names in `Constants.lean` and `ReadQuantum.lean`, but its minimal-vector tax classes (classes A and B coherent, class C transitional), its loop-closure and history-additivity lemmas and its calibrated regime separation are not | §9–§10, §13.4, [`SOURCE_SALVAGE_AUDIT.md`](SOURCE_SALVAGE_AUDIT.md) |
| `light/reports/`, `light/scripts/`, `light/source_documents/`, `light/worklogs/` | the twenty-phase floating-point audit of the lightspeed claims, its synthesis and PDF report, and the working notes behind it | summarised: its structural closures are §10.5, its calibrated core §10.3 and §25.2, its open problems §25.5 items 1–3; the scripts are floating-point and are not re-run, and the source documents are working notes rather than claims | §10, §25 |
| `light/EM_calibration_1/` | the speed-of-light calibration, eleven versions | audited; its surviving arithmetic is in `Calibration.lean` | §10, [`SOURCE_SALVAGE_AUDIT.md`](SOURCE_SALVAGE_AUDIT.md) |
| `leech_lattice/` | the Leech lattice shortcut | retrieved whole | `Shortcut/`, `GrayJump.lean`, §13 |
| `data_object/encoding_definition_attempt_03-08.26/` | spatial arithmetic experiments | summarised (§11) from the archive's own reports; its one Lean file retrieved whole in Phase 61 as `GolayMOG.lean` — lossless Gray identity addresses, the MOG and Leech address tables, and five negative results | §11.7 |
| `data_object/encoding_definition_attempt_04.08.26/` | the 24-bit Golay/Leech chemistry encoding and MOG spatial arithmetic | summarised in §11 from the archive's own reports; its correlations are the archive's figures and are not re-run here | §11 |
| `data_object/FirstPrinciples/` | the first-principles sub-study | retrieved: `Packing.lean` (with `Distance.lean`), `FitCapacity.lean`, `Triad.lean`, and in Phase 61 `Distinction.lean` (as `Distinction.lean`) and `Seeds.lean` (into `SeedRoles.lean`, with the irrationality of e proved rather than assumed); not taken: `Findings.lean`, an index whose two bridge lemmas restate results already rebuilt | §2.1, §15 |
| `data_object/Projection/` | the projection sub-study | retrieved: `StepCost.lean` (cost), `SeedLayers.lean` (layers and most of the one-parameter file), the surprisal ledger in `FitCapacity.lean`; and in Phase 61 `Fibre.lean`, `Cheapest.lean`, `Independence.lean` and the rest of `OneParameter.lean` (the SL(2,ℝ) trichotomy, the period and flow fibres) into `SeedRoles.lean` | §16 |
| `data_object/` (top level) | the encoding specification, the element and molecule notes, the test ledger and calibration log of the training iterations, the training benchmarks, a MOG experiment note, a 256-dimensional Barnes–Wall note, and the scripts and JSON results behind them | summarised: the benchmarks' negative figures are recorded in §11.7; the specification and ledgers are the provenance of §11; **not taken**: the Barnes–Wall note, whose central claim — that a SHA-256 fingerprint is a physical coordinate — is the reading of a hash as meaning that directive D3 forbids | §11 |
| `data_object/mog_cube_1/` | the MOG cube: encoding and a verified micro-language, 43 Lean files | retrieved: the geometric half (`Cube/*`, `Golay/CubeMirror.lean`, `GolayWeightEnum.lean`, `Steiner.lean`); **left**: the language half — the integer cube and measured words, sentences, paragraphs, discourse and dialogue, cube thought, relative clauses and quantifiers, causation, continuous quantities, learning, scaling, Zipf and the capstone — about thirty files, the largest body of verified material not rebuilt here | §12, §25.5 item 15 |
| `GMHGL/` | `ubp_unified_v5.py`, `spatial_arithmetic.py`, `geometry.py`, `ldp_complete_mapping.md`, `ldp_nrci.py`, `refined_nrci.py`, `spatial_totient_kinetics.py`, the `tgic_*` scripts, the EM analog engine, the EML ALU, the genesis boot, `value_geometry.py` | retrieved where a claim survives separation from its script: `LDP.lean`, `Totient.lean`, `SpatialArithmetic.lean`, `Triad.lean`, `Shortcut/Substrate.lean`; the simulation harnesses and tabulations deliberately not, with the reasons recorded | [`RETRIEVED_LEAN_STUDY.md`](RETRIEVED_LEAN_STUDY.md) §4 |
| `arc_agi_15/` (and 16, 17) | the ARC-era loop and grid heuristics | the architectural claim retrieved as `ReasoningLoop.lean`, the grid metrics as `GridTension.lean`, the conditional lobe as `ConditionalInduction.lean`; the ARC-specific heuristics deliberately not | [`SEARCH_LOOP_STUDY.md`](SEARCH_LOOP_STUDY.md), [`RETRIEVED_LEAN_STUDY.md`](RETRIEVED_LEAN_STUDY.md) §4 |
| `long_term_memory/` | a knowledge note, training data and two large knowledge bases in JSON | **left**: no study reads it; as unverified text it could at most seed a register through the admission door of §18.2, never be quoted as fact | — |

### C.2 The other supplied documents, `source_material/`

| document | status | where |
|---|---|---|
| `glm_unification_blueprint.md` | audited sentence by sentence | [`GLM_UNIFICATION_BLUEPRINT_AUDIT.md`](GLM_UNIFICATION_BLUEPRINT_AUDIT.md) |
| `glm_study_findings_catalog.md` | audited as a live claim ledger | [`GLM_STUDY_CATALOG_AUDIT.md`](GLM_STUDY_CATALOG_AUDIT.md) |
| `cardinal_geometry_synthesis.md`, `DYNAMIC_CARRIER_STUDY.md`, `geometric_substrate_study.py` | built into the value layer and the dynamic carriers | §4–§5, [`INFINITE_VALUES_STUDY.md`](INFINITE_VALUES_STUDY.md) |
| `GLM_Iteration_Study (1).pdf`, `GLM_Generators_Containers (2).pdf` | the two companion preprints — the float-drift demonstration and the code-to-lattice survey; the three containers of a constant — audited claim by claim | §2.2, §3.3, §5.4, [`GLM_COMPANION_STUDIES_AUDIT.md`](GLM_COMPANION_STUDIES_AUDIT.md) |
| `Golay codes and Hadamard matrices.txt` | the constructions the ladder is generated from | [`CONSTRUCTION_LADDER_STUDY.md`](CONSTRUCTION_LADDER_STUDY.md) |
| `glm_zero_storage_substrate_v3.txt` | generated rather than stored tables | [`ZERO_STORAGE_STUDY.md`](ZERO_STORAGE_STUDY.md), [`ZERO_STORAGE_V5_STUDY.md`](ZERO_STORAGE_V5_STUDY.md) |
| `pcgs_glm_integration.py`, `pcgs_wider_landscape.py`, `pcgs_wider_landscape_v4.txt` | six systems admitted | [`PCGS_STUDY.md`](PCGS_STUDY.md) |
| `glm_vision_experiments_v14.py` | the consolidated "self-inspecting agent" of fourteen vision experiments (filter, understand, cross-domain) | absorbed 17 December 2026: self-inspection as `tool inspect` and the grid half as `tool vision grid` | [`VISION_INSPECTION_STUDY.md`](VISION_INSPECTION_STUDY.md) §4, §8, §20.66 |
| `glm_reverse_call_planner_v2.py`, `REVERSE_CALL_PLANNER_README.md` | sandboxed, measured, not promoted | [`REVERSE_CALL_PLANNER_STUDY.md`](REVERSE_CALL_PLANNER_STUDY.md) |
| `HISTORY_RECORDED_NOW_*.md`, `history_recorded_now.py` | the claim decided: the identity holds, the reading does not | [`NOW_RECEIPT_STUDY.md`](NOW_RECEIPT_STUDY.md) |
| `conversation_experiment/` | eight scripts run unmodified; two claims refuted; four pieces taken | [`CONVERSATION_STUDY.md`](CONVERSATION_STUDY.md), [`SUPPLIED_PORTS_STUDY.md`](SUPPLIED_PORTS_STUDY.md) |
| `GLM_IMPROVEMENT_ROADMAP.md` | P1 and P2 taken (typed plans, held-out evaluation); P3–P7 stand as candidates | [`SEMANTIC_PLAN_STUDY.md`](SEMANTIC_PLAN_STUDY.md), §25.5 |
| `formula_wheel/` | the engineering-language session record | [`ENGINEERING_LANGUAGE_STUDY.md`](ENGINEERING_LANGUAGE_STUDY.md) |
| `ToDo_01.txt` | the owner's working list; its items are carried in the phase record | [`MASTER_PLAN.md`](../MASTER_PLAN.md) |
| `GLM_Pipeline_Kit/` | the owner's 9-iteration pipeline study, packaged: the kit's Python modules and Lean files, the 40 study scripts, 22 data files, its README, audit and work log, and the study document that started it | retrieved: the seven Lean files whole under `PipelineKit/`, the solver as `tool induce` with its two open families closed; the neural learners left (they need `numpy` and `torch`) | [`PIPELINE_KIT_STUDY.md`](PIPELINE_KIT_STUDY.md), §20.49 |
| `substrate_study/` | the owner's *Designed Dimensions × GLM* study (record, theorem index, reference implementation): its optimality answer, the negative-space floor, the one-sixth cap, the sender tag and the soft certificate re-proved on the GLM's code; its other results cited | [`DESIGNED_SUBSTRATE_STUDY.md`](DESIGNED_SUBSTRATE_STUDY.md), §20.14 |

### C.3 What is still worth bringing in

Phase 61 retrieved the small bodies of verified material the Phase 60 ledger
named: the first-principles and projection files and the archive's
`GolayMOG.lean` are now under this repository's build (§14.1). Read against
the whole of C.1 and C.2, what remains that would add to the system rather
than duplicate it is:

1. **The MOG cube's language half** — about thirty files, a verified
   micro-language whose dialogue never contradicts itself and whose law table
   is *learned* rather than written. It is the nearest thing in the archive to
   the typed discourse state that §25.5 item 14 asks for, and it is already
   proved; it is the one large body of archive Lean still outside this build.
2. **The rest of `ObserverY.lean`** — the tax classes of the Leech minimal
   vectors and the calibrated regime separation. Small, and it would complete
   §13.4.
3. **The vision experiments' self-inspection loop** — not yet run against the
   package; small enough for one round, and it would say whether the loop's
   filter–understand–check trinity adds anything the controller of §21 does not
   already do.
4. **The improvement roadmap's P3–P7** — typed compositional derivation,
   typed multi-turn state, external-truth validation, a program-text register,
   and provenance-first sparse chemistry — which line up with §25.5 items 9–14.

Everything else in the archive is either retrieved, summarised with its
figures attributed, or deliberately not taken with the reason in the row that
names it. The modules that earlier rounds retrieved from the archive but left
unreached — `salvage`, `salvage_second`, `deep_dive` among them — are since
Phase 66 reachable as tools (§19.1).

---

## Appendix D: Key Constants

| Symbol | Definition | Value | Source |
|---|---|---|---|
| Y | 1/(π + 2/π) | 0.264675430405 | Substrate definition |
| MONAD | π · φ · e | 13.817580227176 | Seed product |
| WOBBLE | MONAD − ⌊MONAD⌋ | 0.817580227176 | Fractional part |
| L | WOBBLE / 13 | 0.062890786706 | Derived |
| Q | Y + 1/8 | 0.389675430405 | Coherence quantum |
| σ | 29/24 | 1.208333333333 | Scaling factor |
| κ | Empirical fit | 190 kJ/mol | Chemistry anchor |
| τ | h·N_A/κ | 2.100165 fs | Tick duration |
| ℓ_cell | 27·c·τ | 16.9996 μm | Cell length |
| TAX(octad) | 8Y + 1 | 3.117403 | Minimum codeword tax |

The package carries Y as an exact 15-digit rational, never a float; the
decimals above are renderings of it.

---

## Appendix E: Glossary

- **Carrier:** A 24-tuple of exact rationals (q₀, ..., q₂₃) ∈ ℚ²⁴ — the fundamental data unit
- **MOG:** Miracle Octad Generator — the 6×4 grid encoding the Golay code's structure
- **NRCI:** Non-Random Coherence Index — measures structural coherence against random expectation
- **TAX:** Symmetry tax — the cost of a state, defined as HW·Y + ‖v‖²/8
- **TGIC:** The 3-6-9 structure — a scoring framework for integer stability in 24D
- **TCT:** Three Column Thinking — the verification protocol (Language / Mathematics / Script)
- **UBP:** Universal Binary Principle — the foundational framework
- **GLM:** Geometric Language Machine — the cognitive architecture built on UBP
- **Delta-Sigma:** The deterministic error-feedback loop used to represent continuous values
- **Golay code:** The [24, 12, 8] extended binary error-correcting code
- **Leech lattice:** Λ₂₄ — the unique even unimodular rootless lattice in 24 dimensions
- **Griess algebra:** The 196,884-dimensional non-associative algebra supporting the Monster group
- **Construction A/B/C:** The three-tiered congruence ladder from Golay code to Leech lattice
- **Hull certificate:** An exact separating linear functional proving a target is unreachable
- **Wobble signature:** The entropy/autocorrelation profile of a Delta-Sigma stream
- **Escalation:** The process of moving to a higher layer when the current one is insufficient
- **Refinement:** L' refines L if L' distinguishes at least as much as L
- **Deep hole:** A point at maximum distance from the nearest lattice point
- **Register:** A declared table of carriers of one kind (physics, chemistry, molecules, mathematics, lexicon, spatial, harmonics, economics)
- **Query kind:** One of the declared shapes a question can take; `report` dispatches the report subjects
- **Licensing:** Admitting a candidate reading only when the query it produces solves; used by the conversation layer and the planner
- **Named refusal:** A refusal that states which of a declared set of reasons applies
- **Faculty:** One of derivation, addressing and refusal — the three things a round can move
- **Tier 0:** The question, verdict and deciding figure every current-state document opens with; checked against the document's own body
- **Inline figure:** A number written between figure markers, emitted by the code that measures it
- **Sign-off ledger:** The record of which tests and instruments are signed against a digest of everything they depend on
- **Sandbox:** Where a component not yet relied on lives, with a computed promotion checklist
