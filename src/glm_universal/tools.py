"""Command line for the project's study instruments.

The six core sub-packages are libraries, not programs: they are audited for
purity by :func:`glm_universal.reasoning.blueprint.ubp_source_audit` and the
audit is easiest to trust when the core imports nothing but exact arithmetic.
Argument parsing, process exit codes and the standard streams therefore live
here, one module above the core, next to :mod:`glm_universal.figures`.

::

    PYTHONPATH=src python3 -m glm_universal.tools lean-address
    PYTHONPATH=src python3 -m glm_universal.tools lean-address --write
    PYTHONPATH=src python3 -m glm_universal.tools lean-address --speak NAME
    PYTHONPATH=src python3 -m glm_universal.tools pipeline
    PYTHONPATH=src python3 -m glm_universal.tools directives
    PYTHONPATH=src python3 -m glm_universal.tools signoff

*Last altered 21 December 2026 (Phase 437: ``tools dimensions-request [what]``
 answers the supplied ``dimensions_aristotle`` ``RequestProject/`` Lean folder
 read against the tree -- folder, Lean audit, docstring claims, tree overlap,
 numbers and placement -- with marks R1-R8 first, in text and JSON).
*Last altered 21 December 2026 (Phase 436: ``tools leech-round [what]``
 answers the supplied leechlean round folder ``2_LEECHLEAN_STUDY/`` audited
 against the tree -- folder, port, Lean half, logs and record, stored report
 and questions -- with marks R1-R8 first, in text and JSON).
*Last altered 21 December 2026 (Phase 435: ``tools nowmoment-query [what]``
 answers the supplied V4 Phase 1 query loop over the package's own carriers --
 the six rows, the loop in the item's order and the nonsense control -- with
 marks Q1-Q8 first, in text and JSON).
*Last altered 21 December 2026 (Phase 434: ``tools leech-ablation [topic]``
 answers the pre-registered held-out next-part diagnostic with exact counts,
 marks B1-B8 first, in text and JSON).

*Last altered 21 December 2026 (Phase 433: ``tools leech-demo [topic]``
 answers the supplied leechlean demo audit with exact re-derivations, refused
 random/sampled/model figures and marks first, in text and JSON).

*Last altered 21 December 2026 (Phase 432: ``tools leech-engine [topic]``
 answers the supplied leechlean engine audit with exact records, refusals and
 marks first, in text and JSON).

*Last altered 21 December 2026 (Phase 430: ``tools rgb-working [topic]``
 answers twelve stored-result topics with exact values from the verified
 stored JSON, in text and JSON).

*Last altered 21 December 2026 (Phase 428: ``tools rgb-working`` reads
 the supplied rgb_study working folder exactly as stored records -- 112 JSON
 artifacts, portable rewiring, repaired certificate and document repairs,
 with timing/benchmark claims refused -- with marks W1-W8 first).

*Last altered 21 December 2026 (Phase 427: ``tools rgb-scripts`` reads
 the supplied rgb_study scripts folder exactly -- exact RGB core, oracle
 and certificate, query variants, sparse index, byte equations, use gate
 and compact schema, with finite defects recorded and PIL/runtime claims
 refused -- with marks F1-F8 first).

*Last altered 21 December 2026 (Phase 426: ``tools exact-visibility`` reads
 the supplied exact_arithmetic_study folder exactly -- the 15-case exact
 branch over four archives, 67,500 run CSV rows, cap/round-trip/JS/Hénon
 controls, finite defects recorded, with float and empirical claims refused --
 with marks F1-F8 first).

*Last altered 21 December 2026 (Phase 425: ``tools radix-grid`` reads
 the supplied exact_arithmetic_study radix_grid_pure_int folder exactly --
 all 65,536 base-10 cells re-derived, CSV/HTML/XLSX colours checked cell
 for cell, with PNG, formatting, entropy wording and squares packing
 refused -- with marks F1-F8 first).

*Last altered 21 December 2026 (Phase 424: ``tools exact-wobble`` reads
 the supplied wobble Exact Integer Wobble folder exactly -- exact integer
 entries, extended mantissa/harmony/Cesaro/Golay/prime records, awareness
 projections, Protocol I and exact sequence samples, with float and
 optical claims refused -- with marks F1-F8 first).

*Last altered 21 December 2026 (Phase 423: ``tools design-track`` reads
 the supplied dimensions_aristotle design-track folder exactly -- cyclic
 Golay, cosets and sextets, clarification arms, head-to-head protocols,
 stored records and errata, refused stored geometry and clocks -- with
 marks F1-F8 first).

*Last altered 21 December 2026 (Phase 422: ``tools leech-bridge`` reads
 the supplied leechlean 3_leech_bridge folder exactly -- codebook, 442-file
 move corpus, class map and types, exact move statistics and refused
 float/SVD/KD-tree/random claims -- with marks F1-F8 first).

*Last altered 21 December 2026 (Phase 421: ``tools catenary-folder-one``
 reads the supplied Catenary-Hodge folder 01 exactly, marks F1-F8 first).

*Last altered 21 December 2026 (Phase 420: ``tools compile-sqrt`` reads the
 cent compiler's passing sqrt adapter and unwired compile stage, side by side
 with the derived scale route and exact three-stage handoff, with marks
 Q1-Q4 and R1-R4 first).
*Last altered 21 December 2026 (Phase 419: ``tools compile-scale`` reads the
 cent compiler's derived scale route -- fixed-factor multiplication without a
 manual contract -- with marks S1-S4 first).
*Last altered 20 December 2026 (Phase 417: ``tools compile-folders`` reads the
 three unread folders of the cent compiler -- patches, refutation ledger and
 capability registry -- with marks P1-C2 first).
*Last altered 20 December 2026 (Phase 416: ``tools compile-gaps`` reads why
 the cent compile certificate is partial on the square-root formula -- the
 five-formula census, stage and boundary audit, and the compiler's own direct
 transfer probes -- with marks K1-K4 first).
*Last altered 20 December 2026 (Phase 414: ``tools hidden-memory-longer``
 reads the hidden-memory benchmark on WALK = 5 and WALK = 6 and the 14-bit
 second-order register at WALK = 4, with exact fractions, the Markov control
 and the history baseline; marks J1-J6 first).
*Last altered 20 December 2026 (Phase 413: ``tools nowmoment-escalation`` reads
 the supplied V4 Phase 2 claim exactly: the canonical octad-pair deep hole, the
 zero-padded 32D Barnes-Wall refusal, the binary QR(47) and ternary C(23) code
 facts, the 48D extremal N2 minimum 6, and why the tie is not broken without a
 map; marks E1-E6 first).
*Last altered 20 December 2026 (Phase 412: ``tools lattice-studies`` reads the
 lattice-studies package read-only: 598 files and duplicate map, nested
 archive copies, rebuilt GLM substrate tables, sender tag and soft
 certificate, static Lean index, design tables and logs, 115-file source
 scan and five refused perturbations).
*Last altered 20 December 2026 (Phase 411: ``tools sortie-three`` reads the
 third-sortie package read-only: 74 files and checksums, five sortie-3 modules
 against nine carried files, W2 source claims, 24 exact certificates with the
 R_d3_m11 tag collision, 76 ledger rows, 17 frontier rows and a stale
 comparison table, gate logs and five refused perturbations).
*Last altered 20 December 2026 (Phase 410: ``tools sortie-four`` reads the
 fourth-sortie folder read-only: the 53-file census and 49-entry manifest,
 eight sortie-4 modules against fourteen carried shells, the exact interval
 and simplex controls, the doctrine scan, six exact certificates, the 18-row
 ledger and its gates, the Golay exhaustive audit and five refused
 perturbations).
*Last altered 20 December 2026 (Phase 409: ``tools sortie-five`` reads the
 fifth-sortie folder read-only: the stale consolidated manifest and import gap,
 the Laguerre zero-padding control, fast condition rows equal to the original,
 Bareiss equal to rational elimination, the 14x14 even-sector determinant, the
 m=33 ray and its exact sign obstruction, the parity law, the 13-row ledger
 audit and the E8/A2/D4 shell counts, with five refused perturbations).
*Last altered 20 December 2026 (Phase 408: ``tools sortie-six`` reads the
 sortie-6 package folder read-only: the checksums and import gap, Gate M
 rebuilt in integers to order 30, four exact rational certificates with their
 truncated six-decimal bounds, the 10-row flight ledger matched to its log,
 the quadratic-field certifier gap left open, the twin-root demonstration and
 the refused perturbations).
*Last altered 20 December 2026 (Phase 407: ``tools extension-family`` reads the
explorations folder's 4096 one-bit extensions of G23, the stored table, the
silent formula and the four stored annealing codes, marks M1-M6 first).*

*Last altered 20 December 2026 (Phase 406: ``tools cohn-elkies`` reads the
phantom-hunt folder's five stored rational Cohn-Elkies certificates, the parity
law, the E8 shells and the controls, marks M1-M6 first).*

*Last altered 20 December 2026 (Phase 405: ``tools hodge-audit`` reads the
Hodge folder's finite claims on the tree's Golay code, marks M1-M6 first).*

*Last altered 20 December 2026 (Phase 404: ``tools macwilliams`` reads the
Golay and GF(4) hexacode MacWilliams fixed points, the item's failed binary
call and the weight scaling, marks M1-M5 first).*

*Last altered 18 December 2026 (Phase 354: ``tools lean-parts`` reads the
supplied ``leechlean`` part lexer and address book, marks P1-P5 first).*

*Last altered 18 December 2026 (Phase 349: ``tools domains`` prints the
positive-multiple comparison kept beside the census's post-hoc main reading).*

*Last altered 17 December 2026 (Phase 317: ``brief`` prints the current task
card from the structured ``active_task``, ``decisions`` and ``open_questions``
fields of ``WORK.yaml``).*

*Last altered 15 December 2026 (Phase 291: ``brief``'s AIM reach line reads
the declared probe size from :data:`reasoning.blockers.PROBE` instead of a
typed ``of 20``, so it prints ``of 27`` now and follows any later widening).*

*Last altered 14 December 2026 (Phase 274: ``brief``'s AIM block names the
reach figure as the grammar's, because the question path's figure is the
dashboard's live run and ``brief`` stays cheap).*

*Last altered 14 December 2026 (Phase 272: ``brief`` prints the planner's
thirty tasks under the derive rule -- 6 of 30 re-derived as values, 24
refusals held, 0 refused -- from one checked run, so the rule is not paid for
twice in one command).*

*Last altered 14 December 2026 (Phase 268: `physical-plan` and
`fabrication-plan` -- the item's reference netlist, floorplan and declared
millimetre geometry; and the three `float(...)` displays below are now the
tree's own decimal writer, so this file writes no float (D7)).*

*Last altered 13 December 2026 (Phase 252: `spatial-arithmetic`, the intake item's encoding, threshold and precedence read exactly, the marks of SPATIAL_ARITHMETIC_STUDY §3 (I2, I3, I4) first).*
*Last altered 13 December 2026 (Phase 250: `tools idle`, the parts of the
machine nothing runs, its marks first -- the census of
`reasoning/idle_parts.py`, whose count is pinned at zero.  Phase 246: three lines that no tool read now read their module -- ``nowmoment-ladder``, ``ghost-census`` and ``ubp-lexicon`` -- each printing its marks before its figures.  Phase 243: ``hidden-memory`` prints the benchmark's verification, the frame's checks and the eight declared questions -- the line the intake record's `glm_use` names.  Phase 242: ``engineering`` prints the rotational pair.)*

*Last altered 13 December 2026 (Phase 239: ``engineering`` prints the four statements that carry the typed operators to wheel W5, and the mechanical set).*

*Last altered 13 December 2026 (Phase 237: ``engineering`` prints the phasor checks and the declared AC-power set, before the frame and after it).*

*Last altered 13 December 2026 (Phase 236: ``engineering`` prints the lossless line's words -- its question set answered, refused by name, and wrong).*

*Last altered 13 December 2026 (Phase 233: ``layout`` -- the repository's five faces, every top-level entry with none, and the moves the map declares, `GLM_REPOSITORY_MAP.md`).*

*Last altered 12 December 2026 (Phase 217: ``read-perspective`` -- one declared read perspective on the corpus's own address stream, `studies/RGB_STUDY.md` §17).*

*Last altered 12 December 2026 (Phase 215: ``spatial-read`` -- a word's place, bearing and tie, and the census of the book's ties, `studies/RGB_STUDY.md` §14).*

*Last altered 12 December 2026 (Phase 212: ``rgb-space`` reports a take older than the code and exits 1, beside the certificate the corpus address answer now carries).*

*Last altered 10 December 2026 (``corpus-resample --rows`` names how many queries one census slice holds; the store keeps the size it was started at, and a store cut at another size is dropped rather than mixed).*

*Last altered 9 December 2026 (the settling round: ``corpus-resample --write --parts census`` takes one slice of the two-hour census, so it can be taken in pieces and finished in a session; the command without ``--parts`` finds the stored slices and takes the rest).*

*Last altered 7 December 2026 (§5e round: a measurement takes the session it measures against from its caller, so no reasoning module names the runtime and the Lean development leaves its closure; studies/ITERATION_COST_STUDY.md §5l).*

Last altered 21 October 2026 (Phase 167: ``adversarial-dialogue``; Phase 168:
``confidence-curve``; Phase 169: ``evidence-model``; Phase 170:
``context-frames``; Phase 171: ``evidence-in-use``; Phase 172:
``resumed-dialogue``; Phase 173: ``stacked-dialogue``; Phase 174:
``quoted-measurements``; Phase 175: ``pipeline-kit``).

Last altered 31 October 2026 (repository check: the lost Phase 176-184
subcommands ``colour-induction``, ``frame-operators``, ``frame-plane``,
``improper-frame``, ``improper-units``, ``lorentzian-lift``,
``lorentzian-evidence``, ``lorentzian-majority``, ``pipeline-ask`` and
``pipeline-kit-crosscheck`` reconstructed).  Last altered 31 October 2026
(repository check, second pass: ``dates`` added; the study handlers print an
amended mark beside its original; third pass: ``domains`` says when the
census is not taken, and ``oscjunction --write`` stores the full measurement).

Last altered 12 December 2026 (Phase 223: ``friction-four``, the attractor
census over the sample frozen by address.  Phase 224: ``--write`` re-takes it
and pins it to the corpus digest, and the handler says whether the corpus still
matches the take).

Exit codes: ``0`` if what was asked for holds, ``1`` if a report found a
defect, ``2`` if the arguments were not understood.

*Last altered 31 October 2026 (repository check): usage commands rewritten to start from the repository root (``PYTHONPATH=src``).*

*Last altered 1 November 2026 (Phase 186): ``intake-capability`` added, the
marks of ``studies/INTAKE_CAPABILITY_STUDY.md``; ``connected-two`` says how
many declared texts W6 exempts (the cases written for the Phase 186
openings) and how many of them an opening reads.*

*Last altered 13 December 2026 (Phase 248: ``connected-two`` prints W6 as the
number of declared texts whose verdict moves when the English openings are
switched off, and how many of them match an opening -- the mark now measures
the router's law instead of forbidding a match).*

*Last altered 4 December 2026 (the agent-development round): ``brief`` added
-- the round's brief, read from ``WORK.yaml``, the study manifests, the stored
gates and the intake ledger (:mod:`glm_universal.session`).*

*Last altered 5 December 2026: ``brief --help`` states the round's order --
render to a stable digest first, then re-take the measurements -- because every
stored measurement is guarded by the corpus digest it read
(:data:`glm_universal.constants.DIGEST_ORDER`); and ``dimension-ladder`` added,
the record packings in 1 to 24 dimensions from
:mod:`glm_universal.reasoning.dimension_ladder`.*
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from typing import Optional, Sequence

from .reasoning import directives as drc
from .reasoning import lean_address as lad
from .reasoning import pipeline as ppl
from .reasoning import deep_hole_classifier as dhc
from .reasoning import deep_hole_escalation as esc
from .reasoning import deep_hole_failures as dhf
from .reasoning import configuration_queries as cfq
from .reasoning import empty_rungs as emr
from .reasoning import norm256_hex as n256
from .reasoning import cell_guard as cgd
from .reasoning import placement_guard as plg
from .reasoning import address_table as adt
from .reasoning import address_read_study as ars
from .reasoning import coordinate_junction as cjn
from .reasoning import coordinate_junction_study as cjs
from .reasoning import timed_question as tmq
from .reasoning import answering_question as anq
from .reasoning import budget_guard_frozen as bgfz
from .reasoning import hole_reports_l5_study as hl5s
from .reasoning import ties_ladder_frozen as tlfz
from .reasoning import planner_ladder_study as plls
from .reasoning import carried_read_study as crs
from .knowledge import study as cks
from .knowledge import definitions_study as cds
from .knowledge import friction_study as fst
from .reasoning import nearest_question_study as nqs
from .reasoning import l5_first_budget as l5fb
from .reasoning import budget_reading_study as brs
from .reasoning import nearest_address_study as nas
from .reasoning import probe_budget as prb
from .reasoning import patience_census as pcs
from .reasoning import frozen_path as frp
from .reasoning import hole_census as hcs
from .reasoning import lattice_completion as ltc
from .reasoning import cumulativity as cml
from .reasoning import ladder_escalation as lesc
from .reasoning import query_escalation as qesc
from .reasoning import review_sweep as rvs
from .reasoning import stray_blind as sbl
from .reasoning import share_ensemble as shens
from .reasoning import share_separation as shsep
from .reasoning import configuration_reading as confr
from .reasoning import wobble_landscape as wls
from .signoff import checks as chk
from .signoff import ledger as sgn

__all__ = ["main", "run"]


def _per_mille(value: Fraction) -> str:
    """A rational as parts per thousand, rounded to the nearest integer.

    The package constructs no floats, so a proportion is printed rather than
    converted.
    """
    scaled = value * 1000
    return f"{(scaled.numerator + scaled.denominator // 2) // scaled.denominator}/1000"


# ---------------------------------------------------------------------------
#  lean-address
# ---------------------------------------------------------------------------

def _lean_address(args: argparse.Namespace) -> int:
    if args.write:
        path = lad.write_address_book()
        state = lad.cache_state()
        print(f"wrote {path}")
        print(f"digest {state['live_digest']}")
        print(f"declarations {len(lad.address_book(refresh=True)['order'])}")
        return 0

    if args.speak:
        spoken = lad.speak(args.speak)
        if not spoken.get("found"):
            print(f"no declaration named {args.speak!r}")
            return 1
        print(json.dumps(spoken, indent=2, default=str, sort_keys=True)
              if args.json else spoken["sentence"])
        if not args.json:
            print(f"address {list(spoken['address'])}")
            for neighbour in spoken["neighbours"]:
                print(f"  near {neighbour['name']} "
                      f"(d^2 = {neighbour['squared_distance']})")
        return 0

    state = lad.cache_state()
    if args.json:
        print(json.dumps(lad.lean_address_report(), indent=2, default=str,
                         sort_keys=True))
        return 0 if state["fresh"] else 1
    print(f"cache: {state['verdict']}")
    if not state["present"]:
        print("run with --write to build the address book")
        return 1
    report = lad.lean_address_report()
    corpus = report["corpus"]
    print(f"{corpus['declarations']} declarations in {corpus['files']} files")
    rt = report["round_trip"]
    print(f"round trip exact: {rt['exact']}/{rt['checked']}")
    for scheme in lad.SCHEMES:
        n = report["separation"][scheme]["neighbours"]
        print(f"{scheme:>12}: nearest neighbour same file "
              f"{n['same_file_nearest']}/{n['declarations']} "
              f"(chance {_per_mille(n['same_file_chance'])})")
    return 0 if state["fresh"] else 1


# ---------------------------------------------------------------------------
#  pipeline
# ---------------------------------------------------------------------------

def _pipeline(args: argparse.Namespace) -> int:
    report = ppl.pipeline_report()
    if args.json:
        print(json.dumps(report, indent=2, default=str, sort_keys=True))
        return 0
    width = max(len(r["key"]) for r in report["rows"])
    print(f"{'row':<{width}}  " + "  ".join(s[:4] for s in ppl.STAGES)
          + "   next")
    for r in report["rows"]:
        marks = "  ".join(" ok " if r["stages"][s] else " -- "
                          for s in ppl.STAGES)
        print(f"{r['key']:<{width}}  {marks}   {r['first_missing'] or ''}")
    print()
    print(f"{report['complete']} of {report['count']} rows complete")
    for stage, keys in report["blocked_at"].items():
        print(f"blocked at {stage}: {', '.join(keys)}")
    if args.commands:
        print()
        for command in report["verify_commands"]:
            print(command)
    return 0


# ---------------------------------------------------------------------------
#  directives
# ---------------------------------------------------------------------------

def _directives(args: argparse.Namespace) -> int:
    report = drc.directives_report()
    if args.json:
        print(json.dumps(report, indent=2, default=str, sort_keys=True))
        return 0 if report["sound"] else 1
    for row in report["rows"]:
        mark = "ok" if row["state"]["all_resolved"] else "??"
        print(f"{row['key']}  {mark}  {row['rule'][:64]}")
    print()
    print(f"{report['instrumented']} of {report['count']} directives have "
          f"every named instrument present")
    for defect in report["defects"]:
        print(f"defect: {defect}")
    return 0 if report["sound"] else 1


# ---------------------------------------------------------------------------
#  signoff
# ---------------------------------------------------------------------------

def _whole_seconds(value: Fraction) -> int:
    """An exact rational of seconds, rounded to the nearest whole one.

    No float is constructed: the package's arithmetic is exact throughout
    (directive **D7**), and printing is no exception.
    """
    return (value.numerator + value.denominator // 2) // value.denominator


def _signoff(args: argparse.Namespace) -> int:
    """What the ledger currently covers, without running anything.

    The full command line of the ledger is ``python -m glm_universal.signoff``;
    this is the read-only summary, kept here beside the other instruments so
    that one command answers "what is checked, and how old is the check?".
    """
    tests = sgn.verify()
    instruments = chk.verify_checks()
    saving = sgn.predicted_saving()
    check_saving = chk.predicted_check_saving()
    report = {
        "schema": tests["schema"],
        "interpreter": tests["interpreter"],
        "tests": tests,
        "instruments": instruments,
        "seconds_signed_off": (saving["seconds_saved"]
                               + check_saving["seconds_saved"]),
        "seconds_to_run": (saving["seconds_to_run"]
                           + check_saving["seconds_to_run"]),
        "all_signed": tests["all_signed"] and instruments["all_signed"],
    }
    if args.json:
        print(json.dumps(report, indent=2, default=str, sort_keys=True))
        return 0 if report["all_signed"] else 1
    print(f"schema {report['schema']}, {report['interpreter']}")
    print(f"test files:  {tests['signed']} of {tests['units']} signed off")
    print(f"instruments: {instruments['signed']} of {instruments['units']} "
          f"signed off")
    for label, group in (("tests", tests), ("instruments", instruments)):
        for state in ("new", "changed", "failed"):
            if group[state]:
                print(f"  {label} {state}: {', '.join(group[state])}")
    print(f"{_whole_seconds(report['seconds_signed_off'])}s of work is covered "
          f"by a signature that still holds; "
          f"{_whole_seconds(report['seconds_to_run'])}s would have to run")
    return 0 if report["all_signed"] else 1


# ---------------------------------------------------------------------------
#  landscape
# ---------------------------------------------------------------------------

def _landscape(args: argparse.Namespace) -> int:
    """The pre-registered wobble landscape, and its measurement cache."""
    if args.write:
        path = wls.write_measurements()
        print(f"wrote {path}")
        print(f"digest {wls.module_digest()}")
        return 0
    condition = wls.state()
    report = wls.landscape_report()
    primary = report["primary"]["primary_null"]
    gate = report["gate"]
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "statistic": str(report["primary"]["statistic"]),
            "tail": str(primary["tail"]),
            "null": primary["name"],
            "score": gate["score_rounded"],
            "verdict": gate["verdict"],
            "enumerate": gate["enumerate"],
        }, indent=1, sort_keys=True))
        return 0 if condition["fresh"] else 1
    print(f"cache             {condition['verdict']}")
    print(f"statistic         S(alpha) = "
          f"{report['primary']['statistic_rounded']}")
    print(f"null              {primary['name']}")
    print(f"tail              {primary['tail']} "
          f"({primary['at_least_as_extreme']} of {primary['members']})")
    print(f"bit score         {gate['score_rounded']} "
          f"({gate['verdict']}); enumerate: {gate['enumerate']}")
    return 0 if condition["fresh"] else 1


# ---------------------------------------------------------------------------
#  deepholes
# ---------------------------------------------------------------------------

def _deepholes(args: argparse.Namespace) -> int:
    """The pre-registered deep-hole classifier, and its measurement cache.

    ``--write`` re-takes the measurement, which is a quarter of an hour of
    exact decoding; without it the stored one is read and its freshness
    reported, never silently recomputed.
    """
    if args.write:
        path = dhc.write_measurements()
        print(f"wrote {path}")
        print(f"digest {dhc.module_digest()}")
        return 0
    condition = dhc.state()
    report = dhc.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    run = report["run"]
    method = run["method"]
    gate = report["gate"]
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "types": report["table"]["size"],
            "queries": method["queries"],
            "correct": method["correct"],
            "baseline": run["baseline"]["correct"],
            "digest": run["digest"]["correct"],
            "reshuffle": run["reshuffle"]["correct"],
            "score": gate["score_rounded"],
            "sanity_holds": gate["sanity_holds"],
            "verdict": gate["verdict"],
        }, indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"types reached     {report['table']['size']} of "
          f"{report['catalogue_size']}")
    print(f"method            {method['correct']} of {method['queries']} "
          f"queries")
    print(f"vertex count      {run['baseline']['correct']} "
          f"(digest {run['digest']['correct']}, reshuffle "
          f"{run['reshuffle']['correct']})")
    print(f"sanity holds      {gate['sanity_holds']}")
    print(f"bit score         {gate['score_rounded']} "
          f"({gate['verdict']})")
    return 0


# ---------------------------------------------------------------------------
#  stray-blind
# ---------------------------------------------------------------------------

def _stray_blind(args: argparse.Namespace) -> int:
    """Lattice item 10: which pairs a distance-only reading must conflate.

    ``--write`` re-takes the census over the ladder's own ensembles (a
    quarter of an hour of exact decoding); without it the stored census is
    read and its freshness reported, never silently recomputed.
    """
    if args.write:
        path = sbl.write_measurements()
        print(f"wrote {path}")
        print(f"digest {sbl.module_digest()}")
        return 0
    condition = sbl.state()
    report = sbl.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "agree_everywhere": report["agree_everywhere"],
            "common_radius_everywhere": report["common_radius_everywhere"],
            "rows": [{"starts": row["starts"],
                      "radius": str(row["radius"]),
                      "predicted": [list(pair) for pair in row["predicted"]],
                      "measured": [list(pair) for pair in row["measured"]],
                      "stray_free": list(row["stray_free"])}
                     for row in report["rows"]],
        }, indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"theorem           {report['lean']}")
    print(f"one radius        {report['common_radius_everywhere']}")
    print(f"predicted = measured at every size: {report['agree_everywhere']}")
    for row in report["rows"]:
        pairs = ", ".join("/".join(pair) for pair in row["measured"]) or "none"
        print(f"  {row['starts']:>4} starts   radius {row['radius']}   "
              f"conflated {pairs}   stray-free "
              f"{', '.join(row['stray_free']) or 'none'}")
    return 0


# ---------------------------------------------------------------------------
#  share-ensemble / share-separation
# ---------------------------------------------------------------------------

def _share_ensemble(args: argparse.Namespace) -> int:
    """Lattice item 6: the ladder's ensembles extended to 30720 starts.

    ``--write`` re-takes them (614,400 exact decodes, on every core); without
    it the stored ensembles' freshness is reported, never recomputed.
    """
    if args.write:
        path = shens.write_measurements(jobs=args.jobs)
        print(f"wrote {path}")
        print(f"digest {shens.module_digest()}")
        return 0
    condition = shens.state()
    print(f"cache             {condition['verdict']}")
    print(f"sizes             {', '.join(str(n) for n in shens.SIZES)}")
    return 0 if condition["fresh"] else 1


def _share_separation(args: argparse.Namespace) -> int:
    """Lattice item 6: the separation criterion for the share-carrying rungs,
    read off the stored ensembles."""
    report = shsep.share_separation_report()
    if not report["available"]:
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps({
            "marks": report["marks"], "marks_met": report["marks_met"],
            "best_share_cell": {k: str(v) for k, v in
                                report["best_share_cell"].items()},
            "first_below_one": (None if report["first_below_one"] is None
                                else {k: str(v) for k, v in
                                      report["first_below_one"].items()}),
            "cells": [{"layer": c["layer"], "starts": c["starts"],
                       "q0": c["q0"], "spread": str(c["spread"]),
                       "separation": str(c["separation"]),
                       "ratio": None if c["ratio"] is None else str(c["ratio"]),
                       "locally_certified": c["locally_certified"]}
                      for c in report["cells"]],
        }, indent=1, sort_keys=True))
        return 0
    print(f"theorem           {report['lean']}")
    print(f"reproduced        {report['reproduced_cells']} of "
          f"{report['ladder_cells']} ladder cells")
    print(f"bound holds       {report['bound_holds']} of "
          f"{report['bound_instances']}")
    for c in report["cells"]:
        ratio = "n/a" if c["ratio"] is None else esc.rounded(c["ratio"], 4)
        print(f"  {c['layer']:<9}{c['starts']:>6}  Q0 {c['q0']:>2}/{c['gate']}"
              f"  W {esc.rounded(c['spread'], 4)}"
              f"  B {esc.rounded(c['separation'], 4)}  rho {ratio}"
              f"  per-hole {c['locally_certified']}/{c['gate']}")
    print("marks             " + ", ".join(
        f"{k} {'met' if v else 'missed'}" for k, v in report["marks"].items()))
    return 0


# ---------------------------------------------------------------------------
#  configuration-reading
# ---------------------------------------------------------------------------

def _configuration_reading(args: argparse.Namespace) -> int:
    """Lattice item 6, the 28-vertex pair: the configuration reading ``L5``,
    read off the stored ensembles (Phase 122)."""
    report = confr.configuration_report()
    if not report["available"]:
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps({
            "marks": report["marks"], "marks_met": report["marks_met"],
            "first_below_one": report["first_below_one"],
            "cells": [{"starts": c["starts"], "q0": c["q0"],
                       "spread": str(c["spread"]),
                       "separation": str(c["separation"]),
                       "closest_pair": list(c["closest_pair"] or ()),
                       "ratio": None if c["ratio"] is None else str(c["ratio"]),
                       "locally_certified": c["locally_certified"],
                       "pair_distance": str(c["pair_distance"])}
                      for c in report["cells"]],
        }, indent=1, sort_keys=True))
        return 0
    print(f"theorem           {report['lean']}")
    print(f"control           {report['control_holds']} of "
          f"{len(report['control'])} (hole, seed) diagrams read as declared")
    print(f"bound holds       {report['bound_holds']} of "
          f"{report['bound_instances']}")
    closest = report["uniform_closest"]
    print(f"uniform limit     closest {closest['pair'][0]}/{closest['pair'][1]} "
          f"at {closest['distance']}; 28-vertex pair at "
          f"{report['uniform_pair']['distance']}")
    for c in report["cells"]:
        ratio = "n/a" if c["ratio"] is None else esc.rounded(c["ratio"], 4)
        print(f"  L5 {c['starts']:>6}  Q0 {c['q0']:>2}/{c['gate']}"
              f"  W {esc.rounded(c['spread'], 4)}"
              f"  B {esc.rounded(c['separation'], 4)}  rho {ratio}"
              f"  per-hole {c['locally_certified']}/{c['gate']}"
              f"  E6^4/D6^4 {esc.rounded(c['pair_distance'], 4)}")
    print("marks             " + ", ".join(
        f"{k} {'met' if v else 'missed'}" for k, v in report["marks"].items()))
    return 0


# ---------------------------------------------------------------------------
#  escalation
# ---------------------------------------------------------------------------

def _escalation(args: argparse.Namespace) -> int:
    """The deep-hole ladder, and its measurement cache.

    ``--write`` re-takes the measurement, which is a quarter of an hour of
    exact decoding; without it the stored one is read and its freshness
    reported, never silently recomputed.
    """
    if args.write:
        path = esc.write_measurements()
        print(f"wrote {path}")
        print(f"digest {esc.module_digest()}")
        return 0
    condition = esc.state()
    report = esc.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    tree = report["decision"]
    best = tree["best"]
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "verdict": tree["verdict"],
            "reproduces": tree["reproduces"],
            "gate": tree["gate"],
            "best_layer": best["layer"],
            "best_starts": best["starts"],
            "best_q0": best["q0"],
            "cells": [{"layer": cell["layer"], "starts": cell["starts"],
                       "q0": cell["q0"],
                       "ratio": (esc.rounded(cell["ratio"], 4)
                                 if cell["ratio"] is not None else None)}
                      for cell in report["cells"]],
        }, indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"verdict           {tree['verdict']}")
    print(f"bottom rung       {tree['bottom']['q0']} of {tree['gate']} "
          f"(reproduces the first round: {tree['reproduces']})")
    for cell in report["cells"]:
        ratio = (esc.rounded(cell["ratio"], 4)
                 if cell["ratio"] is not None else "n/a")
        print(f"  {cell['layer']:<9} {cell['starts']:>4} starts   "
              f"Q0 {cell['q0']:>2} of {cell['gate']:<2}  rho {ratio}")
    print(f"best cell         {best['layer']} at {best['starts']} starts, "
          f"Q0 {best['q0']} of {tree['gate']}")
    return 0


# ---------------------------------------------------------------------------
#  failures
# ---------------------------------------------------------------------------

def _failures(args: argparse.Namespace) -> int:
    """The four failures of the escalated reading, and the stalled ratio.

    ``--write`` re-takes the measurement, which runs every declared ensemble
    once; without it the stored one is read and its freshness reported.
    """
    if args.write:
        path = dhf.write_measurements()
        print(f"wrote {path}")
        print(f"digest {dhf.module_digest()}")
        return 0
    condition = dhf.state()
    report = dhf.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    check = report["reproduction"]
    spread = report["spread"]
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "reproduces": check["reproduces"],
            "correct": check["correct"],
            "queries": check["queries"],
            "counts": dict(report["counts"]),
            "worst_type": spread["worst_type"],
            "rho_seed": dhf.rounded(spread["rho_seed"], 4),
            "rho_all": dhf.rounded(spread["rho_all"], 4),
            "same_mechanism": report["same_mechanism"],
            "best_deletion": dhf.rounded(
                report["leave_out"]["best_two"]["ratio"], 4),
        }, indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"reproduces        {check['correct']} of {check['queries']} "
          f"({check['reproduces']})")
    for row in report["failures"]:
        print(f"  {row['query']:<28} truth {row['truth']:<10} named "
              f"{str(row['named']):<10} rank {row['own_rank']}  margin "
              f"{dhf.rounded(row['margin'], 4)}")
    print(f"worst spread      {spread['worst_type']} at "
          f"{dhf.rounded(spread['worst_spread'], 4)}")
    print(f"rho               {dhf.rounded(spread['rho_seed'], 4)} (seed), "
          f"{dhf.rounded(spread['rho_all'], 4)} (all perturbations)")
    print(f"same mechanism    {report['same_mechanism']}")
    return 0


# ---------------------------------------------------------------------------
#  the lattice round (Phase 123)
# ---------------------------------------------------------------------------

def _plain(value: object) -> object:
    """Fractions as strings, so a report prints as JSON."""
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    return value


def _hole_census(args: argparse.Namespace) -> int:
    """All 23 Niemeier types: the census, the control and the L5 cells.

    ``--write`` re-takes the census and the ensembles (long); without it the
    stored one is read and its freshness reported.
    """
    if args.write:
        path = hcs.write_measurements(jobs=args.jobs)
        print(f"wrote {path}")
        print(f"digest {hcs.module_digest()}")
        return 0
    condition = hcs.state()
    report = ltc.hole_census_report()
    if not report["available"]:
        print(f"cache             {condition['verdict']}")
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain({
            "cache": condition["verdict"],
            "types_reached": report["types_reached"],
            "catalogue": report["catalogue"],
            "by_stage": report["by_stage"],
            "unreached": report["unreached"],
            "control_holds": report["control_holds"],
            "cells": [{k: c[k] for k in ("starts", "q0", "gate", "ratio",
                                          "locally_certified")}
                      for c in report["cells"]],
            "marks": report["marks"],
        }), indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"types reached     {report['types_reached']} of "
          f"{report['catalogue']}  by stage {report['by_stage']}")
    print(f"control           {report['control_holds']} of "
          f"{len(report['control'])} hold")
    for c in report["cells"]:
        print(f"  n={c['starts']:<5} Q0 {c['q0']}/{c['gate']}  ratio "
              f"{c['ratio']}  per-hole {c['locally_certified']}")
    print(f"marks             {report['marks']}")
    return 0


def _patience_census(args: argparse.Namespace) -> int:
    """The post-hoc follow-up of the hole census (Phase 123): the three
    centres the census left uncertified, re-read with a longer patience.

    ``--write`` re-takes it (long); without it the stored one is read.
    """
    if args.write:
        path = pcs.write_measurements(jobs=args.jobs)
        print(f"wrote {path}")
        print(f"digest {pcs.module_digest()}")
        return 0
    condition = pcs.state()
    report = ltc.hole_census_report()
    post_hoc = report.get("post_hoc", {}) if report["available"] else {}
    if not post_hoc.get("available"):
        print(f"cache             {condition['verdict']}")
        print(post_hoc.get("reason", report.get("reason", "")))
        return 1
    top = post_hoc["cells"][-1]
    if args.json:
        print(json.dumps(_plain({
            "cache": condition["verdict"],
            "probes": post_hoc["probes"], "patience": post_hoc["patience"],
            "entries": [{k: e[k] for k in ("type", "certified", "vertex_count",
                                           "starts_run")}
                        for e in post_hoc["entries"]],
            "types_reached": post_hoc["types_reached"],
            "control_holds": post_hoc["control_holds"],
            "top": {k: top[k] for k in ("starts", "q0", "gate", "ratio",
                                        "locally_certified")},
            "marks": post_hoc["marks"],
        }), indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}  (post hoc)")
    print(f"probes, patience  {post_hoc['probes']}, {post_hoc['patience']}")
    for e in post_hoc["entries"]:
        print(f"  {e['type']}: certified {e['certified']}, "
              f"{e['vertex_count']} vertices after {e['starts_run']} starts")
    print(f"types reached     {post_hoc['types_reached']}")
    print(f"control           {post_hoc['control_holds']} of "
          f"{len(post_hoc['control'])} hold")
    print(f"at {top['starts']} starts  Q0 {top['q0']}/{top['gate']}  ratio "
          f"{top['ratio']}  per-hole {top['locally_certified']}")
    return 0


def _probe_budget(args: argparse.Namespace) -> int:
    """The certifying reading's stopping rule (Phase 124): no barren stop and
    a proved budget, on the 23 references and the held-out walks."""
    if args.write:
        path = prb.write_measurements(jobs=args.jobs)
        print(f"wrote {path}")
        print(f"digest {prb.module_digest()}")
        return 0
    condition = prb.state()
    report = prb.probe_budget_report()
    if not report["available"]:
        print(f"cache             {condition['verdict']}")
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain({k: v for k, v in report.items()
                                 if k not in ("references", "shares")}),
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"budget            {report['budget']} starts, no barren stop")
    print(f"shares            k * min share >= 1/2 at every hole and seed: "
          f"{report['shares']['holds']} (least {report['shares']['least']})")
    print(f"references        {report['references_certified']} of "
          f"{len(report['references'])} certified as recorded")
    print(f"held-out walks    {report['reached']} of {report['walks']} reach "
          f"a deep hole; the rule certifies {report['rule_certified']}, the "
          f"census convention {report['census_certified']}")
    print(f"starts            median {report['median_starts']}, max "
          f"{report['max_starts']}")
    print(f"marks             {report['marks']}")
    return 0


def _ops_ladder(args: argparse.Namespace) -> int:
    """The operations ladder and GLM-BAT (Phase 125): the declared battery,
    the marks, hypothesis H, and the post-hoc agreement of the two
    interpreters."""
    from .reasoning import operations as ops
    report = ops.operations_report(scripts=not args.fast)
    agreement = ops.interpreter_agreement() if args.agreement else None
    if args.json:
        out = {"marks": report["marks"], "hypothesis_H":
               report["hypothesis_H"], "certificates": report["certificates"],
               "projection": {k: v for k, v in
                              report["ladder"]["projection"].items()
                              if k != "inverted"},
               "carrier": report["ladder"]["carrier"]}
        if agreement is not None:
            out["agreement"] = agreement
        print(json.dumps(_plain(out), indent=1, sort_keys=True))
        return 0
    lad, mac, eng, que = (report["ladder"], report["machine"],
                          report["english"], report["questions"])
    note, car, proj = lad["note"], lad["carrier"], lad["projection"]
    print(f"register          {note['terms']} terms (the note holds "
          f"{note['terms_in_note']}), {len(note['layering_violations'])} "
          f"layering violations, {len(note['ungrounded'])} ungrounded, "
          f"{len(note['idle_primitives'])} idle primitives")
    print(f"carrier           {car['round_trips']} round trips, "
          f"{car['distinct']} distinct; {car['distinct_ground_sets']} "
          f"distinct ground sets")
    print(f"machine battery   {mac['as_declared']} of {mac['runs']} as "
          f"declared, {mac['wrong']} wrong")
    print(f"language          {eng['read_back']} of {eng['lines_said']} lines "
          f"read back; {eng['programs_as_declared']} of 6 English programs")
    print(f"questions         {que['as_declared']} of {que['questions']} as "
          f"declared, {que['wrong']} wrong")
    c = report["certificates"]
    print(f"column 3          {c['verified']} of {c['scripts']} scripts "
          f"verify; {c['rejected']} of {c['mutations']} mutations rejected")
    print(f"relations         {lad['relations']}")
    print(f"cross-overs       {sum(r['resolves'] for r in lad['crossovers'])} "
          f"of {len(lad['crossovers'])} resolve")
    print(f"hypothesis H      {proj['monotone']} of {proj['edges']} edges "
          f"monotone ({proj['share']}, threshold {proj['threshold']}): "
          f"{'holds' if proj['holds'] else 'missed'}")
    if agreement is not None:
        print(f"agreement         {agreement['agree']} of "
              f"{agreement['programs'] - agreement['undecided']} decided "
              f"generated programs ({agreement['halted']} halted, "
              f"{agreement['never']} never, {agreement['undecided']} "
              f"undecided); {agreement['lines_read_back']} of "
              f"{agreement['lines']} lines read back")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _inert_counter(args: argparse.Namespace) -> int:
    """Inert variables (Phase 126): the battery, the questions, column 3, the
    non-interference on Phase 125 and the soundness control."""
    from .reasoning import inert_counter as ic
    report = ic.inert_counter_report()
    if args.json:
        out = {k: v for k, v in report.items()
               if k not in ("battery", "questions")}
        print(json.dumps(_plain(out), indent=1, sort_keys=True))
        return 0
    bat, que, cer = report["battery"], report["questions"], report["certificates"]
    ni, snd = report["noninterference"], report["soundness"]
    for row in bat["rows"]:
        print(f"{row['id']:<4} {'as declared' if row['as_declared'] else 'WRONG':<12}"
              f" {row['got']}")
    print(f"battery           {bat['programs'] - bat['wrong']} of "
          f"{bat['programs']} as declared")
    print(f"questions         {que['questions'] - que['wrong']} of "
          f"{que['questions']} as declared")
    print(f"column 3          {cer['verified']} of {cer['scripts']} scripts "
          f"verify; {cer['rejected']} of {cer['mutations']} mutations rejected")
    print(f"phase 125         {ni['runs'] - ni['machine_wrong']} of "
          f"{ni['runs']} runs, {ni['questions'] - ni['questions_wrong']} of "
          f"{ni['questions']} questions, {ni['english']} of 6 English "
          f"programs; generated: {ni['generated_kept']} kept, "
          f"{ni['generated_changed']} changed, "
          f"{ni['generated_newly_certified']} newly certified, "
          f"{ni['generated_still_undecided']} still undecided")
    print(f"soundness         {len(snd['certified'])} certified, "
          f"{len(snd['halted_within_long_budget'])} halt within "
          f"{ic.LONG_BUDGET} steps; N3 halts after {snd['n3_steps']} steps "
          f"and is {'refused' if snd['n3_refused'] else 'NOT refused'}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _shortest_tag(args: argparse.Namespace) -> int:
    """The shortest tag (Phase 135): the proved floors, the census of the
    constructions, and the search on the gap of
    ``studies/SHORTEST_TAG_STUDY.md``."""
    from .reasoning import shortest_tag as stg
    report = stg.shortest_tag_report(moves=args.moves)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    s2, s3, s4, s5 = (report[k] for k in ("S2", "S3", "S4", "S5"))
    print(f"floor, any tag    D=1: {report['floor_general'][1]}, "
          f"D=3: {report['floor_general'][3]}, D=5: {report['floor_general'][5]} bits")
    print(f"floor, built on 7 D=1: {report['floor_built'][1]}, "
          f"D=3: {report['floor_built'][3]}, D=5: {report['floor_built'][5]} bits")
    print(f"constructions     least octad weight {s2['min_weight']} at "
          f"{s2['lengths']} bits")
    print(f"7-bit kernel      {s3['kernel']} codewords, {s3['kernel_octads']} "
          f"octads, at most {s3['most_avoiding_one_coordinate']} avoid a "
          f"coordinate (cap 24)")
    print(f"7-bit values      {s4['values']} of 127 taken by octads, "
          f"multiplicities {s4['multiplicities']}")
    for key, v in s5["control"].items():
        print(f"control {key:<9} found by {v['found']} of {v['of']} seeds, "
              f"ranks {v['ranks']}")
    for key, v in s5["gap"].items():
        print(f"gap     {key:<9} least deficit {v}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _connected_two(args: argparse.Namespace) -> int:
    """The second connected-machine round (Phase 136): the wiring census, the
    stream tools against independent references, non-interference, the
    phrased and tool batteries -- the marks of
    ``studies/CONNECTED_MACHINE_TWO_STUDY.md``."""
    from .evaluation import connected_two_cases as c2
    report = c2.measure()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    m = report["marks"]
    w = m["W1"]["census"]
    print(f"W1 wiring         {w['reached']} of {w['reasoning']} reasoning "
          f"modules reached, {len(w['declared'])} declared, undeclared "
          f"{w['undeclared']}, stale {w['stale_declarations']}")
    print(f"W2 Lean           {m['W2']['file']}: missing {m['W2']['missing']}, "
          f"sorry {m['W2']['sorry']}")
    print(f"W3 cf             {m['W3']['surds_agree']} of {m['W3']['surds']} "
          f"surds agree; pi {m['W3']['pi']}, e {m['W3']['e']}, "
          f"phi {m['W3']['phi']}")
    print(f"W4 mobius         {m['W4']['agree']} of {m['W4']['cases']} agree "
          f"with the quadratic recurrence, {m['W4']['direct_agree']} with "
          "the direct expansion")
    for r in m["W5"]["rows"]:
        print(f"W5 rational       {r['text']}: {r['emitted']} term(s) "
              f"emitted, sound {r['sound']}, complete {r['complete']}")
    print(f"W6 interference   {len(m['W6']['moved'])} of "
          f"{m['W6']['declared_texts']} declared texts change verdict with "
          f"the openings switched off ({m['W6']['matched']} match an "
          f"opening; the {m['W6'].get('exempt', 0)} cases written for the "
          f"Phase 186 openings exempt, "
          f"{m['W6'].get('exempt', 0) - m['W6'].get('exempt_unread', 0)} "
          "of them read by one)")
    print(f"W7 phrased        {m['W7']['as_declared']} of "
          f"{m['W7']['questions']} as declared ({m['W7']['answered']} "
          "answered)")
    print(f"W8 tools          {m['W8']['tool_as_declared']} of "
          f"{m['W8']['tool_cases']} as declared; gate certificate equals "
          f"search on {m['W8']['gate_agree']} of {m['W8']['gate_pairs']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _elliptic_certificates(args: argparse.Namespace) -> int:
    """The elliptic-curve round (Phase 141): primes neither ``p - 1`` nor
    ``p + 1`` reaches, certified by an elliptic-curve chain -- the marks of
    ``studies/ELLIPTIC_CERTIFICATE_STUDY.md``."""
    from .evaluation import elliptic_certificate_cases as ecc
    report = ecc.measure(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    m = report["marks"]
    print(f"E1 Lean           {m['E1']['file']}: missing {m['E1']['missing']}, "
          f"sorry {m['E1']['sorry']}")
    e2 = m["E2"]
    print(f"E2 held out       {e2['numbers']} numbers, {len(e2['wrong'])} wrong; "
          f"{e2['certified_now']} of the {e2['phase140_refused_primes']} primes "
          f"Phase 140 refused are now certified; the router agrees on "
          f"{e2['routed_agree']} of {e2['numbers']}")
    for r in e2["rows"]:
        print(f"   {r['id']} {r['n']:>20}  want {r['want']:<9}  140 "
              f"{r['phase140']:<9} ({r['seconds_140']} s)  141 "
              f"{r['phase141']:<9} ({r['seconds_141']} s)  routed "
              f"{r['routed']:<9}  {r['kind'] or '-':<11} "
              f"{r['entries']} entries, {r['elliptic_entries']} elliptic")
    e3 = m["E3"]
    if e3.get("skipped"):
        print("E3 column 3       skipped (--no-scripts)")
    else:
        print(f"E3 column 3       {e3['verified']} of {e3['chains']} chains "
              f"verified; {e3['caught']} of {e3['mutants']} mutants caught; "
              f"tampered certificates caught by the gate {e3['gate_caught']} "
              f"and the script {e3['script_caught']} of {e3['tampered']}")
    print(f"E4 control        {len(m['E4']['moved'])} of {m['E4']['questions']} "
          f"Phase 139 and Phase 140 cases moved: {m['E4']['moved']}")
    print(f"E5 kernel         the {m['E5']['entries']}-entry {m['E5']['kind']} "
          f"certificate for {m['E5']['id']} is the Lean instance "
          f"{m['E5']['theorem']}: {m['E5']['in_lean']}")
    print(f"E6 interference   {len(m['E6']['changed'])} of {m['E6']['numbers']} "
          f"certified numbers changed; {len(m['E6']['moved'])} of "
          f"{m['E6']['corpus']} stepwise cases moved")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _pocklington_certificates(args: argparse.Namespace) -> int:
    """The Pocklington round (Phase 140): primes whose ``p - 1`` will not
    split completely, certified from a partial factorisation -- the marks of
    ``studies/POCKLINGTON_CERTIFICATE_STUDY.md``."""
    from .evaluation import pocklington_certificate_cases as pkc
    report = pkc.measure(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    m = report["marks"]
    print(f"Q1 Lean           {m['Q1']['file']}: missing {m['Q1']['missing']}, "
          f"sorry {m['Q1']['sorry']}")
    q2 = m["Q2"]
    print(f"Q2 held out       {q2['numbers']} numbers, {len(q2['wrong'])} wrong; "
          f"{q2['certified_now']} of the {q2['phase139_refused_primes']} primes "
          f"Phase 139 refused are now certified; the router agrees on "
          f"{q2['routed_agree']} of {q2['numbers']} (N+1 off, as registered; "
          f"with N+1, post hoc: {q2['with_lucas_certified']} of "
          f"{q2['phase139_refused_primes']})")
    for r in q2["rows"]:
        print(f"   {r['id']} {r['n']:>8}  want {r['want']:<9}  139 "
              f"{r['phase139']:<9}  140 {r['phase140']:<9}  routed "
              f"{r['routed']:<9}  N+1 {r['with_lucas']:<9} "
              f"{r['kind'] or '-':<11} {r['seconds']} s")
    q3 = m["Q3"]
    if q3.get("skipped"):
        print("Q3 column 3       skipped (--no-scripts)")
    else:
        print(f"Q3 column 3       {q3['verified']} of {q3['chains']} chains "
              f"verified; {q3['caught']} of {q3['mutants']} mutants caught; "
              f"tampered certificates caught by the gate {q3['gate_caught']} "
              f"and the script {q3['script_caught']} of {q3['tampered']}")
    print(f"Q4 control        off: {len(m['Q4']['moved_off'])} of "
          f"{m['Q4']['questions']} Phase 139 questions moved; on: "
          f"{m['Q4']['moved_on']}")
    print(f"Q5 kernel         the {m['Q5']['entries']}-entry "
          f"{m['Q5']['kind']} certificate for 2^521-1 is the Lean instance: "
          f"{m['Q5']['in_lean']}; the {m['Q5']['entries_b']}-entry "
          f"{m['Q5']['kind_b']} certificate for 33!-1 is the Lean instance: "
          f"{m['Q5']['in_lean_b']}")
    print(f"Q6 interference   {len(m['Q6']['changed'])} of {m['Q6']['numbers']} "
          f"certified numbers changed; {len(m['Q6']['moved'])} of "
          f"{m['Q6']['corpus']} stepwise cases moved")
    q7 = m["Q7"]
    print(f"Q7 held out B     {q7['numbers']} numbers, {len(q7['wrong'])} wrong; "
          f"{q7['certified']} of {q7['primes']} primes certified "
          f"({q7['certified_without']} without N+1); the router agrees on "
          f"{q7['routed_agree']} of {q7['numbers']}")
    for r in q7["rows"]:
        print(f"   {r['id']} {r['n']:>10}  want {r['want']:<9}  without "
              f"{r['without']:<9}  140 {r['phase140']:<9}  routed "
              f"{r['routed']:<9}  {r['kind'] or '-':<11} {r['seconds']} s")
    for r in report["known"]:
        print(f"Q8 known (seen)   {r['n']:>9}  {r['got']:<9}  "
              f"{r['kind'] or '-':<11} {r['seconds']} s")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _primality_certificates(args: argparse.Namespace) -> int:
    """The primality-certificate round (Phase 139): the ``prime`` step past
    10^12 by checked certificates -- the marks of
    ``studies/PRIMALITY_CERTIFICATE_STUDY.md``."""
    from .evaluation import primality_certificate_cases as pcc
    report = pcc.measure(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    m = report["marks"]
    print(f"P1 Lean           {m['P1']['file']}: missing {m['P1']['missing']}, "
          f"sorry {m['P1']['sorry']}")
    print(f"P2 held out       {m['P2']['as_expected']} of "
          f"{m['P2']['questions']} as expected, {len(m['P2']['wrong'])} wrong")
    p3 = m["P3"]
    if p3.get("skipped"):
        print("P3 column 3       skipped (--no-scripts)")
    else:
        print(f"P3 column 3       {p3['verified']} of {p3['chains']} chains "
              f"verified; {p3['caught']} of {p3['mutants']} mutants caught; "
              f"tampered certificates caught by the gate {p3['gate_caught']} "
              f"and the script {p3['script_caught']} of {p3['tampered']}")
    print(f"P4 agreement      {m['P4']['numbers'] - len(m['P4']['disagree'])} "
          f"of {m['P4']['numbers']} numbers above 10^12 agree with trial "
          f"division ({m['P4']['primes']} primes)")
    print(f"P5 interference   {len(m['P5']['moved'])} of {m['P5']['corpus']} "
          "stepwise cases moved")
    print(f"P6 scale          {m['P6']['certified']} of {m['P6']['cases']} "
          f"certified, {m['P6']['refused']} refused by the work budget, "
          f"{len(m['P6']['wrong'])} wrong")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _tool_verdicts(args: argparse.Namespace) -> int:
    """The tool-verdicts round (Phase 138): a tool's yes/no answer as a
    planner step, conditionals, the unrolled search, the Farey certificate --
    the marks of ``studies/TOOL_VERDICTS_STUDY.md``."""
    from .evaluation import tool_verdicts_cases as tvd
    report = tvd.measure(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    m = report["marks"]
    print(f"T1 Lean           {m['T1']['file']}: missing {m['T1']['missing']}, "
          f"sorry {m['T1']['sorry']}")
    print(f"T2 verdicts       {m['T2']['as_expected']} of "
          f"{m['T2']['questions']} held-out questions as expected")
    t3 = m["T3"]
    if t3.get("skipped"):
        print("T3 column 3       skipped (--no-scripts)")
    else:
        print(f"T3 column 3       {t3['verified']} of {t3['chains']} chains "
              f"verified; {t3['caught']} of {t3['mutants']} mutants caught")
    print(f"T4 rewordings     {m['T4']['right']} of {m['T4']['questions']} "
          f"right, {m['T4']['read']} read, {len(m['T4']['wrong'])} wrong; "
          f"Phase 137 misses now right {m['T4']['phase137_now_right']} of "
          f"{m['T4']['phase137_misses']}")
    print(f"T5 interference   {len(m['T5']['matched'])} of "
          f"{m['T5']['declared_texts']} declared texts read; "
          f"{len(m['T5']['moved'])} of {m['T5']['corpus']} stepwise cases "
          "moved")
    print(f"T6 certificate    {m['T6']['grid_agree']} of {m['T6']['grid']} "
          f"grid cases agree with the exhaustive search; "
          f"{m['T6']['large_certified']} of {m['T6']['large']} bounds up to "
          "10^60 certified")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _tool_values(args: argparse.Namespace) -> int:
    """The tool-values round (Phase 137): a tool's number composed by the
    stepwise planner, the convergent and best-approximation tools against
    independent references, non-interference, the held-out rewordings -- the
    marks of ``studies/TOOL_VALUES_STUDY.md``."""
    from .evaluation import tool_values_cases as tvc
    report = tvc.measure(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    m = report["marks"]
    print(f"V1 Lean           {m['V1']['file']}: missing {m['V1']['missing']}, "
          f"sorry {m['V1']['sorry']}")
    print(f"V2 composed       {m['V2']['as_declared']} of "
          f"{m['V2']['questions']} as declared ({m['V2']['answered']} "
          "answered)")
    v3 = m["V3"]
    if v3.get("skipped"):
        print("V3 column 3       skipped (--no-scripts)")
    else:
        print(f"V3 column 3       {v3['verified']} of {v3['chains']} chains "
              f"verified; {v3['caught']} of {v3['mutants']} mutants caught")
    print(f"V4 convergents    {m['V4']['surd_agree']} of "
          f"{m['V4']['surd_cases']} surd cases and {m['V4']['pi_agree']} of "
          f"{m['V4']['pi_cases']} pi cases agree with the references")
    print(f"V5 nearest        {m['V5']['agree']} of {m['V5']['cases']} agree "
          "with the exhaustive search")
    print(f"V6 interference   {m['V6']['matched']} of "
          f"{m['V6']['declared_texts']} declared texts read; "
          f"{len(m['V6']['moved'])} of {m['V6']['corpus']} stepwise cases "
          "moved")
    print(f"V7 single         {m['V7']['as_declared']} of "
          f"{m['V7']['questions']} as declared")
    print(f"V8 held out       {m['V8']['read']} of {m['V8']['questions']} "
          f"read, {m['V8']['right']} right, {len(m['V8']['wrong'])} wrong; "
          f"{m['V8']['rederived']} of {m['V8']['corrected']} corrected "
          "sheet values re-derived")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _protected_tag(args: argparse.Namespace) -> int:
    """The protected tag and the carrier read (Phase 134): the tied battery
    through the eleven- and fifteen-bit tags, the seven-bit control, three
    flips past the radius, heavy corruption, and the marks of
    ``studies/PROTECTED_TAG_STUDY.md``."""
    from .reasoning import carrier_read as crd
    report = crd.protected_tag_report()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    p2, p3, p4, p5, p6 = (report[k] for k in ("P2", "P3", "P4", "P5", "P6"))
    print(f"octad tag weight  least {p2['min_weight_7']} (7 bits), "
          f"{p2['min_weight_11']} (11 bits), {p2['min_weight_15']} (15 bits)")
    for key, label in (("tag15_radius2", "15-bit, radius 2"),
                       ("tag11_radius1", "11-bit, radius 1")):
        t = p3[key]
        print(f"{label:<18}{t['resolved']} of {p3['reads']} tied reads "
              f"resolved, {t['wrong']} wrong")
    t = p4["tag7_one_flip"]
    print(f"7-bit, one flip   {t['wrong']} wrong, {t['contradicted']} "
          f"contradicted")
    for key in ("radius2", "radius1"):
        t, h = p5[key], p5["post_hoc_consecutive"][key]
        print(f"3 flips, {key:<9}{t['wrong']} wrong as declared; "
              f"{h['wrong']} wrong with consecutive flips (post hoc)")
    print(f"heavy, 5-7 flips  decoder alone {p6['wrong_decoder_alone']} "
          f"wrong; intact 7-bit tag {p6['wrong_tag7_intact']}; 15-bit tag "
          f"{p6['wrong_tag15_radius2']}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _designed_substrate(args: argparse.Namespace) -> int:
    """The designed substrate, brought in (Phase 133): the sender-tag and
    soft-certificate fork stages, the designed alternatives, the floor and
    the marks of ``studies/DESIGNED_SUBSTRATE_STUDY.md``."""
    from .reasoning import designed_substrate as dsub
    report = dsub.designed_substrate_report()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    s2, s4, s5 = report["S2"], report["S4"], report["S5"]
    bad = s2["corrupted_tag"]
    print(f"sender tag        {s2['resolved']} of {s2['reads']} weight-4 reads "
          f"resolved, {s2['wrong']} wrong ({s2['tag_bits_per_carrier']} bits "
          f"per carrier; the hard word alone resolves "
          f"{s2['hard_word_alone_resolved']})")
    print(f"corrupted tag     {bad['contradicted']} contradicted, "
          f"{bad['wrong']} wrong")
    print(f"soft, K4b         {s4['resolved']} of {s4['reads']} resolved, "
          f"{s4['contradicted']} refused (truth within radius on "
          f"{s4['truth_within_radius']})")
    print(f"soft, gentle G    {s5['resolved']} of {s5['reads']} resolved, "
          f"{s5['wrong']} wrong")
    for row in report["S6"]["rows"]:
        print(f"extension {row['lambda']:<5}   {row['silent']} silent "
              f"weight-4 miscorrections")
    print(f"GLM code          {report['S6']['golay']['silent']} silent")
    s7 = report["S7"]
    print(f"floor             {s7['received_at_distance_four']} received "
          f"words at distance 4 (floor {s7['floor']}); snap on the probe "
          f"{s7['snap_right']} (declared {s7['one_sixth']})")
    print(f"marks             {report['marks']}")
    return 0 if not report["not_met"] else 1


def _affine_output(args: argparse.Namespace) -> int:
    """Passes that print a counter, long output and the diagnosis of a
    refusal (Phase 132): the batteries, the questions, column 3, the
    non-interference and the soundness control."""
    from .reasoning import affine_output as ao
    report = ao.affine_output_report()
    if args.json:
        out = {k: v for k, v in report.items()
               if k not in ("battery", "questions")}
        print(json.dumps(_plain(out), indent=1, sort_keys=True))
        return 0
    for row in report["battery"]["rows"]:
        print(f"{row['id']:<4} {'as declared' if row['as_declared'] else 'WRONG'}"
              f"  {row['got']}")
    for row in report["diagnosis"]["rows"]:
        print(f"{row['id']:<4} {'as declared' if row['as_declared'] else 'WRONG'}"
              f"  {row['got']}")
    que, cer = report["questions"], report["certificates"]
    print(f"questions         {que['questions'] - que['wrong']} of "
          f"{que['questions']} as declared; missed {que['missed']}")
    print(f"NRCI (diagnosis)  {report['diagnosis']['nrci']}")
    print(f"closed forms      {report['prediction']['held']} of "
          f"{report['prediction']['variables']} predict the next visits")
    print(f"column 3          {cer['verified']} of {cer['scripts']} verify; "
          f"{cer['rejected']} of {cer['mutations']} mutations rejected; "
          f"P2 script {cer['p2_script_bytes']} bytes (claim "
          f"{cer['p2_claim_bytes']}, checker {cer['checker_bytes']})")
    ni, snd = report["noninterference"], report["soundness"]
    print(f"non-interference  battery {ni['battery_kept']}/{ni['battery_total']}"
          f", questions {ni['questions_kept']}/{ni['questions_total']}, "
          f"generated {ni['generated_kept']}/300")
    print(f"soundness         {len(snd['halts_agree'])} halts agree, "
          f"{len(snd['halts_disagree'])} disagree; controls {snd['controls']}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _quadratic_lasso(args: argparse.Namespace) -> int:
    """Quadratic lassos (Phase 142): accumulators and the first change of a
    quadratic comparison; the battery, the questions, column 3, the
    non-interference, the soundness control and the exhaustive first-change
    check."""
    from .reasoning import quadratic_lasso as ql
    report = ql.quadratic_lasso_report()
    if args.json:
        out = {k: v for k, v in report.items()
               if k not in ("battery", "questions")}
        print(json.dumps(_plain(out), indent=1, sort_keys=True))
        return 0
    for row in report["battery"]["rows"]:
        print(f"{row['id']:<4} {'as declared' if row['as_declared'] else 'WRONG'}"
              f"  {row['got']}")
    que, cer = report["questions"], report["certificates"]
    print(f"questions         {que['questions'] - que['wrong']} of "
          f"{que['questions']} as declared; missed {que['missed']}")
    print(f"column 3          {cer['verified']} of {cer['scripts']} verify; "
          f"{cer['rejected']} of {cer['mutations']} mutations rejected")
    ni, snd, fc = (report["noninterference"], report["soundness"],
                   report["first_change"])
    print(f"non-interference  battery {ni['battery_kept']}/{ni['battery_total']}"
          f", questions {ni['questions_kept']}/{ni['questions_total']}, "
          f"generated {ni['generated_kept']}/{ni['generated_total']}; "
          f"moved {ni['moved']}; L12 now {ni['l12_now']}")
    print(f"soundness         {len(snd['halts_agree'])} halts agree, "
          f"{len(snd['halts_disagree'])} disagree; "
          f"{len(snd['never_unrefuted'])} never unrefuted, "
          f"{len(snd['never_refuted'])} refuted (plain budget {snd['budget']})")
    print(f"first change      {fc['cases']} cases; machine wrong "
          f"{fc['machine_wrong']}, column 3 wrong {fc['checker_wrong']}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _constant_bound(args: argparse.Namespace) -> int:
    """Constant bounds and repeated output (Phase 131): the battery, the
    questions, column 3, the non-interference on Phases 125, 126 and 130 and
    the soundness control."""
    from .reasoning import constant_bound as cb
    report = cb.constant_bound_report()
    if args.json:
        out = {k: v for k, v in report.items()
               if k not in ("battery", "questions")}
        print(json.dumps(_plain(out), indent=1, sort_keys=True))
        return 0
    bat, que, cer = report["battery"], report["questions"], report["certificates"]
    ni, snd = report["noninterference"], report["soundness"]
    for row in bat["rows"]:
        label = ("as declared" if row["as_declared"] else
                 "JUMPS DIFFER" if row["as_declared_but_jumps"] else "WRONG")
        print(f"{row['id']:<4} {label:<13} {row['got']}")
    print(f"battery           {bat['programs'] - bat['wrong']} of "
          f"{bat['programs']} as declared; "
          f"{bat['programs'] - bat['wrong_apart_from_jumps']} as declared "
          f"apart from the pass jumped")
    print(f"questions         {que['questions'] - que['wrong']} of "
          f"{que['questions']} as declared")
    print(f"column 3          {cer['verified']} of {cer['scripts']} scripts "
          f"verify; {cer['rejected']} of {cer['mutations']} mutations rejected")
    print(f"phases 125-130    {ni['runs'] - ni['machine_wrong']} of "
          f"{ni['runs']} runs, {ni['questions'] - ni['questions_wrong']} of "
          f"{ni['questions']} questions, {ni['english']} of 6 English "
          f"programs; Phases 126 and 130: {ni['battery_kept']} of "
          f"{ni['battery_total']} programs and {ni['questions_kept']} of "
          f"{ni['questions_total']} questions kept; L10, L11 as K1, K2: "
          f"{ni['l10_l11_as_k1_k2']}; generated: {ni['generated_kept']} kept, "
          f"{ni['generated_changed']} changed, {ni['generated_new_jumps']} "
          f"with new jumps")
    print(f"soundness         halts agreeing with a plain run: "
          f"{', '.join(snd['halts_agree'])} (disagreeing: "
          f"{len(snd['halts_disagree'])}); never, holding: "
          f"{', '.join(snd['never_hold'])} (halting: {len(snd['never_halt'])});"
          f" refused controls, plainly: {snd['controls']}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _counter_lasso(args: argparse.Namespace) -> int:
    """Counter lassos (Phase 130): the battery, the questions, column 3, the
    non-interference on Phases 125 and 126 and the soundness control."""
    from .reasoning import counter_lasso as cl
    report = cl.counter_lasso_report()
    if args.json:
        out = {k: v for k, v in report.items()
               if k not in ("battery", "questions")}
        print(json.dumps(_plain(out), indent=1, sort_keys=True))
        return 0
    bat, que, cer = report["battery"], report["questions"], report["certificates"]
    ni, snd = report["noninterference"], report["soundness"]
    for row in bat["rows"]:
        print(f"{row['id']:<4} {'as declared' if row['as_declared'] else 'WRONG':<12}"
              f" {row['got']}")
    print(f"battery           {bat['programs'] - bat['wrong']} of "
          f"{bat['programs']} as declared")
    print(f"questions         {que['questions'] - que['wrong']} of "
          f"{que['questions']} as declared")
    print(f"column 3          {cer['verified']} of {cer['scripts']} scripts "
          f"verify; {cer['rejected']} of {cer['mutations']} mutations rejected")
    print(f"phases 125, 126   {ni['runs'] - ni['machine_wrong']} of "
          f"{ni['runs']} runs, {ni['questions'] - ni['questions_wrong']} of "
          f"{ni['questions']} questions, {ni['english']} of 6 English "
          f"programs; Phase 126: {ni['inert_kept']} of {ni['inert_total']} "
          f"programs and {ni['inert_questions_kept']} of "
          f"{ni['inert_questions']} questions kept; generated: "
          f"{ni['generated_kept']} kept, {ni['generated_changed']} changed, "
          f"{ni['generated_newly_decided']} newly decided "
          f"{list(ni['generated_newly_decided_ids'])}, "
          f"{ni['generated_still_undecided']} still undecided")
    print(f"soundness         halts agreeing with a plain run of up to "
          f"{cl.LONG_BUDGET} steps: {', '.join(snd['halts_agree'])} "
          f"(disagreeing: {len(snd['halts_disagree'])}); never, holding for "
          f"{cl.NEVER_BUDGET} plain steps: {', '.join(snd['never_hold'])} "
          f"(halting: {len(snd['never_halt'])}); refused controls, plainly: "
          f"{snd['controls']}")
    print(f"marks             {report['marks']}")
    return 0 if all(report["marks"].values()) else 1


def _configuration_classifier(args: argparse.Namespace) -> int:
    """The L5 answer rule over the 44 deep-hole queries, with absences."""
    if args.write:
        path = cfq.write_measurements()
        print(f"wrote {path}")
        print(f"digest {cfq.module_digest()}")
        return 0
    condition = cfq.state()
    report = ltc.lattice_completion_report()["classifier"]
    if not report["available"]:
        print(f"cache             {condition['verdict']}")
        print(report["reason"])
        return 1
    ten = {k: v for k, v in report["ten"].items() if k != "rows"}
    wide = (None if report["twenty_three"] is None else
            {k: v for k, v in report["twenty_three"].items() if k != "rows"})
    if args.json:
        print(json.dumps(_plain({"cache": condition["verdict"], "ten": ten,
                                 "twenty_three": wide,
                                 "marks": report["marks"]}),
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"ten references    {ten['correct']} correct, {ten['wrong']} wrong, "
          f"{ten['refused']} refused of {ten['queries']} (joint "
          f"{ten['joint_correct']})")
    print(f"absences          {ten['absences']} of {ten['absence_slots']}, "
          f"{ten['false_absences']} false")
    if wide is not None:
        print(f"23 references     {wide['correct']} correct, {wide['wrong']} "
              f"wrong, {wide['refused']} refused")
    print(f"marks             {report['marks']}")
    return 0


def _frozen_path(args: argparse.Namespace) -> int:
    """The lattice round's frozen-path comparison (mark B5)."""
    if args.write:
        path = frp.write_measurements()
        print(f"wrote {path}")
        print(f"digest {frp.module_digest()}")
        return 0
    condition = frp.state()
    report = frp.frozen_path_report()
    if not report["available"]:
        print(f"cache             {condition['verdict']}")
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"cases             {report['present']} of {report['cases']} present")
    print(f"same status       {report['same_status']} of {report['cases']}")
    print(f"same text         {report['same_text']} of {report['present']}")
    for row in report["moved"]:
        print(f"  moved           {row['id']}: {row['cause']}")
    print(f"new cases         {', '.join(report['new_cases']) or 'none'}")
    print(f"B5                {report['holds']}")
    return 0 if report["holds"] else 1


def _empty_rungs(args: argparse.Namespace) -> int:
    """The norm-2 and norm-256 candidates and the declared filling."""
    if args.write:
        path = emr.write_measurements()
        print(f"wrote {path}")
        print(f"digest {emr.module_digest()}")
        return 0
    condition = emr.state()
    report = emr.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    filling = report["filling"]
    trials = [{"norm": t["norm"], "candidate": t["candidate"],
               "kept": t["kept"], "retired": t["retired"]}
              for t in filling["trials"]]
    final = {k: report["final"][k] for k in ("correct", "wrong", "refused")
             if k in report["final"]}
    if args.json:
        print(json.dumps(_plain({"cache": condition["verdict"],
                                 "reproduces": report["reproduces"],
                                 "filled": filling["filled"],
                                 "trials": trials, "final": final,
                                 "marks": report["marks"]}),
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"reproduces        {report['reproduces']}")
    for t in trials:
        print(f"  norm {t['norm']:<4} {t['candidate']:<8} kept {t['kept']}")
    print(f"filled            {filling['filled']}")
    print(f"final ladder      {final}")
    print(f"marks             {report['marks']}")
    return 0


def _norm256_hex(args: argparse.Namespace) -> int:
    """Norm 256 and the hex colour (Phase 127): the three candidates, the
    filling, the held-out set and the hex shortcut."""
    if args.write:
        path = n256.write_measurements()
        print(f"wrote {path}")
        print(f"digest {n256.module_digest()}")
        return 0
    condition = n256.state()
    report = n256.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    filling, held, short = (report["filling"], report["held_out"],
                            report["shortcut"])
    trials = [{"candidate": t["candidate"], "kept": t["kept"],
               "wrong": t["row"]["wrong"], "correct": t["row"]["correct"],
               "unique_correct": t["row"]["unique_correct"]}
              for t in filling["trials"]]
    if args.json:
        print(json.dumps(_plain({"cache": condition["verdict"],
                                 "kept": filling["kept"], "trials": trials,
                                 "marks": report["marks"]}),
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    for t in trials:
        print(f"  {t['candidate']:<5} correct {t['correct']:<4} wrong "
              f"{t['wrong']:<3} unique {t['unique_correct']:<3} kept {t['kept']}")
    print(f"kept              {filling['kept']}")
    for key in ("correct", "wrong", "refused"):
        print(f"  568 queries     {key:<8} {report['final'][key]}")
    for key, row in held["alone"].items():
        print(f"  held out {key:<5} correct {row['correct']:<4} wrong "
              f"{row['wrong']}")
    print(f"held-out ladder   correct {held['final']['correct']} wrong "
          f"{held['final']['wrong']} (base: {held['base']['correct']} / "
          f"{held['base']['wrong']})")
    print(f"hex shortcut      W has {short['colours']} colours; "
          f"{short['agree']} of {short['points']} agree")
    print(f"marks             {report['marks']}")
    return 0


def _cell_guard(args: argparse.Namespace) -> int:
    """The cell guard (Phase 128): the ladder's answers certified to be the
    nearest carrier, on three query sets, beside the union retirement."""
    if args.write:
        path = cgd.write_measurements()
        print(f"wrote {path}")
        print(f"digest {cgd.module_digest()}")
        return 0
    condition = cgd.state()
    report = cgd.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    rows = {name: {"plain_correct": r["plain"]["correct"],
                   "plain_wrong": r["plain"]["wrong"],
                   "guarded_correct": r["guarded"]["correct"],
                   "guarded_wrong": r["guarded"]["wrong"],
                   "nearest": r["nearest"]}
            for name, r in report["read"].items()}
    union = {"ladder": report["union"]["ladder"],
             "third_correct": report["union_third"]["correct"],
             "third_wrong": report["union_third"]["wrong"]}
    if args.json:
        print(json.dumps(_plain({"cache": condition["verdict"], "sets": rows,
                                 "union": union, "marks": report["marks"]}),
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    for name, r in rows.items():
        print(f"  {name:<9} ladder {r['plain_correct']:>3} correct "
              f"{r['plain_wrong']:>2} wrong   guarded {r['guarded_correct']:>3}"
              f" correct {r['guarded_wrong']:>2} wrong   nearest carrier "
              f"{r['nearest']['correct']} / {r['nearest']['wrong']} wrong / "
              f"{r['nearest']['tie']} tie")
    print(f"union retirement  {' '.join(union['ladder'])}: third set "
          f"{union['third_correct']} correct {union['third_wrong']} wrong")
    print(f"marks             {report['marks']}")
    return 0


def _address_table(args: argparse.Namespace) -> int:
    """The stored address table the `locate` kind reads (Phase 143): the
    cells and placement radii of the 142 carriers on the eleven rungs, kept
    beside the digests of its sources, its carriers and its content."""
    if args.write:
        path = adt.write_measurements()
        print(f"wrote {path}")
        print(f"digest {adt.module_digest()}")
        return 0
    condition = adt.state()
    if args.json:
        print(json.dumps(_plain(condition), indent=1, sort_keys=True))
        return 0 if condition["fresh"] else 1
    print(f"table             {condition['verdict']}"
          + (f" ({', '.join(condition['failed'])} digest does not hold)"
             if not condition["fresh"] else ""))
    stored = adt.measurements()
    if stored is not None and condition["fresh"]:
        for rung, cells in stored["rungs"].items():
            print(f"  {rung:<6} {len(cells['single']):>3} single-carrier "
                  f"cells, {len(cells['shared']):>3} shared")
    return 0 if condition["fresh"] else 1


def _junction_table(args: argparse.Namespace) -> int:
    """The stored junction table the `locate` kind reads (Phase 144): for
    every shared cell whose carriers share exact coordinates, the junction
    radius, kept beside five digests."""
    if args.write:
        path = cjn.write_measurements()
        print(f"wrote {path}")
        print(f"digest {cjn.module_digest()}")
        return 0
    condition = cjn.state()
    if args.json:
        print(json.dumps(_plain(condition), indent=1, sort_keys=True))
        return 0 if condition["fresh"] else 1
    print(f"table             {condition['verdict']}"
          + (f" ({', '.join(condition['failed'])} does not hold)"
             if not condition["fresh"] else ""))
    stored = cjn.measurements()
    if stored is not None and condition["fresh"]:
        for rung, cells in stored["rungs"].items():
            print(f"  {rung:<6} {len(cells):>3} junction cells")
    return 0 if condition["fresh"] else 1


def _junction_read(args: argparse.Namespace) -> int:
    """Register junctions (Phase 144): the junction read on the six sets of
    Phase 143, the duplicates, the declarations, the tampered tables, the
    questions and the census -- the marks of
    ``studies/COORDINATE_JUNCTION_STUDY.md``."""
    if args.write:
        path = cjs.write_measurements()
        print(f"wrote {path}")
        print(f"digest {cjs.module_digest()}")
        return 0
    condition = cjs.state()
    report = cjs.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    t = report["table"]
    print(f"J1 table          {t['entries']} entries, unsound {t['unsound']}, "
          f"matches recomputation {t['matches_recomputation']}")
    for name, r in report["sets"].items():
        print(f"  {name:<9} {r['single']:>3} single {r['junction']:>2} "
              f"junction {r['refused']:>3} refused; changed {r['changed']}; "
              f"wrong {r['wrong']}")
    d = report["duplicates"]
    print(f"J4 duplicates     {d['duplicates_read']} of {d['duplicates']} read "
          f"as their junction; others refused {d['others_refused']}")
    x = report["declarations"]
    print(f"J5 declarations   {x['covered']} of {x['answerable']} answerable "
          f"junctions declared")
    tm = report["tamperings"]
    print(f"T1 tamperings     {tm['refused']} of {tm['of']} refused")
    q = report["questions"]
    print(f"Q1 questions      {q['as_declared']}/{q['predicted']} as declared "
          f"(missed {q['missed']}), scripts {q['scripts']}/{q['answered']}, "
          f"mutants {q['mutants_rejected']}/{q['mutants']}")
    c = report["census"]
    print(f"census            {c['carriers']} carriers, {c['junctions']} "
          f"junctions over {c['in_junctions']}, cross-register "
          f"{c['cross_register']}")
    print(f"marks             {report['marks']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _timed_question(args: argparse.Namespace) -> int:
    """Time and the question (Phase 145): waiting against asking on the
    Golay fork, the register junctions and the dialogues -- the marks of
    ``studies/TIMED_QUESTION_STUDY.md``."""
    report = tmq.timed_question_report()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1

    def _m(value) -> str:
        return f"{value} (~{value.numerator / value.denominator:.2f})"

    g1, g2, g3, g4 = (report[k] for k in ("g1", "g2", "g3", "g4"))
    print(f"G1 waiting        {g1['resolved']}/{g1['forks']} forks resolved, "
          f"wrong {g1['wrong']}; reports max {g1['reports']['max']}, mean "
          f"{_m(g1['reports']['mean'])}")
    print(f"G2 coord asks     {g2['resolved']}/{g2['forks']} resolved, wrong "
          f"{g2['wrong']}; questions max {g2['questions']['max']}, mean "
          f"{_m(g2['questions']['mean'])}")
    print(f"G3 set asks       {g3['resolved']}/{g3['forks']} resolved, wrong "
          f"{g3['wrong']}; questions max {g3['questions']['max']}, mean "
          f"{_m(g3['questions']['mean'])} (clog2 6 = {tmq.clog2(6)})")
    w, c = g4["without_confirmation"], g4["with_confirmation"]
    print(f"G4 one false      without confirming: {w['resolved_wrong']}/"
          f"{w['runs']} resolved wrong; with: {c['contradicted']}/"
          f"{c['runs']} contradicted, {c['resolved_wrong']} wrong")
    r1, rr = report["r1"], report["r2_r3"]
    print(f"R1 coordinates    {r1['unchanged']}/{r1['junctions']} junctions "
          f"unchanged by waiting on their coordinates")
    print(f"R2 junction asks  {rr['resolved']}/{rr['runs']} resolved, wrong "
          f"{rr['wrong']}; {rr['without_direct_choice']} without the direct "
          f"choice")
    print(f"R3 questions      mean {_m(rr['questions']['mean'])}, clog2 mean "
          f"{_m(rr['clog2_mean'])}, one-by-one mean "
          f"{_m(rr['baseline_mean'])}; max {rr['questions']['max']}")
    d1 = report["d1"]
    print(f"D1 dialogues      {d1['as_declared']}/{d1['declared']} as declared"
          + (f" (missed {', '.join(d1['missed'])})" if d1["missed"] else ""))
    print(f"marks             {report['marks']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _answering_question(args: argparse.Namespace) -> int:
    """The question in the answering path (Phase 146): the marks of
    ``studies/ANSWERING_QUESTION_STUDY.md``, from the stored measurement
    (``--write`` re-takes it, about twenty minutes)."""
    if args.write:
        path = anq.write_measurements()
        print(f"wrote {path}")
    report = anq.answering_question_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    f1, e1, q1 = report["f1"], report["e1"], report["q1"]
    c1, c2, c3, t1 = (report[k] for k in ("c1", "c2", "c3", "t1"))
    print(f"F1 frozen path    {f1['present']}/{f1['cases']} present, "
          f"{f1['same_status']} same status, {f1['same_text']} same text; "
          f"moved {[m['id'] for m in f1['moved']]}; undeclared "
          f"{f1['undeclared']}")
    print(f"E1 new cases      {e1['as_declared']}/{e1['cases']} as declared")
    print(f"C1 dialogues      {c1['confirmed_on_truth']} confirmed on the "
          f"member meant, wrong {c1['wrong']}, within bounds "
          f"{c1['within_bounds']}; replies {c1['replies']}")
    print(f"C2 column 3       {c2['verified']}/{c2['turns']} turns verified")
    print(f"C3 one false      {c3['contradicted']}/{c3['runs']} contradicted, "
          f"{c3['ended_wrong']} ended wrong")
    print(f"Q1 full registers {q1['resolved']}/{q1['runs']} resolved, wrong "
          f"{q1['wrong']}, within n-1 {q1['within_n_minus_1']}; questions "
          f"{q1['questions_total']} (Phase 145: {q1['phase_145_total']})")
    r1 = report["r1"]
    print(f"R1 reply only     controls read as replies "
          f"{r1['controls']['read_as_reply']}; report differences "
          f"{[d['path'] for d in r1['reports']['differences']]}")
    print(f"T1 tampering      {t1['rejected']}/{t1['altered']} altered claims "
          f"rejected")
    print(f"D1 converse       {report['d1']['as_declared']}")
    print(f"marks             {report['marks']}")
    print(f"marks met         {report['met']} of {report['taken']} (L1 by "
          f"the build)")
    return 0 if report["met"] == report["taken"] else 1


def _budget_guard_frozen(args: argparse.Namespace) -> int:
    """The frozen path and ladder audit of Phases 147-148, from the stored
    measurement (``--write`` re-takes it, about fifteen minutes)."""
    if args.write:
        print(f"wrote {bgfz.write_measurements()}")
    report = bgfz.current()
    if report is None:
        print(f"the stored measurement is {bgfz.state()['verdict']}; re-take "
              f"it with --write")
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    audit = report["audit"]
    print(f"F1 frozen path    {report['present']}/{report['cases']} present, "
          f"{report['same_status']} same status, {report['same_text']} same "
          f"text; moved {[m['id'] for m in report['moved']]}; undeclared "
          f"{report['undeclared']}; new cases {len(report['new_cases'])}")
    if report.get("status_changed"):
        print(f"   status changed {report['status_changed']}")
    print(f"A0 ladder audit   {audit['total']} unguarded readings of the "
          f"construction ladder over {report['asked']} questions "
          f"({audit['functions_watched']} functions watched)")
    ok = (report["present"] == report["same_status"] == report["cases"]
          and not report["undeclared"])
    return 0 if ok else 1


def _hole_reports_l5(args: argparse.Namespace) -> int:
    """The configuration reading in the other deep-hole reports (Phase 149):
    the marks of ``studies/HOLE_REPORTS_L5_STUDY.md`` (``--write`` re-takes
    them, about fifteen minutes for the frozen path)."""
    if args.write:
        print(f"wrote {hl5s.write_measurements()}")
    report = hl5s.hole_reports_l5_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r = report["readings"]
    c, d, e = r["classifier"], r["ladder"], r["failures"]
    q, f = report["questions"], report["frozen"]
    print(f"C1 classifier     L5 seed queries {c['seed_correct']}/"
          f"{c['seed_queries']}; {c['correct']} correct, {c['wrong']} wrong, "
          f"{c['refused']} refused of {c['queries']}")
    print(f"D1 ladder         L5 gate at {d['passing']}/{d['sizes']} sizes, "
          f"first at {d['smallest_passing']} starts; passes with rho >= 1 at "
          f"{d['passes_without_criterion']}")
    print(f"E1 failures       {e['l5_correct']}/{e['joint_failures']} joint "
          f"failures answered correctly at L5; {e['locally_certified']}/"
          f"{e['types']} types certified at {e['starts']} starts")
    print(f"R1 rule fires     {c['answered']} answered, {c['within_radius']} "
          f"inside their own radius of {c['queries']}")
    print(f"Q1 battery        {q['answered']}/{q['questions']} answered, "
          f"{q['scripts']} scripts verify, {q['mutants_rejected']}/"
          f"{q['mutants']} mutants rejected")
    if f:
        print(f"F1 frozen path    {f['present']}/{f['cases']} present, "
              f"{f['same_status']} same status, {f['same_text']} same text; "
              f"prefix kept {f['prefix_kept']}/{f['prefix_cases']}; moved "
              f"{[m['id'] for m in f['moved']]}; undeclared "
              f"{f['undeclared']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _ties_ladder_frozen(args: argparse.Namespace) -> int:
    """The evaluation's frozen path of Phases 150-151 (``--write`` re-takes
    it, about fifteen minutes)."""
    if args.write:
        print(f"wrote {tlfz.write_measurements()}")
    stored = tlfz.current()
    if stored is None:
        print(f"the stored measurement is {tlfz.state()['verdict']}; re-take "
              f"it with python3 -m glm_universal.tools ties-ladder-frozen "
              f"--write")
        return 1
    f = stored["frozen"]
    if args.json:
        print(json.dumps(_plain(f), indent=1, sort_keys=True))
        return 0 if stored["marks"]["F1"] else 1
    if f.get("reason"):
        # the baseline is absent (31 October 2026): say why F1 is not met
        print(f"F1 not met        {f['reason']}")
        return 1
    print(f"F1 frozen path    {f['present']}/{f['cases']} present, "
          f"{f['same_status']} same status, {f['same_text']} same text; "
          f"moved {[m['id'] for m in f['moved']]}; undeclared "
          f"{f['undeclared']}; prefix broken {f['prefix_broken']}; new "
          f"cases {len(f['new_cases'])}")
    return 0 if stored["marks"]["F1"] else 1


def _corpus_knowledge(args: argparse.Namespace) -> int:
    """The corpus as what the GLM knows (Phase 154): the marks of
    ``studies/CORPUS_KNOWLEDGE_STUDY.md`` (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {cks.write_measurements()}")
    report = cks.corpus_knowledge_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    c, p = report["corpus"], report["prediction"]
    m, k = p["model"], p["control"]
    print(f"corpus            {c['documents']} documents, {c['sentences']} "
          f"sentences, {c['tokens']} tokens, {c['vocabulary']} words")
    print(f"K1 next token     {m['accuracy']} against {m['baseline_accuracy']} "
          f"(most frequent token) on {p['novel_sentences']} novel sentences")
    print(f"K2 order control  {k['accuracy']}")
    print(f"K3 guard          precision {m['guarded_precision']} at coverage "
          f"{m['guarded_coverage']}")
    print(f"K3' majority      precision {m['majority_precision']} at coverage "
          f"{m['majority_coverage']}")
    print(f"K4 as it collects {[q['accuracy'] for q in p['curve']]}")
    a = report["additivity"]
    print(f"K5 additivity     halves {a['sum_of_halves_equal']}, reversed "
          f"{a['reverse_order_equal']}")
    print(f"K6 number words   {report['number_words']['mean_share']}")
    pl = report["plural"]
    print(f"K7 plurals        similar {pl['similar_rate']}, related "
          f"{pl['related_rate']} of {pl['pairs']}")
    d, b = report["define"], report["define_bold"]
    print(f"K8 define         {d['answered']}/{d['terms']}; K9 nonsense "
          f"refused {d['nonsense_refused']}/{d['terms']}")
    print(f"K8' bold terms    {b['answered']}/{b['terms']}; nonsense refused "
          f"{b['nonsense_refused']}/{b['terms']}")
    print(f"marks             {report['met']} of {report['taken']}; amended "
          f"{report['amended_met']} of {len(report['amended'])}")
    return 0 if report["met"] == report["taken"] else 1


def _corpus_definitions(args: argparse.Namespace) -> int:
    """The corpus's definitions graded, and a word's place on the lattice
    (Phase 155): the marks of ``studies/CORPUS_DEFINITIONS_STUDY.md``
    (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {cds.write_measurements()}")
    report = cds.corpus_definitions_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    for label, g in (("pattern", report["graded"]), ("context", report["graded_context"])):
        print(f"define ({label:7s}) grade {g['total_grade']} against first mention "
              f"{g['control_total']} (wins {g['wins']}, losses {g['losses']}); agree "
              f"{g['agree']}/{g['terms']}, top-3 {g['agree_top']}/{g['terms']}; "
              f"mismatched gloss {g['mismatched_total']}")
    for label, w in (("window", report["words"]), ("positional", report["words_positional"])):
        print(f"words ({label:10s}) {w['words']} words, {w['distinct_addresses']} "
              f"addresses, read back {w['readback']}; number words "
              f"{w['number_share']} (control {w['number_control_share']}); plurals "
              f"{w['plural_hits']}/{w['pairs']} (control {w['plural_control_hits']})")
    print(f"marks             {report['met']} of {report['taken']}; amended "
          f"{report['amended_met']} of {report['amended_taken']}")
    return 0


def _friction(args: argparse.Namespace) -> int:
    """Friction (Phase 156): the marks of ``studies/FRICTION_STUDY.md`` --
    the survey of the evaluation's questions under small movements, contact
    over the whole prompt, and the stick-slip reading (``--write`` re-takes the
    corpus measurement, ``--survey --write`` the survey)."""
    if args.write:
        if args.survey:
            print(f"wrote {fst.write_survey(jobs=args.jobs)}")
        else:
            print(f"wrote {fst.write_measurements()}")
    report = fst.friction_report()
    if not report.get("available"):
        for reason in report.get("reasons", []):
            print(reason)
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    sv = report["survey"]
    print(f"survey   {sv['base_passing']}/{sv['cases']} cases pass unperturbed")
    for pid, t in sv["by_perturbation"].items():
        print(f"  {pid:9s} hold {t['hold']}/{t['runs']}  stick {t['stick']}  slip {t['slip']}")
    co = report["corpus"]["contact"]
    print(f"contact  {co['sentences']} held-out sentences, {co['positions']} positions: "
          f"correct patch {co['correct']['patch']}, contact {co['correct']['contact']}, "
          f"mismatched {co['correct']['control']}")
    st = report["corpus"]["stickslip"]
    for name, t in st["readers"].items():
        print(f"  {name:13s} switches {t['switches']}  returns {t['returns']}  "
              f"final correct {t['final_correct']}/{st['read']}")
    print(f"marks    {report['met']} of {report['taken']}; amended "
          f"{report['amended_met']} of {report['amended_taken']}")
    return 0


def _friction_four(args: argparse.Namespace) -> int:
    """Friction, the fourth pass (Phase 223): the attractor census over the
    sample frozen by address -- the marks of ``studies/FRICTION_FOUR_STUDY.md``
    §3, re-read on demand."""
    from .knowledge import friction_four as f4
    if args.write:
        print(f"wrote {f4.take()}")
    report = f4.measure()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    condition = f4.state()
    print(f"corpus            {condition['verdict']}")
    print(f"reading           {report.get('source')}")
    for mark in f4.MARKS:
        print(f"{mark}  {'met' if report['marks'].get(mark) else 'MISSED'}")
    print(f"prompts {report['prompts']}, basin {report['basin']} taken by "
          f"{report['basin_count']}, refused {report['refused']}")
    print(f"discount moves {report['moved']} first choices; first token right "
          f"{report['plain_right']} plain, {report['discounted_right']} "
          f"discounted")
    if not condition["fresh"]:
        print("the corpus moved since the take: `friction-four --write` "
              "re-takes the reading on the corpus as it stands")
    return 0 if report.get("holds") and condition["fresh"] else 1


def _contact_basin(args: argparse.Namespace) -> int:
    """Contact weighted by the basin (Phase 225): the marks G1 to G4 of
    ``studies/FRICTION_FOUR_STUDY.md`` §8, re-read on demand."""
    from .knowledge import contact_basin as cb
    if args.write:
        print(f"wrote {cb.take()}")
    report = cb.measure()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    condition = cb.state()
    print(f"corpus            {condition['verdict']}")
    print(f"reading           {report.get('source')}")
    for mark in cb.MARKS:
        print(f"{mark}  {'met' if report['marks'].get(mark) else 'MISSED'}")
    print(f"prompts {report['prompts']}, weight moves {report['moved']} first "
          f"choices, new refusals {report['new_refusals']}")
    print(f"first token right {report['plain_right']} plain, "
          f"{report['weighted_right']} weighted")
    steady = report["steady"]
    print(f"anchor changes its reading {steady['anchor']} times, the quarter "
          f"margin {steady['quarter']}, over {steady['read']} sentences "
          f"({steady['hot']} hot)")
    readers = steady["readers"]
    print(f"anchor keeps {readers['anchor']['into_truth']} of the frictionless "
          f"reader's {readers['frictionless']['into_truth']} switches into the "
          f"truth; final reading right {readers['anchor']['final_correct']} "
          f"against {readers['frictionless']['final_correct']}")
    if not condition["fresh"]:
        print("the corpus moved since the take: `contact-basin --write` "
              "re-takes the reading on the corpus as it stands")
    return 0 if report.get("holds") and condition["fresh"] else 1


def _friction_two(args: argparse.Namespace) -> int:
    """Friction, the rest (Phase 157): the marks of
    ``studies/FRICTION_TWO_STUDY.md`` -- the did-you-mean re-read, worn
    contact and the noise-set margin (``--write`` re-takes the corpus
    measurement, ``--survey --write`` the survey)."""
    from .knowledge import friction_two_study as f2s
    if args.write:
        if args.survey:
            print(f"wrote {f2s.write_survey(jobs=args.jobs)}")
        else:
            print(f"wrote {f2s.write_measurements()}")
    report = f2s.friction_two_report()
    if not report.get("available"):
        for reason in report.get("reasons", []):
            print(reason)
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    data = report["corpus"]
    rs = data["respell"]
    for mode, t in rs["tally"].items():
        print(f"respell  {mode:9s} restored {t['restored']}/{rs['questions']}  "
              f"different {t['different']}  unchanged {t['unchanged']}")
    sw = data["short_words"]
    for mode, t in sw["tally"].items():
        print(f"short    {mode:9s} restored {t['restored']}/{sw['moved']}  "
              f"different {t['different']}")
    if "survey" in report:
        for pid, t in report["survey"]["by_perturbation"].items():
            print(f"survey   {pid:9s} hold {t['hold']}/{t['runs']}  "
                  f"stick {t['stick']}  slip {t['slip']}")
    we = data["wear"]
    for name in ("contact", "worn"):
        print(f"wear     {name:8s} most frequent {we['most_frequent'][name][1]}  "
              f"overlap {we['overlap'][name]}  distinct {we['distinct'][name]}")
    no = data["noise"]
    for name, t in no["readers"].items():
        print(f"noise    {name:13s} switches {t['switches']}  returns "
              f"{t['returns']}  final correct {t['final_correct']}/{no['read']}")
    if "frozen" in report:
        fz = report["frozen"]
        print(f"frozen   {fz['passed_before']} -> {fz['passed_after']} passed; "
              f"outcomes differ {fz['outcomes_differ']}")
    marks = report["marks"]
    print("marks    " + "  ".join(f"{k}:{'met' if v else 'missed'}"
                                  for k, v in sorted(marks.items())))
    print(f"         {report['met']} of {report['taken']} met")
    return 0


def _dates(args: argparse.Namespace) -> int:
    """The date stamps of the repository's files (directive D17, added
    18 October 2026): how many files carry one, and any stamp that is not a
    date, is after today, or says a file was altered before it was made."""
    from .corpus import dates as dts
    report = dts.dates_report()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["sound"] else 1
    return dts._main()


def _layout(args: argparse.Namespace) -> int:
    """The repository's faces (Phase 233, 13 December 2026): which face each
    top-level entry belongs to, every entry with none, and the moves the map
    declares with whether each has landed.  The tree's organisation as a
    measurement rather than a paragraph, under the directive's third part
    (``PROJECT_DIRECTIVES.md``, *The directive*)."""
    from . import layout as lay
    data = lay.report()
    if args.json:
        print(json.dumps(_plain(data), indent=1, sort_keys=True))
        return 0 if data["ok"] else 1
    print(lay.render(data))
    return 0 if data["ok"] else 1


def _source_tiers(args: argparse.Namespace) -> int:
    """Corpus source tiers (Phase 162, added 18 October 2026): the marks of
    ``studies/SOURCE_TIERS_STUDY.md`` -- the census by tier, next-token
    prediction by slice, the three ways the supplied tier might count, and
    ``define``, the glossary grade and word use by slice (``--write``
    re-takes the measurement)."""
    from .knowledge import source_tiers as stt
    if args.write:
        print(f"wrote {stt.write_measurements()}")
    report = stt.source_tiers_report()
    if not report.get("available"):
        for reason in report.get("reasons", []):
            print(reason)
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    cen = report["census"]
    for tier in stt.TIERS:
        row = cen["tiers"][tier]
        print(f"census   {tier:9s} documents {row['documents']:5d}  sentences "
              f"{row['sentences']:6d}  tokens {row['tokens']:8d}")
    pred = report["prediction"]
    for name in stt.SLICES:
        for test in ("written", "supplied"):
            r = pred["by_slice"][name][test]
            print(f"predict  train {name:8s} test {test:8s} accuracy "
                  f"{r['right']}/{r['positions']}  K3' "
                  f"{r['majority_right']}/{r['majority_answered']}")
    for tier in stt.TIERS:
        r = pred["left_out"][tier]["written"]
        print(f"leave    {tier:9s} out: written test {r['right']}/{r['positions']}")
    c = pred["control"]["written"]
    print(f"leave    pseudo-tier out: written test {c['right']}/{c['positions']}")
    for test in ("written", "supplied"):
        for name, r in pred["policies"][test]["policies"].items():
            print(f"policy   {test:8s} {name:10s} answered {r['answered']:6d}  "
                  f"right {r['right']:6d}")
    for name in stt.SLICES:
        d = report["define"][name]
        g = report["glossary"][name]
        print(f"define   {name:8s} {d['answered']}/{d['terms']} answered, tiers "
              f"{d['answer_tiers']}; glossary agree {g['agree']}/{g['terms']}")
    print("marks    " + "  ".join(f"{k}:{'met' if v else 'missed'}"
                                  for k, v in report["marks"].items()))
    print(f"         {report['met']} of {report['taken']} met; amended "
          f"{report['amended_met']} of {report['amended_taken']} "
          + " ".join(f"{k}:{'met' if v else 'missed'}"
                     for k, v in report["amended"].items()))
    return 0


def _thermo_friction(args: argparse.Namespace) -> int:
    """Thermomechanical friction (Phase 159): the marks of
    ``studies/THERMO_FRICTION_STUDY.md`` -- the bimetallic governor, the
    thermoelectric prompt anchor and the sintered respelling (``--write``
    re-takes the corpus measurement, ``--blind-spot`` asks ``GLM.py`` the
    survey's blind-spot question again and stores the answer, ``--frozen
    PATH`` compares an evaluation report with the one taken before the
    round)."""
    from .knowledge import thermo_friction_study as tfs
    if args.write:
        print(f"wrote {tfs.write_measurements()}")
    if args.blind_spot:
        print(f"wrote {tfs.write_blind_spot()}")
    if args.frozen:
        from pathlib import Path
        print(f"wrote {tfs.write_frozen(Path(args.frozen))}")
    report = tfs.thermo_friction_report()
    if not report.get("available"):
        for reason in report.get("reasons", []):
            print(reason)
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    data = report["corpus"]
    gv = data["governor"]
    for name in ("patch", "contact", "static", "governor",
                 "contact_governor"):
        pos = gv["position"][name]
        print(f"governor {name:16s} most frequent "
              f"{gv['most_frequent'][name][1]:3d}  overlap "
              f"{gv['overlap'][name]}  distinct {gv['distinct'][name]}  "
              f"precision {pos['correct']}/{pos['answered']}")
    an = data["anchor"]
    for name, t in an["readers"].items():
        print(f"anchor   {name:22s} switches {t['switches']}  returns "
              f"{t['returns']}  final {t['final_correct']}/{an['read']}  "
              f"hot final {t['hot_final_correct']}/{an['hot_sentences']}")
    sn = data["sinter"]
    for name in ("loaded", "sintered"):
        r = sn["recovery"][name]
        print(f"sinter   {name:9s} recovery {r['restored']}/"
              f"{sn['recovery_set']}  different {r['different']}  "
              f"lexicon changed {sn['lexicon_changed'][name]}")
    if "blind_spot" in report:
        b = report["blind_spot"]
        print(f"blind    {b['question']!r} exit {b['exit']}")
    if "frozen" in report:
        fz = report["frozen"]
        print(f"frozen   {fz['passed_before']} -> {fz['passed_after']} passed; "
              f"outcomes differ {fz['outcomes_differ']}")
    print("marks    " + "  ".join(f"{k}:{'met' if v else 'missed'}"
                                  for k, v in report["marks"].items()))
    print(f"         {report['met']} of {report['taken']} met; amended "
          f"{report['amended_met']} of {report['amended_taken']}; sintering "
          f"{'ships' if report['shipped'] else 'does not ship'}")
    return 0


def _domains(args: argparse.Namespace) -> int:
    """Domain wheels (Phase 157): W11-W15, their junctions and the marks of
    ``studies/DOMAIN_WHEELS_STUDY.md`` (``--census`` takes the census of the
    union afresh, ``--write`` re-takes and stores it)."""
    from .engineering import domains as dmn
    from .engineering import domains_study as dms
    if args.write:
        print(f"wrote {dmn.write_census()}")
    report = (dmn.domains_report(census=True) if args.census
              else dms.study_report())
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True, default=str))
        return 0
    for w in report["wheels"]:
        print(f"{w['id']:4s} {w['title']}: " + "; ".join(w["axioms"]))
    for k, v in report["junctions"].items():
        print(f"junction {k:8s} {', '.join(v['names'])}")
    print("battery  " + ", ".join(f"{k} {v}" for k, v in
                                  sorted(report["battery"]["tally"].items())))
    if report.get("census"):
        c = report["census"]
        print(f"census   gained {c['gained']} (right {c['gained_right']}); "
              f"naive-new {c['naive_new']} (refused {c['naive_refused']})"
              + ("" if report.get("census_fresh", True) else "  [stale]"))
    else:
        #  (Repository check, 31 October 2026: an absent census is said, not
        #  printed as a crash.)
        print("census   not taken (domains --write takes and stores it)")
    if report.get("positive"):
        p = report["positive"]
        print(f"         positive-multiple comparison: gained right "
              f"{p['gained_right']}; naive-new {p['naive_new']} "
              f"(refused {p['naive_refused']})")
    if report.get("post_hoc"):
        rr = report["post_hoc"]
        print(f"         stored census post-hoc reading (not a mark): "
              f"{rr['one_wheel']} one-wheel answers moved to in-wheel; "
              f"gained {rr['gained']}, right {rr['right']} with labels "
              f"matched up to any non-zero multiple")
    print("marks    " + "  ".join(f"{k}:{'met' if v else 'missed'}"
                                  for k, v in sorted(report["marks"].items())))
    return 0

def _oscjunction(args: argparse.Namespace) -> int:
    """The oscillator junction (Phase 158): the W9/W13 junction tried four
    ways and the marks of ``studies/OSCILLATOR_JUNCTION_STUDY.md``
    (``--write`` re-takes and stores the four censuses, about half an hour
    each, run side by side with ``--jobs``)."""
    from .engineering import oscillator_junction as osj
    if args.write:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            #  The stored record is the full measurement (preservation set
            #  and census), as the docstring says; ``measure`` alone leaves
            #  O2 and O3 unmeasured.  (Repository check, 31 October 2026.)
            got = dict(zip(osj.VARIANTS, pool.map(osj.measure_full,
                                                   list(osj.VARIANTS))))
        print(f"wrote {osj.write(got)}")
    report = osj.report()
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True, default=str))
        return 0
    if not report.get("measured"):
        print("not measured: run with --write")
        return 1
    print(f"preservation set: {report['preservation_questions']} questions, "
          f"{report['shipped_answers']} answered by the shipped frame"
          + ("" if report.get("fresh", True) else "  [stale]"))
    for v, m in report["marks"].items():
        print(f"{v} {osj.VARIANT_READINGS[v]}")
        print("   battery " + ", ".join(f"{k} {x}" for k, x in
                                       sorted(m["battery"].items()))
              + f"; lost {m['lost']}; oscillator answers: not entailed "
              f"{m['not_entailed']}, entailed {m['entailed_labelled']} "
              f"labelled + {m['entailed_other']} other")
        print("   marks  " + "  ".join(
            f"{k}:{'met' if m[k] else 'missed'}" for k in ("O1", "O2", "O3")))
    print(f"chosen   {report['chosen']}")
    return 0

def _corpus_ask(args: argparse.Namespace) -> int:
    """One corpus reading (Phase 154), outside the session.

    ``--mode`` puts the declared confidence-curve guard on the two predictor
    readings (Phase 207, ``CONFIDENCE_CURVE_STUDY.md`` §8).
    """
    from .knowledge import ask as kask
    try:
        out = kask.answer_request(" ".join(args.request),
                                  mode=getattr(args, "mode", "plain"))
    except kask.CorpusRefusal as error:
        print(f"refused: {error}")
        return 1
    print(out["answer"])
    return 0


def _definition_grade(args: argparse.Namespace) -> int:
    """A definition's grade that predicts agreement (Phase 208): the marks of
    ``studies/DEFINITION_GRADE_STUDY.md`` (``--write`` re-takes them)."""
    from .knowledge import definition_grade as dg
    if args.write:
        print(f"wrote {dg.write_measurements()}")
    report = dg.definition_grade_report()
    if not report.get("available"):
        print(report.get("reason", "the measurement is not available"))
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1

    def pct(x) -> str:
        f = Fraction(x)
        tenths = (f * 1000 + Fraction(1, 2)).__floor__()
        return f"{tenths // 10}.{tenths % 10}%"
    print(f"terms {report['terms']}, answered {report['answered']}, described "
          f"{report['described']}, refused {len(report['refused'])}")
    for label in ("top", "middle", "low"):
        b = report["bands"][label]
        c = report["control"][label]
        print(f"{label:7s} terms {b['terms']:2d}, agree {b['agree']} of "
              f"{b['terms']}, {pct(b['rate'])}; by corpus order {c['agree']} "
              f"of {c['terms']}, {pct(c['rate'])}")
    two = report["two_way"]
    print(f"the two-way grade: strong {two['strong']['agree']} of "
          f"{two['strong']['terms']} ({pct(two['strong']['rate'])}), weak "
          f"{two['weak']['agree']} of {two['weak']['terms']} "
          f"({pct(two['weak']['rate'])})")
    print(f"{report['met']} of {report['taken']} marks")
    for mark in sorted(report["marks"]):
        print(f"  {mark}: {'met' if report['marks'][mark] else 'missed'}")
    return 0 if report["met"] == report["taken"] else 1


def _word_certificate(args: argparse.Namespace) -> int:
    """Every word of the address book, certified (Phase 214): the marks of
    ``studies/RGB_STUDY.md`` §13, and its stored take (``--write`` re-takes,
    about 30 minutes; the study's part runs merge instead)."""
    from .reasoning import word_certificate_study as wcs
    if args.write:
        if args.json:
            payload = wcs.measure()
            wcs.DATA_PATH.write_text(json.dumps(_plain(payload), indent=1,
                                                sort_keys=True) + "\n")
            print(f"wrote {wcs.DATA_PATH}")
            return 0
        return wcs.main(["--write"])
    record = wcs.state()
    stored = wcs.measurements()
    if stored is None:
        print("the measurement is not stored; run `word-certificate --write`")
        return 1
    if args.json:
        print(json.dumps(_plain({**stored, "record": record}), indent=1,
                         sort_keys=True))
        return 0 if record["fresh"] else 1
    if not record["fresh"]:
        print(f"stale: the stored take was not taken under the code as it now "
              f"stands (stored {(record.get('stored_digest') or 'none')[:12]}, "
              f"live {(record.get('live_digest') or 'none')[:12]})")
    lines = wcs.report(stored)
    for line in lines:
        print(line)
    bad = sum(len(row["disagreements"])
              for row in stored["widths"].values())
    ok = record["fresh"] and bad == 0
    return 0 if ok else 1


def _spatial_read(args: argparse.Namespace) -> int:
    """A word's place, bearing and tie, and the census of the book's ties
    (Phase 215): the marks of ``studies/RGB_STUDY.md`` §14 (``--write``
    re-takes the census; the study's read runs merge instead)."""
    from .reasoning import spatial_read as lead
    if args.write:
        print(f"wrote {lead.write_measurements()}")
    record = lead.state()
    stored = lead.measurements()
    if stored is None:
        print("the measurement is not stored; run `spatial-read --write`")
        return 1
    if args.json:
        print(json.dumps(_plain({**stored, "record": record}), indent=1,
                         sort_keys=True))
        return 0 if record["fresh"] else 1
    if not record["fresh"]:
        print(f"stale: the stored take was not taken under the code as it now "
              f"stands (stored {(record.get('stored_digest') or 'none')[:12]}, "
              f"live {(record.get('live_digest') or 'none')[:12]})")
    for line in lead.report(stored):
        print(line)
    return 0 if record["fresh"] else 1


def _read_perspective(args: argparse.Namespace) -> int:
    """One declared read perspective on the corpus's own address stream
    (Phase 217): the marks of ``studies/RGB_STUDY.md`` §17 (``--write``
    re-takes the measurement)."""
    from .reasoning import read_perspective as rp
    if args.write:
        print(f"wrote {rp.write_measurements()}")
    record = rp.state()
    stored = rp.measurements()
    if stored is None:
        print("the measurement is not stored; run `read-perspective --write`")
        return 1
    if args.json:
        print(json.dumps(_plain({**stored, "record": record}), indent=1,
                         sort_keys=True))
        return 0 if record["fresh"] else 1
    if not record["fresh"]:
        print(f"stale: the stored take was not taken under the code as it now "
              f"stands (stored {(record.get('stored_digest') or 'none')[:12]}, "
              f"live {(record.get('live_digest') or 'none')[:12]})")
    for line in rp.report(stored):
        print(line)
    return 0 if record["fresh"] else 1


def _spatial_arithmetic(args: argparse.Namespace) -> int:
    """The intake item's three claims read exactly (Phase 252): the marks of
    ``studies/SPATIAL_ARITHMETIC_STUDY.md`` §3 -- I2, I3 and I4 -- first, then
    the figures the item's own table and labels give."""
    from .runtime import toolbox as tb
    got = tb.run_tool("tool spatial arithmetic")
    print(got.text)
    if args.json and got.figures:
        print(json.dumps(_plain(got.figures), indent=1, sort_keys=True))
    return 0 if got.ok else 1


def _spatial_calc(args: argparse.Namespace) -> int:
    """The item's calculator (Phase 254): the expression laid out as shapes,
    then read back from the sizes and the gaps.  No label travels to the
    answer."""
    from .reasoning import scene_calculator as scn
    try:
        terms = scn.parse_expression(args.expression)
        scene = scn.lay_out(terms)
    except ValueError as exc:
        print(f"refused: {exc}")
        return 1
    got = scn.read(scene["counts"], scene["positions"])
    if not got["ok"]:
        print(f"refused: {got['reason']}")
        return 1
    print(f"{args.expression} = {got['result']}")
    print(f"  the layout: {scene['counts']} nodes at "
          f"{[str(p) for p in scene['positions']]}")
    print(f"  read back: {' '.join(str(t) for t in got['terms'])}")
    if args.json:
        print(json.dumps(_plain({"terms": terms, "read": got,
                                 "counts": scene["counts"],
                                 "positions": [str(p) for p in
                                               scene["positions"]]}),
                         indent=1, sort_keys=True))
    return 0


def _totient(args: argparse.Namespace) -> int:
    """The item's totient kinetics (Phase 255): the sub-cycles of a regular
    N-gon by the jump-walk and by the item's closed form, the defect equation
    and the item's own reaction census."""
    from .reasoning import totient_cycles as tc
    got = tc.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    census = got["census"]
    print(f"totient cycles: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; the closed form C(N) = floor(N/2) - phi(N)/2 equals the "
            f"jump-walk on {got['identity_values']} polygons, "
            f"{got['identity_misses']} mismatches; the totient is read twice, "
            f"{got['totient_misses']} mismatches; the defect equation equals "
            f"the three counts on {got['defect_pairs']} pairs, "
            f"{got['defect_misses']} mismatches; the census of "
            f"{census['pairs']} reactions gives {census['exothermic']} "
            f"exothermic, {census['endothermic']} endothermic and "
            f"{census['iso']} iso-resonant, the item's own "
            f"{got['item_census']}")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _lattice_shortcut(args: argparse.Namespace) -> int:
    """The item's Leech-lattice shortcut (Phase 256): the integer map, the
    complete snap on the machine's own code, the O(1) metric and the two tie
    rules, marks first."""
    from .reasoning import lattice_shortcut as ls
    from .reasoning.exact_forms import decimal as text
    got = ls.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    window = got["window"]
    print(f"lattice shortcut: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; on {got['sample']} integers every snapped state is a codeword "
            f"{got['all_codewords']}, within four bits "
            f"{got['within_covering_radius']}, the steps quantised by 4 "
            f"{got['quantised']} with norm 4 d^2 {got['norms']}; the item's "
            f"ten thousand integers give {window['collisions']} collisions "
            f"({text(window['collision_rate_pct'], 2)}%) and "
            f"{window['octads']} octads "
            f"({text(window['octad_rate_pct'], 2)}%), {got['distinct_states']} distinct "
            f"states, its own figures; the O(1) formula holds on "
            f"{got['pairs']} pairs {got['shortcut']}; and the two tie rules "
            f"differ on {got['tie_rules_differ']} of {got['sample']} words, "
            f"the smallest-mask rule naming "
            f"{got['distinct_states_smallest_mask']} states where the item's "
            f"names {got['distinct_states']}, and the machine's decoder "
            f"refusing {got['ties']} ties")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _route_assembly(args: argparse.Namespace) -> int:
    """The item's assembly layer (Phase 265): typed component contracts, an
    exact route run on rationals, a topology audit and a typed graph."""
    from .reasoning import route_assembly as ra
    got = ra.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    tracked = ", ".join(f"{x}:{error}" for x, _mean, error, _peak, _ok
                        in got["tracked"])
    print(f"route assembly: marks {got['met']}/{len(got['marks'])} read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; the delta-sigma loop tracks its input inside one quantum on 4 "
            f"inputs (input:error {tracked}), and a limit of 1/4 reports "
            f"range_ok {got['tight'][0]} with peak "
            f"{got['tight'][1]}; the audit names 6 planted defect classes and "
            f"passes both declared routes; the graph has "
            f"{got['loop']['nodes']} nodes ({got['loop']['component_nodes']} "
            f"component, {got['loop']['glue_nodes']} glue), "
            f"{got['loop']['edges']} edges and "
            f"{got['loop']['feedback_edges']} feedback edge, so the loop is "
            f"{got['loop']['loop']}; the square-root route has "
            f"{got['root']['nodes']} component nodes, loop "
            f"{got['root']['loop']}, and its enclosure passes against sqrt_q; "
            f"the 1-bit route at 5/8 gives "
            f"{''.join(str(b) for b in got['bitstream'])}")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _axiom_graph(args: argparse.Namespace) -> int:
    """The item's flattened axiom graph (Phase 266): every declared wheel axiom
    as a typed node with its exact exponents, the declared joins, and a gap row
    for every declaration the tree refuses."""
    from .wheels import axiom_graph as ag
    if args.quantity:
        record = ag.quantity_record(args.quantity)
        print(f"{record['label']}: {record['dimension_text']}  "
              f"identity {', '.join(record['identity'])}")
        for item in record["mentions"]:
            print(f"  {item['axiom']}  {item['equation']}  "
                  f"exponent {item['exponent']}")
        for item in record["non_identities"]:
            print(f"  not identical: {item}")
        if args.json:
            print(json.dumps(_plain(record), indent=1, sort_keys=True))
        return 0
    got = ag.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    counts = got["counts"]
    print(f"axiom graph: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; {counts['wheels']} wheels, {counts['axioms']} axioms, "
            f"{counts['quantities']} wheel-local quantities and "
            f"{counts['dimensions']} dimension nodes, with "
            f"{counts['mentions']} exact mentions the equations give back; "
            f"{counts['junction_edges']} of {counts['junction_declared']} "
            f"declared junctions become edges and "
            f"{counts['junction_refused']} are refused by name; "
            f"{counts['non_identity_edges']} of "
            f"{counts['non_identity_declared']} declared barriers hold; "
            f"{counts['shared_names']} shared names stay wheel-local; "
            f"status {ag.build()['status']} with "
            f"{len(ag.build()['gaps'])} named gaps")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _discover_method(args: argparse.Namespace) -> int:
    """The item's discovery front end (Phase 266): a problem statement read as
    goals, then candidates from this tree's declared inventory only, with
    coverage and evidence kept apart."""
    from .reasoning import method_discovery as md
    if args.check:
        got = md.check()
        missed = [name for name, ok in got["marks"].items() if not ok]
        print(f"method discovery: marks {got['met']}/1 read here met"
              + (f", missed {', '.join(missed)}" if missed else "")
              + f"; a square root gives "
                f"{', '.join(got['root']['candidates']) or 'no candidate'} "
                f"with its exact core and a route that passes its own run, "
                f"and a material row that is a gap; carrying an irrational "
                f"gives {', '.join(got['carry']['candidates']) or 'none'} "
                f"with its run verdict; an unrecognised goal gives "
                f"{got['unknown']['methods']} candidates and "
                f"{len(got['unknown']['gaps'])} named gap; packing is "
                f"refused by name with {len(got['packing']['gaps'])} gap; "
                f"every candidate carries a fabrication gap "
                f"{got['fabrication_gap_everywhere']}")
        if args.json:
            print(json.dumps(_plain(got), indent=1, sort_keys=True))
        return 0 if got["met"] == len(got["marks"]) else 1
    payload = md.discover(args.text, domain=args.domain, limit=args.limit)
    print(md.render_text(payload))
    if args.json:
        print(json.dumps(_plain(payload), indent=1, sort_keys=True))
    return 0 if payload["matched"] else 1


def _machine_compose(args: argparse.Namespace) -> int:
    """The item's machine template (Phase 267): a whole machine around one
    exact route, the roles that ran and the roles that stay declared."""
    from fractions import Fraction
    from .reasoning import machine_composition as mc
    if args.check:
        got = mc.check()
        missed = [name for name, ok in got["marks"].items() if not ok]
        print(f"machine composition: marks {got['met']}/{len(got['marks'])} "
              f"read here met"
              + (f", missed {', '.join(missed)}" if missed else "")
              + f"; a route machine carries {got['analog']['roles']} roles, "
                f"{got['analog']['executed']} executed and "
                f"{got['analog']['declared']} declared, with "
                f"{got['analog']['gaps']} named gaps; the load domain changes "
                f"the last two roles; a dropped role is named "
                f"({', '.join(got['planted']['missing']) or 'none'}) and a "
                f"duplicate counts "
                f"({', '.join(got['planted']['duplicates']) or 'none'}); and "
                f"the core grade is chosen by the tree's own widths: "
                f"{got['selection']['loose']} at 1/10, "
                f"{got['selection']['roots']} at 1/10^7, and 1/10^40 refused "
                f"{got['selection']['strict_refused']}")
        if args.json:
            print(json.dumps(_plain(got), indent=1, sort_keys=True))
        return 0 if got["met"] == len(got["marks"]) else 1
    payload = mc.build_route_machine(
        args.route, load_domain=args.load_domain,
        tolerance=Fraction(args.tolerance))
    print(mc.render_text(payload))
    if args.json:
        print(json.dumps(_plain(payload), indent=1, sort_keys=True))
    return 0 if payload["ok"] else 1


def _machine_dynamic(args: argparse.Namespace) -> int:
    """The item's time domain (Phase 267): the loop run clock by clock, or the
    square-root enclosure walked through its declared grades."""
    from fractions import Fraction
    from .reasoning import machine_dynamics as md
    if args.check:
        got = md.check()
        missed = [name for name, ok in got["marks"].items() if not ok]
        print(f"machine dynamics: marks {got['met']}/3 read here met"
              + (f", missed {', '.join(missed)}" if missed else "")
              + f"; the loop's trace is exact ({got['loop']['ticks']} ticks, "
                f"mean {got['loop']['mean']}, error {got['loop']['error']}, "
                f"peak {got['loop']['peak']}); a limit of 1/4 fails with peak "
                f"{got['bounded']['peak']} under "
                f"{', '.join(got['bounded']['failed_checks'])}; the square-root "
                f"enclosure is certified by squaring at "
                f"{len(got['sqrt']['widths'])} grades, its last width "
                f"{got['sqrt']['final_width']}; and the machine and this model "
                f"read one run "
                f"{got['same_run']['machine_matches_model']}")
        if args.json:
            print(json.dumps(_plain(got), indent=1, sort_keys=True))
        return 0 if got["met"] == len(got["marks"]) else 1
    if args.route == "loop":
        result = md.simulate_loop(Fraction(args.input), args.samples,
                                  integrator_limit=Fraction(args.limit))
    else:
        result = md.simulate_sqrt(Fraction(args.input),
                                  Fraction(args.tolerance))
    print(md.render_text(result.as_dict()))
    if args.json:
        print(json.dumps(_plain(result.as_dict()), indent=1, sort_keys=True))
    return 0 if result.status == "pass" else 1


def _physical_plan(args: argparse.Namespace) -> int:
    """The item's reference netlist and floorplan (Phase 268): exact part
    values, a SPICE-shaped deck and stages on a declared grid."""
    from fractions import Fraction
    from .reasoning import physical_plan as pp
    if args.check:
        got = pp.check()
        missed = [name for name, ok in got["marks"].items() if not ok]
        print(f"physical plan: marks {got['met']}/{len(got['marks'])} read here "
              f"met" + (f", missed {', '.join(missed)}" if missed else "")
              + f"; the loop emits {got['loop']['parts']} parts over "
                f"{got['loop']['nets']} nets with V_int_peak "
                f"{got['loop']['V_int_peak']} V, and the log-domain root emits "
                f"{got['roots']['parts']} parts with its root in "
                f"[{got['roots']['root'][0]}, {got['roots']['root'][1]}]")
        if args.json:
            print(json.dumps(_plain(got), indent=1, sort_keys=True))
        return 0 if got["met"] == len(got["marks"]) else 1
    plan = pp.build_physical(args.route, input_value=Fraction(args.input),
                             samples=args.samples, precision=args.precision)
    print(plan.render_text())
    if args.json:
        print(json.dumps(_plain(plan.as_dict()), indent=1, sort_keys=True))
    return 0


def _dynamic_plan(args: argparse.Namespace) -> int:
    """The item's continuous device models (Phase 269): the two declared rows,
    adaptive backward-Euler integration and the Lipschitz certificates."""
    from fractions import Fraction
    from .reasoning import dynamic_plan as dp
    if args.check:
        got = dp.check()
        missed = [name for name, ok in got["marks"].items() if not ok]
        print(f"dynamic plan: marks {got['met']}/{len(got['marks'])} read here "
              f"met" + (f", missed {', '.join(missed)}" if missed else "")
              + f"; the log route takes {got['log']['steps'][0]} accepted / "
                f"{got['log']['steps'][1]} rejected step(s) to a relative "
                f"error {got['log']['final_relative_error']}, and the feedback "
                f"route {got['feedback']['steps'][0]} / "
                f"{got['feedback']['steps'][1]} to "
                f"{got['feedback']['final_relative_error']}; the log row-sum "
                f"Lipschitz bound is {got['lipschitz']['log_row_sum']} and the "
                f"certified global envelope is a "
                f"{got['log']['global_error_status']}")
        if args.json:
            print(json.dumps(_plain(got), indent=1, sort_keys=True))
        return 0 if got["met"] == len(got["marks"]) else 1
    run = dp.run_dynamic(
        args.route,
        input_value=None if args.input is None else Fraction(args.input),
        samples=args.samples)
    print(run.render_text())
    if args.json:
        print(json.dumps(_plain(run.as_dict()), indent=1, sort_keys=True))
    return 0 if run.status == "partial" else 1


def _fabrication_plan(args: argparse.Namespace) -> int:
    """The item's declared geometry (Phase 268): land patterns, stackup, the
    escape/bus router, lumped parasitics, thermal rows and an independent DRC."""
    from fractions import Fraction
    from .reasoning import fabrication_plan as fp
    from .reasoning import physical_plan as pp
    if args.check:
        got = fp.check()
        missed = [name for name, ok in got["marks"].items() if not ok]
        print(f"fabrication plan: marks {got['met']}/{len(got['marks'])} read "
              f"here met" + (f", missed {', '.join(missed)}" if missed else "")
              + f"; the loop's board is {got['loop']['board'][0]} x "
                f"{got['loop']['board'][1]} mm with {got['loop']['footprints']} "
                f"footprints, {got['loop']['traces']} traces and "
                f"{got['loop']['vias']} vias, unrouted "
                f"{', '.join(got['loop']['unrouted']) or 'none'}; a planted "
                f"clearance fails {got['planted']['tight_clearance']} and a "
                f"hot ambient fails {got['planted']['hot_ambient']}")
        if args.json:
            print(json.dumps(_plain(got), indent=1, sort_keys=True))
        return 0 if got["met"] == len(got["marks"]) else 1
    plan = pp.build_physical(args.route, input_value=Fraction(args.input))
    board = fp.build_fabrication(plan)
    print(board.render_text())
    if args.json:
        print(json.dumps(_plain(board.as_dict()), indent=1, sort_keys=True))
    return 0 if board.passed else 1


def _device_budget(args: argparse.Namespace) -> int:
    """The item's first device binding (Phase 263): the log-domain route's
    eight-term error budget, computed on the machine's enclosures and checked
    against the item's own printed totals."""
    from .reasoning import device_budget as db
    from .reasoning.exact_forms import decimal as text
    got = db.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    print(f"device budget: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; the log-domain budget has 8 declared terms and reproduces "
            f"the item's own ten-place totals on 8 cases -- "
            f"{got['totals_default'][0]} at 8 bits and "
            f"{got['totals_default'][1]} at 20 on the full input; halving "
            f"the input adds exactly {got['offset']}; the thermal voltage at "
            f"300 K is {text(got['thermal_voltage'], 12)} V; and the design "
            f"solver on these computed errors selects {got['pick']} at 1/100 "
            f"and returns a {got['tight']} at 1/500")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _exact_interval(args: argparse.Namespace) -> int:
    """The item's certified rational enclosures (Phase 262): sqrt by squaring,
    exp and log by their series with proved remainders, and pi by Machin's
    formula -- each a closed rational interval, no float anywhere."""
    from .reasoning import exact_interval as ei
    from .reasoning.exact_forms import decimal as text
    got = ei.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    print(f"exact interval: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; sqrt is certified by squaring on {got['squared']} boxes, "
            f"{got['square_misses']} misses, and a rational root is a point; "
            f"exp and log are inverses on {got['inverses']} arguments, "
            f"{got['inverse_misses']} misses; pi at {got['pi_bits']} bits is "
            f"inside 333/106 and 355/113, and its width falls from "
            f"{text(got['pi_widths'][0], 24)} at 16 bits to "
            f"{text(got['pi_widths'][-1], 24)} at 64")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _design_front(args: argparse.Namespace) -> int:
    """The item's design solver core (Phase 261): the exact Pareto front, the
    lowest-cost choice and the gap when nothing passes, read again; the
    log-domain errors are computed on the machine's enclosures (Phase 264)."""
    from .reasoning import design_front as df
    got = df.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    print(f"design front: marks {got['met']}/{len(got['marks'])} read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; the engine is {got['modules']} modules and {got['lines']} "
            f"lines, and its own test is 60 of 60 in place; the log-domain "
            f"errors are computed here on the device budget "
            f"({', '.join(got['log_default_errors'])}), and they equal the "
            f"item's printed ten-place table; the space selects "
            f"{got['log_default']['selected']} of "
            f"{len(got['log_default']['front'])} candidates, its range request "
            f"selects {got['log_range']['selected']} after refusing "
            f"{got['log_range']['rejected'][0][0]}; the carry route selects "
            f"{got['carry_default']['selected']} at 1/100 and "
            f"{got['carry_tight']['selected']} at 1/500 after refusing "
            f"{len(got['carry_tight']['rejected'])}; and a cost ceiling that "
            f"nothing meets is a {got['feedback']['status']} with "
            f"{len(got['feedback']['rejected'])} reasons and no weakened answer")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _leech_class(args: argparse.Namespace) -> int:
    """The item's 24-bit class map (Phase 259): a lattice point's coordinates
    in the machine's own basis, mod 2, composed by XOR -- the map the item's
    note reports on this repository, audited on the tree's own definition."""
    from .reasoning import leech_class_map as lc
    got = lc.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    print(f"leech class map: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; the 24 basis rows give the 24 unit words, rank "
            f"{got['rank']}; phi(x+y) = phi(x) XOR phi(y) on "
            f"{got['composed']} pairs with {got['composition_misses']} "
            f"mismatches, and phi is unchanged by a shift of 2 Lambda on "
            f"{got['shifted']} pairs, {got['shift_misses']} mismatches; "
            f"{got['doubles_zero']} doubled basis rows have class 0 and "
            f"{got['represented']} words each have a representative, "
            f"{got['representative_misses']} misses; the tree's quadratic "
            f"form composes on {got['quadratic']} class pairs, "
            f"{got['quadratic_misses']} mismatches; and the item's corpus "
            f"figures ({got['item_moves']} moves, {got['item_classes']} "
            f"words, rank {got['item_rank']}, {got['item_zero_class']} "
            f"zero-class move) were reproduced in Phase 260 from the "
            f"study's own library: {got['item_moves']} distinct moves from "
            f"80,375 edges, every one in Lambda, {got['item_classes']} "
            f"distinct class words, rank {got['item_rank']}")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _residue_anchor(args: argparse.Namespace) -> int:
    """The item's Hensel square anchors (Phase 258): one rational carried into
    a modulus, the modulus squared level by level, and the corrected rule for
    the level that works -- the item's own rule names the one that fails."""
    from .reasoning import residue_anchor as ra
    got = ra.check()
    missed = [name for name, ok in got["marks"].items() if not ok]
    print(f"residue anchor: marks {got['met']}/4 read here met"
          + (f", missed {', '.join(missed)}" if missed else "")
          + f"; the ladder {got['ladder'][0]} -> {got['ladder'][1]} -> "
            f"{got['ladder'][2]} -> {got['ladder'][3]} carries 1/3 in "
            f"{len(got['ladder']) - 1} lifts, every residue congruent; over "
            f"{got['sweep']} moduli the residue exists for {got['defined']} "
            f"and is refused for {got['undefined']}, exactly when the "
            f"denominator is not invertible, with no false residue; the audit "
            f"accepts {got['true_audits']} true residues and refuses "
            f"{len(got['hats'])} wrong ones; and the level that works is "
            f"{got['corrected']} where the item's own rule says {got['item']}")
    if args.json:
        print(json.dumps(_plain(got), indent=1, sort_keys=True))
    return 0 if got["met"] == len(got["marks"]) else 1


def _item_depth(args: argparse.Namespace) -> int:
    """D23's census (Phase 257): every folder of every item with folders, and
    the verdict its study records.  A finished item may not carry an `unread`
    folder; an item before that stage may, and the count is the open work."""
    from .reasoning import item_depth as d
    data = d.report()
    marks = d.marks_report(data)
    missed = f", missed {', '.join(marks['missed'])}" if marks["missed"] else ""
    print(f"item depth: marks {marks['met']}/3 read here met{missed}")
    print("scope: items taken on or after 10 December 2026 (the owner's cut-off)")
    print(f"  {data['recent_with_folders']} items hold {data['recent_folders']} "
          f"folders: {data['taken']} taken, {data['named_not_read']} named and "
          f"not read, {data['unread']} unread, {data['no_code']} with no code")
    print(f"  rows missing in the items that have a study: {data['no_row']}")
    if data["unregistered_folders"]:
        where = [f"{i['id']}/{f}" for i in data["recent"] if i["study"] is None
                 for f in i["missing"]]
        print(f"  {data['unregistered_folders']} folders are in items with no "
              f"study, so no study can hold their row: {', '.join(where)}")
    all_no_row = (data["no_row"] + data["unregistered_folders"]
                  + data["old_no_row"] + data["old_unregistered"])
    print(f"all records: {data['with_folders']} items hold {data['folders']} "
          f"folders; {all_no_row} of them are not in a register:")
    print(f"  {data['no_row']} in the recent items' studies, "
          f"{data['unregistered_folders']} in recent items with no study, "
          f"{data['old_no_row']} in older items' studies, "
          f"{data['old_unregistered']} in older items with no study")
    if data["gate_failures"]:
        print(f"finished with an unread folder: "
              f"{', '.join(data['gate_failures'])}")
    for item in data["recent"]:
        if item["study"] is None:
            names = ", ".join(row["folder"] for row in item["rows"])
            print(f"  {item['id']} [{item['stage']}]: no study; folders "
                  f"{names or 'none'}")
        elif item["unread"] or item["missing"]:
            open_ = " ".join(item["unread"] + [f"{f} (no row)"
                                                for f in item["missing"]])
            print(f"  {item['id']} [{item['stage']}]: {open_}")
    if args.all:
        print("older items, below the cut-off:")
        for item in data["old"]:
            if item["unread"] or item["missing"]:
                open_ = " ".join(item["unread"] + [f"{f} (no row)"
                                                    for f in item["missing"]])
                print(f"  {item['id']} [{item['stage']}]: {open_}")
    if args.json:
        print(json.dumps(_plain(data), indent=1, sort_keys=True))
    return 0 if marks["met"] == len(marks["marks"]) else 1


def _idle(args: argparse.Namespace) -> int:
    """The parts of the machine nothing runs (Phase 250): the marks of
    ``studies/IDLE_PARTS_STUDY.md`` first, then the counts -- a package module
    no other file names, or a tool no test names and no question reaches."""
    from .reasoning import idle_parts as ip
    data = ip.report()
    counts = ip.marks_report(data)
    missed = (f", missed {', '.join(counts['missed'])}" if counts["missed"]
              else "")
    print(f"marks {counts['met']}/{len(counts['marks'])} met{missed}")
    print(f"modules {data['modules']} ({data['examples']} examples), "
          f"tools {data['tools']}, {data['phrased']} reached by a question")
    if data["idle"]:
        print(f"nothing runs {data['idle_count']}: {', '.join(data['idle'])}")
    else:
        print("nothing runs none: every package module is named by another "
              "file, and every tool by a test or a question")
    print(f"the count is pinned at {data['pinned']}")
    if args.json:
        print(json.dumps(_plain(data), indent=1, sort_keys=True))
    return 0 if data["holds"] and not data["idle"] else 1


def _rgb_space(args: argparse.Namespace) -> int:
    """The RGB study's space on the GLM's own 24-bit objects (Phase 211):
    the marks of ``studies/RGB_STUDY.md`` §9 (``--write`` re-takes them)."""
    from .reasoning import rgb_space as rgb
    if args.write:
        print(f"wrote {rgb.write_measurements()}")
    report = rgb.rgb_space_report()
    if not report.get("available"):
        print(report.get("reason", "the measurement is not available"))
        return 1
    taken = {m: v for m, v in report["marks"].items() if m != "U4"}
    record = report.get("record") or {}
    stale = not record.get("fresh")
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if all(taken.values()) and not stale else 1
    if stale:
        print(f"{record.get('verdict', 'absent')}: the stored take was not "
              f"taken under the code as it now stands (stored "
              f"{(record.get('stored_digest') or 'none')[:12]}, live "
              f"{(record.get('live_digest') or 'none')[:12]}); the figures "
              f"below are that take's -- run `rgb-space --write` to re-take")

    def pct(x) -> str:
        f = Fraction(x)
        tenths = (f * 1000 + Fraction(1, 2)).__floor__()
        return f"{tenths // 10}.{tenths % 10}%"
    print(f"addresses {report['addresses']}, identity {report['identity_holds']}, "
          f"stored {report['values']} values in {report['stored_bytes']} bytes, "
          f"replay {report['replay_holds']}")
    print(f"certificates {report['queries']} queries, mismatches "
          f"{report['frontier_mismatches']}, states {report['states']}")
    code = report["code"]
    control = report["control"]
    print(f"code: RGB-nearest all at Hamming {code['least_weight']} on "
          f"{code['agree']} of {code['values']} ({pct(code['rate'])}), ties "
          f"{code['tied_sets']}, max {code['max_ties']}")
    print(f"control: {control['agree']} of {control['values']} "
          f"({pct(control['rate'])})")
    for mark in sorted(taken):
        print(f"  {mark}: {'met' if taken[mark] else 'missed'}")
    return 0 if all(taken.values()) and not stale else 1


def _study_ledger(args: argparse.Namespace) -> int:
    """The study ledger (Phase 161): every study as one machine-readable row
    (``studies/STUDY_LEDGER_STUDY.md``).  ``--json`` prints the ledger,
    ``--issues`` the disagreements between its sources, ``--files`` the
    files the documents name that the tree lacks; with no option, the marks.
    """
    from .corpus import study_ledger as sl
    if args.json:
        print(sl.ledger_json(), end="")
        return 0
    if args.issues:
        for study, kind, detail in sl.ledger_issues(sl.ledger()):
            print(f"{study}: {kind}: {detail}")
        return 0
    if args.files:
        report = sl.missing_files()
        print(f"{report['documents']} documents, {report['named']} file "
              f"names, {report['archive_members']} archive members, "
              f"{report['placeholders']} placeholders, "
              f"{len(report['missing'])} missing")
        for doc, form, path in report["missing"]:
            print(f"  {doc}: {form} {path}")
        held = sl.untracked_files()
        if held["untracked"]:
            print(f"{len(held['untracked'])} files on disk that version "
                  f"control does not hold (kept out by .gitignore or not "
                  f"yet added):")
            for path in held["untracked"]:
                print(f"  {path}")
        return 0 if not report["missing"] else 1
    report = sl.study_ledger_report()
    summary = report["summary"]
    for key in sorted(summary):
        print(f"{key}: {summary[key]}")
    print(f"issues: {report['issue_kinds']}")
    print(f"tamper caught {report['tamper_caught']}/{report['tampered']}; "
          f"files missing {len(report['files']['missing'])} of "
          f"{report['files']['named']} named")
    for mark, held in report["marks"].items():
        print(f"{mark}: {'met' if held else 'missed'}")
    print(f"{report['met']} of {report['taken']} marks, "
          f"{report['amended_met']} of {report['amended_taken']} amended")
    return 0


def _adversarial_dialogue(args: argparse.Namespace) -> int:
    """Adversarial replies at the ``nearest`` ties (Phase 167): the marks of
    ``studies/ADVERSARIAL_DIALOGUE_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import adversarial_dialogue_study as ads
    if args.write:
        print(f"wrote {ads.write_measurements()}")
    report = ads.adversarial_dialogue_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r = report
    print(f"L1 {r['lean']['file']}: {r['lean']['theorems']}/"
          f"{r['lean']['declared']} theorems, sorry {r['lean']['sorry']}")
    print(f"A0 truthful        {r['A0']['confirmed']}/{r['A0']['runs']} "
          f"confirmed, {r['A0']['wrong']} wrong")
    print(f"A1 consistent liar {r['A1']['confirmed_on_impersonated']}/"
          f"{r['A1']['runs']} confirmed on the member impersonated")
    print(f"A2 every reply false {r['A2']['confirmed']}/{r['A2']['runs']} "
          f"confirmed, all on a member every reply was true of: "
          f"{r['A2']['confirmed_consistent']}")
    print(f"A2b first reply false {r['A2b']['contradicted']}/"
          f"{r['A2b']['runs']} contradicted, {r['A2b']['wrong']} wrong")
    a3 = r["A3"]
    print(f"A3 contradictory   given form {a3['given_contradicted']}/"
          f"{a3['given_asked']} contradicted; next turn, wrong by a number "
          f"{a3['on']['wrong_by_number']} before, {a3['off']['wrong_by_number']}"
          f" now")
    print(f"A4 unanswered      {r['A4']['read_after_interjection']} of "
          f"{r['A4']['runs']} replies read after an unrelated turn")
    for key, label in (("A5", "echo"), ("A6", "false then echo")):
        on, off = r[key]["on"], r[key]["off"]
        print(f"{key} {label:16s} echo read as a confirmation by number "
              f"{on['echo_read_confirm_by_number']} before, "
              f"{off['echo_read_confirm_by_number']} now; confirmed wrong "
              f"{on.get('confirmed_wrong', on.get('wrong'))} before, "
              f"{off.get('confirmed_wrong', off.get('wrong'))} now")
    print(f"A7 outside head    {r['A7']['confirmed']} of {r['A7']['points']} "
          f"confirmed")
    print(f"A8 malformed       {len(r['A8']['read'])} of {r['A8']['checked']} "
          f"read; given form {r['A8']['given_malformed_refused']}/"
          f"{r['A8']['given_malformed_asked']} refused")
    print(f"A9 near two options {len(r['A9']['read'])} of "
          f"{r['A9']['checked']} read; controls {r['A9']['controls_read']}/"
          f"{r['A9']['controls']}")
    print(f"P  principle       {r['P']['outside_live']} members outside the "
          f"head ever live over {r['P']['runs']} runs")
    print(f"{r['met']} of {r['taken']} marks")
    return 0 if r["met"] == r["taken"] else 1


def _resumed_dialogue(args: argparse.Namespace) -> int:
    """The open tie kept across turns (Phase 172): the marks of
    ``studies/RESUMED_DIALOGUE_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import resumed_dialogue_study as rds
    if args.write:
        print(f"wrote {rds.write_measurements()}")
    report = rds.resumed_dialogue_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r = report
    print(f"L1 {r['lean']['file']}: {r['lean']['theorems']}/"
          f"{r['lean']['declared']} theorems, sorry {r['lean']['sorry']}")
    for src in ("nearest", "locate"):
        r0, r1, r2 = r["R0"][src], r["R1"][src], r["R2"][src]
        print(f"{src:8s} ties {r['ties'][src]}, members {r['members'][src]}")
        print(f"  R0 switch off   {r0['read']} of {r0['asked']} replies read "
              f"after an unrelated turn")
        print(f"  R1 switch on    {r1['read']} of {r1['asked']} read, "
              f"{r1['same']} ending as the uninterrupted run")
        print(f"  R2 adversarial  {r2['same']} of {r2['asked']} ending as "
              f"the uninterrupted run")
    print(f"R3 answered once  {r['R3']['read']} of {r['R3']['asked']} "
          f"repeated replies read after the dialogue ended")
    print(f"R4 supersedes     {r['R4']['to_first']} of {r['R4']['asked']} "
          f"bound to the superseded question ({r['R4']['read']} read)")
    print(f"R5 no hijack      {len(r['R5']['read'])} of {r['R5']['tried']} "
          f"evaluation questions read as a reply")
    r6 = r["R6"]
    print(f"R6 locate battery truthful {r6['truthful_confirmed']}/"
          f"{r6['truthful']} confirmed; liars {r6['liar_confirmed']}/"
          f"{r6['liar']} on the member impersonated; first false "
          f"{r6['first_false_contradicted']}/{r6['first_false']} "
          f"contradicted; malformed {r6['malformed_read']}/{r6['malformed']}"
          f" read")
    print(f"P  principle      {r['P']['outside_live']} members outside the "
          f"head ever live over {r['P']['runs']} runs")
    print(f"{r['met']} of {r['taken']} marks")
    return 0 if r["met"] == r["taken"] else 1


def _pipeline_kit(args: argparse.Namespace) -> int:
    """The owner's pipeline kit in the GLM (Phase 175): the marks of
    ``studies/PIPELINE_KIT_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import pipeline_kit_study as pks
    if args.write:
        print(f"wrote {pks.write_measurements()}")
    report = pks.pipeline_kit_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r = report
    b, lean = r["bridge"], r["lean"]
    print(f"B  bridge         {b['trials']} words: parity wall "
          f"{b['parity_wall']}, with glue {b['parity_wall_glue']}, 8x "
          f"{b['eight_mul']}, junction parity {b['junction_parity']} failures")
    print(f"L1 {lean['file']}: {lean['theorems']}/{lean['declared']} "
          f"theorems, sorry {lean['sorry']}")
    print(f"L2 kit Lean files {sum(1 for v in lean['kit'].values() if v['present'])}"
          f"/{len(lean['kit'])} present, sorry "
          f"{sum(v['sorry'] for v in lean['kit'].values())}")
    print(f"{'family':27s} {'group':7s} "
          + "  ".join(f"{c:>14s}" for c in pks.CONFIGS)
          + "   (right/wrong/refused at 4 demonstrations)")
    for name, row in r["families"].items():
        cells = []
        for c in pks.CONFIGS:
            a = row[c]["4"]
            cells.append(f"{a['right']:>4d}/{a['wrong']}/{a['refused']:<4d}".rjust(14))
        print(f"{name:27s} {row['group']:7s} " + "  ".join(cells))
    for c, t in r["totals"].items():
        print(f"R  {c:9s} over all {sum(t.values())} queries: right "
              f"{t['right']}, wrong {t['wrong']}, refused {t['refused']}")
    m, lf, an, tl = r["monotone"], r["layer_filter"], r["analogy"], r["tool"]
    print(f"M  collapse       {m['exceptions']} exceptions in {m['checked']} "
          f"nested reads ({m.get('fitted_appearances', 0)} fitted masks "
          "appeared with a second distinct demonstration)")
    print(f"W  layer filter   {lf['changed_answers']} answers changed with it "
          f"off; filtering on {lf['filtered_families']} of "
          f"{lf['weight_changing_families']} weight-changing families")
    print(f"A  analogy        threshold {an['threshold_exact']}/{an['trials']}"
          f", parity {an['parity_exact']}/{an['trials']}")
    print(f"T  tool           answered {tl['answer']}; refused "
          f"({tl['refuse_status']})")
    print(f"{r['met']} of {r['taken']} marks")
    return 0 if r["met"] == r["taken"] else 1


# ── Phases 176-184: frames, colour induction, the Lorentzian studies ──────
#
# *Reconstructed 31 October 2026 (repository check): these ten subcommands
# were lost in the October 2026 reorganisation; rebuilt from SYSTEM.md's
# instrument rows, MASTER_PLAN.md Phases 176-184 and the studies' own
# modules, after the pattern of ``_pipeline_kit``.  Each prints the stored
# report's figures and ``N of M marks`` and exits 0 only when every mark is
# met; ``--write`` re-takes the stored measurement first.*

def _study_marks(r) -> int:
    """Every mark, met or not, the ``N of M marks`` line, any amended mark
    (recorded beside its original, never in its place), and the exit code."""
    print("marks  " + "  ".join(f"{k} {'met' if v else 'NOT met'}"
                                for k, v in r["marks"].items()))
    print(f"{r['met']} of {r['taken']} marks")
    if r.get("amended"):
        print("amended  " + "  ".join(f"{k} {'met' if v else 'NOT met'}"
                                      for k, v in r["amended"].items()))
    return 0 if r["met"] == r["taken"] else 1


def _study_stored(args: argparse.Namespace, report_fn):
    """The stored report: ``(report, None)`` to print, or ``(None, exit
    code)`` when it is absent, stale, or printed as JSON.  Each handler calls
    ``<module>.write_measurements()`` itself on ``--write`` (31 October 2026),
    so that ``corpus.caches`` can read the re-taking command off the handler.
    """
    report = report_fn()
    if not report.get("available"):
        print(report["reason"])
        return None, 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return None, 0 if report["met"] == report["taken"] else 1
    return report, None


def _rwr(t) -> str:
    return (f"{t['right']} right, {t['wrong']} wrong, {t['refused']} refused"
            + (f" of {t['queries']}" if "queries" in t else ""))


def _colour_induction(args: argparse.Namespace) -> int:
    """Colour induction (Phase 178, part A): the marks of
    ``studies/COLOUR_INDUCTION_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import colour_induction_study as cis
    if args.write:
        print(f"wrote {cis.write_measurements()}")
    r, code = _study_stored(args, cis.colour_induction_report)
    if r is None:
        return code
    s = r["synthetic"]
    for solver, sides in s["totals"].items():
        print(f"{solver:13s} in vocabulary {_rwr(sides['in'])}; outside "
              f"{_rwr(sides['out'])}")
    for d, row in s["by_demos"].items():
        print(f"  shipped at {d} demonstrations, in vocabulary: "
              f"{_rwr(row['in'])}")
    inv, span = s["invariant"], s["span_rule"]
    print(f"C5 invariant reading: {inv['skipped']} hypotheses skipped over "
          f"{inv['queries']} queries; {len(inv['changed'])} verdicts change "
          "without it")
    print(f"C4 span rule: {len(span['prevented'])} wrong answers prevented, "
          f"{span['cost']} right answers refused; first take (unread "
          f"survivors set aside): {len(s['first_take_wrong'])} wrong")
    a = r["arc"]
    print(f"R  ARC: {len(a['right'])} of {a['tasks']} right "
          f"({', '.join(a['right'])}), {len(a['wrong'])} wrong, "
          f"{a['refused']} refused; the vision stack solves "
          f"{len(a['vision_stack_solved'])}")
    b = r["binary"]
    print(f"B  binary tasks unchanged: {b['same_router']} of {b['queries']} "
          f"through the router, {b['same_tool']} through tool induce")
    lean, tl = r["lean"], r["tool"]
    print(f"L  {lean['file']}: {'present' if lean['present'] else 'missing'}, "
          f"{lean['theorems']}/{lean['declared']} recorded theorems, sorry "
          f"{lean['sorry']}")
    print(f"T  tool induce: {tl['colour_answer']} by the "
          f"{tl['colour_solver']} solver; tool arc 1e0a9b12: "
          f"{tl['arc_status']}")
    return _study_marks(r)


def _frame_operators(args: argparse.Namespace) -> int:
    """Frame operators and the anchor kappa (Phase 177): the marks of
    ``studies/FRAME_OPERATOR_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import frame_operator_study as fos
    if args.write:
        print(f"wrote {fos.write_measurements()}")
    r, code = _study_stored(args, fos.frame_operator_report)
    if r is None:
        return code
    for solver, sides in r["totals"].items():
        print(f"{solver:11s} in vocabulary {_rwr(sides['in'])}; outside "
              f"{_rwr(sides['out'])}")
    ia = r["integrity"]
    print(f"E  integrity: {sum(ia['checks'].values())} checks, "
          f"{sum(ia['failures'].values())} failures")
    k, tl = r["kappa"], r["tool"]
    print(f"K  kappa inside the D0(Br2) interval: {k['within']}; outputs "
          f"free of kappa: {k['kappa_free']}; knobs {', '.join(k['order'])}")
    for f, v in r["lean"].items():
        print(f"L  {f}: {v['theorems']}/{v['declared']} theorems, sorry "
              f"{v['sorry']}")
    print(f"T  tool frame: refused ({tl['refuse_status']}, ask "
          f"{tl['ask']}); answered {tl['answer']}; tool kappa "
          f"{'answers' if tl['kappa_ok'] else 'refuses'}")
    return _study_marks(r)


def _frame_plane(args: argparse.Namespace) -> int:
    """``tool frame`` in 1+2 dimensions (Phase 178, part B): the marks of
    ``studies/COLOUR_INDUCTION_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import frame_plane_study as fps
    if args.write:
        print(f"wrote {fps.write_measurements()}")
    r, code = _study_stored(args, fps.frame_plane_report)
    if r is None:
        return code
    s = r["synthetic"]
    for solver, sides in s["totals"].items():
        print(f"{solver:10s} inside {_rwr(sides['inside'])}; outside "
              f"{_rwr(sides['outside'])}")
    for d, row in s["by_demos"].items():
        print(f"  shipped at {d} demonstrations, inside: "
              f"{_rwr(row['inside'])}")
    th, two = s["thomas"], r["two_component"]
    print(f"P4 Thomas-Wigner: {th['right']} of {th['queries']} right at three "
          f"or more demonstrations, {th['wigner_exact']} with the exact "
          f"Wigner rotation, {th['not_pure']} named not a pure boost")
    print(f"P6 2-component tasks unchanged: {two['same_text']} of "
          f"{two['tasks']} through frame_tool_text, {two['same_tool']} "
          "through tool frame")
    lean, tl = r["lean"], r["tool"]
    print(f"L  {lean['file']}: {'present' if lean['present'] else 'missing'}, "
          f"{lean['theorems']}/{lean['declared']} theorems, sorry "
          f"{lean['sorry']}")
    print(f"T  tool frame: answered {tl['answer']} with Wigner rotation "
          f"{tl['wigner']}; one pair {tl['refuse_status']}")
    return _study_marks(r)


def _improper_frame(args: argparse.Namespace) -> int:
    """Improper maps in ``tool frame`` (Phase 179): the marks of
    ``studies/IMPROPER_FRAME_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import improper_frame_study as ifs
    if args.write:
        print(f"wrote {ifs.write_measurements()}")
    r, code = _study_stored(args, ifs.improper_frame_report)
    if r is None:
        return code
    s = r["synthetic"]
    for solver, sides in s["totals"].items():
        print(f"{solver:10s} improper {_rwr(sides['improper'])}; proper "
              f"{_rwr(sides['proper'])}; outside {_rwr(sides['out'])}")
    for d, row in s["by_demos"].items():
        print(f"  shipped at {d} demonstrations, improper: "
              f"{_rwr(row['improper'])}")
    c = s["components"]
    print(f"I4 Phase 178 answers changed: {len(s['changed'])} of "
          f"{s['phase_178_answered']}")
    print(f"I5 improper answers at three or more demonstrations: "
          f"{c['answers']}, true component named {c['named_right']}, split "
          f"recomposes {c['split_ok']}")
    lean, tl = r["lean"], r["tool"]
    print(f"L  {lean['theorems']}/{lean['declared']} theorems, sorry "
          f"{lean['sorry']}")
    print(f"T  tool frame: answered {tl['answer']} ({tl['component']}); two "
          f"pairs refused citing plane_partner {tl['cites']}, ask {tl['ask']}")
    return _study_marks(r)


def _improper_units(args: argparse.Namespace) -> int:
    """Improper maps times a change of units (Phase 181): the marks of
    ``studies/IMPROPER_UNITS_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import improper_units_study as ius
    if args.write:
        print(f"wrote {ius.write_measurements()}")
    r, code = _study_stored(args, ius.improper_units_report)
    if r is None:
        return code
    s = r["synthetic"]
    for solver, sides in s["totals"].items():
        print(f"{solver:10s} " + "; ".join(f"{side} {_rwr(t)}"
                                           for side, t in sides.items()))
    for d, row in s["by_demos"].items():
        print(f"  shipped at {d} demonstrations, new: {_rwr(row['new'])}")
    print(f"U4 Phase 179 answers changed: {len(s['changed'])} of "
          f"{s['phase_179_answered']}")
    print(f"U5 named: " + ", ".join(f"{k} {v}" for k, v in s["named"].items()))
    lean, tl = r["lean"], r["tool"]
    print(f"L  {lean['theorems']}/{lean['declared']} theorems, sorry "
          f"{lean['sorry']}")
    print("T  tool frame: " + ", ".join(f"{k} {v}" for k, v in tl.items()))
    return _study_marks(r)


def _lorentzian_lift(args: argparse.Namespace) -> int:
    """The Lorentzian lift of the ambiguous space (Phase 182): the marks of
    ``studies/LORENTZIAN_LIFT_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import lorentzian_lift_study as lls
    if args.write:
        print(f"wrote {lls.write_measurements()}")
    r, code = _study_stored(args, lls.lorentzian_lift_report)
    if r is None:
        return code
    one = r["single"]
    print(f"one reading ({lls.QUERIES} queries): " + "; ".join(
        f"{rule} {_rwr(t)}" for rule, t in one["rules"].items()))
    for cond, rules in r["several"].items():
        print(f"  {cond:6s} " + "; ".join(f"{rule} {_rwr(t)}"
                                         for rule, t in rules.items()))
    cen = r["census"]
    print("M9 census: " + ", ".join(f"{k} {v}" for k, v in
                                    cen["holes"].items())
          + f"; decoder distance agrees {cen['distance']['agree']} of "
          f"{cen['distance']['sampled']}")
    return _study_marks(r)


def _lorentzian_evidence(args: argparse.Namespace) -> int:
    """The Lorentzian evidence space (Phase 183): the marks of
    ``studies/LORENTZIAN_EVIDENCE_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import lorentzian_evidence_study as les
    if args.write:
        print(f"wrote {les.write_measurements()}")
    r, code = _study_stored(args, les.lorentzian_evidence_report)
    if r is None:
        return code
    ide = r["identities"]
    print(f"E1 identities: decomposition {ide['decomposition']}, null iff "
          f"agree {ide['null_iff_agree']} of {ide['checked']}")
    for cond, row in r["golay"]["conditions"].items():
        print(f"  golay {cond:6s} guarded {_rwr(row['guarded'])}; "
              f"certificate {_rwr(row['certificate'])}")
    sett = r["settling"]
    print(f"G5 settling question: asked {sett['asked']['right']} of "
          f"{sett['queries']}, five random positions "
          f"{sett['random5']['right']}")
    for cond, row in r["physics"].items():
        if not isinstance(row, dict) or "guarded" not in row:
            continue                  # "relations": how many were drawn
        print(f"  physics {cond:8s} guarded {_rwr(row['guarded'])}; first "
              f"{_rwr(row['first'])}; vote {_rwr(row['vote'])}")
    sem = r["semantic"]
    print(f"S  semantic precision {sem['precision_all']} overall, "
          f"{sem['precision_low_dispersion_half']} on the low-dispersion half")
    return _study_marks(r)


def _lorentzian_majority(args: argparse.Namespace) -> int:
    """The declared majority rule (Phase 184): the marks of
    ``studies/LORENTZIAN_MAJORITY_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import lorentzian_majority_study as lms
    if args.write:
        print(f"wrote {lms.write_measurements()}")
    r, code = _study_stored(args, lms.lorentzian_majority_report)
    if r is None:
        return code
    for cond, row in r["physics"].items():
        if not isinstance(row, dict) or "majority" not in row:
            continue                  # "relations": how many were drawn
        print(f"  {cond:8s} majority {_rwr(row['majority'])}; vote "
              f"{_rwr(row['vote'])}; guard {_rwr(row['guarded'])}")
    print("M7 identities: " + ", ".join(f"{k} {v}" for k, v in
                                        r["identities"].items()))
    if "m4" in r:
        m4 = r["m4"]
        print(f"M4 decoy3: majority {m4['majority_now']} right, Phase 183's "
              f"vote now {m4['phase_183_vote_now']} (Phase 184's take: "
              f"{m4['phase_184_take']})")
    return _study_marks(r)


def _pipeline_ask(args: argparse.Namespace) -> int:
    """Asking for the separating example (Phase 176): the marks of
    ``studies/PIPELINE_ASK_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import pipeline_ask_study as pas
    if args.write:
        print(f"wrote {pas.write_measurements()}")
    r, code = _study_stored(args, pas.pipeline_ask_report)
    if r is None:
        return code
    t = r["totals"]
    print(f"ambiguous refusals {t['ambiguous']} of {t['queries']} queries: "
          f"after asking {t['right']} right, {t['wrong']} wrong, "
          f"{t['still_refused']} still refused ({t['asks']} asks, "
          f"{t['one_ask']} settled by one)")
    print(f"shrink: {t['shrink_exceptions']} exceptions in "
          f"{t['shrink_checked']}; unscored control {t['control_right']} "
          f"right, {t['control_wrong']} wrong, {t['control_asks']} asks")
    lean, tl = r["lean"], r["tool"]
    print(f"L  {lean['file']}: {lean['theorems']}/{lean['declared']} "
          f"theorems, sorry {lean['sorry']}")
    print(f"T  tool induce refused ({tl['status']}), ask {tl['ask']}")
    return _study_marks(r)


# ── Phase 186: the intake items absorbed where they measurably help ───────

def _intake_capability(args: argparse.Namespace) -> int:
    """The intake items absorbed on 1 November 2026 (Phase 186): the marks of
    ``studies/INTAKE_CAPABILITY_STUDY.md`` -- ARC, Rule 30, general reasoning,
    formula laws, next terms and thirty questions across five domains, each
    with and without the Phase 186 additions (``--write`` re-takes them)."""
    from .reasoning import intake_capability_study as ics
    if args.write:
        print(f"wrote {ics.write_measurements()}")
    r, code = _study_stored(args, ics.intake_capability_report)
    if r is None:
        return code
    a = r["arc"]
    for key, label in (("colour", "colour solver alone"), ("plan", "plan search alone"),
                       ("combined", "tool arc now")):
        t = a[key]
        print(f"ARC {label:19s} {t['right']} right, {t['wrong']} wrong, {t['refused']} "
              f"refused of {t['grids']} test grids; tasks right "
              f"{len(t['tasks_right'])} of {a['tasks']}")
    print(f"    tasks right with the plan search: {', '.join(a['combined']['tasks_right'])}"
          " (a development set, not a held-out one)")
    r30 = r["rule30"]
    wl, wol = r30["battery_with_ledger"], r30["battery_without_ledger"]
    print(f"Rule 30 battery of {r30['claims']}: with the ledger {wl['right']} right, "
          f"{wl['wrong']} wrong, {wl['overclaim']} overclaimed; without it {wol['right']} "
          f"right, {wol['wrong']} wrong, {wol['abstain']} abstained")
    rw, rwo = r30["routed_with"], r30["routed_without"]
    print(f"Rule 30 on the answering path ('in rule 30, ...'): without Phase 186 "
          f"{rwo['right']} right of {r30['claims']} ({r30['answered_without']} answered); "
          f"with it {rw['right']} right, {rw['wrong']} wrong ({r30['answered_with']} "
          f"answered; the recognisers read {r30['recognised']})")
    print(f"Rule 30 centre column to 1000: {r30['centre_1000_black']} black; matches the "
          f"plain simulation {r30['centre_1000_matches_plain']}, the Lean list "
          f"{r30['centre_64_matches_lean']}")
    g = r["general"]
    print(f"general domain: with the ledger {g['with_ledger']['right']} right, without "
          f"{g['without_ledger']['right']} right and {g['without_ledger']['abstain']} "
          f"abstained; conjectures {_rwr(g['conjecture_tally'])}")
    d = r["derive"]
    print(f"tool derive: {d['tool_laws_licensed']} of {d['laws']} laws, "
          f"{d['tool_not_laws_licensed']} of {d['not_laws']} not-a-laws licensed "
          f"(the fifteen registry wheels alone: {d['fifteen_wheels_laws_licensed']} laws)")
    s = r["next_terms"]
    w, wo = s["with_wheels"], s["without_next"]
    print(f"next terms: with the next reading {_rwr(w['positive'])} of "
          f"{s['questions']}, controls {w['controls']['right']} refused of "
          f"{s['controls']}; without {_rwr(wo['positive'])}")
    x = r["cross_domain"]
    for dom, row in x["by_domain"].items():
        print(f"  {dom:9s} without {row['without']['right']} right; with "
              f"{row['with']['right']} right, {row['with']['wrong']} wrong")
    print(f"across domains ({x['questions']} questions): without Phase 186 "
          f"{x['without']['right']} right; with it {x['with']['right']} right, "
          f"{x['with']['wrong']} wrong, {x['with']['refused']} refused")
    for f in r["lean"]["files"]:
        print(f"L  {f['file']}: {'present' if f['present'] else 'missing'}, "
              f"{f['stated']}/{f['declared']} theorems, sorry {f['sorry']}, "
              f"audited {f['audited']}")
    print(f"   {r['lean']['standalone']}")
    return _study_marks(r)


def _pipeline_kit_crosscheck(args: argparse.Namespace) -> int:
    """The pipeline kit's late files run against the GLM (Phase 176):
    ``pipeline_kit_crosscheck.crosscheck_report()``, computed now (a few
    seconds; nothing is stored)."""
    from .reasoning import pipeline_kit_crosscheck as pkc
    r = pkc.crosscheck_report()
    if not r.get("available"):
        print(r["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(r), indent=1, sort_keys=True))
        return 0 if r["met"] == r["taken"] else 1
    su = r["suite"]
    print(f"K1 the kit's suite: {su['ran']} tests, {su['failures']} "
          f"failures, {su['errors']} errors")
    for fam, row in r["demo"].items():
        print(f"  {fam:13s} kit {_rwr(row['kit'])}; GLM {_rwr(row['glm'])}")
    for who, t in r["totals"].items():
        print(f"   total {who}: {_rwr(t)}"
              + (f", {t['forced']} refusals forced" if "forced" in t else ""))
    return _study_marks(r)


def _stacked_dialogue(args: argparse.Namespace) -> int:
    """Several open ties at once (Phase 173): the marks of
    ``studies/STACKED_DIALOGUE_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import stacked_dialogue_study as sds
    if args.write:
        print(f"wrote {sds.write_measurements()}")
    report = sds.stacked_dialogue_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r = report
    s0, s1, s2, s3, s4 = r["S0"], r["S1"], r["S2"], r["S3"], r["S4"]
    print(f"L1 {r['lean']['file']}: {r['lean']['theorems']}/"
          f"{r['lean']['declared']} theorems, sorry {r['lean']['sorry']}")
    print(f"ties {r['ties']}, ordered pairs {r['pairs']}")
    print(f"S0 stack off      {s0['to_first']} of {s0['asked']} first-tie "
          f"replies read against the first tie behind a second question")
    print(f"S1 interleaved    {s1['asked']} runs: first tie as alone "
          f"{s1['same_first']}, second as alone {s1['same_second']}, second "
          f"still open {s1['second_open']}; {s1['misbound']} of "
          f"{s1['replies']} replies misbound ({s1['addressed']} named a turn)")
    print(f"S2 newest wins    {s2['to_newest']} of {s2['fit_both']} replies "
          f"fitting both bound to the newer, {s2['names_first']} naming the "
          f"older")
    print(f"S3 named reply    {s3['to_named']} of {s3['asked']} bound to the "
          f"turn named; naming no question {s3['no_question_read']}/"
          f"{s3['no_question']} read; naming an answered question "
          f"{s3['answered_read']}/{s3['answered']} read")
    print(f"S4 window         after W unrelated turns {s4['inside_read']}/"
          f"{s4['inside']} read; after W+1 {s4['past_read']}/{s4['past']} "
          f"(said to be late: {s4.get('past_named', 0)}, observed)")
    print(f"S5 no hijack      {len(r['S5']['read'])} of {r['S5']['tried']} "
          f"evaluation questions read as a reply")
    print(f"P  principle      {r['P']['outside_live']} members outside the "
          f"head ever live over {r['P']['runs']} runs")
    print(f"{r['met']} of {r['taken']} marks")
    return 0 if r["met"] == r["taken"] else 1


def _quoted_measurements(args: argparse.Namespace) -> int:
    """The answer censuses guarded by what their answers quote, and the
    replay gate as a sign-off instrument (Phase 174): the marks of
    ``studies/QUOTED_MEASUREMENTS_STUDY.md``, computed now."""
    from .reasoning import quoted_measurements_study as qms
    r = qms.quoted_measurements_report()
    if args.json:
        print(json.dumps(_plain(r), indent=1, sort_keys=True))
        return 0 if r["met"] == r["taken"] else 1
    for name, n in r["Q1"].items():
        t = r["Q2"][name]
        print(f"Q1 {name}: {n} stored measurements quoted")
        print(f"Q2   altered one at a time: {t['moved']} of {t['present']} "
              f"moved the digest (copy reproduces it: {t['reproduced']})")
    q3 = r["Q3"]
    print(f"Q3 cycles: own file quoted by {q3['own'] or 'none'}; downstream "
          f"quoted by {q3['downstream'] or 'none'}")
    print(f"Q4 stage-0 order ends {', '.join(r['Q4']['order'][-2:])}")
    q5 = r["Q5"]
    print(f"Q5 replay instrument declared {q5['declared']}, closure holds "
          f"replay.py {q5['closure_replay']} and GLM.py {q5['closure_cli']}, "
          f"state {q5['state']}")
    print(f"{r['met']} of {r['taken']} marks")
    return 0 if r["met"] == r["taken"] else 1


def _confidence_curve(args: argparse.Namespace) -> int:
    """The corpus confidence curve, declared (Phase 168): the marks of
    ``studies/CONFIDENCE_CURVE_STUDY.md`` (``--write`` re-takes them)."""
    from .knowledge import confidence_curve as ccv
    if args.write:
        print(f"wrote {ccv.write_measurements()}")
    report = ccv.confidence_curve_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1

    def pct(x) -> str:
        f = Fraction(x)
        tenths = (f * 1000 + Fraction(1, 2)).__floor__()
        return f"{tenths // 10}.{tenths % 10}%"
    cal, held = report["calibration"], report["held"]
    print(f"folds by path digest: calibration {cal['positions']} positions "
          f"(unguarded {pct(cal['unguarded'])}), held out {held['positions']}"
          f" (unguarded {pct(held['unguarded'])})")
    for name in ("sure", "balanced"):
        m = report["modes"][name]
        if not m.get("chosen"):
            print(f"{name:9s} no guard of the grid meets its bar")
            continue
        c, h, k = m["calibration"], m["held"], m["control"]
        print(f"{name:9s} guard {m['guard'][0]}, {m['guard'][1]}: calibration "
              f"{pct(c['precision'])} at {pct(c['coverage'])}; held out "
              f"{pct(h['precision'])} at {pct(h['coverage'])}; order control "
              f"{pct(k['precision'])}")
    cd = report["candidate"]["held"]
    print(f"candidate top {ccv.TOP}: held out hit {pct(cd['hit_rate'])} at "
          f"{pct(cd['coverage'])}")
    path = report.get("path") or {}
    if path.get("modes"):
        print(f"the path (1 step in {path['stride']}, {path['positions']} positions)")
        for name in ccv.MODES:
            m = path["modes"][name]
            print(f"{name:9s} answered {m['answered']} of {m['outcomes']}, right "
                  f"{m['right']}, precision {pct(m['precision'])} at "
                  f"{pct(m['coverage'])}; the table on the same positions "
                  f"{pct(path['table'][name]['precision'])} at "
                  f"{pct(path['table'][name]['coverage'])}; labelled "
                  f"{m['labelled']} of {m['labelled_of']}")
        for name in ("balanced", "sure"):
            c = path["continue"][name]
            print(f"continue {name:8s} {c['answered']} answered of {c['outcomes']} "
                  f"prefixes, labelled {c['labelled']} of {c['outcomes']}")
        frozen = path.get("frozen") or {}
        print(f"the frozen path: {frozen.get('same_status', 0)} of "
              f"{frozen.get('questions', 0)} same status, "
              f"{frozen.get('same_text', 0)} same text")
        for row in frozen.get("moved", []):
            print(f"  moved           {row['question']}")
        print(f"the path's marks: {report.get('path_met')} of "
              f"{report.get('path_taken')}")
    d = report["definitions"]
    print(f"definitions: {d['described']}/{d['answered']} described; strong "
          f"{d['strong_agree']}/{d['strong']} agree, weak {d['weak_agree']}/"
          f"{d['weak']}")
    print(" ".join(f"{k} {'met' if v else 'missed'}"
                   for k, v in report["marks"].items()))
    print(f"{report['met']} of {report['taken']} marks")
    return 0 if report["met"] == report["taken"] else 1


def _evidence_model(args: argparse.Namespace) -> int:
    """The common result model, measured (Phase 169): the marks of
    ``studies/EVIDENCE_MODEL_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import evidence_model_study as ems
    if args.write:
        print(f"wrote {ems.write_measurements()}")
    report = ems.evidence_model_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        slim = {k: v for k, v in report.items() if k != "rows"}
        print(json.dumps(_plain(slim), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    c = report["census"]
    print(f"{report['cases']} evaluation questions read into one result "
          f"model; errors {len(report['errors'])}")
    for key in ("by_status", "by_boundary", "by_evidence", "by_surface"):
        print(f"{key[3:]:9s} " + ", ".join(f"{k} {v}"
                                          for k, v in c[key].items()))
    r6 = report["R6"]
    print(f"column 3 replayed {r6['replayable']} of {r6['answered']} answers: "
          f"{r6['verified']} verified, failed {r6['failed'] or 'none'}")
    print(f"GLM names cited {len(report['R5']['cited'])}, undeclared "
          f"{len(report['R5']['undeclared'])} (against "
          f"{report['R5'].get('declarations', '?')} declarations of the Lean "
          f"development); ok-flag alone disagrees with "
          f"the evaluation on {len(report['R2']['ok_flag_disagree'])}")
    print(" ".join(f"{k} {'met' if v else 'missed'}"
                   for k, v in report["marks"].items()))
    print(f"{report['met']} of {report['taken']} marks")
    return 0 if report["met"] == report["taken"] else 1


def _evidence_in_use(args: argparse.Namespace) -> int:
    """The evidence model in use (Phase 171): the marks of
    ``studies/EVIDENCE_IN_USE_STUDY.md`` (``--write`` re-takes them)."""
    from .reasoning import evidence_in_use_study as eus
    if args.write:
        print(f"wrote {eus.write_measurements()}")
    report = eus.evidence_in_use_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    u1, u4, u6 = report["U1"], report["U4"], report["U6"]
    print(f"--result over {report['cases']} evaluation questions: "
          f"{u1['agree']} agree with the Phase 169 census, "
          f"{len(u1['disagree'])} differ")
    print(f"evaluation {report['U3'].get('passed')} of "
          f"{report['U3'].get('cases')}")
    print(f"replay gate: {u4['cases']} cases expected answered, "
          f"{u4['replayable']} replayed, {u4['verified']} verified, "
          f"{len(u4['unreplayable'])} without a column 3; failed "
          f"{u4['failed'] or 'none'}; {u6['seconds']} s on {u6['jobs']} "
          f"processes")
    print(" ".join(f"{k} {'met' if v else 'missed'}"
                   for k, v in report["marks"].items()))
    print(f"{report['met']} of {report['taken']} marks")
    return 0 if report["met"] == report["taken"] else 1


def _context_frames(args: argparse.Namespace) -> int:
    """Contextual domain frames (Phase 170): the marks of
    ``studies/CONTEXT_FRAMES_STUDY.md`` (``--write`` re-takes them)."""
    from .engineering import context_frames_study as cfs
    if args.write:
        print(f"wrote {cfs.write_measurements()}")
    report = cfs.context_frames_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    lean = report["lean"]
    print(f"X1 {lean['file']}: {lean['theorems']}/{lean['declared']} "
          f"theorems, sorry {lean['sorry']}")
    print(f"battery as written {report['battery']}; with a rotating body "
          f"driving the wave {report['battery_rotating']}")
    for p in report["probes"]:
        print(f"{p['key']:4s} {p['grade']:16s} {p['text'][:110]}")
    c = report["census"]
    print(f"X6 census: {c['questions']} questions a pinned name enters; "
          f"answers changed {c['changed_count']}; ambiguities resolved "
          f"{len(c['resolved'])}")
    for key, tally in c["per_context"].items():
        print(f"   {key:24s} " + ", ".join(f"{k} {v}"
                                         for k, v in tally.items()))
    print(" ".join(f"{k} {'met' if v else 'missed'}"
                   for k, v in report["marks"].items()))
    print(f"{report['met']} of {report['taken']} marks")
    return 0 if report["met"] == report["taken"] else 1


def _pi_machine(args: argparse.Namespace) -> int:
    """The machine sums ``pi`` (Phase 166): the marks of
    ``studies/PI_MACHINE_STUDY.md``, recomputed live (``--no-chains`` skips
    the one-step chain comparison K1)."""
    from .reasoning import pi_machine_study as pms
    report = pms.pi_machine_marks(chains=not args.no_chains)
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["marks"] else 1
    lm, m, e, t, c = (report["L1"], report["M1"], report["M2"],
                      report["M3"], report["C1"])
    print(f"L1 {lm['file']}: {lm['theorems']}/{lm['declared']} theorems, "
          f"sorry {lm['sorry']}")
    print(f"M1 machine {m['status']} exit {m['exit']} in {m['steps']} steps "
          f"({m['lines']} lines, terms {m['terms']}); ends equal "
          f"{m['ends_equal']}; Lean's evaluation matched "
          f"{m['lean_eval_equal']}")
    print(f"M2 width {e['summed_width']} (declared {e['declared_width']}), "
          f"nested {e['nested']}")
    print(f"M3 terms certified {t['summed_terms']} (declared "
          f"{t['declared_terms']}); tool's {t['tool_terms']} agree "
          f"{t['tool_agrees']}")
    print(f"C1 {c['wrong_formula']}: disjoint from Mathlib's decimals "
          f"{c['disjoint']} (gap {c['distance']})")
    k = report.get("K1")
    if k:
        print(f"K1 {k['questions']} questions: admitted declared "
              f"{k['declared_admitted']}, summed {k['summed_admitted']} of "
              f"{k['tool_answers']}; lost {k['lost']}, gained {k['gained']}, "
              f"written where the tool refuses {k['wrote_unanswered']}")
    print(f"{report['met']} of {report['marks']} marks")
    return 0 if report["met"] == report["marks"] else 1


def _tool_machine(args: argparse.Namespace) -> int:
    """The machine works the tools out (Phase 163): the marks of
    ``studies/TOOL_MACHINE_STUDY.md`` (``--write`` re-takes them,
    ``--baseline`` re-takes the frozen path's baseline with the switch
    off)."""
    from .reasoning import tool_machine_study as tms
    if args.baseline:
        print(f"wrote {tms.take_baseline()}")
    if args.write:
        print(f"wrote {tms.write_measurements()}")
    report = tms.tool_machine_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    c, k, g, f = (report["chains"], report["held_out"], report["leech"],
                  report["frozen"])
    print(f"T1 carried steps {c['carried_off']} -> {c['carried_on']}; newly "
          f"computed {c['newly_computed']} {c['by_category']}")
    print(f"T2 chains admitted {c['admitted']}/{c['chains']}, read back "
          f"{c['read_back']}/{c['said']}")
    print(f"T3 lies found at their step {c['lies_found']}/{c['lies']}")
    print(f"T4 square-root witness moved: {c['witness_stopped']}/"
          f"{c['witness_runs']} runs stopped")
    print(f"T5 column 3 {c['scripts_ok']}/{c['scripts']}, mutants "
          f"{c['mutants_rejected']}/{c['mutants']}")
    if k:
        print(f"K1 held out {k['admitted']}/{k['answered']} admitted, lies "
              f"{k['lies_refused']}/{k['lies']} refused, tool refusals "
              f"{k['refused_by_tool']} (machine silent "
              f"{k['machine_silent']})")
    print(f"G1 Leech kissing number from the Golay census: "
          f"{g['admitted']}/{g['texts']} admitted, lies {g['lies_found']}/"
          f"{g['lies']} found, uncounted shells kept carried "
          f"{g['uncounted_carried']}/{g['uncounted']}, "
          f"{g['machine_steps']} machine steps")
    print(f"P1 largest program {c['max_lines']} lines ({c['max_question']}); "
          f"most machine steps {c['max_steps']} "
          f"({c['max_steps_question']})")
    if f:
        print(f"F1 frozen path {f['same_status']}/{f['texts']} same status, "
              f"{f['same_text']}/{f['texts']} same text")
    p = report.get("paired")
    if p:
        print(f"F1' paired off/on {p['same_status']}/{p['texts']} same "
              f"status, {p['same_text']}/{p['texts']} same text; off answers "
              f"moved since the baseline "
              f"{len(p['off_moved_since_baseline'])}")
    print(f"marks {report['met']}/{report['taken']}: "
          + ", ".join(f"{m} {'met' if v else 'MISSED'}"
                      for m, v in sorted(report["marks"].items())))
    if report.get("amended"):
        print(f"amended {report['amended_met']}/{report['amended_taken']}: "
              + ", ".join(f"{m} {'met' if v else 'MISSED'}"
                          for m, v in sorted(report["amended"].items())))
    return 0 if report["met"] == report["taken"] else 1


def _fold_machine(args: argparse.Namespace) -> int:
    """The machine sorts (Phase 160): the marks of
    ``studies/FOLD_MACHINE_STUDY.md`` (``--write`` re-takes them,
    ``--baseline`` re-takes the frozen path's baseline with the switch
    off)."""
    from .reasoning import fold_machine_study as fms
    if args.baseline:
        print(f"wrote {fms.take_baseline()}")
    if args.write:
        print(f"wrote {fms.write_measurements()}")
    report = fms.fold_machine_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    c, k, f = report["chains"], report["synthetic"], report["frozen"]
    print(f"M1 folds carried {c['folds_carried_off']} -> "
          f"{c['folds_carried_on']}; carried steps {c['carried_off']} -> "
          f"{c['carried_on']}; newly computed {c['folds_newly_computed']} "
          f"{c['by_fn']}")
    print(f"M2 chains admitted {c['admitted']}/{c['chains']}, read back "
          f"{c['read_back']}/{c['said']}")
    print(f"M3 fold lies found at their step {c['lies_found']}/{c['lies']}")
    print(f"M4 hole lies stopped {c['hole_lies_stopped']}/{c['hole_lies']}")
    print(f"M5 witness rotated: {c['witness_runs']} runs, "
          f"{c['witness_stopped']} stopped, {c['witness_same']} same value, "
          f"{c['witness_wrong']} wrong value written")
    print(f"M6 column 3 {c['scripts_ok']}/{c['scripts']}, mutants "
          f"{c['mutants_rejected']}/{c['mutants']}")
    if k:
        print(f"K1 synthetic {k['admitted']}/{k['answered']} admitted, lies "
              f"{k['lies_refused']}/{k['lies']} refused, planner refusals "
              f"{k['refused_by_planner']} (machine silent "
              f"{k['machine_silent']}); {k['with_ties']} with ties, "
              f"{k['with_holes']} with holes")
    print(f"P1 largest program {c['max_lines']} lines, {c['max_steps']} "
          f"machine steps ({c['max_question']})")
    if f:
        print(f"F1 frozen path {f['same_status']}/{f['texts']} same status, "
              f"{f['same_text']}/{f['texts']} same text")
    first = report.get("first")
    if first:
        print(f"M4 (first measurement) hole lies stopped "
              f"{first['hole_lies_stopped']}/{first['hole_lies']}")
    print(f"M4' (amended, measurement of record) hole lies stopped "
          f"{c['hole_lies_stopped']}/{c['hole_lies']}")
    print(f"marks {report['met']}/{report['taken']}: "
          + ", ".join(f"{m} {'met' if v else 'MISSED'}"
                      for m, v in sorted(report["marks"].items()))
          + f"; amended {report['amended_met']}/{report['amended_taken']}: "
          + ", ".join(f"{m} {'met' if v else 'MISSED'}"
                      for m, v in sorted(report["amended"].items())))
    return 0 if report["amended_met"] == report["amended_taken"] and \
        report["rest_hold_again"] else 1


def _carried_read(args: argparse.Namespace) -> int:
    """The machine reads what it carries (Phase 153): the marks of
    ``studies/CARRIED_READ_STUDY.md`` (``--write`` re-takes them,
    ``--baseline`` re-takes the frozen path's baseline with the round's
    switches off)."""
    if args.baseline:
        print(f"wrote {crs.take_baseline()}")
    if args.write:
        print(f"wrote {crs.write_measurements()}")
    report = crs.carried_read_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r, c, t, f, p = (report["registers"], report["chains"], report["typed"],
                     report["fields"], report["frozen"])
    n = c["chains"]
    print(f"R1 register files {r['entries']} entries in "
          f"{len(r['tables'])} tables, {r['duplicated']} duplicated keys "
          f"({r['left_out']} entries not sayable); snapshot "
          f"{r['snapshot']['agree']}/{r['snapshot']['pairs']} agree")
    print(f"R2 FIND           every entry found, no altered entry found: "
          f"{sum(1 for x in r['tables'] if x['all_found'])} tables")
    print(f"C1 chains         {c['admitted']}/{n} admitted; {c['computed']} "
          f"computed, {c['read']} read ({c['read_register']} register, "
          f"{c['read_question']} question), {c['carried']} carried")
    print(f"C2 register lies  {c['reg_found']}/{c['reg_lies']} first drift "
          f"at the lie, rolled back")
    print(f"C3 question lies  {c['q_found']}/{c['q_lies'] - c['q_in_question']}"
          f" caught; {c['q_in_question']} lies are other numbers of the "
          f"question")
    print(f"C4 computed lies  {c['c_found']}/{c['c_lies']}")
    print(f"C5 column 3       {c['scripts_run']}/{n} run, "
          f"{c['scripts_pipeline']}/{n} pipeline; mutants "
          f"{c['mutants_rejected']}/{c['mutants']} rejected")
    print(f"T  typed planner  {t['admitted']}/{t['said']} said plans "
          f"admitted, {t['refused']}/{t['lies']} lies refused "
          f"({t['by_kind']})")
    print(f"S  field reads    {f['admitted']}/{f['read']} admitted, "
          f"{f['refused']}/{f['lies']} lies refused ({f['asked']} asked)")
    print(f"F1 frozen path    {p['same_status']}/{p['texts']} status, "
          f"{p['same_text']}/{p['texts']} text")
    print(f"{report['met']} of {report['taken']} marks met")
    return 0 if report["met"] == report["taken"] else 1


def _planner_ladder(args: argparse.Namespace) -> int:
    """The operations ladder in the stepwise planner (Phase 151): the marks
    of ``studies/PLANNER_LADDER_STUDY.md`` (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {plls.write_measurements()}")
    report = plls.planner_ladder_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    m, f, e = report["machine"], report["frozen"], report.get("evaluation")
    n = m["chains"]
    print(f"P1 said and run   {m['said']}/{n} read back, {m['halted']}/{n} "
          f"halted with exit 0 ({m['lines']} lines, {m['machine_steps']} "
          f"machine steps)")
    print(f"P2 no drift       {m['no_drift']}/{n} chains; {m['computed']} "
          f"computed and {m['carried']} carried steps")
    print(f"P3 promoted       {m['promoted']}/{n}")
    print(f"P4 a lie          {m['lies_found']}/{m['lies']} found at the "
          f"step, {m['lies_rolled_back']}/{m['lies']} rolled back; read "
          f"lies (post hoc) {m['read_lies_downstream']} caught downstream, "
          f"{m['read_lies_unseen']} unseen of {m['read_lies']}")
    if "scripts_run" in m:
        print(f"P5 column 3       {m['scripts_run']}/{n} run and "
              f"{m['scripts_pipeline']}/{n} pipeline scripts verify; "
              f"{m['mutants_rejected']}/{m['mutants']} mutants rejected")
    if f:
        print(f"F1 frozen texts   {f['same_status']}/{f['texts']} same "
              f"status, {f['same_text']} same text")
    if e:
        print(f"F2 evaluation     {e['same_status']}/{e['cases']} same "
              f"status, {e['same_text']} same text; undeclared "
              f"{e['undeclared']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _nearest_question(args: argparse.Namespace) -> int:
    """The question at the `nearest` ties (Phase 150): the marks of
    ``studies/NEAREST_QUESTION_STUDY.md`` (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {nqs.write_measurements()}")
    report = nqs.nearest_question_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    t, d, o = report["census"], report["dialogues"], report["outside"]
    c, q, r = report["conversations"], report["battery"], report["controls"]
    e = report["new_cases"]
    print(f"T1 census         {t['points']} tied points ({t['certified']} "
          f"certified, {t['uncertified']} not), {t['heads']} distinct heads")
    print(f"D1 true replies   {d['confirmed']}/{d['runs']} confirmed, "
          f"{d['wrong']} wrong; {d['replies']} replies, at most "
          f"{d['max_replies']}")
    print(f"D2 a false reply  {d['lie_contradicted']}/{d['lied']} "
          f"contradicted, {d['lie_wrong']} wrong")
    print(f"D3 outside head   {o['confirmed']} of {o['points']} confirmed "
          f"({o['contradicted']} contradicted, {o['refused']} refused)")
    print(f"C1 conversation   {c['confirmed']}/{c['runs']} confirmed, "
          f"{c['wrong']} wrong; {c['verified']}/{c['turns']} turns verify; "
          f"{c['rejected']}/{c['tampered']} altered claims rejected")
    print(f"Q1 battery        {q['as_declared']}/{q['questions']} as "
          f"declared, {q['scripts']}/{q['answered']} scripts verify")
    print(f"R1 controls       {len(r['read_as_reply'])} of {r['checked']} "
          f"read as a reply")
    print(f"E1 new cases      {e['passed']}/{e['cases']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _l5_first_budget(args: argparse.Namespace) -> int:
    """``L5`` at the first round's budget (Phase 152): the marks of
    ``studies/L5_FIRST_BUDGET_STUDY.md`` (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {l5fb.write_measurements(workers=args.jobs)}")
    report = l5fb.l5_first_budget_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    r, p, b = report["reading"], report["prefix"], report.get("at_1920") or {}
    print(f"P0 prefix         {p['prefix']}/{p['seeds']} seeds: 240 offsets "
          f"are the first 240 of 1920")
    print(f"S1 sanity query   {r['seed_correct']}/{r['seed_queries']} seed "
          f"queries named as themselves at 240 starts (1920: "
          f"{b.get('seed_correct')}/{b.get('seed_queries')})")
    print(f"N1 the 44         {r['correct']} correct, {r['wrong']} wrong, "
          f"{r['refused']} refused at 240 starts (1920: {b.get('correct')} "
          f"correct, {b.get('wrong')} wrong, {b.get('refused')} refused)")
    print(f"   absences       {r.get('absences')} issued, "
          f"{r.get('false_absences')} false (1920: {b.get('absences')} "
          f"issued, {b.get('false_absences')} false)")
    print(f"W1 no misname     {r['wrong']} wrong")
    print(f"R1 rule fires     {r['within_answered']}/{r['within_radius']} "
          f"inside their own radius answered")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _budget_reading(args: argparse.Namespace) -> int:
    """The budget rule in the answering path (Phase 147): the marks of
    ``studies/BUDGET_READING_STUDY.md`` (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {brs.write_measurements(jobs=args.jobs)}")
    report = brs.budget_reading_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain({k: v for k, v in report.items()
                                 if k != "rows"}), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    h, c, q = report["heldout"], report["census"], report["questions"]
    print(f"H1 held-out walks {h['rule_certified']}/{h['reached']} reached "
          f"deep holes certified under the rule (frozen walk reading "
          f"{h['frozen_certified']})")
    print(f"H2 agreement      {len(h['agreement_disagreements'])} "
          f"disagreements where the frozen reading certified")
    print(f"H3 budget         {h['budget_reached']} readings ran to the "
          f"budget; median {h['starts_median']}, max {h['starts_max']} starts")
    print(f"H4 Phase 124      {len(h['phase124_disagreements'])} type "
          f"disagreements over {h['phase124_compared']} centres")
    print(f"R1 report         same types {c['same_types']}: "
          f"{', '.join(c['types_rule'])}")
    print(f"Q1 battery        {q['as_declared']}/{q['declared']} as declared, "
          f"reads sound {q['reads_sound']}/{q['reads']}, column 3 "
          f"{q['scripts']}/{q['answered']}, mutants rejected "
          f"{q['mutants_rejected']}/{q['mutants']}")
    print(f"marks             {report['marks']}")
    print(f"marks met         {report['met']} of {report['taken']} (L1 by "
          f"the build)")
    return 0 if report["met"] == report["taken"] else 1


def _nearest_address(args: argparse.Namespace) -> int:
    """The guarded read in the nearest kind (Phase 148): the marks of
    ``studies/NEAREST_ADDRESS_STUDY.md`` (``--write`` re-takes them)."""
    if args.write:
        print(f"wrote {nas.write_measurements(jobs=args.jobs)}")
    report = nas.nearest_address_report()
    if not report.get("available"):
        print(report["reason"])
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0 if report["met"] == report["taken"] else 1
    t, q = report["sets"]["totals"], report["questions"]
    print(f"N1 head = read    {t['head_disagreements']} disagreements over "
          f"{t['answered']} certified points of {t['points']}")
    print(f"N2 certified gap  {t['gap_violations']} violations "
          f"({t['margin_positive']} with a positive margin)")
    print(f"N3 origin         {t['origin_violations']} violations over "
          f"{t['origin_certified']} certified origins")
    print(f"N4 uncertified    of {t['refused']}: head is the origin "
          f"{t['refused_head_is_origin']}, tied {t['refused_head_tied']}, "
          f"another carrier {t['refused_head_other']}")
    print(f"Q1 battery        {q['as_declared']}/{q['declared']} as declared, "
          f"reads sound {q['reads_sound']}/{q['reads']}, column 3 "
          f"{q['scripts']}/{q['answered']}, mutants rejected "
          f"{q['mutants_rejected']}/{q['mutants']}")
    print(f"marks             {report['marks']}")
    print(f"marks met         {report['met']} of {report['taken']} (L1 by "
          f"the build)")
    return 0 if report["met"] == report["taken"] else 1


def _timed_ask(args: argparse.Namespace) -> int:
    """One tie held open and resolved by asking (Phase 145): ``locate ...``
    or ``fork i``.  The informant is the developer told ``--truth``, or the
    person at the terminal with ``--interactive``."""
    if args.interactive:
        informant = tmq.InteractiveInformant()
    elif args.truth is None and not args.tie.startswith("fork"):
        print("give --truth LABEL (the developer as informant) or "
              "--interactive (answer the questions yourself)")
        return 2
    else:
        informant = None

    def _announce(read: str, tie) -> None:
        if args.json:
            return
        print(f"read              {read}")
        print(f"tie               {len(tie.candidates)} candidates held "
              f"open: {', '.join(tie.label(c) for c in tie.candidates)}")

    r = tmq.run_dialogue(args.tie, args.truth, informant=informant,
                         confirm=args.confirm, announce=_announce)
    if args.json:
        print(json.dumps(_plain(r), indent=1, sort_keys=True))
        return 0
    if not r["opened"]:
        print(f"read              {r['read']}")
        return 0
    for s in r["steps"]:
        removed = (f"; removes {', '.join(s['removed'])}" if s["removed"]
                   else "; removes nothing")
        print(f"  t={s['t']} {s['mode']:<9} {s['question']} -> {s['answer']} "
              f"({s['informant']}){removed}")
    print(f"status            {r['status']}"
          + (f": {r['value']}" if r["value"] else "")
          + f" after {r['asked']} question(s)")
    if r["status"] == "resolved":
        print(f"rests on          {tmq.TRUTHFUL}")
    elif r["status"] == "contradicted":
        print("contradicted      no candidate fits every answer, so some "
              "answer was false (GLM.TimedQuestion.contradicted_not_truthful)")
    return 0 if r["status"] == "resolved" else 1


def _address_read(args: argparse.Namespace) -> int:
    """The address read (Phase 143): the `locate` kind on six query sets,
    the tampered tables, the question battery and the wiring census -- the
    marks of ``studies/ADDRESS_READ_STUDY.md``."""
    if args.write:
        path = ars.write_measurements()
        print(f"wrote {path}")
        print(f"digest {ars.module_digest()}")
        return 0
    condition = ars.state()
    report = ars.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    if args.json:
        print(json.dumps(_plain(report), indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    for name, r in report["sets"].items():
        extra = ""
        if "unguarded" in r:
            extra = (f"; unguarded ladder {r['unguarded']['correct']}/"
                     f"{r['unguarded']['wrong']}")
        print(f"  {name:<9} {r['correct']:>3} correct {r['wrong']:>2} wrong "
              f"{r['refused']:>3} refused; origin certified "
              f"{r['origin_certified']}{extra}")
    t = report["tamperings"]
    print(f"T1 tamperings     {t['refused']} of {t['of']} refused stale-table")
    q = report["questions"]
    print(f"Q1 questions      fixed {q['fixed_as_declared']}/{q['fixed']}, "
          f"predicted {q['predicted_as_declared']}/{q['predicted']}, sound "
          f"{q['reads_sound']}/{q['reads']}, scripts {q['scripts']}/"
          f"{q['answered']}, mutants {q['mutants_rejected']}/{q['mutants']}")
    c = report["wiring"]["census"]
    print(f"W1 wiring         {c['reached']} of {c['reasoning']} reached; "
          f"guards reached {report['wiring']['guards_reached']}; diverted "
          f"{report['wiring']['diverted']}")
    print(f"marks             {report['marks']}")
    print(f"marks met         {report['met']} of {report['taken']}")
    return 0 if report["met"] == report["taken"] else 1


def _placement_guard(args: argparse.Namespace) -> int:
    """The placement guard (Phase 129): the cell guard with a radius read
    from the carriers, on four query sets, beside the union retirement."""
    if args.write:
        path = plg.write_measurements()
        print(f"wrote {path}")
        print(f"digest {plg.module_digest()}")
        return 0
    condition = plg.state()
    report = plg.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    rows = {name: {kind: [r[kind]["correct"], r[kind]["wrong"]]
                   for kind in ("plain", "cell", "placed")}
            for name, r in report["read"].items()}
    union = {"ladder": report["union"]["ladder"],
             "fourth_correct": report["union_fourth"]["correct"],
             "fourth_wrong": report["union_fourth"]["wrong"]}
    if args.json:
        print(json.dumps(_plain({"cache": condition["verdict"], "sets": rows,
                                 "union": union, "marks": report["marks"]}),
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    for name, r in rows.items():
        print(f"  {name:<9} ladder {r['plain'][0]:>3}/{r['plain'][1]:<2} "
              f"cell guard {r['cell'][0]:>3}/{r['cell'][1]:<2} "
              f"placement guard {r['placed'][0]:>3}/{r['placed'][1]:<2}"
              f" (correct/wrong)")
    print(f"union retirement  {' '.join(union['ladder'])}: fourth set "
          f"{union['fourth_correct']} correct {union['fourth_wrong']} wrong")
    print(f"marks             {report['marks']}")
    return 0


# ---------------------------------------------------------------------------
#  cumulativity
# ---------------------------------------------------------------------------

def _cumulativity(args: argparse.Namespace) -> int:
    """The refinement check every declared layer family has to pass."""
    report = cml.cumulativity_report()
    if args.json:
        print(json.dumps({
            "families": [{"key": row["key"], "shipped": row["shipped"],
                          "passes": row["passes"],
                          "defects": list(row["defects"])}
                         for row in report["families"]],
            "edges_checked": report["edges_checked"],
            "non_edges_checked": report["non_edges_checked"],
            "holds": report["holds"],
        }, indent=1, sort_keys=True))
        return 0 if report["holds"] else 1
    print(f"families          {report['count']} "
          f"({report['shipped']} shipped)")
    print(f"edges             {report['edges_checked']} checked, "
          f"{report['non_edges_checked']} declared non-edges")
    for row in report["families"]:
        state = "passes" if row["passes"] else "DEFECT"
        ships = "ships" if row["shipped"] else "not shipped"
        print(f"  {row['key']:<26} {state:<7} ({ships})")
        for defect in row["defects"]:
            print(f"    {defect}")
        for loss in row["conflations"]:
            if loss["count"]:
                print(f"    conflates {loss['count']} pair(s) at "
                      f"{loss['rung']} -- a resolution, not a defect")
    print(f"rule holds        {report['holds']}")
    return 0 if report["holds"] else 1


# ---------------------------------------------------------------------------
#  ladder
# ---------------------------------------------------------------------------

def _ladder(args: argparse.Namespace) -> int:
    """The construction ladder: every rung, and the escalation that walks it.

    ``--write`` re-takes the measurement, which is about a minute of exact
    decoding; without it the stored one is read and its freshness reported.
    """
    if args.write:
        path = lesc.write_measurements()
        print(f"wrote {path}")
        print(f"digest {lesc.module_digest()}")
        return 0
    condition = lesc.state()
    report = lesc.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    best = report["best_fixed_rung"]
    if args.json:
        print(json.dumps({"cache": condition["verdict"],
                          "carriers": report["carriers"],
                          "orders": report["orders"]["totals"],
                          "fixed_rungs": report["fixed_rungs"]["totals"],
                          "oracle": report["oracle"],
                          "order_cost": report["order_cost"],
                          "cheapest_order": report["cheapest_order"]},
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"carriers          {report['carriers']} over "
          f"{len(report['registers'])} registers, "
          f"{len(report['perturbations'])} perturbations")
    print("order             correct  wrong  refused        work")
    for name, scores in report["orders"]["totals"].items():
        print(f"  {name:<15} {scores['correct']:>6} {scores['wrong']:>6} "
              f"{scores['refused']:>8} {scores['cost']:>11}")
    print("rung alone        correct  wrong  refused        work")
    for rung, scores in report["fixed_rungs"]["totals"].items():
        if rung == "oracle":
            continue
        print(f"  {rung:<15} {scores['correct']:>6} {scores['wrong']:>6} "
              f"{scores['refused']:>8} {scores['cost']:>11}")
    print(f"oracle            {report['oracle']}")
    print(f"best single rung  {best['rung']} at {best['correct']}")
    print(f"cheapest order    {report['cheapest_order']}")
    print(f"rungs disagree    {report['agreement']['rungs_disagree']}")
    before = report.get("before")
    if before is not None:
        scores = before["orders"]["totals"]["middle_out"]
        print(f"before ({before['ladder_length']} rungs)  "
              f"{scores['correct']} correct, {scores['wrong']} wrong, "
              f"{scores['refused']} refused")
    sweep = report.get("length_sweep")
    if sweep is not None:
        print("ladder length     rungs  correct  wrong  refused  "
              "disagree  order-independent")
        for row in sweep["rows"]:
            wrong = max(int(value) for value in row["wrong"].values())
            print(f"  {'':<13} {row['length']:>5} "
                  f"{row['correct']['middle_out']:>8} {wrong:>6} "
                  f"{row['refused']['middle_out']:>8} "
                  f"{row['rungs_disagree']:>9}  "
                  f"{'yes' if row['order_independent'] else 'NO'}")
        print(f"longest safe      {sweep['longest_safe']} rungs; "
              f"first broken {sweep['first_broken']}")
    return 0



# ---------------------------------------------------------------------------
#  normladder, operations, blockers
# ---------------------------------------------------------------------------

def _normladder(args: argparse.Namespace) -> int:
    """The norm-indexed family of rungs, and the escalation over it."""
    from .reasoning import norm_escalation as nesc
    if args.write:
        path = nesc.write_measurements()
        print(f"wrote {path}")
        print(f"digest {nesc.module_digest()}")
        return 0
    condition = nesc.state()
    report = nesc.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "declared": report["declared"]["orders"]["totals"],
            "repaired": report["repaired"]["orders"]["totals"],
            "repair": {"ladder": report["repair"]["ladder"],
                       "safe": report["repair"]["safe"],
                       "gaps": report["repair"]["gaps"]},
            "sweep": {"longest_safe": report["sweep"]["longest_safe"],
                      "first_broken": report["sweep"]["first_broken"]},
        }, indent=1, sort_keys=True))
        return 0
    family = report["family"]
    print(f"cache             {condition['verdict']}")
    print(f"family            {family['rung_count']} rungs, "
          f"{len(family['completeness']['norms'])} norms, "
          f"complete {family['completeness']['complete']}, "
          f"chain holds {family['chain']['holds']}")
    print("ladder                                    rungs  correct  wrong  "
          "refused  safe")
    for key, title in (("declared", "the full power-of-two family"),
                       ("repaired", "after the retirement rule"),
                       ("chain", "the same family through B"),
                       ("named_rungs", "the eleven named rungs")):
        totals = report[key]["orders"]["totals"]["middle_out"]
        safe = totals["wrong"] == 0
        print(f"  {title:<39} {len(report[key]['ladder']):>5} "
              f"{totals['correct']:>8} {totals['wrong']:>6} "
              f"{totals['refused']:>8}  {'yes' if safe else 'NO'}")
    repair = report["repair"]
    print(f"repaired ladder   {' '.join(repair['ladder'])}")
    print(f"norms left empty  {list(repair['gaps'])}")
    print("family length     rungs  correct  wrong  refused  safe")
    for row in report["sweep"]["rows"]:
        print(f"  {'':<13} {row['length']:>5} "
              f"{row['correct']['middle_out']:>8} "
              f"{max(row['wrong'].values()):>6} "
              f"{row['refused']['middle_out']:>8}  "
              f"{'yes' if row['safe'] else 'NO'}")
    print(f"longest safe      {report['sweep']['longest_safe']} rungs; "
          f"first unsafe {report['sweep']['first_broken']}")
    return 0


def _operations(args: argparse.Namespace) -> int:
    """Escalation applied to operations that are not retrieval."""
    from .reasoning import operation_escalation as oesc
    if args.write:
        path = oesc.write_measurements()
        print(f"wrote {path}")
        print(f"digest {oesc.module_digest()}")
        return 0
    condition = oesc.state()
    report = oesc.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    rows = list(report["operations"]) + [report["equation"]]
    if args.json:
        print(json.dumps({"cache": condition["verdict"],
                          "operations": {row["operation"]: row["escalation"]
                                         for row in rows},
                          "helped": report["helped"],
                          "no_gain": report["no_gain"],
                          "unsafe": report["unsafe"]},
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print("operation     queries  correct  wrong  refused  best rung  prior  "
          "control   gain")
    for row in rows:
        score = row["escalation"]
        print(f"  {row['operation']:<11} {score['queries']:>6} "
              f"{score['correct']:>8} {score['wrong']:>6} "
              f"{score['refused']:>8} "
              f"{row['best_rung_score']['correct']:>10} "
              f"{row['control_label_prior']['correct']:>6} "
              f"{row['control_substrate_removed']['correct']:>8} "
              f"{row['gain_over_best_rung']:>6}")
    print(f"helped            {', '.join(report['helped']) or 'none'}")
    print(f"no gain           {', '.join(report['no_gain']) or 'none'}")
    print(f"unsafe            {', '.join(report['unsafe']) or 'none'}")
    return 0


def _second_reading(args: argparse.Namespace) -> int:
    """A second reading required to agree before an operation answers."""
    from .reasoning import second_reading as sread
    if args.write:
        path = sread.write_measurements()
        print(f"wrote {path}")
        print(f"digest {sread.module_digest()}")
        return 0
    condition = sread.state()
    report = sread.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    marks = report["marks_report"]
    if args.json:
        print(json.dumps({
            "cache": condition["verdict"],
            "adopted": marks["adopted"],
            "shipped": marks["shipped"],
            "verdict": marks["verdict"],
            "program": {key: row["program"]
                        for key, row in marks["verdicts"].items()},
        }, indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print("operation     reading   queries  correct  wrong  refused")
    for row in report["operations"]:
        for key in ("primary", "code", "margin"):
            score = row["readings"][key]
            print(f"  {row['operation']:<11} {key:<8} {score['queries']:>7} "
                  f"{score['correct']:>8} {score['wrong']:>6} "
                  f"{score['refused']:>8}")
    print("configuration   program correct  wrong  refused  given up  "
          "removed  matched  M1 M2 M3 M4")
    for key in sorted(marks["verdicts"]):
        row = marks["verdicts"][key]
        score = row["program"]
        flags = " ".join("y " if row[mark] else "n "
                         for mark in ("M1", "M2", "M3", "M4"))
        print(f"  {key:<14} {score['correct']:>14} {score['wrong']:>6} "
              f"{score['refused']:>8} {row['answers_given_up']:>9} "
              f"{row['wrongs_removed']:>8} "
              f"{row['matched_control_wrongs_removed']:>8}  {flags}")
    print(f"adopted           {', '.join(marks['adopted']) or 'none'}")
    print(f"shipped           {marks['shipped'] or 'none'}")
    return 0


def _blockers(args: argparse.Namespace) -> int:
    """What is between this system and fuller reasoning, measured."""
    from .reasoning import blockers as blk
    from .runtime.session import GeometricSession
    if args.write:
        path = blk.write_measurements(GeometricSession())
        print(f"wrote {path}")
        print(f"digest {blk.module_digest()}")
        return 0
    condition = blk.state()
    report = blk.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    probe = report["probe"]
    if args.json:
        print(json.dumps({"cache": condition["verdict"],
                          "probe": probe["canonical"],
                          "passed": probe["passed"],
                          "figures": report["figures"]},
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"probe             {probe['canonical']['correct']} correct, "
          f"{probe['canonical']['wrong']} wrong, "
          f"{probe['canonical']['refused']} refused of {probe['questions']}; "
          f"pass mark {probe['pass_mark']['correct_at_least']} -- "
          f"passed {probe['passed']}")
    print(f"paraphrase        {probe['stable']} of {probe['questions']} "
          f"score the same both ways")
    print("blocker                                            measurement")
    for blocker in report["blockers"]:
        measured = " and ".join(
            f"{name.strip()} = {report['figures'].get(name.strip())}"
            for name in str(blocker["measurement"]).split(" and "))
        print(f"  {blocker['key']:<16} {measured}")
    ledger = {}
    for row in report["ledger"]:
        ledger[row["class"]] = ledger.get(row["class"], 0) + 1
    print("faculty ledger    " + ", ".join(f"{count} {name}"
                                           for name, count
                                           in sorted(ledger.items())))
    return 0


# ---------------------------------------------------------------------------
#  oracle
# ---------------------------------------------------------------------------

def _oracle(args) -> int:
    """Blocker 1's own experiment: the probe questions, hand-translated."""
    from .reasoning import probe_oracle as po
    from .runtime.session import GeometricSession
    report = po.oracle_report(GeometricSession())
    if args.json:
        print(json.dumps({"counts": report["counts"],
                          "english_correct": report["english_correct"],
                          "parser_worth": report["parser_worth"],
                          "surface_worth": report["surface_worth"],
                          "witness_kinds": report["witness_kinds"]},
                         indent=1, sort_keys=True))
        return 0
    counts = report["counts"]
    print(f"questions         {report['questions']}")
    print(f"english           {report['english_correct']} correct as asked")
    print(f"translated        {counts['parsed']} parsed, "
          f"{counts['surface']} surface, {counts['absent']} absent")
    print(f"parser worth      {report['parser_worth']} questions")
    print(f"surface worth     {report['surface_worth']} questions")
    print("question         class     the query it should become")
    for row in report["rows"]:
        print(f"  {row['key']:<15} {row['class']:<8} "
              f"{row['query'] or '(not expressible)'}")
    return 0


# ---------------------------------------------------------------------------
#  fieldsurface
# ---------------------------------------------------------------------------

def _fieldsurface(args) -> int:
    """The field surface, measured against the prediction that bought it."""
    from .reasoning import field_surface as fs
    from .runtime.session import GeometricSession
    report = fs.surface_report(GeometricSession())
    census = report["census"]
    if args.json:
        print(json.dumps({"before": report["before"],
                          "after": report["after"],
                          "moved": list(report["moved"]),
                          "predicted": report["predicted"],
                          "still_surface": list(report["still_surface"]),
                          "tables": census["tables"],
                          "rows": census["rows"],
                          "addressable_pairs": census["addressable_pairs"]},
                         indent=1, sort_keys=True))
        return 0
    before, after = report["before"], report["after"]
    print(f"held and unreachable  {len(report['surface_keys'])} questions")
    print(f"declared reachable    {report['predicted']} "
          f"(unreachable: {', '.join(report['declared_unreachable'])})")
    print(f"moved                 {report['moved_count']}")
    print(f"split before          {before['parsed']} parsed, "
          f"{before['surface']} surface, {before['absent']} absent")
    print(f"split after           {after['parsed']} parsed, "
          f"{after['surface']} surface, {after['absent']} absent")
    print(f"addressable           {census['tables']} tables, "
          f"{census['rows']} rows, "
          f"{census['addressable_pairs']} (row, field) pairs")
    print("question         before -> after   the field query it becomes")
    for row in report["rows"]:
        print(f"  {row['key']:<15} {row['before']} -> {row['after']:<8} "
              f"{row['query'] or '(not expressible)'}")
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  ordering
# ---------------------------------------------------------------------------

def _ordering(args) -> int:
    """The ordering operation: what it answers, what it refuses, what it
    closes of the probe the field surface left one question short."""
    from .reasoning import coordinate_order as cord
    from .runtime.session import GeometricSession
    report = cord.comparison_report(GeometricSession())
    if args.json:
        print(json.dumps(
            {"answered": report["answered"],
             "refused": report["refused"],
             "declared": report["declared"],
             "as_declared": report["as_declared"],
             "refusal_reasons": list(report["refusal_reasons"]),
             "moved": list(report["moved"]),
             "before": report["before"],
             "after": report["after"],
             "surface_parsed": report["surface_parsed"],
             "surface_keys": report["surface_keys"]},
            indent=1, sort_keys=True))
        return 0
    before, after = report["before"], report["after"]
    print(f"declared comparisons  {report['declared']}")
    print(f"answered / refused    {report['answered']} / {report['refused']} "
          f"({', '.join(report['refusal_reasons'])})")
    print(f"as declared           {report['as_declared']} of "
          f"{report['declared']}")
    print(f"probe before          {before['parsed']} parsed, "
          f"{before['surface']} surface, {before['absent']} absent")
    print(f"probe after           {after['parsed']} parsed, "
          f"{after['surface']} surface, {after['absent']} absent")
    print("comparison         outcome          as declared")
    for row in report["rows"]:
        print(f"  {row['key']:<18} {row['outcome']:<16} "
              f"{'yes' if row['as_declared'] else 'NO'}")
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  conversation
# ---------------------------------------------------------------------------

def _conversation(args) -> int:
    """The conversation layer: which follow-ups bind to which antecedent,
    which refuse, and what the two controls do on the same set."""
    from .runtime import conversation as cv
    report = cv.conversation_report()
    if args.json:
        print(json.dumps(
            {"declared": report["declared"],
             "answered": report["answered"],
             "refused": report["refused"],
             "as_declared": report["as_declared"],
             "refusal_reasons": list(report["refusal_reasons"]),
             "reasons_declared": report["reasons_declared"],
             "alone_answered": report["alone_answered"],
             "control_rows": report["control_rows"],
             "control_wrong": report["control_wrong"]},
            indent=1, sort_keys=True))
        return 0
    print(f"declared follow-ups   {report['declared']}")
    print(f"answered / refused    {report['answered']} / {report['refused']} "
          f"({', '.join(report['refusal_reasons'])})")
    print(f"as declared           {report['as_declared']} of "
          f"{report['declared']}")
    print(f"no-context control    {report['alone_answered']} answered of "
          f"{report['declared']}")
    print(f"recency control       differs on {report['control_wrong']} of "
          f"{report['control_rows']}")
    print("follow-up                  outcome                as declared")
    for row in report["rows"]:
        print(f"  {row['key']:<26} {str(row['outcome']):<22} "
              f"{'yes' if row['as_declared'] else 'NO'}")
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  binding
# ---------------------------------------------------------------------------

def _binding(args) -> int:
    """Role-filler binding: what a bound relation gives back, what it refuses,
    and what the nearest-mask control says instead."""
    from .reasoning import role_binding as rb
    report = rb.binding_report()
    fibres, product = report["fibres"], report["product"]
    if args.json:
        print(json.dumps(
            {"roles": report["roles"],
             "declared": report["declared"],
             "recovered": report["recovered"],
             "refused": report["refused"],
             "as_declared": report["as_declared"],
             "refusal_reasons": list(report["refusal_reasons"]),
             "control_rows": report["control_rows"],
             "control_wrong": report["control_wrong"],
             "carriers": fibres["carriers"],
             "nameable": fibres["recoverable"],
             "ambiguous": fibres["ambiguous"],
             "largest_fibre": fibres["largest_fibre"],
             "product_recoverable": product["recoverable"]},
            indent=1, sort_keys=True))
        return 0
    print(f"declared bindings     {report['declared']} over "
          f"{report['roles']} roles")
    print(f"named / refused       {report['recovered']} / "
          f"{report['refused']} "
          f"({', '.join(report['refusal_reasons'])})")
    print(f"as declared           {report['as_declared']} of "
          f"{report['declared']}")
    print(f"nameable carriers     {fibres['recoverable']} of "
          f"{fibres['carriers']}, worst fibre {fibres['largest_fibre']} "
          f"in {fibres['largest_fibre_domain']}")
    print(f"product binding       recoverable from "
          f"{product['recoverable']} of {product['carriers']} known sides")
    print(f"nearest-mask control  names another carrier on "
          f"{report['control_wrong']} of {report['control_rows']}")
    print("binding                outcome              as declared")
    for row in report["rows"]:
        print(f"  {row['key']:<22} {str(row['outcome']):<20} "
              f"{'yes' if row['as_declared'] else 'NO'}")
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  extremum
# ---------------------------------------------------------------------------

def _extremum(args) -> int:
    """The extremum operation: which columns it folds, which it refuses, and
    under which of its four named reasons."""
    from .reasoning import column_extremum as cx
    from .runtime.session import GeometricSession
    report = cx.extremum_report(GeometricSession())
    if args.json:
        print(json.dumps(
            {"declared": report["declared"],
             "answered": report["answered"],
             "refused": report["refused"],
             "as_declared": report["as_declared"],
             "refusal_reasons": list(report["refusal_reasons"]),
             "reasons_declared": report["reasons_declared"],
             "ties": report["ties"]},
            indent=1, sort_keys=True))
        return 0
    print(f"declared columns      {report['declared']}")
    print(f"answered / refused    {report['answered']} / {report['refused']} "
          f"({', '.join(report['refusal_reasons'])})")
    print(f"as declared           {report['as_declared']} of "
          f"{report['declared']}")
    print(f"ties reported         {report['ties']}")
    print("column             outcome          as declared")
    for row in report["rows"]:
        print(f"  {row['key']:<18} {row['outcome']:<16} "
              f"{'yes' if row['as_declared'] else 'NO'}")
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  engineering
# ---------------------------------------------------------------------------

def _engineering(args) -> int:
    """Formula wheels, Smith chart, analogies, delta-sigma, and the
    engineering questions -- each producer's own figures, never pooled."""
    from .engineering import study
    report = study.engineering_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    w, s, a, d, lang = (report["wheels"], report["smith"], report["analogy"],
                        report["delta_sigma"], report["language"])
    print(f"wheels            {w['wheels']} wheels, {w['cases']} cases: "
          f"reference {w['reference_si_agree']}/{w['reference_explicit_agree']}"
          f", register SI7 {w['register_si7_agree']} EXT10 "
          f"{w['register_ext10_agree']} of {w['register_held']} held, "
          f"derivable {w['derivable_agree']}")
    print(f"                  Ohm wheel spokes {w['ohm_wheel_spokes']}, all "
          f"wheels {w['spokes_all_wheels']}, union flips {w['union_flips']}")
    print(f"smith             {s['passed']}/{s['checks']} checks; match "
          f"worst |Gamma|^2 {s['match']['worst_gamma2']} (bypass "
          f"{s['match']['bypass_gamma2']})")
    for name in ("force-voltage", "force-current"):
        r = a[name]
        print(f"analogy           {name}: e->m {r['electrical_to_mechanical']}"
              f"/{r['axioms'][0]}, m->e {r['mechanical_to_electrical']}/"
              f"{r['axioms'][1]}")
    print(f"                  scrambled control {a['scrambled-control']}, "
          f"degeneracy {a['degeneracy']}")
    print(f"delta-sigma       {d['passed']}/6 checks; gains "
          f"{d['gains_db_floor']}")
    print(f"language          {lang['total']} of {lang['questions']} "
          f"(baseline {lang['baseline']})")
    print(f"                  stress now {lang['stress_now']['counts']}, "
          f"first run {lang['stress_first_run']}")
    line = report["line_language"]
    print(f"line in words     {line['correct']} of {line['questions']} "
          f"answered, {line['refused_by_name']} refused by name, "
          f"{line['wrong']} wrong")
    lossy = s["line"]["lossy"]
    ll = report["lossy_language"]
    print(f"lossy line        {lossy['passed']}/{lossy['checks']} checks; "
          f"declared set {ll['counts']} of {ll['questions']} "
          f"(before: {ll['before']})")
    ph, pl = report["phasors"], report["phasor_language"]
    print(f"phasors           {ph['passed']}/{ph['checks']} checks")
    print(f"                  AC questions {pl['counts']} of "
          f"{pl['questions']} (before the frame: {pl['before']})")
    cw, cl = report["cross_wheel"], report["cross_wheel_language"]
    print(f"cross wheel       {cw['passed']}/{cw['checks']} statements; "
          f"mechanical set {cl['counts']} of {cl['questions']}")
    rt, rl = report["rotating"], report["rotating_language"]
    print(f"rotational pair   {rt['passed']}/{rt['checks']} statements; "
          f"rotational set {rl['counts']} of {rl['questions']}")
    return 0


# ---------------------------------------------------------------------------
#  hidden memory
# ---------------------------------------------------------------------------

def _hidden_memory(args) -> int:
    """The hidden-memory benchmark, and what the frame gives the GLM.

    The verification costs a quarter of a second; the measurement and its two
    ablations cost about 50 s, so ``--verify-only`` skips them and the declared
    set is scored in either case.  This is the line the intake record's
    ``glm_use`` names.
    """
    from .reasoning import hidden_memory as hm
    from .reasoning import hidden_memory_words as words
    checks = words.checks_report()
    surface = words.surface()
    register = str(words.RECORDED["register"])
    payload = {"verification": hm.verification(), "checks": checks,
               "declared": surface}
    if not args.verify_only:
        payload["register"] = register
        payload["measurement"] = hm.measurement(register)
        payload["controls"] = hm.controls(register)
    if args.json:
        print(json.dumps(payload, indent=1, sort_keys=True, default=str))
        return 0
    print(hm.report())
    print(f"  frame checks         {checks['passed']}/{checks['checks']}")
    c = surface["counts"]
    print(f"  declared questions   {c['correct']} correct, "
          f"{c['correct-refusal']} correct refusals, {c['wrong']} wrong "
          f"of {surface['questions']}")
    if not args.verify_only:
        print()
        print(hm.measurement_report(register))
        print()
        print(hm.controls_report(register))
    return 0


# ---------------------------------------------------------------------------
#  the ladder's rule
# ---------------------------------------------------------------------------

def _nowmoment_ladder(args) -> int:
    """The supplied ladder's rule read against its own table.

    The marks are printed before the figures, so no figure is read before the
    mark that decides it (D13).  The whole line costs about 0.2 s.  Two marks
    miss: the item's rows are resolved at a rung that carries no number, and
    its rate of 6 of 6 is not the rule's 1 of 6.
    """
    from .reasoning import nowmoment_ladder as ladder
    got = ladder.marks()
    counts = ladder.marks_report()
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": ladder.audit()}, indent=1, sort_keys=True))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    print(ladder.report())
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  the Phase 2 escalation claim
# ---------------------------------------------------------------------------

def _nowmoment_escalation(args) -> int:
    """The supplied V4 Phase 2 claim read against the exact 32D/48D lattices."""
    from .reasoning import nowmoment_escalation as esc
    report = esc.report()
    got = esc.marks(report)
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in esc.summary_lines(report):
        print(f"  {line}")
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


def _dimensions_request(args) -> int:
    """The supplied dimensions_aristotle RequestProject Lean folder audit."""
    from .reasoning import dimensions_request as dr
    raw = getattr(args, "what", "")
    what = " ".join(raw) if isinstance(raw, list) else (raw or "")
    low = what.strip().lower()
    if low in ("", "all", "study"):
        topic = ""
    elif low in dr.TOPICS:
        topic = low
    else:
        print(f"dimensions request: refused -- {what.strip()!r} is not one "
              "of files, lean, claims, numbers, place")
        return 1
    report = dr.report()
    got = dr.marks(report)
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement,
                                            "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in dr.topic_lines(report, topic):
        print(f"  {line}")
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


def _leech_round(args) -> int:
    """The supplied leechlean round folder audited against the tree."""
    from .reasoning import leech_round as lr
    raw = getattr(args, "what", "")
    what = " ".join(raw) if isinstance(raw, list) else (raw or "")
    low = what.strip().lower()
    if low in ("", "all", "study"):
        topic = ""
    elif low in lr.TOPICS:
        topic = low
    else:
        print(f"leech round: refused -- {what.strip()!r} is not one of "
              "files, port, lean, report, questions")
        return 1
    report = lr.report()
    got = lr.marks(report)
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement,
                                            "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in lr.topic_lines(report, topic):
        print(f"  {line}")
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


def _nowmoment_query(args) -> int:
    """The supplied V4 Phase 1 query loop read over the package's own carriers."""
    from .reasoning import nowmoment_query as nq
    raw = getattr(args, "what", "")
    what = " ".join(raw) if isinstance(raw, list) else (raw or "")
    low = what.strip().lower()
    if low in ("", "all", "study", "rows", "questions", "nonsense", "clean"):
        report = nq.report()
        got = nq.marks(report)
        counts = report["marks"]
        if args.json:
            print(json.dumps({"marks": counts,
                              "detail": {name: {"statement": statement,
                                                "held": held}
                                         for name, statement, held in got},
                              "figures": report}, indent=1, sort_keys=True,
                             default=str))
            return 0
        print("the marks, declared before the figures")
        for name, statement, held in got:
            print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
        print()
        for line in nq.summary_lines(report):
            print(f"  {line}")
        print(f"  marks met            {counts['met']}/{counts['marks']}, "
              f"missed: {', '.join(counts['missed'])}")
        return 0
    try:
        parsed = nq.parse_carrier(what)
    except ValueError as error:
        print(f"nowmoment query: refused -- {error}")
        return 1
    loop = nq.resolve_carrier(parsed["carrier"])
    now = nq.now_report(parsed["carrier"])
    trace = ", ".join(f"{entry['rung']} {entry['ambiguity']} "
                      f"({entry['cell']})" for entry in loop["trace"])
    if args.json:
        print(json.dumps({"carrier": parsed["label"], "loop": loop,
                          "now": now}, indent=1, sort_keys=True, default=str))
        return 0
    if loop["resolved"]:
        print(f"carrier {parsed['label']}: resolves at {loop['rung']} "
              f"naming {loop['named']}")
    else:
        print(f"carrier {parsed['label']}: refused by the loop -- no rung "
              "names exactly one declared carrier")
    print(f"  NowMoment: coordinate {now['coordinate']}, coset weight "
          f"{now['coset_weight']}, codeword {now['is_codeword']}, candidates "
          f"{now['candidates']}, tax {now['tax']}")
    print(f"  trace: {trace}")
    return 0


# ---------------------------------------------------------------------------
#  the hidden-memory longer-walk and second-order follow-up
# ---------------------------------------------------------------------------

def _hidden_memory_longer(args) -> int:
    """The hidden-memory benchmark on longer walks and with a second-order register."""
    from .reasoning import hidden_memory_longer as hml
    report = hml.report()
    got = hml.marks()
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in hml.summary_lines():
        print(f"  {line}")
    print(f"  marks met            {len(counts['met'])}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  the cent compiler certificate gaps
# ---------------------------------------------------------------------------

def _compile_gaps(args) -> int:
    """Why the cent compile certificate is partial on the square-root formula."""
    from .reasoning import cent_certificate_gaps as gaps
    report = gaps.report()
    got = gaps.marks()
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in gaps.summary_lines():
        print(f"  {line}")
    print(f"  marks met            {len(counts['met'])}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  the cent compiler unread folders
# ---------------------------------------------------------------------------

def _compile_folders(args) -> int:
    """The three unread folders of the cent compiler, read exactly."""
    from .reasoning import cent_unread_folders as unread
    report = unread.report()
    got = unread.marks()
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in unread.summary_lines():
        print(f"  {line}")
    print(f"  marks met            {len(counts['met'])}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  the cent compiler derived scale route
# ---------------------------------------------------------------------------

def _compile_scale(args) -> int:
    """The cent compiler's scale route derived from fixed-factor multiplication."""
    from .reasoning import cent_scale_route as route
    report = route.report()
    got = route.marks()
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in route.summary_lines():
        print(f"  {line}")
    print(f"  marks met            {len(counts['met'])}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


def _compile_sqrt(args) -> int:
    """The cent compiler's sqrt route and three-stage handoff."""
    from .reasoning import cent_sqrt_route as route
    report = route.report()
    got = route.marks()
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "figures": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    for line in route.summary_lines():
        print(f"  {line}")
    print(f"  marks met            {len(counts['met'])}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  the ghost census
# ---------------------------------------------------------------------------

def _macwilliams(args) -> int:
    """The MacWilliams fixed points of the Golay and hexacode enumerators."""
    from .substrate import mog
    report = mog.macwilliams_report()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    golay, hexa = report["golay"], report["hexacode"]
    wrong = report["item_binary_on_hexacode"]
    controls = report["controls"]
    alignment, scaling = report["alignment"], report["scaling"]

    def poly(enum):
        return " + ".join(
            f"{count}x^{w}" if w else str(count)
            for w, count in sorted(enum.items()) if count)

    print("the marks, declared before the figures")
    print(f"  M1-M5  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}" if marks["missed"] else ""))
    print()
    print(f"  Golay [24,12,8]      W = {poly(golay['weight_enum'])}, "
          f"fixed point: {golay['fixed']}, W(1) = {golay['w1']}")
    print(f"  Hexacode [6,3,4]     W = {poly(hexa['weight_enum'])}, GF(4) "
          f"fixed point: {hexa['fixed']}, W(1) = {hexa['w1']}")
    print(f"  item's binary call   fixed point: {wrong['fixed']}, W(1) = "
          f"{wrong['w1'].numerator}")
    print(f"  tree MOG alignment   {alignment['shadows_in_hexacode']} of "
          f"{alignment['codewords']} cast a hexacode word, shadow weights "
          + "/".join(str(alignment['shadow_weights'][w]) for w in (0, 4, 6)))
    print(f"  weight scaling       holds on {scaling['scaling_holds']} of "
          f"{scaling['columns_0_or_2']} codewords with columns 0 or 2; "
          f"{scaling['failures']} codewords fail it")
    print(f"  controls             perturbed Golay fixed: "
          f"{controls['perturbed_golay_fixed']}; [3,1] repetition fixed: "
          f"{controls['repetition_31_fixed']}; "
          f"{controls['weight8_shadow0']} weight-8 shadow-0 words fail")
    return 0


def _hodge_audit(args) -> int:
    """The Hodge folder's finite claims audited on the tree's Golay code."""
    from .substrate import ghost_census as ghost
    report = ghost.hodge_audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    ring, balanced = report["ring"], report["balanced"]
    covering, dhc = report["covering"], report["dhc"]
    ladder, emc2 = report["ladder"], report["emc2"]
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}" if marks["missed"] else ""))
    print()
    print(f"  ring             XOR closed {ring['xor_closed']}; AND "
          f"{ring['and_in_code']}/{ring['and_total']} = {ring['and_rate']}")
    print(f"  octad pairs      {ring['octad_pairs']} meet in "
          f"{ring['octad_intersections']}; AND in code "
          f"{ring['octad_and_in_code']} ({ring['octad_and_rate']})")
    print(f"  mass defect      octads {ring['octad_mass_defect']}; min distinct "
          f"nonzero {ring['min_defect_distinct_nonzero']} (8 with zero/equal)")
    print(f"  balanced pattern {balanced['codewords']} codewords of "
          f"{balanced['total']} vectors, {balanced['non_codewords']} non-codewords")
    print(f"  covering radius  {covering['radius']}, mean {covering['mean']}")
    print(f"  DHC alignment    plain {dhc['plain_aligned']} (parities "
          f"{dhc['parity_patterns']}), top-row flip {dhc['top_row_flip_normalized']}")
    print(f"  ladder           [4,2,2] {ladder['4_2_2']['rate']}, [8,4,4] "
          f"{ladder['8_4_4']['rate']}, info-12 "
          f"{ladder['truncation_12_info']['rate']}, dependent-12 "
          f"{ladder['truncation_12_dependent']['rate']}, 14-prefix "
          f"{ladder['truncation_14']['rate']}")
    print(f"  E = MC^2         zero-energy codewords "
          f"{emc2['zero_energy_codewords']}/{report['codewords']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _catenary_folder_one(args) -> int:
    """The supplied Catenary-Hodge folder 01, marks F1-F8 first."""
    from .substrate import catenary_folder_one as folder
    report = folder.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    ladder = report["ladder"]
    gray = report["gray_and_projection"]
    energy = report["energy_and_capstone"]
    module2 = report["module2"]
    fits = report["stored_fits"]
    leech = fits["leech"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder 01        {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"({'unchanged' if snap['matches_recorded'] else 'CHANGED'})")
    print(f"  ladder           [4,2,2] {ladder['4_2_2']['and_rate']}, "
          f"[8,4,4] {ladder['8_4_4']['and_rate']}, [14,7,2] d="
          f"{ladder['14_7']['d']} AND {ladder['14_7']['and_rate']}, "
          f"Golay {ladder['24_12_8']['and_rate']}")
    t = ladder["12_6_6"]
    print(f"  ternary [12,6,6] {t['weight_enumerator']}; GF(3) additive "
          f"closure {t['add_rate']}; wrong-field XOR "
          f"{t['bitwise_xor_rate']} / AND {t['bitwise_and_rate']}")
    print(f"  Gray / blocks    Lee isometry "
          f"{gray['gray']['isometry_pairs']}/16; "
          f"{gray['projections']['unique_projections']} unique projections")
    print(f"  energy / capstone zero syndrome "
          f"{energy['zero_energy_codewords']}/4096, H G^T = 0 "
          f"{energy['H_GT_zero_mod2']}, octad intersections "
          f"{energy['octad_intersection_weights']}")
    print(f"  module 2         identity {module2['identity']['noise_zero']}/"
          f"{module2['identity']['codewords']}/"
          f"{module2['identity']['ghosts']}; tree "
          f"{module2['tree']['codewords']}/{module2['tree']['ghosts']}")
    print(f"  stored fits      n_c {fits['n_c']['computed']}; Z4 0.4x FAIL; "
          f"dispersion R^2 {fits['dispersion']['r_squared_E2_vs_RHS']} FAIL; "
          f"Leech {leech['n_leech_points']}/196560 points, top3_isotropic "
          f"{leech['top3_isotropic_stored']} against a verdict saying isotropic")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _leech_bridge(args) -> int:
    """The supplied leechlean 3_leech_bridge folder, marks F1-F8 first."""
    from .substrate import leech_bridge as bridge
    report = bridge.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    cb = report["codebook"]
    corpus = report["corpus"]
    classes = report["class_map"]
    types = report["class_types"]
    stats = report["stats"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"({'unchanged' if snap['matches_recorded'] else 'CHANGED'})")
    print(f"  codebook         {cb['entries']} entries, "
          f"{cb['distinct_addresses']} distinct, all in Leech "
          f"{cb['all_in_leech']}, equal to data {cb['keys_equal_data']} "
          f"and {cb['shared_addresses_match_data']}")
    print(f"  move corpus      {corpus['moves']} distinct moves over "
          f"{corpus['total_occurrences']} ticks in {corpus['sequences']} "
          f"sequences, all in Leech {corpus['all_in_leech']}, summary "
          f"matches {corpus['summary_matches']}")
    print(f"  class map        {classes['distinct_class_words']} class words, "
          f"F2 rank {classes['f2_rank']}, zero class "
          f"{classes['zero_class_distinct']} move / "
          f"{classes['zero_class_occurrences']} occurrences, homomorphism "
          f"failures {classes['homomorphism_failures']} on "
          f"{classes['homomorphism_sequences']} sequences")
    print(f"  class types      distinct {types['distinct_census']}, weighted "
          f"{types['weighted_census']}, q mismatches "
          f"{types['q_mismatches']}")
    print(f"  move statistics  mean norm2 {stats['mean_norm2']} "
          f"({stats['mean_norm2_rounded']}), median "
          f"{stats['median_norm2']}, top 50 share "
          f"{stats['top50_share']} = {stats['top50_percent_rounded']}%, "
          f"demo match {stats['matches_demo']}")
    print(f"  refusals         SVD embedding, KD-tree correction, random "
          f"corruption, closure null, wall-clock elapsed, old 442-file "
          f"snapshot and demo percentages")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _design_track(args) -> int:
    """The supplied design-track folder, marks F1-F8 first."""
    from .substrate import design_track as dt
    report = dt.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    golay = report["golay"]
    cosets = report["cosets"]
    sextets = report["sextets"]
    clar = report["clarification"]
    head = report["headtohead"]
    records = report["records"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"({'unchanged' if snap['matches_recorded'] else 'CHANGED'})")
    print(f"  cyclic Golay     {golay['codewords_distinct']} codewords, "
          f"weights {golay['weight_enumerator']}, self-dual "
          f"{golay['self_dual_basis_pairs'] == 0}, d "
          f"{golay['minimum_distance']}, punctured "
          f"{golay['punctured_minimum_distance']}, perfect "
          f"{golay['perfect_identity']}")
    print(f"  cosets           {golay['syndromes_hit']} syndromes, histogram "
          f"{golay['min_weight_histogram']}, weight-4 cosets "
          f"{golay['weight4_cosets']} with {golay['leaders_per_weight4']}, "
          f"tetrads {cosets['weight4_leaders']} distinct "
          f"{cosets['tetrads_distinct']}")
    print(f"  sextets          {clar['sextets']} sextets, algebra "
          f"{sextets['sextet_algebra_all']}, orbits "
          f"{sextets['orbits_derived']} x {sextets['orbit_size_histogram']}, "
          f"profile {sextets['canonical_profile']}")
    print(f"  clarification    EIO {clar['eio_cases']} cases / "
          f"{clar['eio_parity_failures']} failures, Arm A "
          f"{clar['arm_A']['selection_ok']} cases / "
          f"{clar['arm_A']['coordinate_touches']} touches / floor "
          f"{clar['information_floor_bits']} bits, Arm B worst "
          f"{clar['arm_B']['worst']}, Arm C bits "
          f"{clar['arm_C']['transmitted_bits']}")
    print(f"  head-to-head     v1 {head['v1']['mask_incidences']} incidences, "
          f"{head['v1']['distinct_sensor_coords']} coords, "
          f"{head['v1']['single_flip_detected']}/{head['v1']['single_flip_total']} "
          f"= {head['v1']['single_flip_fraction']}; v2 "
          f"{head['v2']['mask_incidences']} incidences, "
          f"{head['v2']['distinct_sensor_coords']} coords, single "
          f"{head['v2']['single_flip_detected']}, double "
          f"{head['v2']['double_flip_detected']}, triple "
          f"{head['v2']['triple_flip_detected']}")
    print(f"  records          checks 26/26, 22/22, 22/22, 43/43, 3/3 pass "
          f"{records['all_stored_checks_pass']}; rows "
          f"{records['csv_rows']}; census23 changes "
          f"{len(records['hole_records']['changed_classes'])}/16 classes, "
          f"mismatches {records['hole_records']['delivered_mismatches']} -> "
          f"{records['hole_records']['corrected_mismatches']}; M24 "
          f"{records['m24_order']['corrected']}")
    print(f"  refusals         stored void/census23 geometry, wall-clock "
          f"time_s, op/latency counters, protocol body old M24 anchor; "
          f"no held check and no Lean verification")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _exact_wobble(args) -> int:
    """The supplied Exact Integer Wobble folder, marks F1-F8 first."""
    from .reasoning import exact_wobble as ew
    report = ew.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    exact_study = report["exact_study"]
    ext = report["extended"]
    awareness = report["awareness"]
    protocols = report["protocols"]
    optics = report["optics"]
    float_study = report["float_study"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}")
    print(f"  mantissa         supplied copy identical to tree "
          f"{report['static']['mantissa_identical']}; supplied study "
          f"not run (float literals {report['static']['study_float_literals']}, "
          f"float calls {report['static']['study_float_calls']})")
    print(f"  exact study      {exact_study['rows_ok']}/"
          f"{exact_study['rows_total']} entries, {exact_study['mean_run_ok']} "
          f"mean runs, twin pairs {exact_study['twin_ok']}/"
          f"{exact_study['twin_pairs']}, constant generators "
          f"{exact_study['constant_pairs_ok']}/7, comparative means "
          f"{exact_study['comparative_ok']}")
    print(f"  extended         mantissa {ext['mantissa_ok']} "
          f"({ext['mantissa_dyadic']} dyadic, {ext['mantissa_odd_prime']} "
          f"odd prime), harmony {ext['harmony_ok']}/50, Cesaro "
          f"{ext['cesaro_ok']}/7, Golay {ext['golay']['syndromes_hit']} "
          f"mean {ext['golay']['exact_mean']}, NRCI {ext['nrci_ok']}/7, "
          f"extended primes {ext['extended_primes_ok']}/24, Sturmian "
          f"targets {ext['sturmian_rows']}")
    print(f"  awareness        rows {awareness['rows_ok']}/7, bits lost "
          f"{awareness['bits_lost']}")
    print(f"  protocols        Protocol I {protocols['protocol_i']['standard_transitions']} "
          f"positional transitions, mean "
          f"{protocols['protocol_i']['standard_mean']}, max "
          f"{protocols['protocol_i']['standard_max']}, Gray "
          f"{protocols['protocol_i']['gray_transitions']}; null ordered "
          f"samples {optics['null']['ordered_samples_ok']}/9; TMM "
          f"samples {optics['tmm']['samples_ok']}/11")
    print(f"  float study      defect {float_study['negative_stream_counts']} "
          f"negative stream counts, {float_study['sum_not_600']}/57 sums "
          f"not 600")
    print(f"  refusals         float entropies/means, optics and persistence, "
          f"NRCI transcendental taxes, capped sentinel periods, PNG pixels "
          f"and wall-clock; no held check and no Lean verification")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _radix_grid(args) -> int:
    """The supplied Radix Grid folder, marks F1-F8 first."""
    from .reasoning import radix_grid as rg
    report = rg.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    grid = report["grid"]
    cross = report["cross_format"]
    docs = report["documents"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}")
    print(f"  grid             {grid['cells_ok']}/{grid['cells']} cells match "
          f"the integer formula; exact {grid['exact']}, noisy "
          f"{grid['noisy']}, coprime {grid['coprime']}, max ECW "
          f"{grid['max_ecw']}, colours {grid['hex_colors_unique']} "
          f"(green {grid['green']}, red {grid['red']}, yellow "
          f"{grid['yellow']})")
    print(f"  cross-format     CSV {cross['csv']['colors_ok']}/"
          f"{cross['csv']['color_cells']} colours, HTML "
          f"{cross['html']['cells_ok']}/{cross['html']['matched']} cells, "
          f"XLSX {cross['xlsx']['colors_ok']}/"
          f"{cross['xlsx']['color_cells']} colours in "
          f"{cross['xlsx']['solid_fills']} solid fills")
    print(f"  documents        exact count {docs['exact_count_matches']}, "
          f"smooth columns {docs['smooth_columns_all_exact']} "
          f"({docs['smooth_denominator_count']}), diagonal "
          f"{docs['diagonal_all_exact']}, ratios "
          f"{docs['ratio_half_all_exact']}/{docs['ratio_double_all_exact']}, "
          f"yellow absent {docs['yellow_endpoint_absent']}")
    print(f"  refusals         PNG pixels/.DS_Store, XLSX formatting and "
          f"timestamps, absent #FFFF00 endpoint, qualitative entropy and "
          f"squares packing; no held check and no Lean verification")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _exact_visibility(args) -> int:
    """The supplied exact_arithmetic_study folder, marks F1-F8 first."""
    from .reasoning import exact_visibility as ev
    report = ev.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    ex = report["exact_summary"]
    csvr = report["csv"]
    ctrl = report["controls"]
    docs = report["documents"]
    rt = ctrl["roundtrip"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}")
    print(f"  exact summary    {ex['records_ok']}/{ex['records_checked']} "
          f"case records match over {len(ex['archives'])} archives; "
          f"events empty {ex['events_exact_empty']}/60")
    print(f"  CSV              {csvr['run_rows_ok']}/{csvr['run_rows']} run rows "
          f"match; control first19 {csvr['control']['first19_match']}, "
          f"freeze {csvr['control']['frozen_value']}")
    print(f"  controls         cap deaths {[15, 17, 19, 21, 23]}, roundtrip "
          f"booleans {rt['cells'] - rt['boolean_failures']}/{rt['cells']}, "
          f"JS exact checks {ctrl['js_check']['ok']}, certified Henon "
          f"{ctrl['certified_henon']['records']} records, analysis tables "
          f"{ctrl['analysis_tables']['ok']}")
    print(f"  documents        defects recorded "
          f"{docs['all_defects_recorded']} (12 vs 15 cases, finite decimal "
          f"inputs, cap keys off by one, rounded multiplier heads, "
          f"non-decreasing bits label, stored-only giant control rows)")
    print(f"  refusals         float/decimal/mpmath/Node/empirical, "
          f"PNG/log/wall-clock/qualitative claims; supplied scripts not run; "
          f"no held check and no Lean verification")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _rgb_scripts(args) -> int:
    """The supplied rgb_study scripts folder, marks F1-F8 first."""
    from .reasoning import rgb_scripts as rs
    report = rs.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    st = report["static"]
    geo = report["geometry"]
    var = report["variants"]
    sp = report["sparse"]
    by = report["bytes"]
    docs = report["documents"]
    print("the marks, declared before the figures")
    print(f"  F1-F8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files, {snap['bytes']} bytes, "
          f"SHA-256 {snap['sha256']} "
          f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}")
    print(f"  static           {st['totals']['lines']} lines, "
          f"{st['totals']['float_literals']} float literals, "
          f"{st['totals']['float_calls']} float calls, "
          f"{st['totals']['path_joins']} path joins, "
          f"{st['totals']['numeric_divisions']} numeric divisions "
          f"({st['image_scaling_divisions']} scaling, "
          f"{st['timing_metric_divisions']} timing), {st['PIL_files']} PIL files")
    print(f"  geometry         {geo['big_palette']}-colour palette "
          f"{geo['big_queries']} queries top-256 equal brute force; emitted "
          f"{geo['emitted_states']}, unreachable {geo['unreachable_states']}; "
          f"all {geo['centres_checked']} centres no max-radius bound")
    print(f"  variants/sparse  {var['configurations']} configs, "
          f"{var['lists_compared']} variant lists {var['mismatches']} mismatches; "
          f"sparse {sp['queries']} queries {sp['mismatches']} mismatches")
    print(f"  bytes/schema     raw {by['raw_bytes']}, minimum "
          f"{by['minimum_payload']}, explicit {by['explicit_payload']}, "
          f"bitmap {by['bitmap_bytes']}, header "
          f"{by['payload_header_bytes']}, wrapped {by['wrapped_size']}, "
          f"compact {by['compact_model_bytes']} bytes, gate rejected "
          f"{by['gate_single_failures_rejected']}, schema rejected "
          f"{by['schema_rejections']}")
    print(f"  documents        defects recorded "
          f"{docs['all_defects_recorded']} (script count 27 to 32 repaired, 10 absent "
          f"script refs, 4 declared/2 emitted certificate states, "
          f"inconclusive documented not emitted, 13 numeric divisions, "
          f"20 /home/ubuntu paths and absent data)")
    print("  refusals         PIL/image/audio/puzzle/stored-working/"
          "wall-clock/RSS/benchmark claims; supplied scripts not run; "
          "no held check and no Lean verification")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _rgb_working(args) -> int:
    """The supplied rgb_study working folder, marks W1-W8 first, or one topic."""
    from .reasoning import rgb_working as rw
    topic = getattr(args, "topic", None)
    if topic:
        answer = rw.content_answer(topic)
        if not answer.get("known"):
            if args.json:
                print(json.dumps(answer, indent=1, sort_keys=True))
            else:
                print("rgb working: refused; " + str(answer.get("message")))
            return 1
        if args.json:
            print(json.dumps(answer, indent=1, sort_keys=True))
        else:
            print("rgb working: " + rw.content_text(str(answer["topic"]), answer["answer"]))
        return 0
    report = rw.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    snap = report["folder"]
    st = report["static"]
    sv = report["stored"]
    rwdata = report["rewire"]
    docs = report["documents"]
    cert = report["certificate"]
    counts = sv["counts"]
    states = cert["fixture_states"]
    print("the marks, declared before the figures")
    print(f"  W1-W8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    print(f"  folder           {snap['files']} files ({snap['json']} JSON, "
          f"{snap['python']} Python, {snap['markdown']} markdown), "
          f"{snap['bytes']} bytes, SHA-256 {snap['sha256']} "
          f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}")
    print(f"  stored JSON      {sv['verified_json_files']} files in "
          f"{sv['format_families']} families, {sv['invariant_failure_count']} "
          f"failures; Step 35 blocks {counts.get('step35_blocks')}, Step 36 "
          f"methods {counts.get('step36_methods')}, Step 37 rows "
          f"{counts.get('step37_rows')}, Step 38 rows {counts.get('step38_rows')}, "
          f"Step 41 stream metrics {counts.get('step41_stream_metrics')}, "
          f"top-k cases {counts.get('topk_cases')}, comparisons "
          f"{counts.get('topk_comparisons')}")
    print(f"  rewire           {rwdata['references']} references in "
          f"{rwdata['files']} files, {rwdata['unique_paths']} unique paths; "
          f"{rwdata['resolved_references']} resolved to "
          f"{rwdata['resolved_unique_paths']} paths, "
          f"{rwdata['unresolved_references']} absent external to "
          f"{rwdata['unresolved_unique_paths']} paths")
    print(f"  certificate      repaired states "
          f"{states.get('certified_complete')}/"
          f"{states.get('certified_tie_complete')}/"
          f"{states.get('exact_exhaustive')}/"
          f"{states.get('inconclusive')}; "
          f"non-inconclusive oracle "
          f"{cert['non_inconclusive_oracle_matches']}/"
          f"{cert['non_inconclusive_checked']}; supplied still emits 2")
    print(f"  documents        README {docs['readme_matching']}/"
          f"{docs['readme_claims']}, Whiteboard "
          f"{docs['whiteboard_matching']}/{docs['whiteboard_claims']}, "
          f"{docs['missing_working_count']} missing working refs, "
          f"{docs['missing_script_count']} missing script refs, script count "
          f"32 repaired {docs['script_count_defect_repaired']}")
    print(f"  static files     {len(st['python_files'])} Python scripts, "
          f"{st['python_lines']} lines, {st['python_float_calls']} float call, "
          f"{st['python_float_literals']} float literals, "
          f"{st['python_slash_operators']} slash operators; "
          f"{len(st['markdown_files'])} markdown files")
    print("  refusals         timing/RSS/throughput/PIL/image/audio/puzzle/"
          "replay/benchmark claims; supplied scripts and working Python not run; "
          "no held check and no Lean verification")
    print(f"  marks met        {marks['met_count']}/{marks['count']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _cohn_elkies(args) -> int:
    """The phantom-hunt folder's five stored rational certificates, marks first."""
    from .reasoning import cohn_elkies as ce
    report = ce.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}" if marks["missed"] else ""))
    print()
    for d in report["dims"]:
        c = report["certificates"][d]
        print(f"  d={d}  m={c['m']}  beta={c['beta']}  "
              f"bound <= {c['bound_decimal_40']}  verified {c['ok']}")
    e8 = report["e8"]
    print(f"  parity           all odd {report['parity']['all_odd']}, "
          f"lc identity {report['parity']['identity_all']}")
    print(f"  E8 shells        {e8['shells']} match 240 sigma_3(n) "
          f"{e8['match']} and the stored log {e8['log_match']}")
    controls = report["controls"]
    print(f"  controls         four perturbations refused "
          f"{controls['perturbations_refused']}, synthetic good/bad "
          f"{controls['synthetic_ok']}, folder opposite-sign helper refuses "
          f"all five {controls['folder_dual_helper_refuses']}")
    print(f"  tripwire         every bound square above the achieved density "
          f"square {all(report['tripwire'].values())}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _extension_family(args) -> int:
    """The explorations folder's 4096 one-bit extensions of G23, marks first."""
    from .reasoning import coset_extensions as ce
    report = ce.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}" if marks["missed"] else ""))
    print()
    fam = report["extension_family"]
    print(f"  masks            {fam['masks']}, distances "
          f"{fam['distance_counts']}, all syndromes hit "
          f"{fam['all_syndromes_covered']}, max list {fam['max_list']}")
    print(f"  stored table     text match {fam['table_text_match']}, rows match "
          f"{fam['table_rows_match']}, {fam['table_rows']} rows, counts sum "
          f"{fam['table_counts_sum']}")
    for r in fam["rows"]:
        print(f"  {r['codes']:5d} codes      silent wt-4 {r['silent']:5d}  "
              f"profile {r['profile']}")
    print(f"  silent formula   35 x weight-7 on all masks "
          f"{fam['silent_formula_all']}, weight-7 counts "
          f"{fam['weight7_counts']}")
    controls = report["controls"]
    print(f"  controls         complement pairing "
          f"{controls['complement_pairing']}, G24 {controls['g24']}, dead "
          f"coordinate {controls['dead_coordinate']}, perturbations refused "
          f"{report['perturbations_refused']}")
    print(f"  stored runs      four search codes match {report['runs']['ok']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _sortie_six(args) -> int:
    """The sortie-6 package folder audited exactly, marks first."""
    from .reasoning import sortie6_audit as s6
    report = s6.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    hs, im = report["checksums"], report["imports"]
    print(f"  folder           {report['folder']['files']} files, "
          f"{report['folder']['bytes']} bytes; checksums "
          f"{hs['matched']}/{hs['count']} present match; missing "
          f"{', '.join(hs['missing']) or 'none'}")
    print(f"  imports          {im['files_with_missing']} of 9 Python files "
          f"need absent modules {', '.join(im['missing_modules'])}; "
          f"census json present {im['census_json_present']}")
    gm = report["gate_m"]
    print(f"  Gate M           order {gm['N']}: Delta two ways "
          f"{gm['delta_two_engines']}, tau mod 691 {gm['tau_mod_691']}, "
          f"norm-2 {gm['theta_norm2']}, norm-4 {gm['shells']['4']}, "
          f"norm-6 {gm['shells']['6']}; 196560 = 1104 + "
          f"{gm['octads']}*128 + {gm['pm1']}; E8 match {gm['e8_match']}; "
          f"stored report {report['gate_m_report']['report_ok']}, log "
          f"{report['gate_m_report']['log_ok']}")
    for tag, c in report["certificates"].items():
        print(f"  certificate      {tag}: d {c['d']}, m {c['m']}, beta "
              f"{c['beta']}, ok {c['ok']}, bound6 {c['bound6']} "
              f"(floor {c['floor6']}, nearest {c['nearest6']})")
    led = report["ledger"]
    print(f"  ledger           {led['rows']} rows, {len(led['certified'])} "
          f"certified; rows match {led['cert_rows_match']}, log match "
          f"{led['log_ok']}; walls {', '.join(led['wall_reasons'])}; "
          f"float metadata fields {led['float_metadata_fields']}")
    qf = report["qfields"]
    ql = qf["ledger"]
    print(f"  quadratic fields {ql['rows']} rows: Q0 {ql['q0_ok']}/"
          f"{ql['q0']} ok; Q1 accepted {ql['q1_accepted']} left open; "
          f"refused {ql['q1_refused']} ({', '.join(ql['refusal_reasons'])}); "
          f"gcd reduction gap {qf['reduction_gap']}, B=0 skips count "
          f"{qf['b_zero_skips_root_count']}; report 1/32 "
          f"{ql['report_mentions_1_32']}, ledger 1/32 "
          f"{ql['ledger_has_1_32']}")
    twin = report["twin_pair"]
    print(f"  twin pair        Sturm count {twin['sturm_positive_roots']}, "
          f"intervals hold {twin['left_roots']} and {twin['right_roots']}; "
          f"1100-rung ladder sign changes {twin['ladder_sign_changes']}; "
          f"Taylor {twin['taylor_ok']}, Mobius {twin['mobius_ok']}, comment "
          f"typo {twin['comment_typo']}; sqrt2 width <= 2^-19 "
          f"{twin['sqrt2_width_le_2m19']}")
    pert = report["perturbations"]
    print(f"  perturbations    all four refused {pert['all_refused']} "
          f"(Gate M 1007, certificate U0, checksum hash, ledger bound)")
    return 0 if marks["met_count"] == marks["count"] else 1


def _sortie_five(args) -> int:
    """The fifth-sortie folder audited exactly, marks first."""
    from .reasoning import sortie5_audit as s5
    report = s5.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    man, src = report["manifest"], report["source"]
    print(f"  folder            {report['folder']['files']} files, "
          f"{report['folder']['bytes']} bytes; consolidated manifest "
          f"{man['entries']} entries: {man['present']} present, "
          f"{man['matched']} match, {len(man['stale'])} stale "
          f"({', '.join(man['stale'])}), {man['absent']} absent, "
          f"{len(man['extra'])} extra; reports identical "
          f"{man['reports_identical']}")
    print(f"  source            {src['blocked_count']} of 8 Python files "
          f"need absent libraries; standalone {', '.join(src['standalone'])}; "
          f"duplicate functions {src['duplicate_functions']} "
          f"(identical {src['k1_identical']}); m=13 record in code/ledger "
          f"{src['m13_in_code_or_ledger']}, in report "
          f"{src['m13_in_report']}")
    c = report["core"]
    print(f"  core              naive to_laguerre fails {c['naive_fails']} "
          f"({c['naive_error']}), hardened {c['hardened_result']}, "
          f"round-trips {c['roundtrips']}; condition rows equal "
          f"{c['condition_rows']}; Bareiss equals RREF "
          f"{c['bareiss_rref_ok']} (free dim {c['bareiss_rref']['dim_ref']}); "
          f"active vertex equal {c['active_vertex_ok']}")
    p = report["published"]
    print(f"  published         degree {p['degree']}, "
          f"{p['even_coefficients']} even coefficients, "
          f"{p['conditions']} conditions; det mod {s5.PRIME} "
          f"{p['det_mod_p']} (non-zero {p['det_nonzero']}); repeated contact "
          f"det {p['dup_det_mod_p']}; m=33 rows/rank "
          f"{p['m33']['rows']}/{p['m33']['rank_mod_p']} in "
          f"{p['m33']['variables']} variables, free "
          f"{p['m33']['free_parameters']}; sign obstruction "
          f"{p['sign_obstruction']}; T_p < 8pi {p['tp_lt_8pi']}; radius "
          f"floor 4dp {p['radius_floor_4dp']} vs quoted "
          f"{p['quoted_radius']} (consistent "
          f"{p['quoted_radius_consistent']})")
    led = report["ledger"]
    s = led["summary"]
    print(f"  ledger            {s['rows']} rows, {s['ok_count']} certified, "
          f"{s['distinct_count']} tags, {s['duplicates']} duplicates, time "
          f"total {s['time_total']} s, exceptions {s['exception_count']} "
          f"({', '.join(s['exceptions'])}); parity row '{led['parity_reason']}' "
          f"at {led['parity_time']} s; tripwire fields "
          f"{s['tripwire_fields']}; ledger has pass flag "
          f"{led['ledger_has_pass_flag']}; omega-5 rows "
          f"{led['ledger_omega5_rows']}; kappa-2 rows "
          f"{led['ledger_kappa2_contacts_rows']}")
    sh = report["shells"]
    print(f"  shells            E8 {sh['e8']} match {sh['e8_match']}; A2 "
          f"match {sh['a2_match']}, A2 dual match {sh['a2_dual_match']}; D4 "
          f"{sh['d4']} match {sh['d4_match']}")
    pert = report["perturbations"]
    print(f"  perturbations     five refused {pert['all_refused']} "
          f"(repeated contact det, inconsistent system, E8 240->239, "
          f"flipped ledger row, repeated even-sector contact rank "
          f"{pert['perturbed_rank']})")
    return 0 if marks["met_count"] == marks["count"] else 1


def _leech_engine(args) -> int:
    """The supplied leechlean engine folder audited exactly, marks first."""
    from .reasoning import leech_engine_audit as le
    report = le.audit()
    marks = report["marks"]
    sm = report["study_marks"]
    want = getattr(args, "what", "").strip().lower()
    allowed = {"", "engine", "codebook", "cosets", "experiments", "graph",
               "correction", "refusals"}
    if want not in allowed:
        print(f"leech engine: refused; '{args.what}' is not one of engine, "
              "codebook, cosets, experiments, graph, correction or refusals")
        return 1
    if args.json:
        payload = report
        if want in ("codebook", "cosets", "experiments", "graph",
                    "correction"):
            report_key = {"cosets": "coset"}.get(want, want)
            payload = {"marks": marks, "study_marks": sm,
                       want: report[report_key]}
        elif want == "refusals":
            payload = {"marks": marks, "study_marks": sm,
                       "perturbations": report["perturbations"],
                       "refusals": report["refusals"],
                       "preregistration_mismatches":
                           report["preregistration_mismatches"]}
        elif want == "engine":
            payload = {"marks": marks, "study_marks": sm,
                       "folder": report["folder"],
                       "source": report["source"]}
        print(json.dumps(payload, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print(f"  H1-H8  {sm['met_count']}/{sm['count']} met"
          + (f", missed: {', '.join(sm['missed'])}"
             if sm["missed"] else ""))
    print()
    f, src = report["folder"], report["source"]
    t = src["totals"]
    if want in ("", "engine"):
        print(f"  folder            {f['files']} files, {f['bytes']} bytes, "
              f"digest {f['sha256'][:12]}...{f['sha256'][-4:]}, all parse "
              f"{f['all_parse']}, no cache {f['no_cache']}")
        print(f"  source            {src['python_files']} Python files; float "
              f"literals {t['float_literals']}, float calls {t['float_calls']}, "
              f"random {t['random_calls']}, hash {t['hash_calls']}, write "
              f"{t['write_calls']}, clock {t['clock_calls']}, /home/z "
              f"{t['hardcoded_home']}; not float-free")
    cb = report["codebook"]
    if want in ("", "codebook"):
        print(f"  codebook          {cb['check']['entries']} entries, "
              f"{cb['check']['distinct_addresses']} distinct Leech addresses, "
              f"token total {cb['token_count_total']}, displaced "
              f"{cb['check']['displaced']}, top 50 match "
              f"{cb['top50_matches']}, coverage match {cb['coverage_match']}, "
              f"landmarks match {cb['landmarks_match']}")
    co = report["coset"]
    if want in ("", "cosets"):
        print(f"  cosets            {co['occupied_classes']} occupied, "
              f"occupancy {co['occupancy_histogram']}, min distance squared "
              f"{co['min_distance2']} (stored 32.00000000000001 refused), mean "
              f"parts/class {co['parts_per_class_mean_reduced']}")
    ex = report["experiments"]
    if want in ("", "experiments"):
        codec, dyn, lib = ex["codec"], ex["dynamics"], ex["library"]
        st, smp = lib["stitch"], ex["sample"]
        print(f"  experiments       codec {codec['exact_round_trips']}/"
              f"{codec['files']} exact, {codec['n_tokens']} tokens, ratio "
              f"{codec['expansion_factor_exact']}; energy "
              f"{dyn['weighted_energy']}; library {lib['edges']} edges, "
              f"{lib['contexts']} contexts; stitch {st['ticks']} ticks, "
              f"{st['new_parts']} new parts; sample {smp['ticks']} ticks "
              f"match {smp['file']}")
    gr = report["graph"]
    if want in ("", "graph"):
        sub, eg, sh = gr["file_subgraph"], gr["exp_graph"], gr["shared_joins"]
        print(f"  graph             subgraph {sub['nodes']} nodes / "
              f"{sub['edges']} edges exact {sub['exact']}; exp graph "
              f"{eg['n_parts']} parts match {eg['n_parts_matches']}, census "
              f"match {eg['constituent_census_matches']}; shared joins "
              f"{sh['matched']}/{sh['total']} match, {sh['refused']} refused")
    corr = report["correction"]
    if want in ("", "correction"):
        ci = corr["internal"]
        print(f"  correction        {ci['conditions']} conditions, "
              f"{ci['n_tokens']} tokens, internal identities "
              f"{ci['internal_identities_ok']}, sieve total "
              f"{ci['sieve_total']} (pre-registration said 2800), "
              f"stored rate fields refused {corr['stored_rate_fields_refused']}")
    if want in ("", "refusals"):
        ref = report["refusals"]
        refused = [k for k, v in ref.items()
                   if k not in ("held_checks_run", "lean_verified") and v]
        print(f"  refusals          {len(refused)} claims refused; perturbations "
              f"all refused {report['perturbations']['all_refused']}; held "
              f"checks run {ref['held_checks_run']}; Lean verified "
              f"{ref['lean_verified']}")
    if want == "":
        print("  pre-registration  H5: 5 of 25 shared joins match, 20 refused; "
              "H6: sieve sums are 1500, not 2800")
    return 0 if marks["met_count"] == marks["count"] else 1


def _leech_demo(args) -> int:
    """The supplied leechlean demo folder audited exactly, marks first."""
    from .reasoning import leech_demo_audit as ld
    report = ld.audit()
    marks = report["marks"]
    sm = report["study_marks"]
    want = (getattr(args, "what", "") or "").strip().lower()
    allowed = {"", "demo", "folder", "sample", "correction", "stitching",
               "moves", "journey", "refusals"}
    if want not in allowed:
        print(f"leech demo: refused; '{args.what}' is not one of demo, "
              "folder, sample, correction, stitching, moves, journey or "
              "refusals")
        return 1
    if args.json:
        payload = report
        if want in ("sample", "correction", "stitching", "moves",
                    "journey"):
            payload = {"marks": marks, "study_marks": sm,
                       want: report[want]}
        elif want == "folder":
            payload = {"marks": marks, "study_marks": sm,
                       "folder": report["folder"],
                       "source": report["source"]}
        elif want == "refusals":
            payload = {"marks": marks, "study_marks": sm,
                       "perturbations": report["perturbations"],
                       "refusals": report["refusals"],
                       "application_gain_claimed":
                           report["application_gain_claimed"]}
        print(json.dumps(payload, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print(f"  G1-G8  {sm['met_count']}/{sm['count']} met"
          + (f", missed: {', '.join(sm['missed'])}"
             if sm["missed"] else ""))
    print()
    f, src = report["folder"], report["source"]
    t = src["totals"]
    if want in ("", "demo", "folder"):
        print(f"  folder            {f['files']} files, {f['bytes']} bytes, "
              f"digest {f['sha256'][:12]}...{f['sha256'][-4:]}, kinds "
              f"{f['kinds']}, all parse {f['all_parse']}, no cache "
              f"{f['no_cache']}; {src['python_files']} Python files, "
              f"{t['lines']} lines, float literals {t['float_literals']}, "
              f"float calls {t['float_calls']}, random {t['random_calls']}, "
              f"write {t['write_calls']}; 0 Python /home/z paths, 1 old "
              f"/home/z path in demo_output.txt")
    smp = report["sample"]
    if want in ("", "demo", "sample"):
        print(f"  sample            {smp['file']} equals {smp['tree_file']} "
              f"{smp['tree_bytes_equal']}; {smp['tokens']} tokens, "
              f"{smp['addresses_in_lattice']} addresses in Leech, round trip "
              f"exact {smp['roundtrip_byte_exact']}, energy "
              f"{smp['energy_total']} ({smp['bits']} bits), path squared "
              f"{smp['path2']}, work matches {smp['work_matches_output']}, "
              f"first six match {smp['first6_match_output']}; shuffled "
              f"control refused")
    corr = report["correction"]
    if want in ("", "demo", "correction"):
        sc = corr["stored_correction"]
        print(f"  correction        ticks {corr['ticks']}, kw:theorem class "
              f"type {corr['kw_theorem_class_type']}, 1670/1686 = "
              f"{sc.get('fraction')} prints {sc.get('percent_1dp')}%; stored "
              f"count arithmetic holds; random slip run refused")
    st = report["stitching"]
    if want in ("", "demo", "stitching"):
        print(f"  stitching         transform exact {st['transform_exact']}, "
              f"{st['ticks']} ticks ({st['structural_ticks']} structural), "
              f"context {st['tick_counts']['context_verified']}, part "
              f"{st['tick_counts']['part_known']}, new "
              f"{st['tick_counts']['new']}, known joins "
              f"{st['join_counts']['known']}, new joins "
              f"{st['join_counts']['new']}; {len(st['new_parts'])} new parts, "
              f"projection exact {st['projection_byte_exact']}, six contexts "
              f"match {st['context_examples_match']}; sampled query refused")
    mv = report["moves"]
    if want in ("", "demo", "moves"):
        print(f"  moves             {mv['distinct_moves']} distinct directed "
              f"moves over {mv['total_moves']} ticks; mean "
              f"{mv['mean_norm2']} prints {mv['mean_norm2_rounded']}, median "
              f"{mv['median_norm2']}, top 50 share {mv['top50_share']} "
              f"prints {mv['top50_percent_rounded']}%; top six match "
              f"{mv['top6_matches_output']}; {mv['distinct_move_classes']} "
              f"class words, census {mv['class_type_census']}; class law "
              f"{mv['class_law_top2']}; random null and pairing refused")
    jr = report["journey"]
    if want in ("", "demo", "journey"):
        print(f"  journey           {jr['ticks']} ticks ({jr['statement_ticks']} "
              f"statement + {jr['proof_ticks']} proof); energy means "
              f"{jr['energy_statement']} -> {jr['energy_proof']} both print "
              f"24; move mean {jr['move_mean']} prints "
              f"{jr['move_mean_rounded']}; class types "
              f"{jr['class_types']}; net squared {jr['net2']}; tortuosity "
              f"{jr['tortuosity_1dp']}; first eight known "
              f"{jr['first8_all_known']}; stored models and medians refused")
    if want in ("", "demo", "refusals"):
        ref = report["refusals"]
        refused = [k for k, v in ref.items()
                   if k not in ("held_checks_run", "lean_verified") and v]
        print(f"  refusals          {len(refused)} claims refused; perturbations "
              f"all refused {report['perturbations']['all_refused']}; held "
              f"checks run {ref['held_checks_run']}; Lean verified "
              f"{ref['lean_verified']}; application gain claimed "
              f"{report['application_gain_claimed']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _leech_ablation(args) -> int:
    """The pre-registered leechlean diagnostic, marks first."""
    from .reasoning import leech_ablation as la
    report = la.report()
    marks = report["marks"]
    want = (getattr(args, "what", "") or "").strip().lower()
    allowed = {"", "diagnostic", "schemes", "result", "refusals"}
    if want not in allowed:
        print(f"leech ablation: refused; '{args.what}' is not one of "
              "diagnostic, schemes, result or refusals")
        return 1
    if args.json:
        payload = report
        if want == "result":
            payload = {"marks": marks, "evaluation": report["evaluation"],
                       "verdict": report["verdict"]}
        elif want == "schemes":
            payload = {"marks": marks, "schemes": [
                {"name": n, **report["evaluation"]["schemes"][n]}
                for n in la.SCHEMES]}
        elif want == "refusals":
            payload = {"marks": marks,
                       "perturbations": report["perturbations"],
                       "hygiene": report["hygiene"],
                       "refusals": report["refusals"],
                       "self_static": report["self_static"]}
        print(json.dumps(payload, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  B1-B8  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    sp, tr, ct = report["split"], report["training"], report["context"]
    ev = report["evaluation"]
    if want in ("", "diagnostic"):
        print(f"  split             {sp['train_count']} train / "
              f"{sp['test_count']} test files; {tr['transitions']} training "
              f"transitions; context {ct['size']}, K={ct['K']}")
        print(f"  raw features      {report['features']['dimensions']} integer "
              f"channels from {report['training']['train_files']} training files; "
              f"test files used {report['features']['test_files_used']}")
        ca = report["class_assignments"]
        print(f"  classes           current {ca['occupied_classes']} occupied, "
              f"unique {ca['unique_distinct']} words, "
              f"{ca['changed_from_current']} repaired; random same multiset "
              f"{ca['random_same_multiset']}")
    if want in ("", "result"):
        for name in la.SCHEMES:
            row = ev["schemes"][name]
            print(f"  {name:16}  {row['hits']}/{row['total']} "
                  f"({row['percent_1dp']}%)")
        print(f"  verdict           {report['verdict']}")
    if want in ("", "schemes"):
        print("  schemes           plain text exact bigram; raw features 24 "
              "integer channels; current codebook 24 Leech coordinates; "
              "current class, unique class and random class by Hamming")
    if want in ("", "refusals"):
        hy, ref = report["hygiene"], report["refusals"]
        print(f"  controls          item unchanged {hy['item_unchanged']}; "
              f"perturbations all refused "
              f"{report['perturbations']['all_refused']}; held checks run "
              f"{ref['held_checks_run']}; Lean verified "
              f"{ref['lean_verified']}; application gain claimed "
              f"{report['application_gain_claimed']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _dimensions_consolidated(args) -> int:
    """The consolidated dimensions package audited exactly, marks first."""
    from .reasoning import dimensions_consolidated_audit as da
    report = da.audit()
    marks = report["marks"]
    want = getattr(args, "what", "").strip().lower()
    allowed = {"", "folder", "certs", "ledger", "tables", "source", "docs",
               "shared"}
    if want not in allowed:
        print(f"dimensions consolidated: refused; '{args.what}' is not one of "
              "folder, certs, ledger, tables, source, docs or shared")
        return 1
    if args.json:
        payload = report
        if want == "certs":
            payload = {"marks": marks, "certificates": report["certificates"]}
        elif want == "ledger":
            payload = {"marks": marks, "ledger": report["ledger"]}
        elif want == "tables":
            payload = {"marks": marks, "tables": report["tables"]}
        elif want == "source":
            payload = {"marks": marks, "source": report["source"]}
        elif want == "docs":
            payload = {"marks": marks, "docs": report["docs"]}
        elif want == "shared":
            payload = {"marks": marks, "shared": report["shared"]}
        elif want == "folder":
            payload = {"marks": marks, "folder": report["folder"],
                       "manifest": report["manifest"],
                       "checksums": report["checksums"]}
        print(json.dumps(payload, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    f, man, chk = report["folder"], report["manifest"], report["checksums"]
    if want in ("", "folder"):
        print(f"  folder            {f['files']} files, {f['bytes']} bytes; "
              f"manifest {man['entries']} entries: {man['matched']} match, "
              f"absent {man['absent']}, {len(man['extra'])} extra; checksums "
              f"{chk['entries']} entries: {chk['matched']} match")
    src, c = report["source"], report["certificates"]
    if want in ("", "source"):
        print(f"  source            {src['python_files']} Python files "
              f"({src['top_count']} top, {src['src_count']} in src); "
              f"{src['blocked_count']} need absent libraries; "
              f"{src['home_path_total']} hardcoded /home/z paths; "
              f"{src['float_file_count']} files carry float or clock sites; "
              f"README determinism claim contradicted "
              f"{src['readme_determinism_contradicted']}")
    if want in ("", "certs"):
        rec = c["record"]
        best = c["best_by_d"]
        best_text = ", ".join(
            f"d={d} {v['bound6']}"
            for d, v in sorted(best.items(), key=lambda kv: int(kv[0])))
        print(f"  certificates      {c['counts']['total']} exact "
              f"({c['counts']['sortie2']} sortie-2, {c['counts']['sortie3']} "
              f"sortie-3, {c['counts']['sortie4']} sortie-4), all pass "
              f"{c['all_ok']}, tripwire clears {c['tripwire_all_ok']}; "
              f"d=4 record {rec['round6']} (floor {rec['floor6']}); best "
              f"{best_text}")
    led = report["ledger"]
    if want in ("", "ledger"):
        s3, s4 = led["sortie3"], led["sortie4"]
        col = "; ".join(
            f"{x['tag']} file {x['cert_round6']} best {x['best_round6']}"
            for x in s3["collisions"])
        print(f"  ledgers           sortie-3 {s3['rows']} rows "
              f"({s3['ok_rows']} ok, {s3['failed_rows']} failed, "
              f"{len(s3['collisions'])} collision: {col}); sortie-4 "
              f"{s4['rows']} rows ({s4['ok_rows']} ok, "
              f"{s4['failed_rows']} failed, all match files "
              f"{s4['all_cert_rows_match']})")
    tab = report["tables"]
    if want in ("", "tables"):
        print(f"  tables            frontier {tab['frontier_rows']} rows "
              f"ok {tab['frontier_all_ok']}; comparison "
              f"{tab['comparison_rows']} rows ok {tab['comparison_all_ok']}; "
              f"gates {tab['all_gates_true']}; smoke "
              f"{tab['smoke_bound_round6']}; report anchors "
              f"{tab['report_anchors_ok']}")
    doc = report["docs"]
    if want in ("", "docs"):
        print(f"  docs              {doc['tex_files']} TeX files, "
              f"{doc['labels']} labels, {doc['refs']} refs, "
              f"{len(doc['undefined_refs'])} undefined, {doc['figures']} figures, "
              f"{len(doc['unused_figures'])} unused; defects: "
              f"{'; '.join(doc['defects'])}")
    sh = report["shared"]
    if want in ("", "shared"):
        print(f"  shared            sortie-3 certs match {sh['s3_cert_matches']}/24; "
              f"sortie-2 certs match {sh['s2_cert_matches']}/5; sortie-4 "
              f"certs match nested archive {sh['s4_cert_matches_lattice']}/111 "
              f"and earlier cert folders {sh['s4_cert_matches_outside_lattice']}")
    if want == "":
        print(f"  perturbations     all refused {report['perturbations']['all_refused']}")
        print(f"  (about {report['time_ms'] // 1000} s)")
    return 0 if marks["met_count"] == marks["count"] else 1


def _sortie_four(args) -> int:
    """The fourth-sortie folder audited exactly, marks first."""
    from .reasoning import sortie4_audit as s4
    report = s4.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    man, src = report["manifest"], report["source"]
    print(f"  folder            {report['folder']['files']} files, "
          f"{report['folder']['bytes']} bytes; manifest {man['entries']} "
          f"entries: {man['present']} present, {man['matched']} match, "
          f"{len(man['stale'])} stale, absent {man['absent']}, "
          f"{len(man['extra'])} extra")
    print(f"  source            {src['python_files']} Python files: "
          f"{src['sortie4_count']} sortie-4 modules, "
          f"{src['carried_count']} carried shells; "
          f"{src['float_free_doctrine_files']} files have float or clock "
          f"sites, {src['blocked_count']} need absent libraries; worklog "
          f"mentions sortie 4 {src['worklog_mentions_sortie4']} times")
    core = report["core"]
    print(f"  exact core        intervals {core['intervals_ok']}, simplex "
          f"{core['lp_ok']}, cubic cuts {core['cuts']['cuts']}, modular "
          f"solve {core['mod']['solve_ok']}, reconstruction smoke "
          f"{core['mod']['recon_2_ok']}; ledger modcross reconstruction "
          f"matches all zero {core['mod']['recon_all_zero']}")
    certs = report["certificates"]
    print(f"  certificates      six exact {certs['all_ok']} "
          f"({', '.join(certs['certs'][t]['bound6'] for t in sorted(certs['certs']))}); "
          f"report bounds match {certs['report_bounds_match']}; tighter "
          f"than sortie 3 {certs['tighter_than_sortie3']}, looser "
          f"{certs['looser_than_sortie3']}; d=23 anchors "
          f"{certs['h3_anchor']['ok']}; shared sortie-6 tags "
          f"{sorted(certs['shared_with_sortie6'])} all differ "
          f"{certs['shared_all_differ']}")
    led = report["ledger"]
    s = led["summary"]
    print(f"  ledger            {s['rows']} rows, {s['ok_count']} certified, "
          f"{s['failed_count']} failed, {s['distinct_count']} distinct tags, "
          f"{s['duplicates']} duplicate rows, time total {s['time_total']} s; "
          f"Gate C' true {len(led['gate_cprime_true'])}, false "
          f"{led['gate_cprime_false']}, absent {led['gate_cprime_none']}; "
          f"Gate F recorded {led['gate_f_recorded']}; carried sortie-3 "
          f"ledger {led['sortie3']['rows']} rows, {led['sortie3']['ok_rows']} "
          f"ok, {led['sortie3']['tripwire_violations']} tripwire violations")
    gol = report["golay"]
    print(f"  Golay audit       {gol['codewords']} codewords, enumerator "
          f"{gol['enum_ok']}, {gol['decodable_cosets']} decodable, "
          f"{gol['undecodable_cosets']} undecodable each with "
          f"{gol['six_way']} weight-4 candidates, {gol['weight4_vectors']} "
          f"= C(24,4) {gol['c24_4']}; decode {gol['decode_words']}, "
          f"certificate {gol['certificate_words']}, stored JSON matches "
          f"{gol['stored_all_ok']}")
    pert = report["perturbations"]
    print(f"  perturbations     all five refused {pert['all_refused']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _sortie_three(args) -> int:
    """The third-sortie package audited exactly, marks first."""
    from .reasoning import sortie3_audit as s3
    report = s3.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    man, chk = report["manifest"], report["checksums"]
    src = report["source"]
    certs = report["certificates"]
    s = report["ledger"]["summary"]
    led = report["ledger"]
    tab = report["tables"]
    pert = report["perturbations"]
    print(f"  folder            {report['folder']['files']} files, "
          f"{report['folder']['bytes']} bytes; manifest {man['entries']} "
          f"paths: {man['present']} present, absent {man['absent']}, "
          f"{len(man['extra'])} extra; checksums {chk['entries']} entries: "
          f"{chk['present']} present, {chk['matched']} match, absent "
          f"{chk['absent']}, {len(chk['extra'])} extra")
    print(f"  source            {src['python_files']} Python files: "
          f"{src['sortie3_count']} sortie-3, {src['carried_count']} carried; "
          f"{src['total_sites']} float, clock or math sites in "
          f"{src['float_free_files']} files; {src['blocked_count']} need "
          f"absent libraries; gmpy2/mpmath claim unsupported "
          f"{src['claim_unsupported']}; dyadic certificate claim qualified "
          f"{src['dyadic_claim_qualified']}")
    col = certs["cert_file_collision"]
    print(f"  certificates      {certs['count']} exact {certs['all_ok']}; "
          f"{certs['ledger_bodies_verified']} ledger bodies verify "
          f"{certs['all_ledger_bodies_verified']}; R_d3_m11_b1.0 tag "
          f"collision: rows {col.get('rows')} rounds {col.get('rounds')}, "
          f"best ledger row {col.get('best_row')} {col.get('best_round')}, "
          f"certificate file row {col.get('cert_row')} {col.get('cert_round')}")
    print(f"  ledger            {s['rows']} rows, {s['ok_count']} ok, "
          f"{s['failed_count']} failed, {s['distinct_count']} tags "
          f"({s['distinct_ok_tags']} ok), time total {s['time_total']} s; "
          f"tripwire fields {s['tripwire_fields']} all OK {s['tripwire_ok']}, "
          f"failed rows with tripwire {s['failed_with_tripwire']}; parity "
          f"exhibit claim refused {led['report_parity_claim_refused']}; "
          f"headlines ok {led['report_headlines_ok']} (d3 ledger-only "
          f"{led['d3_headline_from_ledger_only']}), gains "
          f"{led['gain_table_ok']}, plan gap {led['plan_ledger_gap']}")
    print(f"  tables and logs   frontier {tab['frontier']['row_count']} "
          f"rows match {tab['frontier']['matches_evidence']}, not cert file "
          f"{tab['frontier']['not_matching_cert_file']}; comparison "
          f"{tab['comparison']['row_count']} rows stale "
          f"{tab['comparison']['is_stale']}; gate smoke "
          f"{tab['gate_smoke']['round6']} ok {tab['gate_smoke']['ok']}; "
          f"gates all true {tab['orchestrator']['all_true']}; frontier log "
          f"{tab['frontier_log']['lines']} lines stale header "
          f"{tab['frontier_log']['stale_header']}; certification report "
          f"{tab['certification_report']['pass']}/"
          f"{tab['certification_report']['pass'] + tab['certification_report']['fail']}")
    print(f"  perturbations     all five refused {pert['all_refused']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _lattice_studies(args) -> int:
    """The lattice-studies package audited exactly, marks first."""
    from .reasoning import lattice_studies_audit as ls
    report = ls.audit()
    marks = report["marks"]
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0 if marks["met_count"] == marks["count"] else 1
    print("the marks, declared before the figures")
    print(f"  M1-M6  {marks['met_count']}/{marks['count']} met"
          + (f", missed: {', '.join(marks['missed'])}"
             if marks["missed"] else ""))
    print()
    fig = report["folder"]
    dup = report["duplicates"]
    arch = report["archive"]
    glm = report["glm"]
    chk = glm["checks"]
    lean = report["lean"]
    rep = report["reports_tables"]
    src = report["source"]
    pert = report["perturbations"]
    print(f"  folder            {fig['files']} files, {fig['bytes']} bytes; "
          f"kinds {fig['kinds']}; top areas {fig['top_areas']}")
    print(f"  duplicates        {dup['distinct_hashes']} distinct hashes, "
          f"{dup['duplicate_groups']} groups, "
          f"{dup['duplicate_extra_files']} extra; group sizes "
          f"{dup['group_size_counts']}")
    print(f"  archive           nested packing "
          f"{arch['packing_total_nested']} files all match "
          f"{arch['packing_all_match']} (each omits .DS_Store); "
          f"design-track {arch['design_track']['nested_files']} nested vs "
          f"{arch['design_track']['top_files']} top; paper "
          f"{arch['paper']['consolidated_nested']} consolidated + "
          f"{arch['paper']['supplementary_files']} supplementary; "
          f"source_material {arch['source_material']['files']} files "
          f"{arch['source_material']['bytes']} bytes")
    print(f"  glm_package       {chk['codewords']} codewords, weight "
          f"enumerator {chk['weight_enumerator']}, leader census "
          f"{chk['leader_census']}, checksums "
          f"{chk['leader_checksum']}/{chk['code_checksum']} ok "
          f"{chk['checksums_ok']}; triggered {chk['triggered_count']}, "
          f"sextets {chk['sextets_ok']}, partial mirror "
          f"{chk['partial_mirror_ok']}, octad tags "
          f"{chk['octad_tags_nonzero']}, triggered tags distinct "
          f"{chk['triggered_tags_distinct']}; batch bits "
          f"{chk['batch_bits']}; soft 7-flip {chk['soft_7flip_dist']} "
          f"hard {chk['soft_7flip_hard_weight']} certified "
          f"{chk['soft_7flip_certified']}, sharp {chk['soft_sharp_dist']} "
          f"ok {chk['soft_sharp_ok']}, identity "
          f"{chk['soft_tetrad_identity_ok']}; stdlib only "
          f"{glm['source_scan']['stdlib_only']}; tests {glm['test_count']} "
          f"read not run {glm['tests_read_not_run']}")
    print(f"  lean static       {lean['lean_files']} files ({lean['glm_files']} "
          f"GLM plus Main), {lean['total_lines']} lines, theorems/lemmas "
          f"{lean['theorem_lemma_count']}, defs "
          f"{lean['declaration_counts']['def']}, native_decide "
          f"{lean['native_decide_count']}; sorry {lean['sorry_count']}, "
          f"admit {lean['admit_count']}, axiom "
          f"{lean['axiom_decl_count']}; layout ok {lean['layout_ok']}; "
          f"index {lean['theorem_index_names']} names "
          f"({lean['theorem_index_theorems']} theorem/lemma, "
          f"{len(lean['theorem_index_non_theorems'])} defs), missing "
          f"{lean['theorem_index_missing']}; build not run "
          f"{not lean['lean_build_run']}")
    csv_ = rep["csv"]
    js = rep["json"]
    lg = rep["logs"]
    print(f"  reports/tables    reports current note "
          f"{rep['reports']['current_note']}; M24 factor "
          f"{rep['reports']['m24_factor_ok']}, lines "
          f"{rep['reports']['m24_lines_ok']}, corrected report "
          f"{rep['reports']['m24_report_ok']}; CSV claims "
          f"{csv_['claims']}, cosets {csv_['coset_catalog']}, sextets "
          f"{csv_['mirror_sextets']}, histogram {csv_['histogram']}; "
          f"JSON anchors {js['anchors']}, headtohead {js['headtohead']}, "
          f"mirror {js['mirror']}, ambiguous {js['ambiguous_cosets']} "
          f"{js['ambiguous_fraction']}, words "
          f"{js['words_in_mirror_region']}, tetrads "
          f"{js['tetrads_total']}, orbits {js['num_orbits']}, void checks "
          f"{js['void_checks']}, group {js['void_group_order']}; HPSKL "
          f"sum {lg['hpskl']['sum_inner']} ok {lg['hpskl']['ok']}; gated "
          f"cert-wrong {lg['gated_free']['cert_wrong']} rows "
          f"{lg['gated_free']['nonzero_cert_wrong_rows']}; relaxations LP "
          f"{lg['relaxations']['lp_feasible']}/{lg['relaxations']['lp_rows']} "
          f"feasible, SDP {lg['relaxations']['sdp_optimal']} optimal, "
          f"{lg['relaxations']['sdp_inaccurate']} inaccurate, "
          f"{lg['relaxations']['sdp_infeasible']} infeasible")
    ex = src["experiments"]
    print(f"  source scan       {src['python_files']} Python files, "
          f"{src['total_sites']} float/clock/math/random sites "
          f"{src['totals']}; clean {src['clean_files']}, dirty "
          f"{src['dirty_files']}; third-party files "
          f"{src['third_party_file_counts']}; gmpy2 "
          f"{src['gmpy2_files']}, flint {src['flint_files']}; experiments "
          f"{ex['files']} files {ex['kinds']}, binaries "
          f"{len(ex['binaries'])}, README exploratory "
          f"{ex['readme_exploratory_ok']}")
    print(f"  perturbations     all five refused {pert['all_refused']}")
    return 0 if marks["met_count"] == marks["count"] else 1


def _ghost_census(args) -> int:
    """The NOISE=0 census on the MOG, with its marks printed first.

    The census costs about 6 s: it counts all 262,144 NOISE=0 vectors twice, one
    labelling each.  The marks are the study's (``CATENARY_HODGE_PACKAGE_STUDY``
    §3 and §9), read live; I3b and I4b miss, and the census's figures say why.
    """
    from .substrate import ghost_census as ghost
    state = ghost.report()
    got = ghost.marks(state)
    counts = ghost.marks_report(state)
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "i3": state["i3"], "i4": state["i4"],
                          "tree": state["tree"], "identity": state["identity"]},
                         indent=1, sort_keys=True, default=str))
        return 0
    print("the marks, declared before the census")
    for name, statement, held in got:
        print(f"  {name:4}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    print("the census")
    tree, identity = state["tree"], state["identity"]
    print(f"  NOISE=0 vectors       {tree['noise_zero']} (8^6 = {tree['eight_to_the_sixth']})")
    print(f"  tree MOG alignment    {tree['codewords']} codewords, {tree['ghosts']} ghosts")
    print(f"  identity labelling    {identity['codewords']} codewords, {identity['ghosts']} ghosts")
    print(f"  most any frame aligns {state['i3']['most_possible']}")
    control = tree["random_control"]
    octads = tree["octads"]
    print(f"  ghost mean distance   {tree['ghost_distance']['mean']} "
          f"(random control {control['mean']})")
    print(f"  octad occupancy       chi2 {octads['chi2']} on {octads['dof']} dof, "
          f"p upper bound {octads['p_upper']}, uniform at 1 pc: "
          f"{not octads['non_uniform_at_1pc']}")
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  the UBP lexicon
# ---------------------------------------------------------------------------

def _ubp_lexicon(args) -> int:
    """The two UBP knowledge bases folded as one exact table, marks first.

    The fold reads 1,838 entries in about 0.2 s.  U3 misses: the study's first
    figure, the count of entries whose grade is a share of 24, returns 0 against
    0 and so tells nothing; the rank agreement replaces it and U4 holds.
    """
    from .reasoning import ubp_lexicon as ubp
    table = ubp.fold()
    got = ubp.marks(table)
    counts = ubp.marks_report(table)
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement, "held": held}
                                     for name, statement, held in got},
                          "census": ubp.census(table), "figure": ubp.measure(table),
                          "rank": ubp.rank_agreement(table)},
                         indent=1, sort_keys=True, default=str))
        return 0
    print("the marks, declared before the table")
    for name, statement, held in got:
        print(f"  {name:4}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    print(ubp.report(table))
    rank = ubp.rank_agreement(table)
    print("the rank agreement")
    print(f"  tau                   {rank['tau']} on {rank['pairs']} pairs")
    print(f"  far-apart control     {rank['far-apart tau']}")
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


def _lean_parts(args) -> int:
    """The supplied ``leechlean`` part lexer and part address book."""
    from .reasoning import leech_lean as parts
    if args.part:
        got = parts.load().parts.get(args.part)
        if got is None:
            print(f"lean parts: refused -- no part {args.part!r} is in the "
                  "supplied codebook")
            return 1
        print(f"lean part {got.key}: address {list(got.address)}, energy "
              f"{got.energy}, count {got.count}, granularity "
              f"{got.granularity}, displaced {got.displaced}")
        return 0
    report = parts.parts_report()
    got = parts.marks(report)
    counts = report["marks"]
    if args.json:
        print(json.dumps({"marks": counts,
                          "detail": {name: {"statement": statement,
                                             "held": held}
                                     for name, statement, held in got},
                          "report": report}, indent=1, sort_keys=True,
                         default=str))
        return 0
    print("the marks, declared before the figures")
    for name, statement, held in got:
        print(f"  {name:4}  {'met' if held else 'MISSED':<7} {statement}")
    print()
    c, b, a = report["corpus"], report["codebook"], report["agreement"]
    print(f"  Lean files            {c['files']} ({c['exact_round_trips']} "
          f"byte-exact round trips, {c['tokens']} tokens)")
    print(f"  corpus parts          {c['distinct_parts']} distinct, "
          f"{c['held_parts']} held by the codebook, "
          f"{len(c['missing_parts'])} not held")
    print(f"  codebook              {b['parts']} parts, "
          f"{b['distinct_addresses']} distinct Leech addresses, "
          f"{b['displaced']} displaced")
    print(f"  rank agreement        real {a['real']['all']['fraction']} "
          f"(undisplaced {a['real']['undisplaced']['fraction']}); permuted "
          f"{a['permuted']['all']['fraction']} (undisplaced "
          f"{a['permuted']['undisplaced']['fraction']})")
    print(f"  marks met            {counts['met']}/{counts['marks']}, "
          f"missed: {', '.join(counts['missed'])}")
    return 0


# ---------------------------------------------------------------------------
#  cognition
# ---------------------------------------------------------------------------

def _python_speech(args) -> int:
    """The Python-speech study: P1-P6 against the marks declared before the
    measuring module existed, and the post-hoc differential battery."""
    from .reasoning import python_speech as sp
    report = sp.python_speech_report(run_scripts=not args.no_scripts)
    battery = sp.differential_battery()
    if args.json:
        slim = {k: {kk: vv for kk, vv in v.items() if kk != "programs"}
                for k, v in report["marks"].items()}
        print(json.dumps({"marks": slim, "battery": battery}, indent=1,
                         sort_keys=True, default=str))
        return 0
    for key, mark in report["marks"].items():
        state = "met" if mark["passed"] else "not met"
        detail = {k: v for k, v in mark.items()
                  if k not in ("passed", "programs", "faculty")}
        print(f"{key}  pass mark {state:<8} faculty {mark['faculty']:<8} "
              f"{detail}")
    print(f"battery: {battery['total']} expressions, {battery['answered']} "
          f"answered, {battery['wrong']} wrong")
    return 0 if not report["not_met"] else 1


def _connected(args) -> int:
    """The connected machine: C1-C4 and U1-U3 against the marks declared in
    ``studies/CONNECTED_MACHINE_STUDY.md`` before the router existed."""
    from .engineering import union as un
    from .evaluation.connected_cases import UNION_LABELS
    from .runtime import router
    report = router.connected_report(run_engineering=True)
    import time
    report["tools_census"] = router.tools_census(clock=time.monotonic_ns)
    if not args.quick:
        report["union"] = un.union_census(UNION_LABELS)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for name, counts in report["reads"].items():
        print(f"reads  {name:<12} " + "  ".join(
            f"{k} {v}" for k, v in counts.items()))
    py = report["python"]
    print(f"C2 python   values {py['values_ok']}/{py['values']}  refusals "
          f"{py['refusals_ok']}/{py['refusals']}")
    print(f"C2 engineering {report['engineering']}")
    tc = report["tools_census"]
    print(f"C4 tools    {tc['passed']}/{tc['total']} answered with the "
          f"declared fragment inside 60 s")
    if "union" in report:
        u = report["union"]
        print(f"U1 naive    {u['naive_new']} new derivations, "
              f"{u['naive_right']} right, {u['naive_wrong']} wrong")
        print(f"U2 licensed {u['licensed_answered']} answered, "
              f"{u['licensed_wrong']} wrong, {u['licensed_refused']} refused")
        print(f"U3 in-wheel {u['in_wheel_agree']}/{u['in_wheel']} agree")
    return 0


def _reverse_tct(args) -> int:
    """Reverse Three Column Thinking: V1-V8 against the marks declared in
    ``studies/REVERSE_TCT_STUDY.md`` before the module existed."""
    from .reasoning import reverse_tct_script as rs
    from .runtime import python_tct as pt
    if args.three:
        return _reverse_tct_three(args)
    if args.two:
        return _reverse_tct_two(args)
    report = rs.reverse_report()
    if not args.quick:
        report["scripts"] = pt.reverse_scripts()
        report["control"] = {k: v for k, v in pt.reverse_control().items()
                             if k != "rows"}
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    b = report["battery"]
    print(f"V1  battery {b['terms']} terms, round trips {b['round_trips']}")
    print(f"V2  collisions {b['collisions']} (infix control "
          f"{b['infix_collisions']})")
    s = report["say"]
    print(f"V1  say {s['sentences']}/{s['of']} word for word, refusals "
          f"{s['refusals']}/{s['refusals_of']}, unreadable "
          f"{s['unreadable']}/{s['unreadable_of']}")
    for key in ("entails", "solve", "bounds", "equivalent", "negate"):
        r = report[key]
        print(f"    {key:<10} right {r['right']}/{r['of']}  wrong {r['wrong']}")
    para = report["paraphrase"]
    print(f"V6  paraphrases certified {para['all_certified']}, at least two "
          f"each {para['all_at_least_two']}")
    d = report["dialect"]
    print(f"V8  dialect programs inside the fragment {d['inside']}/{d['of']},"
          f" agreeing {d['agree']}")
    if "scripts" in report:
        sc = report["scripts"]
        print(f"V3  scripts VERIFIED {sc['verified']}/{sc['scripts']}, "
              f"mutants caught {sc['caught']}/{sc['mutants']}")
        c = report["control"]
        print(f"V4  default path without the surface: correct "
              f"{c['control_correct']}/{c['questions']}; reverse surface "
              f"{c['reverse_correct']}/{c['questions']}")
    return 0


def _reverse_tct_two(args) -> int:
    """Reverse TCT round two (Phase 68): W1-W8 against the marks declared in
    ``studies/REVERSE_TCT_STUDY.md`` §7 before any round-two code."""
    from .reasoning import reverse_tct_script as rs
    from .runtime import python_tct as pt
    from .runtime import reverse_relay as rr
    report = rs.reverse_two_report(batteries=not args.quick)
    report["relay"] = rr.relay_report()
    if not args.quick:
        report["scripts_two"] = pt.reverse_two_scripts()
        report["scripts_phase67"] = pt.reverse_scripts()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("wide_battery", "mask_battery"):
        if key in report:
            b = report[key]
            print(f"W1  {key:<13} {b['terms']} terms, round trips "
                  f"{b['round_trips']}, collisions {b['collisions']}")
    s, r, u = report["say"], report["say_refusals"], report["unreadable"]
    print(f"W1  say {s['right']}/{s['of']} word for word, refusals "
          f"{r['right']}/{r['of']}, unreadable {u['right']}/{u['of']}")
    d = report["dialect"]
    print(f"W2  dialect programs inside {d['inside']}/{d['of']}, agreeing "
          f"{d['agree']} (declared list {d['listed_inside']}/{d['listed']})")
    n = report["negate"]
    print(f"W3  negate right {n['right']}/{n['of']}")
    if "negation_battery" in report:
        nb = report["negation_battery"]
        print(f"W3  CNF battery {nb['statements']}: answered "
              f"{nb['answered']}, double negation certified "
              f"{nb['double_negation_certified']}, grid-exact "
              f"{nb['grid_exact']}")
    for key in ("entails", "bounds", "equivalent"):
        x = report[key]
        print(f"W4  {key:<10} right {x['right']}/{x['of']}  wrong "
              f"{x['wrong']}")
    rl = report["relay"]
    print(f"W6  relay right {rl['right']}/{rl['cases']}; handoffs "
          f"{rl['handoffs_ok']}/{rl['handoffs']} agree or consistent, "
          f"disagree {rl['disagrees']}, questions read back "
          f"{rl['questions_read_back']}")
    ca, cb = rl["control_verbatim"], rl["control_chain"]
    print(f"W6  control A (sentences verbatim) answered "
          f"{ca['answered']}/{ca['sentences']}; control B (planner chained "
          f"to itself) recovered {cb['recovered']}/{cb['values']}")
    p = report["phase67"]
    print(f"W8  Phase 67 cases right {p['right']}/{p['of']} "
          f"({p['superseded']} superseded)")
    for key in ("scripts_two", "scripts_phase67"):
        if key in report:
            sc = report[key]
            print(f"W5  {key:<15} VERIFIED {sc['verified']}/{sc['scripts']}"
                  f", mutants caught {sc['caught']}/{sc['mutants']}")
    return 0


def _reverse_tct_three(args) -> int:
    """Reverse TCT round three (Phase 69), the integer sort: X1-X5 against
    the marks declared in ``studies/REVERSE_TCT_STUDY.md`` §10 before any
    round-three code."""
    from .reasoning import reverse_tct_int as ri
    from .runtime import python_tct as pt
    report = ri.int_report(with_battery=not args.quick)
    if not args.quick:
        report["scripts"] = pt.reverse_int_scripts()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key, mark in (("entails", "X1"), ("bounds", "X2")):
        x = report[key]
        print(f"{mark}  {key:<8} right {x['right']}/{x['of']}  wrong "
              f"{len(x['wrong'])}")
    if "scripts" in report:
        sc = report["scripts"]
        print(f"X3  scripts VERIFIED {sc['verified']}/{sc['scripts']}, "
              f"mutants caught {sc['caught']}/{sc['mutants']}")
    if "battery" in report:
        for key in ("entails", "bounds"):
            b = report["battery"][key]
            print(f"X4  battery {key:<8} {b['questions']} questions, "
                  f"answered {b['answered']}, undecided {b['undecided']}, "
                  f"disagreements {len(b['disagree'])}")
    for key in ("entails", "bounds"):
        c = report["control"][key]
        print(f"X5  control over Q, {key:<8} refused NOT_POLYNOMIAL "
              f"{c['not_polynomial']}/{c['of']}, other answer "
              f"{len(c['different'])}, same {c['same']}")
    return 0


def _integer_decision(args) -> int:
    """The complete integer decision (Phase 79): the Omega test behind round
    three's ``INTEGER_UNDECIDED``, against the marks declared in
    ``studies/INTEGER_DECISION_STUDY.md`` before any code of the round."""
    from .reasoning import integer_decision as idc
    from .reasoning import reverse_tct_int as ri
    from .runtime import python_tct as pt
    from .runtime.tct_engine import package_root
    report = idc.decision_report(with_battery=not args.quick)
    root = str(package_root())
    verified = caught = scripts = mutants = 0
    for cid, a, _ in idc.decision_answers():
        scripts += 1
        verified += bool(pt.run_column3(ri.render_script(a, root))
                         ["verified"])
        bad = ri.mutated_script(a, root)
        if bad is not None:
            mutants += 1
            caught += not pt.run_column3(bad)["verified"]
    report["Z4"] = {"scripts": scripts, "verified": verified,
                    "mutants": mutants, "caught": caught}
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    z1 = report["Z1"]
    print(f"Z1  round three: entails {z1['entails_right']}/"
          f"{z1['entails_of']}, bounds {z1['bounds_right']}/{z1['bounds_of']}"
          f", Omega trees in its certificates {z1['omega_certificates']}")
    z2 = report["Z2"]
    print(f"Z2  declared corpus: right {z2['right']}/{z2['of']}, wrong "
          f"{len(z2['wrong'])}, refused {len(z2['refused'])} "
          f"(round three refused {z2['undecided_before']} INTEGER_UNDECIDED)")
    if "Z3" in report:
        for key in ("entails", "bounds"):
            now, then = report["Z3"]["now"][key], \
                report["Z3"]["round_three"][key]
            print(f"Z3  battery {key:<8} agree {now['agree']}/"
                  f"{now['questions']}, undecided {now['undecided']} (round "
                  f"three: {then['undecided']}), decided by an Omega tree "
                  f"{now['omega']}")
    z4 = report["Z4"]
    print(f"Z4  scripts VERIFIED {z4['verified']}/{z4['scripts']}, mutants "
          f"caught {z4['caught']}/{z4['mutants']}")
    z5 = report["Z5"]
    print(f"Z5  limit {z5['node_limit']} steps (declared "
          f"{z5['declared_limit']}); undecided now "
          f"{z5.get('undecided_now', 'not measured (--quick)')}")
    return 0


def _native_parity(args) -> int:
    """Native parity (Phase 70): the ledger of native/standard pairs and the
    refinements, against the marks declared in
    ``studies/NATIVE_PARITY_STUDY.md`` before the module existed."""
    from .reasoning import native_parity as npar
    if args.write:
        target = npar.write_measurements()
        print(f"wrote {target}")
        print(f"native parity: {npar.state()['verdict']}")
        return 0
    report = npar.current() if not args.live else None
    if report is None:
        report = npar.native_parity_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for row in report["ledger"]["rows"]:
        print(f"ledger  {row['class']:<24} {row['target']:<9} {row['task']}")
    for label in ("declarations", "goals"):
        for scheme, row in report[label]["schemes"].items():
            hits = row["hits"]
            print(f"T1 {label:<12} {scheme:<9} hits "
                  + " ".join(f"{hits[k]:>3}" for k in sorted(hits, key=int))
                  + f"  MRR@10 {_per_mille(Fraction(row['mrr_at_10']))}")
    docs = report["documents"]
    if docs.get("answered"):
        for scheme, row in docs["schemes"].items():
            print(f"T2 documents   {scheme:<15} hits {row['hits']:>3} of "
                  f"{docs['queries']}  precision@5 "
                  f"{_per_mille(Fraction(row['precision_at_5']))}")
    for scheme, row in report["controller"]["scorers"].items():
        print(f"T3 controller  {scheme:<9} solved {row['solved']} minimal "
              f"{row['minimal']} verified {row['verified']} proposals "
              f"{row['proposals']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<11} {'met' if met else 'NOT met'}")
    return 0


def _law_register(args) -> int:
    """The UBP law register re-read (Phase 74), against the marks declared in
    ``studies/LAW_REGISTER_STUDY.md`` before the module existed."""
    from .reasoning import law_register as lr
    if args.law:
        print(json.dumps(lr.admit(args.law), indent=1, sort_keys=True, default=str))
        return 0
    report = lr.law_register_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print("exact rows:   " + ", ".join(f"{n} {k}" for k, n in report["exact"]["census"].items()))
    print("numeric rows: " + ", ".join(f"{n} {k}" for k, n in report["numeric"]["census"].items()))
    for t in report["numeric"]["templates"]:
        print(f"  {t['key']:<12} {t['quantity']:<24} error {t['error_pct']:>7}%  "
              f"members {t['members']:>6}  p {t['p_decimal']}  "
              f"{'admitted' if t['admitted'] else 'refused'}")
    for r in report["refusal_price"]:
        print(f"p={r['p']:<6} right {r['right']} refused {r['refused']} wrong {r['wrong']}"
              f"  withheld {r['wrong_withheld']} per given up {r['right_given_up']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _law_absorption(args) -> int:
    """The UBP laws absorbed (Phase 75): one fate per law, the substrate
    facts the absorbed laws became, against the marks declared in
    ``studies/LAW_ABSORPTION_STUDY.md`` before the module existed."""
    from .reasoning import law_absorption as la
    if args.law:
        print(json.dumps(la.tool_summary(args.law), indent=1, sort_keys=True,
                         default=str))
        return 0
    report = la.law_absorption_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print("fates: " + ", ".join(f"{n} {k}" for k, n in report["census"].items()))
    for law, (fate, said, keys) in report["table"].items():
        if fate != "retired":
            print(f"  {law:<28} {fate:<12} {', '.join(keys)}")
    print(f"declared questions: {report['declared_ok']} of "
          f"{report['declared_total']} as declared, "
          f"{report['declared_wrong']} wrong")
    for t in report["retests"]:
        print(f"  retest {t['law']:<16} {t['quantity']:<26} error "
              f"{t['error_pct']:>7}%  members {t['members']:>6}  p "
              f"{t['p_decimal']}  {'admitted' if t['admitted'] else 'refused'}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _decoder_confidence(args) -> int:
    """Decoder confidence (Phase 77): the absorbed confidence law attached to
    the decoder's own readings, against the marks declared in
    ``studies/DECODER_CONFIDENCE_STUDY.md`` before the module existed."""
    from fractions import Fraction
    from .reasoning import decoder_confidence_marks as dcm
    from .reasoning.coherence import decimal_str

    def d7(value) -> str:
        return decimal_str(Fraction(value), 7)

    report = dcm.decoder_confidence_report(full=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    c1 = report["C1"]
    print(f"decoder: {c1['reads_checked']} reads checked, "
          f"{c1['disagreements']} disagreements; coset weight 4 refused TIE "
          f"on {c1['tie_refused']} of {c1['tie_reads']}")
    for d, row in c1["confidence_by_weight"].items():
        print(f"  coset weight {d}: " + ", ".join(
            f"{rate}: {d7(v)}" for rate, v in row.items()))
    print("context stage (resolved forks, least confidence, proved floor, "
          "below 99%):")
    for r in report["C2"]["rows"]:
        print(f"  k={r['k']:<3} rate {str(r['rate']):<6} {r['resolved']:>7}  "
              f"{d7(r['least'])}  {d7(r['bound'])}  "
              f"{r['below_99']}")
    print("second reading (answered, wrong, least confidence):")
    for r in report["C3"]["rows"]:
        print(f"  rate {str(r['rate']):<6} {r['answered']} {r['wrong']} "
              f"{d7(r['least'])}")
    print(f"runtime programs as declared: {report['C4']['as_declared']} of "
          f"{report['C4']['programs']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _confidence_floor(args) -> int:
    """The confidence floor (Phase 80): a grid of thresholds hunted over the
    exact channel census, against the marks declared in
    ``studies/CONFIDENCE_FLOOR_STUDY.md`` before the module existed."""
    from fractions import Fraction
    from .reasoning import confidence_floor_marks as cfm
    from .reasoning.coherence import decimal_str

    def d(value, places: int = 6) -> str:
        return decimal_str(Fraction(value), places)

    report = cfm.confidence_floor_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print("unfloored readings (P(right), P(wrong), P(wrong | answered), "
          "least confidence):")
    for r in report["unfloored"]:
        print(f"  {r['reading']:<8} rate {str(r['rate']):<7} "
              f"{d(r['p_right'], 9)}  {d(r['p_wrong'], 9)}  "
              f"{d(r['residual'], 9)}  {d(r['least_confidence'], 7)}")
    print("the hunt (rate, floor, works, least retention and where, "
          "greatest residual):")
    for r in report["F3"]["table"]:
        print(f"  {str(r['rate']):<7} {str(r['floor']):<11} "
              f"{'works' if r['works'] else 'no':<6} "
              f"{d(r['least_retention'], 4)} {r['least_retention_reading']:<8}"
              f" {d(r['greatest_residual'], 9)}")
    print("working threshold per rate: " + ", ".join(
        f"{p}: {w}" for p, w in report["F3"]["working"].items()))
    print("recommended reading per rate: " + ", ".join(
        f"{p}: {w}" for p, w in report["F3"]["recommended"].items()))
    print("not declared -- each reading on its own:")
    for reading, row in report["per_reading_working"].items():
        print(f"  {reading:<8} " + ", ".join(
            f"{p}: {w}" for p, w in row.items()))
    f4 = report["F4"]
    print(f"declared rate: overdeclared broken in {f4['overdeclared_broken']} "
          f"of {f4['cells']} cells, underdeclared in "
          f"{f4['underdeclared_broken']}")
    print(f"runtime programs as declared: {report['F5']['as_declared']} of "
          f"{report['F5']['programs']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _agree_channel(args) -> int:
    """The second reading's channel (Phase 81): an exact census over every
    pair of reads, and ``agree`` in the confidence-floor hunt, against the
    marks declared in ``studies/AGREE_CHANNEL_STUDY.md`` before the module
    existed."""
    from fractions import Fraction
    from .reasoning import agree_channel_marks as acm
    from .reasoning.coherence import decimal_str

    def d(value, places: int = 6) -> str:
        return decimal_str(Fraction(value), places)

    report = acm.agree_channel_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    g1, g2, g4 = report["G1"], report["G2"], report["G4"]
    print(f"census: {g1['pairs']} resolved pairs (expected "
          f"{g1['pairs_expected']}), {g1['groups']} groups; second routes "
          f"{'agree' if g1['routes_agree'] else 'DISAGREE'}; runtime stride "
          f"{g1['checked']} checked, {g1['disagreements']} disagreements")
    print(f"class collapse: {g2['keys']} keys, {g2['keys_split']} split; the "
          f"coarser key splits {g2['coarse_split']} of {g2['coarse_keys']}")
    print("unfloored (reading, rate, P(right), P(wrong), P(refused), "
          "P(wrong | answered)):")
    for r in report["G5"]["rows"]:
        print(f"  agree    {str(r['rate']):<7} {d(r['agree_right'], 9)}  "
              f"{d(r['agree_wrong'], 12)}  {d(r['agree_refused'], 9)}  "
              f"{d(r['agree'], 12)}")
        print(f"  decoder  {str(r['rate']):<7} {d(r['decoder_right'], 9)}  "
              f"{d(r['decoder_wrong'], 12)}  {'':<11}  {d(r['decoder'], 12)}")
    print("agree's floors (rate, floor, works, retention, residual, wrong "
          "removed):")
    for r in g4["agree_table"]:
        print(f"  {str(r['rate']):<7} {str(r['floor']):<11} "
              f"{'works' if r['works'] else 'no':<6} {d(r['retention'], 4)} "
              f"{d(r['residual'], 12)} {d(r['wrong_removed'], 4)}")
    print("working threshold, seven readings: " + ", ".join(
        f"{p}: {w}" for p, w in g4["working_seven"].items()))
    print("working threshold, agree alone: " + ", ".join(
        f"{p}: {w}" for p, w in g4["working_agree"].items()))
    g6 = report["G6"]
    print(f"declared rate: overdeclared broken in {g6['overdeclared_broken']}"
          f" of {g6['cells']} cells, underdeclared in "
          f"{g6['underdeclared_broken']}")
    print(f"runtime programs as computed: {report['G7']['as_computed']} of "
          f"{report['G7']['programs']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _rate_posterior(args) -> int:
    """The rate from the machine's own reads (Phase 82): an exact posterior
    over a declared grid of rates, the soft reading's marginal confidence,
    and its operating characteristics over every count vector, against the
    marks declared in ``studies/RATE_POSTERIOR_STUDY.md`` before the module
    existed."""
    from fractions import Fraction
    from .reasoning import rate_posterior_marks as rpm
    from .reasoning.coherence import decimal_str

    def d(value, places: int = 6) -> str:
        return decimal_str(Fraction(value), places)

    if getattr(args, "repairs", False):
        table = rpm.repair_table()
        print(f"the repairs of Phase 82's section 3 (Phase 86): "
              f"{table['cells_each']} fixed-rate cells each")
        for row in table["rows"]:
            ret = ", ".join(f"{k} {d(v, 4)}"
                            for k, v in row["retention"].items())
            print(f"  {row['repair']:<22} broken {row['broken']:>2} "
                  f"(on grid {row['on_grid']}, at 1/5 {row['at_one_fifth']}); "
                  f"identity {'holds' if row['identity_holds'] else 'FAILS'}; "
                  f"retention n=20: {ret}")
        return 0
    report = rpm.rate_posterior_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    j2, j3 = report["J2"], report["J3"]
    print(f"promise under the prior: {j2['broken']} broken of {j2['cells']} "
          f"cells")
    print(f"fixed-rate table: {j3['cells']} cells, {j3['broken']} broken "
          f"({j3['grid_broken']} on the grid)")
    for r in j3["broken_rows"]:
        if r["on_grid"]:
            print(f"  on grid: rate {r['rate']}, n {r['n']}, floor "
                  f"{r['floor']}: residual {d(r['residual'], 8)}")
    print("identifiability (smallest n, P(argmax = truth) >= 9/10): " +
          ", ".join(f"{p}: {n if n is not None else '>20'}"
                    for p, n in report["J5"]["smallest_n"].items()))
    j7 = report["J7"]
    print(f"refusals are evidence: prior mean {d(j7['prior_mean'], 4)}, "
          f"after a TIE {d(j7['after_tie'], 4)}, after a contradicted pair "
          f"{d(j7['after_contradicted_pair'], 4)}")
    print(f"runtime programs as computed: {report['J8']['as_computed']} of "
          f"{report['J8']['programs']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _contract_matrix(args) -> int:
    """Candidate P's two contract changes tested four ways (Phase 89): the
    control, the upper-credible rate rule alone, the session-marginal
    confidence alone, and both -- exact retention, soft-floor breaks and
    residual bounds in two frames (``studies/CONTRACT_MATRIX_STUDY.md``)."""
    from fractions import Fraction
    from .reasoning import contract_matrix as cm
    from .reasoning.coherence import decimal_str

    def d(value, places: int = 4) -> str:
        return decimal_str(Fraction(value), places)

    m = cm.matrix()
    if args.json:
        print(json.dumps(m, indent=1, sort_keys=True, default=str))
        return 0
    print(f"the 4-way matrix: {m['cells_each']} fixed-rate cells per variant "
          f"and frame; sessions {', '.join(str(s) for s in m['sessions'])}")
    for r in m["rows"]:
        one = r["frame_one"]
        ret = ", ".join(f"{k} {d(v)}" for k, v in r["retention"].items())
        lo, hi = r["calibration_excess"]
        print(f"{r['variant']}  {r['label']}")
        print(f"   frame I  (a call with its own corpus): broken "
              f"{one['broken']} (on grid {one['on_grid']}, at 1/5 "
              f"{one['at_one_fifth']}); worst residual/(1-t) "
              f"{d(one['worst_factor'], 2)}")
        print(f"   frame II (a session of plain calls):  broken "
              f"{r['broken']} (on grid {r['on_grid']}, at 1/5 "
              f"{r['at_one_fifth']}); worst residual/(1-t) "
              f"{d(r['worst_factor'], 2)}, on grid "
              f"{d(r['worst_grid_factor'], 4)}")
        print(f"   retention S=20: {ret}; mean on grid "
              f"{d(r['mean_grid_retention'])}")
        print(f"   prior promise broken {r['prior_broken']} of "
              f"{r['prior_cells']} (worst {d(r['worst_prior_factor'])}); "
              f"printed-confidence excess at most {d(hi, 8)}")
    print(f"qualified: {', '.join(m['qualified']) or 'none'}; production: "
          f"{m['production']}")
    return 0


def _question_set_b(args) -> int:
    """The two outside question sets of Phase 89 through the router: Set B
    scored by protocol and by audit, Outside O1 classed into the Capability
    Failure Matrix, and the four candidate-P variants re-run on every framed
    question (``studies/QUESTION_SET_B_STUDY.md``)."""
    from .evaluation import question_set_b as qb
    rep = qb.report(variants=not args.no_variants)
    if args.json:
        print(json.dumps(rep, indent=1, sort_keys=True, default=str))
        return 0
    b = rep["set_b"]
    print(f"Set B (14): protocol {b['protocol']:+d} ({b['plus']} right, "
          f"{b['minus']} confidently wrong); audited {b['audited']:+d} "
          f"({b['audited_plus']} right, {b['audited_minus']} wrong)")
    for r in b["rows"]:
        print(f"  {r['id']} {r['surface']:<9} {r['frame'] or '-':<20} "
              f"{'ANSWER' if r['answered'] else 'REFUSED ' + str(r['code'])}"
              f"  protocol {r['protocol']:+d} audited {r['audited_score']:+d}")
    o = rep["outside"]
    print(f"Outside O1 (112): score {o['score']:+d}; framed and correct "
          f"{o['framed_correct']}; confidently wrong {o['wrong']}")
    print(f"  boundary classes: {o['classes']}")
    for sec, c in o["by_section"].items():
        print(f"  {sec[:44]:<44} {c}")
    if "variants" in rep:
        v = rep["variants"]
        print(f"candidate P on the {v['items']} framed questions:")
        for name, row in v["variants"].items():
            print(f"  {name}: answered {row['answered']}, refused "
                  f"{row['refused']} {row['codes']}")
        print(f"  verdicts differing from A: {v['differ_from_A']}")
    return 0


def _law_triage(args) -> int:
    """The 106 unresolved laws triaged (Phase 83): one fate per law under the
    service rule of ``studies/LAW_TRIAGE_STUDY.md``, the declared checks
    computed from the substrate."""
    from .reasoning import law_triage as lt
    if args.law:
        print(json.dumps(lt.fate_of(args.law), indent=1))
        return 0
    import pathlib
    import zipfile
    raw = None
    # Last altered 31 October 2026 (repository check): the archive is a
    # supplied item, found through constants.source_material_item.
    from .constants import source_material_item
    archive = source_material_item("GLM-main.zip")
    if archive.exists():
        raw = zipfile.ZipFile(archive).read(lt.KB_MEMBER)
    report = lt.law_triage_report(raw)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(f"laws: {report['laws']}; fates: " + ", ".join(
        f"{k} {v}" for k, v in report["counts"].items()))
    print("retired by reason: " + ", ".join(
        f"{k} {v}" for k, v in report["reasons"].items()))
    for law, c in report["checks"].items():
        print(f"  {law:<34} {c['outcome']:<15} "
              f"{'as declared' if c['as_declared'] else 'NOT as declared'}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _held_precision(args) -> int:
    """Held precision (Phase 76): a register value's stated precision carried
    through a stepwise derivation, against the marks declared in
    ``studies/HELD_PRECISION_STUDY.md`` before the module existed."""
    from .reasoning import held_precision as hp
    report = hp.held_precision_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(f"goal and narrative chains: {report['chains']}, reading a register "
          f"value: {report['with_register']}, exact because a held value "
          f"cancels: {report['exact']}, step-by-step interval wider: "
          f"{report['naive_wider']}")
    for r in report["rows"]:
        if r["reads_register"]:
            print(f"  {r['value']:<18} {r.get('interval')}  naive "
                  f"{r.get('naive')}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _native_words(args) -> int:
    """Native words (Phase 71): word overlap computed on Golay words of the
    tokens, against the marks declared in ``studies/NATIVE_WORDS_STUDY.md``
    before the module existed."""
    from .reasoning import native_words as nwd
    if args.write:
        target = nwd.write_measurements()
        print(f"wrote {target}")
        print(f"native words: {nwd.state()['verdict']}")
        return 0
    report = nwd.current() if not args.live else None
    if report is None:
        report = nwd.native_words_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for label in ("declarations", "goals"):
        for scheme, row in report["lean"][label]["schemes"].items():
            hits = row["hits"]
            print(f"lean {label:<12} {scheme:<12} hits "
                  + " ".join(f"{hits[k]:>3}" for k in sorted(hits, key=int))
                  + f"  MRR@10 {_per_mille(Fraction(row['mrr_at_10']))}")
    docs = report["documents"]
    if docs.get("answered"):
        for scheme, row in docs["schemes"].items():
            print(f"documents {scheme:<12} hits {row['hits']:>3} of "
                  f"{docs['queries']}  precision@5 "
                  f"{_per_mille(Fraction(row['precision_at_5']))}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _print_census_progress(progress) -> None:
    """Say how much of the sliced census is stored, and the command to run."""
    if progress["done"]:
        print(f"census complete: {progress['taken']} of "
              f"{progress['slices']} slices stored "
              f"({progress['queries']} queries)")
        print("next: PYTHONPATH=src python3 -m glm_universal.tools "
              "corpus-resample --write")
        return
    print(f"census slice {progress['taken']} of {progress['slices']} "
          f"stored ({progress['rows_taken']} of {progress['queries']} "
          f"queries, {progress['slice_rows']} rows a slice)")
    print("next: PYTHONPATH=src python3 -m glm_universal.tools "
          "corpus-resample --write --parts census")


def _corpus_resample(args) -> int:
    """The declared resampling (Phase 100): every sub-corpus that drops one
    Lean file and every stride offset, against the rule declared in
    ``studies/CORPUS_RESAMPLE_STUDY.md`` before the module existed.

    ``--write --parts census`` takes one slice of the census and stores it; the
    census is about two hours whole, so a session takes it in pieces and the
    last command without ``--parts`` finds the rest already stored.  ``--rows``
    names how many queries one slice holds, so a session that can spare ten
    minutes asks for a slice that takes ten.
    """
    from .reasoning import corpus_resample as crs
    parts = tuple(p.strip() for p in (getattr(args, "parts", "") or "").split(",")
                  if p.strip())
    rows = getattr(args, "rows", None)
    if rows is not None and rows <= 0:
        print("--rows must be a positive count of queries")
        return 2
    if parts:
        unknown = [p for p in parts if p != "census"]
        if unknown:
            print(f"unknown part(s): {', '.join(unknown)}; "
                  f"the parts are: census")
            return 2
        if not args.write:
            print("--parts is taken with --write")
            return 2
        progress = crs.take_census_slice(rows)
        _print_census_progress(progress)
        return 0
    if args.write:
        target = crs.write_measurements()
        print(f"wrote {target}")
        print(f"corpus resample: {crs.state()['verdict']}")
        return 0
    report = crs.current() if not args.live else None
    if report is None:
        report = crs.corpus_resample_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(f"census {report['census']} queries over {report['pool']} "
          f"declarations; {report['files']} file drops; strides "
          f"{report['strides']}")
    for rid, block in report["verdicts"].items():
        for mode, v in block.items():
            d = v["discordance"]
            print(f"{rid} {mode:<12} {v['verdict']:<16} file drops "
                  f"{_per_mille(Fraction(v['share_file_drops']))}  offsets "
                  f"{_per_mille(Fraction(v['share_offsets']))}  census "
                  f"{d['first_only']}:{d['second_only']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _ast_index_freeze() -> int:
    """Take the AST index snapshot (Phase 105): every admitted
    statement-level expression of ``glm_universal`` (``live``) and
    of ``source_material/GLM-main.zip`` (``archive``), in that order, files
    sorted, sites by line and column."""
    import zipfile
    from pathlib import Path
    from .reasoning import ast_index as ai
    root = Path(__file__).resolve().parents[2]
    rows = []
    files = {"live": {"read": 0, "skipped": 0},
             "archive": {"read": 0, "skipped": 0}}
    live = sorted(p for p in (root / "src" / "glm_universal").rglob("*.py")
                  if "__pycache__" not in p.parts and "_derived" not in p.parts)
    for path in live:
        got = ai.sites_of_source(path.read_text(encoding="utf-8"))
        name = path.relative_to(root).as_posix()
        files["live"]["read" if got is not None else "skipped"] += 1
        rows.extend(["live", name, ln, col, text] for ln, col, text in got or ())
    from .constants import source_material_item
    with zipfile.ZipFile(source_material_item("GLM-main.zip")) as z:
        for name in sorted(n for n in z.namelist() if n.endswith(".py")):
            src = z.read(name).decode("utf-8", errors="replace")
            got = ai.sites_of_source(src)
            files["archive"]["read" if got is not None else "skipped"] += 1
            rows.extend(["archive", name, ln, col, text]
                        for ln, col, text in got or ())
    target = ai.write_snapshot(rows, files)
    print(f"froze {target}")
    print(f"snapshot: {ai.frozen_state()}")
    return 0


def _ast_index(args) -> int:
    """The AST address as a retrieval key (Phase 105), on the frozen index
    declared in ``studies/AST_INDEX_STUDY.md``."""
    if args.freeze:
        return _ast_index_freeze()
    from .runtime import ast_index_report as air
    if args.write:
        target = air.write_measurements()
        print(f"wrote {target}")
        return 0
    if args.ask:
        from .runtime import ast_index_frames as aif
        from .runtime import question_frames as qf
        reading = qf.read(args.ask)
        print(reading.body() if reading is not None else "no frame reads it")
        return 0
    report = air.current() if not args.live else None
    if report is None:
        report = air.ast_index_report(run_scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(air.summary_text(report))
    return 0


def _document_tree(args) -> int:
    """The document tree as a third native book (Phase 102), on the frozen
    corpus declared in ``studies/DOCUMENT_TREE_STUDY.md``."""
    from .reasoning import document_tree as dtr
    if args.freeze:
        target = dtr.freeze()
        print(f"froze {target}")
        print(f"snapshot: {dtr.frozen_state()}")
        return 0
    if args.write:
        target = dtr.write_measurements()
        print(f"wrote {target}")
        print(f"document tree: {dtr.state()['verdict']}")
        return 0
    report = dtr.current() if not args.live else None
    if report is None:
        report = dtr.document_tree_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(f"{report['units']} census queries over {report['documents']} "
          f"documents (snapshot {str(report['snapshot_digest'])[:12]})")
    for rid, line in dtr.RANKINGS:
        row = report["census"][rid]
        print(f"  {rid:16} hit@1 {row['hit@1']:5}  hit@5 {row['hit@5']:5}  "
              f"relatives@5 {row['relatives@5']:5}   {line}")
    for name, mark in report["marks"].items():
        print(f"  {name}: {mark['outcome']}")
    return 0


def _citation_scope(args) -> int:
    """Citations read in Lean's scope (Phase 101): both citation readers
    against the elaborator, the type-word repair, and the Lean-corpus
    retrieval figures re-taken beside the legacy record, against the marks
    declared in ``studies/CITATION_SCOPE_STUDY.md``."""
    from .reasoning import citation_reference as cr
    from .reasoning import citation_scope as cs
    if args.reference:
        target = cr.write_reference()
        print(f"wrote {target}")
    if args.write:
        target = cs.write_measurements()
        print(f"wrote {target}")
        print(f"citation scope: {cs.state()['verdict']}")
        return 0
    report = cs.current() if not args.live else None
    if report is None:
        report = cs.citation_scope_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(f"reference: {report['reference']['verdict']} "
          f"({report['constants']} constants)")
    for reader in ("legacy", "scoped"):
        a = report["audit"][reader]
        if not a:
            continue
        print(f"{reader:<7} edges {a['edges']:>6}  precision "
              f"{_per_mille(Fraction(a['precision']))}  visible recall "
              f"{_per_mille(Fraction(a['recall_visible']))}  one-letter "
              f"{a['one_letter_edges']} ({a['one_letter_unconfirmed']} "
              f"unconfirmed)")
    w = report["type_words"]
    print(f"type words: {w['moved_legacy']} of {w['queries']} goals moved "
          f"before, {w['moved_repaired']} after")
    old, new = report["legacy"], report["headline"]
    for mode in ("decl", "goal"):
        for scheme, row in new[mode]["hits"].items():
            before = old[mode]["hits"].get(scheme) if old else None
            print(f"{mode:<4} {scheme:<9} " + "  ".join(
                f"@{k} {row[k]:>3}" + (f" (was {before[k]})" if before else "")
                for k in sorted(row)))
    for mark, met in report["marks"].items():
        print(f"{mark:<4} {'met' if met else 'NOT met'}")
    return 0


def _dependency(args) -> int:
    """What a Lean result rests on (Phase 101): the declared questions, the
    column-3 gates and their mutations, and the named refusals, against the
    marks of ``studies/CITATION_SCOPE_STUDY.md`` §2.1."""
    from .runtime import dependency_report as dr
    report = dr.dependency_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    print(f"reference: {report['reference']}")
    for row in report["declared"]:
        print(f"{'ok ' if row['got'] == row['declared'] else 'BAD'} "
              f"gate {row['gate']!s:<5} mutation rejected "
              f"{row['mutation_rejected']!s:<5} {row['question']}")
    first = report["as_declared"]
    print(f"as declared: {first['right']} right, {first['wrong']} wrong, "
          f"{first['refused']} refused {first['codes']}")
    for row in report["refusals"]:
        print(f"refusal {row['expected']:<20} got {row['got']}")
    for mark, met in report["marks"].items():
        print(f"{mark:<16} {'met' if met else 'NOT met'}")
    return 0


def _stepwise(args) -> int:
    """The stepwise planner (Phase 72): S1-S7 against the marks declared in
    ``studies/STEPWISE_PLANNER_STUDY.md`` before the module existed."""
    from .runtime import stepwise as sw
    report = sw.stepwise_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("composition", "goals", "narratives", "follow_ups"):
        r = report[key]
        print(f"{key:<12} {r['met']} of {r['cases']} as declared")
    c = report["composition"]
    print(f"composition  wrong {c['wrong']}; the bare planner answers "
          f"{c['bare_planner_answers']} of {c['cases']}")
    k = report["controls"]
    print(f"controls     first-found answers {k['first_found_answers_refused']}"
          f" refused goal cases; naive union answers "
          f"{k['naive_answers_ambiguous']} ambiguous")
    i = report["interference"]
    print(f"interference {i['read']} of {i['questions']} declared questions "
          f"read; turned into answers: {len(i['turned_into_answers'])}")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts      {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _stepwise_two(args) -> int:
    """The stepwise planner, round two (Phase 73): T1-T7 against the marks
    declared in ``studies/STEPWISE_TWO_STUDY.md`` before any code."""
    from .runtime import stepwise_two as st
    report = st.stepwise_two_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("frames", "units", "register"):
        r = report[key]
        print(f"{key:<12} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; round one's reader answers "
              f"{r['round_one_answers']}")
    k = report["controls"]
    print(f"controls     strip-the-units wrong on {len(k['naive_wrong'])} "
          f"answered cases, answers {len(k['naive_answers_unit_refusals'])} "
          f"unit refusals")
    for key in ("narratives", "follow_ups"):
        r = report[key]
        print(f"{key:<12} {r['met']} of {r['cases']} as declared")
    i = report["interference"]
    print(f"interference round one held: {i['round_one_held']}; "
          f"{i['router_read']} of {i['router_questions']} router questions "
          f"read; turned into answers: {len(i['turned_into_answers'])}")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts      {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _stepwise_three(args) -> int:
    """The stepwise planner, round three (Phase 84): V1-V7 against the marks
    declared in ``studies/STEPWISE_THREE_STUDY.md`` before any code."""
    from .runtime import stepwise_three as st
    report = st.stepwise_three_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("comparatives", "counts", "prefixes", "folds"):
        r = report[key]
        print(f"{key:<13} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; round two's reader answers "
              f"{r['round_two_answers']}")
    k = report["controls"]
    p = k["partition"]
    print(f"controls      present-rows answers "
          f"{len(k['present_rows_answers'])} of {k['holes']} holes; "
          f"partition {p['agree']} of {p['columns']} columns agree, "
          f"{p['rows_in_classes']} of {p['rows']} rows in a class")
    r = report["follow_ups"]
    print(f"follow_ups    {r['met']} of {r['cases']} as declared")
    i = report["interference"]
    print(f"interference  round one held: {i['round_one_held']}; round two "
          f"held: {i['round_two_held']}; {i['router_read']} of "
          f"{i['router_questions']} router questions read; turned into "
          f"answers: {len(i['turned_into_answers'])}")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts       {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _stepwise_five(args) -> int:
    """The stepwise planner, round five (Phase 91): frames generated from a
    declaration, and the widenings as entries in it, D1-D8 against the marks
    declared in ``studies/DECLARED_FRAMES_STUDY.md`` before any code."""
    from .runtime import stepwise_five as s5
    report = s5.stepwise_five_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    g = report["generated"]
    print(f"generated     {g['identical']} of {g['texts']} texts read alike "
          f"by the generated and the hand-written readers "
          f"({g['fold_texts']} with a fold); emptied declaration reads "
          f"{g['emptied_fold_reads']} folds")
    for key in ("orders", "superlatives", "bounds", "classes", "prefixes",
                "molecules"):
        r = report[key]
        print(f"{key:<13} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; round four's reader answers "
              f"{r['round_four_answers']}; the machine answered "
              f"{r['machine_answered_before']} before and "
              f"{r['machine_answers_now']} now")
    w = report["widenings"]
    print(f"widenings     {w['hold']} of {w['cases']} get round four's verdict "
          f"with the round-five entries removed")
    r = report["follow_ups"]
    print(f"follow_ups    {r['met']} of {r['cases']} as declared")
    c = report["completions"]
    print(f"completions   {sum(x['ok'] for x in c['bounded'])} of "
          f"{len(c['bounded'])} bounded answers sound and sharp over "
          f"{c['per_answer']} completions each")
    i = report["interference"]
    print(f"interference  round four held {i['round_four_held']}, three "
          f"{i['round_three_held']}, two {i['round_two_held']}, one "
          f"{i['round_one_held']}; moves {i['moved']['met']} of "
          f"{i['moved']['cases']}; router rows changed "
          f"{len(i['router_rows_changed'])}")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts       {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _stepwise_four(args) -> int:
    """The stepwise planner, round four (Phase 85): folds with a hole, H1-H7
    against the marks declared in ``studies/HOLE_FOLDS_STUDY.md`` before any
    code."""
    from .runtime import stepwise_four as s4
    report = s4.stepwise_four_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("orders", "bounded", "ranks", "present"):
        r = report[key]
        print(f"{key:<13} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; round three's reader answers "
              f"{r['round_three_answers']}; the machine answered "
              f"{r['machine_answered_before']} before and "
              f"{r['machine_answers_now']} now")
    p = report["present"]
    print(f"present       missing rows named in {p['named_ok']} of "
          f"{len(p['named'])} answered chains")
    r = report["follow_ups"]
    print(f"follow_ups    {r['met']} of {r['cases']} as declared")
    c = report["completions"]
    print(f"completions   {sum(x['ok'] for x in c['bounded'])} of "
          f"{len(c['bounded'])} bounded answers hold over every one of "
          f"{c['per_answer']} completions with both ends attained; "
          f"{sum(x['ok'] for x in c['refusals'])} of {len(c['refusals'])} "
          f"refusals move by at least a million")
    i = report["interference"]
    print(f"interference  round three held: {i['round_three_held']}; round "
          f"two held: {i['round_two_held']}; round one held: "
          f"{i['round_one_held']}; {i['router_read']} of "
          f"{i['router_questions']} router questions read; turned into "
          f"answers: {len(i['turned_into_answers'])}")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts       {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _measurands(args) -> int:
    """Measurands (Phase 86): kinds of quantity in the stepwise planner, M1-M6
    against the marks declared in ``studies/MEASURANDS_STUDY.md`` before any
    code."""
    from .runtime import measurand_report as mr
    report = mr.measurand_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("kinds", "temperatures", "constants"):
        r = report[key]
        print(f"{key:<13} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; kinds off answers {r['kinds_off_answers']}; "
              f"the machine answered {r['machine_answered_before']} before "
              f"and {r['machine_answers_now']} now")
    c = report["control"]
    print(f"control       kinds off answers "
          f"{len(c['kind_refusals_answered'])} of the KIND_MISMATCH refusals "
          f"(" + ", ".join(f"{i} as {v}" for i, v in
                           c["kind_refusals_answered"]) + f"); "
          f"{len(c['refusals_answered'])} kind refusals answered in all; "
          f"{len(c['new_answers'])} answers are new")
    a = report["amendments"]
    print(f"amendments    {a['met']} of {a['cases']} earlier cases take the "
          f"amended verdict with the kinds on and the original with them off")
    i = report["interference"]
    print(f"interference  round four held: {i['round_four_held']}; round "
          f"three held: {i['round_three_held']}; round two held: "
          f"{i['round_two_held']}; round one held: {i['round_one_held']}; "
          f"{i['router_read']} of {i['router_questions']} router questions "
          f"read; turned into answers: {len(i['turned_into_answers'])}")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts       {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _measurand_register(args) -> int:
    """The measurand register (Phase 87): register values read through their
    measurand, conversions through a stated efficiency and the elementary
    charge, R1-R7 against the marks declared in
    ``studies/MEASURAND_REGISTER_STUDY.md`` before any code."""
    from .runtime import measurand_register_report as rr
    report = rr.measurand_register_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("register", "conversions", "charges"):
        r = report[key]
        print(f"{key:<12} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; register off answers "
              f"{r['register_off_answers']}; the machine answered "
              f"{r['machine_answered_before']} before and "
              f"{r['machine_answers_now']} now")
    c = report["control"]
    print(f"control      naive answers {len(c['naive_wrong'])} conversion "
          f"cases wrongly (" + ", ".join(f"{i} as {v}" for i, v in
                                         c["naive_wrong"]) + f"), right "
          f"{len(c['naive_right'])}; unrestricted: "
          + ", ".join(f"{i} {v[0]}" for i, v in c["unrestricted"])
          + f"; met: {c['met']}")
    e = report["earlier"]
    print(f"earlier      Phase 86 held: {e['phase86_held']}; round four "
          f"held: {e['round_four_held']}; round three held: "
          f"{e['round_three_held']}; round two held: {e['round_two_held']}; "
          f"round one held: {e['round_one_held']}")
    k = report["census"]
    print(f"census       {k['same_kind']} of {k['related_pairs']} related "
          f"pairs of one kind; withdrawn {len(k['withdrawn'])}; "
          f"{k['registered']} of {k['scales']} scales registered")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts      {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _celsius_register(args) -> int:
    """The Celsius register (Phase 99): the ITS-90 fixed points held in
    degrees Celsius, the scale table's offset row, and the planner reading a
    Celsius register value as a level, C1-C7 against the marks declared in
    ``studies/CELSIUS_REGISTER_STUDY.md`` before any code."""
    from .runtime import celsius_register_report as cr
    report = cr.celsius_register_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    g = report["register"]
    print(f"register  {g['rows']} rows, exact {g['exact']}; the offset row "
          f"carries {g['carried_match']} of {g['rows']} onto ITS-90's kelvin "
          f"column; increasing {g['increasing']}; above absolute zero "
          f"{g['above_absolute_zero']}; met: {g['met']}")
    o = report["order"]
    print(f"order     {o['met']} of {o['cases']} as declared, wrong "
          f"{o['wrong']}")
    k = report["column"]
    print(f"column    {k['met']} of {k['cases']} as declared")
    p = report["planner"]
    print(f"planner   {p['met']} of {p['cases']} as declared, wrong "
          f"{p['wrong']}; the machine answered "
          f"{p['machine_answered_before']} before and "
          f"{p['machine_answers_now']} now")
    c = report["control"]
    print(f"control   offset dropped flips {', '.join(c['flips'])}; answers "
          f"{len(c['naive_planner_wrong'])} of "
          f"{c['naive_planner_declared']} planner cases wrongly; register "
          f"absent answers {c['register_absent_answers']}; met: {c['met']}")
    e = report["earlier"]
    print(f"earlier   scale table {e['scale_table']['as_declared']} of "
          f"{e['scale_table']['declared']}; ordering "
          f"{e['ordering']['as_declared']} of {e['ordering']['declared']}; "
          f"extremum {e['extremum']['as_declared']} of "
          f"{e['extremum']['declared']}; measurand register "
          f"{e['measurand_register']['met']} of "
          f"{e['measurand_register']['cases']}; met: {e['met']}")
    a = report["agreement"]
    print(f"agreement {a['within_rounding']} of {a['compared']} fixed points "
          f"within 0.005 K of the element register's melting point; outside: "
          + (", ".join(f"{n} by {g} K" for n, g in a["outside"]) or "none"))
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts   {s['verified']} of {s['chains']} verified, "
              f"{s['aligned']} of {s['steps']} steps aligned; offset lies "
              f"caught {s['offset_lies_caught']} of {s['offset_lies']}")
        for kind, n in s["mutants"].items():
            if n:
                print(f"  mutation {kind:<10} caught {s['caught'][kind]} "
                      f"of {n}")
    return 0


def _discourse_state(args) -> int:
    """Discourse state (Phase 92): a tie carried as a column, the fourth
    shape of follow-up and follow-ups bound on every surface, D1-D8 against
    the marks declared in ``studies/DISCOURSE_STATE_STUDY.md`` before any
    code."""
    from .runtime import discourse_report as dr
    report = dr.discourse_report(census=not args.no_census)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key, g in report["groups"].items():
        print(f"{key:<8} {g['met']} of {g['cases']} as declared, wrong "
              f"{len(g['wrong'])}, refusals {g['refusals']}")
    c = report["control"]
    print(f"control  Phase 55's layer gives {len(c['base']['new_as_declared'])}"
          f" of the {c['base']['new_cases']} new-behaviour cases as declared;"
          f" first winner answers {c['first_winner']['answered']} of "
          f"{c['first_winner']['cases']} columns, dropping "
          f"{c['first_winner']['rows_dropped']} rows; recency differs on "
          f"{len(c['recency']['differs'])} of {c['recency']['cases']} prior "
          f"cases; the session alone answers "
          f"{len(c['session_alone']['answers_as_declared'])} of the surface "
          f"cases; carry off reverts {len(c['carry_off']['reverted'])} of "
          f"{c['carry_off']['ties']} ties")
    e = report["earlier"]
    print(f"earlier  {e['met_count']} of {e['cases']} of Phase 55's follow-ups"
          f" as declared now; moved {', '.join(e['moved']) or 'none'}")
    k = report["cells"]
    print(f"cells    {k['cells']} cells and {k['singles']} single answers, "
          f"{len(k['differ'])} differ from the text asked alone")
    if report["census"]:
        n = report["census"]
        print(f"census   {n['taken_count']} of {n['strings']} earlier strings "
              f"carry a new phrasing ({n['distinct_taken']} distinct), "
              f"{n['taken_answered_alone']} of them answered alone; "
              f"{n['released_count']} released")
    print("marks    " + ", ".join(f"{m} {'met' if v else 'MISSED'}"
                                  for m, v in report["marks"].items()
                                  if v is not None))
    return 0


def _imperative(args) -> int:
    """The imperative grammar (Phase 95): programs with state -- assignment,
    loops, branches, functions and ``match`` -- in the reverse grammar, I1-I9
    against the marks declared in ``studies/IMPERATIVE_GRAMMAR_STUDY.md``
    before any code."""
    from .runtime import imperative_report as ir
    report = ir.imperative_report(run_scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for k in ("I1", "I2", "I3"):
        print(f"{k} said        {m[k]['right']} of {m[k]['cases']} said, read "
              f"back and equal to CPython; wrong {len(m[k]['wrong_ids'])}")
    print(f"I4 refusals   {m['I4']['right']} of {m['I4']['refusals']} by name; "
          f"{m['I4']['unreadable']} of {m['I4']['read_refusals']} sentences "
          "UNREADABLE")
    b = m["I5"]["battery"]
    print(f"I5 read back  {m['I5']['read_back']['right']} of "
          f"{m['I5']['read_back']['of']}; battery {b['read_back']} of "
          f"{b['programs']} programs, {b['distinct_sentences']} distinct "
          "sentences")
    print(f"I6 scripts    {m['I6']['verified']} of {m['I6']['of']} VERIFIED, "
          f"{m['I6']['mutants_rejected']} mutants rejected")
    print(f"I7 regression moved {m['I7']['moved']}; as declared "
          f"{len(m['I7']['moved_as_declared'])}; earlier declared cases moved "
          f"{m['I7']['earlier_moved']}")
    print(f"I8 before     {m['I8']['said_before']} of {m['I8']['cases']} said")
    print(f"I9 limits x{m['I9']['scale']}  {len(m['I9']['changed'])} of "
          f"{m['I9']['answers']} answers changed; "
          f"{m['I9']['limit_refusals_still_refused']} of 2 limit refusals "
          "still refused")
    d = report["differential"]
    print(f"post hoc      differential battery: {d['imperative_answers']} "
          f"imperative answers of {d['programs']} programs, {d['wrong']} "
          "wrong")
    print("met      " + ", ".join(report["met"]))
    print("not met  " + (", ".join(report["not_met"]) or "none"))
    return 0


def _third_sort(args) -> int:
    """The third sort (Phase 94): strings, tuples and ranges in the reverse
    grammar with count-first literals, and the dialect widened to string
    methods, lists and dicts -- T1-T6 and D1-D4 against the marks declared in
    ``studies/THIRD_SORT_STUDY.md`` before any code."""
    from .runtime import third_sort_report as tr
    report = tr.third_sort_report(run_scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    print(f"T1 say       {m['T1']['right']} of {m['T1']['cases']} sentences "
          f"and values as declared")
    print(f"T2 refusals  {m['T2']['right']} of {m['T2']['refusals']} by name; "
          f"{m['T2']['unreadable']} of {m['T2']['read_refusals']} sentences "
          "UNREADABLE")
    b = m["T3"]["battery"]
    print(f"T3 read back {m['T3']['read_back']['right']} of "
          f"{m['T3']['read_back']['of']}; battery {b['read_back']} of "
          f"{b['terms']} terms, {b['distinct_sentences']} distinct sentences")
    print(f"T4 scripts   {m['T4']['verified']} of {m['T4']['scripts']} "
          f"VERIFIED, {m['T4']['caught']} of {m['T4']['mutants']} mutants "
          "rejected")
    print(f"T5 dialect   {m['T5']['agree']} of {m['T5']['declared']} programs "
          f"inside and agreeing; outside {', '.join(m['T5']['outside'])}")
    print(f"T6 earlier   {m['T6']['cases']} say cases, moved "
          f"{', '.join(m['T6']['moved']) or 'none'}; W2 inside "
          f"{m['T6']['w2_inside']}")
    d1 = m["D1"]
    print(f"D1 values    {d1['right']} of {d1['total']} equal CPython "
          f"(strings {d1['string']['right']}, lists {d1['list']['right']}, "
          f"dicts {d1['dict']['right']})")
    print(f"D2 refusals  {m['D2']['right']} of {m['D2']['refusals']} by name; "
          f"{m['D2']['superseded_answered']} of {m['D2']['superseded']} "
          f"superseded answered; Phase 64 kept {m['D2']['phase64_kept']} of "
          f"{m['D2']['phase64_in_force']}")
    print(f"D3 scripts   {m['D3']['verified']} VERIFIED, {m['D3']['caught']} "
          "mutants rejected")
    print(f"D4 earlier   {len(m['D4']['values_moved'])} of "
          f"{m['D4']['values']} Phase 64 values moved; battery "
          f"{m['D4']['battery_wrong']} wrong of {m['D4']['battery_answered']} "
          "answered")
    print(f"met {', '.join(report['met'])}; not met "
          f"{', '.join(report['not_met']) or 'none'}")
    return 0 if not report["not_met"] else 1


def _register_world(args) -> int:
    """The register against the world (Phase 93): every element row, in the
    three fields an outside source holds, compared with the frozen CIAAW and
    NIST tables and never written; and the completion gate's nested holdout
    -- R1-R7 against the marks declared in
    ``studies/REGISTER_WORLD_STUDY.md`` before any code."""
    from .runtime import register_world_report as rr
    report = rr.register_world_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    w = report["world"]
    for source in w["sources"]:
        print(f"source   {source['file']}: {source['rows']} rows, "
              f"retrieved {source['retrieved']}, sha256 "
              f"{source['raw_sha256'][:16]}...")
    for field, counts in w["counts"].items():
        shown = ", ".join(f"{k} {v}" for k, v in counts.items() if v)
        print(f"{field:<24} {shown}")
    for field, rows in w["discrepant"].items():
        if rows:
            print(f"discrepant {field}: {', '.join(rows)}")
    m = w["molecules"]
    print(f"molecules {m['rows']}: " + ", ".join(
        f"{k} {v}" for k, v in m["counts"].items() if v))
    q = report["questions"]
    print(f"questions {q['met']} of {q['cases']} as declared, wrong "
          f"{q['wrong']}")
    a = report["audit"]
    print(f"audit    {a['caught']} of {a['injected']} injected errors "
          f"caught; {a['flagged']} of {a['honest']} world values flagged")
    e = report["earlier"]
    print(f"earlier  {e['correct']} of {e['cases']} interval questions "
          f"correct; moved {', '.join(e['moved']) or 'none'}")
    g = report["gate"]
    print(f"gate     demoted {', '.join(g['outcome']['demoted']) or 'none'};"
          f" narrowed " + (", ".join(f"{k} to the {v}" for k, v in
                                    g["outcome"]["narrowed"].items())
                           or "none")
          + f"; estimated {g['first_gate_estimated']} -> "
          f"{g['coverage']['estimated']} ({g['lost_cells']} lost)")
    print("marks    " + ", ".join(f"{k} {'met' if v else 'MISSED'}"
                                  for k, v in report["marks"].items()
                                  if v is not None))
    return 0


def _typed_operators(args) -> int:
    """Typed operators (Phase 90): real, reactive and apparent power and the
    power factor from phasors and the power triangle, the dot against the
    cross product, T1-T7 against the marks declared in
    ``studies/TYPED_OPERATORS_STUDY.md`` before any code."""
    from .runtime import typed_operators_report as tr
    report = tr.typed_operators_report(scripts=not args.no_scripts,
                                       route=not args.no_route)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key, g in report["groups"].items():
        print(f"{key:<8} {g['met']} of {g['cases']} as declared, wrong "
              f"{len(g['wrong'])}; through the router as declared "
              f"{g['routed_before']} before and {g['routed_after']} now")
    c = report["control"]
    print(f"control  naive answers {c['naive_answers']}, wrongly "
          f"{c['naive_wrong']} (" + ", ".join(f"{i} as {v}" for i, v in
                                              c["wrong_ids"]) + ")")
    e = report["earlier"]
    print(f"earlier  {len(e['read'])} of {e['strings']} earlier questions "
          f"read by the typed reader")
    s = report["scripts"]
    if s:
        print(f"scripts  {s['verified']} of {s['scripts']} verified; "
              f"mutations caught {s['caught']} of {s['mutants']}")
    k = report["census"]
    print(f"census   {k['phasor_pairs']} phasor pairs, "
          f"{k['phasor_violations']} violations; {k['vector_pairs']} vector "
          f"pairs, {k['vector_violations']} violations")
    print("marks    " + " ".join(f"{m}={'met' if v else ('-' if v is None else 'NOT MET')}"
                                 for m, v in report["marks"].items()))
    return 0 if all(v is not False for v in report["marks"].values()) else 1


def _planner_loop(args) -> int:
    """The loop through the planner (Phase 88): ``derive``, ``ask`` and
    ``solve`` as dialect values, programs whose control flow is the loop,
    and questions about a Python expression through a frame, W1-W7 against
    the marks declared in ``studies/PLANNER_LOOP_STUDY.md`` before any
    code."""
    from .runtime import planner_loop_report as lr
    report = lr.planner_loop_report(scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("derive", "ask", "solve", "loop", "frames"):
        r = report[key]
        print(f"{key:<12} {r['met']} of {r['cases']} as declared, wrong "
              f"{r['wrong']}; the machine answered "
              f"{r['machine_answered_before']} before and "
              f"{r['machine_answers_now']} now")
    b = report["bridge_off"]
    print(f"bridge off   {b['answered']} of {b['bridge_cases']} bridge cases "
          f"answered; {b['refused_by_name']} refused by name "
          f"({b['unavailable']} BRIDGE_UNAVAILABLE)")
    c = report["census"]
    print(f"census       {len(c['moved'])} of {c['questions']} earlier "
          f"questions change surface")
    e = report["earlier"]
    print(f"earlier      dialect values moved {len(e['python_values_moved'])}"
          f", refusals moved {len(e['python_refusals_moved'])}, battery "
          f"wrong {e['battery_wrong']} of {e['battery_total']}; stepwise "
          f"earlier rounds held: {e['stepwise_earlier_held']}")
    m = report["machine"]
    print(f"machine      {m['answered_now']} of {m['answer_cases']} ANSWER "
          f"cases answered through the router (before: "
          f"{m['answered_before']})")
    g = report["paraphrases"]
    print(f"item 9       the router answers {g['answered']} of "
          f"{g['questions']} English paraphrases of the loop programs")
    if "scripts" in report:
        s = report["scripts"]
        print(f"scripts      {s['verified']} of {s['programs']} verified, "
              f"{s['sub_scripts']} sub-answer scripts re-run")
        for kind, n in s["mutants"].items():
            print(f"  mutation {kind:<10} caught {s['caught'][kind]} of {n}")
    return 0


def _carried_fork(args) -> int:
    """The carried fork: K1-K4 against the marks declared in
    ``studies/CARRIED_FORK_STUDY.md`` before the module existed."""
    from .reasoning import carried_fork as cf
    report = cf.carried_fork_report(full=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    k1, k2, k3, k4a, k4b = (report[k] for k in ("K1", "K2", "K3", "K4a",
                                               "K4b"))
    for row in k1["rows"]:
        print(f"K1  k={row['k']:<3} reads {row['reads']:>7}  answered "
              f"{row['answered']:>7}  wrong {row['wrong']}  open "
              f"{row['open']:>6}  open-world misreads "
              f"{row['hostile_answered_all_wrong']}/{row['hostile_reads']}")
    print(f"K2  double reads {k2['double_reads']}  answered {k2['answered']}"
          f"  wrong {k2['wrong']}  witness live {k2['witness_live']}")
    for row in k3["rows"]:
        print(f"K3  |U|={row['unsure_size']}  answered {row['answered']}/"
              f"{row['reads']}  wrong {row['wrong']}")
    print(f"K4a cosets {k4a['cosets']}  certified A_1^24 with 48 vertices "
          f"{k4a['certified_a1_24_with_48']}")
    print(f"K4b estimate right {k4b['estimate_right']}  wrong "
          f"{k4b['estimate_wrong']}  tied {k4b['estimate_tied']} of "
          f"{k4b['reads']}  (snap {k4b['snap_right']}, soft ML "
          f"{k4b['soft_ml_right']})")
    print(f"K4c certified cut answered {k4b['certified_cut_answered']}  "
          f"wrong {k4b['certified_cut_wrong']}")
    for key, ok in report["marks"].items():
        print(f"{key:<4} pass mark {'met' if ok else 'not met'}")
    return 0


def _second_view(args) -> int:
    """Second readings (Phase 96): the framed register against the marks
    V1-V9 declared in ``studies/SECOND_VIEW_STUDY.md`` before any code."""
    from .runtime import second_view_report as svr
    report = svr.second_view_full_report(full=not args.quick,
                                         run_scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    v1, v2, v3, v4, v5 = (report[k] for k in ("V1", "V2", "V3", "V4", "V5"))
    print(f"frames        {report['frames']}")
    print(f"V1  two views   reads {v1['reads']}  resolved {v1['resolved']}  "
          f"wrong {v1['wrong']}  live count off prediction {v1['mismatched']}"
          f"  open bursts {v1['open_bursts']}")
    print(f"V2  three views reads {v2['reads']}  resolved {v2['resolved']}  "
          f"wrong {v2['wrong']}")
    print(f"V3  single second frames: least open {v3['least_open']} "
          f"(k = 1..23: {sorted(v3['open_by_frame'].values())})")
    print(f"V4  X1 through the register: reads {v4['reads']}  resolved "
          f"{v4['resolved']}  wrong {v4['wrong']}")
    print(f"V5  weight <= 3: two {v5['two']['right']}/{v5['two']['reads']}  "
          f"three {v5['three']['right']}/{v5['three']['reads']}")
    for name, row in report["weight5"].items():
        print(f"    weight 5 ({name}): answered {row['answered']}  wrong "
              f"{row['wrong']}  open {row['open']}  contradicted "
              f"{row['contradicted']} of {row['reads']}")
    ph = report["post_hoc_x1_three"]
    print(f"    post hoc: X1 through three views, independent faults: "
          f"{ph['resolved']}/{ph['reads']} resolved, {ph['wrong']} wrong")
    for row in report["V6"]["rows"]:
        print(f"V6  k={row['k']:<3} reads {row['reads']:>7}  context alone "
              f"{row['context_answered']:>7}  composed {row['answered']:>7}  "
              f"wrong {row['wrong']}  open {row['open']} (predicted "
              f"{row['predicted_open']})")
    for name, row in report["V7"]["rows"].items():
        print(f"V7  {name:<5} reads {row['reads']:>6}  escalation = "
              f"intersection {row['equal']}  rate ranking = D ranking "
              f"{row['rate_equal']}  resolved beyond {row['gained']}")
    v8 = report["V8"]
    print(f"V8  dialect cases answered "
          f"{sum(1 for r in v8['cases'] if r['answered'])}/{len(v8['cases'])}"
          f"  refusals as declared "
          f"{sum(1 for r in v8['refusals'] if r['as_declared'])}/"
          f"{len(v8['refusals'])}")
    for key, ok in report["marks"].items():
        print(f"{key:<4} mark {'met' if ok else 'not met'}")
    return 0


def _nonlinear(args) -> int:
    """Nonlinear elimination (Phase 103): the marks E1-E7 declared in
    ``evaluation/nonlinear_cases.py`` before any code."""
    from .runtime import nonlinear_report as nr
    report = nr.nonlinear_report(run_scripts=not args.no_scripts,
                                 battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for r in report["systems"]:
        print(f"      {r['id']:<22} {r['layer']:<13} branches "
              f"{r['matched']}/{r['declared']} (machine {r['machine']})"
              f"{'' if r.get('gate', True) else '  GATE FAILED'}")
    e1, e2, e3 = report["E1"], report["E2"], report["E3"]
    print(f"E1  {e1['passed']}/{e1['of']} systems with exactly the declared "
          f"branches")
    print(f"E2  {e2['passed']}/{e2['of']} refusals by the declared code")
    if not e3.get("skipped"):
        print(f"E3  {e3['verified']}/{e3['answered']} scripts verify, "
              f"{e3['mutants_rejected']}/{e3['answered']} mutants rejected")
    e4 = report["E4"]
    print(f"E4  {e4['same']}/{e4['questions']} Phase 98 questions unchanged, "
          f"{e4['nonlinear_now_read']} NONLINEAR refusals now read, "
          f"{e4['changed_otherwise']} changed otherwise; Phase 98 refusals "
          f"with the layer off {e4['phase98_refusals']}")
    e5 = report["E5"]
    if not e5.get("skipped"):
        print(f"E5  planted battery: {e5['answered']}/{e5['systems']} "
              f"answered, planted point in {e5['planted']}, {e5['wrong']} "
              f"wrong; refused {e5['refused']}")
    e6 = report["E6"]
    print(f"E6  {e6['refused_nonlinear']}/{e6['of']} declared systems refused "
          f"NONLINEAR with the layer off")
    print(f"E7  Lean {report['E7']}")
    for key, ok in report["marks"].items():
        print(f"{key:<4} mark "
              f"{'met' if ok else ('skipped' if ok is None else 'not met')}")
    return 0


def _derivation(args) -> int:
    """Derivations and proofs (Phase 106): the marks R1-R9 declared in
    ``evaluation/derivation_cases.py`` before any code."""
    from .runtime import derivation_report as dr
    report = dr.derivation_report(run_scripts=not args.no_scripts,
                                  battery=200 if args.quick else None)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("R1", "R2", "R3", "R4"):
        for r in m[key]["rows"]:
            flags = "" if r.get("gate", True) else "  GATE FAILED"
            if r.get("mutant_rejected") is False:
                flags += "  MUTANT ACCEPTED"
            print(f"      {key} {r['id']:<26} "
                  f"{'as declared' if r['as_declared'] else 'MISSED'}{flags}")
    names = {"R1": "proofs", "R2": "equations of motion",
             "R3": "transfer models", "R4": "profiles", "R5": "refusals"}
    for key in ("R1", "R2", "R3", "R4", "R5"):
        print(f"{key}  {m[key]['as_declared']}/{m[key]['of']} {names[key]} "
              f"as declared")
    if m["R6"].get("met") is not None:
        print(f"R6  {m['R6']['verified']}/{m['R6']['readings']} scripts "
              f"verify, {m['R6']['mutants_rejected']}/{m['R6']['readings']} "
              f"mutants rejected")
    b = m["R7"]
    print(f"R7  {b['formulas']} random formulas: {b['kinds']}; unsound "
          f"{b['unsound']}, gaps {b['gaps']}, script failures "
          f"{b['script_failures']}; classical with a Kripke countermodel "
          f"{b['classical_with_kripke']}")
    o = m["R8"]
    print(f"R8  outside class P: {o['answered']}/{o['of']} answered with "
          f"fragment and gate; {len(o['moved'])} of {o['texts_checked']} "
          f"other texts moved")
    print(f"R9  Lean {m['R9']}")
    for key, mk in m.items():
        print(f"{key:<4} mark {'met' if mk.get('met') else 'not met'}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _derivation_two(args) -> int:
    """The rest of track P (Phase 107): information inequalities, codes,
    rate distortion, maximum entropy, eigenvalue problems, transmission,
    the FFT and the rate posterior -- the marks Q1-Q11 declared in
    ``evaluation/derivation_two_cases.py`` before any code."""
    from .runtime import derivation_two_report as dr
    report = dr.derivation_two_report(run_scripts=not args.no_scripts,
                                      battery=100 if args.quick else None)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6"):
        for r in m[key]["rows"]:
            flags = "" if r.get("gate", True) else "  GATE FAILED"
            if r.get("mutant_rejected") is False:
                flags += "  MUTANT ACCEPTED"
            print(f"      {key} {r['id']:<28} "
                  f"{'as declared' if r['as_declared'] else 'MISSED'}{flags}")
    names = {"Q1": "information inequalities", "Q2": "codes",
             "Q3": "rate-distortion questions", "Q4": "maximum-entropy laws",
             "Q5": "eigenvalue problems",
             "Q6": "transmission, FFT and posterior questions",
             "Q7": "refusals"}
    for key in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7"):
        print(f"{key}  {m[key]['as_declared']}/{m[key]['of']} {names[key]} "
              f"as declared")
    if m["Q8"].get("met") is not None:
        print(f"Q8  {m['Q8']['verified']}/{m['Q8']['readings']} scripts "
              f"verify, {m['Q8']['mutants_rejected']}/{m['Q8']['readings']} "
              f"mutants rejected")
    a, b = m["Q9"]["inequalities"], m["Q9"]["codes"]
    print(f"Q9  {a['inequalities']} random inequalities: {a['kinds']}; "
          f"unsound {a['unsound']}, undecided {a['undecided']}, script "
          f"failures {a['script_failures']}")
    print(f"    {b['codes']} random codes: {b['uniquely_decodable']} uniquely "
          f"decodable; disagreements {b['disagreements']}, Kraft violations "
          f"{b['kraft_violations']}, construction failures "
          f"{b['construction_failures']}")
    o = m["Q10"]
    print(f"Q10 outside: {o['answered']}/{o['of']} answered with fragment "
          f"and gate; still refused {o['stays_refused']}; "
          f"{len(o['moved'])} of {o['texts_checked']} other texts moved")
    print(f"Q11 Lean {m['Q11']}")
    for key, mk in m.items():
        print(f"{key:<4} mark {'met' if mk.get('met') else 'not met'}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _derivation_three(args) -> int:
    """Past the limits of the second derivation study (Phase 118):
    information inequalities past the Shannon cone, rate distortion past the
    tight range, Robin eigenvalue problems -- the marks N1-N10 declared in
    ``evaluation/derivation_three_cases.py`` before any code."""
    from .runtime import derivation_three_report as dr
    report = dr.derivation_three_report(battery=30 if args.quick else None,
                                        outside=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for r in m["N5"]["rows"]:
        flags = "" if r["gate"] else "  GATE FAILED"
        if not r["mutant_rejected"]:
            flags += "  MUTANT ACCEPTED"
        print(f"      N5 {r['id']:<28} {'answered' if r['answered'] else 'refused ' + str(r['code'])}{flags}")
    names = {"N1": "information inequalities", "N2": "rate-distortion sources",
             "N3": "Robin problems"}
    for key in ("N1", "N2", "N3"):
        print(f"{key}  {m[key]['as_declared']}/{m[key]['of']} {names[key]} "
              f"as declared")
    n4 = m["N4"]
    print(f"N4  {n4['layer']['as_declared']}/{n4['layer']['of']} refusals as "
          f"declared at the layer, {n4['frames']['as_declared']}/"
          f"{n4['frames']['of']} through the frames")
    n5 = m["N5"]
    print(f"N5  {n5['verified']}/{n5['readings']} scripts verify, "
          f"{n5['mutants_rejected']}/{n5['readings']} mutants rejected")
    a = m["N6"]
    print(f"N6  {a['claims']} random claims: {a['kinds']}; unsound "
          f"{a['unsound']}, inconsistent {a['inconsistent']}, script failures "
          f"{a['script_failures']}, left NOT_SHANNON {a['undecided']}")
    b = m["N7"]
    print(f"N7  {b['sources']} random sources ({b['past_the_bound']} past the "
          f"bound): tiling {b['tiling_failures']}, discontinuities "
          f"{b['discontinuities']}, SLB mismatches {b['slb_mismatches']}, "
          f"below the bound {b['below_slb']}, script failures "
          f"{b['script_failures']}, Blahut-Arimoto failures "
          f"{b['blahut_arimoto_failures']} (worst {b['blahut_arimoto_worst']})")
    c = m["N8"]
    print(f"N8  {c['problems']} random Robin problems {c['cases']}: script "
          f"failures {c['script_failures']}, Newton outside "
          f"{c['newton_outside']}, negative eigenvalue wrong "
          f"{c['negative_wrong']}, interval failures {c['interval_failures']}")
    n9 = m["N9"]
    if n9.get("met") is not None:
        print(f"N9  Phase 107: {n9['phase_107']['met_marks']} of "
              f"{n9['phase_107']['of']} marks; "
              f"{len(n9['unmoved']['moved'])} of "
              f"{n9['unmoved']['texts_checked']} other texts moved "
              f"({n9['unmoved']['read_both_ways']} read both ways)")
    print(f"N10 Lean {m['N10']}")
    for key, mk in m.items():
        print(f"{key:<4} mark {'met' if mk.get('met') else 'not met'}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _derivation_four(args) -> int:
    """Past the limits of the third derivation study (Phase 119): chained
    copies past Zhang-Yeung and five-variable inequalities, rate distortion
    for any distortion matrix, Robin problems at both ends and with a
    symbolic coefficient -- the marks P1-P10 declared in
    ``evaluation/derivation_four_cases.py`` before any code."""
    from .runtime import derivation_four_report as dr
    report = dr.derivation_four_report(battery=10 if args.quick else None,
                                       outside=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for r in m["P5"]["rows"]:
        flags = "" if r["gate"] else "  GATE FAILED"
        if not r["mutant_rejected"]:
            flags += "  MUTANT ACCEPTED"
        print(f"      P5 {r['id']:<34} {'answered' if r['answered'] else 'refused ' + str(r['code'])}{flags}")
    names = {"P1": "information inequalities", "P2": "rate-distortion sources",
             "P3": "Robin problems"}
    for key in ("P1", "P2", "P3"):
        print(f"{key}  {m[key]['as_declared']}/{m[key]['of']} {names[key]} "
              f"as declared")
    p4 = m["P4"]
    print(f"P4  {p4['layer']['as_declared']}/{p4['layer']['of']} refusals as "
          f"declared at the layer, {p4['frames']['as_declared']}/"
          f"{p4['frames']['of']} through the frames")
    p5 = m["P5"]
    print(f"P5  {p5['verified']}/{p5['readings']} scripts verify, "
          f"{p5['mutants_rejected']}/{p5['readings']} mutants rejected")
    a, b = m["P6"]["five"], m["P6"]["phase_118"]
    print(f"P6  {a['claims']} random five-variable claims: {a['kinds']}; "
          f"unsound {a['unsound']}, inconsistent {a['inconsistent']}, script "
          f"failures {a['script_failures']}; Phase 118's battery: "
          f"{b['decided_by_copies']} of its {len(b['not_shannon'])} "
          f"NOT_SHANNON claims decided by copies")
    c = m["P7"]
    print(f"P7  {c['sources']} random sources ({c['degenerate']} with D_min "
          f"= D_max, {c['hamming']} Hamming): failures {c['failures']}")
    d = m["P8"]
    print(f"P8  {d['problems']} random Robin problems: failures "
          f"{d['failures']}")
    p9 = m["P9"]
    if p9.get("met") is not None:
        print(f"P9  Phase 118: {p9['phase_118']['met_marks']} of "
              f"{p9['phase_118']['of']} marks; "
              f"{len(p9['unmoved']['moved'])} of "
              f"{p9['unmoved']['texts_checked']} other texts moved "
              f"({p9['unmoved']['read_both_ways']} read both ways)")
    print(f"P10 Lean {m['P10']}")
    for key, mk in m.items():
        print(f"{key:<4} mark {'met' if mk.get('met') else 'not met'}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _cubic_trig(args) -> int:
    """A cubic in letters with three real roots (Phase 108): the marks
    T1-T9 declared in ``evaluation/cubic_trig_cases.py`` before any code."""
    from .runtime import cubic_trig_report as ct
    report = ct.cubic_trig_report(run_scripts=not args.no_scripts,
                                  battery=not args.quick,
                                  outside=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("T1", "T2"):
        for r in m[key]["rows"]:
            print(f"      {key} {r['id']:<30} "
                  f"{'ok' if r['ok'] else 'MISSED'}"
                  f"{'' if r.get('gate', True) else '  GATE FAILED'}")
            print(f"         {r['value'][:160]}")
    print(f"T1  {m['T1']['passed']}/{m['T1']['of']} homogeneous cubics with "
          f"exactly the declared branches")
    print(f"T2  {m['T2']['passed']}/{m['T2']['of']} Viete cubics with exactly "
          f"the declared branches, the condition and the form stated")
    if m["T3"].get("met") is not None:
        print(f"T3  {m['T3']['verified']}/{m['T3']['answered']} scripts "
              f"verify, {m['T3']['mutants_rejected']}/{m['T3']['answered']} "
              f"mutants rejected")
    for r in m["T4"]["rows"]:
        print(f"T4  {r['id']}: {r['matched']}/{r['declared']} squared "
              f"frequencies, gate {r['gate']}, mutant rejected "
              f"{r['mutant_rejected']}: {', '.join(r['frequencies'])}")
    t5 = m["T5"]
    print(f"T5  unchanged readings moved {len(t5['unchanged_moved'])}, "
          f"motion cases moved {len(t5['motion_moved'])}/"
          f"{t5['motion_checked']}; Phase 104 marks "
          f"{t5.get('phase104', 'skipped')}")
    for key, name in (("T6", "Viete"), ("T7", "homogeneous")):
        if not m[key].get("skipped"):
            print(f"{key}  {name} battery: {m[key]['passed']}/"
                  f"{m[key]['count']} (seed {m[key]['seed']})")
    print(f"T8  Lean {m['T8']}")
    if not m["T9"].get("skipped"):
        t9 = m["T9"]
        print(f"T9  {t9['texts_checked']} texts read with the switch off and "
              f"on: moved {t9['moved']} (allowed {t9['moved_allowed']})")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _quintic_radical(args) -> int:
    """Factoring past degree 6 and roots with no expression in radicals
    (Phase 112): the marks R1-R7 of ``evaluation/quintic_radical_cases.py``."""
    from .runtime import quintic_radical_report as qr
    report = qr.quintic_radical_report(run_scripts=not args.no_scripts,
                                       battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for r in m["R1"]["rows"]:
        print(f"      R1 {r['id']:<26} "
              f"{'ok' if r['ok'] else 'MISSED'}  "
              f"{r.get('branches', 0)}/{r['declared']} real roots")
    for r in m["R4"]["rows"]:
        print(f"      R4 {r['id']:<26} {'ok' if r['ok'] else 'MISSED'}  "
              f"reason {'given' if r['reason'] else 'not given'}")
    print(f"R1  {m['R1']['passed']}/{m['R1']['of']} high-degree questions "
          f"with the declared real roots, every bracket sound")
    print(f"R2  {m['R2']['passed']}/{m['R2']['of']} certificate questions "
          f"carry the radical-free statement")
    print(f"R3  {m['R3']['passed']}/{m['R3']['of']} controls do not")
    print(f"R4  {m['R4']['passed']}/{m['R4']['of']} letter questions "
          f"refused with the declared reason")
    if not m["R5"].get("skipped"):
        print(f"R5  planted battery: {m['R5']['answered']}/{m['R5']['of']} "
              f"answered, {m['R5']['wrong']} wrong")
    if not m["R6"].get("skipped"):
        print(f"R6  Zassenhaus = Kronecker on {m['R6']['agree']}/"
              f"{m['R6']['of']} polynomials of degree 4 to 6 "
              f"({m['R6']['split']} reducible)")
    print(f"R7  Lean {m['R7']}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _frobenius_radical(args) -> int:
    """Roots with no expression in radicals, read from one Frobenius element
    (Phase 113): the marks F1-F9 of
    ``evaluation/frobenius_radical_cases.py``."""
    from .runtime import frobenius_radical_report as fr
    report = fr.frobenius_radical_report(battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("F1", "F2", "F3"):
        for r in m[key]["rows"]:
            print(f"      {key} {'ok' if r['ok'] else 'MISSED'}  "
                  f"{r['question'].split(':', 1)[1].strip()}")
    for r in m["F4"]["rows"]:
        print(f"      F4 {r['id']:<26} {'ok' if r['ok'] else 'MISSED'}  "
              f"reason {r['reason'] or 'none'}")
    print(f"F1  {m['F1']['passed']}/{m['F1']['of']} non-solvable questions "
          f"carry the Frobenius statement")
    print(f"F2  {m['F2']['passed']}/{m['F2']['of']} solvable controls carry "
          f"no radical-free statement")
    print(f"F3  {m['F3']['passed']}/{m['F3']['of']} declared limit "
          f"(composite degree) silent")
    print(f"F4  {m['F4']['passed']}/{m['F4']['of']} letter questions refused "
          f"with the declared reason")
    if not m["F5"].get("skipped"):
        print(f"F5  soundness battery: {m['F5']['certified']} of "
              f"{m['F5']['of']} solvable polynomials certified")
        print(f"F6  reach battery: {m['F6']['frobenius']}/{m['F6']['of']} "
              f"certified by Frobenius, {m['F6']['conjugation']} by "
              f"conjugation, all of those also by Frobenius: "
              f"{m['F6']['conjugation_also_frobenius'] == m['F6']['conjugation']}")
        print(f"F7  distinct-degree reading = complete factorisation on "
              f"{m['F7']['agree']}/{m['F7']['of']} (polynomial, prime) pairs; "
              f"shape test right on {m['F7']['shapes_ok']}/"
              f"{m['F7']['shapes']} cycle types")
    print(f"F8  Lean {m['F8']}")
    if not m["F9"].get("skipped"):
        print(f"F9  Phase 112 report: {m['F9']['met_of']}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _primitive_radical(args) -> int:
    """Roots with no expression in radicals in composite degree, read from
    two Frobenius elements, and on the ``modes.higher`` route (Phase 114):
    the marks P1-P10 of ``evaluation/primitive_radical_cases.py``."""
    from .runtime import primitive_radical_report as pr
    report = pr.primitive_radical_report(battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("P1", "P2", "P3"):
        for r in m[key]["rows"]:
            print(f"      {key} {'ok' if r['ok'] else 'MISSED'}  "
                  f"{r['question'].split(':', 1)[1].strip()}")
    for r in m["P4"]["rows"]:
        print(f"      P4 {r['id']:<26} {'ok' if r['ok'] else 'MISSED'}  "
              f"reason {r['reason'] or 'none'}")
    for r in m["P9"]["rows"]:
        print(f"      P9 {'ok' if r['ok'] else 'MISSED'}  {r['question']}")
    print(f"P1  {m['P1']['passed']}/{m['P1']['of']} non-solvable questions "
          f"of composite degree carry the primitive statement")
    print(f"P2  {m['P2']['passed']}/{m['P2']['of']} solvable controls carry "
          f"no radical-free statement")
    print(f"P3  {m['P3']['passed']}/{m['P3']['of']} declared limit "
          f"(imprimitive, not solvable) silent")
    print(f"P4  {m['P4']['passed']}/{m['P4']['of']} letter questions with "
          f"the declared reason")
    if not m["P5"].get("skipped"):
        print(f"P5  soundness battery: {m['P5']['certified']} of "
              f"{m['P5']['of']} solvable polynomials certified")
        print(f"P6  reach battery: {m['P6']['certified']}/{m['P6']['of']} "
              f"certified ({m['P6']['by_degree']})")
    print(f"P7  shape tests right on {m['P7']['ok']}/{m['P7']['shapes']} "
          f"cycle types")
    print(f"P8  Lean {m['P8']}")
    print(f"P9  {m['P9']['passed']}/{m['P9']['of']} chain pendulums state "
          f"why their modes have no radical formula")
    if not m["P10"].get("skipped"):
        print(f"P10 Phase 113 report: {m['P10']['met_of']}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _composed_radical(args) -> int:
    """Roots with no expression in radicals through a composition
    ``g(h(x))`` (Phase 115): the marks C1-C8 of
    ``evaluation/composed_radical_cases.py``."""
    from .runtime import composed_radical_report as cr
    report = cr.composed_radical_report(battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("C1", "C2"):
        for r in m[key]["rows"]:
            print(f"      {key} {'ok' if r['ok'] else 'MISSED'}  "
                  f"{r['question'].split(':', 1)[1].strip()}")
    for r in m["C3"]["rows"]:
        print(f"      C3 {r['id']:<28} {'ok' if r['ok'] else 'MISSED'}  "
              f"reason {r['reason'] or 'none'}")
    print(f"C1  {m['C1']['passed']}/{m['C1']['of']} compositions with a "
          f"non-solvable outer polynomial carry the composition statement")
    print(f"C2  {m['C2']['passed']}/{m['C2']['of']} solvable controls carry "
          f"no radical-free statement")
    print(f"C3  {m['C3']['passed']}/{m['C3']['of']} letter questions with "
          f"the declared reason")
    if not m["C4"].get("skipped"):
        print(f"C4  soundness battery: {m['C4']['certified']} of "
              f"{m['C4']['of']} solvable polynomials certified")
        print(f"C5  reach battery: {m['C5']['certified']}/{m['C5']['of']} "
              f"certified ({m['C5']['by_shape']})")
        print(f"C6  decompositions exact on {m['C6']['exact']}/"
              f"{m['C6']['of']} built compositions")
    print(f"C7  Lean {m['C7']}")
    if not m["C8"].get("skipped"):
        print(f"C8  Phase 114 report: {m['C8']['phase_114']}; Phase 112 "
              f"report: {m['C8']['phase_112']}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _meta_questions(args) -> int:
    """Questions about the GLM's own engineering, answered from the
    project's own documents (Phase 117, track M): the marks T1-T7 of
    ``evaluation/meta_question_cases.py``."""
    from .runtime import meta_report as mr
    report = mr.meta_report(mutations=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for r in report["rows"]:
        print(f"      {r['index']:>3} {'ok' if r['read'] and r['fragment'] and r['gate'] else 'MISSED'}  "
              f"{r['topic']}: {r['headline'][:90]}")
    print(f"T1  {m['T1']['passed']}/{m['T1']['of']} class-M questions read by "
          f"their topic through the router and answered with the declared "
          f"fragment")
    print(f"T2  {m['T2']['passed']}/{m['T2']['of']} with every declared "
          f"quote ({m['T2']['quotes']}) and theorem ({m['T2']['theorems']}) "
          f"found at read time")
    print(f"T3  {m['T3']['passed']}/{m['T3']['of']} with exactly the "
          f"declared disputed premises ({m['T3']['disputes']})")
    mut = m["T4"]["mutations"]
    print(f"T4  {m['T4']['scripts']}/{m['T4']['of']} scripts VERIFIED; "
          + ("mutations skipped" if mut.get("skipped") else
             "mutations caught " + ", ".join(
                 f"{k} {v}/{mut['of']}" for k, v in mut["caught"].items())))
    print(f"T5  {m['T5']['passed']}/{m['T5']['of']} declared paraphrases; "
          f"held out {report['held_out']['passed']}/"
          f"{report['held_out']['of']} (missed: "
          f"{', '.join(report['held_out']['missed']) or 'none'})")
    print(f"T6  meta frames read {len(m['T6']['read_by_meta'])} of "
          f"{m['T6']['texts_checked']} other texts; {len(m['T6']['moved'])} "
          f"changed frame")
    print(f"T7  Lean file: missing {m['T7'].get('missing')}, sorry "
          f"{m['T7'].get('sorry')}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _explanations(args) -> int:
    """Outside questions that ask *why* (Phase 120, track E): answered
    where a register or an exact derivation decides them, the account
    refused EXPLANATION; the marks E1-E10 of
    ``evaluation/explanation_cases.py``."""
    from .runtime import explanation_report as er
    report = er.explanation_report(mutations=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for r in report["rows"]:
        ok = r["read"] and r["answered"] and r["fragment"] and r["gate"]
        print(f"      {r['index']:>3} {'ok' if ok else 'MISSED'}  "
              f"{r['scope']:<8} {r['topic']}: {r['headline'][:80]}")
    print(f"E1  {m['E1']['passed']}/{m['E1']['of']} read by their topic "
          f"through the router and answered with the declared fragment")
    print(f"E2  {m['E2']['passed']}/{m['E2']['of']} with the declared scope "
          f"({m['E2']['full']} FULL, the rest refused EXPLANATION in part)")
    print(f"E3  {m['E3']['passed']}/{m['E3']['of']} naming their registers "
          f"({m['E3']['reading_a_register']} read a register)")
    mut = m["E4"]["mutations"]
    print(f"E4  {m['E4']['scripts']}/{m['E4']['of']} scripts VERIFIED; "
          + ("mutations skipped" if mut.get("skipped") else
             "mutations caught " + ", ".join(
                 f"{k} {mut['caught'][k]}/{mut['applies'][k]}"
                 for k in mut["caught"])))
    print(f"E5  {m['E5']['passed']}/{m['E5']['of']} with exactly the "
          f"declared disputed premises ({m['E5']['disputes']})")
    ho = report["held_out"]
    print(f"E6  {m['E6']['passed']}/{m['E6']['of']} declared paraphrases; "
          f"held out {ho['passed']}/{ho['of']} "
          f"({len(ho['wrong_frame'])} read by a wrong frame)")
    print(f"E7  explanation frames read {len(m['E7']['read_by_explanation'])}"
          f" of {m['E7']['texts_checked']} other texts; "
          f"{len(m['E7']['moved'])} changed frame")
    e8 = m["E8"]
    print(f"E8  nuclide register: {e8['ground_states']} ground states, "
          f"{e8['stable']} stable, peak {e8['peak']} {e8['peak_keV']} keV, "
          f"deuteron {e8['deuteron_keV']} keV; checks "
          + ", ".join(k for k, v in e8["checks"].items() if v))
    print(f"E9  Lean file: missing {m['E9'].get('missing')}, sorry "
          f"{m['E9'].get('sorry')}")
    print(f"E10 previously refused now answered: {m['E10']['answered']} of "
          f"{m['E10']['of']}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _primitive_degree(args) -> int:
    """Roots with no expression in radicals in a degree that is not a prime
    power, from one Frobenius element (Phase 116): the marks D1-D8 of
    ``evaluation/primitive_degree_cases.py``."""
    from .runtime import primitive_degree_report as pd
    report = pd.primitive_degree_report(battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    m = report["marks"]
    for key in ("D1", "D2"):
        for r in m[key]["rows"]:
            print(f"      {key} {'ok' if r['ok'] else 'MISSED'}  "
                  f"{r['question'].split(':', 1)[1].strip()}")
    print(f"D1  {m['D1']['passed']}/{m['D1']['of']} declared sextics (groups "
          f"PGL(2,5), PSL(2,5)) carry the new statement")
    print(f"D2  {m['D2']['passed']}/{m['D2']['of']} solvable controls carry "
          f"no radical-free statement")
    groups = m["D3"]["groups"]
    print("D3  " + "; ".join(
        f"{name}: order {g['order']}, transitive {g['transitive']}, (5, 1) "
        f"element {g['long_cycle']}, Jordan elements {len(g['jordan'])}"
        for name, g in groups.items()) +
        f"; Phase 114 silent on {m['D3']['phase_114_silent']} declared")
    if not m["D4"].get("skipped"):
        print(f"D4  soundness battery: {m['D4']['certified']} of "
              f"{m['D4']['of']} solvable polynomials certified")
        print(f"D5  reach battery: {m['D5']['certified']}/{m['D5']['of']} "
              f"Cayley sextics certified, {m['D5']['by_phase_114']} by "
              f"Phase 114")
        print(f"D6  degree gate: {m['D6']['range']}; fired on "
              f"{m['D6']['fired']} of {m['D6']['prime_power_degree_polys']} "
              f"polynomials of degree 8 or 9")
    print(f"D7  Lean {m['D7']}")
    if not m["D8"].get("skipped"):
        print(f"D8  Phase 115 report: {m['D8']['phase_115']}")
    print(f"{report['met']} of {report['of']} marks met")
    return 0


def _cubic_radical(args) -> int:
    """Cubics, nested square roots and the positive-root dual track
    (Phase 104): the marks K1-K9 declared in
    ``evaluation/cubic_radical_cases.py`` before any code."""
    from .runtime import cubic_radical_report as cr
    report = cr.cubic_radical_report(run_scripts=not args.no_scripts,
                                     battery=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key in ("K1", "K2", "K5"):
        for r in report[key]["rows"]:
            print(f"      {key} {r.get('id', '?'):<26} "
                  f"{'ok' if r.get('ok', r.get('passed')) else 'MISSED'}"
                  f"{'' if r.get('gate', True) else '  GATE FAILED'}")
    k = report
    print(f"K1  {k['K1']['passed']}/{k['K1']['of']} algebraic systems with "
          f"exactly the declared branches")
    print(f"K2  {k['K2']['passed']}/{k['K2']['of']} radical systems with "
          f"exactly the declared branches")
    print(f"K3  {k['K3']['passed']}/{k['K3']['of']} refusals by the declared "
          f"code")
    if not k["K4"].get("skipped"):
        print(f"K4  {k['K4']['verified']}/{k['K4']['answered']} scripts "
              f"verify, {k['K4']['mutants_rejected']}/{k['K4']['answered']} "
              f"mutants rejected")
    print(f"K5  {k['K5']['passed']}/{k['K5']['of']} dual-track questions")
    k6 = k["K6"]
    print(f"K6  Phase 103 mode: systems {k6['phase103_systems']}, refusals "
          f"{k6['phase103_refusals']}; branch sets kept "
          f"{k6['phase103_branch_sets_kept']}; Phase 98 questions "
          f"{k6['phase98_same']}/{k6['phase98_questions']} the same, "
          f"{k6['phase98_moved_by_convention']} moved by the convention, "
          f"{k6['phase98_moved_otherwise']} moved otherwise")
    if not k["K7"].get("skipped"):
        for seed in sorted(x for x in k["K7"] if x != "met"):
            b = k["K7"][seed]
            print(f"K7  battery {seed}: {b['answered']}/{b['systems']} "
                  f"answered, planted point in {b['planted']}, {b['wrong']} "
                  f"wrong; independent count agrees {b['independent_agree']}, "
                  f"disagrees {b['independent_disagree']}")
    if not k["K8"].get("skipped"):
        print(f"K8  {k['K8']['passed']}/{k['K8']['of']} cubics "
              f"({k['K8']['three']} with three real roots)")
    print(f"K9  Lean {k['K9']}")
    if args.explore:
        ex = cr.exploration()
        print(f"post hoc: {ex['hard_answered']}/{len(ex['hard'])} harder "
              f"systems answered, {ex['hard_verified']} verified, "
              f"{ex['hard_mutants_rejected']} mutants rejected")
        rnd = ex["random"]
        print(f"post hoc: {rnd['pairs']} random conic pairs (seed "
              f"{rnd['seed']}): {rnd['readings']}; gate failures "
              f"{rnd['gate_failed']}; independent count agrees "
              f"{rnd['independent_agree']}, disagrees "
              f"{rnd['independent_disagree']}, undecided "
              f"{rnd['independent_undecided']}")
    for key, ok in report["marks"].items():
        print(f"{key:<4} mark "
              f"{'met' if ok else ('skipped' if ok is None else 'not met')}")
    return 0


def _symbolic(args) -> int:
    """Symbolic parameters (Phase 98): the marks S1-S8 declared in
    ``studies/SYMBOLIC_PARAMETERS_STUDY.md`` before any code."""
    from .runtime import symbolic_report as sr
    report = sr.symbolic_report(run_scripts=not args.no_scripts,
                                regression=not args.quick)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    s1 = report["S1"]
    print(f"S1  class-S outside questions {s1['correct']}/{s1['of']} "
          f"answered and verified, {s1['wrong']} wrong")
    for r in s1["rows"]:
        print(f"      O{r['index']:03d} {str(r['frame']):<20} "
              f"{'ok' if r['answered'] and r['gate'] and r['fragment'] else '--'}"
              f"  {r['headline'][:90]}")
    for key in ("S2", "S3", "S4"):
        print(f"{key}  {report[key]['passed']}/{report[key]['of']} as declared")
    s5 = report["S5"]
    if not s5.get("skipped"):
        print(f"S5  mutants rejected {s5['rejected']}/{s5['mutants']}")
    s6 = report["S6"]
    if not s6.get("skipped"):
        print(f"S6  framed outside {s6['framed_ok']}/{s6['framed_of']}, "
              f"Set B {s6['set_b_audited_plus']}/{s6['set_b_of']}, new frames "
              f"read {len(s6['new_frame_reads']['read_by_new'])} of "
              f"{s6['new_frame_reads']['texts']} earlier texts; outside "
              f"classes {s6['outside_classes']}")
    s7 = report["S7"]
    print(f"S7  {s7['headline']}")
    print(f"S8  Lean {report['S8']}")
    for key, ok in report["marks"].items():
        print(f"{key:<4} mark {'met' if ok else ('skipped' if ok is None else 'not met')}")
    if args.battery:
        b = sr.random_battery(run_scripts=not args.no_scripts)
        print(f"battery (post hoc, not a mark): {b['systems']} random linear "
              f"systems, {b['nonsingular']} nonsingular, {b['answered']} "
              f"answered, {b['answered_verified']} verified, "
              f"{b['answered_singular']} singular answered, "
              f"{b['refused_nonsingular']} nonsingular refused; refusals "
              f"{b['refusal_codes']}")
    return 0


def _unpacking(args) -> int:
    """Argument unpacking and the third view on demand (Phase 97): the marks
    U1-U5 and R1-R7 declared in ``studies/UNPACKING_RESCORE_STUDY.md``
    before any code."""
    from .runtime import unpacking_report as ur
    report = ur.unpacking_report(full=not args.quick,
                                 run_scripts=not args.no_scripts)
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    u1 = report["U1"]
    print(f"U1  re-scored {u1['case']['id']}: answered "
          f"{u1['case']['answered']}  equal {u1['case'].get('equal')}  "
          f"Phase 96 cases {u1['phase96_cases']}/6  refusals "
          f"{u1['phase96_refusals']}/3")
    for key in ("U2", "U3", "U4"):
        print(f"{key}  {report[key]['passed']}/{report[key]['of']} as declared")
    u5 = report["U5"]
    print(f"U5  earlier programs {u5['programs']}  moved {u5['moved']}  "
          f"moved as declared {u5['moved_as_declared']}  battery unchanged "
          f"{u5['battery'] == u5['battery_before']}")
    b = report["before"]
    print(f"    before the round: {b['answered_before']}/{b['programs']} "
          f"answered, refusals {b['refusals_before']}")
    r1, r2, r3 = report["R1"], report["R2"], report["R3"]
    print(f"R1  on demand: reads {r1['reads']}  same as three views "
          f"{r1['same_as_three']}  third view read {r1['third_reads']}  "
          f"views read {r1['views_read']} (three views: {3 * r1['reads']})")
    print(f"R2  weight <= 3: right {r2['right']}/{r2['reads']}  third view "
          f"read {r2['third_reads']}")
    print(f"R3  weight 5: wrong {r3['wrong']}  contradicted "
          f"{r3['contradicted']} of {r3['reads']}  same as two views "
          f"{r3['same_as_two']}")
    r4, r5, r6 = report["R4"], report["R5"], report["R6"]
    print(f"R4  independent, two views: reads {r4['reads']}  resolved "
          f"{r4['resolved']}  open {r4['open']}  wrong {r4['wrong']}  live "
          f"count off prediction {r4['mismatched']}")
    print(f"R5  independent, three views: reads {r5['reads']}  resolved "
          f"{r5['resolved']}  wrong {r5['wrong']}  off prediction "
          f"{r5['mismatched']}")
    print(f"R6  independent, on demand: same as three {r6['same_as_three']}"
          f"/{r6['reads']}  third view read {r6['third_reads']}")
    r7 = report["R7"]
    print(f"R7  {r7['first_errors']} first errors x {r7['frames']} frames: "
          f"open second errors {sorted({c for r in r7['rows'] for c in r['counts']})}"
          f" (declared {r7['declared']})")
    for key, ok in report["marks"].items():
        print(f"{key:<4} mark {'met' if ok else 'not met'}")
    return 0


def _cognition(args) -> int:
    """The substrate-native cognition experiments X1-X9 and Y1-Y5, each
    against its declared pass mark."""
    from .reasoning import substrate_cognition as sc
    if getattr(args, "contract", False):
        print(json.dumps(sc.planner_default_experiment(), indent=1,
                         sort_keys=True, default=str))
        return 0
    report = sc.cognition_report()
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, default=str))
        return 0
    for key, run in report["experiments"].items():
        mark = "met" if run["passed"] else "not met"
        print(f"{key}  pass mark {mark:<8} faculty {run['faculty']:<8} "
              f"{run['pass_mark']}")
    print(f"moved: {report['moved']}")
    print(f"met but not wired: {report['met_but_unwired']}")
    return 0


# ---------------------------------------------------------------------------
#  plans
# ---------------------------------------------------------------------------

def _plans(args) -> int:
    """The typed planner on the probe and the held-out sets, both paths."""
    from .reasoning import typed_plans as tp
    if args.write:
        path = tp.write_measurements()
        print(f"wrote {path}")
        print(f"digest {tp.module_digest()}")
        return 0
    condition = tp.state()
    report = tp.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    if args.json:
        print(json.dumps({k: report[k] for k in (
            "tallies", "frozen_probe", "frozen_probe_bare", "probe_passed",
            "held_planned", "held_bare", "census", "gains",
            "stress_first_run", "wrong_total")}, indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    probe = report["frozen_probe"]
    print(f"frozen probe      {probe['correct']} correct, {probe['wrong']} "
          f"wrong, {probe['refused']} refused -- passed "
          f"{report['probe_passed']}")
    print("set                 path      correct wrong refused right-refusal")
    for name in report["sets"]:
        for path in ("bare", "planned"):
            t = report["tallies"][name][path]
            print(f"  {name:<18} {path:<8} {t['correct']:>7} {t['wrong']:>5} "
                  f"{t['refused']:>7} {t['correct-refusal']:>13}")
    print(f"gains             {report['gains']}")
    print(f"census            {report['census']}")
    print(report["verdict"])
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  scales
# ---------------------------------------------------------------------------

def _scales(args) -> int:
    """The declared conversion table: what it relates, and what it leaves
    refused."""
    from .reasoning import scale_conversion as sc
    from .runtime.session import GeometricSession
    report = sc.conversion_report(GeometricSession())
    census = report["census"]
    if args.json:
        print(json.dumps(
            {"declared_rows": report["declared_rows"],
             "quantities": report["quantities"],
             "non_unit_factors": report["non_unit_factors"],
             "offsets": report["offsets"],
             "declared": report["declared"],
             "answered": report["answered"],
             "refused": report["refused"],
             "as_declared": report["as_declared"],
             "scales": census["scales"], "pairs": census["pairs"],
             "bridged": census["bridged"], "still_refused": census["refused"],
             "ordering_as_declared": report["ordering_as_declared"],
             "extremum_as_declared": report["extremum_as_declared"]},
            indent=1, sort_keys=True))
        return 0
    print(f"declared rows         {report['declared_rows']} over "
          f"{report['quantities']} quantities "
          f"({', '.join(report['quantity_names'])})")
    print(f"factors / offsets     {report['non_unit_factors']} rows carry a "
          f"factor other than 1; {report['offsets']} carry an offset")
    print(f"declared questions    {report['declared']}")
    print(f"answered / refused    {report['answered']} / {report['refused']}")
    print(f"as declared           {report['as_declared']} of "
          f"{report['declared']}")
    print(f"census                {census['bridged']} of {census['pairs']} "
          f"pairs of the {census['scales']} numeric scales are comparable; "
          f"{census['refused']} stay refused")
    print(f"unchanged underneath  ordering "
          f"{report['ordering_as_declared']} of "
          f"{report['ordering_declared']}, extremum "
          f"{report['extremum_as_declared']} of "
          f"{report['extremum_declared']}")
    print("question                 outcome            as declared")
    for row in report["rows"]:
        print(f"  {row['key']:<24} {str(row['outcome']):<18} "
              f"{'yes' if row['as_declared'] else 'NO'}")
    print(report["caveat"])
    return 0


# ---------------------------------------------------------------------------
#  queryesc
# ---------------------------------------------------------------------------

def _queryesc(args: argparse.Namespace) -> int:
    """The escalation loop: what it costs, and what it buys."""
    if args.write:
        path = qesc.write_measurements()
        print(f"wrote {path}")
        print(f"digest {qesc.module_digest()}")
        return 0
    condition = qesc.state()
    report = qesc.current()
    if report is None:
        print(f"cache             {condition['verdict']}")
        print("nothing is reported from a cache that does not describe the "
              "sources; re-take it with --write")
        return 1
    safety = report["safety"]
    utility = report["utility"]
    if args.json:
        print(json.dumps({"cache": condition["verdict"],
                          "safety_holds": safety["holds"],
                          "cases": safety["cases"],
                          "answered_directly": safety["answered_directly"],
                          "probes": utility["probes"],
                          "resolved_above_the_first_rung":
                              list(utility["resolved_above_the_first_rung"]),
                          "certified_absences":
                              list(utility["certified_absences"])},
                         indent=1, sort_keys=True))
        return 0
    print(f"cache             {condition['verdict']}")
    print(f"gate 1 (safety)   {safety['holds']} over {safety['cases']} cases")
    print(f"gate 2 (utility)  {utility['has_an_instance']}, "
          f"{len(utility['resolved_above_the_first_rung'])} of "
          f"{utility['probes']} probes resolve above the first rung")
    for row in report["probes"]:
        outcome = (f"answered at {row['layer']}" if row["answered"]
                   else f"refused at {row['layer']}")
        print(f"  {row['query']:<44} {outcome:<20} cost {row['cost']}")
    return 0



# ---------------------------------------------------------------------------
#  review sweep
# ---------------------------------------------------------------------------

def _review(args: argparse.Namespace) -> int:
    """The register of stalled results, ranked before any is re-read."""
    report = rvs.review_sweep_report()
    if args.json:
        print(json.dumps({
            "entries": [{"key": row["key"], "verdict": row["verdict"],
                         "supported": row["supported"],
                         "document": row["document"]}
                        for row in report["entries"]],
            "recoverable": list(report["recoverable"]),
            "defects": list(report["defects"]),
            "holds": report["holds"],
        }, indent=1, sort_keys=True))
        return 0 if report["holds"] else 1
    print(f"entries           {report['count']}")
    for row in report["entries"]:
        mark = "" if row["supported"] else "  (unsupported claim)"
        print(f"  {row['key']:<26} {row['verdict']:<16}{mark}")
        print(f"    read at       {row['reading']}")
        print(f"    next          {row['next_step']}")
    print(f"re-reading        licensed for "
          f"{', '.join(report['recoverable']) or 'nothing'}")
    for defect in report["defects"]:
        print(f"  DEFECT {defect}")
    print(f"register holds    {report['holds']}")
    return 0 if report["holds"] else 1

# ---------------------------------------------------------------------------
#  planner
# ---------------------------------------------------------------------------

def _planner(args: argparse.Namespace) -> int:
    """The reverse-call planner, in the sandbox: what it answers and refuses."""
    from .sandbox import planner as pl
    report = pl.planner_report()
    promotion = report["promotion"]
    fallback = report["fallback"]
    if args.json:
        print(json.dumps({"tools": len(report["tools"]),
                          "budget": report["budget"],
                          "tasks": len(report["tasks"]),
                          "answered": report["answered"],
                          "verified": report["verified"],
                          "beyond_the_runtime":
                              list(report["answered_beyond_the_runtime"]),
                          "fallback_safety": fallback["safety_holds"],
                          "fallback_utility": fallback["utility_holds"],
                          "ready": promotion["ready"]},
                         indent=1, sort_keys=True))
        return 0
    print(f"tools             {len(report['tools'])}, "
          f"budget {report['budget']}")
    for row in report["tasks"]:
        state = (f"answered by {row['tool']}" if row["answered"]
                 else f"refused ({row['refusal_tag']})")
        print(f"  {row['task']:<38} {state:<34} cost {row['cost']:>2} "
              f"checked {row['verified']}")
    print(f"answered          {report['answered']} of "
          f"{len(report['tasks'])}, {report['verified']} checked, "
          f"{len(report['answered_beyond_the_runtime'])} beyond the runtime")
    print(f"fallback          {fallback['cases']} evaluation cases, "
          f"{fallback['planner_consulted']} offered, "
          f"{len(fallback['gained'])} gained")
    print(f"  safety gate     {fallback['safety_holds']}")
    print(f"  utility gate    {fallback['utility_holds']}")
    for name, value in promotion["checks"].items():
        print(f"  {name:<46} {value}")
    print(f"ready to promote  {promotion['ready']}")
    return 0


def _cent(args: argparse.Namespace) -> int:
    """The cent transfer compiler (added 14 November 2026).

    The compiler is a supplied system, asked through
    :mod:`glm_universal.cent_bridge` rather than imported: ``discover`` for the
    declared methods a problem statement admits, ``propose`` for reviewable
    proposals with their test handoff, ``originate`` for the D8/D9 search that
    originates transfers rather than retrieving them.
    """
    from . import cent_bridge as cb

    if not cb.available():
        print(f"cent: not in this checkout (looked in {cb.cent_directory()})")
        return 2
    try:
        if args.originate:
            payload = cb.originate(search=args.originate)
        elif args.propose:
            payload = cb.propose(args.propose, target=args.target, top=args.top)
        else:
            payload = cb.discover(args.discover)
    except (cb.CentUnavailable, cb.CentError) as exc:
        print(f"cent: {exc}")
        return 1
    if args.json:
        print(json.dumps(payload, indent=1, sort_keys=True))
        return 0
    if args.originate:
        if args.originate == "analogies":
            reviews = payload.get("reviews") or ()
            accepted = [r for r in reviews if r.get("accepted")]
            print(f"cent originate (D8): {len(accepted)} of {len(reviews)} "
                  f"declared analogies originated")
            for review in reviews:
                mark = "accepted" if review.get("accepted") else "refused "
                line = f"  {mark}  {review.get('analogy')}"
                if review.get("accepted"):
                    line += "  -> " + ", ".join(review.get("wheel_pair") or ())
                print(line)
                if review.get("reason"):
                    print(f"            {review['reason']}")
        else:
            print(f"cent originate (D9): {len(payload.get('originated') or ())} "
                  "originated interpretations over the declared wheel corpus")
            for family in payload.get("families") or ():
                print(f"  {str(family.get('family')):<14} accepted {family.get('accepted')}"
                      f"  refused {family.get('refused')}")
            print(f"  parity ok      {payload.get('parity_ok')}")
            for gap in payload.get("gaps") or ():
                print(f"  gap            {gap}")
        return 0
    if args.propose:
        print(f"cent propose {args.propose} on {args.target}: "
              f"{len(payload.get('proposals') or ())} proposal(s)")
        for proposal in payload.get("proposals") or ():
            handoff = proposal.get("handoff") or {}
            target_block = proposal.get("target") or {}
            print(f"  rank {proposal.get('rank')} "
                  f"{(proposal.get('mechanism') or {}).get('id')} "
                  f"via {(target_block.get('adapter') or {}).get('entrypoint')} "
                  f"[{handoff.get('readiness')}]")
        for gap in payload.get("gaps") or ():
            print(f"  gap  {gap}")
        return 0
    print(f"cent discover: matched {bool(payload.get('matched'))}; "
          f"{len(payload.get('methods') or ())} declared method(s)")
    goals = (payload.get("problem") or {}).get("goals") or ()
    if goals:
        print("  goals     " + ", ".join(goals))
    for method in (payload.get("methods") or ())[:8]:
        print(f"  {str(method.get('primitive')):<18} {method.get('name')}")
    for gap in payload.get("gaps") or ():
        print(f"  gap       {gap}")
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m glm_universal.tools",
        description="Study instruments of the GLM overlay.")
    sub = parser.add_subparsers(dest="command")

    address = sub.add_parser(
        "lean-address", help="Leech addresses for the Lean declarations")
    address.add_argument("--write", action="store_true",
                         help="recompute and store the address book")
    address.add_argument("--speak", metavar="NAME",
                         help="say one declaration's address in words")
    address.add_argument("--json", action="store_true")
    address.set_defaults(handler=_lean_address)

    board = sub.add_parser("pipeline", help="study to test to implemented")
    board.add_argument("--commands", action="store_true",
                       help="also print the column-3 verification commands")
    board.add_argument("--json", action="store_true")
    board.set_defaults(handler=_pipeline)

    rules = sub.add_parser("directives", help="the project directives")
    rules.add_argument("--json", action="store_true")
    rules.set_defaults(handler=_directives)

    cent = sub.add_parser(
        "cent", help="the cent transfer compiler: discover, propose, originate")
    cent_action = cent.add_mutually_exclusive_group(required=True)
    cent_action.add_argument("--discover", metavar="PROBLEM",
                             help="the declared methods a problem statement admits")
    cent_action.add_argument("--propose", metavar="OPERATION",
                             help="reviewable proposals for an operation, with their handoff")
    cent_action.add_argument("--originate", metavar="SEARCH",
                             choices=("analogies", "scale"),
                             help="the D8 (declared analogies) or D9 (wheel corpus) search")
    cent.add_argument("--target", default="glm-reference",
                      help="target profile for --propose (default: glm-reference)")
    cent.add_argument("--top", type=int, default=3,
                      help="maximum proposals for --propose (default: 3)")
    cent.add_argument("--json", action="store_true")
    cent.set_defaults(handler=_cent)

    landscape = sub.add_parser(
        "landscape", help="the pre-registered wobble landscape study")
    landscape.add_argument("--write", action="store_true",
                           help="re-take the measurement cache")
    landscape.add_argument("--json", action="store_true")
    landscape.set_defaults(handler=_landscape)

    holes = sub.add_parser(
        "deepholes", help="the pre-registered deep-hole classifier study")
    holes.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    holes.add_argument("--json", action="store_true")
    holes.set_defaults(handler=_deepholes)

    ladder = sub.add_parser(
        "escalation", help="the pre-registered deep-hole escalation ladder")
    ladder.add_argument("--write", action="store_true",
                        help="re-take the measurement cache")
    ladder.add_argument("--json", action="store_true")
    ladder.set_defaults(handler=_escalation)

    blind = sub.add_parser(
        "stray-blind",
        help="lattice item 10: the pairs a distance-only reading conflates")
    blind.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    blind.add_argument("--json", action="store_true")
    blind.set_defaults(handler=_stray_blind)

    shares = sub.add_parser(
        "share-ensemble",
        help="lattice item 6: the ladder's ensembles to 30720 starts")
    shares.add_argument("--write", action="store_true",
                        help="re-take the measurement cache")
    shares.add_argument("--jobs", type=int, default=None)
    shares.set_defaults(handler=_share_ensemble)

    separation = sub.add_parser(
        "share-separation",
        help="lattice item 6: the criterion for the share-carrying rungs")
    separation.add_argument("--json", action="store_true")
    separation.set_defaults(handler=_share_separation)

    configuration = sub.add_parser(
        "configuration-reading",
        help="lattice item 6: the configuration reading for the 28-vertex pair")
    configuration.add_argument("--json", action="store_true")
    configuration.set_defaults(handler=_configuration_reading)

    four = sub.add_parser(
        "failures", help="the four failures and the spread that gates them")
    four.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    four.add_argument("--json", action="store_true")
    four.set_defaults(handler=_failures)

    hcen = sub.add_parser(
        "hole-census", help="all 23 Niemeier types and the L5 cells")
    hcen.add_argument("--write", action="store_true",
                      help="re-take the measurement cache (long)")
    hcen.add_argument("--jobs", type=int, default=None)
    hcen.add_argument("--json", action="store_true")
    hcen.set_defaults(handler=_hole_census)

    pcen = sub.add_parser(
        "patience-census",
        help="the hole census's three uncertified centres, re-read post hoc")
    pcen.add_argument("--write", action="store_true",
                      help="re-take the measurement cache (long)")
    pcen.add_argument("--jobs", type=int, default=None)
    pcen.add_argument("--json", action="store_true")
    pcen.set_defaults(handler=_patience_census)

    prbg = sub.add_parser(
        "probe-budget",
        help="the certifying reading's stopping rule: no barren stop, a "
             "proved budget")
    prbg.add_argument("--write", action="store_true",
                      help="re-take the measurement cache (long)")
    prbg.add_argument("--jobs", type=int, default=None)
    prbg.add_argument("--json", action="store_true")
    prbg.set_defaults(handler=_probe_budget)

    opsp = sub.add_parser(
        "ops-ladder",
        help="the operations ladder and GLM-BAT: the declared battery, the "
             "marks and hypothesis H")
    opsp.add_argument("--fast", action="store_true",
                      help="skip the column-3 scripts and their mutations")
    opsp.add_argument("--agreement", action="store_true",
                      help="also run the post-hoc agreement of the two "
                           "interpreters on 300 generated programs")
    opsp.add_argument("--json", action="store_true")
    opsp.set_defaults(handler=_ops_ladder)

    inrt = sub.add_parser(
        "inert-counter",
        help="GLM-BAT's inert-variable certificate: the battery and the marks")
    inrt.add_argument("--json", action="store_true")
    inrt.set_defaults(handler=_inert_counter)

    clso = sub.add_parser(
        "counter-lasso",
        help="GLM-BAT's counter-lasso certificates: halting and "
             "non-termination past the budget; the battery and the marks")
    clso.add_argument("--json", action="store_true")
    clso.set_defaults(handler=_counter_lasso)

    cbnd = sub.add_parser(
        "constant-bound",
        help="GLM-BAT's constant bounds and repeated output: two more "
             "counter lassos; the battery and the marks")
    cbnd.add_argument("--json", action="store_true")
    cbnd.set_defaults(handler=_constant_bound)

    afo = sub.add_parser(
        "affine-output",
        help="GLM-BAT's passes that print a counter, long output in run "
             "form, and the diagnosis of a refusal; the batteries and the "
             "marks")
    afo.add_argument("--json", action="store_true")
    afo.set_defaults(handler=_affine_output)

    qla = sub.add_parser(
        "quadratic-lasso",
        help="GLM-BAT's quadratic lassos: accumulators, the first change of "
             "a quadratic comparison, and never verdicts over growing steps; "
             "the battery and the marks")
    qla.add_argument("--json", action="store_true")
    qla.set_defaults(handler=_quadratic_lasso)

    dsub = sub.add_parser(
        "designed-substrate",
        help="the owner's substrate study brought in: sender-tag and "
             "soft-certificate fork stages, designed alternatives, the "
             "negative-space floor; the marks")
    dsub.add_argument("--json", action="store_true")
    dsub.set_defaults(handler=_designed_substrate)

    ptag = sub.add_parser(
        "protected-tag",
        help="the sender tag with a code of its own and the carrier read: "
             "the tied battery, the seven-bit control, three flips past the "
             "radius, heavy corruption; the marks")
    ptag.add_argument("--json", action="store_true")
    ptag.set_defaults(handler=_protected_tag)

    stag = sub.add_parser(
        "shortest-tag",
        help="how many tag bits a tie needs: the proved floors, the "
             "constructions, the search on the gap; the marks")
    stag.add_argument("--moves", type=int, default=2_000_000)
    stag.add_argument("--json", action="store_true")
    stag.set_defaults(handler=_shortest_tag)

    ctwo = sub.add_parser(
        "connected-two",
        help="the second connected-machine round: the wiring census, the "
             "stream tools, the phrased and tool batteries; the marks")
    ctwo.add_argument("--json", action="store_true")
    ctwo.set_defaults(handler=_connected_two)

    tval = sub.add_parser(
        "tool-values",
        help="a tool's number composed by the stepwise planner; the "
             "convergent and best-approximation tools; the marks")
    tval.add_argument("--json", action="store_true")
    tval.add_argument("--no-scripts", action="store_true")
    tval.set_defaults(handler=_tool_values)

    tvrd = sub.add_parser(
        "tool-verdicts",
        help="a tool's yes/no answer as a planner step, conditionals and the "
             "unrolled search; the Farey certificate; the marks")
    tvrd.add_argument("--json", action="store_true")
    tvrd.add_argument("--no-scripts", action="store_true")
    tvrd.set_defaults(handler=_tool_verdicts)

    prc = sub.add_parser(
        "primality-certificates",
        help="the prime step past 10^12 by checked certificates (factor, "
             "Fermat witness, Pratt); the marks")
    prc.add_argument("--json", action="store_true")
    prc.add_argument("--no-scripts", action="store_true")
    prc.set_defaults(handler=_primality_certificates)

    pkc = sub.add_parser(
        "pocklington-certificates",
        help="primes whose p - 1 will not split, certified from a partial "
             "factorisation (Pocklington); the marks")
    pkc.add_argument("--json", action="store_true")
    pkc.add_argument("--no-scripts", action="store_true")
    pkc.set_defaults(handler=_pocklington_certificates)

    elc = sub.add_parser(
        "elliptic-certificates",
        help="primes neither p - 1 nor p + 1 reaches, certified by an "
             "elliptic-curve chain; the marks")
    elc.add_argument("--json", action="store_true")
    elc.add_argument("--no-scripts", action="store_true")
    elc.set_defaults(handler=_elliptic_certificates)

    cfcl = sub.add_parser(
        "configuration-classifier",
        help="the L5 answer rule over the 44 deep-hole queries")
    cfcl.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    cfcl.add_argument("--json", action="store_true")
    cfcl.set_defaults(handler=_configuration_classifier)

    frzp = sub.add_parser(
        "frozen-path",
        help="the lattice round's frozen-path comparison of the evaluation")
    frzp.add_argument("--write", action="store_true",
                      help="re-take the comparison (asks every case)")
    frzp.add_argument("--json", action="store_true")
    frzp.set_defaults(handler=_frozen_path)

    erun = sub.add_parser(
        "empty-rungs", help="the norm-2 and norm-256 rungs of the ladder")
    erun.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    erun.add_argument("--json", action="store_true")
    erun.set_defaults(handler=_empty_rungs)

    n256p = sub.add_parser(
        "norm256-hex",
        help="norm 256 and the hex colour: the candidates and the shortcut")
    n256p.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    n256p.add_argument("--json", action="store_true")
    n256p.set_defaults(handler=_norm256_hex)

    cgp = sub.add_parser(
        "cell-guard",
        help="the cell guard: ladder answers certified nearest, three sets")
    cgp.add_argument("--write", action="store_true",
                     help="re-take the measurement cache")
    cgp.add_argument("--json", action="store_true")
    cgp.set_defaults(handler=_cell_guard)

    plgp = sub.add_parser(
        "placement-guard",
        help="the placement guard: a radius read from the carriers, four sets")
    plgp.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    plgp.add_argument("--json", action="store_true")
    plgp.set_defaults(handler=_placement_guard)

    adtp = sub.add_parser(
        "address-table",
        help="the stored table the locate kind reads, and its three digests")
    adtp.add_argument("--write", action="store_true",
                      help="re-take the table")
    adtp.add_argument("--json", action="store_true")
    adtp.set_defaults(handler=_address_table)

    arsp = sub.add_parser(
        "address-read",
        help="the address read: the locate kind on six sets, the tampered "
             "tables, the questions")
    arsp.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    arsp.add_argument("--json", action="store_true")
    arsp.set_defaults(handler=_address_read)

    cjtp = sub.add_parser(
        "junction-table",
        help="the stored junction table the locate kind reads (Phase 144)")
    cjtp.add_argument("--write", action="store_true",
                      help="re-take the table")
    cjtp.add_argument("--json", action="store_true")
    cjtp.set_defaults(handler=_junction_table)

    cjsp = sub.add_parser(
        "junction-read",
        help="register junctions: the junction read on six sets, the "
             "duplicates, the declarations, the questions")
    cjsp.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    cjsp.add_argument("--json", action="store_true")
    cjsp.set_defaults(handler=_junction_read)

    tmqp = sub.add_parser(
        "timed-question",
        help="time and the question: waiting against asking on a tie "
             "(Phase 145)")
    tmqp.add_argument("--json", action="store_true")
    tmqp.set_defaults(handler=_timed_question)

    bgfp = sub.add_parser(
        "budget-guard-frozen",
        help="the frozen path and ladder audit of Phases 147-148")
    bgfp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~15 minutes)")
    bgfp.add_argument("--json", action="store_true")
    bgfp.set_defaults(handler=_budget_guard_frozen)

    hl5p = sub.add_parser(
        "hole-reports-l5",
        help="the configuration reading in the other deep-hole reports "
             "(Phase 149)")
    hl5p.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~15 minutes)")
    hl5p.add_argument("--json", action="store_true")
    hl5p.set_defaults(handler=_hole_reports_l5)

    tlfp = sub.add_parser(
        "ties-ladder-frozen",
        help="the evaluation's frozen path of Phases 150-151")
    tlfp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~15 minutes)")
    tlfp.add_argument("--json", action="store_true")
    tlfp.set_defaults(handler=_ties_ladder_frozen)

    pllp = sub.add_parser(
        "planner-ladder",
        help="the chain of the stepwise planner as a GLM-BAT program "
             "(Phase 151)")
    pllp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement")
    pllp.add_argument("--json", action="store_true")
    pllp.set_defaults(handler=_planner_ladder)

    slsp = sub.add_parser(
        "study-ledger",
        help="the study ledger: every study as one machine-readable row, "
             "and the disagreements between its sources (Phase 161)")
    slsp.add_argument("--json", action="store_true",
                      help="print the whole ledger as JSON")
    slsp.add_argument("--issues", action="store_true",
                      help="print every disagreement the ledger sees")
    slsp.add_argument("--files", action="store_true",
                      help="print the files the documents name that the "
                           "tree lacks")
    slsp.set_defaults(handler=_study_ledger)

    tmsp = sub.add_parser(
        "tool-machine",
        help="the machine works the tools out: continued fractions, "
             "nearest fractions, gate moves and the Leech kissing number "
             "computed in GLM-BAT (Phase 163)")
    tmsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement")
    tmsp.add_argument("--baseline", action="store_true",
                      help="re-take the frozen path's baseline (switch off)")
    tmsp.add_argument("--json", action="store_true")
    tmsp.set_defaults(handler=_tool_machine)

    cfsp = sub.add_parser(
        "context-frames",
        help="contextual domain frames: which energy, which oscillator, "
             "which body drives the wave (Phase 170)")
    cfsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~4 minutes)")
    cfsp.add_argument("--json", action="store_true")
    cfsp.set_defaults(handler=_context_frames)

    eusp = sub.add_parser(
        "evidence-in-use",
        help="the evidence model in use: GLM.py --result and the "
             "evaluation's replay gate (Phase 171)")
    eusp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (the evaluation, "
                           "the --result census and the replay gate)")
    eusp.add_argument("--json", action="store_true")
    eusp.set_defaults(handler=_evidence_in_use)

    emsp = sub.add_parser(
        "evidence-model",
        help="one result model for every answer: status, evidence, witness, "
             "theorems, boundary, budget, candidates, refusal (Phase 169)")
    emsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~9 minutes)")
    emsp.add_argument("--json", action="store_true")
    emsp.set_defaults(handler=_evidence_model)

    ccvp = sub.add_parser(
        "confidence-curve",
        help="the corpus confidence curve: sure, balanced and candidate modes "
             "declared on a calibration fold; definitions with a quality "
             "description (Phase 168)")
    ccvp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~5 minutes)")
    ccvp.add_argument("--json", action="store_true")
    ccvp.set_defaults(handler=_confidence_curve)

    adsp = sub.add_parser(
        "adversarial-dialogue",
        help="adversarial replies at the nearest ties: false, contradictory, "
             "stale, unanswered, malformed (Phase 167)")
    adsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~2 minutes)")
    adsp.add_argument("--json", action="store_true")
    adsp.set_defaults(handler=_adversarial_dialogue)

    rdsp = sub.add_parser(
        "resumed-dialogue",
        help="the open tie kept across turns: a reply read after unrelated "
             "turns, and the locate junctions' adversarial battery "
             "(Phase 172)")
    rdsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~3 minutes)")
    rdsp.add_argument("--json", action="store_true")
    rdsp.set_defaults(handler=_resumed_dialogue)

    sdsp = sub.add_parser(
        "stacked-dialogue",
        help="several open ties at once: a reply read against the newest "
             "open question it fits or the turn it names, closing that one "
             "only, within a window of unrelated turns (Phase 173)")
    sdsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~5 minutes)")
    sdsp.add_argument("--json", action="store_true")
    sdsp.set_defaults(handler=_stacked_dialogue)

    pksp = sub.add_parser(
        "pipeline-kit",
        help="the owner's pipeline kit in the GLM: rule induction from "
             "demonstrations with an agreement gate, over fifteen task "
             "families, against the kit as delivered and two controls "
             "(Phase 175)")
    pksp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~1 minute)")
    pksp.add_argument("--json", action="store_true")
    pksp.set_defaults(handler=_pipeline_kit)

    # Phases 176-184 (reconstructed 31 October 2026, repository check: the
    # parser blocks were lost in the October 2026 reorganisation).  One
    # block per sub-command, as everywhere else in this file, so that
    # corpus.caches can read the re-taking command off the parser.
    cisp = sub.add_parser(
        "colour-induction",
        help="tool induce on colour grids whose shape may change: "
             "parameter-free operators, two-step compositions, fitted "
             "families, the invariant reading and the span rule; tool arc "
             "on stored ARC tasks (Phase 178, part A)")
    cisp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~3 minutes)")
    cisp.add_argument("--json", action="store_true")
    cisp.set_defaults(handler=_colour_induction)

    fosp = sub.add_parser(
        "frame-operators",
        help="tool frame: frame operators read from demonstrations behind "
             "the agreement gate, and the anchor kappa (Phase 177)")
    fosp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~1 minute)")
    fosp.add_argument("--json", action="store_true")
    fosp.set_defaults(handler=_frame_operators)

    fpsp = sub.add_parser(
        "frame-plane",
        help="tool frame in 1+2 dimensions: rotations, boosts in any "
             "direction and the Thomas-Wigner rotation (Phase 178, part B)")
    fpsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~1 minute)")
    fpsp.add_argument("--json", action="store_true")
    fpsp.set_defaults(handler=_frame_plane)

    ifsp = sub.add_parser(
        "improper-frame",
        help="improper maps in tool frame: reflections and time reversal "
             "named by their component (Phase 179)")
    ifsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~2 minutes)")
    ifsp.add_argument("--json", action="store_true")
    ifsp.set_defaults(handler=_improper_frame)

    iusp = sub.add_parser(
        "improper-units",
        help="improper maps times a change of units in tool frame (Phase "
             "181)")
    iusp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~2 minutes)")
    iusp.add_argument("--json", action="store_true")
    iusp.set_defaults(handler=_improper_units)

    llsp = sub.add_parser(
        "lorentzian-lift",
        help="the Lorentzian lift of the ambiguous space: deep holes, "
             "several readings and the guarded rule (Phase 182)")
    llsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~2 minutes)")
    llsp.add_argument("--json", action="store_true")
    llsp.set_defaults(handler=_lorentzian_lift)

    lesp = sub.add_parser(
        "lorentzian-evidence",
        help="the Lorentzian evidence space: Golay and physics conditions, "
             "the settling question and the semantic precision (Phase 183)")
    lesp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~5 minutes)")
    lesp.add_argument("--json", action="store_true")
    lesp.set_defaults(handler=_lorentzian_evidence)

    lmsp = sub.add_parser(
        "lorentzian-majority",
        help="the declared majority rule against the vote and the guard "
             "(Phase 184)")
    lmsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~1 minute)")
    lmsp.add_argument("--json", action="store_true")
    lmsp.set_defaults(handler=_lorentzian_majority)

    pasp = sub.add_parser(
        "pipeline-ask",
        help="asking for the separating example when tool induce refuses "
             "an ambiguous task (Phase 176)")
    pasp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~1 minute)")
    pasp.add_argument("--json", action="store_true")
    pasp.set_defaults(handler=_pipeline_ask)

    pkcp = sub.add_parser(
        "pipeline-kit-crosscheck",
        help="the pipeline kit's late files run against the GLM: the kit's "
             "own suite and its demonstrations, computed now (Phase 176)")
    pkcp.add_argument("--json", action="store_true")
    pkcp.set_defaults(handler=_pipeline_kit_crosscheck)

    # Phase 186 (1 November 2026): the intake items absorbed where they
    # measurably help.
    icsp = sub.add_parser(
        "intake-capability",
        help="what the intake items absorbed on 1 November 2026 add on ARC, "
             "Rule 30, general reasoning, formula laws, next terms and thirty "
             "questions across five domains, with and without them (Phase 186)")
    icsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~2 minutes)")
    icsp.add_argument("--json", action="store_true")
    icsp.set_defaults(handler=_intake_capability)

    qmsp = sub.add_parser(
        "quoted-measurements",
        help="the answer censuses guarded by the stored measurements their "
             "answers quote, and the replay gate as a sign-off instrument "
             "(Phase 174)")
    qmsp.add_argument("--json", action="store_true")
    qmsp.set_defaults(handler=_quoted_measurements)

    pmsp = sub.add_parser(
        "pi-machine",
        help="the machine sums pi by Machin's formula in GLM-BAT, by rules "
             "proved in GLM.PiMachine (Phase 166)")
    pmsp.add_argument("--no-chains", action="store_true",
                      help="skip the one-step chain comparison (K1)")
    pmsp.add_argument("--json", action="store_true")
    pmsp.set_defaults(handler=_pi_machine)

    fmsp = sub.add_parser(
        "fold-machine",
        help="the machine sorts: order folds, ranks, top rows and hole "
             "bounds computed in GLM-BAT by counting (Phase 160)")
    fmsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement")
    fmsp.add_argument("--baseline", action="store_true",
                      help="re-take the frozen path's baseline (switch off)")
    fmsp.add_argument("--json", action="store_true")
    fmsp.set_defaults(handler=_fold_machine)

    crsp = sub.add_parser(
        "carried-read",
        help="the machine reads what it carries: register files, the "
             "typed planner and field reads through GLM-BAT (Phase 153)")
    crsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~20 minutes)")
    crsp.add_argument("--baseline", action="store_true",
                      help="re-take the frozen path's baseline (switches "
                           "off; ~17 minutes)")
    crsp.add_argument("--json", action="store_true")
    crsp.set_defaults(handler=_carried_read)

    ckp = sub.add_parser(
        "corpus-knowledge",
        help="the corpus as what the GLM knows: counted, not trained "
             "(Phase 154)")
    ckp.add_argument("--write", action="store_true",
                     help="re-take the stored measurement (~8 minutes)")
    ckp.add_argument("--json", action="store_true")
    ckp.set_defaults(handler=_corpus_knowledge)

    cdp = sub.add_parser(
        "corpus-definitions",
        help="the corpus's definitions graded against the held-out glossary, "
             "and a word's Leech address (Phase 155)")
    cdp.add_argument("--write", action="store_true",
                     help="re-take the stored measurement (~3 minutes)")
    cdp.add_argument("--json", action="store_true")
    cdp.set_defaults(handler=_corpus_definitions)

    frp = sub.add_parser(
        "friction",
        help="friction: the evaluation's questions moved a little, contact over "
             "the whole prompt, and the stick-slip reading (Phase 156)")
    frp.add_argument("--write", action="store_true",
                     help="re-take the corpus measurement (~2 minutes)")
    frp.add_argument("--survey", action="store_true",
                     help="with --write: re-take the survey (~25 minutes)")
    frp.add_argument("--jobs", type=int, default=8)
    frp.add_argument("--json", action="store_true")
    frp.set_defaults(handler=_friction)

    f2p = sub.add_parser(
        "friction-two",
        help="friction, the rest: did-you-mean, worn contact and the noise-set "
             "margin (Phase 157)")
    f2p.add_argument("--write", action="store_true",
                     help="re-take the corpus measurement (~3 minutes)")
    f2p.add_argument("--survey", action="store_true",
                     help="with --write: re-take the survey (~25 minutes)")
    f2p.add_argument("--jobs", type=int, default=8)
    f2p.add_argument("--json", action="store_true")
    f2p.set_defaults(handler=_friction_two)

    tfp = sub.add_parser(
        "thermo-friction",
        help="thermomechanical friction: the bimetallic governor, the "
             "thermoelectric prompt anchor and the sintered respelling "
             "(Phase 159)")
    tfp.add_argument("--write", action="store_true",
                     help="re-take the corpus measurement (~1 minute)")
    tfp.add_argument("--blind-spot", action="store_true",
                     help="ask GLM.py the survey's blind-spot question and "
                          "store the answer")
    tfp.add_argument("--frozen", metavar="PATH",
                     help="compare an evaluation report (--json output) "
                          "with the one taken before the round")
    tfp.add_argument("--json", action="store_true")
    tfp.set_defaults(handler=_thermo_friction)

    f4p = sub.add_parser(
        "friction-four",
        help="friction, the fourth pass: the attractor census over the sample "
             "frozen by address (Phase 223)")
    f4p.add_argument("--write", action="store_true",
                     help="re-take the reading (~2 minutes) and pin it to "
                          "the corpus digest it read")
    f4p.add_argument("--json", action="store_true")
    f4p.set_defaults(handler=_friction_four)

    cbp = sub.add_parser(
        "contact-basin",
        help="contact weighted by the basin: the marks G1 to G4 of "
             "FRICTION_FOUR_STUDY §8 (Phase 225)")
    cbp.add_argument("--write", action="store_true",
                     help="re-take the reading and pin it to the corpus "
                          "digest it read")
    cbp.add_argument("--json", action="store_true")
    cbp.set_defaults(handler=_contact_basin)

    stp = sub.add_parser(
        "source-tiers",
        help="corpus source tiers: every corpus experiment read on the "
             "written tier, the supplied tier and both (Phase 162)")
    stp.add_argument("--write", action="store_true",
                     help="re-take the measurement (a few minutes)")
    stp.add_argument("--json", action="store_true")
    stp.set_defaults(handler=_source_tiers)

    dtp = sub.add_parser(
        "dates",
        help="the date stamps the repository's files carry (directive D17)")
    dtp.add_argument("--json", action="store_true")
    dtp.set_defaults(handler=_dates)

    layp = sub.add_parser(
        "layout",
        help="the repository's faces, and the moves still to land (Phase 233)")
    layp.add_argument("--json", action="store_true")
    layp.set_defaults(handler=_layout)

    dmp = sub.add_parser(
        "domains",
        help="domain wheels W11-W15, their junctions and the census (Phase 157)")
    dmp.add_argument("--census", action="store_true",
                     help="take the census of the union afresh (long)")
    dmp.add_argument("--write", action="store_true",
                     help="re-take and store the census of the union (long)")
    dmp.add_argument("--json", action="store_true")
    dmp.set_defaults(handler=_domains)

    ojp = sub.add_parser(
        "oscjunction",
        help="the W9/W13 oscillator junction tried four ways (Phase 158)")
    ojp.add_argument("--write", action="store_true",
                     help="re-take and store the four censuses (long)")
    ojp.add_argument("--jobs", type=int, default=4)
    ojp.add_argument("--json", action="store_true")
    ojp.set_defaults(handler=_oscjunction)

    cap = sub.add_parser(
        "corpus-ask",
        help="one corpus reading: define, context of, like, related to, "
             "continue, spread of (Phase 154), address of (Phase 155); "
             "--mode puts the declared guard on continue and predict (Phase 207)")
    cap.add_argument("request", nargs="+")
    cap.add_argument("--mode", choices=( "plain", "balanced", "sure"), default="plain",
                     help="the confidence-curve mode of continue and predict "
                          "(default plain, the reading before Phase 207)")
    cap.set_defaults(handler=_corpus_ask)

    dgp = sub.add_parser(
        "definition-grade",
        help="a definition's grade that predicts agreement (Phase 208)")
    dgp.add_argument("--write", action="store_true",
                     help="re-take and store the measurement")
    dgp.add_argument("--json", action="store_true")
    dgp.set_defaults(handler=_definition_grade)

    sap = sub.add_parser(
        "spatial-arithmetic",
        help="the intake item's encoding, threshold and precedence (Phase 252)")
    sap.add_argument("--json", action="store_true")
    sap.set_defaults(handler=_spatial_arithmetic)
    scl = sub.add_parser("spatial-calc",
                         help="the item's calculator: an expression laid out "
                              "as shapes and read back, exactly")
    scl.add_argument("expression", help="whole numbers and + - * /")
    scl.add_argument("--json", action="store_true",
                     help="also print the terms, the layout and the read")
    scl.set_defaults(handler=_spatial_calc)
    tot = sub.add_parser("totient",
                         help="the item's totient kinetics: the sub-cycles of "
                              "an N-gon, marks first")
    tot.add_argument("--json", action="store_true",
                     help="also print every figure")
    tot.set_defaults(handler=_totient)
    lat = sub.add_parser("lattice-shortcut",
                         help="the item's Leech-lattice metric on the machine's "
                              "own Golay code, marks first")
    lat.add_argument("--json", action="store_true",
                     help="also print every figure")
    lat.set_defaults(handler=_lattice_shortcut)
    rah = sub.add_parser("residue-anchor",
                         help="the item's Hensel square anchors: a rational at "
                              "m, m^2, m^4, and the level that works")
    rah.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    rah.set_defaults(handler=_residue_anchor)
    lch = sub.add_parser("leech-class",
                         help="the item's 24-bit class map on the machine's own "
                              "Leech basis: coordinates mod 2, composed by XOR")
    lch.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    lch.set_defaults(handler=_leech_class)
    dfr = sub.add_parser("design-front",
                         help="the item's design solver: the exact Pareto front, "
                              "the lowest-cost choice, and the gap")
    dfr.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    dfr.set_defaults(handler=_design_front)
    eiv = sub.add_parser("exact-interval",
                         help="the item's certified rational enclosures: sqrt, "
                              "exp, log and pi, each proved by construction")
    eiv.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    eiv.set_defaults(handler=_exact_interval)
    dvu = sub.add_parser("device-budget",
                         help="the item's log-domain device binding: its eight "
                              "error terms, computed on the enclosures")
    dvu.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    dvu.set_defaults(handler=_device_budget)
    rau = sub.add_parser("route-assembly",
                         help="the item's route layer: exact loop, topology "
                              "audit, typed graph")
    rau.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    rau.set_defaults(handler=_route_assembly)
    mcp = sub.add_parser("machine-compose",
                         help="the item's machine template: a whole machine "
                              "around one exact route, roles executed or named")
    mcp.add_argument("--route", default="delta-sigma",
                     choices=("delta-sigma", "sqrt-log"),
                     help="which route the machine wraps")
    mcp.add_argument("--load-domain", default="analog",
                     help="the declared load boundary: analog, electrical, "
                          "mechanical, fluidics or audio")
    mcp.add_argument("--tolerance", default="1/1000",
                     help="the tolerance the core grade must meet")
    mcp.add_argument("--check", action="store_true",
                     help="measure marks MB1, MB2 and FL1 of §13")
    mcp.add_argument("--json", action="store_true",
                     help="also print the machine as JSON")
    mcp.set_defaults(handler=_machine_compose)
    mdy = sub.add_parser("machine-dynamic",
                         help="the item's time domain: the exact clocked loop "
                              "or the square-root enclosure's grade walk")
    mdy.add_argument("--route", default="loop", choices=("loop", "sqrt"),
                     help="which route's time domain to read")
    mdy.add_argument("--input", default="5/8", help="the input value")
    mdy.add_argument("--samples", type=int, default=16, help="clock ticks")
    mdy.add_argument("--limit", default="8", help="the integrator limit")
    mdy.add_argument("--tolerance", default="1/1000",
                     help="the enclosure tolerance")
    mdy.add_argument("--check", action="store_true",
                     help="measure marks MB3 to MB5 of §13")
    mdy.add_argument("--json", action="store_true",
                     help="also print the dynamic result as JSON")
    mdy.set_defaults(handler=_machine_dynamic)
    ppl = sub.add_parser("physical-plan",
                         help="the item's reference netlist and floorplan: "
                              "exact part values, a SPICE-shaped deck and "
                              "stages on a declared grid")
    ppl.add_argument("--route", default="delta-sigma",
                     choices=("delta-sigma", "sqrt-log"),
                     help="which route to emit a reference topology for")
    ppl.add_argument("--input", default="1/2", help="the declared input value")
    ppl.add_argument("--samples", type=int, default=16, help="clock ticks")
    ppl.add_argument("--precision", type=int, default=16,
                     help="the enclosure precision of the log-domain route")
    ppl.add_argument("--check", action="store_true",
                     help="measure marks PC1 to PC3 of §14")
    ppl.add_argument("--json", action="store_true",
                     help="also print the plan as JSON")
    ppl.set_defaults(handler=_physical_plan)
    fabp = sub.add_parser("fabrication-plan",
                          help="the item's declared mm geometry: land patterns, "
                               "stackup, escape/bus router, parasitics, "
                               "thermal rows and a design-rule check")
    fabp.add_argument("--route", default="delta-sigma",
                      choices=("delta-sigma", "sqrt-log"),
                      help="which route's geometry to derive")
    fabp.add_argument("--input", default="1/2",
                      help="the declared input value")
    fabp.add_argument("--check", action="store_true",
                      help="measure marks PC4 and PC5 of §14")
    fabp.add_argument("--json", action="store_true",
                      help="also print the geometry as JSON")
    fabp.set_defaults(handler=_fabrication_plan)
    dynp = sub.add_parser("dynamic-plan",
                          help="the item's continuous device models: adaptive "
                               "backward-Euler runs and the Lipschitz "
                               "certificates")
    dynp.add_argument("--route", default="sqrt-log",
                      choices=("sqrt-log", "sqrt-feedback"),
                      help="which declared dynamic row to run")
    dynp.add_argument("--input", default=None,
                      help="the declared input value (default: the row's own)")
    dynp.add_argument("--samples", type=int, default=16,
                      help="sampled steps over the declared horizon")
    dynp.add_argument("--check", action="store_true",
                      help="measure marks DY1 to DY6 of §15")
    dynp.add_argument("--json", action="store_true",
                      help="also print the run as JSON")
    dynp.set_defaults(handler=_dynamic_plan)
    axg = sub.add_parser("axiom-graph",
                         help="the item's flattened axiom graph: typed nodes, "
                              "exact exponents, declared joins and refusals")
    axg.add_argument("--quantity",
                     help="read one quantity (W1.power) instead of the graph")
    axg.add_argument("--json", action="store_true",
                     help="also print the marks and figures as JSON")
    axg.set_defaults(handler=_axiom_graph)
    dsc = sub.add_parser("discover-method",
                         help="the item's discovery front end: a problem, then "
                              "candidates from this tree's own inventory")
    dsc.add_argument("text", nargs="?", default="",
                     help="the problem statement (omit it with --check)")
    dsc.add_argument("--domain", help="the domain the problem names")
    dsc.add_argument("--limit", type=int, default=20,
                     help="how many candidates to return (default 20)")
    dsc.add_argument("--check", action="store_true",
                     help="measure mark AC5 of §12 instead of a problem")
    dsc.add_argument("--json", action="store_true",
                     help="also print the reading as JSON")
    dsc.set_defaults(handler=_discover_method)
    idep = sub.add_parser("item-depth",
                          help="D23: every folder of every item with folders, "
                               "and the verdict on it")
    idep.add_argument("--json", action="store_true",
                      help="also print every row")
    idep.add_argument("--all", action="store_true",
                      help="also list the older items, below the cut-off")
    idep.set_defaults(handler=_item_depth)

    idp = sub.add_parser(
        "idle",
        help="the parts of the machine nothing runs (Phase 250)")
    idp.add_argument("--json", action="store_true")
    idp.set_defaults(handler=_idle)

    rgbsp = sub.add_parser(
        "rgb-space",
        help="the RGB study's space on the GLM's 24-bit objects (Phase 211)")
    rgbsp.add_argument("--write", action="store_true",
                       help="re-take and store the measurement (~40 s)")
    rgbsp.add_argument("--json", action="store_true")
    rgbsp.set_defaults(handler=_rgb_space)

    wcp = sub.add_parser(
        "word-certificate",
        help="every word of the address book, certified (Phase 214)")
    wcp.add_argument("--write", action="store_true",
                     help="re-take and store the measurement (~30 minutes)")
    wcp.add_argument("--json", action="store_true")
    wcp.set_defaults(handler=_word_certificate)

    srp = sub.add_parser(
        "spatial-read",
        help="a word's place, bearing and tie on the address space (Phase 215)")
    srp.add_argument("--write", action="store_true",
                     help="re-take and store the census (~20 minutes)")
    srp.add_argument("--json", action="store_true")
    srp.set_defaults(handler=_spatial_read)

    rpp = sub.add_parser(
        "read-perspective",
        help="one declared read perspective on the corpus's address stream "
             "(Phase 217)")
    rpp.add_argument("--write", action="store_true",
                     help="re-take and store the measurement")
    rpp.add_argument("--json", action="store_true")
    rpp.set_defaults(handler=_read_perspective)

    nqsp = sub.add_parser(
        "nearest-question",
        help="the question at the nearest ties (Phase 150)")
    nqsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~10 minutes)")
    nqsp.add_argument("--json", action="store_true")
    nqsp.set_defaults(handler=_nearest_question)

    l5fp = sub.add_parser(
        "l5-first-budget",
        help="the configuration reading L5 at 240 starts (Phase 152)")
    l5fp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement")
    l5fp.add_argument("--jobs", type=int, default=4)
    l5fp.add_argument("--json", action="store_true")
    l5fp.set_defaults(handler=_l5_first_budget)

    brsp = sub.add_parser(
        "budget-reading",
        help="the budget rule in the answering path: no barren stop, 1056 "
             "starts (Phase 147)")
    brsp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~10 minutes)")
    brsp.add_argument("--jobs", type=int, default=8)
    brsp.add_argument("--json", action="store_true")
    brsp.set_defaults(handler=_budget_reading)

    nasp = sub.add_parser(
        "nearest-address",
        help="the guarded read in the nearest kind: a point no register "
             "holds, ranked and certified (Phase 148)")
    nasp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement")
    nasp.add_argument("--jobs", type=int, default=6)
    nasp.add_argument("--json", action="store_true")
    nasp.set_defaults(handler=_nearest_address)

    anqp = sub.add_parser(
        "answering-question",
        help="the question in the answering path: a junction answer ends "
             "with its question, a reply is the next turn (Phase 146)")
    anqp.add_argument("--write", action="store_true",
                      help="re-take the stored measurement (~20 minutes)")
    anqp.add_argument("--json", action="store_true")
    anqp.set_defaults(handler=_answering_question)

    tmap = sub.add_parser(
        "timed-ask",
        help="hold one tie open and resolve it by asking: 'locate ...' or "
             "'fork i' (Phase 145)")
    tmap.add_argument("tie", help="'locate albedo', 'fork 0', ...")
    tmap.add_argument("--truth", default=None,
                      help="what is meant (the developer as informant)")
    tmap.add_argument("--interactive", action="store_true",
                      help="answer the questions at the terminal")
    tmap.add_argument("--confirm", action="store_true",
                      help="put one confirming question after resolving")
    tmap.add_argument("--json", action="store_true")
    tmap.set_defaults(handler=_timed_ask)

    cumul = sub.add_parser(
        "cumulativity", help="the refinement check every layer family passes")
    cumul.add_argument("--json", action="store_true")
    cumul.set_defaults(handler=_cumulativity)

    rungs = sub.add_parser(
        "ladder", help="the construction ladder and the middle-out escalation")
    rungs.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    rungs.add_argument("--json", action="store_true")
    rungs.set_defaults(handler=_ladder)

    norms = sub.add_parser(
        "normladder",
        help="the power-of-two norm family and the escalation over it")
    norms.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    norms.add_argument("--json", action="store_true")
    norms.set_defaults(handler=_normladder)

    ops = sub.add_parser(
        "operations", help="escalation applied to operations other than "
                           "retrieval")
    ops.add_argument("--write", action="store_true",
                     help="re-take the measurement cache")
    ops.add_argument("--json", action="store_true")
    ops.set_defaults(handler=_operations)

    second = sub.add_parser(
        "second-reading",
        help="a second reading required to agree before an operation answers")
    second.add_argument("--write", action="store_true",
                        help="re-take the measurement cache")
    second.add_argument("--json", action="store_true")
    second.set_defaults(handler=_second_reading)

    block = sub.add_parser(
        "blockers", help="what is between this system and fuller reasoning")
    block.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    block.add_argument("--json", action="store_true")
    block.set_defaults(handler=_blockers)

    oracle = sub.add_parser(
        "oracle",
        help="the probe questions hand-translated into the query grammar")
    oracle.add_argument("--json", action="store_true")
    oracle.set_defaults(handler=_oracle)

    surface = sub.add_parser(
        "fieldsurface",
        help="what the field surface answers of the ten held and unreachable")
    surface.add_argument("--json", action="store_true")
    surface.set_defaults(handler=_fieldsurface)

    ordering = sub.add_parser(
        "ordering",
        help="one coordinate read off two rows and ordered, or refused")
    ordering.add_argument("--json", action="store_true")
    ordering.set_defaults(handler=_ordering)

    extremum = sub.add_parser(
        "extremum",
        help="one coordinate folded over every row of one table, or refused")
    extremum.add_argument("--json", action="store_true")
    extremum.set_defaults(handler=_extremum)

    engineering = sub.add_parser(
        "engineering",
        help="formula wheels, Smith chart, analogies, delta-sigma and the "
             "engineering questions")
    engineering.add_argument("--json", action="store_true")
    engineering.set_defaults(handler=_engineering)

    memory = sub.add_parser(
        "hidden-memory",
        help="the hidden-memory benchmark: its verification, the questions the "
             "frame answers, and the measurement")
    memory.add_argument("--verify-only", action="store_true",
                        help="skip the measurement and its ablations (about "
                             "50 s)")
    memory.add_argument("--json", action="store_true")
    memory.set_defaults(handler=_hidden_memory)

    ladder_line = sub.add_parser(
        "nowmoment-ladder",
        help="the supplied ladder's rule against its own table: five rungs, six "
             "rows, and the rate the rule gives")
    ladder_line.add_argument("--json", action="store_true")
    ladder_line.set_defaults(handler=_nowmoment_ladder)

    escalation_line = sub.add_parser(
        "nowmoment-escalation",
        help="the supplied V4 Phase 2 escalation read exactly: the deep-hole tie, "
             "the 32D/48D lattices, the code facts and the missing map")
    escalation_line.add_argument("--json", action="store_true")
    escalation_line.set_defaults(handler=_nowmoment_escalation)

    query_line = sub.add_parser(
        "nowmoment-query",
        help="the supplied V4 Phase 1 query loop over the package's own "
             "carriers: the six rows, the loop's rung trace and the nonsense "
             "control, marks Q1-Q8 first")
    query_line.add_argument("what", nargs="*", default=[],
                            help="a carrier (chemistry:Si, 'hex 0xBB67AE', 24 "
                                 "comma-separated coordinates), a topic (rows, "
                                 "questions, nonsense, clean) or nothing")
    query_line.add_argument("--json", action="store_true")
    query_line.set_defaults(handler=_nowmoment_query)

    round_line = sub.add_parser(
        "leech-round",
        help="the supplied leechlean round folder 2_LEECHLEAN_STUDY audited "
             "against the tree: folder, port, Lean half, logs and record, "
             "stored report and questions, marks R1-R8 first")
    round_line.add_argument("what", nargs="*", default=[],
                            help="a topic (files, port, lean, report, "
                                 "questions) or nothing")
    round_line.add_argument("--json", action="store_true")
    round_line.set_defaults(handler=_leech_round)

    request_line = sub.add_parser(
        "dimensions-request",
        help="the supplied dimensions_aristotle RequestProject Lean folder "
             "read against the tree: static Lean audit, docstring claims, "
             "tree overlap, exact numbers and placement, marks R1-R8 first")
    request_line.add_argument("what", nargs="*", default=[],
                              help="a topic (files, lean, claims, numbers, "
                                   "place) or nothing")
    request_line.add_argument("--json", action="store_true")
    request_line.set_defaults(handler=_dimensions_request)

    longer_line = sub.add_parser(
        "hidden-memory-longer",
        help="the hidden-memory benchmark on WALK = 5 and WALK = 6 and the "
             "14-bit second-order register at WALK = 4")
    longer_line.add_argument("--json", action="store_true")
    longer_line.set_defaults(handler=_hidden_memory_longer)

    gaps_line = sub.add_parser(
        "compile-gaps",
        help="why the cent compile certificate is partial on the square-root "
             "formula: stages, boundaries and the compiler's own transfer "
             "probes")
    gaps_line.add_argument("--json", action="store_true")
    gaps_line.set_defaults(handler=_compile_gaps)

    folders_line = sub.add_parser(
        "compile-folders",
        help="the cent compiler's three unread folders: patches, refutation "
             "ledger and capability registry")
    folders_line.add_argument("--json", action="store_true")
    folders_line.set_defaults(handler=_compile_folders)

    scale_line = sub.add_parser(
        "compile-scale",
        help="the cent compiler's derived scale route: fixed-factor "
             "multiplication without a manual contract")
    scale_line.add_argument("--json", action="store_true")
    scale_line.set_defaults(handler=_compile_scale)

    sqrt_line = sub.add_parser(
        "compile-sqrt",
        help="the cent compiler's passing sqrt adapter and unwired compile "
             "stage, side by side with the derived scale route and handoff")
    sqrt_line.add_argument("--json", action="store_true")
    sqrt_line.set_defaults(handler=_compile_sqrt)

    ghost_line = sub.add_parser(
        "ghost-census",
        help="the NOISE=0 census on the MOG: 8^6 vectors, the codewords inside "
             "them, the ghosts, and the octads (about 6 s)")
    ghost_line.add_argument("--json", action="store_true")
    ghost_line.set_defaults(handler=_ghost_census)

    mac_line = sub.add_parser(
        "macwilliams",
        help="the MacWilliams fixed points of the Golay and GF(4) hexacode "
             "weight enumerators, coefficient-wise, with the item's failed "
             "binary call and the weight scaling")
    mac_line.add_argument("--json", action="store_true")
    mac_line.set_defaults(handler=_macwilliams)

    hodge_line = sub.add_parser(
        "hodge-audit",
        help="the Hodge folder's finite claims audited exactly on the tree's "
             "Golay code: the ring, octads, balanced pattern, covering radius, "
             "alignment, ladder and codeword energy")
    hodge_line.add_argument("--json", action="store_true")
    hodge_line.set_defaults(handler=_hodge_audit)

    folder_line = sub.add_parser(
        "catenary-folder-one",
        help="the supplied Catenary-Hodge folder 01 audited exactly: ladder "
             "enumerators and closure, ternary Golay, Gray map, projections, "
             "energy, capstone, census cross-check and refused fits (about 18 s)")
    folder_line.add_argument("--json", action="store_true")
    folder_line.set_defaults(handler=_catenary_folder_one)

    bridge_line = sub.add_parser(
        "leech-bridge",
        help="the supplied leechlean 3_leech_bridge folder audited exactly: "
             "39,992-part codebook, 442-file move corpus, 63,257 class words "
             "with rank 24, type census, exact move statistics and refused "
             "float/SVD/KD-tree/random claims (about 7 s)")
    bridge_line.add_argument("--json", action="store_true")
    bridge_line.set_defaults(handler=_leech_bridge)

    design_line = sub.add_parser(
        "design-track",
        help="the supplied dimensions_aristotle design-track folder audited "
             "exactly: cyclic Golay, cosets and sextets, clarification arms, "
             "head-to-head protocols, stored records and errata, refused "
             "stored geometry and clocks (about 1 s)")
    design_line.add_argument("--json", action="store_true")
    design_line.set_defaults(handler=_design_track)

    wobble_line = sub.add_parser(
        "exact-wobble",
        help="the supplied wobble Exact Integer Wobble folder audited "
             "exactly: exact integer entries, extended mantissa/harmony/"
             "Cesaro/Golay/prime records, awareness projections, Protocol I "
             "and exact sequence samples, float and optical claims refused")
    wobble_line.add_argument("--json", action="store_true")
    wobble_line.set_defaults(handler=_exact_wobble)

    radix_line = sub.add_parser(
        "radix-grid",
        help="the supplied exact_arithmetic_study radix_grid_pure_int "
             "folder audited exactly: all 65,536 base-10 cells re-derived, "
             "CSV/HTML/XLSX colours checked cell for cell, with PNG, "
             "formatting, entropy wording and squares packing refused")
    radix_line.add_argument("--json", action="store_true")
    radix_line.set_defaults(handler=_radix_grid)

    exact_visibility_line = sub.add_parser(
        "exact-visibility",
        help="the supplied exact_arithmetic_study folder audited exactly: "
             "the 15-case exact branch over four archives, 67,500 run CSV "
             "rows, cap/round-trip/JS/Henon controls and finite defects, "
             "with float and empirical claims refused")
    exact_visibility_line.add_argument("--json", action="store_true")
    exact_visibility_line.set_defaults(handler=_exact_visibility)

    rgb_scripts_line = sub.add_parser(
        "rgb-scripts",
        help="the supplied rgb_study scripts folder audited exactly: exact "
             "RGB core, oracle and certificate, query variants, sparse index, "
             "byte equations, use gate and compact schema, finite defects, "
             "with PIL/runtime/external-data claims refused")
    rgb_scripts_line.add_argument("--json", action="store_true")
    rgb_scripts_line.set_defaults(handler=_rgb_scripts)

    rgb_working_line = sub.add_parser(
        "rgb-working",
        help="the supplied rgb_study working folder audited exactly as stored "
             "records, or one declared topic answered from those records: "
             "step41, step42, step43, step44, topk, memory, adaptive, review, "
             "steps32_40, certificate, rewire, documents; 112 JSON artifacts, "
             "portable rewiring, repaired certificate and document repairs, "
             "with timing/benchmark claims refused")
    rgb_working_line.add_argument("topic", nargs="?",
                                  help="one declared stored-result topic")
    rgb_working_line.add_argument("--json", action="store_true")
    rgb_working_line.set_defaults(handler=_rgb_working)

    cohn_line = sub.add_parser(
        "cohn-elkies",
        help="the phantom-hunt folder's five stored rational Cohn-Elkies "
             "certificates verified exactly: the Laguerre identity, double "
             "roots and half-line signs, bound squares and 40-digit decimals, "
             "the parity law, the E8 shells and the controls (about 3.5 s)")
    cohn_line.add_argument("--json", action="store_true")
    cohn_line.set_defaults(handler=_cohn_elkies)

    ext_line = sub.add_parser(
        "extension-family",
        help="the explorations folder's 4096 one-bit extensions of G23 audited "
             "exactly: minimum distance 7 or 8, covering radius at most 4, the "
             "stored table reproduced row for row, the silent formula 35 times "
             "the weight-7 count, and the four stored annealing codes (about 4 s)")
    ext_line.add_argument("--json", action="store_true")
    ext_line.set_defaults(handler=_extension_family)

    sortie_line = sub.add_parser(
        "sortie-six",
        help="the sortie-6 package folder audited exactly: checksums and import "
             "gap, Gate M to order 30 with 759 octads, four exact rational "
             "certificates, the 10-row ledger and run log, the quadratic-field "
             "certifier gap, the twin-root demonstration and controls "
             "(about 2.5 s)")
    sortie_line.add_argument("--json", action="store_true")
    sortie_line.set_defaults(handler=_sortie_six)

    s5_line = sub.add_parser(
        "sortie-five",
        help="the fifth-sortie folder audited exactly: stale consolidated "
             "manifest and import gap, Laguerre zero-padding control, fast "
             "condition rows, Bareiss equals rational elimination, the 14x14 "
             "even-sector determinant, the m=33 ray and sign obstruction, the "
             "parity law, the 13-row ledger, the E8/A2/D4 shells and five "
             "refused perturbations (about 2 s)")
    s5_line.add_argument("--json", action="store_true")
    s5_line.set_defaults(handler=_sortie_five)

    s3_line = sub.add_parser(
        "sortie-three",
        help="the third-sortie package audited exactly: 74 files and full "
             "checksums, five sortie-3 modules against nine carried files, W2 "
             "source claims, 24 exact certificates with the R_d3_m11 tag "
             "collision, 76 ledger rows, 17 frontier rows and a stale "
             "comparison table, gate logs and five refused perturbations "
             "(about 47 s)")
    s3_line.add_argument("--json", action="store_true")
    s3_line.set_defaults(handler=_sortie_three)

    ls_line = sub.add_parser(
        "lattice-studies",
        help="the lattice-studies package audited exactly: 598 files and "
             "duplicate map, nested archive copies, rebuilt GLM substrate "
             "tables, sender tag and soft certificate, static Lean index, "
             "design tables and logs, 115-file source scan and five refused "
             "perturbations (about 1 s)")
    ls_line.add_argument("--json", action="store_true")
    ls_line.set_defaults(handler=_lattice_studies)

    le_line = sub.add_parser(
        "leech-engine",
        help="the supplied leechlean engine folder audited exactly: 14 Python "
             "files scanned, codebook, cosets, experiment arithmetic, graph, "
             "correction identities, refusals and perturbations (about 4 s)")
    le_line.add_argument("what", nargs="?",
                         help="engine, codebook, cosets, experiments, graph, "
                              "correction or refusals")
    le_line.add_argument("--json", action="store_true")
    le_line.set_defaults(handler=_leech_engine)

    la_line = sub.add_parser(
        "leech-ablation",
        help="the pre-registered leechlean held-out next-part diagnostic: "
             "plain text, 24 integer features, current Leech codebook, "
             "current class words, unique 24-bit class assignment and "
             "random-class control, with exact counts and marks B1-B8")
    la_line.add_argument("what", nargs="?", default="",
                         help="diagnostic, schemes, result or refusals")
    la_line.add_argument("--json", action="store_true")
    la_line.set_defaults(handler=_leech_ablation)

    ld_line = sub.add_parser(
        "leech-demo",
        help="the supplied leechlean demo folder audited exactly: 10 files, "
             "sample encode/decode, correction arithmetic, stitching "
             "classification, directed moves, proof journey, refusals and six "
             "perturbations (about 3 s)")
    ld_line.add_argument("what", nargs="?", default="",
                         help="demo, folder, sample, correction, stitching, "
                              "moves, journey or refusals")
    ld_line.add_argument("--json", action="store_true")
    ld_line.set_defaults(handler=_leech_demo)

    dc_line = sub.add_parser(
        "dimensions-consolidated",
        help="the consolidated dimensions package audited exactly: 199 files "
             "with manifest/checksum defects, 21 Python files scanned, 140 "
             "exact certificates, two ledgers, tables, gates, TeX source, "
             "cross-folder copies and refused perturbations (about 80 s)")
    dc_line.add_argument("what", nargs="?",
                         help="folder, certs, ledger, tables, source, docs or "
                              "shared")
    dc_line.add_argument("--json", action="store_true")
    dc_line.set_defaults(handler=_dimensions_consolidated)

    s4_line = sub.add_parser(
        "sortie-four",
        help="the fourth-sortie folder audited exactly: 53 files and 49-entry "
             "manifest, eight sortie-4 modules against fourteen carried shells, "
             "exact interval and simplex controls, the doctrine scan, six exact "
             "certificates, the 18-row ledger and gates, the Golay exhaustive "
             "audit and five refused perturbations (about 4 s)")
    s4_line.add_argument("--json", action="store_true")
    s4_line.set_defaults(handler=_sortie_four)

    lexicon_line = sub.add_parser(
        "ubp-lexicon",
        help="the two UBP knowledge bases folded as one exact table: the census, "
             "the grade and the rank agreement")
    lexicon_line.add_argument("--json", action="store_true")
    lexicon_line.set_defaults(handler=_ubp_lexicon)

    lean_parts_line = sub.add_parser(
        "lean-parts",
        help="the supplied leechlean part lexer and address book: the Lean "
             "round trip, the distinct Leech addresses and the permuted "
             "control, marks first (about 12 s)")
    lean_parts_line.add_argument("--part", default="",
                                 help="one part key to look up in the codebook")
    lean_parts_line.add_argument("--json", action="store_true")
    lean_parts_line.set_defaults(handler=_lean_parts)

    speech = sub.add_parser(
        "python-speech",
        help="the GLM speaking Python: exact evaluation, named refusals and "
             "Three Column payloads, against the declared pass marks")
    speech.add_argument("--json", action="store_true")
    speech.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts")
    speech.set_defaults(handler=_python_speech)

    connected = sub.add_parser(
        "connected",
        help="the connected machine: one question path to every surface, "
             "the eight unreached modules as tools, and derivation across "
             "a declared union of formula wheels")
    connected.add_argument("--json", action="store_true")
    connected.add_argument("--quick", action="store_true",
                           help="skip the union census (minutes of exact "
                                "linear algebra)")
    connected.set_defaults(handler=_connected)

    rev = sub.add_parser(
        "reverse-tct",
        help="reverse Three Column Thinking: the language column generated "
             "from the mathematics, against the declared pass marks")
    rev.add_argument("--json", action="store_true")
    rev.add_argument("--quick", action="store_true",
                     help="skip the column-3 scripts and the control")
    rev.add_argument("--two", action="store_true",
                     help="round two (Phase 68): the widened fragment, "
                          "disjunction and the planner relay")
    rev.add_argument("--three", action="store_true",
                     help="round three (Phase 69): the integer sort, with "
                          "floor quotient and remainder split into residue "
                          "cases")
    rev.set_defaults(handler=_reverse_tct)

    parity = sub.add_parser(
        "native-parity",
        help="where a standard method ties or narrowly beats a native one: "
             "the ledger, and the refined native methods against the marks")
    parity.add_argument("--json", action="store_true")
    parity.add_argument("--write", action="store_true",
                        help="re-take the measurements and store them beside "
                             "their digest")
    parity.add_argument("--live", action="store_true",
                        help="measure now instead of reading the stored "
                             "measurements")
    parity.set_defaults(handler=_native_parity)

    words = sub.add_parser(
        "native-words",
        help="word overlap computed on Golay words of the tokens, against "
             "the marks of the native-words study")
    words.add_argument("--json", action="store_true")
    words.add_argument("--write", action="store_true",
                       help="re-take the measurements and store them beside "
                            "their digest")
    words.add_argument("--live", action="store_true",
                       help="measure now instead of reading the stored "
                            "measurements")
    words.set_defaults(handler=_native_words)

    resample = sub.add_parser(
        "corpus-resample",
        help="the declared resampling of the Lean-corpus retrieval figures: "
             "every sub-corpus that drops one file and every stride offset")
    resample.add_argument("--json", action="store_true")
    resample.add_argument("--write", action="store_true",
                          help="re-take the measurements and store them "
                               "beside their digest")
    resample.add_argument("--parts", default="",
                          help="with --write, take one piece instead of the "
                               "whole measurement: `census` takes the next "
                               "slice of the two-hour census (repeatable)")
    resample.add_argument("--rows", type=int, default=None,
                          help="with --write --parts census, how many queries "
                               "one slice holds (default 1,200; the store "
                               "keeps the size it was started at)")
    resample.add_argument("--live", action="store_true",
                          help="measure now instead of reading the stored "
                               "measurements")
    resample.set_defaults(handler=_corpus_resample)

    astx = sub.add_parser(
        "ast-index",
        help="the AST address as a retrieval key: where a structurally equal "
             "expression is computed, in the live code and the archive "
             "(Phase 105)")
    astx.add_argument("--json", action="store_true")
    astx.add_argument("--freeze", action="store_true",
                      help="take the snapshot of the two corpora (once)")
    astx.add_argument("--write", action="store_true",
                      help="re-take the measurement from the snapshot and "
                           "store it beside its digest")
    astx.add_argument("--live", action="store_true",
                      help="measure now instead of reading the stored "
                           "measurement")
    astx.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts and mutants")
    astx.add_argument("--ask", metavar="QUESTION", default=None,
                      help="ask the operation one question")
    astx.set_defaults(handler=_ast_index)

    tree = sub.add_parser(
        "document-tree",
        help="the document tree as a third native book for the documents, "
             "measured on a frozen copy of the corpus (Phase 102)")
    tree.add_argument("--json", action="store_true")
    tree.add_argument("--freeze", action="store_true",
                      help="take the snapshot of the written corpus (once)")
    tree.add_argument("--write", action="store_true",
                      help="re-take the measurement from the snapshot and "
                           "store it beside its digest")
    tree.add_argument("--live", action="store_true",
                      help="measure now instead of reading the stored "
                           "measurement")
    tree.set_defaults(handler=_document_tree)

    scope = sub.add_parser(
        "citation-scope",
        help="citations read in Lean's scope: both readers against the "
             "elaborator, the type-word repair, and the retrieval figures "
             "re-taken beside the legacy record")
    scope.add_argument("--json", action="store_true")
    scope.add_argument("--write", action="store_true",
                       help="re-take the measurement and store it beside "
                            "its digest")
    scope.add_argument("--reference", action="store_true",
                       help="re-take the elaborator's citation graph first "
                            "(needs the compiled library)")
    scope.add_argument("--live", action="store_true",
                       help="measure now instead of reading the stored "
                            "measurement")
    scope.set_defaults(handler=_citation_scope)

    dependency = sub.add_parser(
        "dependency",
        help="what a Lean result rests on: the declared dependency "
             "questions, their gates and mutations, and the refusals")
    dependency.add_argument("--json", action="store_true")
    dependency.set_defaults(handler=_dependency)

    laws = sub.add_parser(
        "law-register",
        help="the 65 retained UBP laws re-graded through the GLM, against the "
             "marks of the law-register study")
    laws.add_argument("--json", action="store_true")
    laws.add_argument("--law", default="", help="one law id: its verdict")
    laws.set_defaults(handler=_law_register)

    absorbed = sub.add_parser(
        "law-absorption",
        help="the 65 retained UBP laws, one fate each: absorbed as computed "
             "substrate facts, already GLM, retested, or retired")
    absorbed.add_argument("--json", action="store_true")
    absorbed.add_argument("--law", default="", help="one law id: its fate")
    absorbed.set_defaults(handler=_law_absorption)

    confident = sub.add_parser(
        "decoder-confidence",
        help="the probability that a decoding, a resolved fork or a second "
             "reading is the codeword sent, against the marks of the study")
    confident.add_argument("--json", action="store_true")
    confident.add_argument("--quick", action="store_true",
                           help="sample the context stage and the brute "
                                "checks")
    confident.set_defaults(handler=_decoder_confidence)

    floor = sub.add_parser(
        "confidence-floor",
        help="a grid of confidence floors hunted over the exact channel "
             "census, and the graded answer, against the marks of the study")
    floor.add_argument("--json", action="store_true")
    floor.set_defaults(handler=_confidence_floor)

    pair = sub.add_parser(
        "agree-channel",
        help="the second reading's exact channel census over every pair of "
             "reads, and agree in the confidence-floor hunt, against the "
             "marks of the study")
    pair.add_argument("--json", action="store_true")
    pair.set_defaults(handler=_agree_channel)

    soft = sub.add_parser(
        "rate-posterior",
        help="the bit-flip rate estimated from the reads: an exact posterior "
             "over a declared grid, the soft reading, and its operating "
             "characteristics, against the marks of the study")
    soft.add_argument("--json", action="store_true")
    soft.add_argument("--repairs", action="store_true",
                      help="measure the declared fixed-rate repairs instead "
                           "(Phase 86, about two minutes)")
    soft.set_defaults(handler=_rate_posterior)

    matrix = sub.add_parser(
        "contract-matrix",
        help="candidate P's two contract changes tested four ways: control, "
             "upper-credible rule, session-marginal confidence, both "
             "(Phase 89, about two minutes)")
    matrix.add_argument("--json", action="store_true")
    matrix.set_defaults(handler=_contract_matrix)

    qsb = sub.add_parser(
        "question-set-b",
        help="the two outside question sets through the router: Set B "
             "scored, Outside O1's Capability Failure Matrix, candidate P on "
             "the framed questions (Phase 89, about two minutes)")
    qsb.add_argument("--json", action="store_true")
    qsb.add_argument("--no-variants", action="store_true")
    qsb.set_defaults(handler=_question_set_b)

    triage = sub.add_parser(
        "law-triage",
        help="the 106 unresolved knowledge-base laws, one fate each under "
             "the service rule of the study")
    triage.add_argument("--json", action="store_true")
    triage.add_argument("--law", help="print one law's fate and reason")
    triage.set_defaults(handler=_law_triage)

    omega = sub.add_parser(
        "integer-decision",
        help="the complete integer decision (the Omega test) behind "
             "INTEGER_UNDECIDED, against the marks of the study")
    omega.add_argument("--json", action="store_true")
    omega.add_argument("--quick", action="store_true",
                       help="skip the declared battery (mark Z3)")
    omega.set_defaults(handler=_integer_decision)

    held = sub.add_parser(
        "held-precision",
        help="a register value's stated precision carried through a "
             "stepwise derivation, against the marks of the study")
    held.add_argument("--json", action="store_true")
    held.set_defaults(handler=_held_precision)

    steps = sub.add_parser(
        "stepwise",
        help="the stepwise planner: the planner as the executive of a "
             "chain of steps, against the marks of the stepwise study")
    steps.add_argument("--json", action="store_true")
    steps.add_argument("--no-scripts", action="store_true",
                       help="skip running the column-3 scripts (mark S5)")
    steps.set_defaults(handler=_stepwise)

    steps2 = sub.add_parser(
        "stepwise-two",
        help="the stepwise planner, round two: how many more, parity, "
             "averages, givens with units and register values in the "
             "wheels, against the marks of the round-two study")
    steps2.add_argument("--json", action="store_true")
    steps2.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts (mark T5)")
    steps2.set_defaults(handler=_stepwise_two)

    steps3 = sub.add_parser(
        "stepwise-three",
        help="the stepwise planner, round three: declared comparatives, "
             "further count nouns, tera and pico, and folds over a column, "
             "against the marks of the round-three study")
    steps3.add_argument("--json", action="store_true")
    steps3.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts (mark V6)")
    steps3.set_defaults(handler=_stepwise_three)

    steps4 = sub.add_parser(
        "stepwise-four",
        help="the stepwise planner, round four: the median, the ends and the "
             "rank of a column, bounded where it has holes, and the "
             "present-rows question, against the marks of the hole-folds "
             "study")
    steps4.add_argument("--json", action="store_true")
    steps4.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts (mark H6)")
    steps4.set_defaults(handler=_stepwise_four)

    steps5 = sub.add_parser(
        "stepwise-five",
        help="the stepwise planner, round five: fold frames generated from "
             "a declaration, and order statistics, superlatives, bounds, "
             "classes, prefixes and molecule comparatives as entries in it, "
             "against the marks of the declared-frames study")
    steps5.add_argument("--json", action="store_true")
    steps5.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts (mark D7)")
    steps5.set_defaults(handler=_stepwise_five)

    kinds = sub.add_parser(
        "measurands",
        help="kinds of quantity: special units kept to their kind, "
             "temperatures read as a level or a difference, and the SI's "
             "defining constants, against the marks of the measurands study")
    kinds.add_argument("--json", action="store_true")
    kinds.add_argument("--no-scripts", action="store_true",
                       help="skip running the column-3 scripts (mark M5)")
    kinds.set_defaults(handler=_measurands)

    mreg = sub.add_parser(
        "measurand-register",
        help="the measurand register: register values read through their "
             "measurand, conversions through a stated efficiency and the "
             "elementary charge, against the marks of the measurand-register "
             "study")
    mreg.add_argument("--json", action="store_true")
    mreg.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts (mark R6)")
    mreg.set_defaults(handler=_measurand_register)

    celsius = sub.add_parser(
        "celsius-register",
        help="the Celsius register: the ITS-90 fixed points held in degrees "
             "Celsius, the scale table's offset row and the planner reading "
             "a Celsius value as a level, against the marks of the "
             "celsius-register study")
    celsius.add_argument("--json", action="store_true")
    celsius.add_argument("--no-scripts", action="store_true",
                         help="skip running the column-3 scripts (mark C7)")
    celsius.set_defaults(handler=_celsius_register)

    loop = sub.add_parser(
        "planner-loop",
        help="the loop through the planner: derive, ask and solve as dialect "
             "values, programs whose control flow is the loop, and questions "
             "about a Python expression through a frame, against the marks "
             "of the planner-loop study")
    loop.add_argument("--json", action="store_true")
    loop.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts (mark W5)")
    loop.set_defaults(handler=_planner_loop)

    disc = sub.add_parser(
        "discourse-state",
        help="discourse state: a tie carried as a column, the fourth shape "
             "of follow-up and follow-ups bound on every surface, against "
             "the marks of the discourse-state study")
    disc.add_argument("--json", action="store_true")
    disc.add_argument("--no-census", action="store_true",
                      help="skip the shape census over the earlier corpora "
                           "(mark D8)")
    disc.set_defaults(handler=_discourse_state)

    imp = sub.add_parser(
        "imperative",
        help="the imperative grammar: programs with state (assignment, "
             "loops, branches, functions, match) in the reverse grammar, "
             "against the marks of the imperative-grammar study")
    imp.add_argument("--json", action="store_true")
    imp.add_argument("--no-scripts", action="store_true",
                     help="skip running the column-3 scripts (I6)")
    imp.set_defaults(handler=_imperative)

    third = sub.add_parser(
        "third-sort",
        help="the third sort: strings, tuples and ranges in the reverse "
             "grammar, and the dialect widened to string methods, lists and "
             "dicts, against the marks of the third-sort study")
    third.add_argument("--json", action="store_true")
    third.add_argument("--no-scripts", action="store_true",
                       help="skip running the column-3 scripts (T4, D3)")
    third.set_defaults(handler=_third_sort)

    world = sub.add_parser(
        "register-world",
        help="the register against the world: every element row against the "
             "frozen CIAAW and NIST tables, never written, and the completion "
             "gate's nested holdout, against the marks of the register-world "
             "study")
    world.add_argument("--json", action="store_true")
    world.set_defaults(handler=_register_world)

    typed = sub.add_parser(
        "typed-operators",
        help="typed operators: real, reactive and apparent power, the power "
             "factor, and the dot against the cross product, against the "
             "marks of the typed-operators study")
    typed.add_argument("--json", action="store_true")
    typed.add_argument("--no-scripts", action="store_true",
                       help="skip running the column-3 scripts (mark T6)")
    typed.add_argument("--no-route", action="store_true",
                       help="skip routing every case before and after")
    typed.set_defaults(handler=_typed_operators)

    fork = sub.add_parser(
        "carried-fork",
        help="the six deep-hole candidates carried until a later decision "
             "resolves them, against the declared pass marks")
    fork.add_argument("--json", action="store_true")
    fork.add_argument("--quick", action="store_true",
                      help="sample the hard-lift census and skip the full "
                           "Leech decoder")
    fork.set_defaults(handler=_carried_fork)

    views = sub.add_parser(
        "second-view",
        help="second readings: one carrier read through the framed "
             "register's views, against the marks of the second-view study")
    views.add_argument("--json", action="store_true")
    views.add_argument("--quick", action="store_true",
                       help="one probe codeword instead of 64; a sampled "
                            "composition and soft channel")
    views.add_argument("--no-scripts", action="store_true",
                       help="skip running the column-3 scripts (mark V8)")
    views.set_defaults(handler=_second_view)

    unpack = sub.add_parser(
        "unpacking",
        help="argument unpacking in the dialect and the framed register's "
             "third view on demand, against the marks of the unpacking study")
    unpack.add_argument("--json", action="store_true")
    unpack.add_argument("--quick", action="store_true",
                        help="one probe codeword instead of 64; two census "
                             "first errors instead of 24")
    unpack.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts")
    unpack.set_defaults(handler=_unpacking)

    nonl = sub.add_parser(
        "nonlinear",
        help="systems in letters that substitution cannot isolate: the "
             "branch layer against the marks of the nonlinear elimination "
             "study")
    nonl.add_argument("--json", action="store_true")
    nonl.add_argument("--quick", action="store_true",
                      help="skip the planted battery (E5)")
    nonl.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts and mutants")
    nonl.set_defaults(handler=_nonlinear)

    deriv = sub.add_parser(
        "derivation",
        help="derivations and proofs: propositional proof search, "
             "Euler-Lagrange, transfer functions and profiles, against the "
             "marks of the derivation study")
    deriv.add_argument("--json", action="store_true")
    deriv.add_argument("--quick", action="store_true",
                       help="a battery of 200 formulas instead of 2000")
    deriv.add_argument("--no-scripts", action="store_true",
                       help="skip running the column-3 scripts and mutants")
    deriv.set_defaults(handler=_derivation)

    deriv2 = sub.add_parser(
        "derivation-two",
        help="the rest of track P: information inequalities, codes, rate "
             "distortion, maximum entropy, eigenvalue problems, "
             "transmission, FFT and the rate posterior, against the marks "
             "of the second derivation study")
    deriv2.add_argument("--json", action="store_true")
    deriv2.add_argument("--quick", action="store_true",
                        help="batteries of 100 instead of 400 and 600")
    deriv2.add_argument("--no-scripts", action="store_true",
                        help="skip running the column-3 scripts and mutants")
    deriv2.set_defaults(handler=_derivation_two)

    deriv3 = sub.add_parser(
        "derivation-three",
        help="past the second derivation study's limits: inequalities past "
             "the Shannon cone, rate distortion past the tight range, Robin "
             "eigenvalue problems, against the marks of the third "
             "derivation study")
    deriv3.add_argument("--json", action="store_true")
    deriv3.add_argument("--quick", action="store_true",
                        help="batteries of 30, and no Phase 107 or "
                             "outside comparison")
    deriv3.set_defaults(handler=_derivation_three)

    deriv4 = sub.add_parser(
        "derivation-four",
        help="past the third derivation study's limits: chained copies and "
             "five-variable inequalities, rate distortion for any distortion "
             "matrix, Robin problems at both ends and with a symbolic "
             "coefficient, against the marks of the fourth derivation study")
    deriv4.add_argument("--json", action="store_true")
    deriv4.add_argument("--quick", action="store_true",
                        help="batteries of 10, and no Phase 118 or "
                             "outside comparison")
    deriv4.set_defaults(handler=_derivation_four)

    cubr = sub.add_parser(
        "cubic-radical",
        help="cubics, nested square roots and the positive-root dual track: "
             "the branch layer against the marks of the cubic radical study")
    cubr.add_argument("--json", action="store_true")
    cubr.add_argument("--quick", action="store_true",
                      help="skip the batteries (K7, K8)")
    cubr.add_argument("--explore", action="store_true",
                      help="also run the post hoc exploration (harder "
                           "systems, random conic pairs)")
    cubr.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts and mutants")
    cubr.set_defaults(handler=_cubic_radical)

    quir = sub.add_parser(
        "quintic-radical",
        help="factoring past degree 6 and roots with no expression in "
             "radicals: the branch layer against the marks of the quintic "
             "radical study")
    quir.add_argument("--json", action="store_true")
    quir.add_argument("--quick", action="store_true",
                      help="skip the batteries (R5, R6)")
    quir.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts")
    quir.set_defaults(handler=_quintic_radical)

    frob = sub.add_parser(
        "frobenius-radical",
        help="roots with no expression in radicals read from one Frobenius "
             "element: the branch layer against the marks of the Frobenius "
             "radical study")
    frob.add_argument("--json", action="store_true")
    frob.add_argument("--quick", action="store_true",
                      help="skip the batteries and the Phase 112 regression "
                           "(F5-F7, F9)")
    frob.set_defaults(handler=_frobenius_radical)

    prim = sub.add_parser(
        "primitive-radical",
        help="roots with no expression in radicals in composite degree, read "
             "from two Frobenius elements, and on the modes route: the marks "
             "of the primitive radical study")
    prim.add_argument("--json", action="store_true")
    prim.add_argument("--quick", action="store_true",
                      help="skip the batteries and the Phase 113 regression "
                           "(P5, P6, P10)")
    prim.set_defaults(handler=_primitive_radical)

    comp = sub.add_parser(
        "composed-radical",
        help="roots with no expression in radicals through a composition "
             "g(h(x)): the marks of the composed radical study")
    comp.add_argument("--json", action="store_true")
    comp.add_argument("--quick", action="store_true",
                      help="skip the batteries and the Phase 114 and 112 "
                           "regressions (C4-C6, C8)")
    comp.set_defaults(handler=_composed_radical)

    metq = sub.add_parser(
        "meta-questions",
        help="questions about the GLM's own engineering (scoring, the "
             "sandbox, Lean templates, the decoding radius, ...), answered "
             "from the project's own documents: the marks of the meta "
             "questions study")
    metq.add_argument("--json", action="store_true")
    metq.add_argument("--quick", action="store_true",
                      help="skip the mutation controls of T4")
    metq.set_defaults(handler=_meta_questions)

    expl = sub.add_parser(
        "explanations",
        help="outside questions that ask why (resonance, nuclear binding, "
             "periodic trends, logic): the part a register or an exact "
             "derivation decides, the account refused EXPLANATION; the "
             "marks of the explanation anchor study")
    expl.add_argument("--json", action="store_true")
    expl.add_argument("--quick", action="store_true",
                      help="skip the mutation controls of E4")
    expl.set_defaults(handler=_explanations)

    pdeg = sub.add_parser(
        "primitive-degree",
        help="roots with no expression in radicals in a degree that is not a "
             "prime power, from one Frobenius element (Galois: a solvable "
             "primitive group has prime-power degree): the marks of the "
             "primitive degree study")
    pdeg.add_argument("--json", action="store_true")
    pdeg.add_argument("--quick", action="store_true",
                      help="skip the batteries and the Phase 115 regression "
                           "(D4-D6, D8)")
    pdeg.set_defaults(handler=_primitive_degree)

    cubt = sub.add_parser(
        "cubic-trig",
        help="a cubic in letters with three real roots: the homogeneous "
             "route and Viete's trigonometric form against the marks of the "
             "cubic trig study")
    cubt.add_argument("--json", action="store_true")
    cubt.add_argument("--quick", action="store_true",
                      help="skip the batteries, the Phase 104 re-read and "
                           "the outside texts (T5 partly, T6, T7, T9)")
    cubt.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts and mutants")
    cubt.set_defaults(handler=_cubic_trig)

    symb = sub.add_parser(
        "symbolic",
        help="formulas in letters: the solve-symbolically operation and the "
             "class-S outside frames, against the marks of the symbolic "
             "parameters study")
    symb.add_argument("--json", action="store_true")
    symb.add_argument("--quick", action="store_true",
                      help="skip the regression mark (S6)")
    symb.add_argument("--no-scripts", action="store_true",
                      help="skip running the column-3 scripts and mutants")
    symb.add_argument("--battery", action="store_true",
                      help="also run the post-hoc random linear-system "
                           "battery (evidence, not a mark)")
    symb.set_defaults(handler=_symbolic)

    cognition = sub.add_parser(
        "cognition",
        help="the substrate-native cognition experiments, each against the "
             "pass mark declared before it ran")
    cognition.add_argument("--json", action="store_true")
    cognition.add_argument("--contract", action="store_true",
                           help="Y8: the 177 contract cases through the "
                                "grammar and through the planner (minutes)")
    cognition.set_defaults(handler=_cognition)

    plans = sub.add_parser(
        "plans",
        help="the typed planner on the frozen probe and the held-out sets, "
             "against the bare grammar")
    plans.add_argument("--write", action="store_true",
                       help="re-take the measurement cache")
    plans.add_argument("--json", action="store_true")
    plans.set_defaults(handler=_plans)

    scales = sub.add_parser(
        "scales",
        help="the declared table of conversions between scales, and the "
             "refusals it removes")
    scales.add_argument("--json", action="store_true")
    scales.set_defaults(handler=_scales)

    conversation = sub.add_parser(
        "conversation",
        help="the turn that refers back to an earlier turn, bound or refused")
    conversation.add_argument("--json", action="store_true")
    conversation.set_defaults(handler=_conversation)

    binding = sub.add_parser(
        "binding",
        help="a typed relation written as one word, and how much of it comes "
             "back")
    binding.add_argument("--json", action="store_true")
    binding.set_defaults(handler=_binding)

    loop = sub.add_parser(
        "queryesc", help="escalation as a step of the query loop")
    loop.add_argument("--write", action="store_true",
                      help="re-take the measurement cache")
    loop.add_argument("--json", action="store_true")
    loop.set_defaults(handler=_queryesc)

    sweep = sub.add_parser(
        "review", help="the register of stalled results, ranked for re-reading")
    sweep.add_argument("--json", action="store_true")
    sweep.set_defaults(handler=_review)

    sandbox = sub.add_parser(
        "planner", help="the reverse-call planner, in the sandbox")
    sandbox.add_argument("--json", action="store_true")
    sandbox.set_defaults(handler=_planner)

    ledger = sub.add_parser("signoff",
                            help="what the sign-off ledger currently covers")
    ledger.add_argument("--json", action="store_true")
    ledger.set_defaults(handler=_signoff)

    ladder = sub.add_parser(
        "dimension-ladder",
        help="the record sphere packings in 1 to 24 dimensions, exactly")
    ladder.add_argument("--json", action="store_true")
    ladder.add_argument("--selftest", action="store_true",
                        help="run every check and assert instead of printing")
    ladder.set_defaults(handler=_dimension_ladder)

    from .constants import DIGEST_ORDER

    session = sub.add_parser(
        "brief",
        help="the round's brief: the work register, the manifests and what is next",
        epilog=DIGEST_ORDER)
    session.add_argument("--json", action="store_true")
    session.add_argument("--check", action="store_true",
                         help="fail when WORK.yaml, STATUS.md 2.1 and the "
                              "study manifests are out of step")
    session.add_argument("--no-intake", action="store_true",
                         help="do not read the intake ledger")
    session.add_argument(
        "--about", metavar="TEXT", default=None,
        help="what the repository already holds on a subject -- the studies "
             "whose titles claim it and the files they wrote, the document "
             "sections that share its words, the Lean declarations already "
             "stated, the intake items and the register rows that cover it")
    session.set_defaults(handler=_brief)

    return parser


def _dimension_ladder(args) -> int:
    """The record packings in 1 to 24 dimensions (5 December 2026, the intake
    round): exact centre densities and gains over the grid, the proved sets,
    the ties and the non-monotonicity, the A2-in-D3 bridge, and three controls
    that each check must refuse -- read from
    :mod:`glm_universal.reasoning.dimension_ladder`, which recomputes every
    value it stores.
    """
    from .reasoning import dimension_ladder as dlm
    report = dlm.ladder_report()
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["ok"] else 1
    print(dlm.describe())
    if not report["ok"]:
        print("SELFTEST FAILED: a perturbation was accepted")
        return 1
    return 0


def _aim_state() -> dict:
    """The aim's figures for the brief: the ledger, the census, the probe and
    the re-derived count (directive D24).  Read-only."""
    try:
        from .reasoning import derive_dashboard as dd
        #  ``figures()`` already carries ``rule``, and the thirty-task run is
        #  checked once per process, so nothing is run twice here.
        return dd.figures()
    except Exception as exc:  # pragma: no cover - a broken instrument is named
        return {"error": f"{exc.__class__.__name__}: {exc}"}


def _aim_text(aim: dict) -> str:
    """The aim's figures as five lines under the brief."""
    if aim.get("error"):
        return (f"\nAIM (D24)\n  the instrument could not be read: "
                f"{aim['error']}")
    ledger = aim["ledger"]
    ratio = aim["share"]
    census = aim["census"]
    planner = census.get("derivation_planner (tool derivation)", "")
    reach = aim.get("probe") or {}
    from .reasoning.blockers import PROBE
    rule = aim["rule"]
    tasks = aim.get("tasks") or {}
    tasks_line = ("  tasks         the rule could not run: "
                  f"{tasks['error']}"
                  if tasks.get("error") else
                  f"  tasks         {tasks.get('derived')} of "
                  f"{tasks.get('of')} re-derived as values; "
                  f"{tasks.get('held')} refusals held; "
                  f"{tasks.get('refused')} refused")
    lines = ["", "AIM (D24)  grow derive, widen reach, never confident-wrong",
             f"  ledger        table {ledger['table']}, addressed "
             f"{ledger['addressed']}, DERIVED {ledger['derived']}; share "
             f"{ratio['fraction']} ({ratio['percent']}%)",
             f"  census        {len(census)} engine(s) present" + (
                 "" if not planner else "; planner 6/6 exact, 24/24 refused"
                 if "6/6" in planner else ""),
             f"  reach         grammar alone: {reach.get('correct')} correct "
             f"/ {reach.get('wrong')} wrong / {reach.get('refused')} refused "
             f"of {len(PROBE)}, {reach.get('paraphrase_same')} kept the "
             f"verdict; the question path is in derive_dashboard",
             f"  re-derived    {rule['derived']} of {rule['of']} by a fresh "
             f"interpreter -- the only class that counts",
             tasks_line]
    return "\n".join(lines)


def _brief(args) -> int:
    """The round's brief (4 December 2026, the agent-development round): the
    work register ``WORK.yaml``, the study manifests, the stored gates and the
    next action, read from the repository itself.

    It takes no measurement and runs no subprocess, so it is cheap enough to
    read at every step; ``--check`` is the one gate it carries, and it fails
    when the register, ``STATUS.md`` §2.1 and the manifests drift apart.

    ``--about TEXT`` asks the tree a second question -- what does it already
    hold on this subject? -- and answers it from the manifests, the stored
    Lean address book, the document address book and the register
    (4 December 2026, second pass: the brief said what was open but not what
    was already in place, which is the half a session works from).
    """
    from . import session as ss
    data = ss.brief(intake=not args.no_intake, about=args.about)
    #  The aim's figures (directive D24), so a session sees where the machine
    #  stands on it without a second command.  Read-only; a failure is named,
    #  never hidden, and it never stops the brief.
    data["aim"] = _aim_state()
    if args.check:
        if data["problems"]:
            print("the register does not hold:")
            for problem in data["problems"]:
                print(f"  - {problem}")
            return 1
        print(f"the register holds: {len(data['work']['rows'])} rows, "
              f"{len(data['work']['waiting'])} waiting on the owner, "
              f"{data['studies'].get('studies', 0)} study manifests")
        return 0
    if args.json:
        print(json.dumps(data, indent=2, sort_keys=True))
        return 0
    print(ss.render(data))
    print(_aim_text(data["aim"]))
    return 0


def run(argv: Optional[Sequence[str]] = None) -> int:
    """Run one subcommand and return its exit code."""
    parser = _parser()
    args = parser.parse_args(argv)
    if not getattr(args, "handler", None):
        parser.print_help()
        return 2
    return args.handler(args)


def main() -> int:  # pragma: no cover - thin wrapper around :func:`run`
    return run()


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
