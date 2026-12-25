# The held-out folds dealt by path digest

## Tier 0 — the coarse read

**Question.** Can the held-out folds be dealt from each document's path digest in `knowledge/study.py`, so that adding a document leaves every existing document's fold and train/held side unchanged, while the old callers keep their shape and the stored measurements stay untouched?

**Verdict.** `knowledge.study.fold_of` is `int(sha256_hex(path.encode("utf-8")), 16) % 5`; `heldout_split` sorts the documents by path and puts those with `fold_of(d.path) == HELD` in the held list and the rest in the training list, so the held list is fold 4. `confidence_curve` reads the same fold function, and the stored `corpus-knowledge` and `source-tiers` measurements are not retaken or changed. Two small exact controls pin the rule: the fold map reads five paths at folds 0 to 4 as declared, and adding `aaa/new.md` (fold 1) leaves `notes/larch.md` held and every existing side unchanged, where the old index rule would hold `notes/pine.md`.

**Deciding figure.** 4 of 4 marks F1-F4 met; fold map 5 paths at folds 0, 1, 2, 3 and 4; stable-add base 4 documents with 1 held and 3 training, after adding 1 document still 1 held (`notes/larch.md`) and 4 training; 0 float sites; 4 tests pass in `test_heldout_folds.py`.

**Recomputed by.** `glm_universal.knowledge.heldout_folds.folds_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 18 December 2026 (Phase 351; the marks F1-F4 and the two small exact controls were declared in `knowledge/heldout_folds_tasks.py` before the code of the round).*

## 1. The rule and the controls

`SOURCE_TIERS_STUDY.md` §7.4 records that the held-out sets of the two measurements differed because the old rule held out every fifth document of the sorted corpus: three new documents re-dealt the folds. §7.5 names a held-out rule that does not re-deal when the corpus grows — folds by the digest of the path. `CORPUS_KNOWLEDGE_STUDY.md` §3 declares the old index rule, and `confidence_curve` already used a path-digest fold rule of its own.

`knowledge/study.py` now keeps the one definition:

* **The fold.** `fold_of(path)` is `int(sha256_hex(path.encode("utf-8")), 16) % 5`, through `glm_universal.integrity`; `FOLDS` is 5 and `HELD` is 4.
* **The split.** `heldout_split(documents)` sorts the documents by path and puts those with `fold_of(d.path) == HELD` in the held list and the rest in the training list. Adding or removing a document cannot move any other document's fold or side.
* **One definition (D21).** `confidence_curve.fold_of`, `FOLDS` and `HELD_FOLD` now read `knowledge.study`'s definition; its measurement is unchanged.
* **The stored measurements.** The census and full retake stay locked. `corpus-knowledge` and `source-tiers` are not retaken or written here; their stored state and file bytes are checked unchanged across the report.

The controls in `knowledge/heldout_folds_tasks.py` are exact and small:

* `FOLD_MAP`: the paths `notes/elm.md`, `notes/oak.md`, `notes/pine.md`, `notes/maple.md` and `notes/larch.md` have folds 0, 1, 2, 3 and 4, so the last is held.
* `STABLE_ADD`: the base paths `notes/elm.md`, `notes/larch.md`, `notes/oak.md` and `notes/pine.md` split into held `notes/larch.md` and the other three in training. Adding `aaa/new.md` at the front of the sorted list (fold 1) keeps the held list `notes/larch.md` and every existing document's side. The old index rule would hold `notes/pine.md`.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **F1** | a document's fold is the SHA-256 of its path modulo 5, and `heldout_split` holds fold 4 out of the training documents | the `FOLD_MAP` control's five paths, folds and split |
| **F2** | adding a document leaves every existing document's fold and train/held side unchanged, and input order does not change the split | the `STABLE_ADD` control before and after the addition, and the reversed input |
| **F3** | the fold rule has one definition shared by `confidence_curve`, and the stored `corpus-knowledge` and `source-tiers` measurements are not retaken or changed | the shared function and constants, and the stored states and bytes unchanged across the report |
| **F4** | the path has no float site and no held check or Lean claim is made | `model_float_sites == {}`, `certain_float_divisions == ()`, `exact_path_ok` |

All four marks hold: F1-F4 met.

## 3. Files and checks

* The fold rule and split: `src/glm_universal/knowledge/study.py`.
* The shared fold reader: `src/glm_universal/knowledge/confidence_curve.py`, and the tier measurement docstring in `src/glm_universal/knowledge/source_tiers.py`.
* The declared controls: `src/glm_universal/knowledge/heldout_folds_tasks.py`.
* The report: `src/glm_universal/knowledge/heldout_folds.py`.
* The tests: `src/glm_universal/tests/test_heldout_folds.py` (4 tests), and the old split test in `test_corpus_knowledge.py` reads the digest rule.
* The item: `studies/SOURCE_TIERS_STUDY.md` §7.5.
* This study: `studies/HELDOUT_FOLDS_STUDY.md` and `studies/HELDOUT_FOLDS_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_heldout_folds.py src/glm_universal/tests/test_corpus_knowledge.py src/glm_universal/tests/test_source_tiers.py src/glm_universal/tests/test_confidence_curve.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 18 December 2026 (Phase 351).*
