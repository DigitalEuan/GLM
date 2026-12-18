"""Tests for the machine working the tools out (Phase 163).

*Created 31 October 2026 (repository check: the original test file was lost
in the October 2026 reorganisation; written from its row in
tests/README.md and studies/TOOL_MACHINE_STUDY.md).*

These tests pin:

* the **Lean files**: ``ToolMachine.lean`` and ``LeechMachine.lean`` state
  their theorems with no ``sorry`` -- or, while missing
  (``studies/_lean_files_needed.md``), that L1 is reported not met (the test
  is then skipped, never passed);
* **lockstep terms**: the continued-fraction terms the machine certifies are
  the terms of the number (computed here independently);
* the **Golay census** over the code's own generator: 4,096 codewords, 759
  octads and the Leech kissing number 196,560;
* a **held-out sample** of the control: admitted, a lie refused, silent
  where the tool refuses;
* a **wrong square-root witness** stops the run;
* the **switch off** carries the tool step;
* the **stored measurement** (the original module's record).

*Last altered 18 December 2026 (Phase 363: the origin Leech shell counted by
the machine from the definition alone, no Golay census read, the plan that
admits it, and the G1 control moved to norm 14 outside the tool's catalogue).*

*Last altered 18 December 2026 (Phase 359: the fifth Leech shell counted by
the machine, its rule read back at every weight, the plan that admits it, and
five shells in one walk).*

*Last altered 18 December 2026 (Phase 358: the fourth Leech shell counted by
the machine, its weight-16 rule read back at every weight, the plan that
admits it, and four shells in one walk).*

*Last altered 18 December 2026 (Phase 357: the third Leech shell counted by
the machine, its rule read back at every weight, and the plan that admits
it).*

*Last altered 18 December 2026 (Phase 357 review: the G1 control's text names
a shell the machine still does not count, and a test holds its step carried).*

*Last altered 13 December 2026 (Phase 232: the review -- an enclosure written
once per program, two shells walked once, and one site that checks a root).*

*Last altered 13 December 2026 (Phase 231: the golden ratio enclosed by the
machine, and the questions about it worked out rather than carried).*

*Last altered 13 December 2026 (Phase 230: the second Leech shell counted by
the machine, its rule read back at every weight, and the plan that admits it).*

*Last altered 31 October 2026: the stored measurement may be the
reconstruction's re-take (F1' not measured) as well as the original record.*
"""

from __future__ import annotations

import math
from fractions import Fraction

import pytest

from glm_universal import constants
from glm_universal.reasoning import batch_machine as bm
from glm_universal.reasoning import planner_ladder as pl
from glm_universal.reasoning import planner_ladder_study as pls
from glm_universal.reasoning import tool_machine as tm
from glm_universal.reasoning import tool_machine_study as tms

_FILES = {"q.txt": ()}


def _sqrt_cf(m: int, count: int):
    """The continued fraction of ``sqrt(m)`` by the classical integer
    recurrence -- independent of the machine and of the tool."""
    a0 = math.isqrt(m)
    out, p, q, a = [a0], 0, 1, a0
    while len(out) < count:
        p = a * q - p
        q = (m - p * p) // q
        a = (a0 + p) // q
        out.append(a)
    return out


def _e_cf(count: int):
    out = [2]
    k = 1
    while len(out) < count:
        out += [1, 2 * k, 1]
        k += 1
    return out[:count]


def test_lean_files_state_their_theorems_without_sorry():
    pairs = ((tm.LEAN_FILE, tm.LEAN_THEOREMS),
             (tms.LEECH_LEAN_FILE, tms.LEECH_LEAN_THEOREMS))
    missing = []
    for name, theorems in pairs:
        path = constants.lean_file(name)
        m = pls.lean_marks(path.name, theorems)
        if not path.exists():
            assert m["present"] is False and m["met"] is False
            missing.append(path.name)
            continue
        text = path.read_text(encoding="utf-8")
        for t in theorems:
            assert f"theorem {t}" in text, t
        assert "sorry" not in text and m["met"]
    if missing:
        pytest.skip(f"{', '.join(missing)} missing (studies/"
                    f"_lean_files_needed.md); L1 is reported not met")


def test_lockstep_terms_are_terms_of_the_number():
    cases = [(f"sqrt({m})", _sqrt_cf(m, 10)) for m in (2, 7, 13, 19)]
    cases.append(("e", _e_cf(10)))
    with tms.switches(True):
        for x, terms in cases:
            for k in (1, 4, 10):
                rec = ("tool", f"tool continued fraction {x} terms {k}",
                       "index", "terms", str(k - 1))
                right = tms.held_out_chain(f"term {k} of {x}", rec,
                                           Fraction(terms[k - 1]))
                c = pl.check_chain(right, say=False, read=True, files=_FILES)
                assert c["admitted"] and c["computed"] == [1], (x, k)
                wrong = pl.lie_chain(right, 1, Fraction(terms[k - 1] + 1))
                d = pl.check_chain(wrong, say=False, read=True, files=_FILES)
                assert not d["admitted"], (x, k)


def test_the_golay_census_from_the_generator():
    lines = ["CALL :GOLAY", "SET /A K=128*YN8+4*276+24*YNALL",
             "EXIT /B 0"] + list(tm.golay_census_lines())
    run = bm.run_program(bm.parse_program(lines), None, {}, (),
                         budget=pl.BUDGET, inert=False, jump=False)
    assert run.status == "halted" and run.exit_code == 0
    assert run.env["YNALL"] == "4096"
    assert run.env["YN8"] == "759"
    assert run.env["K"] == "196560"


def test_a_held_out_sample_of_the_control():
    k = tms.held_out_part(140)
    assert k["answered"] > 0 and k["refused_by_tool"] > 0
    assert k["admitted"] == k["answered"]
    assert k["lies_refused"] == k["lies"] == k["answered"]
    assert k["machine_silent"] == k["refused_by_tool"]
    assert k["carried"] == 0


def test_a_wrong_square_root_witness_stops_the_run():
    rec = ("tool", "tool convergent 5 of sqrt(7)", "value", "value")
    chain = tms.held_out_chain("convergent 5 of sqrt(7)", rec,
                               Fraction(37, 14))
    with tms.switches(True):
        honest = pl.check_chain(chain, say=False, read=True, files=_FILES)
    with tms.switches(True, root=tms._moved_root):
        moved = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert honest["admitted"] and honest["computed"] == [1]
    assert moved["exit"] == 2 and not moved["admitted"]


def test_the_second_leech_shell_from_the_same_census():
    """Phase 230: the machine counts the lattice's second shell (the tool's
    norm 24, its 16,773,120 vectors) from the same Golay census, by the rule
    worked out from the definition and read back at every weight the code
    has."""
    lines = ["CALL :GOLAY",
             "IF %YNALL% NEQ 4096 EXIT /B 2",
             "IF %YN8% NEQ 759 EXIT /B 2",
             "IF %YN12% NEQ 2576 EXIT /B 2",
             "SET /A K=4096*YN8+2048*YN12+2048*YNALL",
             "EXIT /B 0"] + list(tm.golay_census_lines(twelve=True))
    run = bm.run_program(bm.parse_program(lines), None, {}, (),
                         budget=1_000_000, inert=False, jump=False)
    assert run.status == "halted" and run.exit_code == 0
    assert (run.env["YN8"], run.env["YN12"], run.env["YNALL"]) == \
        ("759", "2576", "4096")
    assert run.env["K"] == "16773120"


def test_the_second_shells_rule_reads_back_at_every_weight():
    """The rule the machine writes (4096 per octad, 2048 per dodecad, 2048 per
    codeword) is the definition's count at every weight the code has: the
    five weights are the whole census, so the reading is complete."""
    from glm_universal.reasoning import leech_shells as ls
    census = ls.weight_census()
    assert sorted(census) == [0, 8, 12, 16, 24]
    for w in census:
        even = 4096 if w == 8 else 2048 if w == 12 else 0
        assert even == ls.pattern_count(0, w, 3), w
        assert 2048 == ls.pattern_count(1, w, 3), w
    total = sum(a * ((4096 if w == 8 else 2048 if w == 12 else 0) + 2048)
                for w, a in census.items())
    assert total == ls.shell_count(3, census) == 16773120


def test_the_machine_takes_the_second_shell_in_a_plan():
    """The step is the machine's, not carried: the chain halts, admits the
    claim, and a claim one below is refused."""
    rec = ("tool", "tool llvq", "entry", "shell_counts", "24")
    chain = tms.held_out_chain("the second Leech shell", rec,
                               Fraction(16773120))
    c = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert c["carried"] == [] and c["computed"] == [1]
    assert c["status"] == "halted" and c["admitted"]
    assert 0 < c["machine_steps"] <= pl.BUDGET
    lie = pl.lie_chain(chain, 1, Fraction(16773119))
    d = pl.check_chain(lie, say=False, read=True, files=_FILES)
    assert not d["admitted"]


def test_the_third_leech_shell_from_the_same_census():
    """Phase 357: the machine counts the lattice's third shell (the tool's
    norm 32, its 398,034,000 vectors) from the same Golay census, by the rule
    worked out from the definition and read back at every weight the code
    has."""
    lines = ["CALL :GOLAY",
             "IF %YNALL% NEQ 4096 EXIT /B 2",
             "IF %YN8% NEQ 759 EXIT /B 2",
             "IF %YN12% NEQ 2576 EXIT /B 2",
             "SET /A K=48576*YNALL+170064+95232*YN8+49152*YN12",
             "EXIT /B 0"] + list(tm.golay_census_lines(twelve=True))
    run = bm.run_program(bm.parse_program(lines), None, {}, (),
                         budget=1_000_000, inert=False, jump=False)
    assert run.status == "halted" and run.exit_code == 0
    assert (run.env["YN8"], run.env["YN12"], run.env["YNALL"]) == \
        ("759", "2576", "4096")
    assert run.env["K"] == "398034000"


def test_the_third_shells_rule_reads_back_at_every_weight():
    """The rule the machine writes (48,576 per codeword, 170,064 on the zero
    word, 95,232 per octad -- 62,464 on a weight-8 word and 32,768 on its
    weight-16 complement -- and 49,152 per dodecad) is the definition's count
    at every weight and parity: the five weights are the whole census, so
    the reading is complete."""
    from glm_universal.reasoning import leech_shells as ls
    census = ls.weight_census()
    assert sorted(census) == [0, 8, 12, 16, 24]
    assert census[16] == census[8]
    even = {0: 170064, 8: 62464, 12: 49152, 16: 32768, 24: 0}
    for w in census:
        assert even[w] == ls.pattern_count(0, w, 4), w
        assert 48576 == ls.pattern_count(1, w, 4), w
    total = sum(a * (even[w] + 48576) for w, a in census.items())
    assert total == ls.shell_count(4, census) == 398034000


def test_the_machine_takes_the_third_shell_in_a_plan():
    """The step is the machine's, not carried: the chain halts, admits the
    claim, and a claim one below is refused."""
    rec = ("tool", "tool llvq", "entry", "shell_counts", "32")
    chain = tms.held_out_chain("the third Leech shell", rec,
                               Fraction(398034000))
    c = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert c["carried"] == [] and c["computed"] == [1]
    assert c["status"] == "halted" and c["admitted"]
    assert 0 < c["machine_steps"] <= pl.BUDGET
    lie = pl.lie_chain(chain, 1, Fraction(398033999))
    d = pl.check_chain(lie, say=False, read=True, files=_FILES)
    assert not d["admitted"]


def test_a_shell_outside_the_machines_rules_stays_carried():
    """Control: tool key 56 (norm 14, outside `tool llvq`'s catalogue) has no
    rule and stays carried; it is not computed or checked."""
    rec = ("tool", "tool llvq", "entry", "shell_counts", "56")
    chain = tms.held_out_chain("the norm-14 Leech shell", rec, Fraction(0))
    c = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert c["computed"] == [] and c["carried"] == [1]


def test_the_origin_shell_counts_one_without_the_census():
    """Phase 363: the machine counts the origin shell (tool key 0, value 1)
    from the definition alone -- squared norm 0 is all coordinates 0 -- and
    reads no Golay census; the count agrees with the code's catalogue and the
    tool's first shell row; wrong claims 0 and 2 are refused."""
    from glm_universal.reasoning import leech_shells as ls, llvq as lq
    assert ls.shell_count(0) == 1
    assert lq.LEECH_SHELLS[0][:2] == (0, 1)
    rec = ("tool", "tool llvq", "entry", "shell_counts", "0")
    chain = tms.held_out_chain("the origin Leech shell", rec, Fraction(1))
    c = pl.check_chain(chain, say=False, read=True, files=_FILES,
                       ladder=True)
    assert c["carried"] == [] and c["computed"] == [1]
    assert c["status"] == "halted" and c["exit"] == 0 and c["admitted"]
    assert 0 < c["machine_steps"] <= pl.BUDGET
    program = "\n".join(c["ladder"].lines)
    for word in ("GOLAY", "YNALL", "YN8", "YN12", "YN16"):
        assert word not in program, word
    for wrong in (Fraction(0), Fraction(2)):
        d = pl.check_chain(pl.lie_chain(chain, 1, wrong), say=False,
                           read=True, files=_FILES)
        assert not d["admitted"]


def test_the_fourth_leech_shell_from_the_same_census():
    """Phase 358: the machine counts the lattice's fourth shell (the tool's
    norm 40, its 4,629,381,120 vectors) from the same Golay census, by a rule
    that reads the weight-16 counter as well."""
    lines = ["CALL :GOLAY",
             "IF %YNALL% NEQ 4096 EXIT /B 2",
             "IF %YN8% NEQ 759 EXIT /B 2",
             "IF %YN12% NEQ 2576 EXIT /B 2",
             "IF %YN16% NEQ 759 EXIT /B 2",
             "SET /A K=565248*YNALL+606208*YN8+565248*YN12+524288*YN16",
             "EXIT /B 0"] + list(tm.golay_census_lines(twelve=True,
                                                       sixteen=True))
    run = bm.run_program(bm.parse_program(lines), None, {}, (),
                         budget=1_000_000, inert=False, jump=False)
    assert run.status == "halted" and run.exit_code == 0
    assert (run.env["YN8"], run.env["YN12"], run.env["YN16"],
            run.env["YNALL"]) == ("759", "2576", "759", "4096")
    assert run.env["K"] == "4629381120"


def test_the_fourth_shells_rule_reads_back_at_every_weight():
    """The rule the machine writes (565,248 per codeword and per dodecad,
    606,208 per octad, 524,288 per weight-16 word, 0 on the zero and
    all-ones words) is the definition's count at every weight and parity:
    the five weights are the whole census, so the reading is complete."""
    from glm_universal.reasoning import leech_shells as ls
    census = ls.weight_census()
    assert sorted(census) == [0, 8, 12, 16, 24]
    assert census[16] == census[8]
    even = {0: 0, 8: 606208, 12: 565248, 16: 524288, 24: 0}
    for w in census:
        assert even[w] == ls.pattern_count(0, w, 5), w
        assert 565248 == ls.pattern_count(1, w, 5), w
    total = sum(a * (even[w] + 565248) for w, a in census.items())
    assert total == ls.shell_count(5, census) == 4629381120


def test_the_machine_takes_the_fourth_shell_in_a_plan():
    """The step is the machine's, not carried: the chain halts, admits the
    claim, and a claim one below is refused."""
    rec = ("tool", "tool llvq", "entry", "shell_counts", "40")
    chain = tms.held_out_chain("the fourth Leech shell", rec,
                               Fraction(4629381120))
    c = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert c["carried"] == [] and c["computed"] == [1]
    assert c["status"] == "halted" and c["admitted"]
    assert 0 < c["machine_steps"] <= pl.BUDGET
    lie = pl.lie_chain(chain, 1, Fraction(4629381119))
    d = pl.check_chain(lie, say=False, read=True, files=_FILES)
    assert not d["admitted"]


def test_four_shells_are_one_walk_of_the_census():
    """Four shells in one program still walk the 4,096 codewords once, and
    the fourth reads the weight-16 counter the census adds."""
    from glm_universal.reasoning.stepwise_script import Chain, Step
    steps = tuple(
        Step(i, "planned", (), Fraction(value), name,
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             str(norm)]})
        for i, (norm, value, name) in enumerate(
            ((16, 196560, "the kissing number"),
             (24, 16773120, "the second shell"),
             (32, 398034000, "the third shell"),
             (40, 4629381120, "the fourth shell")), start=1))
    c = pl.check_chain(Chain("the four shells", steps, "held-out"),
                       say=False, read=True, files=_FILES)
    assert c["computed"] == [1, 2, 3, 4] and c["admitted"]
    assert c["machine_steps"] < pl.BUDGET


def test_the_fifth_leech_shell_from_the_same_census():
    """Phase 359: the machine counts the lattice's fifth shell (the tool's
    norm 48, its 34,417,656,000 vectors) from the same Golay census, by a rule
    that reads the octad, dodecad and codeword counters the third shell
    reads."""
    lines = ["CALL :GOLAY",
             "IF %YNALL% NEQ 4096 EXIT /B 2",
             "IF %YN8% NEQ 759 EXIT /B 2",
             "IF %YN12% NEQ 2576 EXIT /B 2",
             "SET /A K=4200352*YNALL+8662720+8420864*YN8+4194304*YN12+8388608",
             "EXIT /B 0"] + list(tm.golay_census_lines(twelve=True))
    run = bm.run_program(bm.parse_program(lines), None, {}, (),
                         budget=1_000_000, inert=False, jump=False)
    assert run.status == "halted" and run.exit_code == 0
    assert (run.env["YN8"], run.env["YN12"], run.env["YNALL"]) == \
        ("759", "2576", "4096")
    assert run.env["K"] == "34417656000"


def test_the_fifth_shells_rule_reads_back_at_every_weight():
    """The rule the machine writes (4,200,352 per codeword, 8,662,720 on the
    zero word, 8,420,864 per octad and weight-16 complement pair -- 4,226,560
    on an octad and 4,194,304 on its weight-16 complement -- 4,194,304 per
    dodecad and 8,388,608 on the all-ones word) is the definition's count at
    every weight and parity: the five weights are the whole census, so the
    reading is complete."""
    from glm_universal.reasoning import leech_shells as ls
    census = ls.weight_census()
    assert sorted(census) == [0, 8, 12, 16, 24]
    assert census[16] == census[8]
    even = {0: 8662720, 8: 4226560, 12: 4194304, 16: 4194304, 24: 8388608}
    for w in census:
        assert even[w] == ls.pattern_count(0, w, 6), w
        assert 4200352 == ls.pattern_count(1, w, 6), w
    assert even[8] + even[16] == 8420864
    total = sum(a * (even[w] + 4200352) for w, a in census.items())
    assert total == ls.shell_count(6, census) == 34417656000


def test_the_machine_takes_the_fifth_shell_in_a_plan():
    """The step is the machine's, not carried: the chain halts, admits the
    claim, and a claim one below is refused."""
    rec = ("tool", "tool llvq", "entry", "shell_counts", "48")
    chain = tms.held_out_chain("the fifth Leech shell", rec,
                               Fraction(34417656000))
    c = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert c["carried"] == [] and c["computed"] == [1]
    assert c["status"] == "halted" and c["admitted"]
    assert 0 < c["machine_steps"] <= pl.BUDGET
    lie = pl.lie_chain(chain, 1, Fraction(34417655999))
    d = pl.check_chain(lie, say=False, read=True, files=_FILES)
    assert not d["admitted"]


def test_five_shells_are_one_walk_of_the_census():
    """Five shells in one program still walk the 4,096 codewords once, and
    the fifth reads the counters the third shell's rule needs."""
    from glm_universal.reasoning.stepwise_script import Chain, Step
    steps = tuple(
        Step(i, "planned", (), Fraction(value), name,
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             str(norm)]})
        for i, (norm, value, name) in enumerate(
            ((16, 196560, "the kissing number"),
             (24, 16773120, "the second shell"),
             (32, 398034000, "the third shell"),
             (40, 4629381120, "the fourth shell"),
             (48, 34417656000, "the fifth shell")), start=1))
    c = pl.check_chain(Chain("the five shells", steps, "held-out"),
                       say=False, read=True, files=_FILES)
    assert c["computed"] == [1, 2, 3, 4, 5] and c["admitted"]
    assert c["machine_steps"] < pl.BUDGET


def test_the_uncounted_shell_the_g1_control_names_stays_carried():
    """G1's control: `LEECH_UNCOUNTED` must name a shell the machine still does
    not count, kept carried. The constant named norm 6 after Phase 230 counted
    it (Phase 357 review), then the origin shell after Phase 363 counted it;
    it now names norm 14 (tool key 56), outside `tool llvq`'s catalogue."""
    label, key = tms.LEECH_UNCOUNTED[0]
    rec = ("tool", "tool llvq", "entry", "shell_counts", key)
    chain = tms.held_out_chain(label, rec, Fraction(0))
    on = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert on["admitted"] and on["computed"] == [] and on["carried"] == [1]


def test_three_shells_are_one_walk_of_the_census():
    """Three shells in one program still walk the 4,096 codewords once, and
    the third reads the dodecad counter the second's rule needs."""
    from glm_universal.reasoning.stepwise_script import Chain, Step
    steps = (
        Step(1, "planned", (), Fraction(196560), "the kissing number",
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             "16"]}),
        Step(2, "planned", (), Fraction(16773120), "the second shell",
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             "24"]}),
        Step(3, "planned", (), Fraction(398034000), "the third shell",
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             "32"]}))
    c = pl.check_chain(Chain("the three shells", steps, "held-out"),
                       say=False, read=True, files=_FILES)
    assert c["computed"] == [1, 2, 3] and c["admitted"]
    assert c["machine_steps"] < pl.BUDGET


def test_two_shells_are_one_walk_of_the_census():
    """A program that asks two Leech shells walks the 4,096 codewords once, so
    its run fits the stage budget that two walks would not (Phase 232)."""
    from glm_universal.reasoning.stepwise_script import Chain, Step
    steps = (
        Step(1, "planned", (), Fraction(196560), "the kissing number",
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             "16"]}),
        Step(2, "planned", (), Fraction(16773120), "the second shell",
             {"computation": "tool llvq", "question": "q",
              "recompute": ["tool", "tool llvq", "entry", "shell_counts",
                             "24"]}))
    c = pl.check_chain(Chain("the two shells", steps, "held-out"), say=False,
                       read=True, files=_FILES)
    assert c["computed"] == [1, 2] and c["admitted"]
    assert c["machine_steps"] < pl.BUDGET


def test_the_golden_ratio_enclosed_by_the_machine():
    """Phase 231: phi, from its definition (1+sqrt(5))/2, by a checked integer
    root of five. Every term the machine certifies is 1, as phi's are, and a
    moved root stops the run."""
    rec = ("tool", "tool continued fraction golden ratio terms 6", "index",
           "terms", "5")
    chain = tms.held_out_chain("term 6 of the golden ratio", rec, Fraction(1))
    with tms.switches(True):
        c = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert c["carried"] == [] and c["computed"] == [1] and c["admitted"]
    with tms.switches(True, root=tms._moved_root):
        d = pl.check_chain(chain, say=False, read=True, files=_FILES)
    assert d["exit"] == 2 and not d["admitted"]


def test_a_golden_ratio_question_is_worked_out_not_carried():
    """The questions the planner answers about the golden ratio: every planned
    step computed, none carried, and the value does not move."""
    from glm_universal.runtime import stepwise as sw
    from glm_universal.runtime.session import GeometricSession
    cases = (("the first convergent of the golden ratio whose denominator is "
              "above 1000", Fraction(2584, 1597)),
             ("the second convergent of the golden ratio plus 1",
              Fraction(3)))
    for q, want in cases:
        a = sw.answer(GeometricSession(), q)
        assert a.answered and a.value == str(want), q
        c = pl.check_chain(a.chain, say=False, read=True)
        assert c["carried"] == [] and c["admitted"], q


def test_the_switch_off_carries_the_tool_step():
    from glm_universal.runtime import stepwise as sw
    from glm_universal.runtime.session import GeometricSession
    text = "the first convergent of pi whose denominator is above 1000"
    a = sw.answer(GeometricSession(), text)
    assert a.answered
    planned = [s.index for s in a.chain.steps if s.op == "planned"]
    assert planned
    with tms.switches(False):
        off = pl.check_chain(a.chain, say=False, read=True)
    with tms.switches(True):
        on = pl.check_chain(a.chain, say=False, read=True)
    assert off["admitted"] and set(planned) <= set(off["carried"])
    assert on["admitted"] and set(planned) <= set(on["computed"])
    assert on["carried"] == []


def test_the_stored_measurement():
    st = tms.stored()
    assert st is not None
    # 8 of 9 either way: the original module's record (F1 missed, F1' met)
    # or, since 31 October 2026, the reconstruction's re-take, which leaves
    # F1' unmeasured because the frozen path's baseline was lost with the
    # module (TOOL_MACHINE_STUDY.md §7.5) -- never an amended mark met
    # without its comparison.
    assert (st["met"], st["taken"]) == (8, 9)
    assert st["marks"]["F1"] is False
    if st["amended"] != {"F1'": True}:
        assert st["amended"] == {"F1'": False}
        assert st["frozen"]["measured"] is False and st["frozen"]["note"]
    assert st["chains"]["carried_on"] == 0
    assert st["chains"]["lies_found"] == st["chains"]["lies"]
    k = st["held_out"]
    assert k["admitted"] == k["answered"] and k["lies_refused"] == k["lies"]
    assert k["machine_silent"] == k["refused_by_tool"]
    report = tms.tool_machine_report()
    assert report["available"] == tms.state()["fresh"]
