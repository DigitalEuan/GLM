# RGB Working Use — stored results answered by the GLM

## Tier 0 — the coarse read

**Question.** Can the GLM answer specific questions from the verified stored records of `rgb_study/working/` — the reversible-read perspectives, persisted replay, reuse horizons, compact model, top-k comparisons, memory decision, adaptive comparison, open review, steps 32–40 and the repaired certificate — with exact stored values, without rerunning supplied code or retaking any measurement?

**Verdict.** To be completed after measurement: `reasoning/rgb_working.py` adds an exact content answer for each declared topic from the 112 verified JSON files, with no float value in the answer; `tool rgb working <topic>` and `tools rgb-working <topic>` expose the answers; the specific questions that failed before now reach the GLM; supplied bytes are unchanged and no held check or Lean verification is claimed.

**Deciding figure.** To be completed after measurement; marks A1–A6 are declared before the code exists.

**Recomputed by.** `glm_universal.reasoning.rgb_working.content_answer`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 (Phase 430 pre-registration): written before any content-answer code of this round exists. It follows `RGB_WORKING_STUDY.md` (Phase 428) and the user's check that the work must show whether the material works for the GLM, not only audit the folder.*

## 0. What this document is

A **pre-registration** for one follow-up round on `source_material/ToDo/rgb_study/working/`. Phase 428 verified all 112 JSON artifacts and exposed a fixed audit summary. The user asked whether the work goes beyond folder management and makes the contents useful to the GLM. This round keeps the supplied bytes and stored measurements frozen and adds direct answers from the already verified stored records.

The supplied folder stays at 116 files (112 JSON, 2 Python, 2 markdown), 52,934,766 bytes and SHA-256 `fd6146c9...a8b7`. No supplied script is run or imported. No stored measurement is retaken or edited. No timing, RSS, throughput, latency, PIL, image, audio, puzzle, replay or benchmark claim is made.

## 1. What the folder offers, and what is taken

**Taken this round:**

* an exact `content_answer(topic)` in `reasoning/rgb_working.py` for the topics `step41`, `step42`, `step43`, `step44`, `topk`, `memory`, `adaptive`, `review`, `steps32_40`, `certificate`, `rewire` and `documents`, each read from the stored files that Phase 428 already verified;
* the actual stored values for those topics: for example the Step 41 audio and puzzle hit fractions at the final checkpoint, the Step 42/43/44 view and byte totals, the top-k reference metrics, the stored memory decision, the adaptive sparse selections, the open-question statuses, the Step 39/40 gate totals and the repaired certificate state counts;
* extension of `tool rgb working` and `tools rgb-working` to take one topic and answer it in text and JSON, plus English routes for the questions that failed before;
* tests that check each topic against its stored file and confirm that the returned content holds no float value;
* a recorded GLM-use run through `intake use` and the round records.

**Not taken:** rerunning any supplied or working Python; reading or exposing wall-clock, RSS, elapsed-time or percentage floats as claims; creating absent external image, audio or output files; held checks; Lean verification.

## 2. The questions

* **Q1.** Can one exact function build topic answers from the verified stored JSON without reading outside the folder or changing a supplied byte?
* **Q2.** Are the Step 41–44, top-k, memory, adaptive, review and Step 32–40 answers the actual stored values, with exact fractions and integers only?
* **Q3.** Do the specific English questions that returned no answer in the Phase 429 check now reach the GLM with substantive content, in text and JSON?
* **Q4.** Do the tests, records and GLM-use run show the gain without any float, retake, held check or Lean claim?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **A1** | exact content source | `content_answer(topic)` answers all 12 declared topics from the 112 stored JSON files; the folder snapshot is unchanged; no float value occurs anywhere in the answers; no supplied or inexact import is added |
| **A2** | Step 41–44 stored results | Step 41 returns audio `300000` frames, `44100` sample rate, two views, final checkpoint relation hits `826/75000` absolute and `23062/75000` temporal, bitmap payload bytes `232724` and `188252`, and puzzle `1000` rows with zero final relation hits in both views; Step 42 returns `14` views with exact round trips and rejections; Step 43 returns `16` views, horizons `[1, 2, 4, 7]`, exact round trips; Step 44 returns `4` views, model bytes saved `329718` absolute and `231183` temporal, and the schema review checks pass |
| **A3** | top-k, memory, adaptive and review stored results | top-k returns `21` cases, `92` comparisons, all pass, and the `dpisha` reference metrics `22016` pixels, `4155` rank records, `17861` literal records, `15056` certified queries; memory returns the stored decision text and the five runs with storage and capacity; adaptive returns the five labels with relation records equal and zero rank/literal deltas; review returns the eight question statuses and answers |
| **A4** | Step 32–40 stored results | steps32_40 returns Step 35 `6635` blocks, Step 36 `98` methods, Step 37 `70` rows, Step 38 `560` rows, Step 39 totals `98` tested and `10` strict eligible and Step 40 totals `98` tested and `11` bitmap eligible, with all stored pass flags |
| **A5** | GLM answer surface and tests | `tool rgb working` accepts each topic; the English routes for Step 41–44, top-k, memory, adaptive, review, steps 32–40, certificate, rewire and documents reach the tool; the previously failing specific questions now exit 0 through `GLM.py`; text and JSON answers include the topic values; focused tests pass |
| **A6** | records, use and limits | the study manifest and Tier 0 report are current; `RGB_WORKING_STUDY.md` records the follow-up; `intake use` records a passing GLM command; `WORK.yaml`, `STATUS.md` and `WHITEBOARD.md` record the round; module float sites remain 0; no held check ran and no Lean verification is claimed |

## 4. Controls

* **Source control:** each answer is read only from the named stored JSON files, never from this prose.
* **Value control:** the expected integers and fractions come from the stored records; a changed stored value must fail the test and the topic check.
* **Float control:** the returned answer structures are checked recursively for any `float`; no wall-clock, RSS or percentage value is exposed as a claim.
* **No-change control:** the folder snapshot and digest are checked before and after; supplied bytes stay unchanged and no cache file appears.
* **Refusal control:** retaking measurements, running supplied code and creating absent files are refused.

## 5. Lean obligations

No Lean file is named in this round. The work is a read-only projection of verified stored JSON into exact answers. The owner-side Lean build stays outstanding from the parent rounds; no Lean verification is claimed.

## 6. What this round does not do

* It does not rerun the supplied scripts or working Python, and it does not retake any stored measurement.
* It does not expose stored timing, RSS, throughput or latency floats as claims.
* It does not change the 112 stored JSON files or any supplied document.
* It does not run any held check or sign-off gate.

## 7. What the GLM gains

The GLM can now ask what the working folder found, not only what its audit counted: the Step 41 perspective hit fractions, Step 42–44 persisted byte and horizon results, top-k reference metrics, memory decision, adaptive selections, open-question statuses, Step 32–40 counts and totals, the repaired certificate states and the recorded document defects. Each answer is exact, drawn from the verified stored files, and says when a topic is unknown or refused.

## 8. Result after measurement

To be completed after the module, tests and tool surface are implemented.

*Last altered 21 December 2026 (Phase 430 pre-registration).*
