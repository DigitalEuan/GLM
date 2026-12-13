"""Command line for the corpus instruments.

::

    PYTHONPATH=src python3 -m glm_universal.corpus
    PYTHONPATH=src python3 -m glm_universal.corpus --check
    PYTHONPATH=src python3 -m glm_universal.corpus --check --develop
    PYTHONPATH=src python3 -m glm_universal.corpus --refresh
    PYTHONPATH=src python3 -m glm_universal.corpus --write
    PYTHONPATH=src python3 -m glm_universal.corpus --remeasure
    PYTHONPATH=src python3 -m glm_universal.corpus --ask "what bears on the Golay code?"

``--refresh`` is the one to reach for after a change: it rebuilds the two
address books, then the measurements taken from them, then the generated
documents and blocks -- in that order, which is the only order in which one
pass converges.  Doing it by hand in the wrong order is the mistake the
ordering exists to prevent: measuring before the book is rebuilt produces
figures for the previous tree wearing the current tree's digest, and
:class:`glm_universal.corpus.measurements.StaleAddressBook` now refuses it.

Exit codes: ``0`` if what was asked for holds, ``1`` if a check found a defect
or a generated artefact was stale, ``2`` if the arguments were not understood,
``3`` if ``--check --develop`` could not compare the documents and named what
it deferred (a stale derived artefact, or a stale measurement cache).

*Last altered 12 December 2026 (the hold widened: ``--lock WHY`` now holds
every standing check, and the sign-off gate asks the same question before it
runs a unit; a held command says ``held:`` and ends ``deferred``).*

*Last altered 10 December 2026 (the owner's lock on the documents check:
``--lock WHY`` holds the check and ``--unlock`` releases it; while it is held,
``--check``, ``--refresh``, ``--write`` and ``--remeasure`` say the check is
deferred and do not run, and nothing they print says the tree is current).*

*Last altered 9 December 2026 (the development gate: ``--check --develop``
reports a stale measurement cache without failing on it, so intake and
development work is not held by a two-hour re-take; the release gate is
``--check --all`` and is unchanged).*

*Last altered 31 October 2026 (repository check): the report prints the
study-manifest gate.*

*Last altered 31 October 2026 (repository check): usage commands rewritten to start from the repository root (``PYTHONPATH=src``).*
"""

from __future__ import annotations

import argparse
import json
from typing import List, Optional

from .. import derived as dv
from ..reasoning import lean_address as la
from ..reasoning import retrieval as rt
from . import address as ad
from . import caches as ca
from . import checks as ck
from . import gate as gt
from . import inventory as inv
from . import measurements as ms
from . import render as rd
from . import report as rp


def _print_report() -> int:
    data = rp.corpus_report()
    inventory = data["inventory"]
    cost = data["reading_cost"]
    checks = data["checks"]
    print(f"documents          {inventory['documents']} "
          f"({inventory['state_documents']} state, "
          f"{inventory['archive_documents']} archive)")
    print(f"lines              {inventory['lines']:,} "
          f"({inventory['state_lines']:,} state)")
    print(f"tier-0 blocks      {inventory['tier0_present']} of "
          f"{checks['tiers']['state_documents']} state documents")
    print(f"reading cost       {cost['words_tier0']:,} words at tier 0 against "
          f"{cost['words_current_state']:,} for the current state")
    print(f"tier contract      "
          f"{'holds' if checks['tiers']['holds'] else 'FAILS'}")
    print(f"coverage claim     "
          f"{'holds' if checks['reachability']['holds'] else 'FAILS'}")
    print(f"address book       {data['address']['cache']['verdict']}, "
          f"{data['address']['units']} units")
    for path, reason in checks["tiers"]["failures"]:
        print(f"  tier: {path} -- {reason}")
    for path in checks["reachability"]["unreachable"]:
        print(f"  unreachable: {path}")
    for source, target in checks["reachability"]["broken_links"]:
        print(f"  broken link: {source} -> {target}")
    # The study manifests (studies/*.yaml) against their documents and the
    # tree; added 31 October 2026 with the gate in ``checks.corpus_checks``.
    manifests = checks.get("manifests") or {}
    if manifests:
        print(f"study manifests    "
              f"{'hold' if manifests.get('holds', True) else 'FAIL'}")
        if not manifests.get("holds", True):
            print(f"  study manifests: {len(manifests.get('drifted', ()))} "
                  f"drifted, {len(manifests.get('missing', ()))} missing, "
                  f"{len(manifests.get('orphans', ()))} orphaned, "
                  f"{len(manifests.get('invalid', ()))} invalid -- run "
                  f"python3 -m glm_universal.corpus.study_manifest --sync")
    return 0 if data["holds"] else 1


def _refresh(reuse: bool = True) -> int:
    """Every cache and every generated artefact, rebuilt in dependency order.

    The order is forced by what reads what, and each step is skipped when the
    thing it would rebuild is already a description of its inputs:

    1. the **Lean address book**, which the measurements read;
    2. the **lexical address book** over the same declarations, which the
       retrieval and relay measurements read beside it;
    3. the **document address book**, which the corpus blocks quote;
    4. the **measurements**, which are taken from the two Lean books;
    5. the **generated documents and blocks**, which quote all four.

    Nothing later in that list can move anything earlier -- the corpus digest
    is taken over the written text with generated bodies blanked -- so one
    pass is a fixed point, and the check at the end says so rather than
    assuming it.
    """
    lean = la.cache_state()
    if lean["fresh"]:
        print("lean address book:     fresh")
    else:
        report = la.rebuild_address_book(reuse=reuse, audit=16)
        la.address_book(refresh=True)
        audit = report["audit"]
        print(f"lean address book:     rebuilt "
              f"({report['decoded']:,} decoded, {report['reused']:,} reused, "
              f"{audit['audited']} re-decoded as a check, "
              f"{'no drift' if audit['holds'] else 'DRIFT'})")

    lexical = rt.lexical_cache_state()
    if lexical["fresh"]:
        print("lexical address book:  fresh")
    else:
        target = rt.write_lexical_book()
        rt.lexical_book(refresh=True)
        print(f"lexical address book:  rebuilt ({target.name})")

    document = ad.cache_state()
    if document["fresh"]:
        print("document address book: fresh")
    else:
        report = ad.rebuild_address_book(reuse=reuse, audit=16)
        ad.address_book(refresh=True)
        ad._address_cache.clear()
        audit = report["audit"]
        print(f"document address book: rebuilt "
              f"({report['decoded']:,} decoded, {report['reused']:,} reused, "
              f"{audit['audited']} re-decoded as a check, "
              f"{'no drift' if audit['holds'] else 'DRIFT'})")

    lean_measurements = ms.state()
    if lean_measurements["fresh"]:
        print("measurements:          fresh")
    else:
        try:
            target = ms.write_measurements()
        except ms.StaleAddressBook as refusal:  # pragma: no cover - defensive
            print(f"refused: {refusal}")
            return 1
        ms.measurements(refresh=True)
        print(f"measurements:          rebuilt ({target.name})")

    #  The render pass is repeated until it settles.  One pass is a fixed
    #  point when only values move; adding or removing a *document* is the
    #  case where it is not, because the counts a block quotes include the
    #  document the block is in.  Three passes is the cap: a fourth would mean
    #  something oscillates, and that is a defect to report, not to iterate
    #  around.
    for attempt in range(3):
        outcome = rd.refresh(write=True)
        for path in outcome["documents_written"]:
            print(f"wrote                  {path}")
        for path in outcome["blocks_changed"]:
            print(f"refreshed blocks in    {path}")
        if outcome["current"]:
            if attempt == 0:
                print("generated artefacts:   already current")
            break

    #  FIGURES.md is the registry the documents' counts are checked against;
    #  rewriting it here makes --refresh the one command a round needs,
    #  rather than a refresh followed by a separate `figures --write`.
    from .. import figures as fg
    fg_text = fg.render_markdown(fg.figures(with_tests=True))
    fg_path = fg.figures_path()
    with open(fg_path, encoding="utf-8") as handle:
        fg_stored = handle.read()
    if fg_stored != fg_text:
        with open(fg_path, "w", encoding="utf-8") as handle:
            handle.write(fg_text)
        print(f"wrote                  {fg_path}")
    else:
        print("figure registry:       current")

    #  And the fixed point, checked rather than asserted.
    settled = rd.refresh(write=False)
    checks = ck.corpus_checks()
    inline = rd.figure_report()
    for path, name in inline["unknown"]:
        print(f"unknown figure:        {name} in {path}")
    for path, name in inline["in_history"]:
        print(f"figure in a record:    {name} in {path}")
    print(f"inline figures         {inline['fresh']} fresh of "
          f"{inline['figures']}")
    ok = (settled["current"] and la.cache_state()["fresh"]
          and ad.cache_state()["fresh"] and ms.state()["fresh"]
          and inline["holds"])
    for path in settled["documents_written"]:
        print(f"still stale:           {path}")
    for path in settled["blocks_changed"]:
        print(f"still stale blocks:    {path}")
    print(f"corpus digest          {inv.corpus_digest()}")
    print(f"document checks        {'hold' if checks['holds'] else 'FAIL'}")
    print("current" if ok and checks["holds"] else "not current")
    return 0 if ok and checks["holds"] else 1


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m glm_universal.corpus",
        description="The project's prose, held the way its data is.")
    parser.add_argument("--write", action="store_true",
                        help="regenerate DIGEST.md, every generated block, "
                             "and the document address book")
    parser.add_argument("--refresh", action="store_true",
                        help="rebuild every cache and every generated "
                             "artefact, in dependency order: address books, "
                             "measurements, documents and blocks")
    parser.add_argument("--force", action="store_true",
                        help="with --remeasure, measure the stored address "
                             "book even when it is stale (normally refused)")
    parser.add_argument("--full", action="store_true",
                        help="with --refresh, decode every address from "
                             "nothing instead of reusing the unchanged ones")
    parser.add_argument("--remeasure", action="store_true",
                        help="re-take the measurements of the formal "
                             "development that the study blocks are emitted "
                             "from (slow: quadratic in the declarations)")
    parser.add_argument("--check", action="store_true",
                        help="fail if any generated artefact is stale or any "
                             "document check does not hold")
    parser.add_argument("--all", action="store_true",
                        help="with --check, run the whole pass even when "
                             "nothing the check reads has changed since the "
                             "last passing run")
    parser.add_argument("--develop", action="store_true",
                        help="with --check, report a stale measurement cache "
                             "but do not fail on it: the development gate. "
                             "The release gate is --check --all and fails on "
                             "one, as before")
    parser.add_argument("--ask", metavar="QUESTION", default=None,
                        help="a certified shortlist of the sections within "
                             "the stated radius of a question")
    parser.add_argument("--radius", type=int, default=2,
                        help="feature radius for --ask (default 2)")
    parser.add_argument("--json", action="store_true",
                        help="emit JSON instead of text")
    parser.add_argument("--lock", metavar="WHY", default=None,
                        help="hold every standing check: record why and do not "
                             "run one until --unlock (the owner's decision)")
    parser.add_argument("--unlock", action="store_true",
                        help="release the owner's hold on the standing checks")
    args = parser.parse_args(argv)

    if args.lock is not None:
        data = gt.lock(args.lock)
        print(f"held: {data['why']}")
        print("  the standing checks are held until --unlock: the documents "
              "check, --refresh, --write, --remeasure, the cache census, the "
              "pinned takes and the sign-off gate")
        return 0

    if args.unlock:
        print("unlocked" if gt.unlock() else "there was no lock to release")
        return 0

    if args.ask is not None:
        answer = ad.retrieve(args.ask, feature_radius=args.radius)
        if args.json:
            print(json.dumps(answer, indent=2, default=str, sort_keys=True))
            return 0
        certified = answer["shortlist"]
        if not certified["answered"]:
            print(f"cannot answer: {certified['reason']}")
            return 1
        print(f"{len(certified['units'])} of {certified['corpus_units']} "
              f"sections are within feature radius "
              f"{certified['feature_radius']} "
              f"(address ball {certified['address_radius_squared']}), "
              f"complete by {certified['guarantee']}")
        if certified["proof_of_absence"]:
            print("nothing in the corpus is within that radius -- "
                  "that is a proof of absence, not an empty result")
        for item in answer["ranked"]:
            print(f"  {item.name}  (overlap {item.overlap})")
        return 0

    #  The owner's hold (12 December 2026, widened from the documents check of
    #  10 December 2026): while it is held nothing here runs, because a held
    #  check costs the round and decides nothing about the work.  Exit 3 is the
    #  tree's word for "deferred, and named" -- and no printed line says the
    #  tree is current.
    if args.ask is None and not args.json:
        deferred = gt.refuse("the documents check, --refresh, --write and "
                             "--remeasure")
        if deferred is not None:
            return deferred

    if args.refresh:
        return _refresh(reuse=not args.full)

    if args.remeasure:
        try:
            target = ms.write_measurements(force=args.force)
        except ms.StaleAddressBook as refusal:
            print(f"refused: {refusal}")
            return 1
        ms.measurements(refresh=True)
        print(f"wrote {target}")
        print(f"lean measurements: {ms.state()['verdict']}")
        if not args.write:
            return 0

    if args.write:
        #  The address book first: the blocks quote it, and a block rendered
        #  against a stale book would report the staleness rather than the
        #  measurement.  Refreshing a block cannot move the book in turn --
        #  the corpus digest is taken over the *written* text, with generated
        #  bodies blanked -- so one pass in this order is a fixed point.
        state = ad.cache_state()
        if not state["fresh"]:
            target = ad.write_address_book()
            print(f"wrote {target}")
            ad.address_book(refresh=True)
            ad._address_cache.clear()
        print(f"address book: {ad.cache_state()['verdict']}")
        outcome = rd.refresh(write=True)
        for path in outcome["documents_written"]:
            print(f"wrote {path}")
        for path in outcome["blocks_changed"]:
            print(f"refreshed blocks in {path}")
        print(f"corpus digest: {inv.corpus_digest()}")
        return 0

    if args.check:
        #  Nothing the check can read has moved since it last passed, so it
        #  cannot reach a different verdict: say so in a second rather than
        #  spending three quarters of a minute re-deriving it.  Only a *pass*
        #  is ever recorded, and ``--all`` ignores the record entirely.
        digest = gt.inputs_digest()
        if not args.all:
            unchanged = gt.unchanged_since_pass()
            if unchanged is not None:
                print(f"unchanged since {unchanged['at']} -- "
                      f"nothing the documents check reads has moved")
                print("current")
                return 0
        #  Under ``no_recompute`` a stale derived artefact raises rather than
        #  being rebuilt: a documents check reports staleness, it never pays
        #  for it.  That is what keeps this gate a matter of seconds, and the
        #  cost is paid once by ``--refresh``.
        try:
            with dv.no_recompute():
                outcome = rd.refresh(write=False)
                checks = ck.corpus_checks()
                state = ad.cache_state()
                lean = ms.state()
                inline = rd.figure_report()
                census = ca.cache_census()
        except dv.StaleDerivation as stale:
            gt.record(False, digest)
            print(f"derived cache: {stale}")
            if not args.develop:
                print("run --refresh")
                return 1
            #  The documents are rendered from the derived artefacts, so a
            #  stale one means they cannot be compared at all.  Say that,
            #  rather than say nothing and pass: a gate that reports "fine"
            #  while checking nothing is worse than no gate.
            print("develop mode: the documents were not compared -- nothing "
                  "here says they agree.  Run --refresh to compare them, "
                  "and --check --all before the close")
            print("deferred")
            return 3
        for path, name in inline["unknown"]:
            print(f"unknown figure: {name} in {path}")
        for path, name in inline["in_history"]:
            print(f"figure in a record of a past round: {name} in {path}")
        ok = (outcome["current"] and checks["holds"] and state["fresh"]
              and lean["fresh"] and inline["holds"]
              and (census["holds"] or args.develop))
        #  A study's measurement cache is named here, in half a minute, rather
        #  than discovered by a failing evaluation twenty minutes into a
        #  release run.  Naming it is the whole of it: re-taking one costs
        #  minutes, so the check reports the command and never runs it.
        for line in ca.describe(census):
            print(line)
        if not lean["fresh"]:
            print(f"lean measurements: {lean['verdict']} -- run --remeasure")
        for path in outcome["documents_written"]:
            print(f"stale: {path}")
        for path in outcome["blocks_changed"]:
            print(f"stale blocks: {path}")
        if not state["fresh"]:
            print(f"address book: {state['verdict']}")
        if args.develop and not census["holds"]:
            print("develop mode: a stale measurement cache is reported above "
                  "and not failed here -- the release gate (--check --all) "
                  "fails on one")
        if not checks["holds"]:
            _print_report()
        #  A development pass with a stale cache is not a pass of the gate:
        #  recording it as one would let the next plain --check skip the whole
        #  pass and call a tree with a stale measurement current.
        gt.record(bool(ok and census["holds"]), digest)
        if args.develop and not census["holds"] and ok:
            print("deferred")
            return 3
        print("current" if ok else "run --write")
        return 0 if ok else 1

    if args.json:
        print(json.dumps(rp.corpus_report(), indent=2, default=str,
                         sort_keys=True))
        return 0
    return _print_report()


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
