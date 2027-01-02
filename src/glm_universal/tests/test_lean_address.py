"""Tests for :mod:`glm_universal.reasoning.lean_address`.

The module gives every declaration of the Lean development a deterministic
Leech address.  These tests pin the four things that make the scheme a claim
rather than a decoration:

* the parser finds declarations and nothing that is not one;
* the feature map depends on the *statement* and not on the name, so renaming
  a declaration cannot move it and rewriting one must;
* the address is a lattice point, is lossless, and its conflation classes come
  from the feature map rather than from the quantiser;
* the digest guard reports a stale address book rather than answering from it.

*Last altered 28 December 2026 (T12: ``GLM.golay_optimal`` is recorded as the
supplied archive's name that ``test_dimensions_request.py`` compares with the
tree's ``GLM.Golay24.golay_optimal``, not a citation of this tree; the README
claim follows the README's current wording (``9,859 declarations``)).*

*Last altered 7 December 2026 (the three failures cleared): the citation scan
joins adjacent string literals before it looks for names, because Python joins
them at compile time and a name broken across two lines is one name in the
source; the illustrations `lean_address.py` and `session.py` name are recorded
as such, and `test_session.py` joins the fixture list.*

*Last altered 7 December 2026 (the review): the stored table's own date is
stated as prose -- "the table dates from 4 December 2026" -- because the word
`Created` in that sentence made the dates check read the table as this file's
creation and convict the file of being altered before it was made.*

*Last altered 31 October 2026 (repository check): the package README is read
at ``src/glm_universal/README.md``, where the October 2026 reorganisation put
it; a file that declares nothing must be a root or an audit file (imports,
``open``, ``#print axioms``, ``#guard_axioms`` only).*

*Last altered 4 December 2026 (the agent-development round): the stored
feature table is served only when its names are the tree's declarations, and
``StaleStoredTableTest`` holds that rule.*

Nothing here recomputes the whole book -- one nearest-point decode costs about
a tenth of a second and there are hundreds of declarations.  The stored book is
spot-checked by re-deriving a handful of addresses from scratch, which is what
makes it a cache rather than data.
"""

from __future__ import annotations

import json
import re
import unittest
from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import lean_address as la


class TestParser(unittest.TestCase):

    def test_the_development_is_found(self):
        self.assertIsNotNone(la.lean_root())
        self.assertGreater(len(la.lean_files()), 30)

    #: What a root or audit file may hold besides comments: it gathers the
    #: development (imports) or checks it (``#print axioms``,
    #: ``#guard_axioms``), and declares nothing of its own.
    _ROOT_OR_AUDIT = re.compile(
        r"^(?:module|(?:public\s+)?import\s|open\s|#print\s+axioms\s|"
        r"#guard_axioms\w*\b|set_option\s|namespace\s|end\b|section\b|"
        r"@\[expose\]\s+public\s+section)")
    #: The continuation lines of a ``#guard_axioms`` list: names only.
    _NAMES_ONLY = re.compile(r"^[A-Za-z_][\w.'’]*(?:\s+[A-Za-z_][\w.'’]*)*$")
    _DECLARING = re.compile(r"^(?:theorem|lemma|def|abbrev|instance|structure|"
                            r"inductive|class|axiom|example|opaque)\b")

    @classmethod
    def _declares_nothing_by_design(cls, path) -> bool:
        text = Path(path).read_text(encoding="utf-8")
        text = re.sub(r"/-.*?-/", "", text, flags=re.S)
        lines = [line.split("--", 1)[0].strip() for line in text.splitlines()]
        return all(not line or cls._ROOT_OR_AUDIT.match(line)
                   or (cls._NAMES_ONLY.match(line)
                       and not cls._DECLARING.match(line))
                   for line in lines)

    def test_declarations_are_found_in_every_file(self):
        root = la.lean_root()
        files = {d.file for d in la.declarations()}
        silent = [path for path in la.lean_files()
                  if path.relative_to(root).as_posix() not in files]
        not_by_design = [path.relative_to(root).as_posix() for path in silent
                         if not self._declares_nothing_by_design(path)]
        self.assertEqual(not_by_design, [])
        self.assertEqual(len(files) + len(silent), len(la.lean_files()))

    def test_names_are_fully_qualified_and_unique(self):
        names = [d.name for d in la.declarations()]
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue(all(n.startswith("GLM") for n in names))

    def test_a_known_theorem_is_parsed_with_its_kind_and_file(self):
        decl = la.declaration("GLM.HigherLattices.BarnesWall.norm_dvd_eight")
        self.assertIsNotNone(decl)
        self.assertEqual(decl.kind, "theorem")
        self.assertEqual(decl.file, "HigherLattices.lean")
        self.assertIn("nrm (mk a b c)", decl.statement)

    def test_the_statement_stops_at_the_first_top_level_assignment(self):
        decl = la.declaration("GLM.HigherLattices.BarnesWall.mk")
        self.assertNotIn("fun i =>", decl.statement)
        self.assertIn("fun i =>", decl.body)

    def test_short_names_resolve_when_unambiguous(self):
        self.assertIsNotNone(la.declaration("eightZ_mem_leech"))

    def test_no_duplicate_names(self):
        self.assertEqual(la.parser_agreement()["duplicates"], ())

    def test_parser_agreement_against_a_supplied_reference(self):
        names = [d.name for d in la.declarations()][:5]
        report = la.parser_agreement(names + ["GLM.NotARealDeclaration"])
        self.assertTrue(report["reference_supplied"])
        self.assertEqual(report["agreed"], 5)
        self.assertEqual(report["missed"], ("GLM.NotARealDeclaration",))


class TestFeatures(unittest.TestCase):

    def setUp(self):
        self.table = la.feature_table()

    def test_every_declaration_has_twenty_four_capped_coordinates(self):
        for name, vector in self.table.items():
            self.assertEqual(len(vector), 24, name)
            self.assertTrue(all(0 <= v <= la.CAP for v in vector), name)

    def test_feature_names_match_the_vector_length(self):
        self.assertEqual(len(la.FEATURE_NAMES), 24)
        self.assertEqual(len(set(la.FEATURE_NAMES)), 24)

    def test_a_universally_quantified_theorem_counts_its_quantifier(self):
        decl = la.declaration("GLM.HigherLattices.Ternary.even_norm_ge_eighteen")
        vector = dict(zip(la.FEATURE_NAMES, la.features_of(decl)))
        self.assertGreaterEqual(vector["order"], 1)
        self.assertEqual(vector["kind"], 1)

    def test_the_name_is_not_a_feature(self):
        """Renaming a declaration must not move it."""
        decl = la.declaration("GLM.Address.readback_unique")
        renamed = la.Declaration(
            name="GLM.Address.some_other_name", kind=decl.kind,
            file=decl.file, line=decl.line, namespace=decl.namespace,
            statement=decl.statement, body=decl.body)
        self.assertEqual(la.features_of(decl), la.features_of(renamed))

    def test_the_statement_is_a_feature(self):
        """Rewriting the statement must move it."""
        decl = la.declaration("GLM.Address.readback_unique")
        altered = la.Declaration(
            name=decl.name, kind=decl.kind, file=decl.file, line=decl.line,
            namespace=decl.namespace,
            statement=decl.statement + " ∀ x, ∃ y, x = y",
            body=decl.body)
        self.assertNotEqual(la.features_of(decl), la.features_of(altered))

    def test_the_proof_is_not_a_feature(self):
        """Two proofs of one statement must address the same point."""
        decl = la.declaration("GLM.Address.readback_unique")
        reproved = la.Declaration(
            name=decl.name, kind=decl.kind, file=decl.file, line=decl.line,
            namespace=decl.namespace, statement=decl.statement,
            body="by\n  simpa using something_else")
        self.assertEqual(la.features_of(decl), la.features_of(reproved))

    def test_citation_graph_is_directed_and_excludes_self(self):
        graph = la.citation_graph()
        for name, targets in graph.items():
            self.assertNotIn(name, targets)

    def test_a_citation_is_found(self):
        graph = la.citation_graph()
        cited = graph["GLM.HigherLattices.BarnesWall.norm_dvd_eight"]
        self.assertIn("GLM.HigherLattices.BarnesWall.sum_binary", cited)


class TestQuantisation(unittest.TestCase):

    def test_the_scale_is_at_least_twice_the_covering_radius(self):
        self.assertGreaterEqual(la.SCALE, 2 * la.COVERING_RADIUS)

    def test_the_scale_is_not_a_multiple_of_eight(self):
        """8 Z^24 lies inside the lattice, so scale 8 would be an identity."""
        self.assertNotEqual(la.SCALE % 8, 0)

    def test_a_computed_address_is_a_lattice_point(self):
        from glm_universal.substrate import leech_construct as lc
        decl = la.declarations()[0]
        point = la.quantise(la.feature_table()[decl.name])
        self.assertIsNotNone(lc.level_of(point))

    def test_read_back_recovers_the_features(self):
        table = la.feature_table()
        for name in list(table)[:3]:
            point = la.quantise(table[name])
            self.assertEqual(la.describe_address(point)["recovered"],
                             table[name], name)

    def test_read_back_handles_negative_coordinates(self):
        reading = la.describe_address([-la.SCALE] * 24)
        self.assertEqual(reading["recovered"], tuple([-1] * 24))
        self.assertEqual(reading["max_residual"], 0)

    def test_squared_distance_is_an_integer_and_symmetric(self):
        a = (1,) * 24
        b = (0,) * 24
        self.assertIsInstance(la.squared_distance(a, b), int)
        self.assertEqual(la.squared_distance(a, b), la.squared_distance(b, a))
        self.assertEqual(la.squared_distance(a, b), 24)

    def test_the_sentence_names_the_kind(self):
        features = [0] * 24
        features[la.FEATURE_NAMES.index("kind")] = 1
        self.assertIn("theorem", la.sentence(features))
        features[la.FEATURE_NAMES.index("kind")] = 2
        self.assertIn("definition", la.sentence(features))


class TestAddressBook(unittest.TestCase):

    def test_the_book_is_present_and_fresh(self):
        state = la.cache_state()
        self.assertTrue(state["present"])
        self.assertEqual(
            state["verdict"], "fresh",
            "the Lean sources changed since the address book was written; run "
            "`python -m glm_universal.tools lean-address --write`")

    def test_a_stale_digest_is_reported_rather_than_used(self):
        book = dict(la.address_book())
        book["tree_digest"] = "0" * 64
        original = la._book_cache
        try:
            la._book_cache = book
            state = la.cache_state()
            self.assertFalse(state["fresh"])
            self.assertEqual(state["verdict"], "stale")
        finally:
            la._book_cache = original

    def test_the_book_covers_every_declaration(self):
        book = la.address_book()
        self.assertEqual(len(book["order"]), len(la.declarations()))
        self.assertEqual(set(book["order"]), {d.name for d in la.declarations()})

    def test_stored_features_match_a_fresh_computation(self):
        book = la.address_book()
        table = la.feature_table()
        for name in book["order"]:
            self.assertEqual(tuple(book["features"][name]), table[name], name)

    def test_stored_addresses_recompute_exactly(self):
        """The book is a cache, so a sample of it is re-derived from scratch."""
        book = la.address_book()
        for name in book["order"][:3]:
            self.assertEqual(tuple(book["addresses"]["feature"][name]),
                             la.quantise(tuple(book["features"][name])), name)

    def test_the_book_holds_no_floats(self):
        text = Path(la.DATA_PATH).read_text(encoding="utf-8")
        for token in json.loads(text)["addresses"]["feature"].values():
            self.assertTrue(all(isinstance(v, int) for v in token))


class TestTheIncrementalRebuild(unittest.TestCase):
    """Reusing a decode must be an optimisation and never a claim.

    Rebuilding the book from nothing decodes once per declaration and costs a
    minute; rebuilding it against the stored book decodes only the feature
    vectors that are new.  That is sound because the address is a function of
    the vector -- so what is checked here is exactly that: the reused answers
    are the answers a fresh decode gives, and the bookkeeping says how many
    were reused rather than leaving it to be believed.
    """

    def test_the_decoder_reuses_a_vector_it_has_already_seen(self):
        decoder = la.Decoder()
        vector = tuple(la.feature_table()[la.address_book()["order"][0]])
        first = decoder(vector)
        second = decoder(vector)
        self.assertEqual(first, second)
        self.assertEqual(1, decoder.decoded)
        self.assertEqual(1, decoder.reused)
        self.assertEqual(la.quantise(vector), first)

    def test_a_seeded_answer_is_the_answer_a_decode_gives(self):
        book = la.address_book()
        names = list(book["order"])[:12]
        seed = {tuple(book["features"][name]):
                tuple(book["addresses"]["feature"][name]) for name in names}
        decoder = la.Decoder(seed)
        for name in names:
            self.assertEqual(la.quantise(tuple(book["features"][name])),
                             decoder(tuple(book["features"][name])), name)
        self.assertEqual(0, decoder.decoded)
        self.assertEqual(len(names), decoder.reused)

    def test_the_audit_re_decodes_what_it_says_it_re_decodes(self):
        book = la.address_book()
        names = list(book["order"])[:5]
        seed = {tuple(book["features"][name]):
                tuple(book["addresses"]["feature"][name]) for name in names}
        audit = la.Decoder(seed).audit(3)
        self.assertEqual(3, audit["audited"])
        self.assertEqual((), audit["moved"])
        self.assertTrue(audit["holds"])

    def test_a_wrong_seed_is_caught_by_the_audit(self):
        book = la.address_book()
        name = book["order"][0]
        vector = tuple(book["features"][name])
        moved = tuple(c + 1 for c in book["addresses"]["feature"][name])
        audit = la.Decoder({vector: moved}).audit(1)
        self.assertFalse(audit["holds"])
        self.assertEqual((vector,), audit["moved"])

    def test_no_seed_is_taken_from_a_book_at_another_scale(self):
        book = dict(la.address_book())
        book["scale"] = la.SCALE + 1
        feature_seed, hash_seed = la._seed_from(book)
        self.assertEqual({}, feature_seed)
        self.assertEqual({}, hash_seed)

    def test_the_incremental_book_is_the_stored_book(self):
        """Rebuilt against itself, the book comes out unchanged."""
        rebuilt, report = la.compute_address_book(reuse=True, audit=8)
        stored = la.address_book()
        self.assertEqual(stored["addresses"], rebuilt["addresses"])
        self.assertEqual(stored["features"], rebuilt["features"])
        self.assertEqual(0, report["decoded"],
                         "nothing changed, so nothing should have been "
                         "decoded again")
        self.assertTrue(report["audit"]["holds"])

    @pytest.mark.exhaustive
    def test_the_incremental_book_is_the_book_decoded_from_nothing(self):
        """The expensive form of the previous test: every address, both ways."""
        incremental, _ = la.compute_address_book(reuse=True)
        full, report = la.compute_address_book(reuse=False)
        self.assertEqual(full, incremental)
        self.assertEqual(0, report["seeded"],
                         "a full rebuild starts from nothing")


class TestSchemes(unittest.TestCase):

    def test_three_schemes_are_available_over_the_same_declarations(self):
        sizes = {scheme: len(la.addresses(scheme)) for scheme in la.SCHEMES}
        self.assertEqual(len(set(sizes.values())), 1)

    def test_an_unknown_scheme_is_refused(self):
        with self.assertRaises(ValueError):
            la.addresses("astrology")

    def test_the_shuffle_is_a_permutation_of_the_feature_addresses(self):
        feature = sorted(la.addresses("feature").values())
        shuffled = sorted(la.addresses("shuffled").values())
        self.assertEqual(feature, shuffled)

    def test_the_shuffle_is_deterministic(self):
        self.assertEqual(la.addresses("shuffled"), la.addresses("shuffled"))

    def test_the_shuffle_actually_moves_things(self):
        feature = la.addresses("feature")
        shuffled = la.addresses("shuffled")
        moved = sum(1 for name in feature if feature[name] != shuffled[name])
        self.assertGreater(moved, len(feature) // 2)

    def test_the_seeded_permutation_is_a_permutation(self):
        for n in (1, 2, 5, 40, 805):
            order = la._seeded_permutation(n)
            self.assertEqual(sorted(order), list(range(n)))

    def test_the_hash_control_is_deterministic_and_name_dependent(self):
        first = la.name_hash_vector("GLM.Address.readback_unique")
        self.assertEqual(first, la.name_hash_vector("GLM.Address.readback_unique"))
        self.assertNotEqual(first, la.name_hash_vector("GLM.Address.other"))


class TestMeasurements(unittest.TestCase):

    def test_the_encoding_is_lossless_over_the_whole_corpus(self):
        trip = la.round_trip_report("feature")
        self.assertEqual(trip["exact"], trip["checked"])
        self.assertEqual(trip["coordinate_errors"], 0)
        self.assertEqual(trip["exact_rate"], Fraction(1))

    def test_the_covering_bound_is_respected(self):
        guarantee = la.readback_guarantee()
        self.assertTrue(guarantee["bound_respected"])
        self.assertTrue(guarantee["lossless"])
        self.assertLessEqual(guarantee["worst_observed_residual"],
                             la.COVERING_RADIUS)

    def test_the_decoder_is_not_idle(self):
        """At this scale every point is genuinely quantised."""
        guarantee = la.readback_guarantee()
        self.assertEqual(guarantee["moved_by_the_decoder"],
                         guarantee["declarations"])

    def test_quantisation_adds_no_conflation(self):
        inj = la.injectivity("feature")
        self.assertEqual(inj["distinct_addresses"],
                         inj["distinct_feature_vectors"])
        self.assertTrue(inj["quantisation_adds_no_conflation"])

    def test_the_hash_control_is_injective(self):
        """A digest separates everything -- and means nothing."""
        self.assertTrue(la.injectivity("hash_control")["injective"])

    def test_the_structural_scheme_beats_both_controls(self):
        report = la.separation_report()
        verdict = report["verdict"]
        self.assertTrue(verdict["feature_beats_hash_control"])
        self.assertTrue(verdict["feature_beats_shuffle"])
        self.assertTrue(verdict["feature_beats_chance"])
        self.assertTrue(verdict["linked_beats_chance"])

    def test_the_hash_control_scores_near_chance(self):
        report = la.separation_report()
        control = report["separation"]["hash_control"]["neighbours"] \
            if "separation" in report else report["hash_control"]["neighbours"]
        self.assertLess(abs(control["same_file_rate"]
                            - control["same_file_chance"]),
                        Fraction(1, 20))

    def test_the_lift_over_chance_is_large(self):
        neighbours = la.separation_report()["feature"]["neighbours"]
        self.assertGreater(neighbours["same_file_rate"],
                           5 * neighbours["same_file_chance"])

    def test_rates_are_exact_fractions(self):
        neighbours = la.separation_report()["feature"]["neighbours"]
        for key in ("same_file_rate", "same_file_chance", "linked_rate",
                    "linked_chance"):
            self.assertIsInstance(neighbours[key], Fraction)


class TestTheFastRoutinesAreTheDefinitions(unittest.TestCase):
    """The two shortcuts the separation study takes, against brute force.

    Both are exact rearrangements rather than approximations, so the test is
    equality and not a tolerance: the sum over pairs against Lagrange's
    identity, and the pruned nearest-neighbour search against the all-pairs
    loop, ties included.
    """

    def test_the_pair_sum_identity_matches_the_pairwise_loop(self):
        points = [la.addresses("feature")[name]
                  for name in sorted(la.addresses("feature"))[:120]]
        direct = sum(la.squared_distance(a, b)
                     for i, a in enumerate(points)
                     for b in points[i + 1:])
        self.assertEqual(direct, la._group_squared_distance_sum(points))

    def test_the_pair_sum_identity_on_degenerate_groups(self):
        self.assertEqual(0, la._group_squared_distance_sum([]))
        self.assertEqual(0, la._group_squared_distance_sum([(1,) * 24]))
        #  0, 1 and 2 on one axis: the pairs are 4, 1 and 1.
        self.assertEqual(
            6, la._group_squared_distance_sum(
                [(0,) * 24, (2,) + (0,) * 23, (1,) + (0,) * 23]))

    def test_the_pruned_search_matches_brute_force_on_the_corpus(self):
        points = [la.addresses("feature")[name]
                  for name in sorted(la.addresses("feature"))[:400]]
        self.assertEqual(la.nearest_points_exhaustive(points),
                         la.nearest_points(points))

    def test_the_pruned_search_matches_brute_force_on_the_controls(self):
        for scheme in ("hash_control", "shuffled"):
            table = la.addresses(scheme)
            points = [table[name] for name in sorted(table)[:250]]
            with self.subTest(scheme=scheme):
                self.assertEqual(la.nearest_points_exhaustive(points),
                                 la.nearest_points(points))

    def test_the_scan_and_the_packed_search_each_match_brute_force(self):
        """Both methods behind :func:`nearest_points`, checked separately.

        Small random sets with negative coordinates, repeated points and
        widths other than 24, so the shift, the tie read-out and the
        self-exclusion of the packed search are all exercised (31 Oct 2026).
        """
        import itertools
        values = (-7, -1, 0, 2, 5, 40)
        for width in (1, 2, 3, 24):
            for size in (2, 3, 7, 19):
                cycle = itertools.cycle(values)
                points = sorted({tuple((next(cycle) * (i + 1) + k * k) % 23 - 11
                                       for k in range(width))
                                 for i in range(size)})
                if len(points) < 2:
                    continue
                expected = la.nearest_points_exhaustive(points)
                with self.subTest(width=width, size=size):
                    self.assertEqual(expected, la._nearest_points_scan(points))
                    self.assertEqual(expected,
                                     la._nearest_points_packed(points))

    def test_the_packed_search_declines_coordinates_too_large_to_hold(self):
        huge = 1 << 40
        points = [(0,) * 24, (huge,) + (0,) * 23]
        self.assertIsNone(la._nearest_points_packed(points))
        self.assertEqual(la.nearest_points_exhaustive(points),
                         la.nearest_points(points))

    def test_ties_are_reported_in_full(self):
        """Three points equidistant from a fourth: all three are winners."""
        origin = (0,) * 24
        arms = [tuple(4 if k == axis else 0 for k in range(24))
                for axis in (0, 1, 2)]
        found = la.nearest_points([origin] + arms)
        self.assertEqual((16, tuple(sorted(arms))), found[origin])
        self.assertEqual(la.nearest_points_exhaustive([origin] + arms), found)

    def test_repeated_points_collapse_to_one_entry(self):
        a = (0,) * 24
        b = (3,) + (0,) * 23
        found = la.nearest_points([a, a, b, b])
        self.assertEqual({a: (9, (b,)), b: (9, (a,))}, found)


class TestSpeaking(unittest.TestCase):

    def test_an_unknown_name_is_refused_rather_than_guessed(self):
        self.assertFalse(la.speak("GLM.NotAThing")["found"])

    def test_speaking_a_known_theorem(self):
        spoken = la.speak("GLM.Address.readback_unique", neighbours=2)
        self.assertTrue(spoken["found"])
        self.assertTrue(spoken["addressed"])
        self.assertTrue(spoken["read_back_exact"])
        self.assertEqual(len(spoken["address"]), 24)
        self.assertEqual(len(spoken["neighbours"]), 2)
        self.assertIn("theorem", spoken["sentence"])

    def test_neighbours_are_ordered_by_distance(self):
        spoken = la.speak("GLM.Address.readback_unique", neighbours=5)
        distances = [n["squared_distance"] for n in spoken["neighbours"]]
        self.assertEqual(distances, sorted(distances))

    def test_the_report_is_complete(self):
        report = la.lean_address_report()
        self.assertTrue(report["available"])
        for key in ("cache", "corpus", "features", "round_trip", "guarantee",
                    "separation", "spoken"):
            self.assertIn(key, report)
        self.assertEqual(report["cache"]["verdict"], "fresh")


class TestEveryCitedTheoremExists(unittest.TestCase):
    """Directive D8: where a Lean file and a Python module disagree, the Lean
    file is the specification -- so a module citing ``GLM.Foo.bar`` must be
    citing something that is actually there.

    The declaration index makes that checkable for the first time: every
    ``GLM....`` name written anywhere in the package is looked up, and a name
    that is neither a declaration nor a namespace prefix of one is a stale
    citation.  Two were found when this test was written, one of them a
    theorem cited under a namespace it does not live in.
    """

    #: ``GLM.py`` is the command line script, and ``GLM.lean`` is a file in
    #: the supplied archive that ``salvage.py`` names as a source; neither is a
    #: citation of a declaration.
    #: ``GLM.Sakuma.third._proof_1`` is an auxiliary constant the elaborator
    #: generates, named in ``citation_reference.py`` as an example of what the
    #: reference holds and the source parser does not.
    #: ``GLM.main`` and ``GLM.routed_result`` are functions of the command
    #: line script imported as a module, and ``GLM.py's`` is prose about it.
    #: ``GLM.CentWheels.Supplied.W21_`` is a family of declarations that had
    #: gone from the tree when ``lean_address`` met a book that named them, and
    #: ``GLM.HeadSet.mono_2`` is ``session``'s example of how a name splits into
    #: words; both are named as illustrations of what went wrong, not cited.
    #: ``GLM.golay_optimal`` is the supplied archive's name for the theorem
    #: the tree declares as ``GLM.Golay24.golay_optimal``; the dimensions
    #: request test compares the two qualifications, so it is not a citation.
    IGNORED = {"GLM.py", "GLM.py's", "GLM.lean", "GLM.Sakuma.third._proof_1",
               "GLM.main", "GLM.routed_result",
               "GLM.CentWheels.Supplied.W21_", "GLM.HeadSet.mono_2",
               "GLM.golay_optimal"}

    #: This file deliberately cites names that do not exist, to check that
    #: they are refused, and is therefore excluded from its own audit.
    SELF = "test_lean_address.py"

    #: Files whose ``GLM....`` names are fixtures of a toy development, not
    #: citations of this one (Phase 101's scoped-reader tests).
    #: ``test_intake.py`` registers a toy item whose Lean is ``GLM.Demo``, and
    #: ``test_session.py`` hands the context reader a handful of made-up
    #: declarations (``GLM.Lattice.leech_spanning`` and its neighbours).
    FIXTURES = frozenset({"test_citation_scope.py", "test_intake.py",
                          "test_session.py"})

    #: A Lean *module* name (``RequestProject.GLM.X``) is a file, not a
    #: declaration, so a ``GLM`` preceded by a dot is not read as a citation.
    CITATION = re.compile(r"(?<![.\w])GLM(?:\.[A-Za-z_][A-Za-z0-9_']*)+")

    #: Python joins adjacent string literals at compile time, so a citation
    #: broken across two lines to keep the width -- ``f"...lattice_"`` then
    #: ``f"character_ne_pi..."`` -- is one name in the source and one string
    #: after parsing.  The scan reads the text, so it joins the fragments
    #: first: a closing quote, the line break, an optional prefix and an
    #: opening quote become a single quote.
    CONCATENATION = re.compile(r"(['\"])\s*\n\s*[rbfu]{0,2}(['\"])")

    @classmethod
    def cited(cls, path):
        """Every ``GLM....`` name the source of ``path`` names."""
        text = path.read_text(encoding="utf-8")
        joined = cls.CONCATENATION.sub("", text)
        while joined != text:
            text, joined = joined, cls.CONCATENATION.sub("", joined)
        return cls.CITATION.findall(joined)

    @classmethod
    def setUpClass(cls):
        cls.names = {d.name for d in la.declarations()}
        cls.namespaces = set()
        for name in cls.names:
            parts = name.split(".")
            for i in range(1, len(parts)):
                cls.namespaces.add(".".join(parts[:i]))

    def known(self, name):
        return name in self.names or name in self.namespaces

    @staticmethod
    def recorded_absent(name):
        """A citation into a file the repository records as not built: held
        in ``src/lean/awaiting_recovery/`` or missing and named in
        ``studies/_lean_files_needed.md``.  Such a citation is not stale -- the
        file is accounted for -- and it resolves again when the file returns."""
        from glm_universal import lean_check
        from glm_universal.constants import LEAN_FILES_NEEDED
        parts = name.split(".")
        if len(parts) < 2:
            return False
        stem = parts[1]
        held = {h["module"].split(".")[-1] for h in lean_check.held_files()}
        registry = (LEAN_FILES_NEEDED.read_text(encoding="utf-8")
                    if LEAN_FILES_NEEDED.is_file() else "")
        return stem in held or f"`{stem}.lean`" in registry

    def test_a_citation_into_a_held_file_is_accounted_for(self):
        self.assertTrue(self.recorded_absent("GLM.LeechShellCount.shellArr_correct"))
        self.assertFalse(self.recorded_absent("GLM.Address.no_such_theorem"))

    def test_every_lean_name_cited_in_the_package_resolves(self):
        root = Path(la.__file__).resolve().parent.parent
        stale = {}
        for path in sorted(root.rglob("*.py")):
            if ("__pycache__" in str(path) or path.name == self.SELF
                    or path.name in self.FIXTURES):
                continue
            for cited in self.cited(path):
                if (cited in self.IGNORED or self.known(cited)
                        or self.recorded_absent(cited)):
                    continue
                stale.setdefault(cited, set()).add(path.name)
        self.assertEqual(
            stale, {},
            "stale Lean citations: " + ", ".join(
                f"{k} in {sorted(v)}" for k, v in sorted(stale.items())))

    def test_the_audit_would_notice_a_stale_citation(self):
        self.assertFalse(self.known("GLM.Address.no_such_theorem"))
        self.assertTrue(self.known("GLM.Address.readback_unique"))

    def test_a_namespace_prefix_counts_as_known(self):
        self.assertTrue(self.known("GLM.Address"))
        self.assertTrue(self.known("GLM.Shell"))

    def test_declarations_carrying_an_attribute_are_parsed(self):
        # ``@[simp] lemma dsBit_zero_eq_zero`` sits at column zero behind its
        # attribute; the reader has to see past it.
        self.assertIn("GLM.Info.dsBit_zero_eq_zero", self.names)


class TestDocumentsQuoteTheCurrentCorpus(unittest.TestCase):
    """The corpus size moves whenever a Lean file is added.

    Every count in the write-up and in the READMEs is then out of date at
    once, and nothing in the text says so.  This holds the documents that
    state the corpus size to the size the parser actually finds; the
    per-phase record in ``MASTER_PLAN.md`` is left out on purpose, because a
    phase record states what was measured at the time.

    Since Phase 111 every one of these counts is an inline figure
    (``lean-declarations``), so ``corpus --refresh`` keeps it current and no
    close has to hand-edit it.  The phrase is therefore read with the figure
    markers taken out, and the count may be written with or without a
    thousands separator -- the figure renders it with one.
    """

    _MARKER = re.compile(r"<!--\s*/?figure(?::[a-z0-9-]+)?\s*-->")

    @classmethod
    def setUpClass(cls):
        cls.count = len(la.declarations())
        # glm_universal/tests -> the repository root.
        cls.repo = Path(__file__).resolve().parents[3]

    def claims(self):
        return [
            ("SYSTEM.md", "the {n} declarations"),
            ("SYSTEM.md", "Read back exactly {n}/{n}"),
            ("src/glm_universal/README.md", "{n} declarations"),
            # That row is a generated block, and the generator writes counts
            # with a thousands separator, so the phrase is checked in the
            # form the study actually renders.
            ("studies/LEAN_ADDRESS_STUDY.md",
             "| declarations checked | {n} |"),
        ]

    def test_the_documents_state_the_corpus_as_it_is_parsed(self):
        n = self.count
        for relative, shape in self.claims():
            with self.subTest(document=relative):
                path = self.repo / relative
                self.assertTrue(path.is_file(), f"{relative} is missing")
                text = self._MARKER.sub("", path.read_text(encoding="utf-8"))
                forms = {shape.format(n=f"{n}"), shape.format(n=f"{n:,}")}
                self.assertTrue(
                    any(form in text for form in forms),
                    f"{relative} does not state the current corpus size: "
                    f"expected one of the phrases {sorted(forms)!r}")


class StaleStoredTableTest(unittest.TestCase):
    """A stored feature table is served only when it is this tree's table.

    *The table dates from 4 December 2026 (the agent-development round).*  It is
    keyed by declaration name, so a Lean file added or removed since the book
    was written makes it a table of another tree; serving it raised
    ``KeyError: 'GLM.AdversarialDialogue.HeadSet'`` in ``corpus --refresh``.
    """

    def test_a_table_keyed_by_another_tree_is_not_served(self):
        from glm_universal import derived
        from glm_universal.reasoning import lean_book
        original = lean_book.features
        stale = dict(original())
        stale["GLM.NotInThisTree.ghost"] = tuple([0] * 24)
        if stale:
            stale.pop(sorted(stale)[0])
        lean_book.features = lambda: stale
        try:
            derived.clear_memos()
            table = la.feature_table()
        finally:
            lean_book.features = original
            derived.clear_memos()
        names = {d.name for d in la.declarations()}
        self.assertNotIn("GLM.NotInThisTree.ghost", table)
        self.assertEqual(set(table), names)

    def test_the_table_covers_every_declaration_the_tree_holds(self):
        names = {d.name for d in la.declarations()}
        self.assertTrue(set(la.feature_table()) <= names)
        self.assertTrue(set(la.feature_table()) >= names)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
