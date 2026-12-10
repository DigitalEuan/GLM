# formula_wheel — can the candidate table carry the blind ranking?

## Tier 0 — the coarse read

**Question.** The item's record demands that a credible Golay–Leech contribution be shown by **blinded held-out comparisons** against raw `EXT10`, conventional complex-plane, symbolic and signal-processing methods, not inferred from assembling the modules. Can the one table the item supplies — `glm_smith_matching_candidates.csv`, 3,370 matching networks — carry that comparison at all?

**Verdict.** **No.** `glm_score` is empty in all 3,370 rows, so no GLM ranking was ever supplied. `smith_score` repeats `mean_gamma` in all 3,370, so the table has **one** figure of merit under two names. Every row shares its key with another (1,684 groups), so a split that does not group by key puts a candidate's near-twin on both sides. There is no held-out row, no load, no band and no frequency plan, so every numeric column is one Smith model applied to the same inputs. **No Golay score is written here, because with no held-out column any score would be read against the model that produced its inputs: the comparison could not fail, and a test that cannot fail is not run.** The rank instrument itself is sound: the two routes reproduce the record's own §7.4 figures to the last digit (0.3396 for raw distance, 0.9687 for the Smith mean). 10 tests pass.

**Deciding figure.** **The count of rows in which `glm_score` is supplied — 0 of 3,370 — with the 3,370 rows whose `smith_score` equals `mean_gamma` as the second read.** Both are exact counts (D7).

**Recomputed by.** `glm_universal.reasoning.formula_wheel_ranking.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 9 December 2026 by the formula-wheel round (directive D22). Last altered 9 December 2026: the blind Golay scores, their shuffled-truth bands and their 12-bit quantization removed on review — the instrument check below settles the part before a score is written.*

*Last altered 10 December 2026 (the corpus sweep: the tier-0 verdict reworded to the words of its own body, and the Recomputed-by cell made a name that resolves).*

## 0. What this document is

A measurement of the open part of one supplied item: *the blind ranking of `glm_smith_matching_candidates.csv`*. The item stands at *study drafted*; the part that went through the real register is absorbed into `engineering/wheels` and `engineering/speak`, and two parts are open — this ranking and typed operators.

This document takes the ranking, and its answer is about the **table**, not about the GLM's carrier.

## 1. What was supplied, and what was not

| | |
|---|---:|
| rows (candidates) | 3,370 |
| columns | 18 |
| rows with a `glm_score` | **0** |
| rows where `smith_score` equals `mean_gamma` | **3,370** |
| key groups (components and pair, to nine decimals) | 1,684 |
| rows sharing a key with another | **3,370** |
| `REF` rows | 8, all 8 with a partner row |

The columns are the candidate's identity, topology, two components, normalized pair `(x0, b0)`, and its physical figures: centre, mean and worst `|Γ|`, mean reflected power, worst VSWR, a normalized-impedance distance and a Smith score.

**Not supplied:** the load, the band, the frequency plan, any calibrated VNA trace, and any held-out row. The record says the same in its §7.4: *"No external GLM ranking was supplied, so no Golay–Leech advantage was inferred. The candidate CSV permits a future blind test using `candidate_id,glm_score` over the same candidate set."* The `glm_score` column is that permit, and it is empty.

## 2. The question, and the bar, declared before measuring

**Q. Can the table carry a blinded held-out comparison?**

- **Bar:** a column exists that a score does not read, and that column is an independent observation — one taken from outside the model that produced the score's inputs.
- **Read:** the instrument check in §3. If it finds no such column, the comparison cannot be run, and **no score is written**: a score read against a column produced by the same model is a comparison that cannot fail.
- **Pass mark:** an independent, held-out column exists. Anything else is a negative answer about the table.

No score of the GLM's own is declared, because the bar is checked first.

## 3. The table as an instrument

| check | figure |
|---|---:|
| `glm_score` supplied | 0 of 3,370 |
| `smith_score` equals `mean_gamma` | 3,370 of 3,370 |
| key groups | 1,684 for 3,370 rows |
| rows sharing a key with another | 3,370 |
| `REF` rows with a partner | 8 of 8 |
| held-out rows | 0 |
| load, band and frequency plan | absent |

Three consequences, each a fact about the table rather than about the GLM:

1. **No GLM ranking was supplied.** The column the record names as the permit for a future blind test is empty in every row.
2. **One figure of merit, two names.** `smith_score` *is* `mean_gamma` in every row.
3. **The rows come in pairs.** Each row shares its components and pair, to nine decimals, with at least one other; all 8 `REF` rows have a partner. A split that does not group by key would put a candidate's near-twin on both sides.

## 4. The rank instrument, calibrated on the record's own figures

Before any figure is read from this table, the instrument that reads it is checked against figures the record already published. Rank agreements against `worst |Γ|`, as integer counts of `10**-4`:

| route | record §7.4 | recomputed here |
|---|---:|---:|
| raw normalized-impedance distance | 0.3396 | **0.3396** |
| Smith mean-reflection distance | 0.9687 | **0.9687** |

Both reproduce to the last digit. The instrument is sound, and the table is over it: **10 tests pass**.

## 5. Why no score is written

A blind comparison needs two things that cannot come from the same place: the score, and an observation the score has not seen. Here every numeric column is one Smith model applied to one load and one band, and the only column that could have carried an outside view — `glm_score` — is empty.

A score built from this table would therefore be ranked against a column computed from the same inputs, on rows that are each other's near-twins. Whatever number came out would measure the model against itself. That is why this round writes the instrument check and stops: **the answer is about the table, and the table already gave it.**

The record's demand is not refused. It is unanswerable here, and the reason is measured above rather than asserted.

## 6. What this cannot say

- **It cannot measure regret.** Regret needs a held-out truth, and the table has none.
- **It cannot compare against raw `EXT10`, the symbolic route or the signal-processing route.** Those materials are not in the table; only the two conventional complex-plane routes are present, and they are the calibration.
- **It is not a verdict on Golay–Leech as a carrier.** It is a verdict on *this table as an instrument*. A lattice question carried by a calibrated trace, a real load and held-out frequencies is untouched.
- **It says nothing about the item's absorbed part**, which went through the real register and is measured in `ENGINEERING_LANGUAGE_STUDY`.

## 7. The answer

**Q: no.** The table cannot carry the blinded held-out comparison the record demands:

- `glm_score` is empty in all 3,370 rows — no GLM ranking was supplied;
- `smith_score` repeats `mean_gamma` in all 3,370 rows — one figure of merit under two names;
- every row shares its key with another (1,684 groups) — no clean split, and no held-out row;
- the load, the band and the frequency plan are absent — no row can be recomputed from an outside observation.

**What would make the record's test possible**, in the record's own list: calibrated VNA `S11(f)` data with de-embedding, component Q/ESR and self-resonance, standard values, **held-out frequencies** and post-build measurements — plus a `glm_score` column filled from a ranking that never sees the physical figures. Then the four baseline families can be run side by side and regret measured. Until then this part stays open, and this document is its reason.
