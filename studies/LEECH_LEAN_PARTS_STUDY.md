# The `leechlean` part lexer and address book — I3 taken and reached by a question

## Tier 0 — the coarse read

**Question.** Does the supplied item `leechlean`'s part lexer round-trip the tree's Lean corpus byte-exact, and does every part of its codebook get a distinct Leech address, with the permuted codebook losing the addressing?

**Verdict.** The ported part lexer round-trips all 438 `.lean` files under `src/lean` byte-exact with no file changed, in 1,527,595 tokens. The supplied codebook's 39,992 parts stand at 39,992 distinct Leech lattice addresses, each with its recorded integer energy. Of the current tree's 34,366 distinct token parts, 29,386 are held by the codebook at 29,386 distinct addresses; 4,980 parts — new comments and identifiers — are not held, are counted and named, and no address is invented for them. The exact rank agreement between lattice energy and part count is `474685303/526258160` on the undisplaced parts and `276753069/311666263` on all parts, against the permuted codebook's `88452717/174879037` and `103928674/205763123`. All five marks P1-P5 hold, and `tool lean parts` prints the marks before the figures.

**Deciding figure.** 5 of 5 marks P1-P5 met; 438 of 438 Lean files round-trip byte-exact with unchanged digests; 39,992 codebook parts at 39,992 distinct Leech addresses with 0 collisions, 0 not in the lattice and 0 energy mismatches; 29,386 of 34,366 distinct corpus token parts held, 4,980 not held (5,510 of 1,527,595 occurrences); rank agreement `474685303/526258160` undisplaced against the permuted control `88452717/174879037`.

**Recomputed by.** `glm_universal.reasoning.leech_lean.parts_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 354; the marks P1-P5, the bars and the permutation seed were declared in `reasoning/leech_lean_parts_tasks.py` before the code of the round).*

## 1. The task and the declaration

`LEECHLEAN_STUDY.md` §3 declares mark I3 for the Python half of the supplied `leechlean` item:

* **The figure:** the share of the corpus's Lean files that the item's part lexer round-trips byte-exact, and whether every part receives a distinct address.
* **The control:** the package's existing text path over the same files, and the item's codebook with its addresses permuted.
* **The bar:** every file round-trips byte-exact with no file changed, every part gets a distinct address, and the permuted control must lose the addressing — otherwise the addresses carry nothing a position does not.

The marks and bars of this round were written in `reasoning/leech_lean_parts_tasks.py` before the code:

| mark | what must hold | result |
|---|---|---|
| **P1** | every `.lean` file under `src/lean` round-trips byte-exact through the ported part lexer, and no file changes | **met** |
| **P2** | every part of the supplied codebook has a distinct address, each address is a Leech lattice point, and its integer energy equals the recorded energy | **met** |
| **P3** | every distinct token part of the tree's Lean corpus that the codebook holds gets its codebook address; parts the codebook does not hold are counted and named | **met** |
| **P4** | the permuted control loses the addressing: the exact rank agreement drops by at least 1/10 for all parts and for undisplaced parts, and the real undisplaced agreement is at least 3/4 | **met** |
| **P5** | the supplied codebook and the Lean files are unchanged by the report, the new path has no float site, and no held check or Lean verification is claimed | **met** |

All five marks hold: **P1 met**, **P2 met**, **P3 met**, **P4 met**, **P5 met**.

## 2. What was built

* `reasoning/lean_parts.py` is the port of the supplied item's part lexer (`3_leech_bridge/leechlean/lean_parts.py`): the tokenizer, token keys (`kind:text`), structural tokens, bigrams, declaration frames and tactic heads. It is pure Python and exact, with no float and no numpy.
* `reasoning/leech_lean.py` reads the supplied codebook as data (part key, 24-integer address, count, granularity, integer energy, displaced flag). It does not read the codebook's float `surprisal_bits` copy (D7), does not rebuild the codebook and writes no supplied file.
* `tool lean parts` (through `runtime/toolbox.py`, with the English opening `what are the lean parts` and `address of lean part <key>`) prints the marks before the figures, and `tools lean-parts` is the command-line front door with `--part KEY` and `--json`.

## 3. The readings

**The round trip.** All 438 `.lean` files under `src/lean` lex to token lists whose concatenation equals the file text and the file bytes: 438 of 438, 0 failures, 1,527,595 tokens. The whole tree's file digest is the same before and after the report (`bf3b1af656deb8eb365079c042d9cc61754e5594e2717345e61662341ad47792`), and the supplied codebook's bytes are unchanged by the report.

**The codebook.** The supplied `data/codebook.json` holds 39,992 parts: 29,422 token, 10,421 bigram, 63 frame and 86 tactic parts. They stand at 39,992 distinct addresses (0 collisions), all 39,992 are Leech lattice points by `substrate.leech2.in_leech`, and the recorded integer energy equals `norm2 // 8` for every one. 3,659 parts are displaced by the item's rank placement.

**The corpus parts.** The current tree's 438 Lean files hold 34,366 distinct token parts. 29,386 of them are held by the codebook, at 29,386 distinct addresses and covering 1,522,085 of 1,527,595 token occurrences. The other 4,980 distinct parts (5,510 occurrences) are not in the supplied codebook: the first ones are new comments such as `comment:-- 0: charge = piezoelectric_charge_constant * force`, and the rest are new comments and identifiers from files the item's 442-file snapshot did not hold. They are counted and named in the report, and no address is invented for them; the codebook is not rebuilt (as `LEECHLEAN_STUDY.md` §6 says).

**The controls.**

* *The package's existing text path.* Reading the same files as plain UTF-8 text (`Path.read_text`) gives 438 of 438 files back, but 0 parts and 0 addresses. The bare text round trip is not the gain; the parts and their addresses are.
* *The permuted codebook.* The codebook's addresses are permuted among its parts by the fixed seed `20261218` (sorting the parts by the SHA-256 of `seed:part`), keeping the same multiset of addresses. The exact rank agreement between lattice energy and part count — over pairs with different counts and different energies, a pair agrees when the commoner part has the lower energy — is:

| parts | agreement | pairs |
|---|---|---|
| real, all | `276753069/311666263` | 553,506,138 of 623,332,526 |
| real, undisplaced | `474685303/526258160` | 474,685,303 of 526,258,160 |
| permuted, all | `103928674/205763123` | 311,786,022 of 617,289,369 |
| permuted, undisplaced | `88452717/174879037` | 265,358,151 of 524,637,111 |

The drop is `24554514333149225/64129423608619349` on all parts and `36463544571272491/92031520234191920` on the undisplaced parts, both above the declared `1/10`, and the real undisplaced agreement is above the declared `3/4`. So the supplied addresses keep the part's surprisal ordering while a permutation of the same addresses loses it.

## 4. What the figures do and do not say

* They say the ported lexer reproduces every Lean file byte-exact, and that the supplied codebook is injective and on the Leech lattice with the recorded energies.
* They say the codebook's addresses carry the surprisal ordering of the parts (the exact rank agreement above), and that the permuted control loses it.
* They do not say the current tree's 4,980 new parts have addresses: they do not, and no address is invented. The supplied codebook covers 29,386 of 34,366 distinct token parts (1,522,085 of 1,527,595 occurrences).
* They do not rebuild the item's direction embedding or claim the full Python bridge: only the part lexer, the codebook read and the declared I3 figure are taken here. The Lean half stays at Lean written, and the owner's `scripts/rebuild_lean.sh` is the build.
* No held check ran; the corpus checks and the cache census stay locked; no stored measurement is retaken; no Lean verification is claimed.

## 5. Files and checks

* `src/glm_universal/reasoning/lean_parts.py` — the ported part lexer.
* `src/glm_universal/reasoning/leech_lean.py` — the part address book and the report.
* `src/glm_universal/reasoning/leech_lean_parts_tasks.py` — the declared marks P1-P5, bars and seed.
* `src/glm_universal/tests/test_leech_lean_parts.py` — 6 tests.
* `src/glm_universal/runtime/toolbox.py` (`tool lean parts`, English routes) and `src/glm_universal/tools.py` (`tools lean-parts`).
* `studies/LEECHLEAN_STUDY.md` — §3 I3 and §8 now record the taken figure.
* This study: `studies/LEECH_LEAN_PARTS_STUDY.md` and `studies/LEECH_LEAN_PARTS_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_leech_lean_parts.py src/glm_universal/tests/test_leech_lean.py src/glm_universal/tests/test_connected_two.py src/glm_universal/tests/test_wiring.py src/glm_universal/tests/test_idle_parts.py -q`, `tools lean-parts`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 354).*
