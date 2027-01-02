"""Tests for the connected machine (Phase 66): the router
(:mod:`glm_universal.runtime.router`), the toolbox
(:mod:`glm_universal.runtime.toolbox`) and derivation across a declared union
of formula wheels (:mod:`glm_universal.engineering.union`), held to the marks
``studies/CONNECTED_MACHINE_STUDY.md`` declared before any of them existed.

*Last altered 1 January 2027 (Phase 585): the tool module set gains
``prime_checkpoint`` (``tool prime checkpoint``) and the three names earlier
rounds added without moving it (``landauer_thermal``, ``rule_induction_demos``,
``mog_cube``).

*Last altered 21 December 2026 (Phase 434): the tool module set gains
``leech_ablation`` (``tool leech ablation``), the pre-registered leechlean
held-out next-part diagnostic.*

*Last altered 17 December 2026 (Phase 314): the tool module set gains
``vision_grid`` (``tool vision grid``) and ``cross_domain_atlas`` (``tool
atlas``).*

*Last altered 15 December 2026 (Phase 299): the tool module set gains
``exact_simplex``, the exact rational two-phase simplex, on the answering path
as ``tool simplex``.*

*Last altered 15 December 2026 (Phase 293): the tool module set gains
``layer_escalation``, the layer-escalation instrument, on the answering path as
``tool layer escalation``.*

*Last altered 15 December 2026 (Phase 292): the tool module set gains
``bit_cost``, the wobble item's I3 instrument, on the answering path as
``tool bit cost``.*

*Last altered 13 December 2026 (Phase 252): the tool module set gains
``spatial_arithmetic``, the supplied item's encoding, threshold and precedence
read exactly.*

*Last altered 31 October 2026 (repository check): the tool module set brought
up to Phases 175-184 as MASTER_PLAN.md records it (``pipeline_kit``,
``frame_operators``, ``kappa_anchor``, ``colour_induction``,
``lorentzian_lift``, ``lorentzian_evidence``, ``lorentzian_majority``); a cited
Lean file is found through ``constants.lean_file`` (the build tree or
``src/lean/awaiting_recovery/``) or is recorded as missing in
``studies/_lean_files_needed.md``, and a cited study that was lost is likewise
recorded there; the contract count re-pinned at the 223 cases of the
evaluation, and then at 227 when the cases of the `study` and `sequence`
kinds were added the same day.*

*Last altered 1 November 2026 (Phase 186): the tool module set gains
``hypothesis_tools`` and ``derive_query``; the contract count re-pinned at the
237 cases of the evaluation (ten cases of the intake items absorbed ahead of
the build).*

*Last altered 13 December 2026: the tool module set gains ``nowmoment_ladder``,
``ghost_census`` and ``ubp_lexicon``, and* ``TestTheThreeSuppliedReadings``
*holds the round's claim -- each is answered through the toolbox, has one
English opening, and is reached by the router.*"""

from __future__ import annotations

import io
import re
import unittest
from pathlib import Path

import pytest

from glm_universal.engineering import speak as es
from glm_universal.engineering import union as un
from glm_universal.evaluation import connected_cases as cc
from glm_universal.runtime import router, toolbox

ROOT = Path(__file__).resolve().parents[3]
LEAN = ROOT / "src" / "lean" / "RequestProject" / "GLM" / "ConnectedMachine.lean"
STUDY = ROOT / "studies" / "CONNECTED_MACHINE_STUDY.md"


class TestTheRouterReadsOnlyWhatItShould(unittest.TestCase):
    """C1 and the routing half of C2, by the non-interference rule."""

    @classmethod
    def setUpClass(cls):
        cls.census = router.reads_census()

    def test_no_contract_case_is_diverted(self):
        c = self.census["contract"]
        self.assertEqual(c["planner"], sum(c.values()))
        # 177 -> 178 at Phase 109: the evaluation case report-routes.
        # 178 -> 179 at Phase 123: the evaluation case
        # report-hole-configuration.
        # 179 -> 188 at Phase 134: the nine cases of the carrier kind.
        # 188 -> 195 at Phase 143: the seven cases of the locate kind.
        # 195 -> 223 after Phase 143 (31 October 2026, repository check: the
        # count this test pinned was not moved with the cases added later,
        # among them the `corpus` cases of Phase 154 and tool-leech-norm-12
        # of Phase 164; 223 is the evaluation count SYSTEM.md and
        # MASTER_PLAN.md record from Phase 165 on, and every one of them is
        # still read by the planner).
        # 223 -> 227 (31 October 2026, repository check): the four cases of
        # the `study` and `sequence` kinds (study-card, study-unknown,
        # sequence-fibonacci, sequence-unheld), read by the planner's rule 0.
        # 227 -> 237 (1 November 2026, Phase 186): the ten cases of the
        # intake items absorbed ahead of the build (tool rule30, tool
        # conjecture, tool derive, the sequence kind's next reading, the plan
        # search behind tool arc), each read by the planner first.
        # 237 -> 245 (7 December 2026): eight cases have been added since
        # Phase 186 without moving this pin; 245 is what the stored contract
        # census reports, and the assertion above holds, so every one of them
        # is still read by the planner first.
        self.assertEqual(c["planner"], 245)

    def test_every_engineering_question_reaches_engineering(self):
        self.assertEqual(self.census["engineering"]["engineering"], 63)
        self.assertEqual(sum(self.census["engineering"].values()), 63)

    def test_every_cognition_question_reaches_the_planner(self):
        self.assertEqual(self.census["cognition"]["planner"], 33)
        self.assertEqual(sum(self.census["cognition"].values()), 33)

    def test_every_python_program_reaches_python(self):
        self.assertEqual(self.census["python"]["python"], 109)
        self.assertEqual(sum(self.census["python"].values()), 109)

    def test_the_declared_mixed_texts(self):
        for text, surface in cc.ROUTED_MIXED:
            with self.subTest(text=text):
                self.assertEqual(router.reader_of(text), surface)

    def test_english_that_parses_as_python_is_not_python(self):
        for text in ("what is energy", "what is 2 + 2", "golay",
                     "x is y", "not golay"):
            with self.subTest(text=text):
                self.assertFalse(router.python_reads(text))

    def test_bound_names_make_a_program(self):
        self.assertTrue(router.python_reads("x = 3\nx * x"))
        self.assertTrue(router.python_reads("def f(a):\n    return a\nf(2)"))
        self.assertTrue(router.python_reads("import random\nrandom.randint(1, 6)"))
        self.assertFalse(router.python_reads("y * 2"))

    def test_the_order_is_the_catalogues(self):
        self.assertEqual(router.ORDER, ("toolbox", "reverse", "python",
                                        "frames", "engineering", "planner"))


class TestPythonThroughTheRouter(unittest.TestCase):
    """C2, Python half: the same verdicts as ``--python``."""

    def test_values_and_refusals(self):
        got = router.python_through_router()
        self.assertEqual(got["values_ok"], got["values"])
        self.assertEqual(got["refusals_ok"], got["refusals"])
        #  26 until Phase 94, which answers two of them
        #  (``SUPERSEDED_BY_PHASE94``); the census above still reads all 26.
        self.assertEqual((got["values"], got["refusals"]), (83, 24))


class TestEngineeringThroughTheRouter(unittest.TestCase):
    """C2, engineering half: the same verdicts as ``--eng``."""

    def test_scores(self):
        from glm_universal.runtime.session import GeometricSession
        got = router.engineering_through_router(GeometricSession())
        self.assertEqual(got, {"correct": 53, "wrong": 0, "refused": 0,
                               "correct-refusal": 10})


class TestTheToolbox(unittest.TestCase):
    """C4: the eight modules the wiring audit found unreached."""

    def test_one_tool_per_module(self):
        # The eight modules of Phase 66, the native-parity instrument added
        # by Phase 70, the native-words reader added by Phase 71 and the law
        # register added by Phase 74, and the operations ladder and GLM-BAT
        # added by Phase 125.
        modules = {t.module.split(".")[-1] for t in toolbox.TOOLS}
        self.assertEqual(modules, {"deep_dive", "llvq", "moonshine", "pcgs",
                                   "salvage", "salvage_second", "stability",
                                   "tie_break", "native_parity",
                                   "native_words", "law_register",
                                   "ops_ladder", "batch_speech",
                                   # Phase 136: the stream tools, the
                                   # binding, the gates, the tag floors and
                                   # the wiring census.
                                   "substrate_cognition", "role_binding",
                                   "shortest_tag", "toolbox",
                                   # Phase 137: the convergent and the
                                   # best approximation.
                                   "rational_approx",
                                   # Phase 175: tool induce; Phase 177:
                                   # tool frame and tool kappa; Phase 178:
                                   # tool arc; Phase 182: tool lorentz;
                                   # Phase 183: tool evidence; Phase 184:
                                   # tool majority.
                                   "pipeline_kit", "frame_operators",
                                   "kappa_anchor", "colour_induction",
                                   "lorentzian_lift", "lorentzian_evidence",
                                   "lorentzian_majority",
                                   # 7 December 2026: tool layer, the layer
                                   # theorem read over the frame operators;
                                   # and tool dimension ladder, added by an
                                   # earlier round without moving this
                                   # literal set.
                                   "frame_layers", "dimension_ladder",
                                   # 10 December 2026: tool mix, the attention
                                   # dial promoted out of the sandbox; and tool
                                   # inspect, the vision item's self-inspection.
                                   "register_mix", "substrate_inspection",
                                   # 10 December 2026: tool compile, the cent
                                   # compiler on the answering path.
                                   "physical_compiler",
                                   # 10 December 2026: tool sextet, the Golay
                                   # code's sextet atlas.
                                   "sextet_atlas",
                                   # 10 December 2026: tool compare, the order
                                   # question answered exactly or refused; and
                                   # tool bound, a real to k bits with its bound;
                                   # tool plan, the typed derivation planner;
                                   # tool dialogue, the multi-turn state; and
                                   # tool adversarial, the adversarial set.
                                   "exact_compare", "exact_bound",
                                   "derivation_planner", "dialogue_state",
                                   "adversarial_guard",
                                   # 10 December 2026: tool dashboard, the
                                   # safety-and-coverage dashboard of P2.
                                   "answer_dashboard",
                                   # 11 December 2026: tool school, the
                                   # owner's forty school questions.
                                   "school_forty",
                                   # 11 December 2026: tool world, the
                                   # roadmap's external ground truth; and
                                   # the four supplied-item tools an earlier
                                   # round added without moving this set.
                                   "external_truth", "elf_program",
                                   "placement", "reach_program",
                                   "square_table",
                                   # Phase 186: tool rule30 and tool
                                   # conjecture (the Rule 30 study's
                                   # hypothesis engine) and tool derive
                                   # (the formula wheels' derivability).
                                   "hypothesis_tools", "derive_query",
                                   # 13 December 2026: the three supplied
                                   # readings -- the ladder, the census and
                                   # the lexicon.
                                   "nowmoment_ladder", "ghost_census",
                                   "ubp_lexicon",
                                   # 13 December 2026: tool source, whose
                                   # module the set had not named.
                                   "program_register",
                                   # 13 December 2026: Phases 249 and 250 added
                                   # tool rgb space and tool idle without
                                   # moving this set, so it read red until
                                   # Phase 252; and Phase 252 adds tool
                                   # spatial arithmetic, the supplied item's
                                   # encoding, threshold and precedence.
                                   "rgb_space", "idle_parts",
                                   "spatial_arithmetic",
                                   # 15 December 2026 (Phase 292): `tool bit
                                   # cost`, the wobble study's I3 instrument.
                                   "bit_cost",
                                   # 15 December 2026 (Phase 293): `tool layer
                                   # escalation`, the layer-escalation
                                   # instrument; Phase 299: `tool simplex`,
                                   # the exact rational two-phase simplex; and
                                   # Phase 300: `tool tie-forward`, the
                                   # set-capable operations after a tie; and
                                   # Phase 311: `tool recognize` and `tool
                                   # measurement`, the decimal recognizer and
                                   # the approximate-input floor.
                                   "layer_escalation", "exact_simplex",
                                   "tie_forward", "exact_input",
                                   # 16 December 2026: the rotated-rows frame
                                   # tool was missing from this set; then
                                   # Phase 313's vision grid and Phase 314's atlas.
                                   "rotated_frame", "vision_grid",
                                   "cross_domain_atlas",
                                   # Last altered 18 December 2026 (Phase 334):
                                   # the tool set now names the Erdos Lane A tool
                                   # (Phase 330),
                                   # the formula-wheel layer adapter (Phase 332)
                                   # and the v4 self-contained parts (D-009).
                                   "erdos_lane_a", "formula_wheel_adapter",
                                   "now_v4_parts",
                                   # 20 December 2026 (Phase 413): the supplied
                                   # V4 Phase 2 escalation audit.
                                   "nowmoment_escalation",
                                   # 20 December 2026 (Phase 414): the hidden
                                   # memory longer-walk and second-order follow-up.
                                   "hidden_memory_longer",
                                   # 20 December 2026 (Phase 416): the cent
                                   # compiler certificate-gap audit.
                                   "cent_certificate_gaps",
                                   # 20 December 2026 (Phase 417): the cent
                                   # compiler unread-folder audit.
                                   "cent_unread_folders",
                                   # 21 December 2026 (Phase 419): the cent
                                   # compiler derived scale-route audit.
                                   "cent_scale_route",
                                   # 21 December 2026 (Phase 420): the cent
                                   # compiler sqrt route and handoff audit.
                                   "cent_sqrt_route",
                                   # 21 December 2026 (Phase 421): the supplied
                                   # Catenary-Hodge folder 01 exact audit.
                                   "catenary_folder_one",
                                   # 21 December 2026 (Phase 422): the supplied
                                   # leechlean 3_leech_bridge folder audit.
                                   "leech_bridge",
                                   # 21 December 2026 (Phase 423): the supplied
                                   # dimensions_aristotle design-track folder audit.
                                   "design_track",
                                   # 21 December 2026 (Phase 424): the supplied
                                   # wobble Exact Integer Wobble folder audit.
                                   "exact_wobble",
                                   # 21 December 2026 (Phase 425): the supplied
                                   # exact_arithmetic_study Radix Grid folder audit.
                                   "radix_grid",
                                   # 21 December 2026 (Phase 426): the supplied
                                   # exact_arithmetic_study folder audit.
                                   "exact_visibility",
                                   # 21 December 2026 (Phase 427): the supplied
                                   # rgb_study scripts folder audit.
                                   "rgb_scripts",
                                   # 21 December 2026 (Phase 428): the supplied
                                   # rgb_study working folder audit.
                                   "rgb_working",
                                   # 21 December 2026 (Phase 431): the supplied
                                   # consolidated dimensions folder audit.
                                   "dimensions_consolidated_audit",
                                   # 21 December 2026 (Phase 432): the supplied
                                   # leechlean engine folder audit; Phase 433
                                   # (21 December 2026) adds the leechlean demo
                                   # folder audit.
                                   "leech_engine_audit",
                                   "leech_demo_audit",
                                   # 21 December 2026 (Phase 434): the
                                   # pre-registered leechlean diagnostic.
                                   "leech_ablation",
                                   # 21 December 2026 (Phase 435): the supplied
                                   # V4 Phase 1 query loop audit.
                                   "nowmoment_query",
                                   # 21 December 2026 (Phase 436): the supplied
                                   # leechlean round folder audit.
                                   "leech_round",
                                   # 21 December 2026 (Phase 437): the supplied
                                   # dimensions_aristotle RequestProject audit.
                                   "dimensions_request",
                                   # 21 December 2026 (Phase 421): the existing
                                   # tools from Phases 354 and 404-412 were
                                   # missing from this literal set, which made
                                   # this test fail before the new audit.
                                   "leech_lean", "mog", "cohn_elkies",
                                   "coset_extensions", "sortie3_audit",
                                   "sortie4_audit", "sortie5_audit",
                                   "sortie6_audit", "lattice_studies_audit",
                                   # 18 December 2026 (Phase 336): the P7 split.
                                   "sparse_chemistry_p7",
                                   # 23 December 2026 (Phase 479): the wiring
                                   # round's VNA reader and availability census.
                                   "formula_wheel_vna",
                                   "wiring_availability",
                                   # Phase 585 (1 January 2027): the I3 help
                                   # round of thermal_drift_study_v2; and the
                                   # three tools earlier rounds added without
                                   # moving this set (landauer, rule demos,
                                   # mog cube).
                                   "prime_checkpoint", "landauer_thermal",
                                   "rule_induction_demos", "mog_cube"})

    def test_every_tool_names_a_lean_file_and_a_study_that_exist(self):
        # 31 October 2026: a file lost in the October 2026 reorganisation
        # must be recorded in studies/_lean_files_needed.md (the pattern of
        # tests/test_lorentzian_majority.py); a held file is found by
        # constants.lean_file.
        from glm_universal.constants import LEAN_FILES_NEEDED, lean_file
        needed = LEAN_FILES_NEEDED.read_text(encoding="utf-8")

        def present_or_recorded(path, lean):
            if lean:
                return (lean_file(path).is_file()
                        or f"`{path.split('/')[-1]}`" in needed)
            return ((ROOT / path).exists()
                    or f"`{path.split('/')[-1]}`" in needed)

        for t in toolbox.TOOLS:
            with self.subTest(tool=t.name):
                self.assertTrue(present_or_recorded(t.study, False), t.study)
                for f in t.lean:
                    self.assertTrue(present_or_recorded(f, True), f)
        for s in toolbox.SURFACES:
            with self.subTest(surface=s.name):
                self.assertTrue((ROOT / s.study).exists(), s.study)
                for f in s.lean:
                    self.assertTrue((ROOT / "src" / "lean" / f).exists(), f)

    def test_the_cheap_tools_answer_with_their_fragment(self):
        for question, fragment in cc.TOOL_QUESTIONS[:6]:
            with self.subTest(question=question):
                got = toolbox.run_tool(question)
                self.assertTrue(got.ok, got.text)
                self.assertIn(fragment, got.text)

    def test_the_per_declaration_tools(self):
        for question, fragment in cc.TOOL_QUESTIONS[6:]:
            with self.subTest(question=question):
                got = toolbox.run_tool(question)
                self.assertTrue(got.ok, got.text)
                self.assertIn(fragment, got.text)

    def test_refusals_are_named(self):
        self.assertFalse(toolbox.run_tool("tool nonsense").ok)
        self.assertFalse(toolbox.run_tool("tool stability").ok)
        self.assertFalse(toolbox.run_tool("tool tie break No.Such.Name").ok)

    def test_the_catalogue_lists_every_surface_and_tool(self):
        text = toolbox.run_tool("tools").text
        for s in toolbox.SURFACES:
            self.assertIn(s.name, text)
        for t in toolbox.TOOLS:
            self.assertIn(f"tool {t.name}", text)


class TestTheUnionOfWheels(unittest.TestCase):
    """U2-U3 on the declared questions, and the declared junction table."""

    def test_the_junction_table_is_the_declared_one(self):
        self.assertEqual(un.JUNCTIONS, cc.JUNCTIONS_DECLARED)

    def test_every_declared_union_question(self):
        for key, question, expected in cc.UNION_QUESTIONS:
            with self.subTest(key=key):
                verdict, got, reason = es.answer(question)
                if expected == "refuse":
                    self.assertEqual(verdict, "refused", got and got.text)
                else:
                    self.assertEqual(verdict, "answered", reason)
                    self.assertEqual(got.values["formula"], expected)
                    self.assertEqual(got.frame, "union")

    def test_in_wheel_derive_is_unchanged(self):
        verdict, _, _ = es.answer("derive power from pressure and volume "
                                  "flow rate")
        self.assertEqual(verdict, "refused")

    def test_a_refusal_names_the_naive_answer_it_declines(self):
        got = un.derive_across("energy", "mass", "speed_of_light")
        self.assertFalse(got.answered)
        self.assertEqual(got.naive, "2 * mass * speed_of_light^2")
        self.assertIn("photon", got.reason)

    def test_hydraulic_power_names_the_junction(self):
        got = un.derive_across("power", "pressure", "volume_flow_rate")
        self.assertEqual(got.wheels, ("W5", "W6"))
        self.assertIn("force (W5=W6)", got.junctions)

    def test_splitting_only_adds_names(self):
        split, naive = un.split_system(True), un.split_system(False)
        self.assertEqual(len(split.relations), len(naive.relations))
        self.assertGreater(len(split.labels), len(naive.labels))
        self.assertEqual({un.base_name(l) for l in split.labels},
                         set(naive.labels))

    @pytest.mark.exhaustive
    def test_the_census(self):
        got = un.union_census(cc.UNION_LABELS)
        self.assertEqual((got["naive_new"], got["naive_right"],
                          got["naive_wrong"]), (161, 3, 158))
        self.assertEqual((got["licensed_answered"], got["licensed_right"],
                          got["licensed_wrong"]), (3, 3, 0))
        self.assertEqual(got["in_wheel_agree"], got["in_wheel"])


class TestTheCommandLine(unittest.TestCase):

    def _run(self, *args):
        import GLM as cli
        out = io.StringIO()
        code = cli.main(list(args), out=out)
        return code, out.getvalue()

    def test_ask_names_the_surface(self):
        code, text = self._run("-c", "1", "--ask", "tool moonshine", "--ask",
                               "Fraction(1, 3) + Fraction(1, 6)", "--ask",
                               "derive power from pressure and volume flow "
                               "rate across wheels")
        self.assertEqual(code, 0, text)
        self.assertIn("SURFACE toolbox", text)
        self.assertIn("SURFACE python", text)
        self.assertIn("SURFACE engineering", text)
        self.assertIn("pressure * volume_flow_rate", text)

    def test_a_refusal_exits_one(self):
        code, text = self._run("--ask", "derive energy from mass and speed "
                               "of light across wheels")
        self.assertEqual(code, 1)
        self.assertIn("REFUSED", text)


class TestTheSpecification(unittest.TestCase):
    """D8: the Lean file states what the module relies on."""

    def test_the_cited_theorems_exist(self):
        text = LEAN.read_text(encoding="utf-8")
        for name in ("route_cons_none", "route_prefix_none",
                     "route_append_of_some", "route_total", "derivable_mono",
                     "licensed_sound", "not_derivable_of_functional",
                     "emc2_naive", "emc2_refused_split",
                     "emc2_refused_split_photon", "hydraulic_licensed"):
            with self.subTest(name=name):
                self.assertRegex(text, rf"theorem {name}\b")
        self.assertNotIn("sorry", text)

    def test_the_study_exists(self):
        self.assertTrue(STUDY.exists())


class TestTheThreeSuppliedReadings(unittest.TestCase):
    """13 December 2026: the ladder, the census and the lexicon are reached
    by a question -- `tool <name>`, and one English opening each -- and each
    answer states its marks before its figures."""

    TOOLS = ("nowmoment ladder", "ghost census", "ubp lexicon")

    def test_each_answers_through_the_toolbox(self):
        for name in self.TOOLS:
            with self.subTest(tool=name):
                got = toolbox.run_tool("tool " + name)
                self.assertTrue(got.ok, got.text)
                self.assertIn("marks", got.text)
                self.assertIn("met", got.text)

    def test_each_has_one_english_opening(self):
        for name, question in (
                ("nowmoment ladder", "what is the nowmoment ladder"),
                ("ghost census", "what is the ghost census of the MOG"),
                ("ubp lexicon", "read the ubp lexicon")):
            with self.subTest(tool=name):
                self.assertEqual(toolbox.phrase_tool(question),
                                 "tool " + name)

    def test_the_router_answers_a_natural_question(self):
        # The claim of the round: a question typed at GLM.py reaches the
        # module, not only the maintenance line that runs it.
        from glm_universal.runtime.session import GeometricSession
        got = router.route(GeometricSession(), "what is the nowmoment ladder")
        self.assertEqual(got.surface, "toolbox")
        self.assertTrue(got.answered, got.text)
        self.assertIn("nowmoment ladder", got.text)

    def test_the_two_reasoning_modules_are_reached(self):
        # `ghost_census` is a substrate module, which the census does not
        # count; the other two are reasoning modules and were undeclared.
        c = toolbox.wiring_census()
        for name in ("nowmoment_ladder", "ubp_lexicon"):
            with self.subTest(module=name):
                self.assertNotIn(name, c["undeclared"])
