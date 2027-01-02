# Evidence engineering column 3 — the engineering surface replays its own column 3

## Tier 0 — the coarse read

**Question.** Can the engineering surface carry a column-3 replay script in its answer payload and let the evidence model replay it, so its answered results are checkable without replay and certified with replay, without moving any answer?

**Verdict.** Yes. An answered engineering solution now carries column 2 (its working) and a column-3 replay script in its payload. `runtime/evidence.py` reads the script from that payload. Without replay, an answered engineering result is `checkable` with `replayed` None; with replay, the script runs in a fresh interpreter, verifies the frame, faculty, values and text, and the result is `certified` with `replayed` True. The answer and every other field do not move, and a refused engineering answer stays `refused` with `replayed` None. A mutated column-3 script fails replay, the old result-model check holds, and the path has no float site.

**Deciding figure.** 4 of 4 marks G1-G4 met: 3 engineering frames carrying column 2 and a column-3 script (domains, derive, phasor), 3 checkable plain results and 1 refused verdict, 3 replayed results verified and certified, 2 failing mutant scripts, 0 moved answers, 0 float sites; 4 tests pass in `test_evidence_column3_engineering.py`.

**Recomputed by.** `glm_universal.runtime.evidence_column3_engineering.engineering_column3_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 552: declared and measured in one round).*

## 1. What was wired

`engineering/speak.py` adds `column3_script(text, got)`: for one answered frame it generates a stand-alone script that re-asks the question in a fresh isolated interpreter and holds the returned frame, faculty, values and text to the claim, printing `VERIFIED True` only if all hold. `ask_engineering` puts the working in `payload["column2"]` and that script in `payload["column3"]`; the answer and `expected` are unchanged.

`runtime/evidence.py` reads the column-3 script from that solution payload in `_payload_column3` for the engineering surface and runs it with `_replay_column3` in a fresh isolated interpreter. An answered engineering result is `checkable` without replay and `replayed` None. With replay and a verifying script it is `certified` with `replayed` True; a failing script gives `replayed` False and `uncertified`. A refused engineering answer keeps `boundary` `refused` and `replayed` None. This takes the engineering part of the `evidence-rest` row of `WORK.yaml`, after the frames, reverse and Python part of Phase 551.

## 2. What the report shows

| frame | question | column-3 script | plain result | replayed result |
|---|---|---|---|---|
| domains | derive energy from mass and velocity across domains where the energy is the kinetic energy of a moving body | re-asks the same frame | checkable, replayed None | certified, replayed True |
| derive | derive power from voltage and resistance | re-asks the same frame | checkable, replayed None | certified, replayed True |
| phasor | what is the active power of 10 volts rms across an impedance of 2 + 2j ohm | re-asks the same frame | checkable, replayed None | certified, replayed True |

The declared refusal control is a context question the domains frame refuses: its result is `refused` with `replayed` None. The mutant controls are the derive script with its claimed formula replaced by a wrong one and a script that asserts false: both fail replay (verdict False). The answer text of each frame is identical with replay off and on. The old result-model check holds: the trilinear column-3 replay still verifies, and the result model still carries its 11 fields.

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **G1** | the engineering payloads of the three frames carry column 2 and a column-3 replay script | `engineering_column3_report()["carries"]` |
| **G2** | without replay their answered results are checkable with replayed None; answers do not move and a refusal stays refused | `engineering_column3_report()["plain"]` |
| **G3** | with replay their answered results run the script, verify and are certified | `engineering_column3_report()["replays"]` |
| **G4** | a mutated engineering column-3 script fails replay; the old result-model check holds and the path has no float site | `engineering_column3_report()["mutant"]`, `["checks"]["mutant_old_exact_ok"]` |

**Yes.** All 4 marks hold: G1-G4 met. There are 3 frames wired, 3 plain results checkable, 3 replayed results certified, 1 refused verdict and 2 failing mutant scripts, with 0 moved answers and 0 float sites.

## 4. The closing read, files and checks

Yes. An answered engineering solution now carries column 2 (its working) and a column-3 replay script in its payload. `runtime/evidence.py` reads the script from that payload. Without replay, an answered engineering result is `checkable` with `replayed` None; with replay, the script runs in a fresh interpreter, verifies the frame, faculty, values and text, and the result is `certified` with `replayed` True. The answer and every other field do not move, and a refused engineering answer stays `refused` with `replayed` None. A mutated column-3 script fails replay, the old result-model check holds, and the path has no float site.

* The surface: `src/glm_universal/engineering/speak.py`.
* The adapter: `src/glm_universal/runtime/evidence.py`.
* The report: `src/glm_universal/runtime/evidence_column3_engineering.py`.
* The tests: `src/glm_universal/tests/test_evidence_column3_engineering.py` (4 tests).
* Prior studies: `studies/EVIDENCE_MODEL_STUDY.md` §7.5, `studies/EVIDENCE_IN_USE_STUDY.md` §7.5, `studies/EVIDENCE_COLUMN3_STUDY.md`.
* This study: `studies/EVIDENCE_ENGINEERING_COLUMN3_STUDY.md` and `studies/EVIDENCE_ENGINEERING_COLUMN3_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_evidence_column3_engineering.py src/glm_universal/tests/test_evidence_model.py -q`, `tools brief --check`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
