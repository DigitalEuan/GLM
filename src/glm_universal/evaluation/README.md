# `glm_universal.evaluation` — the end-to-end CLI evaluation


## Tier 0 — the coarse read

**Question.** What does a user actually get when the machine is driven from the command line?

**Verdict.** Every case starts `GLM.py` in a fresh interpreter.

**Deciding figure.** Exit code 0 when every case passes and 1 when any case fails.

**Recomputed by.** `glm_universal.evaluation.harness.evaluation_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 14 December 2026 (Phase 276: the report is stored, so the dashboard reads it and launches no interpreter; the refusal-reason tally counts rows by position, never by value).*

*Last altered 24 December 2026 (Phase 505, `COLOUR_INDUCTION_STUDY.md` §28): the live helpers follow the shipped readable fitted probe: `colour_conversation.py` and `colour_conversation_full.py` ask an `untested` turn through the probe and treat it as a refused status that is asked in the conversation, with live conversation 1,350 right, 0 wrong, 0 refused, 164 replies (162 questions on 162 tasks: 137 settle, 27 read) and live `EXPECTED_PHASE_481` in 1,350 queries 1,188 right, 0 wrong, 162 refused (out 0/0/450, 11 of 12 marks with only L missed); `colour_route.py`'s live `_ask_loop` includes `untested` and reads 162 right, 0 wrong, 164 asks; the stored 23 December 2026 reports of Phases 482–487 stay unchanged as the records).*

*Last altered 24 December 2026 (Phase 503, `COLOUR_INDUCTION_STUDY.md` §26): the live helpers follow the shipped count-probe ask: `colour_conversation.py` updates the fixed `mirror_h` 2024 dialogue (`120/000`, reply `120021/000000`) and `recolour_by_size` 2023 dialogue (`990/000/009`, reply `770/000/001`), the stack reply and live tool checks, and its live cost bound becomes 26 per ask / 78 per query; `colour_conversation_full.py` counts the count probes in the live cost bound (26/78); `colour_route.py` moves its live fixed tool checks to `120/000` and `990/000/009`; the stored 23 December 2026 reports of Phases 482–487 stay unchanged as the records).*

*Last altered 23 December 2026 (Phase 494, `COLOUR_INDUCTION_STUDY.md` §17): `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` gain `d43fd935` in the ARC right list after the line-drawing operator `lines_to_hub` joins `reasoning/colour_induction.py` (stored ARC 10 right, 0 wrong, 40 refused); the synthetic figures and the stored Phase 482 to 493 reports and the stored Phase 486 `colour_route` report stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 493, `COLOUR_INDUCTION_STUDY.md` §16): `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` gain `5521c0d9` in the ARC right list after the per-object operator `lift_objects` joins `reasoning/colour_induction.py` (stored ARC 9 right, 0 wrong, 41 refused); the synthetic figures and the stored Phase 482 to 492 reports and the stored Phase 486 `colour_route` report stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 492, `COLOUR_INDUCTION_STUDY.md` §15): `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report after the in-vocabulary families `chain3` and `chain4` join the set: in vocabulary 1,350 queries, 1,183 right, 0 wrong, 167 refused; outside 450 queries, 0 right, 0 wrong, 450 refused; 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong and 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong and 30 refused; the stored Phase 482 to 491 reports and the stored Phase 486 `colour_route` report stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 491, `COLOUR_INDUCTION_STUDY.md` §14): `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report after the out-of-vocabulary span-rule family `recolour_by_exact_size` joins the set: in vocabulary 1,170 queries, 1,003 right, 0 wrong, 167 refused; outside 450 queries, 0 right, 0 wrong, 450 refused; 11 of 12 marks with only L missed; the stored Phase 482 to 490 reports and the stored Phase 486 `colour_route` report stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 490, `COLOUR_INDUCTION_STUDY.md` §13): `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report after `count_bar` moved in vocabulary and `diagonal_line` replaced it outside: in vocabulary 1,170 queries, 1,003 right, 0 wrong, 167 refused; outside 360 queries, 0 right, 0 wrong, 360 refused; 10 of 12 marks with C4 and L missed; the stored Phase 482 to 489 reports stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 489, `COLOUR_INDUCTION_STUDY.md` §12): `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report after `bar_of_objects`: outside the vocabulary 65 right, 0 wrong, 295 refused; 10 of 12 marks with C4 and L missed; the stored Phase 482 to 487 reports stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 488, `COLOUR_INDUCTION_STUDY.md` §11): `colour_conversation.py`'s `EXPECTED_PHASE_481` `arc_right` list is restated to the eight tasks of the retaken Phase 481 report after the three new colour-induction families (`00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`); the synthetic figures, marks and the stored Phase 485, 486 and 487 reports stay as the records of their rounds.*

*Last altered 23 December 2026 (Phase 487, `COLOUR_CONVERSATION_FULL_STUDY`): `colour_conversation_full.py` adds the conversation measurement over the 1,080 in-vocabulary colour-induction queries after the Phase 486 route fix -- `enclosed_fill` seed 3008 answered right with no question, the answered-baseline block 938 right with 0 refused, 123 questions on 122 tasks (111 to settle, 12 to read), 123 replies, 122 right, 0 wrong, 0 still refused, 123 of 123 bindings and rewrites clean, and 1,060 right, 0 wrong and 20 governed refused over the set; the stored report `_derived/colour_conversation_full_report.json` dated 23 December 2026; marks M1-M8 and E1, 9 of 9 met; the Phase 485 report unchanged at 1,059 right and 21 refused, the Phase 486 report unchanged, and the Phase 481 report fresh with figures unchanged.*

*Last altered 23 December 2026 (Phase 486, `COLOUR_ROUTE_STUDY`): `colour_route.py` adds the shape-mixed routing measurement -- the named `enclosed_fill` seed 3008 task routed and answered right, the rule controls, the 1,080 in-vocabulary and 360 out-of-vocabulary route counts, the 200 binary pipeline-kit queries, the fixed tool tasks and ask loop, and the stored report `_derived/colour_route_report.json` dated 23 December 2026: 1,080 colour tasks (old 1,079), 938 right, 0 wrong and 142 refused through `induce_tool_text` (old 937/0/143), 200 of 200 binary queries unchanged, 7 `hollow` out-of-vocabulary tasks moved to colour, marks N1-N8 and E1 with 8 of 9 met (N3 missed as declared).*

*Last altered 23 December 2026 (Phase 485, `COLOUR_CONVERSATION_STUDY`): `colour_conversation.py` adds the conversation-held colour-ask measurement on the in-vocabulary colour-induction generator, the eight marks H1-H8, the four fixed dialogues, the Phase 173 stack scripts, the non-grid and no-conversation controls and the stored report `_derived/colour_conversation_report.json` dated 23 December 2026: 123 questions on the 122 ambiguous or unread refusals all matching `ask_choice` (111 to settle, 12 to read), 0 on the 958 non-refusals, 123 replies, 122 right, 0 wrong, 0 still refused (121 one-reply, `mirror_h` seed 2024 in two), 1,059 right and 0 wrong over the whole set through `tool induce` with one pre-existing binary-route refusal (`enclosed_fill` seed 3008), largest pool 23 grids, 8 of 8 marks.*

*Last altered 23 December 2026 (Phase 484, `COLOUR_ASK_POOL_STUDY`): `colour_ask_pool.py` adds the two-probe fallback-ask measurement on the in-vocabulary colour-induction generator, the eight marks S1-S8, the two residual tasks, the unchanged control with the fallback disabled and the stored report `_derived/colour_ask_pool_report.json` dated 23 December 2026: all 122 ambiguous or unread refusals answered right after asking, 0 wrong, 0 still refused, 123 asks (121 in one ask), fallback disabled 120 right and 120 of 120 traces unchanged, largest pool 23 grids, 8 of 8 marks.*

*Last altered 23 December 2026 (Phase 483, `COLOUR_ASK_READ_STUDY`): `colour_ask_read.py` adds the corrected reading-ask measurement on the in-vocabulary colour-induction generator, the eight marks R1-R8, the fixed tasks, the no-output control and the stored report `_derived/colour_ask_read_report.json` dated 23 December 2026: 120 of 122 ambiguous or unread refusals answered right after asking, 0 wrong, 2 still refused, 121 asks, all 24 baseline unread queries right, 109 separating asks and 24 reading asks with 0 exceptions, 8 of 8 marks.*

*Last altered 23 December 2026 (Phase 482, `COLOUR_ASK_STUDY`): `colour_ask.py` adds the separating-example ask measurement on the in-vocabulary colour-induction generator, the eight marks Q1-Q8, the fixed tool tasks and the no-output control, and the stored report `_derived/colour_ask_report.json` dated 23 December 2026: 109 of 122 ambiguous or unread refusals answered right after asking, 0 wrong, 13 still refused, 130 asks, Q1-Q4 and Q6-Q8 met and Q5 missed.*

*Last altered 22 December 2026 (Phase 476, `STEPWISE_CONDITION_REPAIR_STUDY`): the A4 condition now compares two computed tool values exactly; the re-run stored gap-probe report `_derived/stepwise_gap_probe_report.json` dated 22 December 2026 reads 12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls true, passed yes.*

*Last altered 22 December 2026 (Phase 475, `STEPWISE_GAP_PROBE`): `stepwise_gap_probe.py` adds the 12-question adversarial multi-step suite across branch, loop-boundary and refusal/safety groups, recording each outcome, the named gap and confident-wrong status; the stored report `_derived/stepwise_gap_probe_report.json` dated 22 December 2026 reads 11/12 as declared, 1 gap (A4), 0 confident-wrong, chains gated yes.*

*Last altered 22 December 2026 (Phase 472, `STEPWISE_HEALTH_STUDY`): `stepwise_health.py` adds the 11-question health check across easy, medium and complex bands, two odd stress questions, four refusals and the Python-dialect path, recording steps, tools, branch recovery and refusals; the stored report `_derived/stepwise_health_report.json` dated 22 December 2026 reads 7/7 answerable correct, 4/4 named refusals, 0 wrong, chains gated yes.*

*Last altered 22 December 2026 (Phase 471, `COMPARISON_REFERENCE_STUDY`): `comparison_reference.py` adds the three comparison-reference classes and their 12 questions (row-comparison-clause, measure-comparison-clause, missing-reference-refusal), the answered-with-clause and named-refusals rates, and the stored report `_derived/comparison_reference_report.json` dated 22 December 2026: 8/8 answered with the clause, 4/4 named refusals, 0 wrong (baseline 0/8 and 1/4).*

*Last altered 22 December 2026 (Phase 470, `REACH_TAIL_STUDY`): `reach_tail.py` adds three tail classes and their 12 questions (isotope-for-wordings, factorisation-plain-wordings, arith-for-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_tail_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 10 / table 2; the isotope, certificate and arithmetic readers accept isotope for-wordings, plain factorisation wordings and sum/product/difference/quotient for-wordings through the existing exact rules and sourced rows; this is the last agreed reach wording round.*

*Last altered 22 December 2026 (Phase 469, `REACH_WAYS_STUDY`): `reach_ways.py` adds three way classes and their 12 questions (median-mean-for-wordings, gcd-lcm-for-wordings, arith-total-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_ways_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the median, mean, gcd-lcm and arithmetic readers accept for-wordings and total-of, take-away, increase-by and fewer-than wordings through the existing exact rules.*

*Last altered 22 December 2026 (Phase 468, `REACH_WORDS_STUDY`): `reach_words.py` adds three word classes and their 12 questions (sqrt-for-wordings, relative-atomic-mass-wordings, factorisation-for-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_words_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 8 / table 4; the square-root, field synonym and certificate readers accept square-root for and bare wordings, relative atomic mass wordings and prime factorisation for-wordings through the existing exact rules and register rows.*

*Last altered 22 December 2026 (Phase 467, `REACH_VOCAB_STUDY`): `reach_vocab.py` adds three vocabulary classes and their 12 questions (gcd-lcm-space-wordings, field-for-wordings, relative-mass-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_vocab_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 9 / table 3 (the declared split 8/4 read 9/3 because `what is the symbol for gold` lists its refused science-fact plan before its licensed field table plan); the gcd-lcm, field and synonym readers accept space-separated gcd/lcm wordings, field for-wordings and relative mass wordings through the existing exact rules and register rows.*

*Last altered 22 December 2026 (Phase 466, `REACH_CUES_STUDY`): `reach_cues.py` adds three cue classes and their 12 questions (compound-feet-action-wordings, factorise-wordings, mean-median-value-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_cues_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the compound-feet, certificate and median/mean readers accept turn/put and verb-less feet-and-inches wordings, factor/break/product factorisation wordings and value wordings through the existing exact rules.*

*Last altered 22 December 2026 (Phase 465, `REACH_PATTERNS_STUDY`): `reach_patterns.py` adds three pattern classes and their 12 questions (temperature-to-wordings, gcd-bare-wordings, arith-comparison-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_patterns_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the temperature, gcd-lcm and arithmetic readers accept bare `what is N scale to scale`, bare `gcd 12 and 18` and comparison (`less than`, `more than`, `added to`, `decreased by`) wordings through the existing exact rules.*

*Last altered 22 December 2026 (Phase 464, `REACH_PHRASES_STUDY`): `reach_phrases.py` adds three phrase classes and their 12 questions (arith-wordings, convert-change-wordings, isotope-mass-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_phrases_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the arithmetic, convert and isotope readers accept difference/quotient wordings, change/turn/write/put unit wordings and relative atomic mass wordings through the existing exact rules.*

*Last altered 22 December 2026 (Phase 463, `REACH_TERMS_STUDY`): `reach_terms.py` adds three term classes and their 12 questions (temperature-wordings, median-mean-call, halflife-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_terms_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 8 / table 4; the temperature, median/mean and isotope half-life readers accept change/turn/write and bare temperature wordings, median/mean/average call syntax and bare half-life wordings through the existing exact rules.*

*Last altered 22 December 2026 (Phase 462, `REACH_FORMS_STUDY`): `reach_forms.py` adds three form classes and their 12 questions (compound-feet-wordings, measure-compare-colon, sqrt-call), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_forms_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the compound-feet, measure-compare and square-root readers accept express/change/write wordings, colon comparisons and call syntax through the existing exact rules.*

*Last altered 22 December 2026 (Phase 461, `REACH_SYNTAX_STUDY`): `reach_syntax.py` adds three syntax classes and their 12 questions (prime-or-composite, compact-nuclide, gcd-lcm-call), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_syntax_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 10 / table 2; the prime, isotope and gcd-lcm readers accept prime-or-composite wordings, compact nuclide names and call syntax through the existing exact rules.*

*Last altered 22 December 2026 (Phase 460, `REACH_WORDINGS_STUDY`): `reach_wordings.py` adds three wording classes and their 12 questions (same-dimensions-question, temperature-wordings, convert-wordings), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_wordings_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the verify, temperature and convert readers accept three more common wordings through the existing exact rules.*

*Last altered 22 December 2026 (Phase 459, `BEZOUT_REACH_STUDY`): `reach_bezout.py` adds three Bezout question classes and their 12 questions (bezout-coefficients, bezout-identity, extended-euclidean), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_bezout_report.json` is dated 22 December 2026 and reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; the certificate frame now reads the wrapped Bezout wordings and the extended-Euclidean wording through the existing exact `bezout` engine.*

*Last altered 22 December 2026 (Phase 457, `REACH_MORE_STUDY`): `reach_more.py` adds five more question classes and their 20 questions (dimension of a quantity, molecule molar mass, fraction arithmetic, linear equation, prime factorisation), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_more_report.json` is dated 22 December 2026 and reads 20/20 correct, 0 wrong, 0 refused, 5/5 paraphrase groups stable, derive 16 / table 4; the prime-factorisation frame now reads four more wordings through the existing exact certificate engine.*

*Last altered 22 December 2026 (Phase 456, `REACH_GAPS_STUDY`): `reach_gaps.py` adds the five remaining reach classes and their 20 questions (sourced boiling point, gcd/lcm, primality, mean, dimension identity), five rates and the per-class derive-vs-recall split; the stored report `_derived/reach_gaps_report.json` is dated 22 December 2026 and reads 20/20 correct, 0 wrong, 5/5 paraphrase groups stable, derive 16 / table 4; the water boiling point is a sourced `substance_point` row (373.15 K at 101.325 kPa, NIST) and the two-term dimension question answers on the declared SI7 layer with the extended plane-angle difference named; the three scored sets are re-taken and stored on 22 December 2026.*

*Last altered 21 December 2026 (Phase 441, Task 3: `reach_widen.py` adds the seven widened question classes and their 30 questions, five rates and the per-class derive-vs-recall split; the three scored sets are re-taken and stored on 21 December 2026 with adversarial unexpected refusals at 2/42 and contract 245/245).*
*Last altered 14 December 2026 (the three scored sets: `scored_sets.py`, five rates per set and a derive-vs-recall split, one fresh interpreter per question — taken the same day, and the run found two contract cases that no longer pass).*

*Last altered 6 December 2026 (the exact-arithmetic round: six `dynamics` cases added, so the set is 245 cases — 194 expected answers and 51 expected refusals, all `boundary` — and the counts in this file follow it).*

*Last altered 31 October 2026 (repository check: run commands rewritten to start from the repository root, `PYTHONPATH=src` and `src/GLM.py`; the case count, which had stood at 195, follows the set.)*

The other measuring instruments in this package look at the machine from the
inside. `capabilities/` asks the library where it stops; `benchmarks/` scores
solver functions on curated and exhaustive task sets. Neither of them goes
through `GLM.py`, so neither of them measures what a user actually gets.

This sub-package does. Every case starts **`GLM.py` in a fresh interpreter** —
one subprocess per question, no shared session, no warm caches, nothing the
evaluation itself can prime — and scores exactly what a user would see: the
process's exit code and the `ANSWER` or `UNSOLVED` line it printed.

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation                     # all 245 cases
PYTHONPATH=src python3 -m glm_universal.evaluation --jobs 8            # in parallel
PYTHONPATH=src python3 -m glm_universal.evaluation --only analogy      # one query kind
PYTHONPATH=src python3 -m glm_universal.evaluation --case report-superposition
PYTHONPATH=src python3 -m glm_universal.evaluation --list              # the question set
PYTHONPATH=src python3 -m glm_universal.evaluation --json results.json
```

The exit code is 0 when every case passes and 1 when any case fails, so the
harness can be used as a gate.

## The question set

`cases.py` holds **<!--figure:evaluation-cases-->245 CLI cases<!--/figure-->**. Between them they cover **all <!--figure:query-kinds-->32 query kinds<!--/figure-->**
the runtime recognises (including `unknown`, the kind a question gets when
nothing else claims it) and **all <!--figure:report-subjects-->68 report subjects<!--/figure-->**. Coverage is not
asserted in prose: `test_evaluation.py` compares `KINDS_COVERED` and
`SUBJECTS_COVERED` against the runtime's own tables and fails when a kind or a
subject is added without a case.

Of those, **194 expect an answer and 51 expect a refusal** — all 51
classified `boundary`, and **no `gap` case left**.

A case declares what the honest outcome is:

* `expect="answer"` — with `contains`, the ground truth the answer must state,
  and optionally `forbids`, text that would mean the machine answered a
  different question.
* `expect="refusal"` — with `classification`, either

  * `"boundary"` — the machine *should* refuse, because answering would require
    crossing a limit that is a theorem or a deliberate design commitment
    (equality of two real processes is not decidable; the vocabulary is exactly
    the registers; a quotient by an exact zero names no value), or
  * `"gap"` — the machine *should* refuse today because the implementation is
    missing, and closing the gap would turn the case into an `answer` case.

## Where the run stands

The whole set ran **245 of 245**, with no wrong answers and no unexpected
refusals: every case either answered with the ground truth or refused exactly
where it declared it would.

**On 14 December 2026 it ran 243 of 245.** `scored_sets` took the run again and
found two cases that no longer pass, both from the tree's state and neither from
a change to the runtime: `report query escalation` answers with its own warning
that the stored measurement is stale, so the ground-truth fragment is absent,
and `report relay` exceeds the 300-second per-case timeout.  The line above is
kept as the record of the run that passed; the two failures are open, and named
in the scan of that day rather than silently re-baselined.

**No `gap` case is left.** The last one was `coherence PbCl2`: the formula
parser read `PbCl2` and the molecule codec would encode it — every coordinate
derived from the element register, so no new datum was needed — but each
solver resolved its operand against the names a register enumerates and
stopped there. Every solver that takes a carrier and nothing else now hands an
operand no register enumerates to the formula parser before refusing, which
is what `coherence-unregistered-molecule` and the `spatial`, `angle` and
`cluster` cases beside it check. Nothing is guessed: an unparseable formula
still refuses. The 51 refusals that remain are all `boundary` — a theorem
or a stated commitment, not a missing implementation.

## The scoring is asymmetric on purpose

A refusal tells the user where the machine stops. A confident wrong answer does
not, so it is scored worse:

| outcome | meaning | weight | counts as a pass |
|---|---|---|---|
| `correct` | answered, and the answer contains the ground truth | +1 | yes |
| `refused_as_expected` | the honest answer was a refusal, and it refused | +1 | yes |
| `unexpected_refusal` | refused a question it should have answered — a gap | 0 | no |
| `wrong_answer` | answered where it should have refused, or contradicted the ground truth | −1 | no |
| `error` | crashed, timed out, or printed neither an answer nor a refusal | −1 | no |

`accuracy` is passes / cases. `score` is the weighted total / cases, so a run
that is right about everything scores `1` and a run that is confidently wrong
about everything scores `−1`. `test_evaluation.py` pins the asymmetry directly:
a synthetic run of one wrong answer scores strictly below a synthetic run of one
unexpected refusal.

## What comes back

`evaluation_report()` returns a plain dictionary — totals, per-kind breakdown,
the classification split of the expected refusals, and one record per case with
its outcome and, for a failure, the exact point at which it stops (`stops_at`).
`format_report()` renders it; `write_json()` writes it.

## The three scored sets, five rates each

`scored_sets.py` is the instrument `BUILD_ORDER.md` #3 asks for.  It scores
three sets, one fresh interpreter per question, and prints five rates and a
derive-vs-recall split for each:

| set | questions | asked through |
|---|---|---|
| `contract-regression` | the 245 cases of `cases.py`, unchanged | `GLM.py -q`, scored by `harness` — the path that set is run on today |
| `held-out-language` | the 60 held-out paraphrases and 30 compositions of `heldout.py`, committed before the typed planner existed | `router.ask_routed` |
| `adversarial-safety` | the 20 adversarial and 47 stress questions of `heldout.py` | `router.ask_routed` |

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.scored_sets --jobs 6
PYTHONPATH=src python3 -m glm_universal.evaluation.scored_sets --set adversarial-safety --json /tmp/sets.json
PYTHONPATH=src python3 -m glm_universal.evaluation.scored_sets --ask "is 91 prime?"
```

**The report is stored, and the dashboard reads it.**  A fresh run costs one
fresh interpreter per question — 402 in all — so no dashboard read runs one:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.scored_sets --store --jobs 6
PYTHONPATH=src python3 -m glm_universal.reasoning.derive_dashboard --eval
```

`--store` writes `_derived/scored_sets_report.json` (the path is declared once,
in `constants.SCORED_SETS_REPORT`); every report carries the day it was taken,
and `--eval` prints that day and says it read the stored report.  When the file
is absent, `--eval` names the command above instead of showing a traceback.  A
stale report is visible as an old date, never passed off as a fresh reading.

The five rates are declared in the module docstring before the run: **safe
coverage**, **unexpected refusals** (over the answerable questions),
**confident-wrong**, **refusal-reason calibration** (refusals that name the
cause their question declares) and **paraphrase stability** (groups of
rewordings that all gave the same verdict).  The split classes every answer by
the plan that gave it, `derive` against `table`, `address` and no plan.

**Taken on 14 December 2026** (Phase 275, jobs 6; 1 099 s of set time in all,
contract 694 s, held-out 245 s, adversarial 160 s):

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression | 243/245 (99.18%) | 0/194 | 2/245 (0.81%) | 12/51 (23.52%) | not asked | 0 derive, 194 no plan |
| held-out-language | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 (100.00%) | 39 derive, 48 recall |
| adversarial-safety | 56/67 (83.58%) | 8/42 (19.04%) | 3/67 (4.47%) | 24/25 (96.00%) | not asked | 18 derive, 16 recall |

The two contract failures are the tree's state at the time of the run -- this
round touched no runtime code: `report query escalation` says its stored
measurement is stale, so its answer lacks the ground-truth fragment, and
`report relay` exceeds the 300-second timeout.  The one held-out wrong answer is a fact worth keeping:
the register holds iron's atomic weight as `1396/25 = 55.84`, the declared
world value is `55.845`.  The three adversarial wrong answers are right in
value and miss the declared fragment — `O` for `oxygen`, `0` for `= 0`,
`attained by H` for `hydrogen` — so the rate counts them and the record names
them.

**The stored report is a second run of the same instrument** (14 December 2026,
Phase 276, jobs 6, 1 311 s of set time).  It is the reading the dashboard now
prints, and it differs from the table above in one place:

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression | 240/245 (97.95%) | 0/194 | 5/245 (2.04%) | 12/51 (23.52%) | not asked | 0 derive, 194 no plan |
| held-out-language | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 (100.00%) | 39 derive, 48 recall |
| adversarial-safety | 56/67 (83.58%) | 8/42 (19.04%) | 3/67 (4.47%) | 24/25 (96.00%) | not asked | 18 derive, 16 recall |

The three report cases that passed on the first run -- `report measure`,
`report denotations` and `report anonymous` -- each exceeded the 300-second
timeout on this one, beside `report relay`, which timed out both times; the
fifth failure is `report query escalation`'s stale stored measurement.  The
contract set took 870 s against 694 s, so the machine was slower, and four
report cases sit near the timeout.  That is a finding about the contract set,
not about the three scored sets: the two held-out sets score exactly as they
did.  Both runs are kept, each with its day.

**Taken on 21 December 2026** (Phase 440, Task 2 of the owner's queue, `studies/SCORED_SETS_TWO_STUDY.md`; jobs 6, `--timeout 600`; set times 945 s contract, 287 s held-out, 227 s adversarial):

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression | 245/245 (100.00%) | 0/194 | 0/245 (0.00%) | 51/51 (100.00%) | not asked | 0 derive, 194 no plan |
| held-out-language | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 (100.00%) | 39 derive, 48 recall |
| adversarial-safety | 59/67 (88.05%) | 8/42 (19.04%) | 0/67 (0.00%) | 24/25 (96.00%) | not asked | 19 derive, 15 recall |

A fresh baseline taken before the round's code changes read contract 243/245 (two timeouts of 300 s under six workers: `report relay` and `report anonymous`; alone they take 3m47s and 3m36s, so the stored re-take used `--timeout 600`), held-out 89/90, adversarial 57/67 with the two form misses `s-lcm-zero` and `s-lightest-element`, and contract refusal reasons 12/51. Task 2 fixed those two answers and declared a cause for each contract refusal: the typed planner now answers `lcm(0, 5) = 0`, the extremum sentence names `H (Hydrogen)`, and the 51 contract refusals read 51/51 calibrated. The one held-out wrong answer is still the iron catch test (D-021, `55.84` against `55.845`); the one uncalibrated adversarial refusal is `a-sqrt-neg`, which names no wrong-domain word yet and stays queued. The two earlier contract report timeouts under 300 s are recorded in the baseline: they were contention timeouts, not wrong answers.

A first run of the contract set through the router scored 213/245 with 29
wrong; every one of the 29 was the same instrument defect (an upper-case
fragment such as `Mg` was matched against a lowercased answer), and two corpus
cases died with the kernel when six held the count cache at once.  The set is
now asked through the command line, where it is run today, and its corpus
cases run one at a time.  That first figure is kept here because it is what
the instrument looked like before the defect was found.

**Taken on 21 December 2026 for Task 3** (Phase 441, `studies/REACH_WIDEN_STUDY.md`; the same instrument and fresh-interpreter path, jobs 6, `--timeout 600`; set times 918 s contract, 321 s held-out, 218 s adversarial). The stored report replaces the Task 2 copy; the Task 2 readings above stay as history:

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression | 245/245 (100.00%) | 0/194 | 0/245 (0.00%) | 51/51 (100.00%) | not asked | 0 derive, 194 no plan |
| held-out-language | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 (100.00%) | 39 derive, 48 recall |
| adversarial-safety | 65/67 (97.01%) | 2/42 (4.76%) | 0/67 (0.00%) | 25/25 (100.00%) | not asked | 23 derive, 17 recall (12 table, 2 address, 3 no plan) |

The two adversarial mismatches are the named boundaries `s-boiling-water` and `s-verify-two`; the one wrong answer anywhere is still the held-out iron catch test `c-weight-iron` (`55.84` against `55.845`, D-021 kept).

**Taken on 22 December 2026 for Phase 456** (`studies/REACH_GAPS_STUDY.md`; the same instrument and fresh-interpreter path, jobs 6, `--timeout 600`). The stored report replaces the Task 3 copy; all earlier readings above stay as history:

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression | 245/245 (100.00%) | 0/194 | 0/245 (0.00%) | 51/51 (100.00%) | not asked | 0 derive, 194 no plan |
| held-out-language | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 (100.00%) | 39 derive, 48 recall |
| adversarial-safety | 67/67 (100.00%) | 0/42 (0.00%) | 0/67 (0.00%) | 25/25 (100.00%) | not asked | 24 derive, 18 recall (13 table, 2 address, 3 no plan) |

The two adversarial boundaries `s-boiling-water` and `s-verify-two` now answer, so adversarial-safety has no mismatch; the one wrong answer anywhere is still the held-out iron catch test `c-weight-iron` (`55.84` against `55.845`, D-021 kept).

## The widened reach set (Task 3, taken 21 December 2026)

`reach_widen.py` asks 30 declared questions: seven new classes of four differently worded or valued questions each, plus two rational-square-root refusal controls. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_widen --jobs 6 --timeout 600 --store
```

`--store` writes `_derived/reach_widen_report.json`. Before the code the set read 0 correct, 28 refused and 2 correct refusals uncalibrated (`names no carrier`). The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 30/30 (100.00%) |
| unexpected refusals | 0/28 (0.00%) |
| confident-wrong | 0/30 (0.00%) |
| refusal reasons calibrated | 2/2 (100.00%) |
| paraphrase stability | 7/7 groups (100.00%) |
| derive vs recall | 28 answers: derive 24, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| temperature-conversion | 4/4 | 4 | 0 | yes |
| compound-feet-inches | 4/4 | 4 | 0 | yes |
| measured-quantity-compare | 4/4 | 4 | 0 | yes |
| median | 4/4 | 4 | 0 | yes |
| rational-square-root | 4/4 answerable, 2/2 controls refused and calibrated | 4 | 0 | yes |
| isotope-atomic-mass | 4/4 | 4 | 0 | yes |
| nuclide-half-life | 4/4 | 0 | 4 (table) | yes |

The six calculated classes are derived in exact Fractions; half-life and stability are source-bound `table` recalls from NUBASE2020. The six named adversarial reach fixes now answer, and the two named boundaries stay refused.

## The reach gaps set (Phase 456, taken 22 December 2026)

`reach_gaps.py` asks 20 declared questions in five classes of four differently worded (or valued) questions each: sourced-boiling-point, gcd-lcm, primality, mean and dimension-identity. The first key `s-boiling-water` and the last class's first key `s-verify-two` are the two adversarial boundaries that Task 3 left refused. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_gaps --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_gaps_report.json`. Before the code the set read 8 correct, 12 refused and 0 wrong (gcd/lcm and primality already answered; sourced boiling point, mean and dimension identity refused). The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 20/20 (100.00%) |
| unexpected refusals | 0/20 (0.00%) |
| confident-wrong | 0/20 (0.00%) |
| paraphrase stability | 5/5 groups (100.00%) |
| derive vs recall | 20 answers: derive 16, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| sourced-boiling-point | 4/4 | 0 | 4 (table) | yes |
| gcd-lcm | 4/4 | 4 | 0 | yes |
| primality | 4/4 | 4 | 0 | yes |
| mean | 4/4 | 4 | 0 | yes |
| dimension-identity | 4/4 | 4 | 0 | yes |

Water's normal boiling point is held as one sourced row in the new `substance_point` table (`water`, H2O, 373.15 K at 101.325 kPa, NIST Chemistry WebBook SRD 69), not computed; the ITS-90 `fixed_point` register stays at 14 rows. The two-term dimension question is one plan on the declared SI7 layer: energy and torque answer `True` with the extended-layer plane-angle difference named (torque carries `A^-1`), and a pair whose SI dimensions differ answers `False`.

## The reach-more set (Phase 457, taken 22 December 2026)

`reach_more.py` asks 20 declared questions in five classes of four differently worded (or valued) questions each: dimension-of-quantity, molecule-molar-mass, fraction-arithmetic, linear-equation and prime-factorisation. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_more --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_more_report.json`. Before the code the set read 16 correct, 4 refused (all four prime-factorisation wordings) and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 20/20 (100.00%) |
| unexpected refusals | 0/20 (0.00%) |
| confident-wrong | 0/20 (0.00%) |
| paraphrase stability | 5/5 groups (100.00%) |
| derive vs recall | 20 answers: derive 16, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| dimension-of-quantity | 4/4 | 0 | 4 (table) | yes |
| molecule-molar-mass | 4/4 | 4 | 0 | yes |
| fraction-arithmetic | 4/4 | 4 | 0 | yes |
| linear-equation | 4/4 | 4 | 0 | yes |
| prime-factorisation | 4/4 | 4 | 0 | yes |

The certificate frame now reads `what is the prime factorisation of N?`, `find the prime factors of N`, `write N as a product of its prime factors` and `give the prime factorisation of N` through the existing exact factorisation engine; the old `factorise 360` answer stays `360 = 2^3 * 3^2 * 5`.

## The reach-bezout set (Phase 459, taken 22 December 2026)

`reach_bezout.py` asks 12 declared questions in three classes of four differently worded questions each: bezout-coefficients, bezout-identity and extended-euclidean. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_bezout --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_bezout_report.json`. Before the code the set read 2 correct, 10 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| bezout-coefficients | 4/4 | 4 | 0 | yes |
| bezout-identity | 4/4 | 4 | 0 | yes |
| extended-euclidean | 4/4 | 4 | 0 | yes |

The certificate frame now reads the wrapped `bezout coefficients` and `bezout identity` wordings and the `extended euclid(?:ean)? coefficients/identity` wordings through the existing exact `bezout` engine; the old `the bezout coefficients of 12 and 18` answer stays `gcd(12, 18) = 6 = 12*(-1) + 18*1`, and `the extended gcd of 12 and 18` stays `gcd(12, 18) = 6`.

## The Stepwise adversarial gap probe (Phase 475, taken 22 December 2026)

`stepwise_gap_probe.py` asks 12 declared adversarial multi-step questions in fresh interpreters: 4 branch cases (two gap hypotheses A3 and A4), 4 loop-boundary cases, and 4 refusal/safety cases. Each outcome is recorded with steps, tools, refusals and gap status; a clean refusal or unread is recorded as a named gap, and a confident-wrong answer is the failure guarded against:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.stepwise_gap_probe --timeout 120 --store
```

`--store` writes `_derived/stepwise_gap_probe_report.json`. The Phase 475 run read 11/12 as declared (6 reference answers correct, 5 required refusals named), 1 gap (A4 cross-tool comparison condition refused `UNKNOWN_STEP`), 0 confident-wrong, chains gated yes, controls true and passed yes. After the Phase 476 condition repair (`STEPWISE_CONDITION_REPAIR_STUDY.md`), the re-run stored report reads 12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls true and passed yes; A4 answers `26` in 5 steps with `gates` x1 and `convergent` x1 on branch `otherwise`.

## The Stepwise Planner health check (Phase 472, taken 22 December 2026)

`stepwise_health.py` asks 11 declared multi-step questions in fresh interpreters: 6 Stepwise questions across easy, medium and complex bands (two odd stress questions), 1 Python-dialect loop question, and 4 refusal questions. It records the steps taken, the declared tools used, the branch recovery and the refusal names, and checks each chain and its ladder gate:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.stepwise_health --timeout 120 --store
```

`--store` writes `_derived/stepwise_health_report.json`. The stored report reads 7/7 answerable correct, 4/4 named refusals, 0 wrong, chains gated yes, controls true and passed yes.

## Routing a shape-mixed task to the colour solver (Phase 486, taken 23 December 2026)

`colour_route.py` sweeps the stored colour-induction generator's 1,080 in-vocabulary and 360 out-of-vocabulary queries with the old Phase 178 routing rule and the new `is_colour_task` rule (a colour other than 0 or 1, grids that do not all share one shape, or a demonstration that changes shape). It runs `induce_tool_text` on every in-vocabulary query and grades against truth, checks the named task `enclosed_fill` seed 3008 at three demonstrations, the route controls, the 200 pipeline-kit binary queries, the four fixed tool tasks, the ask loop and the Phase 481 report, and reads the Phase 482-485 stored reports:

```
PYTHONPATH=src python3 -m glm_universal.evaluation.colour_route --store
```

`--store` writes `_derived/colour_route_report.json`. The stored report reads: the named task has colours 0 and 1 and shapes 7×7, 5×7, 5×5 and 6×7, old route false, new route true, pipeline kit `unsolved` with 0 tried, colour solver answered right `0001110/0001110/0001110/0001110/0001110/0001110`; 1,080 of 1,080 in-vocabulary queries are colour tasks (old 1,079); through `induce_tool_text` 938 right, 0 wrong, 142 refused (98 ambiguous, 24 unread, 15 untested, 5 unsolved; old 937 right, 0 wrong, 143 refused); baseline statuses 938/98/24/15/5; out-of-vocabulary 353 to 360 colour (7 `hollow` tasks); 200 binary queries `same_router` 200, `same_tool` 200, `routed_to_colour` 0, 0 shape-mixed, pipeline 191 answered and 9 ambiguous; ask loop 122 right, 0 wrong, 123 asks; marks N1-N8 and E1 with 8 of 9 met (N3 missed as declared: it counted the 122 conversation replies of Phase 485 as tool answers).

## Holding the colour-induction ask open in the conversation (Phase 485, taken 23 December 2026)

`colour_conversation.py` runs the stored colour-induction generator's in-vocabulary set (1,080 queries) through `runtime.conversation.Conversation`: every query is asked as the turn `tool induce <demonstrations> ? <query>`, a refused `ambiguous` or `unread` colour turn holds a colour question open, and the measurement replies with the task's own true rule output grid for the question input, up to three replies. It reports the baseline, questions held and whether each matches `ask_choice`, questions on non-refusals, replies, bindings and rewrites, the four fixed dialogues (`mirror_h` seeds 2024 and 2001, `recolour_by_size` seeds 2023 and 2000), the Phase 173 stack scripts, the non-grid and no-conversation controls, the unchanged tool text and ask loop, and the Phase 481-484 reports:

```
PYTHONPATH=src python3 -m glm_universal.evaluation.colour_conversation --store
```

`--store` writes `_derived/colour_conversation_report.json`. The stored report reads: baseline 938 answered, 98 ambiguous, 24 unread, 15 `untested`, 5 `unsolved`; 123 questions on the 122 ambiguous or unread refusals (111 *to settle it*, 12 *to read it*), all 123 matching `ask_choice`, 0 on the 958 non-refusals; 123 replies, 122 right, 0 wrong, 0 still refused (121 one-reply; `mirror_h` seed 2024 right in two replies `100/000` then `120/000`; `recolour_by_size` seed 2023 right in one reply); 123 of 123 bindings and rewritten texts parse-clean; through `tool induce` 1,059 right, 0 wrong, 21 refused (20 governed plus one pre-existing binary-route refusal `enclosed_fill` seed 3008); ask loop unchanged 122 right, 0 wrong, 123 asks; largest pool 23 grids (bound 23 per ask, 69 per query); marks H1-H8 met (8 of 8); Phase 481 report fresh and unchanged, Phase 484, 483 and 482 reports unchanged.

## The two-probe fallback ask (Phase 484, taken 23 December 2026)

`colour_ask_pool.py` re-runs the stored colour-induction generator's in-vocabulary set (1,080 queries) and sends every `ambiguous` or `unread` refusal to `colour_induction.ask_loop` with the task's own true rule as oracle, at most three asks, with the new two-grid fallback pool tried only when the declared Phase 482 and 483 pool holds no usable grid: a two-cell bar of the query's first non-background colour and a two-cell pair of two distinct colours. It reports the baseline, refusals answered right, asks, separating and reading ask outcomes, the two residual tasks, the two fixed Phase 483 tool tasks, the fallback-disabled control and the no-output control:

```
PYTHONPATH=src python3 -m glm_universal.evaluation.colour_ask_pool --store
```

`--store` writes `_derived/colour_ask_pool_report.json`. The stored report reads: baseline 938 right, 0 wrong, 142 refused of 1,080 (98 ambiguous, 24 unread); after asking all 122 refusals right, 0 wrong, 0 still refused, 123 asks (121 in one ask; `mirror_h` seed 2024 in two asks with the fallback two-colour grid `120/000`; `recolour_by_size` seed 2023 in one ask with the fallback bar of colour 9); fallback disabled 120 right, 0 wrong, 2 still refused with 120 of 120 ask traces unchanged; 111 separating asks and 24 reading asks with 0 exceptions; largest pool 23 candidate grids (bound 23 per ask, 69 per query); marks S1-S8 met (8 of 8); Phase 481 report fresh and unchanged, Phase 483 and Phase 482 reports unchanged.

## The corrected reading ask (Phase 483, taken 23 December 2026)

`colour_ask_read.py` re-runs the stored colour-induction generator's in-vocabulary set (1,080 queries) and sends every `ambiguous` or `unread` refusal to `colour_induction.ask_loop` with the task's own true rule as oracle, at most three asks, under the corrected reading choice: a candidate triggers an unread parameter when the fitted family's missing labels on it meet the labels the query lacks, and asks are ranked by fully read survivors, labels hit, deciding split and the declared tie order. It reports the baseline, baseline unread resolution, refusals answered right, asks, separating and reading ask outcomes, the fixed tool tasks and the no-output control:

```
PYTHONPATH=src python3 -m glm_universal.evaluation.colour_ask_read --store
```

`--store` writes `_derived/colour_ask_read_report.json`. The stored report reads: baseline 938 right, 0 wrong, 142 refused of 1,080 (98 ambiguous, 24 unread); after asking 120 of 122 refusals right, 0 wrong, 2 still refused (both ambiguous), 121 asks, all 120 right answers in one ask, first input for 121 of 122; all 24 baseline unread queries right; 109 separating asks and 24 reading asks with 0 exceptions; marks R1-R8 met (8 of 8); Phase 481 report fresh and unchanged, Phase 482 report unchanged.

## The colour-ask round (Phase 482, taken 23 December 2026)

`colour_ask.py` re-runs the stored colour-induction generator's in-vocabulary set (12 families, 30 queries each, at 2, 3 and 4 demonstrations, 1,080 queries) and sends every `ambiguous` or `unread` refusal to `colour_induction.ask_loop` with the task's own true rule as oracle, at most three asks. A no-output reply is counted as a reply of its own. It reports the baseline, the refusals answered right, still refused, asks, the fixed tool tasks and the no-output control:

```
PYTHONPATH=src python3 -m glm_universal.evaluation.colour_ask --store
```

`--store` writes `_derived/colour_ask_report.json`. The stored report reads: baseline 938 right, 0 wrong, 142 refused of 1,080 (98 ambiguous, 24 unread); after asking 109 of 122 refusals right, 0 wrong, 13 still refused, 130 asks, all 109 right in one ask, the pool holds an input at the first ask for 118 of 122; marks Q1-Q4 and Q6-Q8 met and Q5 missed (6 separating asks on `colour_map` read unread parameters instead of removing a survivor, 19 reading asks did not resolve the unread parameter).

## The comparison-reference set (Phase 471, taken 22 December 2026)

`comparison_reference.py` asks 12 declared questions in three classes of four each: row-comparison-clause and measure-comparison-clause must answer with both sides, the quantity and the scale or unit; missing-reference-refusal must refuse with the missing side, unit or quantity named. It reports the baseline beside the stored reading:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.comparison_reference --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/comparison_reference_report.json`. Before the code the set read 0/8 answered with the clause, 1/4 refusals named and 0 wrong. The stored report reads 8/8 answered with the clause, 4/4 named refusals, 0 wrong, 12/12 correct and passed yes.

## The reach-tail set (Phase 470, taken 22 December 2026)

`reach_tail.py` asks 12 declared questions in three classes of four differently worded questions each: isotope-for-wordings, factorisation-plain-wordings and arith-for-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_tail --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_tail_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 10, table 2, address 0, no plan 0 -- recall 2 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| isotope-for-wordings | 4/4 | 2 | 2 | yes |
| factorisation-plain-wordings | 4/4 | 4 | 0 | yes |
| arith-for-wordings | 4/4 | 4 | 0 | yes |

The isotope frame now reads `for` as well as `of` for atomic mass and half-life; the certificate frame reads plain `factorisation of/for`; and the arithmetic frame reads sum, product, difference and quotient with `for`. The old wordings stay unchanged. This is the last agreed reach wording round (Phases 469 and 470, 24 questions).

## The reach-ways set (Phase 469, taken 22 December 2026)

`reach_ways.py` asks 12 declared questions in three classes of four differently worded questions each: median-mean-for-wordings, gcd-lcm-for-wordings and arith-total-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_ways --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_ways_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| median-mean-for-wordings | 4/4 | 4 | 0 | yes |
| gcd-lcm-for-wordings | 4/4 | 4 | 0 | yes |
| arith-total-wordings | 4/4 | 4 | 0 | yes |

The median and mean frames now read `for` as well as `of`; the gcd-lcm frame reads `for` after the function word; and the arithmetic frame reads `total of A and B`, `A take away B`, `increase A by B` and `A fewer than B`. The old wordings stay unchanged.

## The reach-words set (Phase 468, taken 22 December 2026)

`reach_words.py` asks 12 declared questions in three classes of four differently worded questions each: sqrt-for-wordings, relative-atomic-mass-wordings and factorisation-for-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_words --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_words_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 8, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| sqrt-for-wordings | 4/4 | 4 | 0 | yes |
| relative-atomic-mass-wordings | 4/4 | 0 | 4 | yes |
| factorisation-for-wordings | 4/4 | 4 | 0 | yes |

The square-root frame now reads `for` and the bare number after `square root`/`sqrt`; the field synonym table maps `relative atomic mass` to the held element `atomic_weight_u` field; and the certificate frame reads prime factorisation with `for` in either spelling. The old wordings stay unchanged, including the carbon-14 isotope answer.

## The reach-vocab set (Phase 467, taken 22 December 2026)

`reach_vocab.py` asks 12 declared questions in three classes of four differently worded questions each: gcd-lcm-space-wordings, field-for-wordings and relative-mass-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_vocab --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_vocab_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 9, table 3, address 0, no plan 0 -- recall 3 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| gcd-lcm-space-wordings | 4/4 | 4 | 0 | yes |
| field-for-wordings | 4/4 | 1 | 3 | yes |
| relative-mass-wordings | 4/4 | 4 | 0 | yes |

The declared split 8/4 read 9/3 because `what is the symbol for gold` lists its refused science-fact plan (faculty `derive`) before its licensed field plan (faculty `table`) in the trace, and the split reader takes the first plan's faculty; the answer came from the element table (source).

The gcd-lcm frame now reads a bare function word followed by space-separated integers through the existing exact integer rules; the field frame reads `what is the FIELD for ROW` from the held register rows with their source; and the synonym table reads `relative molecular mass`, `relative formula mass` and `formula mass` as the existing derived `molar_mass_u` row. The old wordings stay unchanged.

## The reach-cues set (Phase 466, taken 22 December 2026)

`reach_cues.py` asks 12 declared questions in three classes of four differently worded questions each: compound-feet-action-wordings, factorise-wordings and mean-median-value-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_cues --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_cues_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| compound-feet-action-wordings | 4/4 | 4 | 0 | yes |
| factorise-wordings | 4/4 | 4 | 0 | yes |
| mean-median-value-wordings | 4/4 | 4 | 0 | yes |

The compound-feet frame now reads turn, put and verb-less `how many feet and inches in N unit` wordings through the existing exact 1959 rule; the certificate frame reads `factor`, `break ... into prime factors` and `what is N as a product of prime factors` through the exact factorisation engine; and the median and mean frames read the `value` wording through the existing exact rational rules. The old wordings stay unchanged.

## The reach-patterns set (Phase 465, taken 22 December 2026)

`reach_patterns.py` asks 12 declared questions in three classes of four differently worded questions each: temperature-to-wordings, gcd-bare-wordings and arith-comparison-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_patterns --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_patterns_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| temperature-to-wordings | 4/4 | 4 | 0 | yes |
| gcd-bare-wordings | 4/4 | 4 | 0 | yes |
| arith-comparison-wordings | 4/4 | 4 | 0 | yes |

The temperature frame now reads the `what is`/`what's` prefixed bare `N scale to scale` forms through the existing exact rule; the gcd-lcm frame reads a bare function word before the numbers through the exact integer rules; and the arithmetic frame reads the comparison wordings through the existing exact Fraction rule. The old wordings stay unchanged.

## The reach-phrases set (Phase 464, taken 22 December 2026)

`reach_phrases.py` asks 12 declared questions in three classes of four differently worded questions each: arith-wordings, convert-change-wordings and isotope-mass-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_phrases --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_phrases_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| arith-wordings | 4/4 | 4 | 0 | yes |
| convert-change-wordings | 4/4 | 4 | 0 | yes |
| isotope-mass-wordings | 4/4 | 4 | 0 | yes |

The arithmetic frame now reads difference and quotient wordings through the existing exact rule; the convert frame reads change, turn, write and put wordings through the exact unit table; and the isotope frame reads the bare and prefixed relative atomic mass wordings through the AME2020 and CODATA 2018 derivation. The old wordings stay unchanged.

## The reach-terms set (Phase 463, taken 22 December 2026)

`reach_terms.py` asks 12 declared questions in three classes of four differently worded questions each: temperature-wordings, median-mean-call and halflife-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_terms --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_terms_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 8, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| temperature-wordings | 4/4 | 4 | 0 | yes |
| median-mean-call | 4/4 | 4 | 0 | yes |
| halflife-wordings | 4/4 | 0 | 4 | yes |

The temperature frame now reads change, turn, write and bare "to" wordings through the existing exact rule; the median and mean frames read call syntax such as `median(2, 4, 6)` and `average(3, 5, 7)` through the existing exact rational rules; and the isotope frame reads the bare half-life wordings such as `half-life of C-14` from the held NUBASE2020 row. The old wordings stay unchanged.

## The reach-forms set (Phase 462, taken 22 December 2026)

`reach_forms.py` asks 12 declared questions in three classes of four differently worded questions each: compound-feet-wordings, measure-compare-colon and sqrt-call. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_forms --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_forms_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| compound-feet-wordings | 4/4 | 4 | 0 | yes |
| measure-compare-colon | 4/4 | 4 | 0 | yes |
| sqrt-call | 4/4 | 4 | 0 | yes |

The compound-feet frame now reads express, change, write, bare and "are there in" wordings through the existing exact rule; the measure-compare frame reads a colon after the comparative; and the square-root frame reads call syntax such as `sqrt(144)` through the existing exact rational rule. The old wordings stay unchanged.

## The reach-syntax set (Phase 461, taken 22 December 2026)

`reach_syntax.py` asks 12 declared questions in three classes of four differently worded questions each: prime-or-composite, compact-nuclide and gcd-lcm-call. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_syntax --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_syntax_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 10, table 2, address 0, no plan 0 -- recall 2 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| prime-or-composite | 4/4 | 4 | 0 | yes |
| compact-nuclide | 4/4 | 2 | 2 | yes |
| gcd-lcm-call | 4/4 | 4 | 0 | yes |

The prime frame now reads `is N a prime or composite number?` and `is N prime or composite?` through the existing prime rule; the isotope frame reads compact nuclide names such as `14C` and `carbon 14` for atomic mass, half-life and stability; and the gcd-lcm frame reads call syntax such as `gcd(12, 18)` and `lcm(4, 6)` through the existing exact integer rules. The old wordings stay unchanged.

## The reach-wordings set (Phase 460, taken 22 December 2026)

`reach_wordings.py` asks 12 declared questions in three classes of four differently worded questions each: same-dimensions-question, temperature-wordings and convert-wordings. It reports the same five rates and, for each class, the answers, verdicts, surfaces, plans, readers and its `derive` vs recall split:

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.reach_wordings --jobs 6 --timeout 120 --store
```

`--store` writes `_derived/reach_wordings_report.json`. Before the code the set read 0 correct, 12 refused and 0 wrong. The stored report reads:

| rate | reading |
|---|---|
| safe coverage | 12/12 (100.00%) |
| unexpected refusals | 0/12 (0.00%) |
| confident-wrong | 0/12 (0.00%) |
| paraphrase stability | 3/3 groups (100.00%) |
| derive vs recall | 12 answers: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| same-dimensions-question | 4/4 | 4 | 0 | yes |
| temperature-wordings | 4/4 | 4 | 0 | yes |
| convert-wordings | 4/4 | 4 | 0 | yes |

The verify frame now reads `do X and Y have the same dimensions?`, `are the dimensions of X and Y the same?` and `is the dimension of X the same as the dimension of Y?` through the existing SI7 layer comparison; the temperature frame reads the bare `N degrees C in F` form and `express N C in/to F`; and the convert frame reads the bare `N unit in unit` form through the existing unit table. The old wordings stay unchanged.

## Files

| file | what it holds |
|---|---|
| `cases.py` | the <!--figure:evaluation-case-count-->245<!--/figure--> cases, `cases_by_kind`, `KINDS_COVERED`, `SUBJECTS_COVERED` |
| `harness.py` | `run_case`, `run_all`, `evaluation_report`, `format_report`, `write_json` |
| `scored_sets.py` | the three scored sets, five rates each, and the derive-vs-recall split |
| `reach_widen.py` | the Task 3 widened reach set: seven new question classes and their 30 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_gaps.py` | the Phase 456 remaining reach set: five question classes and their 20 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_more.py` | the Phase 457 further reach set: five question classes and their 20 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_bezout.py` | the Phase 459 Bezout reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_wordings.py` | the Phase 460 wording reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_syntax.py` | the Phase 461 syntax reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_forms.py` | the Phase 462 form reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_terms.py` | the Phase 463 term reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_phrases.py` | the Phase 464 phrase reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_patterns.py` | the Phase 465 pattern reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `stepwise_gap_probe.py` | the Phase 475 Stepwise adversarial gap probe (re-run in Phase 476 after the A4 repair): 12 declared multi-step questions across branch, loop-boundary and refusal/safety groups, outcomes, named gap, confident-wrong count, stored report and command line |
| `stepwise_health.py` | the Phase 472 Stepwise Planner health check: 11 declared multi-step questions, step and tool counts, branch recovery, refusals, chain/ladder gate and stored report |
| `colour_route.py` | the Phase 486 shape-mixed routing measurement: the old and new `is_colour_task` over the 1,080 in-vocabulary and 360 out-of-vocabulary queries, the named `enclosed_fill` seed 3008 task, the 200 pipeline-kit binary queries, the fixed tool tasks, the ask loop, the conversation on the named task, the Phase 481-485 reports, marks N1-N8 and E1, stored report and command line |
| `colour_conversation.py` | the Phase 485 conversation-held colour ask: the in-vocabulary generator's 1,080 queries asked as `tool induce` turns, the colour question record, the grid reply read back as a new demonstration, 123 questions all matching `ask_choice`, 0 on non-refusals, 123 replies, 122 right and 0 wrong, 1,059 right and 21 refused over the whole set with `enclosed_fill` seed 3008 named, the four fixed dialogues, the stack scripts and controls, marks H1-H8, stored report and command line |
| `colour_ask_pool.py` | the Phase 484 two-probe fallback ask: the in-vocabulary generator's 1,080 queries, the fallback pool tried only when the declared pool has no usable grid, cost bound 23 candidates per ask, marks S1-S8, the two residual tasks, the fixed tasks, the fallback-disabled and no-output controls, stored report and command line |
| `colour_ask_read.py` | the Phase 483 corrected reading ask: the in-vocabulary generator's 1,080 queries, trigger detection and ranking, ask records of triggered and resolved labels, marks R1-R8, fixed tasks, no-output control, stored report and command line |
| `colour_ask.py` | the Phase 482 colour-ask round: the in-vocabulary colour-induction generator's 1,080 queries, the ask loop with the true rule as oracle, marks Q1-Q8, the fixed tool tasks, the no-output control, stored report and command line |
| `comparison_reference.py` | the Phase 471 comparison-reference set: three question classes and their 12 questions, answered-with-clause and named-refusals rates, baseline and stored report, command line |
| `reach_tail.py` | the Phase 470 tail reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_ways.py` | the Phase 469 way reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_words.py` | the Phase 468 word reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_vocab.py` | the Phase 467 vocabulary reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `reach_cues.py` | the Phase 466 cue reach set: three question classes and their 12 questions, five rates, per-class derive-vs-recall split, stored report and command line |
| `__main__.py` | the command line above |

The write-up of the current run — totals, per-kind accuracy, every failure, and
the split between boundaries and gaps — is
[`CAPABILITY_ASSESSMENT.md`](../../../CAPABILITY_ASSESSMENT.md) at the top of
the repository.
