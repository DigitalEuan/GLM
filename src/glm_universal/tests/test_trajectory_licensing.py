"""M1 to M5 of ``CONVERSATION_LICENSING_STUDY.md`` §2: the declared chains,
their tags and their demotions by cause; the control and the answers given up;
the amended M2; and the proposer read under both rules.

*Created 7 December 2026 (the conversation-licensing round, M1).*

*Last altered 7 December 2026 (M2′ settled and re-read; M4 and M5 read under the
supplied ``nearest-held`` rule as well as the declared ``midpoint-exact`` one.)*
"""

from __future__ import annotations

from glm_universal.reasoning import trajectory_licensing as tl
from glm_universal.runtime import GeometricSession


def test_the_declared_set_holds_both_outcomes():
    """M1: at least one chain is demoted and at least one is left untouched."""
    result = tl.measure()
    assert result["m1_holds"], result
    assert len(result["demoted"]) == 4, result["demoted"]
    assert len(result["untouched"]) == 3, result["untouched"]
    assert result["demoted"] == ["typed-refused", "absent", "derivation", "mixed"]
    assert result["untouched"] == ["lookup", "lookups", "typed-admitted"]


def test_the_control_chain_is_untouched_byte_for_byte():
    """M2's control, read as M1 needs it: an all-licensed chain keeps its steps."""
    reading = tl.read_chain(tl.CHAINS[0])
    assert reading.untouched
    assert [l.tag for l in reading.licences] == [tl.REGISTERED]
    assert reading.withdrawn == ()


def test_the_absent_name_is_refused_by_the_register_itself():
    """The demotion is the register's, not a label: it refuses the name."""
    session = GeometricSession()
    assert not tl.held(session, "flux")
    reading = tl.read_chain(tl.CHAINS[4], session)
    assert [l.tag for l in reading.licences] == [tl.UNLICENSED]
    assert reading.licences[0].cause == "register-refuses:flux"


def test_a_claimed_relation_is_admitted_by_the_machines_own_check():
    """A typed relation is a tag the verifier earns, and a demotion when refused."""
    session = GeometricSession()
    admitted = tl.read_chain(tl.CHAINS[2], session)
    refused = tl.read_chain(tl.CHAINS[3], session)
    assert [l.tag for l in admitted.licences] == [tl.TYPED_RELATION]
    assert admitted.licences[0].cause == "relation-admitted:force:weight"
    assert [l.tag for l in refused.licences] == [tl.UNLICENSED]
    assert refused.licences[0].cause == "relation-not-admitted:energy:torque"


def test_a_derivation_no_path_can_test_is_demoted_with_that_cause():
    """The fourth tag stays declared and cannot be admitted here: said, not hidden."""
    reading = tl.read_chain(tl.CHAINS[5])
    assert [l.tag for l in reading.licences] == [tl.UNLICENSED]
    assert reading.licences[0].cause == "derivation-untestable:force:momentum"
    assert tl.measure()["tags"][tl.DERIVED] == 0


def test_strict_mode_withdraws_what_follows_the_step_it_refuses():
    """The unlicensed step stops the chain: the steps after it are withdrawn."""
    reading = tl.read_chain(tl.CHAINS[6])
    assert [l.tag for l in reading.licences] == [
        tl.REGISTERED, tl.UNLICENSED, tl.REGISTERED]
    assert reading.unlicensed == (1,)
    assert reading.withdrawn == ("energy",)


def test_every_demotion_carries_one_of_the_declared_causes():
    result = tl.measure()
    assert set(result["causes"]) == {
        "register-refuses:flux",
        "relation-not-admitted:energy:torque",
        "derivation-untestable:force:momentum",
    }
    assert sum(result["causes"].values()) == 4


def test_m2_control_is_byte_for_byte_on_every_all_licensed_chain():
    """M2's control: strict and loose agree exactly where nothing is unlicensed."""
    result = tl.m2_m3()
    assert result["control"] == ["lookup", "lookups", "typed-admitted"]
    assert result["control_identical"] == result["control"]
    for name in result["control"]:
        assert (result["answers"][name]["strict"]["text"]
                == result["answers"][name]["loose"]["text"])


def test_m2_demotes_every_unlicensed_step_and_no_other_without_a_cause():
    """M2's 'no fewer' and the operative half of 'no more'."""
    result = tl.m2_m3()
    assert result["m2_holds"]
    assert result["missing"] == []
    assert result["excess"] == []


def test_m2_is_not_exact_as_declared_and_the_extra_step_is_named():
    """The measured refutation: one licensed step is withdrawn as unreachable."""
    result = tl.m2_m3()
    assert not result["m2_exact"]
    assert result["unreachable"] == ["mixed:2"]


def test_m3_every_answer_given_up_names_the_step_that_licensed_nothing():
    result = tl.m2_m3()
    assert result["m3_holds"]
    assert [g["chain"] for g in result["given_up"]] == [
        "typed-refused", "derivation", "mixed"]
    for given in result["given_up"]:
        assert given["refused_at"] is not None
        assert "->" in given["refused_step"] and "(" in given["refused_step"]
        assert given["answer"].startswith("answer: ")


def test_m3_the_loose_mode_still_gives_the_answer_strict_gives_up():
    result = tl.m2_m3()
    mixed = result["answers"]["mixed"]
    assert mixed["strict"]["status"] == "refused"
    assert mixed["loose"]["status"] == "answered"
    assert "answer: energy" in mixed["loose"]["text"]
    absent = result["answers"]["absent"]
    assert absent["loose"]["status"] == "refused"


def test_m4_every_proposal_reaches_a_verdict_with_its_coordinates():
    result = tl.m4_m5()
    assert result["m4_holds"]
    assert result["total"] == 4
    assert result["unnamed"] == [] and result["unheld"] == []
    for proposal in result["proposals"]:
        assert proposal["verdict"] in ("admitted", "refused")
        if proposal["verdict"] == "refused":
            assert proposal["difference"]
            assert proposal["cause"].startswith("no-carrier-at-coordinate:")
        else:
            assert proposal["difference"] == []
            assert proposal["cause"].startswith("register-holds-at-coordinate:")


def test_m4_an_admitted_proposal_names_a_carrier_the_register_holds():
    """An admission is a lookup: both admitted proposals name the source itself."""
    from glm_universal.runtime import GeometricSession
    session = GeometricSession()
    result = tl.m4_m5(session)
    admitted = [p for p in result["proposals"] if p["verdict"] == "admitted"]
    assert [p["chain"] for p in admitted] == ["absent", "mixed"]
    for proposal in admitted:
        assert tl.held(session, proposal["carrier"])
        assert proposal["carrier"] == proposal["source"]


def test_m5_the_count_has_a_denominator_and_the_refusals_are_named():
    result = tl.m4_m5()
    assert result["m5_holds"]
    assert (result["admitted"], result["refused"], result["total"]) == (2, 2, 4)
    refused = [p for p in result["proposals"] if p["verdict"] == "refused"]
    assert [p["chain"] for p in refused] == ["typed-refused", "derivation"]
    assert [len(p["difference"]) for p in refused] == [3, 2]


def test_m5_distances_are_exact_fractions_not_floats():
    result = tl.m4_m5()
    for proposal in result["proposals"]:
        numerator, _, denominator = proposal["distance2"].partition("/")
        assert numerator.lstrip("-").isdigit() and denominator.isdigit()


def test_m2_amended_states_the_cause_of_every_demotion():
    """M2′: every demotion has a stated cause, and none escapes the demotion."""
    result = tl.m2_m3()
    assert result["m2_amended"]
    assert result["unstated"] == []
    causes = {f"{d['chain']}:{d['step']}": d["cause"] for d in result["demotions"]}
    assert len(causes) == 5
    assert causes["mixed:2"] == "unreachable-after:1:register-refuses:flux"
    assert set(causes.values()) == {
        "relation-not-admitted:energy:torque",
        "register-refuses:flux",
        "derivation-untestable:force:momentum",
        "unreachable-after:1:register-refuses:flux",
    }


def test_m4_the_supplied_rule_proposes_the_nearest_held_carrier():
    """The item's own rule: nearest held carrier to the midpoint, as written."""
    reading = tl.m4_m5()["readings"][tl.NEAREST]
    assert (reading["total"], reading["made"]) == (4, 2)
    assert (reading["admitted"], reading["refused"]) == (2, 0)
    assert reading["not_expressible"] == ["absent:0", "mixed:1"]
    assert reading["carriers"] == ["energy", "force"]
    assert reading["m4_holds"] and reading["m5_holds"]


def test_m5_under_the_supplied_rule_no_proposal_adds_a_carrier():
    """Every admitted carrier is one the register holds, and an endpoint."""
    session = GeometricSession()
    reading = tl.m4_m5(session)["readings"][tl.NEAREST]
    assert reading["unheld"] == []
    for proposal in reading["proposals"]:
        if proposal["verdict"] != "admitted":
            assert proposal["verdict"] == "not-expressible"
            assert proposal["distance2"] == "n/a"
            continue
        assert tl.held(session, proposal["carrier"])
        assert proposal["carrier"] in (proposal["source"], proposal["target"])
        assert proposal["difference"]          # the midpoint is not that carrier


def test_the_two_rules_differ_in_what_they_call_the_same_coordinate():
    """Same midpoint, same nearest carrier; refusal or admission is the rule."""
    result = tl.m4_m5()
    readings = result["readings"]
    exact = {f"{p['chain']}:{p['step']}": p for p in readings[tl.EXACT]["proposals"]}
    nearest = {f"{p['chain']}:{p['step']}": p for p in readings[tl.NEAREST]["proposals"]}
    for key, carrier in (("typed-refused:0", "energy"), ("derivation:0", "force")):
        assert exact[key]["verdict"] == "refused"
        assert nearest[key]["verdict"] == "admitted"
        assert exact[key]["carrier"] == nearest[key]["carrier"] == carrier
        assert exact[key]["distance2"] == nearest[key]["distance2"]
    assert result["m4_holds"] and result["m4_holds_supplied"]
    assert result["m5_holds"] and result["m5_holds_supplied"]
