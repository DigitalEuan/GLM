"""Tests for the machine reading what it carries (Phase 153).

*Created 31 October 2026 (repository check: the original test file was lost
in the October 2026 reorganisation; written from its row in
tests/README.md and studies/CARRIED_READ_STUDY.md).*

*Last altered 6 December 2026 (the machine-reading round's L1: the membership
line, ``@<set>.<row>=member;`` -- one line parsed back to the pair it was
written from, read inside a file of entries, and the register files the
machine writes read as no memberships, which is what keeps the kind additive).*

These tests pin:

* the **Lean file**: ``CarriedRead.lean`` states the theorems of §1 and has
  no ``sorry``;
* the **register files**: unique keys; ``FIND`` finds an entry and not its
  altered value; the element snapshot agrees with the loaded register;
* **one chain with reads**: admitted, with register reads, question reads
  and computed steps; a lie at a register read found at its own step and
  rolled back;
* the **typed planner** and **field** gates: an honest answer admitted, an
  altered one refused as ``MACHINE_DRIFT``;
* the **stored measurement** and its marks.

*Last altered 28 December 2026 (T12 bookkeeping): the stored measurement
records T1 as not met, with two extremum typed questions in its failures;
the live typed check now admits both, so a re-take is the full carried-read
measurement and is recorded as still owed here.*
"""

from __future__ import annotations

from glm_universal import constants
from glm_universal.reasoning import batch_machine as bm
from glm_universal.reasoning import carried_read_study as crs
from glm_universal.reasoning import planner_ladder as pl
from glm_universal.reasoning import register_files as rf
from glm_universal.reasoning import typed_ladder as tl

TEXT = "what is the atomic number of iron times 2"

_memo: dict = {}


def _session():
    if "session" not in _memo:
        from glm_universal.runtime.session import GeometricSession
        _memo["session"] = GeometricSession()
    return _memo["session"]


def _files():
    return rf.register_files(_session())


def _chain():
    if "chain" not in _memo:
        from glm_universal.runtime import stepwise as sw
        a = sw.answer(_session(), TEXT)
        assert a.answered, TEXT
        _memo["chain"] = a.chain
    return _memo["chain"]


def _run(lines, files):
    return bm.run_program(bm.parse_program(lines), None, files, (),
                          budget=10000, inert=False, jump=False)


def test_lean_file_states_the_theorems_without_sorry():
    text = constants.lean_file(crs.LEAN_FILE).read_text(encoding="utf-8")
    for name in crs.LEAN_THEOREMS:
        assert f"theorem {name}" in text, name
    assert "sorry" not in text


def test_register_files_have_unique_keys():
    reg = _files()
    assert reg["tables"] and sum(t["entries"] for t in reg["tables"]) > 0
    for t in reg["tables"]:
        lines = reg["files"][t["path"]]
        keys = [x.split("=", 1)[0] for x in lines]
        assert len(keys) == len(set(keys)) and t["duplicated"] == 0
        assert all(x.startswith("@") and x.endswith(";") for x in lines)
    names = {t["table"] for t in reg["tables"]}
    assert not names & set(rf.NOT_REGISTERS)


def test_find_finds_an_entry_and_not_its_altered_value():
    reg = _files()
    path = rf.table_path("element")
    line = rf.entry_line("Fe", "z", 26)
    assert line == "@Fe.z=26;" and line in reg["files"][path]
    found, altered = crs.find_programs(path, (line,))
    files = {path: reg["files"][path]}
    assert _run(found, files).exit_code == 0
    assert _run(altered, files).exit_code == 0       # the altered one unseen
    miss = [f'FIND "@Fe.z=27;" < {path} || EXIT /B 2', "EXIT /B 0"]
    assert _run(miss, files).exit_code == 2


def test_the_element_snapshot_agrees_with_the_register():
    snap = _files()["snapshot"]
    assert snap["pairs"] > 0 and snap["agree"] == snap["pairs"]
    assert snap["differ"] == []


def test_one_chain_with_reads_is_admitted():
    chain = _chain()
    c = pl.check_chain(chain, say=False, read=True)
    assert c["admitted"]
    assert c["read_register"] and c["read_question"]
    assert len(chain.steps) in c["computed"]
    assert c["carried"] == []


def test_a_register_lie_is_found_at_its_step_and_rolled_back():
    chain = _chain()
    c = pl.check_chain(chain, say=False, read=True)
    k = c["read_register"][-1]
    d = pl.check_chain(pl.lie_chain(chain, k, chain.steps[k - 1].value + 1),
                       say=False, read=True)
    assert d["first_drift"] == k
    assert d["exit"] == 2
    assert not d["promoted"] and d["rolled_back"]


def test_the_typed_planner_gate():
    from glm_universal.runtime import semantic_plan as sp
    planned = sp.plan_question(_session(), "what is the gcd of 12 and 18")
    c = tl.plan_check(planned)
    assert c is not None and c["admitted"] and c["refusal"] == ""
    assert c["last_computed"]
    lie = tl.typed_lie(c["chain"])
    d = pl.check_chain(lie, say=False, read=True)
    assert not d["admitted"]
    assert d["first_drift"] == len(lie.steps)


def test_the_field_gate():
    held = _session().field_surface.field("z", "Fe")
    assert held.table == "element"
    c = tl.field_check(held, files=_files()["files"])
    assert c["admitted"] and c["refusal"] == "" and c["read_register"] == [1]
    d = tl.field_check(held, files=_files()["files"],
                       value=tl.field_lie(held.value))
    assert not d["admitted"] and d["refusal"] == tl.REFUSAL == "MACHINE_DRIFT"


def test_a_membership_line_says_one_thing():
    """L1 of ``studies/MACHINE_READING_STUDY.md`` §3: the line parses.

    One membership line says which set a row belongs to and nothing else: it
    parses back to the pair it was written from, inside a file of ordinary
    register entries, and a line whose value is not ``member`` is not a
    membership (it is whatever else it says).
    """
    line = rf.membership_line("concrete_end", "air")
    assert line == "@concrete_end.air=member;"
    assert rf.membership(line) == ("concrete_end", "air")
    entries = ["@air.mass=29;", line, "@concrete_end.water=member;"]
    assert rf.memberships(entries, "concrete_end") == ("air", "water")
    assert rf.memberships(entries, "abstract_end") == ()
    assert rf.membership_sets(entries) == {"concrete_end": ("air", "water")}
    assert rf.membership("@air.mass=29;") is None
    assert rf.membership("@concrete_end.air=absent;") is None


def test_a_whole_set_reads_back_with_its_members():
    """L2 of ``studies/MACHINE_READING_STUDY.md`` §3: a set, not one line.

    The declared slice of the supplied radix grid -- numerators and
    denominators 1..24 -- read as one file: 251 of its 576 cells are base-10
    exact, the file says so 251 times, and the set reads back whole and in
    order.
    """
    assert rf.SLICE == (24, 24)
    rows = rf.slice_rows()
    assert len(rows) == 251
    lines = rf.membership_file("radix_exact", rows)
    assert len(lines) == 251
    read = rf.read_membership(lines, "radix_exact")
    assert read["refusal"] is None and read["declared"] is True
    assert read["members"] == rows


def test_the_three_refusals_are_named():
    """M2: each of §2's refusals is refused, with its own reason.

    A set the machine does not declare, a row outside that set's declared
    universe, and a set with no line at all.  A row inside the universe that
    is not declared a member is an answer rather than a refusal -- the file is
    what the machine reads, and the rule is the control beside it.
    """
    lines = rf.membership_file("radix_exact", rf.slice_rows())
    assert rf.read_membership(lines, "no_such_set")["refusal"] == \
        rf.UNKNOWN_SET
    assert rf.read_membership(["@radix_exact.25/2=member;"],
                              "radix_exact")["refusal"] == \
        rf.ROW_NOT_IN_SET
    assert rf.read_membership(["@air.mass=29;"],
                              "radix_exact")["refusal"] == rf.EMPTY_SET
    inside = rf.read_membership(["@radix_exact.1/3=member;"], "radix_exact")
    assert inside["refusal"] is None and inside["members"] == ("1/3",)


def test_a_store_rewrite_makes_the_record_stale():
    """The record's digest covers the stores its answers read (M5's pin).

    A pass that runs while a measurement store is being re-taken is not a
    parity statement. The digest covers the per-study `_data/*.json` stores, so
    writing one makes the record `stale` and removing it makes it `current`
    again.
    """
    from glm_universal.reasoning import machine_reading_frozen as frozen
    stores = frozen.store_digest()
    assert stores, "the tree must hold stored measurements"
    assert frozen.state()["verdict"] == "current"
    probe = (frozen.Path(frozen.__file__).resolve().parent.parent
             / next(iter(stores))).parent / "_probe_state.json"
    probe.write_text("{}", encoding="utf-8")
    try:
        assert frozen.state()["verdict"] == "stale"
    finally:
        probe.unlink()
    assert frozen.state()["verdict"] == "current"


def test_the_record_and_the_censuses_are_not_each_other_sources():
    """The cycle is broken: each side is a record, not an input to the other.

    The machine-reading record digested the two evidence censuses, while each
    census counted the record among the stores its answers quoted, so
    re-taking either side made the other stale and neither could be current
    (observed in both directions on 8 December 2026). The record excludes the
    two census stores by name, and each census excludes the record from what
    it quotes. Every other store is still covered, which is the guard.
    """
    from glm_universal.reasoning import machine_reading_frozen as frozen
    from glm_universal.reasoning import evidence_model_study as ems
    from glm_universal.reasoning import evidence_in_use_study as eiu
    stores = frozen.store_digest()
    assert "reasoning/_data/evidence_model_study.json" not in stores
    assert "reasoning/_data/evidence_in_use_study.json" not in stores
    assert stores, "every other store is still covered"
    for module in (ems, eiu):
        assert any(p.name == "machine_reading_baseline.json"
                   for p in module._DOWNSTREAM)
    assert any(p.name == "evidence_in_use_study.json" for p in ems._DOWNSTREAM)


def test_removing_one_membership_line_moves_exactly_one_row():
    """M6: the perturbation is one line, and the movement is one member.

    Removing one membership line from a set the planner reads leaves the
    universe alone and drops exactly the row the line named: no other row moves,
    none appears, and the order of the rest is kept. The answer is the file's
    read, so the count the planner says moves with it -- 95 to 94 for
    `electronegativity_present`, 251 to 250 for `radix_exact`.
    """
    for name, total in (("electronegativity_present", 95),
                        ("radix_exact", 251)):
        rule, universe, rows = rf.SETS[name]
        whole = rf.membership_file(name, rows())
        before = rf.read_membership(whole, name)
        assert len(before["members"]) == total
        victim = before["members"][3]
        kept = tuple(line for line in whole
                     if not line.startswith(f"@{name}.{victim}="))
        assert len(whole) - len(kept) == 1
        after = rf.read_membership(kept, name)
        assert after["refusal"] is None
        assert len(after["members"]) == total - 1
        assert set(before["members"]) - set(after["members"]) == {victim}
        assert set(after["members"]) - set(before["members"]) == set()
        assert after["members"] == tuple(m for m in before["members"]
                                         if m != victim)
        assert universe() >= set(after["members"])


def test_a_declared_set_cannot_shadow_a_carrier(monkeypatch=None):
    """A set is read only where no carrier answered.

    A set declared under a name a register already holds -- here ``carbon`` --
    must not steal the describe: the carrier is the answer, and the set branch
    is reached only after carrier resolution has declined.
    """
    from glm_universal.runtime.session import GeometricSession
    sets = dict(rf.SETS)
    sets["carbon"] = sets["electronegativity_present"]
    saved = rf.SETS
    try:
        rf.SETS = sets
        session = GeometricSession()
        answer = session.ask("describe carbon").answer or ""
        assert "set carbon" not in answer
        assert answer.startswith("C (chemistry)"), answer
        assert session.ask("describe electronegativity_present").answer.startswith(
            "set electronegativity_present")
    finally:
        rf.SETS = saved


def test_each_declared_set_carries_its_own_universe():
    """A second set, read against its own universe rather than the radix one.

    `electronegativity_present` is the element register's rows that record the
    field: 95 of its 118 symbols. It reads whole, and the two sets refuse each
    other's rows -- an element symbol is not a cell of the radix slice and
    `25/2` is not a symbol -- which is exactly what a single shared universe
    would have got wrong.
    """
    assert set(rf.SETS) == {"radix_exact", "electronegativity_present"}
    members = rf.element_present_rows()
    assert len(members) == 95
    assert rf.element_universe() == frozenset(rf.snapshot_element_rows())
    read = rf.read_membership(
        rf.membership_file("electronegativity_present", members),
        "electronegativity_present")
    assert read["refusal"] is None and read["members"] == members
    assert rf.read_membership(["@electronegativity_present.25/2=member;"],
                              "electronegativity_present")["refusal"] == \
        rf.ROW_NOT_IN_SET
    assert rf.read_membership(["@radix_exact.Au=member;"],
                              "radix_exact")["refusal"] == \
        rf.ROW_NOT_IN_SET


def test_the_slice_agrees_with_the_decimal_route_cell_for_cell():
    """M3: the set the machine reads by rule is the set base 10 resolves.

    Two routes to the same 576 cells: the factor rule (the reduced denominator
    has only 2s and 5s) and the grid's own arithmetic (long division reaches
    remainder 0 within its twelve places).  They must agree on every cell, not
    on a sample -- and the declared slice is the one the study pre-registers.
    """
    n_max, d_max = rf.SLICE
    assert (n_max, d_max) == (24, 24)
    disagreements = [(n, d) for n in range(1, n_max + 1)
                     for d in range(1, d_max + 1)
                     if rf.base_ten_exact(n, d) != rf.slice_terminates(n, d)]
    assert disagreements == []
    assert sum(1 for n in range(1, n_max + 1)
               for d in range(1, d_max + 1)
               if rf.slice_terminates(n, d)) == len(rf.slice_rows())


def test_a_register_file_with_no_membership_line_still_parses():
    """M1's second half: the new kind is additive.

    A file of the register files the machine already writes contains no
    membership line, and reading it for memberships finds none rather than
    failing -- so adding the line kind cannot change what an existing file
    reads as.
    """
    files = rf.register_files()["files"]
    assert files
    for lines in files.values():
        assert all(rf.membership(line) is None for line in lines)
        assert rf.membership_sets(lines) == {}


def test_the_stored_measurement_and_its_marks():
    assert crs.state()["verdict"] == "current"
    r = crs.carried_read_report()
    assert r["available"]
    marks = r["marks"]
    recorded = {"T1"}
    for name in ("R1", "R2", "C1", "C2", "C3", "C4", "C5", "T1", "T2", "S1",
                 "S2"):
        if name in recorded:
            assert not marks[name], name
        else:
            assert marks[name], name
    c, t, f = r["chains"], r["typed"], r["fields"]
    assert c["admitted"] == c["chains"] > 0
    assert c["reg_found"] == c["reg_lies"] > 0
    assert c["q_found"] == c["q_lies"] - c["q_in_question"]
    assert t["admitted"] <= t["said"] > 0 and t["refused"] == t["lies"]
    if recorded:
        assert t["said"] - t["admitted"] == len(t["failures"])
    assert f["admitted"] == f["read"] > 0 and f["refused"] == f["lies"]
    assert r["registers"]["duplicated"] == 0
    # F1 is reported, never assumed: met only when measured
    assert marks["F1"] == bool(r["frozen"]["measured"] and
                               r["frozen"]["same_text"] ==
                               r["frozen"]["texts"] > 0)
