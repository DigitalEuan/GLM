# Spoken powers in the school forms — ordinary English phrases read as powers

## Tier 0 — the coarse read

**Question.** Can the school-form readers accept ordinary English power phrases — `squared`, `cubed`, `to the fourth power` and `to the power 2` — in the polynomial expressions they already read, without adding a school form, changing the forty supplied school questions, or using a float?

**Verdict.** The random probe found that the school forms only read caret powers such as `x^2` and `x^3`, while ordinary English questions say `x squared`, `x cubed` or `x to the fourth power`. The shared expression reader in `reasoning/school_forms.py` now normalises the declared spoken power phrases to caret notation before the existing derivative, definite-integral, like-terms and quadratic-roots forms read the expression. Eight declared questions answer through the ordinary routed path with their exact values; two refusal controls keep refusing `not a polynomial`; four old controls and the forty supplied school questions are unchanged.

**Deciding figure.** 6 of 6 marks met; 8 of 8 spoken-power questions answered with their exact values, 2 of 2 refusals named, 4 of 4 old answers kept, forty supplied cases still 25 as supplied and 26 as read with 0 wrong, no float site on the path, and the language harvest holds 1,583 records after this round's manifest joins it.

**Recomputed by.** `glm_universal.reasoning.school_phrases.school_phrase_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 16 December 2026 (Phase 309; pre-registered before code).*

*Last altered 16 December 2026 (Phase 310: the new `INDEFINITE_INTEGRAL_STUDY.md` manifest and the indefinite-integral form join the harvest; the live total is 1,583 records (1,214 structured, 45 prose and 324 YAML), the school-form count is 22 after the new form, and the stored measurement is re-taken. The indefinite-integral round is in `INDEFINITE_INTEGRAL_STUDY.md`).*

*Last altered 16 December 2026 (Phase 309: the spoken-power reader and its measurement).*

## 0. What this document is

This study is Phase 309. It started from random questions put to the GLM as development leads. The random probe found that the school forms only read caret powers such as `x^2` and `x^3`, while ordinary English questions say `x squared`, `x cubed` or `x to the fourth power`. The capabilities already existed in the forms; only the expression reader was missing the spoken phrases.

## 1. What is pre-registered, before code

The declarations are in `reasoning/school_phrase_tasks.py`, written before the change to `reasoning/school_forms.py`:

* the four English power phrases: `squared` to `^2`, `cubed` to `^3`, `to the fourth power` to `^4`, and `to the power 2` to `^2`;
* eight routed questions (`E1`–`E8`) with their expected fragments and school form names;
* two refusal controls (`ER1`, `ER2`) that must keep refusing `not a polynomial`;
* four old controls (`O1`–`O4`) that must keep their answers;
* six marks (`E1`–`E6`);
* the language harvest after this round's manifest: 1,583 records, 324 YAML records and 262 study manifests.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **E1** | All eight declared spoken-power questions answer through the ordinary routed path with their required fragments and form names; 0 wrong. |
| **E2** | Both refusal controls refuse with the named gap `not a polynomial`; neither is answered. |
| **E3** | All four old controls keep their fragments, and the forty supplied school questions still read 25 answered as supplied and 26 as read, 0 wrong, 12 of 12 marks. |
| **E4** | No float site is on the path (`module_float_sites` returns `{}` for `school_forms.py` and the new Phase 309 modules). |
| **E5** | The declared English phrases are read by the shared expression reader and stay inside the existing school forms; the declared form count is unchanged. |
| **E6** | The stored measurement is current, and the earlier language studies (Phases 302–308) still hold with current stored measurements at 1,583 records. |

## 3. The reader change

`_clean_expression` in `reasoning/school_forms.py` is the one shared place where the polynomial forms strip the expression they read. It now normalises the declared spoken power phrases to caret notation before the expression reaches the symbolic reader:

* `x squared` becomes `x^2`;
* `x cubed` becomes `x^3`;
* `x to the fourth power` becomes `x^4`;
* `x to the power 2` becomes `x^2`.

The existing derivative, definite-integral, like-terms and quadratic-roots forms then read the expression as before. No form is added and no form's declared count changes. A phrase outside the declared set, such as `x to the banana power`, is left untouched and refuses `not a polynomial`.

## 4. What came out

**6 of 6 marks met.** `school_phrase_report()` (stored in `reasoning/_data/school_phrases_study.json`) reports:

| mark | result |
|---|---|
| **E1** | Holds: 8 of 8 spoken-power questions answer with their exact values and school form names. |
| **E2** | Holds: 2 of 2 refusal controls refuse `not a polynomial`. |
| **E3** | Holds: 4 of 4 old controls kept; the forty supplied school questions stay 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks. |
| **E4** | Holds: no float site in `reasoning/school_forms.py`, `reasoning/school_phrases.py` or `reasoning/school_phrase_tasks.py`. |
| **E5** | Holds: all four declared phrases are read, and the school-form count is 22 after Phase 310's new form. |
| **E6** | Holds: the stored measurement is current; `NL_COMPOSITION_STUDY.md` reads 8 of 8, `PROSE_DEFINITIONS_STUDY.md` 6 of 6, `LANGUAGE_SOURCES_STUDY.md` 6 of 6, `PROSE_SHAPES_STUDY.md` 6 of 6, `PROSE_CODEBLOCKS_STUDY.md` 6 of 6, `PROSE_PARAGRAPHS_STUDY.md` 6 of 6 and `YAML_GRAMMAR_STUDY.md` 6 of 6, each stored measurement current. |

`test_school_phrases.py` covers the declared questions, refusals, old controls, phrase normalisation, exactness, routing and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The reader accepts only the declared English power phrases; it is not a general natural-language algebra parser, and expressions outside the existing polynomial symbolic reader still refuse by name.

## 6. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.school_phrases
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_school_phrases.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the derivative of x cubed?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the integral from 0 to 2 of x squared dx?"
```

The workspace interpreter is `.venv/bin/python`.
