# The idle parts: what nothing runs, and the point each one got

## Tier 0 — the coarse read

**Question.** Which parts of the machine does nothing use — no import, no call,
no question — and for each one, is there a point to it, or does it move aside?

**Verdict.** The tighter rule found five parts the loose one had called used: a
comment or a docstring had counted as a use. Three examples, the `intake/fallback_tests.py` fallback test runner and the
sandbox's attention simulator, are named by a message and the occupant list
only. Each has a reader now, and the count of idle parts is pinned
at zero, so a new one fails a test instead of joining a list nobody reads.

**Deciding figure.** 611 package modules, 7 examples and 55 tools read; 35 of
the 55 tools reached by a question; 5 idle parts under the syntax-tree rule, 0
after; the census costs about 2 s and the test file 15 s.

**Recomputed by.** `glm_universal.reasoning.idle_parts.report`

**Created 13 December 2026 (Phase 250).**
**Last altered 25 December 2026 (repository check: tier-0 block made true against the body).**
**Last altered 13 December 2026 (Phase 251: the rule reads uses, not mentions,
and the five parts it found have a reader).**

---

## 1. The rule

"Pointless" is argued about; "nothing uses it" is measured. So the census uses
the second and never the first:

* **a package module is idle** when no other `.py` file under `src/` or
  `scripts/` *uses* its name. A use is read from the syntax tree, never from
  the words of the file: an import line names it, an identifier or an attribute
  names it, and a name handed to `importlib.import_module` or `__import__`
  names it. A mention in a comment is not in the syntax tree at all; a mention
  in a docstring or a message is not read. Tests are read as part of the set, so
  a test that imports a module is a reader.
* **a tool is idle** when no test file names it **and** no English opening
  reaches it (`toolbox.TOOL_PHRASES`). A test names a tool when a string it
  passes is `"tool <name>"` (the form `run_tool` takes) or is exactly the tool's
  name. Such a tool answers only to a person who already knows its name.

Two exemptions, declared rather than assumed:

* `intake/compat/` — the intake loads one of those by name as a stand-in for a
  script an item names and did not bring (`intake.actions`'s compat rule), so
  the name is a run even though no import line carries it;
* `__init__.py` — not a module of its own.

**What the tighter rule changed.** Phase 250 read a use as "the words of the
file contain the stem", so a comment, a docstring or a message counted. Phase
251 reads the syntax tree instead. Five modules had only a mention:

| module | where the mention was | why no call reached it |
|---|---|---|
| `examples/encoding_poc.py` | its own docstring | nothing imported it |
| `examples/integrated_nrci.py` | a study's prose | nothing imported it |
| `examples/scaled_carriers.py` | a study's prose | nothing imported it |
| `intake/fallback_tests.py` | a message that names it as the runner | the intake runs tests with pytest |
| `sandbox/attention_simulator.py` | the sandbox's own occupant list | the list loads it only when a caller asks |

The cost. A syntax tree for every file cost 10 s, so the census sieves with the
words first — a stem cannot be used without appearing as a word — reads the
import lines without a tree, and parses only a file that could name the stem.
It parses 44 files and runs in about 2 s.

## 2. The list, and the point each one has

| part | what nothing did | the point it has now |
|---|---|---|
| `src/glm_universal/examples/demo_tct.py` | no file named it, and its seventh demo failed from the repository root (a relative data path) | the path is the package's own, so all seven demos run from any directory; a test runs the demo that broke and checks all seven are listed |
| `src/glm_universal/examples/semantic_replacement.py` | no file named it | a test runs its three sections and reads the grounded-graph line |
| `src/glm_universal/examples/encoding_poc.py` | a docstring only | a test runs both carrier builders and reads 118 element and 19 word carriers |
| `src/glm_universal/examples/integrated_nrci.py` | a study's prose only | a test runs its report and reads the three domain counts (726 physics, 118 elements, 19 words) |
| `src/glm_universal/examples/scaled_carriers.py` | a study's prose only | a test runs its report and reads `SCALE=8` and the three domain counts |
| `src/glm_universal/intake/fallback_tests.py` | a message only | a test writes one passing and one failing test file, runs both through it, and reads `1 passed, 0 failed` and `0 passed, 1 failed` |
| `src/glm_universal/sandbox/attention_simulator.py` | the sandbox's occupant list only | a test reads its promotion checklist: 6 of 9 met, and the three that are not are named |
| `tool salvage second`, `tool deep dive`, `tool rgb space` | no test named them; typed only | a test asks each, and a question reaches the rgb space |
| `tool idle` | the census itself | a test asks it and reads its marks |

Two things the census named and did **not** move:

* `intake/compat/phase1_convergence.py` — exempt by the rule above, and named
  in the wobble study;
* the 20 tools no question reaches — each is a diagnostic a session or the
  owner types. They are not idle by this rule, because a test names each one.

**The demo test, cut.** The test ran all seven demos, which costs 58 s, because
the element and Griess demos walk the lattice. `demo_tct.DEMOS` now names every
demo and `demo_tct.main(only)` runs the ones a caller names, so the test runs
`cross domain` — the demo whose data path was wrong — and checks that the list
still holds all seven. The file takes 15 s where it took 58 s or more, and a
demo cannot be dropped without the list changing.

## 3. The marks

| mark | what it claims | met when |
|---|---|---|
| **I1** | no package module is used by nothing | the list is empty |
| **I2** | every tool is named by a test or reached by a question | the list is empty |
| **I3** | the count cannot grow, or fall without the pin | `constants.IDLE_PARTS` equals the count |

**I1, I2 and I3 met** on 13 December 2026. `tools idle` prints them before the
figures (D13), and `python3 -m glm_universal.tools idle` exits 1 when one
misses.

The census read 611 package modules, 7 examples and 55 tools; 35 of the 55 tools
are reached by a question. Because the count is pinned at zero, a new idle part
fails a test instead of joining a list nobody reads.

## 4. The controls

A census that finds nothing must be shown to be able to find something, and a
census that reads uses must be shown not to read mentions. Three controls, all
on a scratch tree of three modules:

* `test_the_census_finds_a_planted_idle_module`: one module is imported, two are
  not, and the census names the two;
* `test_a_comment_or_a_docstring_is_not_a_use`: a script *mentions* one module
  in its docstring and its comment and imports the other; the mentioned one is
  still idle;
* `test_a_name_given_to_an_importer_is_a_use`: a script hands one module's name
  to `importlib.import_module`; that one is not idle.

Without the first, "0 idle parts" would be a claim about the census. Without
the second, the rule would be the loose one again.

## 5. What it does not cover

* **A name built while the code runs is not read.** `importlib.import_module(f"glm_universal.{name}")`
  names no stem the census can see, so a module reached only that way would be
  called idle. No module in the tree is reached that way and nothing else.
* **A part can be used and still be pointless.** A test that calls a function
  and asserts nothing is a reader by this rule. The census counts uses, not
  value.
* **A tool a test names by walking `TOOLS`** is not named by this rule: the
  string it passes is `"tool " + name`, which is no single string the test
  holds. Every tool in the tree passes by a question or by its own name.
* **Stored measurements** are not read here: which take is stale, and which
  command re-takes it, is the cache census, and the owner holds that check
  (12 December 2026).
* **Documents** are not read here. A study with no manifest fails
  `study_manifest --check`; a study with a manifest may still be read by
  nobody, and that question is not measured.
