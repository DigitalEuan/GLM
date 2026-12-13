# The idle parts: what nothing runs, and the point each one got

## Tier 0 — the coarse read

**Question.** Which parts of the machine does nothing run — no import, no test,
no question — and for each one, is there a point to it, or does it move aside?

**Verdict.** The tree was tighter than it looked and five things were idle.
Two examples were named by nothing, and one of them no longer ran: its last
demo read the element data by a relative path and failed from the repository
root. Three tools answered only to a person who already knew their names. Each
part now has a point that a test holds, and the count of idle parts is pinned
at zero, so a new one fails the test instead of joining a list nobody reads.

**Deciding figure.** 611 package modules, 7 examples and 55 tools read; 5 idle
parts before the round, 0 after; 35 of the 55 tools reached by a question.

**Recomputed by.** `glm_universal.reasoning.idle_parts.report`

**Created 13 December 2026 (Phase 250).**

---

## 1. The rule

"Pointless" is argued about; "nothing runs it" is measured. So the census uses
the second and never the first:

* **a package module is idle** when no other `.py` file under `src/` or
  `scripts/` names its stem. Tests count as readers, so a test is a point.
* **a tool is idle** when no test file names it **and** no English opening
  reaches it (`toolbox.TOOL_PHRASES`). Such a tool answers only to a person who
  already knows its name.

Two exemptions, declared rather than assumed:

* `intake/compat/` — the intake loads one of those by name as a stand-in for a
  script an item names and did not bring (`intake.actions`'s compat rule), so
  the name is a run even though no import line carries it;
* `__init__.py` — not a module of its own.

## 2. The list

| part | what nothing did | the point it has now |
|---|---|---|
| `src/glm_universal/examples/demo_tct.py` | no file named it, and its seventh demo failed from the repository root (a relative data path) | the path is the package's own, so all seven demos run from any directory; `tests/test_idle_parts.py` runs them and reads `ALL DEMOS VERIFIED` |
| `src/glm_universal/examples/semantic_replacement.py` | no file named it | the test runs its three sections and reads the grounded-graph line, so the measurement it prints cannot rot |
| `tool salvage second` | no test named it; typed only | the test asks it, and fails if the line stops answering |
| `tool deep dive` | no test named it; typed only | the test asks it |
| `tool rgb space` | new the same day (Phase 249), no test yet | the test asks it and reads its opening |
| `tool idle` | the census itself | the test asks it and reads its marks |

Two things the census named and did **not** move:

* `intake/compat/phase1_convergence.py` — exempt by the rule above, and named
  in the wobble study;
* the 20 tools no question reaches — each is a diagnostic a session or the
  owner types. They are not idle by this rule, because a test names each one.

## 3. The marks

| mark | what it claims | met when |
|---|---|---|
| **I1** | no package module is named by nothing | the list is empty |
| **I2** | every tool is named by a test or reached by a question | the list is empty |
| **I3** | the count cannot grow, or fall without the pin | `constants.IDLE_PARTS` equals the count |

**I1, I2 and I3 met** on 13 December 2026. `tools idle` prints them before the
figures (D13), and `python3 -m glm_universal.tools idle` exits 1 when one
misses.

## 4. The control

A census that finds nothing must be shown to be able to find something.
`test_the_census_finds_a_planted_idle_module` builds a scratch tree of two
modules, one naming the other, and requires the census to name the one nothing
names. Without that, "0 idle parts" would be a claim about the census, not
about the tree.

## 5. What it does not cover

* **A part can be named and still be pointless.** A test that calls a function
  and asserts nothing, or a document that names a module, is a reader by this
  rule. The census counts readers, not value.
* **Stored measurements** are not read here: which take is stale, and which
  command re-takes it, is the cache census, and the owner holds that check
  (12 December 2026).
* **Documents** are not read here. A study with no manifest fails
  `study_manifest --check`; a study with a manifest may still be read by
  nobody, and that question is not measured.

*Last altered 13 December 2026 (Phase 250: created).*
