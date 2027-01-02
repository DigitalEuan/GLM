# Quoted guard of the remaining stored measurements — the frozen paths and `queryesc`

## Tier 0 — the coarse read

**Question.** Can the four stored measurements that record the evaluation's answers and were still guarded by their sources only — `query_escalation`, `frozen_path`, `budget_guard_frozen` and `ties_ladder_frozen` — be guarded by the per-study stores their answers quote, without a cycle between answer records and without re-taking any payload?

**Verdict.** Yes. The digest of each of the four records now also covers every per-study `*/_data/*.json` store, by the same pattern guard as the machine-reading baseline. The guard leaves out the record's own file and every answer record taken after it, so no two answer records quote each other; the evidence censuses and the machine-reading baseline are later than the four and are excluded for the same reason. Writing a quoted store makes all four records stale, and removing it makes them fresh again; the four stored payloads are unchanged, only the digest beside each moved.

**Deciding figure.** 4 of 4 marks P1-P4 met: 4 records fresh, 110 non-answer stores covered by each guard, 111, 112 and 113 stores for the three later guards (one, two and three earlier answer records), 117 per-study stores in all, 0 mutual quotes, 4 stale on one probe store and 4 fresh again when it is removed, 0 floats; 4 tests pass in `test_quoted_guard.py`.

**Recomputed by.** `glm_universal.runtime.quoted_guard.quoted_guard_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 553: declared and measured in one round).*

## 1. What was guarded

`glm_universal/quoted_measurements.py` gains `STORE_PATTERN = "*/_data/*.json"`, `ANSWER_RECORDS` — the answer records oldest first: `query_escalation`, `lattice_frozen_path`, `budget_guard_frozen`, `ties_ladder_frozen`, the two evidence censuses and the machine-reading baseline — and `store_digest(own, root=None)`. `store_digest` digests every per-study store by pattern, minus the record's own file and every answer record at or after it in that order. This is the safe pattern guard of `machine_reading_frozen.store_digest`, chosen there because a recorded set can miss a read the recorder never saw; the wider scope can only report a false stale, which is loud and names the store.

The four records that were still guarded by their sources only now include `store_digest(DATA_PATH)` in their `module_digest` and list `quoted_measurements.py` in `_SOURCES`:

* `reasoning/query_escalation.py` — the `queryesc` store;
* `reasoning/frozen_path.py` — the lattice frozen-path store;
* `reasoning/budget_guard_frozen.py` — the budget-guard frozen store;
* `reasoning/ties_ladder_frozen.py` — the ties-ladder frozen store.

The stored payloads are unchanged; in each of the four stored JSON files only `source_digest` was updated to the new digest. No measurement was re-taken. The three studies whose source lists name these guarded modules keep their unchanged payloads too and had only their stored `source_digest` updated. The machine-reading baseline already carried the guard. Every guard excludes the evidence model census, the evidence-in-use census and the machine-reading baseline, because each of those three digests the guarded stores; the direction of the dependency is kept one way.

## 2. What the report shows

The tree holds 117 per-study `*/_data/*.json` stores. Seven are answer records; 110 are non-answer stores. Every one of the four guards covers all 110 non-answer stores and its own earlier answer records, and leaves out its own file and every later answer record:

| record | stores guarded | earlier answer records guarded | later answer records excluded |
|---|---|---|---|
| `query_escalation` | 110 | none | 6 |
| `lattice_frozen_path` | 111 | `query_escalation` | 5 |
| `budget_guard_frozen` | 112 | `query_escalation`, `lattice_frozen_path` | 4 |
| `ties_ladder_frozen` | 113 | `query_escalation`, `lattice_frozen_path`, `budget_guard_frozen` | 3 |

The probe writes `reasoning/_data/_quoted_guard_probe.json` with `{}`: all 4 records read stale while it is present, and all 4 read fresh again once it is removed. The four stored payloads did not move. The exactness instrument finds 0 float sites and 0 certain float divisions on the guard and the four modules.

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **P1** | the four answer measurements are present and fresh | `quoted_guard_report()["checks"]["fresh_ok"]` |
| **P2** | each digest covers the per-study stores by pattern and excludes its own file and the three later records that digest it | `quoted_guard_report()["checks"]["pattern_ok"]` |
| **P3** | no two guards quote each other: each covers only earlier answer records | `quoted_guard_report()["checks"]["ordered_ok"]` |
| **P4** | writing a quoted store makes all four stale and removing it makes them fresh again | `quoted_guard_report()["checks"]["probe_ok"]`, `["checks"]["exact_path_ok"]` |

**Yes.** All 4 marks hold: P1-P4 met. There are 4 fresh records, 110 non-answer stores covered by each guard, 111, 112 and 113 stores for the later three, 117 per-study stores in all, 0 mutual quotes, 4 stale on one probe store and 4 fresh again when it is removed, and 0 floats.

## 4. The closing read, files and checks

Yes. The digest of each of the four records now also covers every per-study `*/_data/*.json` store, by the same pattern guard as the machine-reading baseline. The guard leaves out the record's own file and every answer record taken after it, so no two answer records quote each other; the evidence censuses and the machine-reading baseline are later than the four and are excluded for the same reason. Writing a quoted store makes all four records stale, and removing it makes them fresh again; the four stored payloads are unchanged, only the digest beside each moved.

* The guard: `src/glm_universal/quoted_measurements.py`.
* The guarded records: `src/glm_universal/reasoning/query_escalation.py`, `src/glm_universal/reasoning/frozen_path.py`, `src/glm_universal/reasoning/budget_guard_frozen.py`, `src/glm_universal/reasoning/ties_ladder_frozen.py`.
* The report: `src/glm_universal/runtime/quoted_guard.py`.
* The tests: `src/glm_universal/tests/test_quoted_guard.py` (4 tests).
* Prior studies: `studies/QUOTED_MEASUREMENTS_STUDY.md` §3, `studies/MACHINE_READING_STUDY.md`, `studies/QUERY_ESCALATION_STUDY.md`, `studies/LATTICE_COMPLETION_STUDY.md`.
* This study: `studies/QUOTED_GUARD_STUDY.md` and `studies/QUOTED_GUARD_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_quoted_guard.py src/glm_universal/tests/test_frozen_path.py src/glm_universal/tests/test_quoted_measurements.py -q`, `tools brief --check`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
