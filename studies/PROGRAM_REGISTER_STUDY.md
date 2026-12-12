# The program-text register — where a name is written, checked against the source

## Tier 0 — the coarse read

**Question.** The roadmap's P6 asks for a program-text register of structured facts — module, definition name, imports, signature, source span — and for lexical, structural and dependency-based addressing to be measured against the current syntax-only geometry, on a held-out set, with zero confident wrong file claims and a refusal when the structural and source evidence disagree. Does a register built from the tree's own source locate a definition's file exactly, refine the lexical answer with the import graph, and refuse when its index and the source no longer agree?

**Verdict.** The register covers the tree's own source: 11,788 definitions in 599 files, each with its module, kind, signature, first docstring line, absolute imports and span, and a declared sample of 120 entries re-read from its files. It answers all 30 unique-name queries with the file that writes the name, and all 30 shared-name queries through the calling module's imports, with 0 wrong answers; the whole-word lexical baseline answers none of the 30 shared queries with a single file. 20 entries whose span no longer matches the source are refused as disagreements rather than answered, nothing in the index is a float, and the register is on the answering path as `tool source`.

**Deciding figure.** 11,788 definitions in 599 files; 30 of 30 unique names and 30 of 30 shared names answered, 0 wrong; 20 of 20 disagreeing entries refused; 6 of 6 marks.

**Recomputed by.** `glm_universal.reasoning.program_register.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`program_register.py`](../src/glm_universal/reasoning/program_register.py)
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md`, P6, byte as supplied
**Created 11 December 2026** (the marks of §2 were written before the module named above existed).
**Last altered 12 December 2026** (Phase 222: the figures of §3, §4 and §4.1 re-taken — 11,788 definitions in 599 files, 8,743 names, 1,049 shared; the sample moved with the tree, so the text check's two exclusions are now checked by name).
**Last altered 12 December 2026** (the independent text check of §4; §7: an ambiguous name asked in English now shows the refusal that names the files).
**Last altered 11 December 2026** (the measurement of §4 taken; §5 to §7 written from it).

---

## 1. What the item offers, and what is taken from it

The roadmap's P6 says the program-text experiment "demonstrates locality rather than understanding", and gives the cure: "First add a real program-text register with structured facts: module, definition name, imports, type signature, theorem dependencies, syntax tree features, and source span. Then compare lexical, structural, and dependency-based addressing against the current syntax-only geometry."

Its promotion criteria are three: "on a held-out set of definitions, require zero confident wrong file claims, an independently measured improvement over lexical search, and a refusal when structural and source-index evidence disagree."

This round takes P6, and only P6. P5 gave it the source to check against (`EXTERNAL_TRUTH_STUDY`): the tree's own files, read as text, with a digest each.

The theorem dependencies of the roadmap's list are not in the Python register: the tree's Python holds no theorem. They stay in the Lean side, and §6 says so.

## 2. The marks, declared before the module is written

Six marks. Each is a count, so a miss is a number and not an opinion.

| mark | what it claims | met when |
|---|---|---|
| **R1** | the register covers the source, and its spans hold | the index holds one entry per definition the files declare, 0 entries with a required field missing; a declared sample of 120 entries (every *k*-th of the sorted ids) re-reads from its file to the same name at the same line, 120 of 120 |
| **R2** | a name written in one file is answered with that file | the 30 declared unique-name queries answer correctly, 30 of 30, 0 wrong |
| **R3** | the import graph resolves a name written in several files | at least 25 of the 30 declared shared-name queries answer the calling module's file, 0 wrong; and the lexical baseline answers none of the 30 with a single file |
| **R4** | a register that disagrees with the source is refused, not answered | 20 declared entries, their span altered, are each refused with the disagreement named; 20 of 20 refused, 0 answered |
| **R5** | the index is exact and deterministic | no value in the index is a float; two builds over the same tree give the same file digests, 1 of 1 |
| **R6** | the register is on the answering path | `tool source` answers a unique name with its file, resolves a shared name through its module, and refuses an ambiguous name by naming the files; 3 of 3 |

Declared with the marks, before the code:

* **The source is the package's own Python**, every `.py` below `src/glm_universal/` outside `tests/`, `_data/`, `wheels/` and `__pycache__/`. The scope is a rule, not a hand-picked list, so the register cannot be tuned by leaving a file out.
* **What a query is.** A *unique* query names a definition whose name is written in exactly one file, and the answer is that file. A *shared* query names a definition written in several files **and** a module that imports one of them, and the answer is the file of the definition that module imports. The 30 of each are fixed by a declared rule — `QUERY_RULE` in the module: sorted names, every *k*-th for the unique set; for the shared set, the modules in sorted order, each taking its first name it imports from one of the files that write it — so the sets are fixed before any answer is read.
* **The lexical baseline is a whole-word token search** over the same files: every file whose text contains the name as a word. It is the baseline the roadmap names, and it is measured on the same 60 queries.
* **What "wrong" means.** An answer that is not the expected file is wrong, whatever the reason. A refusal is not wrong; it is counted apart, as the refusal contract requires.
* **No float is built anywhere** (D7). Counts are integers, digests are hex strings, and a span is three integers.
* **The Lean files and their theorem dependencies are out of this round** (§6).

## 3. The register

One entry per definition at module level or in a class body, and each carries nine fields:

| field | what it holds, for `reasoning/intervals.py`'s `Interval` |
|---|---|
| `id` | `glm_universal.reasoning.intervals:Interval` |
| `module` | `glm_universal.reasoning.intervals` |
| `qualname` | `Interval`, and `Interval.__init__` for a member |
| `name` | `Interval` |
| `kind` | `class`, `function` or `async function` |
| `signature` | the arguments, from `ast.unparse` — `(lo, hi)` for that class, the bases for a class |
| `summary` | the first line of the docstring, or empty |
| `imports` | the file's imports, each as an absolute dotted name, so a relative `from ..reasoning import intervals` is stored as `glm_universal.reasoning.intervals` and `…intervals.Interval` |
| `span` | `[file, first line, last line]`, read from the tree |

Beside the entries the index keeps each file's SHA-256 and each module's file and imports. The file is the authority: `agree(entry)` re-reads the entry's file and checks that the name still starts at the entry's first line and ends at its last. `locate` calls it before any claim, so a register that has drifted from the source refuses instead of answering.

## 4. The measurement

`measure()` builds the index, answers the 60 declared queries, and checks the six marks. The reading taken on 11 December 2026:

| mark | figure | met |
|---|---|---|
| **R1** | 11,788 entries and 11,788 definitions counted by a second traversal; 0 entries with a required field missing; 120 of 120 sampled spans re-read | met |
| **R2** | 30 of 30 unique names answered, 0 wrong, 0 refused | met |
| **R3** | 30 of 30 shared names answered through the import graph, 0 wrong; the lexical baseline answers 0 of the 30 with a single file | met |
| **R4** | 20 of 20 altered spans refused as disagreements, 0 answered | met |
| **R5** | no float in the index; two builds give the same 599 digests | met |
| **R6** | `tool source` answers, resolves and refuses: 3 of 3 | met |

Six of six marks. The register holds 11,788 definitions in 599 files, 8,743 distinct names, of which 1,049 are written in more than one file. The `unique` count in the module is 30 and the `shared` count 30, as declared; no query answered a file other than the one expected.

Two examples, read from the same measurement:

* **A shared name.** `__getattr__` is written in three files. Asked with the module `glm_universal.__init__`, the register answers `runtime/__init__.py` and states the evidence: "glm_universal.__init__ imports glm_universal.runtime". The lexical search returns three files and cannot choose.
* **A unique name.** `ABSORPTION` is written once, in `reasoning/law_absorption.py`; both the register and the lexical search answer it, and the register adds the span.

### 4.1 The same 60 answers, read from the file text

A mark that is checked by the code that made the claim is the code agreeing
with itself. So the 60 answers were read again by a second route that shares
nothing with the register: no `ast`, no entry, no import graph. Three tests in
`test_program_register.py` do it, and each reads the files as words.

* **The span.** The line the register claims is read as text and must start a
  `def` or a `class` naming the query: **60 of 60**.
* **The dependency.** For each shared query the calling module's file is read
  as text — its import statements, with the continuation lines joined by hand
  — and one of them must name the module that writes the answer: **30 of 30**.
* **The file count.** The text search for a `def` or `class` naming the name
  finds exactly one file for **30 of the 30** unique names sampled today. The
  places where the register's declared scope leaves a word out are still in the
  tree, and the test checks them by name rather than by sample: `fit` is also
  written inside two function bodies in `reasoning/colour_induction.py` (not a
  module-level or class-body definition), and `top_of` is also written inside a
  synthesised script held as a string constant in
  `reasoning/stepwise_script.py` (not code). The text search says *these words
  occur*; the register says *this declaration is written here*, and the extra
  hits are the difference. Neither name is in the 30 of today, which is why the
  sampled clause reads 30 of 30 and the clause is not the whole check.

No answer moved. The check is the register's evidence confirmed from outside it,
and the two disagreements are named rather than tuned away.

## 5. The three addressings, and the baseline

The roadmap asks for lexical, structural and dependency-based addressing to be compared.

* **Lexical.** A whole-word search over the file texts. On the 60 declared queries it answers a single file for every unique name and for none of the shared names: 30 of 60. It is the baseline the register is measured against, and R3's third clause is that it answers none of the shared 30.
* **Dependency.** The import graph. It is what answers the shared 30: a candidate is licensed when the queried module imports the candidate's module, or imports the name itself from it. R3 measures it: 30 of 30, 0 wrong.
* **Structural.** The signature, the kind and the docstring line are stored, and the span check uses them; but no query in this set carries a signature, so the structural evidence answers **0 of the 60** — a name alone fixes no signature. The structural facts are kept for the questions that do carry one — *which definition of this module has this signature* — and that reading is not taken this round (§6).

The current syntax-only geometry is not measured again here. Its own study records what it can do: 503 of 576 correct and 13 wrong on supplied programs, and a second reading that removes the wrong answers at the cost of refusals (`SECOND_READING_STUDY`). It addresses a program's structure, and it cannot name the file a declaration is written in, which is the claim this register makes. The two are not rivals on the same query: the fence the roadmap put round the geometry — "it must not be allowed to make file-level claims without corroborating source metadata" — is this register, and `tool source` makes the file claim with the source itself as the corroboration.

## 6. What this round does not do

* **No Lean theorem dependencies.** The roadmap's list includes them; this register is Python. A Lean register needs the build tree and the owner's build record, and the audit's `AxiomAuditAll.lean` is the place such a claim is checked.
* **No Lean owed, and the intake says so.** The roadmap's record carries `lean_not_owed` for P6 against this study (12 December 2026): a count and a refusal over one tree is not a proposition, so the build has no claim of P6's to check, and the record's two Lean stages pass as owed nothing. `intake lean-defer` was refused, as it must be — the record names no Lean file.
* **No structural query set.** §5 says what it is worth and why it is not measured: 0 of 60 by construction.
* **No syntax-only geometry on files.** §5 quotes its record rather than re-running it; a file-level reading of the geometry would be a different experiment, and the roadmap forbids the geometry from making that claim without this register.
* **The answering path is one tool.** `tool source` and three English openings reach the register. Nothing else in the router uses it yet; the roadmap's promotion criteria do not ask for more, and the refusal contract is unchanged.
* **The register is not written to disk.** It is built from the tree on each call, in about 47 seconds on this machine (46,838 milliseconds measured over 599 files); a stored copy would be a second source of truth, and the source is what a claim is checked against.

## 7. Asking for it

`tool source` prints the census; `tool source <name>` answers the file that writes the name; `tool source <module> <name>` resolves the name through that module's imports. English openings: "where is X written", "where is X defined", "where is X declared", "which file defines X", "which file holds X", "which file writes X".

An English opening the register answers is kept, as before. A `tool source`
opening it cannot answer keeps the refusal, and this is the one place the
router's rule is narrowed: the files that write an ambiguous name *are* the
answer to *which file defines X*, so `which file defines Interval` returns
`source: refused -- 'Interval' is ambiguous: it is written in ...` with every
file named, instead of falling back to the planner's refusal. The narrowing is
one tool deep — `asked.startswith("tool source ")` in `router._phrased_tool` —
so every other opening keeps the older rule, and a test pins both sides: the
refusal for the ambiguous name, and a unique name still answered in English.

One limit, read on 12 December 2026: of the 30 unique names asked in English,
4 reach the register and the other 26 are read by an earlier surface before the
phrase is consulted — the router's order is unchanged, so the English opening
is an extra way in, not the first one.

The three outcomes below are the tool's, and each is pinned by a test:

* a name written in one file: the file and the lines, with the evidence "the name is written in one file";
* a name written in several files and a module named: the file that module imports, with the evidence;
* a name written in several files and no module: refused, with every file that writes it named; and an entry whose span no longer matches its file: refused as a disagreement.

## 8. Files

* `reasoning/program_register.py` — the register, the three addressings, the declared queries and the measurement.
* `runtime/toolbox.py` — `tool source` and its English openings.
* `tests/test_program_register.py` — 11 tests: the coverage, the fields, a unique name, a shared name, an ambiguous name, a disagreement, the six marks, the tool; and the text check of §4.1 — the span read as text (60 of 60), the file count read as text, the import read as text (30 of 30); and the English refusal that names the files.
* `runtime/router.py` — `_phrased_tool` keeps a `tool source` refusal (§7).

## 9. Re-running it

```
PYTHONPATH=src .venv/bin/python -c "from glm_universal.reasoning import program_register as pr; print(pr.measure()['met'], pr.measure()['failed'])"
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_program_register.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "which file defines Interval"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "where is ABSORPTION defined"
```

The second line shows the refusal, with every file that writes `Interval`
named; the third shows an English opening answered.

The first line prints the marks. The reading takes about a minute: 593 files are parsed, 60 queries are answered, and each claims file is read again. The counts move when the tree moves — a definition added is an entry added — and the marks are claims about the tree as it stands, not about a number frozen in this document.
