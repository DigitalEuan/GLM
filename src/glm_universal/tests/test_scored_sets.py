"""Tests for ``evaluation.scored_sets`` -- the three sets and their five rates.

*Created 14 December 2026 (Phase 275, `BUILD_ORDER.md` #3).

*Last altered 21 December 2026 (Phase 440, SCORED_SETS_TWO_STUDY: all 51
contract refusal cases must declare their own cause from the nature of the
question, with every cause a declared kind).*

*Last altered 14 December 2026 (Phase 277: the committed report's day is checked
as a day, not as one date, so the next `--store` run does not fail this file).*

*Last altered 14 December 2026 (Phase 276: the calibration tally counts rows by
position, a report is stored and read back, and the committed report is the one
the dashboard reads).*

The live figures are taken by the command, not here: a test that ran 401 fresh
interpreters would cost more than the work it guards.  What is pinned is the
part a figure depends on -- the sets are the committed ones, the causes are
declared, the scoring rule is the declared one, and the arithmetic of a rate
and of the split is exact.
"""

import json
from datetime import date

from glm_universal.evaluation import scored_sets as sets


def test_the_three_sets_are_the_committed_ones():
    """A scored set is read from its source, never written again here."""
    from glm_universal.evaluation import heldout
    from glm_universal.evaluation.cases import CASES
    contract = sets.set_items(sets.CONTRACT)
    held = sets.set_items(sets.HELD_OUT)
    adversarial = sets.set_items(sets.ADVERSARIAL)
    assert len(contract) == len(CASES) == 245
    assert sum(1 for c in CASES if c.expect == "refusal") == 51
    assert sum(1 for item in contract if item.expect is None) == 51
    assert len(held) == len(heldout.PARAPHRASES) + len(heldout.COMPOSITIONS) \
        == 90
    assert len(adversarial) == len(heldout.ADVERSARIAL) + len(heldout.STRESS) \
        == 67
    assert [item.question for item in contract][:2] == [
        case.question for case in CASES][:2]


def test_the_contract_fragments_are_matched_case_insensitively():
    """The harness lowercases its fragments; an upper-case one scores wrong.

    ``analogy-alkali`` declares ``Mg`` and the machine answers ``... Be :
    Mg``; a fragment kept in its own case would not be found, and the first
    run of this module scored 29 such right answers wrong because of it.  A
    case that holds the corpus count cache runs alone.
    """
    contract = {item.key: item for item in sets.set_items(sets.CONTRACT)}
    assert contract["analogy-alkali"].expect == ("mg",)
    assert all(fragment == fragment.lower()
               for item in contract.values()
               for fragment in (item.expect or ()) + item.forbids)
    assert sets.score(contract["analogy-alkali"], True,
                      "Li : Na :: Be : Mg") == "correct"
    assert contract["corpus-define"].heavy
    assert sum(1 for item in contract.values() if item.heavy) == 5


def test_only_the_paraphrases_declare_groups():
    """Three phrasings of one question is a group; a lone question is not."""
    held = sets.set_items(sets.HELD_OUT)
    groups = {item.group for item in held if item.group}
    assert len(groups) == 20
    assert sum(1 for item in held if item.group) == 60
    assert all(not item.group for item in sets.set_items(sets.ADVERSARIAL))


def test_every_declared_cause_is_a_declared_kind():
    assert sets.EXPECTED_CAUSE
    assert all(cause in sets.CAUSE_WORDS
               for cause in sets.EXPECTED_CAUSE.values())
    #  Every declared cause belongs to a question of a set this module runs.
    known = {item.key for name in sets.SET_ORDER
             for item in sets.set_items(name)}
    assert set(sets.EXPECTED_CAUSE) <= known


def test_every_contract_refusal_declares_its_own_cause():
    """All 51 contract refusals declare a cause read from the question."""
    contract = sets.set_items(sets.CONTRACT)
    refusals = [item for item in contract if item.expect is None]
    assert len(refusals) == 51
    assert all(item.cause in sets.CAUSE_WORDS for item in refusals)
    assert len({item.cause for item in refusals}) >= 7


def test_the_scoring_rule_is_the_held_out_rule():
    """The rule of ``heldout.score_answer``, with the set's forbids added."""
    answerable = sets.ScoredItem(sets.HELD_OUT, "x", "q", ("4",))
    refusable = sets.ScoredItem(sets.ADVERSARIAL, "y", "q", None)
    assert sets.score(answerable, True, "the answer is 4") == "correct"
    assert sets.score(answerable, True, "the answer is 5") == "wrong"
    assert sets.score(answerable, False, "refused") == "refused"
    assert sets.score(refusable, False, "refused: unknown subject") == \
        "correct-refusal"
    assert sets.score(refusable, True, "42") == "wrong"
    forbidden = sets.ScoredItem(sets.CONTRACT, "z", "q", ("holds",),
                                ("does not hold",))
    assert sets.score(forbidden, True, "holds") == "correct"
    assert sets.score(forbidden, True, "holds; does not hold") == "wrong"


def test_the_five_rates_and_the_split_are_exact():
    """One set of four answers: every rate is a written fraction."""
    rows = [
        {"key": "a", "group": "g1", "cause": "", "question": "q",
         "note": "", "expect": ["4"], "verdict": "correct",
         "class": "derive", "surface": "planner", "reader": "typed planner",
         "plan": "arithmetic", "text": "= 4", "error": ""},
        {"key": "b", "group": "g1", "cause": "", "question": "q",
         "note": "", "expect": ["5"], "verdict": "refused",
         "class": "", "surface": "planner", "reader": "grammar",
         "plan": "", "text": "refused: unknown subject", "error": ""},
        {"key": "c", "group": "g2", "cause": "no-register", "question": "q",
         "note": "", "expect": None, "verdict": "correct-refusal",
         "class": "", "surface": "planner", "reader": "grammar",
         "plan": "", "text": "no register holds that", "error": ""},
        {"key": "d", "group": "g2", "cause": "no-register", "question": "q",
         "note": "", "expect": None, "verdict": "correct-refusal",
         "class": "", "surface": "planner", "reader": "grammar",
         "plan": "", "text": "names no carrier in any enabled domain",
         "error": ""},
        {"key": "e", "group": "g3", "cause": "", "question": "q",
         "note": "", "expect": ["7"], "verdict": "correct",
         "class": "table", "surface": "planner", "reader": "typed planner",
         "plan": "field", "text": "7", "error": ""},
    ]
    got = sets._tally(sets.HELD_OUT, rows)
    assert got["items"] == 5 and got["answerable"] == 3
    assert got["verdicts"] == {"correct": 2, "wrong": 0, "refused": 1,
                              "correct-refusal": 2}
    assert got["rates"]["safe-coverage"] == {"fraction": "4/5",
                                             "percent": "80.00", "of": 5}
    assert got["rates"]["unexpected-refusals"] == {"fraction": "1/3",
                                                   "percent": "33.33",
                                                   "of": 3}
    assert got["rates"]["confident-wrong"] == {"fraction": "0/5",
                                               "percent": "0.00", "of": 5}
    #  Two refusals, both of a question whose cause is declared: both name it.
    assert got["rates"]["refusal-reason-calibration"] == {
        "fraction": "2/2", "percent": "100.00", "of": 2}
    #  g1 disagrees, g2 and g3 agree: 2 of 3 groups kept their verdict.
    assert got["rates"]["paraphrase-stability"] == {"fraction": "2/3",
                                                    "percent": "66.66",
                                                    "of": 3}
    assert got["split"] == {"answers": 2, "derive": 1, "table": 1,
                            "address": 0, "no plan": 0, "recall": 1}


def test_the_calibration_tally_counts_rows_by_position():
    """Two refusals with the same text are two rows, never one.

    The same refusal text names a wrong-domain cause; the first question
    declares that cause and the second declares another, so the tally is 1 of
    2 and the uncalibrated row is named.  A tally that compared rows by value
    could let one row stand for another.
    """
    def row(key: str, cause: str) -> dict:
        return {"key": key, "group": "", "cause": cause, "question": "q",
                "note": "", "expect": None, "verdict": "correct-refusal",
                "class": "", "surface": "planner", "reader": "grammar",
                "plan": "", "text": "refused: not an integer", "error": ""}

    rows = [row("a", "wrong-domain"), row("b", "no-register")]
    got = sets._tally(sets.ADVERSARIAL, rows)
    assert got["rates"]["refusal-reason-calibration"] == {
        "fraction": "1/2", "percent": "50.00", "of": 2}
    assert got["refusals_named_any_cause"]["fraction"] == "2/2"
    assert [r["key"] for r in got["uncalibrated"]] == ["b"]


def test_a_report_is_stored_and_read_back(tmp_path):
    """`--store` and `--eval` share one file; a missing or broken one is none."""
    rows = [{"key": "a", "group": "", "cause": "", "question": "q",
             "note": "", "expect": ["4"], "verdict": "correct",
             "class": "derive", "surface": "planner",
             "reader": "typed planner", "plan": "arithmetic", "text": "= 4",
             "error": ""}]
    got = sets.scored_report(names=(sets.HELD_OUT,), runs={
        sets.HELD_OUT: {"rows": rows, "seconds": 0}})
    assert got["taken"] == date.today().isoformat()
    target = sets.save(got, tmp_path / "report.json")
    assert sets.load(target) == json.loads(target.read_text())
    assert sets.load(tmp_path / "absent.json") is None
    (tmp_path / "broken.json").write_text("{not json", encoding="utf-8")
    assert sets.load(tmp_path / "broken.json") is None
    assert sets.stored_path().name == "scored_sets_report.json"
    text = sets.render(got)
    assert "read from the stored report," in text
    assert date.today().isoformat() in text


def test_the_committed_report_is_the_one_the_dashboard_reads():
    """The stored report is in the tree, with a day, and all three sets.

    The day is checked as a shape and an order, never as one date: a later
    `--store` run writes a new day, and a test pinned to one day would fail the
    run it exists to guard.
    """
    got = sets.load()
    assert got is not None
    taken = date.fromisoformat(got["taken"])
    assert taken.isoformat() == got["taken"]
    assert taken <= date.today()
    assert got["fresh"] is False
    assert set(got["sets"]) == set(sets.SET_ORDER)


def test_a_set_with_no_answerable_question_divides_by_nobody():
    rows = [{"key": "a", "group": "", "cause": "", "question": "q",
             "note": "", "expect": None, "verdict": "correct-refusal",
             "class": "", "surface": "planner", "reader": "grammar",
             "plan": "", "text": "nothing", "error": ""}]
    got = sets._tally(sets.ADVERSARIAL, rows)
    assert got["rates"]["unexpected-refusals"] == {"fraction": "0/0",
                                                   "percent": "0.00",
                                                   "of": 0}
    assert got["rates"]["paraphrase-stability"]["fraction"] == "0/0"
    assert got["split"]["answers"] == 0


def test_the_report_prints_the_five_rates_and_the_split():
    rows = [{"key": "a", "group": "g1", "cause": "", "question": "q",
             "note": "", "expect": ["4"], "verdict": "correct",
             "class": "derive", "surface": "planner", "reader": "typed "
             "planner", "plan": "arithmetic", "text": "= 4", "error": ""}]
    got = sets.scored_report(names=(sets.HELD_OUT,), jobs=1,
                             runs={sets.HELD_OUT: {"rows": rows,
                                                   "seconds": 0}})
    text = sets.render(got)
    for label in ("safe coverage", "unexpected refusals", "confident-wrong",
                  "refusal reasons calibrated", "paraphrase stability",
                  "derive vs recall"):
        assert label in text
    assert "held-out-language -- 1 questions" in text
    assert "1 answers: derive 1, table 0, address 0, no plan 0" in text
    assert "not right: none" in text


def test_one_question_through_the_router_names_its_reader_and_plan():
    """The record a child interpreter prints carries the split's evidence."""
    got = sets._ask_payload("is 91 prime?")
    assert got["answered"] is True
    assert got["surface"] == "planner"
    assert got["reader"] == "typed planner"
    assert got["plan"] == "prime"
    assert got["class"] == "derive"
