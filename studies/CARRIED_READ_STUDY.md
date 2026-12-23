# The machine reads what it carries — the registers as files, the typed planner and the field reads through GLM-BAT

## Tier 0 — the coarse read

**Question.** Can the batch machine check the values a chain carries by reading the session's registers and the question itself, and can the typed planner's computations and the session's field answers be run and gated by the same machine, without moving any answer?

**Verdict.** Yes. The machine is given its own copy of the registers (8,408 entries in 11 tables) and the question's numbers, and of the 2,314 steps Phase 151 carried as data it now reads 2,189 and computes 33 more, with 92 still carried; every answered chain is still admitted. A lie at a register read is found at its own step every time, a lie at a given whenever it is not another number of the same question, and a lie at a newly computed step every time. The typed planner's 42 exact computations and 7,716 field answers of the session's default domains run through the same machine, every honest one admitted and every altered one refused, and no answer moved. No mark was missed. Re-measured on 31 October 2026 (repository check) by the reconstructed measurement module, 11 of the 12 measured marks hold: every chain, register, question, computed, typed and field mark is met over the reconstruction's 187 chains, and F1 is not met because its baseline was lost in the October 2026 reorganisation; §7.5 gives the figures.

**Deciding figure.** 11 of 12 measured marks and L1, re-measured 31 October 2026 (187/187 chains admitted; lies found 134/134, 54/54, 35/35; typed plans 41/41; field reads 7,716/7,716; F1: baseline lost); the round recorded 13 of 13 marks; 174/174 chains admitted with 2,087 register reads, 102 question reads, 213 computed and 92 carried steps; lies found at their step 121/121 (register), 54/54 (question, 3 more are other numbers of the question), 42/42 (computed); typed plans 42/42 admitted and 42/42 lies refused; field reads 7,716/7,716 admitted and 7,716/7,716 lies refused; 697/697 texts unchanged.

**Recomputed by.** `glm_universal.reasoning.carried_read_study.carried_read_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 23 December 2026 (Phase 480: §7.48 measured -- the rate-1/6 `probability` (right, wrong and refused) and `confidence` (distances 0..3) substrate facts are said as GLM-BAT in seven declared questions, admitted with one certificate step computed at step 1 and no carried step, values 1968860626220703125/4738381338321616896, 135058510117950419/526486815369068544, 379393095956875/1156831381426176, 59604644775390625/59721088187109376, 2384185791015625/2426206139109376, 95367431640625/109509593829376 and 3814697265625/8213064011776, programs 176,468, 176,423, 176,423, 151,719, 168,085, 176,287 and 180,324 machine steps, largest 180,324 and all seven sum to 1,205,729, a lie at the last step refused at step 1, the gate on and off leaving all seven answers unchanged, six controls at rate 1/7 returning no chain, and probability right and wrong at rate 1/6 in one program walking the census once at 176,834 steps; the `source-refusal` frame refuses the five declared sky wordings as a named refusal naming the 4 declared source tables (184 rows: element, molecule, fixed_point, substance_point) and the content words, names the cause word "no register", leaves two grounded why controls unread by the frame and the gold answer at 79, and keeps the reach probe at 33 of 34 correct, 0 wrong and 1 refused canonical and paraphrased, 34 of 34 stable, the refusal read by the typed planner under plan `source-refusal` with empty faculty on both sides (by reader canonical typed planner 23 correct, 0 wrong, 1 refused, nl composition 3, frames 7, grammar key gone; by frame `source-refusal` 1; plans named 24 canonical, 25 paraphrased), while the grammar-alone probe stays at 2 of 34 correct, 1 wrong, 31 refused canonical and 2 correct, 0 wrong, 32 refused paraphrased (31 stable); 5 focused tests of `test_typed_rate_sixth.py` pass in 194.65 s, the other seven test files pass 80 tests and 17 subtests; the typed-plans cache is refreshed (digest e53e2bf8b826031fb09c9b6ba6668805fd83d04c1904f56dc3637acf1dbc2510); changed modules 0 float sites and 0 float divisions; no held check, stored study retake or Lean verification is claimed).*

*Last altered 23 December 2026 (Phase 480 pre-registration: §7.48 declares two bounded additions on the machine-reading row -- the `probability` (right, wrong and refused) and `confidence` (distances 0..3) substrate facts at bit-flip rate 1/6 said as GLM-BAT chains, with seven declared questions and the marks T1-T4, C1, C2 and P1; and a typed planner frame `source-refusal` that refuses the reach's why-shaped sky questions with a source-grounded message naming the four declared source tables and their 184 rows, with five declared wordings and the marks R1-R3; E1 and the holds stay declared before any code edit, and no new GLM-BAT program or frame was written before this declaration).*

*Last altered 20 December 2026 (Phase 403: the `confidence` substrate fact at rate 3/5 for distances 0..3 is said as GLM-BAT in §7.47 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 16777216/14580343795681, 4194304/2426890031449, 1048576/404276596321 and 262144/67369460509, programs 151,693, 168,094, 176,306, 180,363, 151,693 and 168,094 machine steps, largest 180,363 and all six sum to 996,243, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 1/6 and probability right/wrong/refused rate 1/6) return no chain, and distances 0 and 1 at rate 3/5 in one program walk the census once at 188,784 steps; 5 focused tests pass in 114.37 s; the named rate list is complete, with other rates such as 1/6 and the prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 403 pre-registration: §7.47 declares the `confidence` substrate fact at rate 3/5 for distances 0..3 as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates (such as 1/6) and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 402 review: no functional gap; the rate-3/5 branch matches the rule (common denominator 5^24, a word of weight w weighs 3^w 2^(24-w) over the 1771 weight-4 cosets, divided by the gcd) and the three exact fractions and the recorded counts agree (right 125644570624/59604644775390625, wrong 1353346773918633/2384185791015625, refused 25770849782854176/59604644775390625; programs 176,487, 176,502, 176,557, 176,487, 176,502 and 176,557, largest 176,557, all six sum to 1,059,092, C2 176,932; an independent Python check gives the same three fractions); the fixes are a docstring line wrap in `typed_ladder` and a study wording fix in §7.46 (the 24-step loop builds 5^24 and 2^24, and the right recurrence divides by 2 and multiplies by 3); no program line changes and no unnecessary part found; the re-read focused test passes (5 passed in 122.58 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 402: the `probability` substrate fact at rate 3/5 for right, wrong and refused is said as GLM-BAT in §7.46 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 125644570624/59604644775390625, 1353346773918633/2384185791015625 and 25770849782854176/59604644775390625, programs 176,487, 176,502, 176,557, 176,487, 176,502 and 176,557 machine steps, largest 176,557 and all six sum to 1,059,092, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the four controls (confidence at distances 0..3 at rate 3/5) return no chain, and right and wrong at rate 3/5 in one program walk the census once at 176,932 steps; 5 focused tests pass in 121.24 s; up next is the confidence substrate fact at rate 3/5, with the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 402 pre-registration: §7.46 declares the `probability` substrate fact at rate 3/5 for right, wrong and refused as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the `confidence` fact at rate 3/5 and the other rates and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 401 review: no functional gap; the rate-2/5 branch matches the rule (posterior 2^d 3^(24-d) over the coset weight sum of count_d(w) 2^w 3^(24-w), divided by the gcd) and the four exact fractions and the recorded counts agree (d = 0 282429536481/14580343795681, d = 1 31381059609/2426890031449, d = 2 3486784401/404276596321, d = 3 387420489/67369460509; programs 151,763, 168,129, 176,296, 180,418, 151,763 and 168,129, largest 180,418, all six sum to 996,498, C2 188,889; an independent Python check gives the same four fractions); the only fix is a docstring line wrap in `typed_ladder`; no program line changes and no unnecessary part found; the re-read focused test passes (5 passed in 112.43 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 401: the `confidence` substrate fact at rate 2/5 for distances 0..3 is said as GLM-BAT in §7.45 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 282429536481/14580343795681, 31381059609/2426890031449, 3486784401/404276596321 and 387420489/67369460509, programs 151,763, 168,129, 176,296, 180,418, 151,763 and 168,129 machine steps, largest 180,418 and all six sum to 996,498, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 at rate 3/5 and probability right/wrong/refused at rate 3/5) return no chain, and distances 0 and 1 at rate 2/5 in one program walk the census once at 188,889 steps; 5 focused tests pass in 111.65 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 401 pre-registration: §7.45 declares the `confidence` substrate fact at rate 2/5 for distances 0..3 as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 400 review: no functional gap; the rate-2/5 branch matches the rule (common denominator 5^24, a word of weight w weighs 2^w 3^(24-w) over the 1771 weight-4 cosets, divided by the gcd) and the three exact fractions and the recorded counts agree (right 208820030991489/59604644775390625, wrong 6724994992308992/11920928955078125, refused 25770849782854176/59604644775390625; programs 176,517, 176,587, 176,557, 176,517, 176,587 and 176,557, largest 176,587, all six sum to 1,059,322, C2 177,047; an independent Python check gives the same three fractions); the only fix is a docstring line wrap in `tool_machine.refusal_weights`; no program line changes and no unnecessary part found; the re-read focused test passes (5 passed in 138.59 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 400: the `probability` substrate fact at rate 2/5 for right, wrong and refused is said as GLM-BAT in §7.44 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 208820030991489/59604644775390625, 6724994992308992/11920928955078125 and 25770849782854176/59604644775390625, programs 176,517, 176,587, 176,557, 176,517, 176,587 and 176,557 machine steps, largest 176,587 and all six sum to 1,059,322, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 2/5, probability right/wrong/refused at rate 3/5) return no chain, and right and wrong at rate 2/5 in one program walk the census once at 177,047 steps; 5 focused tests pass in 145.65 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 400 pre-registration: §7.44 declares the `probability` substrate fact at rate 2/5 for right, wrong and refused as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 399 review: no functional gap; the rate-3/10 branch matches the rule (posterior 3^d 7^(24-d) over the coset weight sum of 3^w 7^(24-w), divided by the gcd) and the four exact fractions and the recorded counts agree (programs 151,823, 168,214, 176,381, 180,448, 151,823 and 168,214, largest 180,448, all six sum to 996,903, C2 189,034); no program line changes, no unnecessary part is found, and the rate lists already name 3/10; the re-read focused test passes (5 passed in 130.42 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 399: the `confidence` substrate fact at rate 3/10 for distances 0..3 is said as GLM-BAT in §7.43 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 191581231380566414401/376211507987119476736, 3909821048582988049/13552099807546691584, 79792266297612001/572534331602538496 and 1628413597910449/26310435104641024, programs 151,823, 168,214, 176,381, 180,448, 151,823 and 168,214 machine steps, largest 180,448 and all six sum to 996,903, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 2/5) return no chain, and distances 0 and 1 at rate 3/10 in one program walk the census once at 189,034 steps; 5 focused tests pass in 129.82 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 399 pre-registration: §7.43 declares the `confidence` substrate fact at rate 3/10 for distances 0..3 as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 398 review: no functional gap; the rate-3/10 branch matches the rule (common denominator 10^24, a word of weight w weighs 3^w 7^(24-w), right sum_{k=0..3} C(24,k) 3^k 7^(24-k), refused 1771 times the weight-4 coset sum, wrong the rest, divided by the gcd) and the three exact fractions and the recorded counts agree (programs 176,597, 176,602, 176,572, 176,597, 176,602 and 176,572, largest 176,602, all six sum to 1,059,542, C2 177,142); no program line changes, no unnecessary part is found, and the rate lists already name 3/10; the re-read focused test passes (5 passed in 143.14 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 398: the `probability` substrate fact at rate 3/10 for right, wrong and refused is said as GLM-BAT in §7.42 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 42397540904969839119349/1000000000000000000000000, 105533051833522873516239/200000000000000000000000 and 104965136701029246411/244140625000000000000, programs 176,597, 176,602, 176,572, 176,597, 176,602 and 176,572 machine steps, largest 176,602 and all six sum to 1,059,542, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 3/10, probability right/wrong/refused at rate 2/5) return no chain, and right and wrong at rate 3/10 in one program walk the census once at 177,142 steps; 5 focused tests pass in 131.00 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 398 pre-registration: §7.42 declares the `probability` substrate fact at rate 3/10 for right, wrong and refused as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates, the `confidence` fact at rate 3/10 and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 397 review: no functional gap; the rate-1/3 branch matches the rule (posterior 2^(24-d) over the coset weight sum of 2^(24-w), divided by the gcd) and the four exact fractions and the recorded counts agree (programs 151,634, 167,995, 176,177, 180,279, 151,634 and 167,995, largest 180,279, all six sum to 995,714, C2 188,626); no program line changes, no unnecessary part is found, and the rate lists already name 1/3; the re-read focused test passes (5 passed in 109.90 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 397: the `confidence` substrate fact at rate 1/3 for distances 0..3 is said as GLM-BAT in §7.41 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 16777216/77264641, 4194304/35805505, 1048576/17379025 and 262144/8615125, programs 151,634, 167,995, 176,177, 180,279, 151,634 and 167,995 machine steps, largest 180,279 and all six sum to 995,714, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 3/10) return no chain, and distances 0 and 1 at rate 1/3 in one program walk the census once at 188,626 steps; 5 focused tests pass in 110.41 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 397 pre-registration: §7.41 declares the `confidence` substrate fact at rate 1/3 for distances 0..3 as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 396 review: no functional gap; the rate-1/3 branch matches the rule (common denominator 3^24, a word of weight w weighs 2^(24-w), right sum_{k=0..3} C(24,k) 2^(24-k), refused 1771 times the weight-4 coset sum, wrong the rest, divided by the gcd) and the three exact fractions and the recorded counts agree (programs 176,358, 176,428, 176,393, 176,358, 176,428 and 176,393, largest 176,428, all six sum to 1,058,358, C2 176,729); no program line changes and the rate lists already name 1/3; the re-read focused test passes (5 passed in 125.85 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 396: the `probability` substrate fact at rate 1/3 for right, wrong and refused is said as GLM-BAT in §7.40 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 5620367360/282429536481, 5735485523/10460353203 and 121951060000/282429536481, programs 176,358, 176,428, 176,393, 176,358, 176,428 and 176,393 machine steps, largest 176,428 and all six sum to 1,058,358, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..3 rate 1/3, probability right and wrong at rate 3/10) return no chain, and right and wrong at rate 1/3 in one program walk the census once at 176,729 steps; 5 focused tests pass in 118.96 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 396 pre-registration: §7.40 declares the `probability` substrate fact at rate 1/3 for right, wrong and refused as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; the other rates and the other substrate facts and the prime bound above 10^9 stay unsaid; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 395 review: no functional gap; the rate-1/5 branch matches the rule (posterior 4^(24-d) over the coset weight sum of 4^(24-w), divided by the gcd) and the four exact fractions and the recorded counts agree (programs 151,644, 168,035, 176,247, 180,339, 151,644 and 168,035, largest 180,339, all six sum to 995,944, C2 188,676); one documentation gap is fixed -- the `typed_ladder` module docstring now names rate 1/5 in the `probability` and `confidence` rate lists it gives -- and no program line changes; the re-read focused test passes (5 passed in 124.85 s); `brief --check`, `dates` and `git diff --check` pass; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 395: the `confidence` substrate fact at rate 1/5 for distances 0..3 is said as GLM-BAT in §7.39 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 281474976710656/284778124738561, 17592186044416/18837634928641, 1099511627776/1542057381121 and 68719476736/216108018001, programs 151,644, 168,035, 176,247, 180,339, 151,644 and 168,035 machine steps, largest 180,339 and all six sum to 995,944, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 1/3) return no chain, and distances 0 and 1 at rate 1/5 in one program walk the census once at 188,676 steps; 5 focused tests pass in 160.78 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 395 pre-registration: §7.39 declares the `confidence` substrate fact at rate 1/5 for distances 0..3 as GLM-BAT, with the rule, the declared six questions and the marks T1-T4, C1, C2 and P1; no new GLM-BAT program was written or run before this declaration).*

*Last altered 20 December 2026 (Phase 394 review: no functional gap; the rate-1/5 branch matches the rule and the counts agree (right programs 176,433 machine steps each and wrong and refused programs 176,443 each, largest 176,443, all six sum to 1,058,638, C2 176,819); one extra space in the `carried_read` module docstring is removed and no program line changes; the re-read focused test passes (5 passed in 181.78 s); the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 394: the `probability` substrate fact at rate 1/5 for right, wrong and refused is said as GLM-BAT in §7.38 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 15727414323707904/59604644775390625, 4233854073797613/11920928955078125 and 22707960082694656/59604644775390625, programs 176,433, 176,443, 176,443, 176,433, 176,443 and 176,443 machine steps, largest 176,443 and all six sum to 1,058,638, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..3 rate 1/5, probability wrong and refused at rate 1/3) return no chain, and right and wrong at rate 1/5 in one program walk the census once at 176,819 steps; 5 focused tests pass in 176.94 s; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 394 pre-registration: §7.38 declares the ``probability`` substrate fact at bit-flip rate 1/5 for right, wrong and refused as GLM-BAT before code -- common denominator 5^24, a word of weight w weighs 4^(24-w), the right numerator sum_{k=0..3} C(24,k) 4^(24-k), the refused numerator 1771 times the weight-4 coset enumerator weighted by 4^(24-w) and wrong the rest, six declared questions and marks T1-T4, C1, C2 and P1; the other rates and facts and the prime bound above 10^9 stay unsaid; no run yet).*

*Last altered 20 December 2026 (Phase 393 review: the local Phase 393 commit is reviewed before its push; no functional gap is found and one simplification is made -- the search certificate no longer copies licensed values into W variables: for an answered verdict it writes the first licensed value to S<k> and compares every other with it, and for an ambiguous verdict it compares the pairs of literal licensed values -- so the programs fall to 9, 6, 6, 6, 6 and 6 machine steps (from 11, 6, 6, 6, 7 and 7), largest 9 and all six sum to 39; the verdicts, the last-step lie at step 1 and the three wrong records at exit 2 are unchanged; the re-read focused test passes (5 passed in 10.20 s); the commit is amended and pushed; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 393: the plan search's licence rule is said as GLM-BAT in §7.37 -- 6 declared questions (2 answered, 1 ambiguous, 3 refused) admitted with one certificate step computed at step 1 and no carried step, values 12011/1000 (= 12.011), describe=speed_of_light and the verdicts ambiguous and refused, programs 11, 6, 6, 6, 7 and 7 machine steps, largest 11 and all six sum to 43, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, why is the sky blue? and what does velocity mean? return no search chain, factorise 2199023255552 and probability right at rate 1/5 return no plan chain, and an ambiguous with one licensed value, an answered with two different licensed values and a refused with a licensed value each halt at exit 2; 5 focused tests pass in 10.46 s; up next is the other substrate facts and prime above 10^9 stay unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 393 pre-registration: §7.37 declares the typed planner's plan search (its licence rule over the candidate plans) said as GLM-BAT before code -- a certificate step over the search record checks that every licensed reading agrees for an answered verdict, that two licensed readings differ for an ambiguous verdict and that no reading is licensed for a refused verdict, and a wrong record halts at exit 2; the other substrate facts and prime above 10^9 stay unsaid; no run yet).*

*Last altered 20 December 2026 (Phase 392 review: the local Phase 392 commit is reviewed before its push; one redundant program line is removed -- the Pratt chain check's `SET /A XQ={q}` copied each q before comparing it, so the comparison now uses the literal q -- and each program with a Pratt factor falls: factorise 1000000007 from 2,807 to 2,790 machine steps, factorise 2000000014 from 2,821 to 2,804, factorise 10000000019 from 3,775 to 3,749 and factorise 999999999989 from 4,642 to 4,612, while factorise 4294967297 stays 15,709 and factorise 1000000000000 stays 137, largest 15,709 and all six sum to 29,801; the Pratt rule matches `primality_certificate._check_entry` (p >= 2, product of q^e = p-1, each q among earlier certified primes, a^(p-1) mod p = 1, a^((p-1)/q) mod p != 1, last entry equals the factor); the re-read focused test passes (5 passed in 6.30 s); the commit is amended and pushed; up next is the plan search, leaving the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 392: the `factorise` bound is raised to 10^12 with Pratt certificates above 10^9 in §7.36 -- 6 declared questions admitted with the literal read and certificate step computed and no carried step, values 1000000007^1, 2^1,1000000007^1, 10000000019^1, 999999999989^1, 641^1,6700417^1 and 2^12,5^12, programs 2,807, 2,821, 3,775, 4,642, 15,709 and 137 machine steps, largest 15,709 and all six sum to 29,891, a last-step lie refused at step 2, the gate on and off leaves all six answers unchanged, factorise 2199023255552, probability right at rate 1/5 and confidence at distance 1 rate 1/5 (the controls) still return no chain, and a composite factor and a wrong Pratt certificate base halt at exit 2; 5 focused tests pass in 6.26 s; up next is the plan search and the other substrate facts and prime above 10^9 stay unsaid; no stored measurement retaken and no Lean verification claimed).*

*Last altered 20 December 2026 (Phase 392 pre-registration: §7.36 declares the factorise bound raised to 10^12 with a Pratt certificate for each prime factor above 10^9 as GLM-BAT before code -- the offered prime factors checked by trial division up to 10^9 and by a Pratt certificate above 10^9, six declared questions, marks T1-T4, C1, C2 and P1; the prime bound stays at 10^9, the other substrate facts and the plan search stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 391 review: the local Phase 391 commit is reviewed before its push; no functional gap is found and no program line changes -- the closure XOR rule (the code is the row span of the twelve generator rows of G = [I_12 | B], so the XOR of two codewords is the XOR of the symmetric difference of two row subsets, and rows 0 and 1 differ in the six parity positions 0, 3, 7, 8, 9 and 11 so their XOR has weight 2 + 6 = 8) matches the generated program and the study, and the docs counts agree (each question 131,071 machine steps, largest 131,071, all six sum 786,426, the two-step program 131,086); the 5 tests pass in 124.12 s; the commit is amended and pushed; up next is factorise above 10^9 and the plan search, leaving the other substrate facts unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 391: the `closure` substrate fact for XOR is said as GLM-BAT in §7.35 -- 6 declared questions admitted with one certificate step computed and no carried step, value always, each program 131,071 machine steps, largest 131,071 and all six sum to 786,426, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, probability right, wrong and refused at rate 1/5 and confidence at distances 1, 2 and 3 rate 1/5 (the controls) still return no chain, and closure with xor and and in one program walk the census once at 131,086 steps; 5 focused tests pass in 126.13 s; up next is factorise above 10^9 and the plan search, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 391 pre-registration: §7.35 declares the `closure` substrate fact for XOR (always) as GLM-BAT before code -- one certificate step computed from the twelve generator rows of the parity block and the Golay census, six declared questions, marks T1-T4, C1, C2 and P1; the other substrate facts stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 390 review: the local Phase 390 commit is reviewed before its push; no functional gap is found and no program line changes -- the outcome rule (a weight-4 error lies in a coset with six weight-4 words, and the all-ones codeword maps a weight-20 error to a weight-4 word in the same coset) matches the generated census and coset arithmetic (4096 codewords, minimum weight 8, YF4W4 = 6, coset sum 4096, 2^24 / 4096 = 4096 cosets, 2325 + C(24,4)/6 = 4096, weight-20 all-ones and 24 - 20 = 4), the six questions and marks match the study, and the docs counts agree; the re-read run has the same step counts and the 5 tests pass in 185.87 s; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 390: the `outcome` substrate fact for the even weights 4 and 20 is said as GLM-BAT in §7.34 -- 6 declared questions admitted with one certificate step computed and no carried step, value refused, weight-4 programs 176,201 machine steps each and weight-20 programs 180,300 each, largest 180,300 and all six sum to 1,069,503, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, closure xor, probability right, wrong and refused at rate 1/5 and confidence at distances 1 and 2 rate 1/5 (the controls) still return no chain, and outcome for weights 4 and 20 in one program walk the census once at 180,444 steps; 5 focused tests pass in 185.31 s; up next is the closure xor substrate fact, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 390 pre-registration: §7.34 declares the `outcome` substrate fact for the even weights 4 and 20 (refused) as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the other substrate facts stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 389 review: the local Phase 389 commit is reviewed before its push; one redundancy is removed -- the near count YND4 and the weight-4 coset count YF4W4 count the same six codewords, so the generated program no longer asks for or checks YND4 and reads only the shared weight-4 coset counters (YF4W4 = 6, coset sum 4096, 4096 cosets, 2325 + C(24,4)/6 = 4096); the re-read step counts are 176,201 per question and 176,208 for the two-step program, and the 5 tests pass in 176.40 s; the six controls are unchanged; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 389: the `covering-radius` substrate fact is said as GLM-BAT in §7.33 -- 6 declared questions admitted with one certificate step computed and no carried step, value 4, each program 176,201 machine steps, largest 176,201 and all six sum to 1,057,206, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, closure xor, probability right at rate 1/5, probability wrong at rate 1/5, confidence at distance 1 rate 1/5, an outcome of 4 errors and an outcome of 20 errors (the controls) still return no chain, and covering-radius with min-distance in one program walk the census once at 176,208 steps; 5 focused tests pass in 176.40 s; up next is the outcome substrate fact for the even weights 4 and 20, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 389 pre-registration: §7.33 declares the `covering-radius` substrate fact (4) as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the other substrate facts stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 388 review: the local Phase 388 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10000 rule and the batch program agree (posterior 9999^(24-d) over the coset weight sum of 9999^(24-w), run from weights 24 down to 0 with one running power of 9999), the census checks count 4096, minimum weight 8, the distance bound (YNMIN-1)/2 and the coset counter sum 4096, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 388: the `confidence` substrate fact at rate 1/10000 for distances 0..3 is said as GLM-BAT in §7.32 -- 6 declared questions admitted with one certificate step computed and no carried step, values the four exact fractions, distance-0 programs 151,999 machine steps each, distance-1 programs 168,485 each, distance-2 program 176,647 and distance-3 program 180,799, largest 180,799 and all six sum to 998,414, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at rate 1/5, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/5 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 189,481 steps; 5 focused tests pass in 165.48 s; up next is the covering radius substrate fact, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 388 pre-registration: §7.32 declares the `confidence` substrate fact at bit-flip rate 1/10000 for distances 0..3 as GLM-BAT before code -- one certificate step computed from the Golay census and the coset weight counts, six declared questions, marks T1-T4, C1, C2 and P1; the remaining substrate facts stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 387 review: the local Phase 387 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10000 rule and the batch program agree (right is the binomial sum over weights 0..3 with weights 9999^(24-w), refused is 1771 times the weight-4 coset sum, wrong is 10000^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the wrong control in the pre-registration is recorded and fixed; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 387: the `probability` substrate fact at rate 1/10000 for right, wrong and refused is said as GLM-BAT in §7.31 -- 6 declared questions admitted with one certificate step computed and no carried step, values the three exact fractions, right programs 177,123 machine steps each, wrong programs 177,103 each and refused programs 177,038 each, largest 177,123 and all six sum to 1,062,528, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, confidence at distance 0 and rate 1/10000, confidence at distance 1 and rate 1/10000, an outcome of 4 errors and an outcome of 20 errors (the controls) still return no chain, and two facts right and wrong in one program walk the census once at 178,169 steps; 5 focused tests pass in 176.47 s; up next is the `confidence` substrate fact at rate 1/10000 for distances 0..3, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 387 pre-registration: §7.31 declares the `probability` substrate fact at bit-flip rate 1/10000 for right, wrong and refused as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset enumerator, six declared questions, marks T1-T4, C1, C2 and P1; the `confidence` fact at rate 1/10000 and the other substrate facts stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 386 review: the local Phase 386 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/1000 rule and the batch program agree (posterior 999^(24-d) over the coset weight sum of 999^(24-w), run from weights 24 down to 0 with one running power of 999), the census checks count 4096, minimum weight 8, the distance bound (YNMIN-1)/2 and the coset counter sum 4096, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 386: the `confidence` substrate fact at rate 1/1000 for distances 0..3 is said as GLM-BAT in §7.30 -- 6 declared questions admitted with one certificate step computed and no carried step, values the four exact fractions, distance-0 programs 151,999 machine steps each, distance-1 programs 168,480 each, distance-2 program 176,632 and distance-3 program 180,659, largest 180,659 and all six sum to 998,249, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at 1/10000, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/10000 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 189,476 steps; 5 focused tests pass in 167.41 s; up next is the `probability` substrate fact at rate 1/10000 for right, wrong and refused, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 386 pre-registration: §7.30 declares the `confidence` substrate fact at bit-flip rate 1/1000 for distances 0..3 as GLM-BAT before code -- one certificate step computed from the Golay census and the coset weight counts, six declared questions, marks T1-T4, C1, C2 and P1; the control at rate 1/10000 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 385 review: the local Phase 385 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/1000 rule and the batch program agree (right is the weighted binomial sum over weights 0..3, refused is 1771 times the weight-4 coset sum with weights 999^(24-w), wrong is 1000^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 385: the `probability` substrate fact at rate 1/1000 for right, wrong and refused is said as GLM-BAT in §7.29 -- 6 declared questions admitted with one certificate step computed and no carried step, values the three exact fractions, right programs 176,913 machine steps each, wrong programs 176,943 each and refused programs 176,858 each, largest 176,943 and all six sum to 1,061,428, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10000 (the control) still return no chain, and two facts right and refused in one program walk the census once at 177,714 steps; 5 focused tests pass in 189.79 s; up next is the `confidence` substrate fact at rate 1/1000 for distances 0..3, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 385 pre-registration: §7.29 declares the `probability` substrate fact at bit-flip rate 1/1000 for the outcomes right, wrong and refused as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the control at rate 1/10000 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 384 review: the local Phase 384 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/100 rule and the batch program agree (99^(24-d) over the weighted coset sum, reduced by the gcd), the census count 4096, minimum weight 8, distance bound and coset sum 4096 are checked, and extra spaces in one `typed_ladder.py` docstring line are tidied; the stored run counts are unchanged and the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 384: the `confidence` substrate fact at rate 1/100 for distances 0..3 is said as GLM-BAT in §7.28 -- 6 declared questions admitted with one certificate step computed and no carried step, values the four exact fractions, distance-0 programs 151,849 machine steps each, distance-1 programs 168,255 each, distance-2 program 176,437 and distance-3 program 180,519, largest 180,519 and all six sum to 997,164, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at 1/1000, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/1000 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 189,101 steps; 5 focused tests pass in 160.68 s; up next is the `probability` substrate fact at rate 1/1000 for right, wrong and refused, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 384 pre-registration: §7.28 declares the `confidence` substrate fact at bit-flip rate 1/100 for distances 0..3 as GLM-BAT before code -- one certificate step computed from the Golay census and the coset weight counts, six declared questions, marks T1-T4, C1, C2 and P1; the control at rate 1/1000 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 383 review: the local Phase 383 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/100 rule and the batch program agree (right is the weighted binomial sum over weights 0..3, refused is 1771 times the weight-4 coset sum with weights 99^(24-w), wrong is 100^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 383: the `probability` substrate fact at rate 1/100 for right, wrong and refused is said as GLM-BAT in §7.27 -- 6 declared questions admitted with one certificate step computed and no carried step, values the three exact fractions, right programs 176,688 machine steps each, wrong programs 176,728 each and refused programs 176,668 each, largest 176,728 and all six sum to 1,060,168, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/1000 (the control) still return no chain, and two facts right and refused in one program walk the census once at 177,299 steps; 5 focused tests pass in 172.47 s; up next is the `confidence` substrate fact at rate 1/100 for distances 0..3, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 383 pre-registration: §7.27 declares the `probability` substrate fact at bit-flip rate 1/100 for the outcomes right, wrong and refused as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the control at rate 1/1000 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 382 review: the local Phase 382 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10 rule and the batch program agree (9^(24-d) over the weighted coset sum, reduced by the gcd), the census count 4096, minimum weight 8, distance bound and coset sum 4096 are checked, one over-indented line in `carried_read.py` and extra spaces in one `typed_ladder.py` docstring line are tidied, the stored run counts are unchanged and the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 382: the `confidence` substrate fact at rate 1/10 for distances 0..3 is said as GLM-BAT in §7.26 -- 6 declared questions admitted with one certificate step computed and no carried step, values the four exact fractions, distance-0 programs 151,749 machine steps each, distance-1 programs 168,095 each, distance-2 program 176,277 and distance-3 program 180,404, largest 180,404 and all six sum to 996,369, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at 1/100, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/100 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 188,841 steps; 5 focused tests pass in 161.39 s; up next is the `probability` substrate fact at rate 1/100 for right, wrong and refused, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 382 pre-registration: §7.26 declares the `confidence` substrate fact at bit-flip rate 1/10 for distances 0..3 as GLM-BAT before code -- one certificate step computed from the Golay census and the coset weight counts, six declared questions, marks T1-T4, C1, C2 and P1; the control at rate 1/100 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 381 review: the local Phase 381 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10 rule and the batch program agree (right is sum_{k<=3} C(24,k) 9^(24-k), refused is 1771 times the weight-4 coset sum with weights 9^(24-w), wrong is 10^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 381: the `probability` substrate fact at rate 1/10 for right, wrong and refused is said as GLM-BAT in §7.25 -- 6 declared questions admitted with one certificate step computed and no carried step, values the three exact fractions, right programs 176,458 machine steps each, wrong programs 176,488 each and refused programs 176,533 each, largest 176,533 and all six sum to 1,058,958, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/100 (the control) still return no chain, and two facts right and refused in one program walk the census once at 176,934 steps; 5 focused tests pass in 157.82 s; the first draft of the C1 control named rate 1/2, which Phase 380 already says, and is corrected to rate 1/100 before the final run; up next is the `confidence` substrate fact at rate 1/10 for distances 0..3, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 381 pre-registration: §7.25 declares the `probability` substrate fact at bit-flip rate 1/10 for the outcomes right, wrong and refused as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the control at rate 1/100 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 380 review: the local Phase 380 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/2 rule and the batch program agree (right is the 2325 words of weight at most 3, refused is the 1771 weight-4 cosets of 4096 words each, wrong is 2^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 380: the `probability` substrate fact at rate 1/2 for right, wrong and refused is said as GLM-BAT in §7.24 -- 6 declared questions admitted with one certificate step computed and no carried step, values the three exact fractions, right programs 176,228 machine steps each, wrong programs 176,303 each and refused programs 176,233 each, largest 176,303 and all six sum to 1,057,528, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10 (the old control) still return no chain, and two facts right and refused in one program walk the census once at 176,404 steps; 5 focused tests pass in 180.66 s; up next is the `probability` substrate fact at rate 1/10 for the outcomes right, wrong and refused, leaving the other substrate facts unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 380 pre-registration: §7.24 declares the `probability` substrate fact at bit-flip rate 1/2 for the outcomes right, wrong and refused as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the old control at rate 1/10 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 379 review: the local Phase 379 commit is reviewed before its push; no functional gap is found and no program line changes -- the right numerator is the binomial loop over weights 0..3 with running powers of 3, the refused numerator is the weight-4 coset weight enumerator times 1771 with the weight-4 counter starting at 1 for e4, the wrong numerator is 4^24 minus both, the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; one wording in §7.23 is made exact (the plan's two arguments and the three detail arguments); the 5 tests pass; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 379: the `probability` substrate fact at rate 1/4 for right, wrong and refused is said as GLM-BAT in §7.23 -- 6 declared questions admitted with one certificate step computed and no carried step, values the three exact fractions, right programs 176,418 machine steps each, wrong programs 176,433 each and refused programs 176,388 each, largest 176,433 and all six sum to 1,058,478, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rates 1/10 and 1/2 (the old controls) still return no chain, and two facts right and refused in one program walk the census once at 176,749 steps; 5 focused tests pass in 178.27 s; up next is the `probability` substrate fact at rate 1/2 for the outcomes right, wrong and refused, leaving the old control at rate 1/10 unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 379 pre-registration: §7.23 declares the `probability` substrate fact at bit-flip rate 1/4 for the outcomes right, wrong and refused as GLM-BAT before code -- one certificate step computed from the Golay census and the weight-4 coset counts, six declared questions, marks T1-T4, C1, C2 and P1; the old controls at rates 1/10 and 1/2 stay unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 378 review: the local Phase 378 commit is reviewed before its push; no functional gap is found, the coset weight counters and the gcd reduction have no dead or repeated line, the stored run counts are unchanged and the 5 tests pass; one overlong docstring line in `typed_ladder.py` is wrapped; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 378: the `confidence` substrate fact at rate 1/4 for distances 0..3 is said as GLM-BAT in §7.22 -- 6 declared questions admitted with one certificate step computed and no carried step, values the four exact fractions, distance-0 programs 151,684 machine steps each, distance-1 programs 168,020 each, distance-2 program 176,212 and distance-3 program 180,289, largest 180,289 and all six sum to 995,909, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at 1/10 (the old control) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 188,701 steps; 5 focused tests pass in 171.29 s; up next is the `probability` substrate fact at rate 1/4 for the outcomes right, wrong and refused, leaving the old controls at rates 1/10 and 1/2 unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 378 pre-registration: §7.22 declares the `confidence` substrate fact at bit-flip rate 1/4 for distances 0..3 as GLM-BAT before code -- one certificate step computed from the Golay census and the coset weight counts, six declared questions, marks T1-T4, C1, C2 and P1; the old control at rate 1/10 stays unsaid; no run yet).*

*Last altered 19 December 2026 (Phase 377 review: the local Phase 377 commit is reviewed before its push; no functional gap is found, the shared coset distance and the e2/e4 counters have no dead or repeated line, the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 377: the `outcome` substrate fact for the even weights 6..18 is said as GLM-BAT in §7.21 -- 10 declared questions admitted with one certificate step computed and no carried step, value mixed, each program 159,681 machine steps, largest 159,681 and all ten sum to 1,596,810, a last-step lie refused at step 1, the gate on and off leaves all ten answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts at weights 6 and 18 in one program walk the census once at 167,883 steps; 5 focused tests pass in 271.88 s; up next is `confidence` at rate 1/4 for distances 0..3; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 377 pre-registration: §7.21 declares the `outcome` substrate fact for the even weights 6..18 as GLM-BAT before code -- one certificate step computed from the Golay census and the e2/e4 coset counts, ten declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 376 review: the local Phase 376 commit is reviewed before its push; the descent rule uses the exact flip-weight formula over the 12 parity columns and skips the 12 unit columns (they give weight 5 or 7), so each program falls from 387 to 64 steps, largest 64, both sum to 128 and C2 126, with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 376: the `descent` substrate fact is said as GLM-BAT in §7.20 -- 2 declared questions admitted with one certificate step computed and no carried step, value False, each program 387 machine steps, largest 387 and both sum to 774, a last-step lie refused at step 1, the gate on and off leaves both answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts in one program compute and admit both steps at 772 steps; 5 focused tests pass in 9.10 s; up next is `outcome` for the even weights 6..18, leaving the old controls 4 and 20 unsaid; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 376 pre-registration: §7.20 declares the `descent` substrate fact as GLM-BAT before code -- one certificate step computed from the code's parity block `B` and the syndrome of the weight-2 error on coordinates 0 and 1, two declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 375 review: the local Phase 375 commit is reviewed before its push; the redundant positive-remainder check (`IF %XR% LSS 1`) is removed because the weight-4 equality already fails when the remainder is not positive, so each program falls from 131,105 to 131,104 steps, largest 131,104, all six sum to 786,624 and C2 131,205, with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 375: the `unique-fraction` substrate fact is said as GLM-BAT in §7.19 -- 6 declared questions admitted with one certificate step computed and no carried step, value 2325/4096, each program 131,105 machine steps, largest 131,105 and all six sum to 786,630, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts in one program walk the census once at 131,207 steps; 5 focused tests pass in 128.90 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 375 pre-registration: §7.19 declares the `unique-fraction` substrate fact as GLM-BAT before code -- one certificate step computed from the Golay census, the binomial count of words of weight at most 3 and the weight-4 check, six declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 374 review: the local Phase 374 commit is reviewed before its push; one redundant lower-bound program line is removed, so each program falls from 131,014 to 131,013 steps, largest 131,013 and all six sum 786,078, C2 131,023, with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 374: the `confidence` substrate fact at rate 1/2 for distances 0..3 is said as GLM-BAT in §7.18 -- 6 declared questions admitted with one certificate step computed and no carried step, value 1/4096, each program 131,014 machine steps, largest 131,014 and all six sum to 786,084, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts in one program walk the census once at 131,025 steps; 5 focused tests pass in 130.81 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 374 pre-registration: §7.18 declares the `confidence` substrate fact at rate 1/2 for distances 0..3 as GLM-BAT before code -- one certificate step computed from the Golay census and plain arithmetic, six declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 373 review: no functional gap and no generated program change; the `carried_read` module summary now names Phases 369 to 373; the counts stay each program 143,459 steps, largest 143,459, all eight sum 1,147,672 and C2 143,627 with all marks still met; the 5 tests pass and the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 373: the `outcome` substrate fact for the odd weights 5..19 is said as GLM-BAT in §7.17 -- 8 declared questions admitted with one certificate step computed and no carried step, value wrong, each program 143,459 machine steps, largest 143,459 and all eight sum to 1,147,672, a last-step lie refused at step 1, the gate on and off leaves all eight answers unchanged, covering radius, closure xor, probability at 1/10 and an outcome of 20 errors still return no chain, and two facts in one program walk the census once at 143,627 steps; 5 focused tests pass in 183.09 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 373 pre-registration: §7.17 declares the `outcome` substrate fact for the odd weights 5..19 as GLM-BAT before code -- one certificate step computed from the even codewords, the radius-3 ball count and the Golay census, eight declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 372 review: no functional gap and no generated program change; the `carried_read` module summary now names Phases 369 to 372; the counts stay 131,018 for AND, 131,024 for OR, largest 131,024, sum 524,084 and C2 135,135 with all marks still met; the 5 tests pass in 94.64 s and the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 372: the `closure` substrate fact for AND and OR is said as GLM-BAT in §7.16 -- 4 declared questions admitted with one certificate step computed and no carried step, value not always, AND programs 131,018 steps each and OR programs 131,024 steps each, largest 131,024 and all four sum to 524,084, a last-step lie refused at step 1, the gate on and off leaves all four answers unchanged, covering radius, closure xor, probability at 1/10 and an outcome of 20 errors still return no chain, and two facts in one program walk the census once at 135,135 steps; 5 focused tests pass in 93.61 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 372 pre-registration: §7.16 declares the `closure` substrate fact for AND and OR as GLM-BAT before code -- one certificate step computed from a generator-row witness and the Golay census, four declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 371 review: no functional gap; the redundant complement-weight and radius program lines are removed, so each program falls from 135,110 to 135,107 steps, largest 135,107 and all five sum to 675,535, C2 135,114, with all marks still met; the `typed_ladder` docstring now names `outcome` and `probability`; the 5 tests pass in 112.47 s; the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 371: the `outcome` substrate fact at weights 21..24 is said as GLM-BAT in §7.15 -- 5 declared questions admitted with one certificate step computed and no carried step, value wrong, each program 135,110 machine steps, largest 135,110 and all five sum to 675,550, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor, probability at 1/10 and an outcome of 20 errors still return no chain, and two facts in one program walk the census once at 135,117 steps; 5 focused tests pass in 111.90 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 371 pre-registration: §7.15 declares the `outcome` substrate fact at weights 21..24 as GLM-BAT before code -- one certificate step computed from the all-ones codeword and minimum weight 8, five declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 370 review: no functional gap; two rate checks are merged into one check that accepts only 0 and 1, no generated program line changes, and the re-read counts stay at 6 for rate 0, 131,010 for rate 1, largest 131,010, sum 393,042 and C2 131,017 with all marks still met; the 5 tests pass; the study now says the machine accepts only 0 or 1; the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 370: the `probability` substrate fact at bit-flip rates 0 and 1 is said as GLM-BAT in §7.14 -- 5 declared questions admitted with one certificate step computed and no carried step, values 1, 0, 0, 1 and 0, rate-0 programs 6 steps each, rate-1 programs 131,010 steps each, largest 131,010 and all five sum to 393,042, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor, probability at 1/10 and probability at 1/2 still return no chain, and two facts in one program walk the census once at 131,017 steps; 5 focused tests pass in 68.37 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 370 pre-registration: §7.14 declares the `probability` substrate fact at bit-flip rates 0 and 1 as GLM-BAT before code -- one certificate step computed from the rate and the weight-24 census at rate 1, five declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 369 review: no functional gap; one redundant lower-bound program line is removed, so each program falls from 131,014 to 131,013 steps, largest 131,013 and sum 655,065, C2 131,020, with all marks still met; the 5 tests pass in 108.98 s; the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 369: the `outcome` substrate fact for 0..3 errors is said as GLM-BAT in §7.13 -- 5 declared questions admitted with one certificate step computed and no carried step, value right, each program 131,014 machine steps, largest 131,014 and all five sum to 655,070, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor, probability and an outcome of 4 errors still return no chain, and two facts in one program walk the census once at 131,021 steps; 5 focused tests pass in 109.56 s; no stored reading retaken and no Lean verification claimed).*

*Last altered 19 December 2026 (Phase 369 pre-registration: §7.13 declares the `outcome` substrate fact for 0..3 errors as GLM-BAT before code -- one certificate step computed from the minimum weight, five declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 368 review: no functional gap; five redundant rate-bound program lines are removed, so the rate-0 program falls from 11 to 6 steps and the other programs by 5; the re-read counts are 143,297 for each rate strictly between 0 and 1, 131,010 for rate 1, largest 143,297 and sum 560,907, C2 143,304, with all marks still met; the 5 tests pass; the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 368: the `always-right` substrate fact is said as GLM-BAT in §7.12 -- 5 declared questions admitted with one certificate step computed and no carried step, values False, False, False, True and False, largest program 143,302 steps and all five sum to 560,932, a last-step lie refused at step 1, no answer moving with the gate on and off, covering radius, closure xor and probability still returning no chain, and two facts in one program walking the census once at 143,309 steps; 5 focused tests pass in 100.89 s; no stored reading retaken).*

*Last altered 19 December 2026 (Phase 368 pre-registration: §7.12 declares the `always-right` substrate fact as GLM-BAT before code -- one certificate step computed from the rate and the Golay census, five declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 19 December 2026 (Phase 367 review: no functional gap; one wording slip in the rule is corrected (`word 15 is not a codeword`) and the first-run history is removed from the `tool_machine` docstring, kept in §7.11; the 5 tests pass; the commit is amended and pushed).*

*Last altered 19 December 2026 (Phase 367: the `corrects` substrate fact is said as GLM-BAT in §7.11 -- 4 declared questions admitted with one certificate step computed and no carried step, value 3, largest program 143,298 steps and all four sum to 573,192, a last-step lie refused at step 1, no answer moving with the gate on and off, covering radius, closure xor and probability still returning no chain, and two facts in one program walking the census once at 143,305 steps; the first run halted at exit 2 because the census does not walk the all-zero word, and the distance-4 counter starts at 1 for it; 5 focused tests pass in 101.57 s; no stored reading retaken).*

*Last altered 19 December 2026 (Phase 367 pre-registration: §7.11 declares the `corrects` substrate fact as GLM-BAT before code -- one certificate step computed from the Golay census, the least nonzero weight and a weight-4 tie witness, four declared questions, marks T1-T4, C1, C2 and P1; no run yet).*

*Last altered 18 December 2026 (Phase 366 review: the stale factorise control in `test_typed_certificates.py` is moved above 10^9 to `factorise 1000000007`, and its docstring and README row now name the 10^9 bound; no answer, mark or test count changes).*

*Last altered 18 December 2026 (Phase 366: the trial-division bound for `prime` and `factorise` is raised from 10^8 to 10^9 in §7.10 -- 9 questions admitted with literal read and last step computed, no carried, largest 189,755 steps and all nine sum to 762,537, a last-step lie refused at step 2, no answer moving with the gate on and off, factorise above 10^9 returning no chain, and a composite factor above the old bound halted at exit 2; the other substrate facts remain unsaid; no stored reading retaken).*

*Last altered 18 December 2026 (Phase 365 review: no functional gap; the branch for weights 8, 12 and 16 is simplified to one table and the C2 read names the values 0 and 1; no answer or mark changes).*

*Last altered 18 December 2026 (Phase 365: the rest of the weight counts, weights 1-24 other than 8, 12 and 16, are said as GLM-BAT in §7.9 -- 6 questions admitted with no carried step, largest program 131,009 steps and all six sum to 786,054, a last-step lie refused at step 1, no answer moving with the gate on and off; the other substrate facts remain unsaid; no stored reading retaken).*

*Last altered 18 December 2026 (Phase 364 review: §7.8's review fixes one stale sentence in the census docstring, adds the least-weight check to the list, and simplifies the test fixture; no answer or mark changes).*

*Last altered 18 December 2026 (Phase 364: a declared slice of the typed planner's substrate facts is said as GLM-BAT in §7.8; the other substrate facts remain unsaid).*

*Last altered 18 December 2026 (Phase 362: the typed planner's factorise certificate plans are said as GLM-BAT in §7.7; the substrate facts remain unsaid).*

*Last altered 18 December 2026 (Phase 361: the typed planner's linear and Bezout certificate plans are said as GLM-BAT in §7.6; factorise and substrate facts remain unsaid).*

*Last altered 18 December 2026 (Phase 360: the typed planner's ordering and extremum plans are now said as GLM-BAT in `FOLD_MACHINE_STUDY.md` §7.7; linear, Bezout, factorise and substrate facts remain unsaid).*

*Last altered 31 October 2026 (repository check: re-measured; 11 of 12 measured marks by the reconstructed module, where the round recorded 12 of 12 and L1 — F1 not met, its baseline lost, §7.5; the round's record is kept as written.)*

---

## 0. What this document is

A **pre-registration** for Phase 153 (§§0–6, committed before the stored
measurement; §7 is what came out), item 2 of [`STATUS.md`](../STATUS.md)
§2.1 (*the operations ladder beyond the stepwise planner*, left by Phases 125
and 151, [`PLANNER_LADDER_STUDY.md`](PLANNER_LADDER_STUDY.md) §7.4). The owner
asked for this round to run more of the system through the batch machine —
the session's default domains and the typed planner — *and* to have the
machine check carried values itself, with Three Column Thinking in mind. Item
1 of §2.1 (the question at the three remaining ties) is postponed at the
owner's request until more such ties accumulate or a higher mechanism for
them is found; it stays on the To-Do list.

**What Phase 151 left.** Every chain of the stepwise planner was a GLM-BAT
program, but 2,314 of its 2,494 steps were *carried*: written into the
program as data. A lie in a carried step was invisible at its own step and
caught downstream in only 87 of 168 cases.

**What this round builds.**

* **The registers as machine files** (`reasoning/register_files.py`). Every
  declared register table — the `element` and `molecule` source tables, the
  ITS-90 fixed points, and the carrier attributes of the session's eight
  default domains — is written as `reg/<table>.txt`, one line
  `@<row>.<field>=<value>;` per scalar entry whose key and value avoid the
  delimiters and GLM-BAT's special characters. The element table is written
  from the frozen snapshot by the module's own reader, not from the loaded
  register, and compared with it entry for entry.
* **Reads instead of carries** (`reasoning/carried_read.py`, the reading
  mode of `planner_ladder.check_chain`). A `lookup` step's file is written
  only when `FIND "@row.field=value;" < reg/<table>.txt` succeeds; a `given`,
  `measured` or `literal` step's only when its value is among the question's
  own numbers in `q.txt`. `gcd`, `lcm`, `parity`, `prime` (up to `10^8`, by
  trial division in a loop), `larger`, `comparative` and the folds `even`,
  `odd`, `max`, `min` are computed. The stepwise gate (`stepwise.READ`) runs
  in this mode.
* **Number words as junctions.** The question reader identifies a declared
  list of number words with their numbers (`twice`, `double`, `half`,
  `halve`, `negate` — the stepwise grammar's own — and `triple`, `a dozen`,
  `a score`, `a quarter`, …), by the junction rule (two names are one only
  where a declared junction identifies them). Widening it is adding a row.
* **The typed planner through the machine** (`reasoning/typed_ladder.py`).
  An answered `arith`, `gcd`, `lcm`, `prime` or `convert` plan is said as a
  chain — the numbers read from the question, the operation computed — and
  refused as `MACHINE_DRIFT` if the machine disagrees.
* **The session's field answers through the machine.** A `field` answer
  whose value is a scalar of a register table is one read; the session
  refuses it if the machine does not find it.

**Three Column Thinking.** Column 3 here is GLM-BAT's second interpreter,
given the same seed files: it re-runs every program and asserts the claim.
Building the round found one disagreement between the two interpreters: a
line with two redirections (`FIND "…" < reg/x.txt > r.txt`) is read by the
machine and not by column 3's reader. The reads therefore send the found
line to the output stream — which becomes the run's read log — rather than
to a file.

**What was known before this was written.** The marks were run while the
code was built. The first run of C1 refused one chain (*…then halve it*:
the literal 2 is not written as a digit), which is why the number-word
junctions exist; the first run of T2 missed one lie (*is 1000003 prime?*,
above the first bound of `10^6`), which is why the bound is `10^8` and why
T2 counts only plans whose last step the machine computes. The baseline of
the frozen path (`reasoning/_data/carried_read_baseline.json`, 697 texts)
was taken with the round's two switches off, which restores the answering
path as Phase 152 left it. **The stored measurement had not been taken when
this was committed.**

## 1. What is proved before any code

`RequestProject/GLM/CarriedRead.lean` (namespace `GLM.CarriedRead`); no
`sorry`, standard axioms only.

* `sep_cancel` — a separator absent from both left parts splits two lists
  at the same place.
* `line_infix_iff` — with keys and values free of `@`, `=`, `;`, the needle
  `@k=v;` occurs in the line `@k'=v';` exactly when `k = k'` and `v = v'`.
* `find_iff_mem` — `FIND` finds `@k=v;` in a register file exactly when the
  register holds `(k, v)`; `find_iff_eq` — with unique keys, exactly when
  `v` is the register's value at `k`.
* `machine_honest_below`, `honest_no_drift`, `first_lie_drifts` — over a
  chain of computed steps, checked reads and unchecked carried steps: an
  honest chain never drifts, and the first lie drifts at its own step
  whether it is computed or read, with nothing before it drifting.
* `no_drift_iff` — when every step the machine does not compute is an exact
  read, no drift holds exactly when the chain is honest.

## 2. The questions

* The register tables as the session holds them.
* The 174 chains the stepwise planner answers among its 283 recorded texts
  (Phase 151's baseline).
* The corpus: those 283 texts (through the router), the typed planner's six
  sets (through `ask_planned`) and the evaluation's cases (through `ask`) —
  697 texts.
* Every written register entry asked as `field <field> of <row>`.

## 3. The marks, declared before the measurement

| mark | claim |
|---|---|
| **L1** | `CarriedRead.lean` builds with the full `lake build`, no `sorry`, standard axioms only |
| **R1** | every register table written with unique keys; the snapshot reading agrees with the loaded element register on every scalar entry |
| **R2** | per table, a GLM-BAT program finds every entry with `FIND` (exit 0), and a program with every value altered finds none |
| **C1** | every answered chain, said with reads: halts with exit 0, no drift, the gated pipeline promotes |
| **C2** | the last register read of every chain that has one, raised by one: the first drift is that step, the pipeline does not promote, the seed files are restored |
| **C3** | the same at the last question read: caught at its step whenever the altered value is not another number of the question |
| **C4** | the same at the last step the round newly computes (a verdict flipped, a row swapped, a number raised) |
| **C5** | both column-3 scripts of every chain, given the seed files, verify; the run claim with its last file altered and the pipeline claim with its promotion flipped are rejected |
| **T1** | every answered typed plan of the said kinds over the corpus is admitted |
| **T2** | every such plan whose last step the machine computes, with its claim altered, is refused |
| **S1** | every written entry asked as a field: answered; every answer from that table read by the machine and admitted |
| **S2** | each of those with its value altered is refused |
| **F1** | every baseline text asked again with the switches on: the same status and the same answer text |

## 4. What would count against

C1, T1 or S1 failing on honest data would mean a read does not read what the
planner reads (or the reader is wrong). C2, C4 or T2 failing would mean a
lie the proof says is seen is not. F1 failing would mean the gates moved an
answer.

## 5. What is not claimed

* A question read is **membership**: a lie that is another number of the
  same question is not seen (`find_iff_mem`, not `find_iff_eq`).
* What stays carried — tool answers, planner computations, the folds the
  machine does not compute (rank, median, quartiles, the k-th largest, top),
  and the steps whose inputs are verdicts — is still trusted, and counted.
* A field value that is a tuple, a mapping, or holds a special character is
  not read; the `lean`, `python` and `function` tables are not registers and
  are not given to the machine.
* The register files are the register as loaded (and, for the element
  table, as the snapshot holds it); the machine checks the planner against
  the data, not the data against the world.

## 6. Files

* `RequestProject/GLM/CarriedRead.lean` — L1.
* `glm_universal/reasoning/register_files.py`, `carried_read.py`,
  `typed_ladder.py`; the reading mode of `planner_ladder.py`; the gates in
  `runtime/stepwise.py`, `runtime/semantic_plan.py`, `runtime/session.py`.
* `glm_universal/reasoning/carried_read_study.py` — the marks;
  `python3 -m glm_universal.tools carried-read [--write] [--baseline]`.
* `glm_universal/tests/test_carried_read.py`.

## 7. What came out

`python3 -m glm_universal.tools carried-read` (stored in
`reasoning/_data/carried_read_study.json`, digest-guarded).

In short: the machine now reads almost everything the stepwise planner used
to hand it as data, and the typed planner and the session's field answers
pass through the same machine; every honest answer is admitted, every
declared lie is found where the proof says it is, and no answer moved.

### 7.1 The marks

| mark | result | met |
|---|---|---|
| **L1** | `CarriedRead.lean` builds with the full `lake build`, no `sorry`; `#print axioms` shows at most `propext`, `Classical.choice`, `Quot.sound` | yes |
| **R1** | 8,408 entries written in 11 tables (2,438 not sayable: tuples, mappings, special characters), 0 duplicated keys; the snapshot reading agrees with the loaded element register on 1,965 of 1,965 entries | yes |
| **R2** | every entry found by `FIND` and no altered entry found, in each of the 10 tables that hold an entry (`carrier:economics` holds no scalar) | yes |
| **C1** | 174 of 174 chains admitted: 2,087 register reads, 102 question reads, 213 computed steps, 92 carried (16,125 lines, 16,835 machine steps) | yes |
| **C2** | 121 of 121 lies at the last register read: the first drift is the lie, not promoted, the seed restored | yes |
| **C3** | 54 of 54 lies at the last question read caught at their step; in 3 more chains the altered value is another number of the same question, and those 3 are not seen (as declared) | yes |
| **C4** | 42 of 42 lies at the last newly computed step found at that step | yes |
| **C5** | 174 of 174 run scripts and 174 of 174 pipeline scripts verify with the seed files; 348 of 348 mutants rejected | yes |
| **T1** | of the 171 answered typed plans, 42 are of the said kinds (arith 10, convert 13, gcd 7, lcm 1, prime 11): 42 of 42 admitted | yes |
| **T2** | 42 of 42 altered claims refused (none has a carried last step) | yes |
| **S1** | 8,408 entries asked as fields, 8,408 answered; 7,716 answered from the table asked (the rest by a table of higher priority holding the same row and field), 7,716 of 7,716 read and admitted | yes |
| **S2** | 7,716 of 7,716 altered values refused | yes |
| **F1** | 697 of 697 texts — the 283 stepwise texts, the typed planner's six sets (197) and the 217 evaluation cases — the same status and the same answer text | yes |

*Re-taken at Phase 154* (the `corpus` query kind and its evaluation cases):
12 of 12 marks again. F1 now reads 697 of 697 with the same status and 661
of 697 with the same text; every one of the 36 moved texts is a declared
move — the 28 outside the evaluation set are exactly the old text with
`'corpus'` added to the refusal's list of query kinds, and the 8 evaluation
cases are moves `ties_ladder_frozen` declares (the reports the tree measures
of itself, and the same refusal list). F1 was amended at that
re-take from *the same text* to *the same text or a declared move*.

### 7.2 What is still carried

The 92 carried steps are 48 folds the machine does not compute (rank,
median, quartiles, the k-th largest, top, and the bounded folds), 31
planner computations (tool answers and one conversion), 7 axiom steps whose
inputs the machine does not hold as numbers, and 3 each of `choose` and
`first` whose inputs are verdicts. A lie at the last numeric carried step
(37 chains) is never found at its step; 5 are found downstream and 32 are
not seen.

### 7.3 What this answers

The two halves of the owner's item are done. **The machine checks carried
values itself**: a register value is no longer data the planner hands it
but an entry it finds in its own copy of the register, so a lie there is
found at its own step (`first_lie_drifts`), which Phase 151 could not do.
**More of the system runs through the machine**: the typed planner's exact
computations and every scalar field answer of the session's default domains
are now GLM-BAT programs gated by the machine, with column 3 as the second
interpreter (Three Column Thinking's check, applied to the machine's own
reads). Faculty: **refusal** — the gates add the power to withhold an answer
whose data or arithmetic disagrees with the machine; over the recorded
questions they withhold nothing, because nothing disagrees.

### 7.4 What is left

* The 92 carried steps: the remaining folds (rank, median, quartiles, top,
  the k-th largest) need a sort in GLM-BAT; tool answers need the tool's
  own computation said as GLM-BAT.
* A question read is membership; reading a given at its position in the
  question would make it exact.
* The number-word junctions are a short declared list; a junction table
  shared by the planner and the machine (so a word the planner reads is
  always a word the machine reads) would close the gap by construction.
* The plan search and the remaining substrate facts are not yet said as
  GLM-BAT. Ordering and extremum were taken by Phase 360
  (`FOLD_MACHINE_STUDY.md` §7.7); linear and Bezout by Phase 361 (§7.6);
  factorise by Phase 362 (§7.7); a declared slice of the substrate facts by
  Phase 364 (§7.8); the remaining weight counts by Phase 365 (§7.9); the
  trial-division bound raised to 10^9 by Phase 366 (§7.10); the `corrects`
  substrate fact by Phase 367 (§7.11); `always-right` by Phase 368 (§7.12);
  `outcome` for 0..3 errors by Phase 369 (§7.13); `probability` at rates 0
  and 1 by Phase 370 (§7.14); `outcome` at weights 21..24 by Phase 371
  (§7.15); `closure` for AND and OR by Phase 372 (§7.16); `outcome` at the odd
  weights 5..19 by Phase 373 (§7.17); `confidence` at rate 1/2 for distances
  0..3 by Phase 374 (§7.18); `unique-fraction` by Phase 375 (§7.19);
  `descent` by Phase 376 (§7.20); `outcome` for the even weights 6..18 by
  Phase 377 (§7.21); `confidence` at rate 1/4 for distances 0..3 by Phase
  378 (§7.22); `probability` at rate 1/4 for right, wrong and refused by
  Phase 379 (§7.23); `probability` at rate 1/2 for right, wrong and refused
  by Phase 380 (§7.24); `probability` at rate 1/10 for right, wrong and
  refused by Phase 381 (§7.25); `confidence` at rate 1/10 for distances
  0..3 by Phase 382 (§7.26); `probability` at rate 1/100 for right, wrong
  and refused by Phase 383 (§7.27); `confidence` at rate 1/100 for
  distances 0..3 by Phase 384 (§7.28); `probability` at rate 1/1000 for
  right, wrong and refused by Phase 385 (§7.29); `confidence` at rate
  1/1000 for distances 0..3 by Phase 386 (§7.30); `probability` at rate
  1/10000 for right, wrong and refused by Phase 387 (§7.31); `confidence`
  at rate 1/10000 for distances 0..3 by Phase 388 (§7.32);
  `covering-radius` by Phase 389 (§7.33); `outcome` at the even weights 4
  and 20 by Phase 390 (§7.34); `closure` for XOR by Phase 391 (§7.35); the
  `factorise` bound raised to 10^12 with Pratt certificates above 10^9 by
  Phase 392 (§7.36); the plan search's licence rule by Phase 393 (§7.37);
  `probability` at rate 1/5 by Phase 394 (§7.38); `confidence` at rate
  1/5 by Phase 395 (§7.39); `probability` at rate 1/3 by Phase 396
  (§7.40); `confidence` at rate 1/3 by Phase 397 (§7.41); `probability`
  at rate 3/10 by Phase 398 (§7.42); `confidence` at rate 3/10 by Phase
  399 (§7.43); `probability`
  at rate 2/5 by Phase 400 (§7.44); `confidence` at rate 2/5 by Phase
  401 (§7.45); `probability` at rate 3/5 by Phase 402 (§7.46);
  `confidence` at rate 3/5 by Phase 403 (§7.47); `probability` and
  `confidence` at rate 1/6, and the source-grounded reach refusal, by
  Phase 480 (§7.48); the named rate list is complete, while other rates
  and the prime above 10^9 stay unsaid.

### 7.5 Re-measured on 31 October 2026

*Added 31 October 2026 (repository check: re-measured).* The measurement
module (`reasoning/carried_read_study.py`) was lost in the October 2026
reorganisation and rebuilt from this document and the tests; the answering-path
gates of this round (`runtime/stepwise.py`, `runtime/semantic_plan.py`,
`runtime/session.py`) are present again, and the measurement was taken again
(`tools carried-read --write`). The figures are **the reconstruction's**: its
corpus of texts is rebuilt (270 texts, where the round recorded 283 stepwise
texts), so the counts differ from §7.1 and do not replace it. The table gives the
round's record beside the re-measured figure for every mark.

| mark | the round's record (§7.1) | re-measured | met |
|---|---|---|---|
| **R1** | 8,408 entries in 11 tables, 0 duplicated; snapshot 1,965 of 1,965 | 8408 entries in 11 tables, 0 duplicated keys (2438 not sayable); snapshot 1965/1965 agree | yes |
| **R2** | every entry found, no altered entry found, 10 tables | the same, 10 tables | yes |
| **C1** | 174 of 174 admitted; 2,087 register reads, 102 question reads, 213 computed, 92 carried | 187/187 admitted; 226 computed, 2214 read (2111 register, 103 question), 92 carried | yes |
| **C2** | 121 of 121 register lies | 134/134 first drift at the lie, rolled back | yes |
| **C3** | 54 of 54 question lies; 3 are other numbers of the question | 54/54 caught; 4 lies are other numbers of the question | yes |
| **C4** | 42 of 42 computed lies | 35/35 | yes |
| **C5** | 174/174 run and pipeline scripts; 348 of 348 mutants | 187/187 run, 187/187 pipeline; 374/374 mutants rejected | yes |
| **T1** | 42 of 42 said typed plans admitted | 41/41 admitted (arith 9, convert 13, gcd 7, lcm 1, prime 11) | yes |
| **T2** | 42 of 42 altered claims refused | 41/41 refused | yes |
| **S1** | 7,716 of 7,716 read and admitted (8,408 asked) | 7716/7716 admitted (8408 asked) | yes |
| **S2** | 7,716 of 7,716 refused | 7716/7716 refused | yes |
| **F1** | 697 of 697 texts unchanged | not measured: `reasoning/_data/carried_read_baseline.json` was lost in the October 2026 reorganisation | no |

So **11 of 12 measured marks** (L1 by the build: `CarriedRead.lean`, 8 of 8
theorems, no `sorry`). F1 cannot come back as recorded: a baseline taken now
would compare the answering path with itself.

### 7.6 The typed planner's linear and Bezout certificate plans, said as GLM-BAT (Phase 361)

**What is said now.** An answered ``linear`` or ``bezout`` plan of the typed
planner's ``certificate`` frame is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``). This leaves
``factorise`` (its answer text uses ``^``, which the machine's sayable text
alphabet excludes) and ``substrate`` facts unsaid.

**The chain shape, worked out from the definition.**

* The inputs are ``literal`` steps read from the question: ``a``, ``b`` for
  Bezout; ``a``, ``b``, ``c`` for the linear equation.
* One final ``certificate`` step has the planner's answer text as its claim
  and the witness in its detail. The machine does not search for a witness:
  it checks the offered witness independently and writes the answer text
  from the numbers it checked.
  * **Bezout**: details ``g``, ``x``, ``y``. The machine checks
    ``g >= 0``, ``a*x + b*y = g``, and either ``g = 0`` with ``a = b = 0`` or
    ``g`` divides both ``a`` and ``b``. It writes ``g=x,y``.
  * **Linear, family**: details ``x0``, ``y0``, ``sx``, ``sy``. The machine
    checks ``a*x0 + b*y0 = c`` and ``a*sx + b*sy = 0``, computes
    ``g = gcd(|a|, |b|)`` by Euclid's loop, requires ``g > 0``, checks that
    ``g`` divides ``a`` and ``b``, and checks that ``(sx, sy)`` is
    ``(b/g, -a/g)`` or its negative. It writes
    ``x=x0+sx*k,y=y0+sy*k``.
  * **Linear, none**: the machine computes ``g = gcd(|a|, |b|)`` by Euclid;
    if ``g = 0`` it requires ``c != 0``, otherwise it requires that ``g``
    does not divide ``c``. It writes ``none``.
  * **Linear, everything**: the machine checks ``a = b = c = 0`` and writes
    ``everything``.
* ``typed_ladder.KINDS`` gains ``linear`` and ``bezout``; the ``certificate``
  step is computed in ``reasoning/carried_read.py`` and checked by the gate
  like any other computed text step.

**The declared nine questions.** Five linear equations: ``solve 2x + 3y = 5
in integers`` (family), ``solve 2x + 4y = 5 in integers`` (none), ``solve 0x +
0y = 0 in integers`` (everything), ``solve 0x + 0y = 1 in integers`` (none),
``solve -2x + 3y = 1 in integers`` (family with a negative coefficient).
Four Bezout identities: ``the bezout coefficients of 12 and 18``, ``the
bezout coefficients of 0 and 0``, ``the bezout coefficients of -12 and 18``,
``the bezout identity of 7 and 0``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the five linear questions is said and computed | 5 of 5 admitted, literals read, last step computed, no carried | **met**: 5 of 5 admitted, 3 literals read each, last step (4) computed, no carried |
| **T2** | every one of the four Bezout questions is said and computed | 4 of 4 admitted, literals read, last step computed, no carried | **met**: 4 of 4 admitted, 2 literals read each, last step (3) computed, no carried |
| **T3** | a lie at the last step of each said plan is refused at its step | 9 of 9 not admitted, first drift at the last step, nothing promoted | **met**: 9 of 9 not admitted, first drift at step 4 (linear) or 3 (Bezout), nothing promoted |
| **T4** | no answer moves | the nine questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 9 questions identical with the gate on and off (0 moved) |
| **T5** | the machine's value is the plan's own answer value | 9 of 9 admitted and last step value equals the plan value | **met**: 9 of 9 admitted, last step value equals the plan value |
| **C1** | a lie in the offered witness stops the run (control) | one linear witness and one Bezout witness altered: exit 2, not admitted | **met**: both controls halted at exit 2, not admitted |
| **C2** | the plan kinds not yet said stay unsaid (control) | `factorise` and `substrate` questions return `None` from `plan_chain` and `plan_check` | **met**: both answered questions return `None` from both calls |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 69 machine steps; all nine sum to 381 |

*Last altered 18 December 2026 (Phase 361).*

**What the run showed.** All nine declared questions are said and admitted
with no carried step: the five linear answers (family, none, everything, none
with zero coefficients, family with a negative coefficient) and the four
Bezout identities, including ``g = 0`` and a negative input. The machine
reads every input literal from the question, checks the offered witness
itself (including Euclid's loop for the linear step) and writes the answer
text from the checked numbers. Each linear program is 32 to 69 machine steps
and each Bezout program is 29 to 31; the largest is 69 and the nine sum to
381. A lie at the last step is refused at that step in all nine; a witness
lie in one linear and one Bezout plan stops at exit 2; an input lie to
another number of the same question passes the read and stops at the
certificate check with exit 2. The gate on and off leaves all nine answers
unchanged. ``factorise`` and ``substrate`` return no chain.
``tests/test_typed_certificates.py`` holds 10 tests; all 10 pass.

**Review (18 December 2026).** Fresh-eyes review found two gaps and fixed
them before the push. First, the linear family direction check used two
GOTO branches that both started from the same first value when ``b = 0`` and
``a > 0``, so an honest plan such as ``solve 2x + 0y = 4 in integers`` was
refused; the two vector checks are now two nested conditions on one flag,
which accepts ``(b/g, -a/g)`` or its negative in every case. Second, a plan
whose literal is not written in the question (``solve x + y = 5`` has an
implicit coefficient 1; ``solve 0x - 3y = 6`` writes ``3``, not ``-3``)
is no longer said: ``_certificate_chain`` returns ``None`` when an input
literal is not among the question's numbers. The unused ``CERT_KINDS``
tuple was removed (``linear`` and ``bezout`` are already in ``KINDS``).
Added controls: zero-coefficient families, the unwritten-literal boundary
and a scaled direction in the witness (refused at exit 2). The 10 tests
pass; the nine declared questions and marks are unchanged.

### 7.7 The typed planner's factorise certificate plans, said as GLM-BAT (Phase 362)

**What is said now.** An answered ``factorise`` plan of the typed planner's
``certificate`` frame is read as a chain and run by the batch machine in its
reading mode (``reasoning/typed_ladder.py``). This leaves the ``substrate``
facts unsaid.

**The chain shape, worked out from the definition.**

* The input is one ``literal`` step read from the question.
* One final ``certificate`` step has the planner's answer text
  (``p^e`` pairs joined by commas, or ``1`` for 1) as its claim and the
  offered prime factors ``(p, e)`` in its detail. The machine does not search
  for factors: it checks the offered factors independently and writes the
  answer text from them.
  * It requires ``n >= 1``; an empty factor list is accepted only when the
    product is 1.
  * The factors must be strictly ascending primes ``p >= 2`` with ``e >= 1``;
    the machine checks each ``p`` is prime by a trial-division loop and
    multiplies ``p`` by itself ``e`` times.
  * The product must equal the input ``n``; otherwise the run stops with
    exit code 2.
  * It writes ``p^e`` pairs joined by commas, or ``1`` when the list is
    empty. The caret is carried by GLM-BAT (tested directly: ``SET``, the
    gate and ``ECHO`` accept it); only the label check keeps its own strict
    alphabet.
* A plan with ``n > 10^8`` (the same trial-division bound as ``prime``) is
  not said: the machine's trial-division loop would exceed the stage budget.
* ``typed_ladder.KINDS`` gains ``factorise``; the ``certificate`` step is
  computed in ``reasoning/carried_read.py``.

**The declared eight questions.** ``factorise 1`` (empty product), ``factorise
4``, ``factorise 12``, ``factorise 91``, ``factorise 97``, ``factorise 360``,
``factorise 1000003`` and ``factorise 99999989``. All are at or below 10^8.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the eight factorise questions is said and computed | 8 of 8 admitted, literal read, last step computed, no carried | **met**: 8 of 8 admitted, 1 literal read each, last step (2) computed, no carried |
| **T2** | a lie at the last step of each said plan is refused at its step | 8 of 8 not admitted, first drift at the last step, nothing promoted | **met**: 8 of 8 not admitted, first drift at step 2, nothing promoted |
| **T3** | no answer moves | the eight questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 8 questions identical with the gate on and off (0 moved) |
| **T4** | the machine's value is the plan's own answer value | 8 of 8 admitted and last step value equals the plan value | **met**: 8 of 8 admitted, last step value equals the plan value |
| **C1** | a lie in the offered factors stops the run (control) | a wrong exponent and a composite factor with the right product: both exit 2, not admitted | **met**: all four controls (wrong exponent, composite factor, unsorted factors, zero exponent) halted at exit 2, not admitted |
| **C2** | the kinds not said stay unsaid (control) | ``factorise 998244353`` (answered, above 10^8) and a substrate question return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: both answered questions return ``None`` from both calls |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 60,017 machine steps; all eight sum to 66,349 |

*Last altered 18 December 2026 (Phase 362).*

**What the run showed.** All eight declared factorise questions are said and
admitted with no carried step: 1 (empty product), 4, 12, 91, 97, 360 (two and
three prime factors, repeated exponents), 1000003 and 99999989 (large primes
checked by trial division). The machine reads the one input literal from the
question, checks each offered factor is prime by trial division, checks the
exponents and strict ascending order, multiplies the factors out, compares the
product with the input, and writes the answer text (caret included) from the
checked factors. Each program is 16 to 60,017 machine steps; the largest is
60,017 and all eight sum to 66,349. A lie at the last step is refused at step
2 in all eight; wrong exponent, composite factor with the right product,
unsorted factors and a zero exponent all stop at exit 2. The gate on and off leaves all eight
answers unchanged. ``factorise 998244353`` (answered, above 10^8) and the
substrate question return no chain. ``tests/test_typed_factorisations.py``
holds 5 tests; all 5 pass. The column-3 run and pipeline scripts of
``factorise 91`` both verify.

**Review (18 December 2026).** Fresh-eyes review found no gap in the machine
checks: the product, strict order, exponent and trial-division checks cover
the witness. It simplified the factor-list parse to one expression and added a
zero-exponent witness control to C1. The 5 tests pass, and the 10 Phase 361
tests pass beside them.

### 7.8 A declared slice of the typed planner's substrate facts, said as GLM-BAT (Phase 364)

**What is said now.** A declared slice of the answered substrate facts of the
typed planner's ``substrate`` frame is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``). The other
substrate facts stay unsaid, as the factorise bound leaves factors above 10^8
unsaid.

**The slice, worked out from the definition.** The facts that follow from the
Golay code's own generator rows and plain arithmetic:

* ``codewords`` -- the four thousand and ninety-six codewords, counted by the
  machine's Gray-code walk over the code's generator rows.
* ``rate`` -- twelve information bits of twenty-four, from the same count.
* ``weight-count`` at weight 0, 8, 12 or 16 -- zero is the all-zero word only;
  eight, twelve and sixteen are read from the same census with its dodecad or
  weight-16 counter when the rule asks (one census per program).
* ``min-distance`` -- the least nonzero weight in the same census.
* ``perfect`` at length 23 or 24 -- the machine sums the radius-3 ball and
  compares ``codeword count x ball`` with ``2^length``.
* ``kissing`` -- the minimal Leech vectors from the same census:
  ``128 * octads + 4 * C(24,2) + 24 * codewords``.

**The chain shape.**

* One ``certificate`` step has the planner's answer text as its claim and
  ``kind = substrate`` with the fact key and arguments in its detail. There is
  no input literal: the fact and its argument are the plan's declaration.
* The machine computes the value from the definition, checks the census
  counters it reads (4,096 codewords; 759 octads; 2,576 dodecads; 759 words of
  weight 16; least nonzero weight 8), and writes the answer text from the
  computed number. It does not copy the planner's claim into the answer.
* A wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` gains ``substrate``; the ``certificate`` step is
  computed in ``reasoning/carried_read.py`` and the optional minimum-weight
  counter in ``reasoning/tool_machine.py``.

**The declared ten questions.** ``how many golay codewords are there``,
``what is the information rate of the golay code``, ``how many octads are
there``, ``how many dodecads are there``,
``how many codewords of weight 16 does the golay code have``,
``how many codewords of weight 0 does the golay code have``,
``what is the minimum distance of the golay code``,
``is the golay code perfect``,
``is the binary golay code of length 23 perfect``, and
``what is the kissing number of the leech lattice``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the ten substrate questions is said and computed | 10 of 10 admitted, last step computed, no carried | **met**: 10 of 10 admitted, last step (1) computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 10 of 10 admitted and last step value equals the plan value | **met**: 10 of 10 last step value equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 10 of 10 not admitted, first drift at the last step, nothing promoted | **met**: 10 of 10 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the ten questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 10 identical with the gate on and off (0 moved) |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, weight 6, closure xor and probability questions return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all 4 answered questions return ``None`` from both calls |
| **C2** | two said facts in one program walk the census once (control) | one ``CALL :GOLAY``, both steps computed and admitted | **met**: one ``CALL :GOLAY``, both steps computed and admitted |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,011 machine steps; all ten sum to 1,154,920 |

**What the run showed.** The ten declared questions are said and admitted with
no carried step and the last (only) step computed. The values are 4096
(codewords), 1/2 (rate), 759 (octads and weight 16), 2576 (dodecads), 1
(weight 0, six machine steps and no census), 8 (minimum distance), False and
True (perfect at lengths 24 and 23), and 196560 (kissing number). The programs
cost 126,913 to 131,011 steps except weight 0; the largest is 131,011 and all
ten sum to 1,154,920. Every last-step lie is refused at step 1; no answer
moves with the gate on and off; the four outside-slice questions return no
chain. ``tests/test_typed_substrate.py`` holds 5 tests; all 5 pass in 175.78 s.
The focused regression files (`test_typed_certificates.py`,
`test_typed_machine.py`, `test_tool_machine.py`) pass 44 tests with 1 skipped
in 193.10 s.

**Not claimed.** The other substrate facts (covering radius, corrects, outcome,
probability, always-right, confidence, unique-fraction, closure, descent and
weights other than 0, 8, 12 and 16) stay unsaid. The rules are worked out here,
not proved in Lean, and no Lean file is written for them. The stored readings
that record a step count are not re-taken: the owner holds the re-takes.

**Review (18 December 2026).** Fresh-eyes review found no functional gap in
the ten questions or the seven marks: the machine computes each value from
the census or plain arithmetic and checks the counters it reads. It simplified
the test fixture tuple (the unused plan object removed), fixed one stale
sentence in ``tool_machine``'s census docstring (the dodecad counter is
optional, not gone), added the least-weight check to the list above, and
recorded the review. The 5 tests pass; the ten declared questions and marks
are unchanged.

*Last altered 18 December 2026 (Phase 364).*

### 7.9 The rest of the codeword weights, said as GLM-BAT (Phase 365)

**What is said now.** The ``weight-count`` substrate fact for every weight
from 1 to 24 is read as a chain and run by the batch machine in its reading
mode (``reasoning/typed_ladder.py``). Phase 364 said the counts at 0, 8, 12
and 16 and left the others unsaid; this round closes that gap. Weight 0 stays
the all-zero word (one codeword, no census). Weights 1 to 24 are counted over
the Golay census; weights 8, 12 and 16 keep their existing counters and
checks, and every other weight gets its own counter, written only when the
program asks for it. The other substrate facts, factorise above 10^8 and the
plan search stay unsaid.

**The chain shape.**

* One ``certificate`` step with the planner's answer text as its claim and
  ``kind = substrate``, ``fact = weight-count``, ``args = (weight,)``. There
  is no input literal: the weight is the plan's declaration.
* The machine checks the question's weight is in 0..24 (otherwise it raises
  ``Unsaid``; the planner does not say it), walks the census once, checks
  ``YNALL = 4096`` and writes the answer from the computed counter. Weights
  8, 12 and 16 also check their declared counts (759, 2,576 and 759); the
  other weights write the counter the census produced, including 0.
* A wrong claim gives a drift at that step; the gate refuses it.

**The declared six questions.** Weights 24 (one), 6, 1, 4, 17 and 23 (each
zero): ``how many codewords of weight 24 does the golay code have``, ``how
many codewords of weight 6 does the golay code have``, ``how many codewords
of weight 1 does the golay code have``, ``how many codewords of weight 4 does
the golay code have``, ``how many codewords of weight 17 does the golay code
have`` and ``how many codewords of weight 23 does the golay code have``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six new weight questions is said and computed | 6 of 6 admitted, last step computed, no carried | **met**: 6 of 6 admitted, last step (1) computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value: 1 at weight 24 and 0 at weights 6, 1, 4, 17 and 23 | **met**: 6 of 6 last step value equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off (0 moved) |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and probability questions return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all 3 answered questions return ``None`` from both calls |
| **C2** | two new weight facts in one program walk the census once (control) | one ``CALL :GOLAY``, both steps computed and admitted, the values 0 (weight 4) and 1 (weight 24) | **met**: one ``CALL :GOLAY``, both steps computed and admitted (values 0 and 1) |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,009 machine steps; all six sum to 786,054 |

**What the run showed.** All six declared weight questions are said and
admitted with no carried step and the last (only) step computed. The values
are 1 at weight 24 and 0 at weights 6, 1, 4, 17 and 23. Each program costs
131,009 machine steps; the largest is 131,009 and all six sum to 786,054.
Every last-step lie is refused at step 1; no answer moves with the gate on
and off; the three outside-slice questions return no chain; two new weight
facts in one program use one ``CALL :GOLAY``. The old weight-6 control of
§7.8 is now a said fact with computed value 0. ``tests/test_typed_weights.py``
holds 5 tests; all 5 pass in 126.07 s. ``tests/test_typed_substrate.py``
(after moving its outside control to the three facts above) holds 5 tests;
all 5 pass in 175.68 s. The focused regression files
(``test_typed_certificates.py``, ``test_typed_machine.py`` and
``test_tool_machine.py``) pass 44 tests with 1 skipped in 194.31 s.

**Review (18 December 2026).** Fresh-eyes review found no functional gap in
the six questions or the seven marks. It simplified the branch for weights
8, 12 and 16 to one table of counter and count, and recorded the two C2
values 0 and 1. The six questions and marks are unchanged; the 5 tests pass.

**Not claimed.** The other substrate facts (covering radius, corrects, outcome,
probability, always-right, confidence, unique-fraction, closure, descent) stay
unsaid; so do factorise above 10^8 and the plan search. The rules are worked
out here, not proved in Lean, and no Lean file is written for them. The stored
readings that record a step count are not re-taken: the owner holds the
re-takes.

*Last altered 18 December 2026 (Phase 365).*

### 7.10 The trial-division bound raised to 10^9 for prime and factorise (Phase 366)

**What is said now.** The constant ``PRIME_LIMIT`` (one definition,
``reasoning/carried_read.py``) rises from ``10^8`` to ``10^9``. An answered
``prime`` question at most ``10^9`` is computed by the machine's trial-division
loop, and an answered ``factorise`` plan with input at most ``10^9`` is said as
a chain and its offered factors are checked by trial division and product.
Above ``10^9`` the behaviour is unchanged: ``factorise`` returns no chain and
``prime`` stays carried. The rules of the two computations do not change; only
one bound changes.

**What was known before this was written.** An exploratory check with the
bound patched in memory measured the trial-division cost near the new bound:
189,593 machine steps for ``factorise 998244353`` and 189,755 for
``factorise 999999937``, both under the 200,000-step budget. That check tested
feasibility only; the marks below were declared before the code change and
the measured run.

**The declared nine questions.** Five factorise: ``factorise 998244353``
(998244353^1), ``factorise 999999937`` (999999937^1), ``factorise
1000000000`` (2^9,5^9), ``factorise 536870912`` (2^29), ``factorise
999999999`` (3^4,37^1,333667^1). Four prime: ``is 998244353 prime`` (prime),
``is 999999937 prime`` (prime), ``is 1000000000 prime`` (not prime), ``is
999999999 prime`` (not prime).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the nine declared questions is said and computed | 9 of 9 admitted, literal read from the question, last step computed, no carried | **met**: 9 of 9 admitted, literal read (step 1), last step (2) computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 9 of 9 admitted and last step value equals the plan value | **met**: 9 of 9 last step value equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 9 of 9 not admitted, first drift at the last step, nothing promoted | **met**: 9 of 9 not admitted, first drift at step 2, nothing promoted |
| **T4** | no answer moves | the nine questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 9 identical with the gate on and off (0 moved) |
| **C1** | factorise above the new bound stays unsaid (control) | ``factorise 1000000007`` (answered, above 10^9) returns ``None`` from ``plan_chain`` and ``plan_check`` | **met**: the answered question returns ``None`` from both calls |
| **C2** | a wrong factor witness above the old bound is still refused (control) | ``factorise 1000000000`` with the offered factors ``((10, 9),)`` halts at exit 2, not admitted | **met**: the composite-factor witness halted at exit 2, not admitted |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 189,755 machine steps; all nine sum to 762,537 |

**What the run showed.** All nine declared questions are said and admitted,
with the literal read from the question (step 1), the last step (step 2)
computed, no carried step, and the machine's value equal to the plan's. The
factorise answers are 998244353^1, 999999937^1, 2^9,5^9, 2^29 and
3^4,37^1,333667^1; the prime answers are prime for both near-bound primes and
not prime for both composites. Each program costs 21 to 189,755 machine steps;
the largest is 189,755 and all nine sum to 762,537. Every last-step lie is
refused at step 2; no answer moves with the gate on and off; factorise
1000000007 returns no chain; the composite-factor witness for factorise
1000000000 halts at exit 2. ``tests/test_typed_bounds.py`` holds 5 tests; all 5
pass in 78.46 s. ``tests/test_typed_factorisations.py`` (with its bound control
moved above 10^9 and its stale codewords control corrected to covering radius)
holds 5 tests; all 5 pass in 15.77 s. The stale codewords control had not been
updated when Phase 364 made codewords said; it was found and fixed here.

**Not claimed.** Above ``10^9`` nothing is newly computed; the other substrate
facts, factorise above ``10^9`` and the plan search stay unsaid. The rules are
worked out here, not proved in Lean, and no Lean file is written for them. The
stored readings that record a step count are not re-taken: the owner holds the
re-takes.

**Review (18 December 2026).** Fresh-eyes review found one stale test control:
``test_typed_certificates.py`` C2 still expected ``factorise 998244353`` to
return no chain, as it did in Phase 362, and its docstring and README row still
named the ``10^8`` bound. It is moved to ``factorise 1000000007`` (above
``10^9``) and the wording is corrected. No functional gap was found in the
bound or the nine questions, and no other test still used the ``10^8`` bound.
The focused tests pass; the commit is amended and pushed.

*Last altered 18 December 2026 (Phase 366 review).*

### 7.11 The ``corrects`` substrate fact, said as GLM-BAT (Phase 367)

**What is said now (pre-registered before code).** One more substrate fact of
the typed planner's ``substrate`` frame is read as a chain and run by the
batch machine in its reading mode (``reasoning/typed_ladder.py``): ``corrects``,
the number of bit errors the extended Golay code always corrects. The other
substrate facts stay unsaid.

**The rule, worked out from the definition.** The machine walks the Golay
census once and asks for two things beyond the codeword count: the least
nonzero codeword weight (``YNMIN``) and the count (``YND4``) of codewords at
distance 4 from the fixed weight-4 word 15 (coordinates 0..3). It checks
``YNALL = 4096``, ``YNMIN = 8`` and ``YND4 = 6``. Since the minimum distance
is 8, any pattern of at most 3 flips is at distance at most 3 from the sent
word and at least 5 from every other codeword, so complete decoding is right
on every such pattern. Since word 15 is not a codeword (minimum weight 8)
and has six codewords at distance 4 -- the zero word and the five octads
that contain its four coordinates -- that weight-4 error ties and is refused,
so not every weight-4 pattern is right. The largest weight all of
whose errors are corrected is therefore ``(YNMIN - 1) / 2``, written from the
census counters, not copied from the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``3``) as its claim
  and ``kind = substrate``, ``fact = corrects`` with no arguments. There is no
  input literal: the fact is the plan's declaration.
* The machine checks the census counters and computes ``XT = (YNMIN - 1) / 2``
  and writes ``XT``. A wrong claim gives a drift at that step; the gate refuses
  it.
* ``typed_ladder.KINDS`` already includes ``substrate``;
  ``_substrate_chain`` accepts ``corrects`` with no arguments. The census in
  ``reasoning/tool_machine.py`` gains an optional ``near4`` counter (``YND4``),
  written only when a fact asks for it, so other programs do not pay for it.

**The declared four questions.** ``how many bit errors can the golay code
always correct``, ``how many errors can the golay code correct``, ``how many
bit errors can the extended golay code always correct`` and ``how many bit
errors can the binary golay code correct``. Each answers ``3``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the four declared questions is said and computed | 4 of 4 admitted, one certificate step computed, no carried | **met**: 4 of 4 admitted, one certificate step (1) computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 4 of 4 admitted and last step value equals the plan value: 3 | **met**: 4 of 4 last step value equals the plan value (3) |
| **T3** | a lie at the last step of each said plan is refused at its step | 4 of 4 not admitted, first drift at the last step, nothing promoted | **met**: 4 of 4 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the four questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 4 identical with the gate on and off (0 moved) |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and probability questions return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all 3 answered questions return ``None`` from both calls |
| **C2** | two said facts in one program walk the census once (control) | one ``CALL :GOLAY``, both steps computed and admitted, the values 3 (corrects) and 8 (min-distance) | **met**: one ``CALL :GOLAY``, both steps computed and admitted, values 3 and 8, 143,305 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 143,298 machine steps; all four sum to 573,192 |

**What was known before this was written.** An exploratory read of the
planner and the substrate in Python confirmed the four question shapes, the
planner's value 3 and that word 15 has six codewords at distance 4. No
GLM-BAT program was run before this declaration.

**What the run showed.** The first run missed T1, T4 and C2: all four
programs halted at exit 2 because the Golay census starts with ``YNALL = 1``
for the all-zero codeword but never walks its weight lines, so the
distance-4 counter read 5 instead of 6; 2 of the 5 tests passed and 3 failed.
The counter now starts at 1 for the all-zero word. The declared marks were
not changed. On the second run all four declared questions are said and
admitted with no carried step and the last (only) step computed; the value
is 3 for all four (the value text is ``3 -- complete decoding corrects every
error pattern of at most 3 bit flips and fails on some of 4``). Each program
costs 143,298 machine steps; the largest is 143,298 and all four sum to
573,192. Every last-step lie is refused at step 1; no answer moves with the
gate on and off; the three outside-slice questions return no chain; two facts
in one program use one ``CALL :GOLAY`` and cost 143,305 steps.
``tests/test_typed_corrects.py`` holds 5 tests; all 5 pass in 101.57 s.

**Not claimed.** The other substrate facts (covering radius, outcome,
probability, always-right, confidence, unique-fraction, closure, descent),
factorise above ``10^9`` and the plan search stay unsaid. The rules are worked
out here, not proved in Lean, and no Lean file is written for them. The
stored readings that record a step count are not re-taken: the owner holds the
re-takes.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the four questions, the seven marks or the rule. It corrected one wording
slip in the rule (word 15 "has no immediate codeword" is now "is not a
codeword") and removed the first-run history from the `tool_machine` census
docstring, which this study records. The 5 tests pass; the commit is amended
and pushed.

*Last altered 19 December 2026 (Phase 367 review).*

### 7.12 The ``always-right`` substrate fact, said as GLM-BAT (Phase 368)

**What is said now (pre-registered before code).** One more substrate fact of
the typed planner's ``substrate`` frame is read as a chain and run by the
batch machine in its reading mode (``reasoning/typed_ladder.py``):
``always-right``, whether the Golay decoder is right with probability 1 at a
stated bit-flip rate. The other substrate facts stay unsaid.

**The rule, worked out from the definition.** The plan gives the rate as an
exact fraction ``p = n / d``. The chain's one ``certificate`` step carries
``kind = substrate``, ``fact = always-right`` and ``args = (n, d)`` in its
detail, and the planner's answer text (``True`` or ``False``) as its claim.
The machine checks ``d > 0`` and ``0 <= n <= d`` and computes the answer from
the rate and the Golay census:

* ``n = 0``: no bit ever flips, so the error is the zero word and decoding is
  right with probability 1; the machine writes ``True`` (no census needed).
* ``0 < n < d``: a weight-4 error has positive probability and ties six ways.
  The machine walks the census with the least nonzero weight (``YNMIN = 8``)
  and the count of codewords at distance 4 from the fixed weight-4 word 15
  (``YND4 = 6``), the same witness the ``corrects`` fact reads, and writes
  ``False`` because that error is refused.
* ``n = d`` (rate 1): every bit flips, so the error is the all-ones word. The
  machine walks the census and checks that exactly one codeword has weight 24
  (``YNW24 = 1``), which is that word; the received word is then another
  codeword and complete decoding returns it, which is wrong, so the machine
  writes ``False``.

**The chain shape.**

* The one ``certificate`` step has no input literal: the rate is the plan's
declaration, in ``args = (n, d)``.
* ``_substrate_chain`` accepts ``always-right`` with one rate argument, reads
  it as an exact ``Fraction``, requires it in ``[0, 1]`` and stores its
  numerator and denominator in the detail. The machine rule checks the bounds,
  computes the value, and writes the answer text from the computed value. A
  wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``. The census already
  has the optional ``minimum``, ``near4`` and ``weight`` counters from Phases
  364, 365 and 367, so no new census counter is needed.

**The declared five questions.** ``is the golay decoder always right at a
bit-flip rate of 1/10`` (False), ``is the golay decoder always right at a
bit-flip rate of 3/100`` (False), ``is the golay decoder always right at a
bit-flip rate of 1 percent`` (False, the percent form), ``is the golay decoder
always right at a bit-flip rate of 0`` (True) and ``is the golay decoder
always right at a bit-flip rate of 1`` (False).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the five declared questions is said and computed | 5 of 5 admitted, one certificate step computed, no carried | **met**: 5 of 5 admitted, one certificate step (1) computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 5 of 5 admitted and last step value equals the plan value: False, False, False, True, False | **met**: 5 of 5 last step value equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 5 of 5 not admitted, first drift at the last step, nothing promoted | **met**: 5 of 5 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the five questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 5 identical with the gate on and off (0 moved) |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and probability questions return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all 3 answered questions return ``None`` from both calls |
| **C2** | two said facts in one program walk the census once (control) | ``always-right`` at 1/10 and ``min-distance`` in one program: one ``CALL :GOLAY``, both steps computed and admitted, the values False and 8 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, values False and 8, 143,304 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 143,297 machine steps; all five sum to 560,907 |

**What was known before this was written.** An exploratory read of the
planner and the law register in Python confirmed the five question shapes,
the planner's values (False for 1/10, 3/100, 1 percent and 1; True for 0)
and the right probabilities at 0, 1/10, 3/100 and 1. No GLM-BAT program was
run before this declaration.

**What the run showed.** All five declared questions are said and admitted
with no carried step and the last (only) step computed; the machine's value
equals the plan's: False for 1/10, 3/100, 1 percent and 1, True for 0. The
programs for the three rates strictly between 0 and 1 cost 143,302 machine
steps each, the rate-1 program costs 131,015 and the rate-0 program costs 11;
the largest is 143,302 and all five sum to 560,932. Every last-step lie is
refused at step 1; no answer moves with the gate on and off; the three
outside-slice questions return no chain; two facts in one program use one
``CALL :GOLAY`` and cost 143,309 steps. ``tests/test_typed_always_right.py``
holds 5 tests; all 5 pass in 100.89 s.

**Not claimed.** The other substrate facts (covering radius, outcome,
probability, confidence, unique-fraction, closure, descent), factorise above
``10^9`` and the plan search stay unsaid. The rules are worked out here, not
proved in Lean, and no Lean file is written for them. The stored readings
that record a step count are not re-taken: the owner holds the re-takes.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule or the five questions. It removed five lines per program that
checked the rate bounds a second time (the rule already checks them before
the program is built), so the rate-0 program falls from 11 to 6 steps and the
other programs by 5 steps. The re-read counts are 143,297 for each rate
strictly between 0 and 1, 131,010 for rate 1, largest 143,297 and all five
sum to 560,907, C2 143,304, with all marks still met. The 5 tests pass; the
commit is amended and pushed.

*Last altered 19 December 2026 (Phase 368 review).*

### 7.13 The ``outcome`` substrate fact for 0..3 errors, said as GLM-BAT (Phase 369)

**What is said now (pre-registered before code).** One more slice of the
typed planner's ``substrate`` facts is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): ``outcome`` for
an error weight of 0, 1, 2 or 3, which is ``right`` because every such error
pattern is corrected. The outcomes for weights 4 to 24 stay unsaid, as do the
other substrate facts.

**The rule, worked out from the definition.** The machine walks the Golay
census and asks for the least nonzero codeword weight (``YNMIN = 8``). Since
the minimum distance is 8, any two codewords differ in at least 8 places; a
word at distance k from the sent codeword is at distance at least 8 - k from
every other codeword. For k at most 3 that lower bound is at least 5, so the
sent codeword is the unique nearest one and complete decoding is right on
every pattern of k flips. The machine computes ``XT = (YNMIN - 1) / 2``,
checks ``0 <= k <= XT`` and writes ``right``. It does not copy the planner's
claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``right``) as its
  claim and ``kind = substrate``, ``fact = outcome``, ``args = (k,)`` with the
error weight k, an integer 0..3.
* ``_substrate_chain`` accepts ``outcome`` with one integer argument in 0..3
  and returns ``None`` for any other weight; the other facts outside the slice
  still return ``None``.
* The machine checks ``YNALL = 4096`` and ``YNMIN = 8``, sets the error weight
  and checks it is at most ``(YNMIN - 1) / 2``, then writes ``right``. The
  rule already rejects a weight outside 0..3.
  A wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``minimum`` counter from Phase 364, so no new counter is
  needed.

**The declared five questions.** ``can the golay code correct 0 errors``,
``can the golay decoder correct 1 error``, ``what happens when a golay
codeword has 2 bit errors``, ``what happens when a golay codeword has 3
errors`` and ``what happens when a golay codeword has 3 bit flips``. Each
answers ``right``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the five declared questions is said and computed | 5 of 5 admitted, one certificate step computed, no carried | **met**: 5 of 5 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 5 of 5 admitted and last step value equals the plan value: right | **met**: 5 of 5 admitted, last step value right equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 5 of 5 not admitted, first drift at the last step, nothing promoted | **met**: 5 of 5 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the five questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all five identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability and an outcome of 4 errors return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all four return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``outcome`` at 3 errors and ``min-distance`` in one program: one ``CALL :GOLAY``, both steps computed and admitted, the values right and 8 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, values right and 8, 131,020 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,013 machine steps; all five sum to 655,065 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the five question shapes,
the planner's value ``right`` for 0..3 errors and ``refused`` for 4 errors.
No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All five
declared questions are admitted with one certificate step computed and no
carried step; the value is ``right`` for all five and equals the plan's own
value. Each program costs 131,014 machine steps, so the largest is 131,014
and all five sum to 655,070. A lie at the last step is refused at step 1 in
all five. With the gate on and off the five answers are identical. The four
outside-slice questions (covering radius, closure xor, probability and an
outcome of 4 errors) return no chain. Two facts in one program (``outcome``
at 3 errors and ``min-distance``) walk the census once with one
``CALL :GOLAY``, cost 131,021 machine steps and give the values ``right`` and
8. ``test_typed_outcome.py`` 5 passed in 109.56 s.

**Not claimed.** The outcomes for weights 4 to 24 stay unsaid, as do the
other substrate facts (covering radius, probability, confidence,
unique-fraction, closure, descent), factorise above 10^9 and the plan
search. No held check ran; no stored measurement was written or retaken; no
Lean verification is claimed.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule or the five questions. It removed one line per program that checked
the lower bound of the error weight a second time (the rule already rejects
weights outside 0..3), so each program falls from 131,014 to 131,013 steps.
The re-read counts are 131,013 for each of the five questions, largest
131,013 and sum 655,065, C2 131,020, with all marks still met. The 5 tests
pass; the commit is amended and pushed.

*Last altered 19 December 2026 (Phase 369 review).*

### 7.14 The ``probability`` substrate fact at rates 0 and 1, said as GLM-BAT (Phase 370)

**What is said now (pre-registered before code).** One more slice of the
typed planner's ``substrate`` facts is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): ``probability``
for the outcome ``right``, ``wrong`` or ``refused`` at a bit-flip rate of 0 or
1. Rates strictly between 0 and 1 (such as 1/10 or 1/2) stay unsaid, as do
the other substrate facts.

**The rule, worked out from the definition.**

* At rate 0 no bit flips. The error is the zero word, so complete decoding
  returns the sent codeword for every word: right with probability 1, wrong
  and refused with probability 0. No Golay census is needed.
* At rate 1 every bit flips. The error is the all-ones word of weight 24.
  The machine walks the Golay census with its weight-24 counter and checks
  ``YNALL = 4096`` and ``YNW24 = 1``. The all-ones word is the only 24-bit
  word of weight 24, so it is a codeword. The received word is the sent
  word XOR the all-ones word, which is a different codeword at distance 0 from
  the received word. Complete decoding returns that different codeword and
  does not refuse: right with probability 0, wrong with probability 1,
  refused with probability 0.

The machine writes the number from the outcome name and the rate. It does not
copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``1`` or ``0``) as
  its claim and ``kind = substrate``, ``fact = probability``, ``args =
  (which, numerator, denominator)`` with the outcome name and the exact rate.
* ``_substrate_chain`` accepts ``probability`` with one outcome name in
  ``right``, ``wrong`` and ``refused`` and one rate equal to 0 or 1; any other
  rate or fact returns ``None``.
* The machine rejects any rate except 0 or 1 and an outcome name it does not
  know. At rate 0 it writes 1 for ``right`` and 0 for ``wrong`` or
  ``refused``. At rate 1 it checks ``YNALL = 4096`` and ``YNW24 = 1`` and
  writes 1 for ``wrong`` and 0 for ``right`` or ``refused``. A wrong claim
  gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``weight=24`` counter, so no new counter is needed.

**The declared five questions.** ``what is the probability that the golay
decoder is right at a bit-flip rate of 0`` (``1``), ``what is the probability
that the golay decoder is wrong at a bit-flip rate of 0`` (``0``), ``what is
the probability that the golay decoder is right at a bit-flip rate of 1``
(``0``), ``what is the probability that the golay decoder is wrong at a
bit-flip rate of 1`` (``1``) and ``what is the probability that the golay
decoder refuses at a bit-flip rate of 1`` (``0``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the five declared questions is said and computed | 5 of 5 admitted, one certificate step computed, no carried | **met**: 5 of 5 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 5 of 5 admitted and last step value equals the plan value: 1, 0, 0, 1, 0 | **met**: 5 of 5 admitted, last step values 1, 0, 0, 1 and 0 equal the plan values |
| **T3** | a lie at the last step of each said plan is refused at its step | 5 of 5 not admitted, first drift at the last step, nothing promoted | **met**: 5 of 5 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the five questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all five identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10 and probability right at 1/2 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all four return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` wrong at 1 and ``probability`` right at 1 in one program: one ``CALL :GOLAY``, both steps computed and admitted, the values 1 and 0 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, values 1 and 0, 131,017 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,010 machine steps; all five sum to 393,042 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the question shapes, the
planner's values ``1``, ``0``, ``0``, ``1`` and ``0`` for the five questions,
and that probabilities at 1/10 and 1/2 stay out of the slice. No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All five
declared questions are admitted with one certificate step computed and no
carried step; the values are 1, 0, 0, 1 and 0 and equal the plan's values.
The two rate-0 programs cost 6 machine steps each; the three rate-1 programs
cost 131,010 each, so the largest is 131,010 and all five sum to 393,042. A
lie at the last step is refused at step 1 in all five. With the gate on and
off the five answers are identical. The four outside-slice questions
(covering radius, closure xor, probability right at 1/10 and probability
right at 1/2) return no chain. Two facts in one program (``probability``
wrong at 1 and ``probability`` right at 1) walk the census once with one
``CALL :GOLAY``, cost 131,017 machine steps and give the values 1 and 0.
``test_typed_probability.py`` 5 passed in 68.37 s.

**Not claimed.** Probabilities at rates strictly between 0 and 1 stay unsaid,
as do the other substrate facts (covering radius, outcome for 4..24,
confidence, unique-fraction, closure, descent), factorise above 10^9 and the
plan search. No held check ran; no stored measurement was written or
retaken; no Lean verification is claimed.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule or the five questions. It merged the two rate checks into one check
that accepts only rates 0 and 1, so the wording matches the slice and no
generated program line changes. The re-read counts stay at 6 for rate 0,
131,010 for rate 1, largest 131,010 and sum 393,042, C2 131,017, with all
marks still met. The 5 tests pass; the commit is amended and pushed.

*Last altered 19 December 2026 (Phase 370 review).*

### 7.15 The ``outcome`` substrate fact at weights 21..24, said as GLM-BAT (Phase 371)

**What is said now (pre-registered before code).** One more slice of the
typed planner's ``substrate`` facts is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): ``outcome`` for
an error weight of 21, 22, 23 or 24, which is ``wrong`` because the all-ones
error is a codeword and its complement has weight at most 3. The outcomes for
weights 4 to 20 stay unsaid, as do the other substrate facts.

**The rule, worked out from the definition.** The machine walks the Golay
census and asks for the least nonzero codeword weight and the weight-24
count. It checks ``YNALL = 4096``, ``YNMIN = 8`` and ``YNW24 = 1``. The
all-ones word is the only 24-bit word of weight 24, so it is a codeword.
An error of weight k from 21 to 24 is the all-ones word XOR an error of
weight ``q = 24 - k`` from 0 to 3. For any sent codeword c, the word
``c XOR all-ones`` is a different codeword. The received word
``c XOR error`` is at distance q from that codeword, and at distance at
least ``8 - q >= 5`` from every other codeword, by the minimum distance 8.
So complete decoding returns the different codeword and never refuses: every
such error is wrong. The machine checks ``YNALL = 4096``, ``YNMIN = 8`` and
``YNW24 = 1`` and writes ``wrong``. It does not copy the planner's claim.
The chain builder accepts only k in 21..24, so the complement weight
``24 - k`` is at most 3 and the checked minimum weight 8 gives the radius 3.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``wrong``) as its
  claim and ``kind = substrate``, ``fact = outcome``, ``args = (k,)`` with the
  error weight k, an integer 21..24.
* ``_substrate_chain`` accepts ``outcome`` with one integer argument in 0..3
  or 21..24 and returns ``None`` for any other weight; the other facts outside
  the slice still return ``None``.
* The machine checks ``YNALL = 4096``, ``YNMIN = 8`` and ``YNW24 = 1``,
  then writes ``wrong``. A wrong claim gives a drift at that step; the
  gate refuses it. The chain builder already rejects a weight outside
  21..24, so the complement weight is at most 3 by the same range guard.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``minimum`` and ``weight=24`` counters, so no new counter
  is needed.

**The declared five questions.** ``what happens when a golay codeword has 21
errors``, ``what happens when a golay codeword has 22 bit errors``, ``what
happens when a golay codeword has 23 bit flips``, ``what happens when a golay
code word has 24 errors`` and ``what happens when a golay word has 24
errors``. Each answers ``wrong``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the five declared questions is said and computed | 5 of 5 admitted, one certificate step computed, no carried | **met**: 5 of 5 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 5 of 5 admitted and last step value equals the plan value: wrong | **met**: 5 of 5 admitted, last step value wrong equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 5 of 5 not admitted, first drift at the last step, nothing promoted | **met**: 5 of 5 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the five questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all five identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10 and an outcome of 20 errors return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all four return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``outcome`` at 21 errors and ``min-distance`` in one program: one ``CALL :GOLAY``, both steps computed and admitted, the values wrong and 8 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, values wrong and 8, 135,114 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 135,107 machine steps; all five sum to 675,535 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the question shapes, the
planner's value ``wrong`` for weights 21..24, and ``refused`` for weights 4
and 20 (outside the slice). No GLM-BAT program was run before this
declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All five
declared questions are admitted with one certificate step computed and no
carried step; the value is ``wrong`` for all five and equals the plan's own
value. Each program costs 135,107 machine steps after the review, so the
largest is 135,107 and all five sum to 675,535. A lie at the last step is
refused at step 1 in all five. With the gate on and off the five answers are
identical. The four outside-slice questions (covering radius, closure xor,
probability right at 1/10 and an outcome of 20 errors) return no chain. Two
facts in one program (``outcome`` at 21 errors and ``min-distance``) walk the
census once with one ``CALL :GOLAY``, cost 135,114 machine steps and give the
values ``wrong`` and 8. ``test_typed_outcome_high.py`` 5 passed in 112.47 s.

**Not claimed.** The outcomes for weights 4 to 20 stay unsaid, as do the
other substrate facts (covering radius, probability for rates between 0 and
1, confidence, unique-fraction, closure, descent), factorise above 10^9 and
the plan search. No held check ran; no stored measurement was written or
retaken; no Lean verification is claimed.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
its five questions. It found two gaps of wording and purpose. The
`typed_ladder` docstring list of said substrate facts omitted `outcome` and
`probability`; it now names them. The generated program also set the
complement weight and the radius and compared them, but the chain builder
already limits k to 21..24 and the census already checks the minimum weight
8, so the comparison could never fail. Those three program lines are
removed. Each program falls from 135,110 to 135,107 steps, largest 135,107
and sum 675,535, C2 135,114, with all marks still met. The 5 tests pass; the
commit is amended and pushed.

*Last altered 19 December 2026 (Phase 371 review).*

### 7.16 The ``closure`` substrate fact for AND and OR, said as GLM-BAT (Phase 372)

**What is said now (pre-registered before code).** One more slice of the
substrate facts is read as a chain and run by the batch machine in its
reading mode (``reasoning/typed_ladder.py``): ``closure`` for the operations
``and`` and ``or``, which answer ``not always``. ``closure`` for ``xor``
stays unsaid (the old test controls must keep passing), as do the other
substrate facts outside the slice.

**The rule, worked out from the definition.** The machine uses one pair of
codewords: generator rows 0 and 1 of ``G = [I_12 | B]``, written from the
code's own parity block ``B``. A row is the identity bit of its index plus
the parity positions where its ``B`` row has a 1. The AND of the two rows
keeps only the parity positions where both ``B`` rows have a 1 (six bits).
The OR keeps the two identity bits plus the parity positions where either
``B`` row has a 1 (fourteen bits). The machine builds these counts one bit
at a time from the ``B`` rows and checks them. It walks the Golay census,
checks ``YNALL = 4096`` and ``YNMIN = 8``, and checks the AND weight is below
the minimum weight, so the AND is not a codeword. For the OR it asks the
census for the weight-14 count and checks it is zero, so the OR is not a
codeword. One pair of codewords whose AND and OR are not codewords proves
that the answer is not always. The machine does not copy the planner's
claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``not always``) as
  its claim and ``kind = substrate``, ``fact = closure``, ``args = (op,)``
  with the operation ``and`` or ``or``.
* ``_substrate_chain`` accepts ``closure`` with one string argument in
  ``and`` or ``or`` and returns ``None`` for ``xor`` and for any other
  argument; the other facts outside the slice still return ``None``.
* The machine counts the AND and OR bits of generator rows 0 and 1 from the
  parity block, checks the counts against the census (minimum weight 8 for
  AND; weight-14 count zero for OR) and writes ``not always``. A wrong claim
  gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``minimum`` and ``weight=14`` counters, so no new counter
  is needed.

**The declared four questions.** ``is the and of two golay codewords a
codeword``, ``is the and of 2 golay codewords a codeword``, ``is the or of
two golay codewords a codeword`` and ``is the or of 2 golay codewords a
codeword``. Each answers ``not always``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the four declared questions is said and computed | 4 of 4 admitted, one certificate step computed, no carried | **met**: 4 of 4 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 4 of 4 admitted and last step value equals the plan value: not always | **met**: 4 of 4 admitted, last step value not always equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 4 of 4 not admitted, first drift at the last step, nothing promoted | **met**: 4 of 4 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the four questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all four identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10 and an outcome of 20 errors return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all four return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``closure`` with ``and`` and ``closure`` with ``or`` in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values not always | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values not always, 135,135 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,024 machine steps; all four sum to 524,084 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the four question shapes,
the planner's value ``not always`` for AND and OR, and rows 0 and 1 of the
parity block give AND weight 6 and OR weight 14. No GLM-BAT program was run
before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All four
declared questions are admitted with one certificate step computed and no
carried step; the value is ``not always`` for all four and equals the plan's
own value. The two AND programs cost 131,018 machine steps each and the two
OR programs cost 131,024 each, so the largest is 131,024 and all four sum to
524,084. A lie at the last step is refused at step 1 in all four. With the
gate on and off the four answers are identical. The four outside-slice
questions (covering radius, closure xor, probability right at 1/10 and an
outcome of 20 errors) return no chain. Two facts in one program (``closure``
with ``and`` and ``closure`` with ``or``) walk the census once with one
``CALL :GOLAY``, cost 135,135 machine steps and give the values ``not
always`` and ``not always``. ``test_typed_closure.py`` 5 passed in 93.61 s.

**Not claimed.** ``closure`` for ``xor`` stays unsaid, as do the other
substrate facts (covering radius, outcome for 4..20, probability for rates
between 0 and 1, confidence, unique-fraction, descent), factorise above
10^9 and the plan search. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the four questions or the generated program. It found one stale
summary: the `carried_read` module docstring named the computed facts only
through Phase 368, so it now names `outcome`, `probability` and `closure`
through Phase 372. No generated program line changes. The counts stay
131,018 for AND, 131,024 for OR, largest 131,024, sum 524,084 and C2
135,135, with all marks still met. The 5 tests pass; the commit is amended
and pushed.

*Last altered 19 December 2026 (Phase 372 review).*

### 7.17 The ``outcome`` substrate fact for the odd weights 5..19, said as GLM-BAT (Phase 373)

**What is said now (pre-registered before code).** One more slice of the
``outcome`` substrate fact is read as a chain and run by the batch machine
in its reading mode (``reasoning/typed_ladder.py``): ``outcome`` for every
odd error weight from 5 to 19, which is ``wrong``. Even weights outside the
said slices stay unsaid, as do the other substrate facts outside the slice.

**The rule, worked out from the definition.** The machine walks the Golay
census and asks for the least nonzero weight, the weight counts at 8, 12,
16 and 24, and the codeword count. It checks ``YNMIN = 8``, ``YN8 = 759``,
``YN12 = 2576``, ``YN16 = 759`` and ``YNW24 = 1``, and checks that
``1 + 759 + 2576 + 759 + 1 = 4096 = YNALL``. So every codeword is the zero
word or has even weight 8, 12, 16 or 24. It then counts the odd words in a
radius-3 ball: ``C(24,1) + C(24,3) = 24 + 2024 = 2048``, and checks
``4096 * 2048 = 2^23``, the number of odd 24-bit words. The radius-3 balls
are disjoint because the minimum distance is 8. So the 4096 balls hold
``2^23`` distinct odd words, which is every odd word: every odd word has a
unique nearest codeword at distance 1 or 3, so complete decoding corrects
it and never refuses. For an odd error of weight k from 5 to 19, the sent
codeword is at distance k, at least 5, so the decoded codeword is a
different codeword: every such error is wrong. The machine writes
``wrong``; it does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``wrong``) as its
  claim and ``kind = substrate``, ``fact = outcome``, ``args = (k,)`` with the
  odd error weight k, an integer 5..19.
* ``_substrate_chain`` accepts ``outcome`` with one integer argument in 0..3,
  21..24, or an odd integer in 5..19, and returns ``None`` for any other
  weight; the other facts outside the slice still return ``None``.
* The machine checks the census counts and their sum, counts the odd words
  in a radius-3 ball, checks the product is ``2^23`` and writes ``wrong``.
  A wrong claim gives a drift at that step; the gate refuses it. The chain
  builder already rejects any weight outside the slice.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``minimum``, ``twelve``, ``sixteen`` and ``weight=24``
  counters, so no new counter is needed.

**The declared eight questions.** ``what happens when a golay codeword has
5 errors``, ``what happens when a golay codeword has 7 bit errors``, ``what
happens when a golay codeword has 9 bit flips``, ``what happens when a golay
code word has 11 errors``, ``what happens when a golay word has 13 errors``,
``what happens when a golay codeword has 15 bit errors``, ``what happens
when a golay codeword has 17 bit flips`` and ``what happens when a golay
word has 19 errors``. Each answers ``wrong``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the eight declared questions is said and computed | 8 of 8 admitted, one certificate step computed, no carried | **met**: 8 of 8 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 8 of 8 admitted and last step value equals the plan value: wrong | **met**: 8 of 8 admitted, last step value wrong equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 8 of 8 not admitted, first drift at the last step, nothing promoted | **met**: 8 of 8 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the eight questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all eight identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10 and an outcome of 20 errors return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all four return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``outcome`` at 5 errors and ``outcome`` at 19 errors in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values wrong | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values wrong, 143,627 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 143,459 machine steps; all eight sum to 1,147,672 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the question shapes, the
planner's value ``wrong`` for every odd weight from 5 to 19, and that the
even weights outside the said slices stay out. No GLM-BAT program was run
before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All eight
declared questions are admitted with one certificate step computed and no
carried step; the value is ``wrong`` for all eight and equals the plan's own
value. Each program costs 143,459 machine steps, so the largest is 143,459
and all eight sum to 1,147,672. A lie at the last step is refused at step 1
in all eight. With the gate on and off the eight answers are identical. The
four outside-slice questions (covering radius, closure xor, probability
right at 1/10 and an outcome of 20 errors) return no chain. Two facts in one
program (``outcome`` at 5 errors and ``outcome`` at 19 errors) walk the
census once with one ``CALL :GOLAY``, cost 143,627 machine steps and give
the values ``wrong`` and ``wrong``. ``test_typed_outcome_odd.py`` 5 passed
in 183.09 s.

**Review of Phase 373.** Fresh-eyes review found no functional gap in the
rule, the eight questions or the generated program: the census checks the
weight counts and their sum, the rule counts the two odd binomial terms,
checks the product is ``2^23`` and the minimum weight 8 gives disjoint
balls. The ``carried_read`` module docstring named the computed facts only
through Phase 372; it now names ``outcome`` for the odd weights 5..19
through Phase 373. No generated program line changes. The counts stay each
program 143,459 steps, largest 143,459, all eight sum 1,147,672 and C2
143,627, with all marks still met. The 5 tests pass; the commit is amended
and pushed.

**Not claimed.** The outcomes for the even weights 4..20 stay unsaid, as do
the other substrate facts (covering radius, probability for rates between 0
and 1, confidence, unique-fraction, closure xor, descent), factorise above
10^9 and the plan search. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 373 review).*

### 7.18 The ``confidence`` substrate fact at rate 1/2 for distances 0..3, said as GLM-BAT (Phase 374)

**What is said now (pre-registered before code).** One slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): a Golay
decoding at distance 0, 1, 2 or 3 is right with probability 1/4096 at
bit-flip rate 1/2. The other rates and distances stay unsaid, as do the
other substrate facts outside their said slices.

**The rule, worked out from the definition.** A 24-bit word decoded at
distance d is the sent codeword with probability ``p^d q^(24-d)`` over the
sum of ``p^w q^(24-w)`` over the words of its coset (``reasoning/law_absorption.py``,
:func:`confidence`). At rate ``p = 1/2`` every error word of 24 bits has the
same probability ``(1/2)^24``, and for a fixed received word each of the
4096 codewords gives one distinct error word. So all 4096 codewords are
equally likely, the decoded codeword is one of them, and the probability
that it is the sent codeword is ``1/4096`` for every distance 0..3. The
machine walks the Golay census, checks ``YNALL = 4096`` and ``YNMIN = 8``,
computes the unique-decoding radius ``(YNMIN-1)/2 = 3``, checks that the
distance is at most the radius (the chain builder already refuses any
distance outside 0..3), and writes ``1/YNALL = 1/4096``. It does not copy
the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``1/4096``) as
  its claim and ``kind = substrate``, ``fact = confidence``, ``args = (d, 1,
  2)`` with the distance d an integer 0..3 and the rate 1/2 as numerator 1
  and denominator 2.
* ``_substrate_chain`` accepts ``confidence`` with two arguments when the
  distance is an integer 0..3 and the rate is exactly 1/2, and returns
  ``None`` for any other distance or rate; the other facts outside the
  slice still return ``None``.
* The machine checks the census count and the minimum weight, checks the
  distance against the radius, and writes ``1/%YNALL%``. A wrong claim
  gives a drift at that step; the gate refuses it. The chain builder
  already rejects any distance or rate outside the slice.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``minimum`` counter, so no new counter is needed.

**The declared six questions.** ``how likely is a golay decoding at
distance 0 to be right at a bit-flip rate of 1/2``, ``how likely is a golay
decoding at distance 1 to be right at a bit-flip rate of 1/2``, ``how sure
is a golay decoding at distance 2 at a bit-flip rate of 1/2``, ``how sure
is a golay decoding at distance 3 to be right at a bit-flip rate of 1/2``,
``how confident is a golay decoding at distance 0 at a bit-flip rate of
1/2`` and ``how confident is a golay decoding at distance 1 to be right at
a bit-flip rate of 1/2``. Each answers ``1/4096``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value: 1/4096 | **met**: 6 of 6 admitted, last step value 1/4096 equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10, an outcome of 20 errors and confidence at distance 1 and rate 1/10 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``confidence`` at distance 0 and ``confidence`` at distance 3 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values 1/4096 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values 1/4096, 131,023 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,013 machine steps; all six sum to 786,078 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the question shapes, the
planner's value ``1/4096`` for distances 0..3 at rate 1/2, and that other
rates (1/10, 1/4) and distance 4 stay outside the slice. No GLM-BAT program
was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; the value is ``1/4096`` for all six and equals the plan's own
value. Each program costs 131,013 machine steps, so the largest is 131,013
and all six sum to 786,078. A lie at the last step is refused at step 1 in
all six. With the gate on and off the six answers are identical. The five
outside-slice questions (covering radius, closure xor, probability right at
1/10, an outcome of 20 errors and confidence at distance 1 and rate 1/10)
return no chain. Two facts in one program (``confidence`` at distance 0 and
``confidence`` at distance 3) walk the census once with one ``CALL :GOLAY``,
cost 131,023 machine steps and give the values ``1/4096`` and ``1/4096``.
``test_typed_confidence.py`` 5 passed in 130.81 s.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the six questions or the generated program: the machine checks the
census count 4096 and the minimum weight 8, checks the distance against the
radius and writes ``1/%YNALL%``; at rate 1/2 all 4096 codewords are equally
likely, so the value is independent of the distance. The generated program
had one redundant lower-bound line (``IF %XK% LSS 0``), already refused by
the chain builder; it is removed, so each program falls from 131,014 to
131,013 steps, largest 131,013, all six sum to 786,078 and C2 is 131,023,
with all marks still met. The 5 tests pass; the commit is amended and pushed.

**Not claimed.** Confidence at other rates and distances stays unsaid (at
distance 4 the fact itself refuses with a tie), as do the other substrate
facts (covering radius, outcome for the even weights 4..20, probability for
rates between 0 and 1, unique-fraction, closure xor, descent), factorise
above 10^9 and the plan search. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 374).*

### 7.19 The ``unique-fraction`` substrate fact, said as GLM-BAT (Phase 375)

**What is said now (pre-registered before code).** The ``unique-fraction``
substrate fact is read as a chain and run by the batch machine in its
reading mode (``reasoning/typed_ladder.py``): the fraction of 24-bit words
that decode uniquely under the Golay code is 2325/4096. The other substrate
facts outside their said slices stay unsaid.

**The rule, worked out from the definition.** The Golay code has minimum
weight 8, so two distinct words of weight at most 3 cannot differ by a
nonzero codeword: their difference has weight at most 6. So each of the
``1 + 24 + 276 + 2024 = 2325`` words of weight at most 3 lies in its own
coset and is the unique minimum-weight word in it. The code has 4096
cosets (``2^24 / 4096 = 4096``), so 4096 - 2325 = 1771 cosets remain. A
weight-4 word differs from a word of weight at most 3 in at most 7 bits, so
none lies in one of the 2325 cosets; the ``C(24,4) = 10626`` weight-4 words
fill the 1771 cosets six apiece. Thus 2325 of the 4096 cosets decode
uniquely, and the share of 24-bit words that decode uniquely is
``2325 * 4096 / 2^24 = 2325/4096``. The machine walks the Golay census,
checks ``YNALL = 4096`` and ``YNMIN = 8``, sums ``C(24,i)`` for ``i = 0..3``
by integer loops, computes ``C(24,4)`` and checks that it equals six times
the remaining cosets (the check also forces the remaining count to be at
least 1), and writes ``sum/YNALL = 2325/4096``. It does not copy the
planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``2325/4096``) as
  its claim and ``kind = substrate``, ``fact = unique-fraction``, ``args =
  ()``.
* ``_substrate_chain`` accepts ``unique-fraction`` with no arguments, and
  returns ``None`` for any other fact outside its said slice.
* The machine checks the census count and minimum weight, computes the
  binomial counts and checks the remaining cosets, and writes
  ``%XU%/%YNALL%``. A wrong claim gives a drift at that step; the gate
  refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census already
  has the optional ``minimum`` counter, so no new counter is needed.

**The declared six questions.** ``what fraction of 24-bit words decode
uniquely under the golay code``, ``what fraction of 24-bit words are
uniquely decodable under the golay code``, ``what fraction of 24-bit words
decode uniquely under the extended golay code``, ``what fraction of 24-bit
words decode uniquely under the binary golay code``, ``what fraction of
24-bit words decode uniquely under the 24-bit golay code`` and ``what
fraction of 24-bit words are uniquely decodable under the 24-bit golay
code``. Each answers ``2325/4096``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value: 2325/4096 | **met**: 6 of 6 admitted, last step value 2325/4096 equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10, an outcome of 20 errors and confidence at distance 1 and rate 1/10 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | two ``unique-fraction`` facts in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values 2325/4096 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values 2325/4096, 131,205 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 131,104 machine steps; all six sum to 786,624 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's value ``2325/4096`` for the fact ``unique-fraction`` with no
arguments, the coset table holding 2325 unique leaders and 1771 six-way
ties, and the binomial arithmetic ``1 + 24 + 276 + 2024 = 2325`` with
``10626 = 6 * 1771``. No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; the value is ``2325/4096`` for all six and equals the plan's
own value. Each program costs 131,104 machine steps, so the largest is
131,104 and all six sum to 786,624. A lie at the last step is refused at
step 1 in all six. With the gate on and off the six answers are identical.
The five outside-slice questions (covering radius, closure xor, probability
right at 1/10, an outcome of 20 errors and confidence at distance 1 and
rate 1/10) return no chain. Two facts in one program walk the census once
with one ``CALL :GOLAY``, cost 131,205 machine steps and give the values
``2325/4096`` and ``2325/4096``. ``test_typed_unique_fraction.py`` 5 passed
in 128.90 s.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the six questions or the generated program: the machine checks the
census count 4096 and the minimum weight 8, sums the words of weight at most
3 by integer loops, checks the weight-4 count 10626 against six times the
remaining cosets and writes ``%XU%/%YNALL%``. The generated program had one
redundant positive-remainder line (``IF %XR% LSS 1``): when the remainder is
zero or negative, the weight-4 equality already fails. It is removed, so
each program falls from 131,105 to 131,104 steps, largest 131,104, all six
sum to 786,624 and C2 is 131,205, with all marks still met. The 5 tests
pass; the commit is amended and pushed.

**Not claimed.** The other substrate facts (covering radius, outcome for the
even weights 4..20, probability for rates between 0 and 1, confidence for
other rates and distances, closure xor, descent), factorise above 10^9 and
the plan search stay unsaid. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 375).*

### 7.20 The ``descent`` substrate fact, said as GLM-BAT (Phase 376)

**What is said now (pre-registered before code).** The ``descent`` substrate
fact is read as a chain and run by the batch machine in its reading mode
(``reasoning/typed_ladder.py``): greedy descent does not always reach the
nearest Golay codeword in ``d`` steps, so the answer is ``False``. The other
substrate facts outside their said slices stay unsaid.

**The rule, worked out from the definition.** The parity-check matrix is
``H = [B | I_12]``, so the syndrome of the weight-2 error on coordinates 0
and 1 is the XOR of columns 0 and 1 of ``H`` (the first two columns of
``B``). Call it ``s``; its Hamming weight is 6. The error word itself shows
the coset leader has weight at most 2; a weight-1 error would put ``s`` among
the 24 columns, which would give a one-flip descent from ``s`` to zero. A
descent step flips one coordinate and requires the syndrome weight to fall
strictly. For a descent of length 2 from ``s``, the first flip gives a
column ``t`` of weight below 6, because the last flip must clear ``t`` to
zero; every column of ``H`` has weight 1, 7 or 11 (rows of ``B`` have weight
7 or 11, identity columns have weight 1), so ``t`` must be a unit column of
weight 1. Thus there is no descent of length 1 or 2 exactly when, for each
of the 12 parity columns ``a``, the weight of ``s XOR column a`` is neither 0
nor 1 (a unit column changes the weight 6 to 5 or 7). The machine builds the
12 syndrome bits from the parity block ``B``, checks that ``s`` has weight
6, and for each parity column computes the new weight as
``6 + wt(column) - 2 * overlap`` and checks it is not 0 or 1, then writes
``False``. The witness has coset leader weight 2 and no
descent path of 2 steps, so greedy descent cannot always reach the nearest
codeword in ``d`` steps. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``False``) as its
  claim and ``kind = substrate``, ``fact = descent``, ``args = ()``.
* ``_substrate_chain`` accepts ``descent`` with no arguments, and returns
  ``None`` for any other fact outside its said slice.
* The machine builds the syndrome bits from ``B``, checks the syndrome weight
  and the 12 parity-column flips, and writes ``False``. A wrong claim gives a drift at that
  step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the rule reads only
  the code's parity block and plain arithmetic, so no Golay census is needed.

**The declared two questions.** ``does greedy descent always reach the
nearest golay codeword in d steps`` and ``does greedy syndrome descent
always reach the nearest golay codeword in d steps``. Each answers ``False``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the two declared questions is said and computed | 2 of 2 admitted, one certificate step computed, no carried | **met**: 2 of 2 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 2 of 2 admitted and last step value equals the plan value: False | **met**: 2 of 2 admitted, last step value False equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 2 of 2 not admitted, first drift at the last step, nothing promoted | **met**: 2 of 2 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the two questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: both identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10, an outcome of 20 errors and confidence at distance 1 and rate 1/10 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program are both computed | two ``descent`` facts in one program: both steps computed and admitted, both values False | **met**: both steps computed and admitted, both values False, 126 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 64 machine steps; both sum to 128 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the two question shapes,
the planner's value ``False`` for the fact ``descent`` with no arguments,
the parity block ``B`` and its column weights (1, 7 and 11), and the
trapped census (792 of 4096 cosets, 66 of leader weight 2 needing 6 steps
and 726 of leader weight 3 needing 5). The witness syndrome of coordinates
0 and 1 has weight 6 and no two-step descent. No GLM-BAT program was run
before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. Both declared
questions are admitted with one certificate step computed and no carried
step; the value is ``False`` for both and equals the plan's own value. Each
program costs 64 machine steps, so the largest is 64 and both sum to 128.
A lie at the last step is refused at step 1 in both. With the gate on and
off the two answers are identical. The five outside-slice questions
(covering radius, closure xor, probability right at 1/10, an outcome of 20
errors and confidence at distance 1 and rate 1/10) return no chain. Two
facts in one program compute and admit both steps with values ``False`` and
``False``, at 126 machine steps. ``test_typed_descent.py`` 5 passed in
9.10 s.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the two questions or the generated program: the machine checks the
syndrome weight 6, builds the 12 syndrome bits from ``B`` and proves no
descent of length 1 or 2 clears the syndrome. The generated program repeated
twelve bit toggles for each of the 24 flips. The rule now uses the exact
flip-weight formula ``weight(s) + weight(column) - 2 * overlap`` over the 12
parity columns and skips the 12 unit columns, which change the weight 6 to 5
or 7 and cannot give 0 or 1. Each program falls from 387 to 64 steps, largest
64, both sum to 128 and C2 is 126, with all marks still met. The 5 tests
pass; the commit is amended and pushed.

**Not claimed.** The other substrate facts (covering radius, outcome for the
even weights 4..20, probability for rates between 0 and 1, confidence for
other rates and distances, closure xor), factorise above 10^9 and the plan
search stay unsaid. No held check ran; no stored measurement was written or
retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 376).*

### 7.21 The ``outcome`` substrate fact for the even weights 6..18, said as GLM-BAT (Phase 377)

**What is said now (pre-registered before code).** The ``outcome`` substrate
fact is read as a chain and run by the batch machine in its reading mode
(``reasoning/typed_ladder.py``) for the even error weights 6..18: the answer
is ``mixed`` for each of these weights. The old controls 4 and 20 stay
unsaid, as do the other substrate facts outside their said slices.

**The rule, worked out from the definition.** Fix the weight-2 error word
``e2`` on coordinates 0 and 1 and the weight-4 error word ``e4`` on
coordinates 0, 1, 2 and 3. The Golay census walks all 4096 codewords ``c``;
for each codeword it computes the weights of ``e2 XOR c`` and ``e4 XOR c``
from the codeword's message and parity bits, and counts how many codewords
give each target even weight ``k`` in 6..18. (Every word of the coset
``e2 XOR code`` is ``e2 XOR c`` for one codeword ``c``, and the same for
``e4``.) A word ``e2 XOR c`` of weight ``k`` is at distance 2 from ``c``; by
the minimum weight 8 the radius-3 balls are disjoint, so ``c`` is the unique
nearest codeword, and because ``k > 3`` the decoder returns ``c`` rather than
the sent codeword: this pattern is miscorrected, not refused. A word
``e4 XOR c`` of weight ``k`` is at distance 4 from ``c``; the weight-4 word
``e4`` has exactly six codewords at distance 4 (checked as ``YND4 = 6``), and
translation by ``c`` gives six nearest codewords at distance 4 from
``e4 XOR c``, so complete decoding refuses the six-way tie. Therefore, when
both the ``e2`` count and the ``e4`` count at weight ``k`` are positive, some
patterns of ``k`` flips are refused and some are miscorrected: the answer is
``mixed``. The machine checks the census count 4096, the minimum weight 8,
the six-way tie count 6, both target counts at least 1, and writes
``mixed``. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (``mixed``) as its
  claim and ``kind = substrate``, ``fact = outcome``, ``args = (k,)`` with
  ``k`` an even integer in 6..18.
* ``_substrate_chain`` accepts ``outcome`` at those seven even weights, and
  returns ``None`` for the old controls 4 and 20 and for any other fact
  outside its said slice.
* The machine walks the Golay census once, computes the two coset counts for
  the target weight, checks them and writes ``mixed``. A wrong claim gives a
  drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census gains two
  optional counters (miscorrected and refused) for the target weight, written
  only when a rule reads them so existing programs are unchanged.

**The declared ten questions.** ``what happens when a golay codeword has 6
errors``, ``what happens when a golay codeword has 8 bit errors``, ``what
happens when a golay codeword has 10 errors``, ``what happens when a golay
code word has 12 errors``, ``what happens when a golay word has 14 bit
flips``, ``what happens when a golay codeword has 16 bit errors``, ``what
happens when a golay word has 18 errors``, ``can the golay decoder correct 6
errors``, ``can the golay code correct 12 errors`` and ``can the golay
decoder correct 18 errors``. Each answers ``mixed``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the ten declared questions is said and computed | 10 of 10 admitted, one certificate step computed, no carried | **met**: 10 of 10 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 10 of 10 admitted and last step value equals the plan value: mixed | **met**: 10 of 10 admitted, last step value mixed equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 10 of 10 not admitted, first drift at the last step, nothing promoted | **met**: 10 of 10 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the ten questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all ten identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/10 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | two ``outcome`` facts at weights 6 and 18 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values mixed | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values mixed, 167,883 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 159,681 machine steps; all ten sum to 1,596,810 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the ten question shapes,
the planner's value ``mixed`` for the even weights 6..18, the old controls 4
and 20 answering ``refused``, and the coset weight enumerators: the weight-2
coset has 77, 352, 946, 1344, 946, 352 and 77 words at weights 6, 8, 10, 12,
14, 16 and 18, and the weight-4 coset has 64, 360, 960, 1316, 960, 360 and
64; the weight-4 word has six nearest codewords. No GLM-BAT program was run
before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All ten
declared questions are admitted with one certificate step computed and no
carried step; the value is ``mixed`` for all ten and equals the plan's own
value. Each program costs 159,681 machine steps, so the largest is 159,681
and all ten sum to 1,596,810. A lie at the last step is refused at step 1 in
all ten. With the gate on and off the ten answers are identical. The six
outside-slice questions (covering radius, closure xor, probability right at
1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at
distance 1 and rate 1/10) return no chain. Two facts at weights 6 and 18 in
one program walk the census once with one ``CALL :GOLAY``, cost 167,883
machine steps and give the values ``mixed`` and ``mixed``.
``test_typed_outcome_even.py`` 5 passed in 271.88 s.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the ten questions or the generated program. The machine checks
the census count 4096, the minimum weight 8, the six-way tie count 6, and
that both the weight-2 coset count and the weight-4 coset count at the
target weight are positive before it writes ``mixed``. The coset distances
share the existing ``YD`` computation, the zero codeword cannot fall in
either coset at weights 6..18, and no line is dead or repeated. The ten
questions and the six controls are as declared; the stored run counts are
unchanged and the 5 tests pass; the commit is amended and pushed.

**Not claimed.** The other substrate facts (covering radius, outcome for the
even weights 4 and 20, probability for rates between 0 and 1, confidence for
other rates and distances, closure xor), factorise above 10^9 and the plan
search stay unsaid. No held check ran; no stored measurement was written or
retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 377).*

### 7.22 The ``confidence`` substrate fact at rate 1/4 for distances 0..3, said as GLM-BAT (Phase 378)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): a Golay
decoding at distance 0, 1, 2 or 3 is right with the exact probability below
at bit-flip rate 1/4. The old control at rate 1/10 and the other rates and
distances stay unsaid, as do the other substrate facts outside their said
slices.

**The rule, worked out from the definition.** A 24-bit word decoded at
distance d is the sent codeword with probability ``p^d q^(24-d)`` over the
sum of ``p^w q^(24-w)`` over the words of its coset
(``reasoning/law_absorption.py``, :func:`confidence`). At rate ``p = 1/4``
and ``q = 3/4`` the common factor ``4^24`` cancels, so the probability is
``3^(24-d) / sum_w a_w 3^(24-w)``, where ``a_w`` is the number of words of
weight w in the coset of the error word ``e_d`` with bits 0..d-1 set.

The machine walks the Golay census over all 4096 codewords ``c`` and
computes the coset word weight ``w = weight(e_d XOR c) = YW + d - 2 *
overlap``, where ``overlap`` is the number of set bits of ``c`` among
coordinates 0..d-1. It counts the coset words at each weight that can occur
for distance d: ``W + d - 2j`` for a Golay codeword weight ``W`` in
``{0, 8, 12, 16, 24}`` and ``0 <= j <= d`` (with ``j = 0`` when ``W = 0`` and
``j = d`` when ``W = 24``), giving ``{0, 8, 12, 16, 24}`` for d=0,
``{1, 7, 9, 11, 13, 15, 17, 23}`` for d=1, ``{2, 6, 8, 10, 12, 14, 16, 18,
22}`` for d=2 and ``{3, 5, 7, 9, 11, 13, 15, 17, 19, 21}`` for d=3. The
census walk leaves out the all-zero codeword, so the counter at weight d
starts at 1 for the word ``e_d`` itself. The machine checks the census count
4096, the minimum weight 8, the distance against the radius
``(YNMIN-1)/2 = 3``, and that the sum of the coset counters is 4096 (so no
coset word has an unaccounted weight). It computes the denominator
``sum_w a_w 3^(24-w)`` with a running power of 3, sets the numerator to
``3^(24-d)``, divides both by their greatest common divisor, and writes the
exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions below) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (d, 1, 4)`` with the distance d an
  integer 0..3 and the rate 1/4 as numerator 1 and denominator 4.
* ``_substrate_chain`` accepts ``confidence`` with two arguments when the
  distance is an integer 0..3 and the rate is exactly 1/2 or 1/4, and
  returns ``None`` for any other distance or rate; the old control at rate
  1/10 and the other facts outside the slice still return ``None``.
* The machine walks the census once, counts the coset weights, checks them
  and writes the reduced fraction. A wrong claim gives a drift at that
  step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census gains
  optional coset counters for each requested distance, written only when a
  rule reads them so existing programs are unchanged.

**The declared six questions.** ``how likely is a golay decoding at
distance 0 to be right at a bit-flip rate of 1/4`` (answer
``282429536481/316475969536``), ``how likely is a golay decoding at distance
1 to be right at a bit-flip rate of 1/4``
(``31381059609/45456117760``), ``how sure is a golay decoding at distance 2
at a bit-flip rate of 1/4`` (``3486784401/9073561600``), ``how sure is a
golay decoding at distance 3 to be right at a bit-flip rate of 1/4``
(``387420489/2515456000``), ``how confident is a golay decoding at distance
0 at a bit-flip rate of 1/4`` (``282429536481/316475969536``) and ``how
confident is a golay decoding at distance 1 to be right at a bit-flip rate
of 1/4`` (``31381059609/45456117760``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/10 (the old control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``confidence`` at distance 0 and ``confidence`` at distance 1 at rate 1/4 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 188,701 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 180,289 machine steps; all six sum to 995,909 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's four values at rate 1/4 (``282429536481/316475969536``,
``31381059609/45456117760``, ``3486784401/9073561600`` and
``387420489/2515456000``), the coset weight enumerators at weights 0..24
(the weight sets listed above and their counts), and that the old control
at rate 1/10 and the other rates stay outside the slice. No GLM-BAT program
was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two questions at distance 0 cost 151,684 machine steps each,
the two at distance 1 cost 168,020 each, the one at distance 2 costs
176,212 and the one at distance 3 costs 180,289, so the largest is 180,289
and all six sum to 995,909. A lie at the last step is refused at step 1 in
all six. With the gate on and off the six answers are identical. The six
outside-slice questions (covering radius, closure xor, probability right at
1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at
distance 1 and rate 1/10) return no chain. Two facts in one program
(distances 0 and 1 at rate 1/4) walk the census once with one
``CALL :GOLAY``, cost 188,701 machine steps and give the two declared
fractions. ``test_typed_confidence_quarter.py`` 5 passed in 171.29 s.

**Review (19 December 2026).** Fresh-eyes review found no functional gap
in the rule, the six questions or the generated program. The census walk
leaves out the all-zero codeword, and each coset counter starts at 1 at
weight d for the word e_d itself, so the sum check 4096 covers all 4096
words. The coset distances share the existing `YW` weight and the YM bits,
the numerator is the running power of 3 at weight d, the denominator is the
weighted sum of the counters, and the gcd loop divides both exactly. The
rate 1/2 branch is unchanged and no line is dead or repeated. The six
questions and the six controls are as declared; the stored run counts are
unchanged and the 5 tests pass; one overlong docstring line in
`typed_ladder.py` is wrapped; the commit is amended and pushed.

**Not claimed.** Confidence at the other rates (the old control at rate
1/10) and distances stays unsaid (at distance 4 the fact itself refuses
with a tie), as do the other substrate facts (covering radius, outcome for
the even weights 4 and 20, probability for rates between 0 and 1, closure
xor), factorise above 10^9 and the plan search. No held check ran; no stored
measurement was written or retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 378).*

### 7.23 The ``probability`` substrate fact at rate 1/4 for right, wrong and refused, said as GLM-BAT (Phase 379)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/4. The old controls at rates 1/10 and
1/2 and the other rates stay unsaid, as do the other substrate facts
outside their said slices.

**The rule, worked out from the definition.** At rate ``p = 1/4`` and
``q = 3/4`` an error word of weight k has probability ``p^k q^(24-k) =
3^(24-k) / 4^24``, so the common denominator is ``4^24 = 281474976710656``.
Under complete decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 1 + 24 + 276 +
  2024 = 2325`` such error words and ``2325`` unique-leader cosets. The
  right numerator is ``sum_{k=0..3} C(24,k) 3^(24-k) =
  32374793163285``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. There
  are ``C(24,4) = 10626`` weight-4 words, six per weight-4 coset, so
  ``10626 / 6 = 1771`` weight-4 cosets. By the code's symmetry all 1771
  have the weight enumerator of the coset of the fixed weight-4 leader
  ``e4`` (bits 0..3 set): 6, 64, 360, 960, 1316, 960, 360, 64 and 6 words at
  weights 4, 6, 8, 10, 12, 14, 16, 18 and 20. The refused numerator is
  ``1771 * sum_w a_w 3^(24-w) = 117882293760000``.
* Every other error word is wrong: ``4^24 - 32374793163285 -
  117882293760000 = 131217889787371``.

Each chosen numerator is divided with ``4^24`` by their greatest common
divisor and written as the exact fraction: right
``32374793163285/281474976710656``, wrong
``131217889787371/281474976710656`` and refused
``28779856875/68719476736``.

The machine walks the Golay census over the 4095 nonzero codewords and
computes the weight-4 coset weight ``w = weight(e4 XOR c) = YW + 4 - 2 *
overlap``, where ``overlap`` counts set bits of ``c`` among coordinates
0..3. It counts ``YF4W<w>`` for the even weights 4..20; the counter at
weight 4 starts at 1 for ``e4`` itself because the walk leaves out the
all-zero codeword. It checks the census count 4096, the minimum weight 8,
that the weight-4 coset has 6 words at weight 4 (its six nearest
codewords), and that the coset counters sum to 4096 (so no coset word has
an unaccounted weight). It computes the binomial coefficients C(24,k) for
k = 0..3 by a loop, checks that 4096 minus the 2325 unique-leader cosets is
1771 = C(24,4)/6, computes each numerator with running powers of 3 and
4, sets the chosen numerator (or ``4^24`` minus the right and refused
numerators for wrong), divides both by the gcd and writes the exact
fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 4)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/4 as numerator 1 and
  denominator 4.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome ``right``, ``wrong`` or ``refused`` and the rate) when the
  rate is exactly 0, 1 or 1/4; the step detail carries the outcome and the
  rate's numerator and denominator as three arguments; the old controls at
  rates 1/10 and 1/2 and the other facts outside the slice still return
  ``None``.
* The machine walks the census once, counts the weight-4 coset weights,
  checks them and writes the reduced fraction. A wrong claim gives a drift
  at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census gains
  optional weight-4 coset counters written only when a rule reads them, so
  existing programs are unchanged.

**The declared six questions.** ``what is the probability that the golay
decoder is right at a bit-flip rate of 1/4`` (answer
``32374793163285/281474976710656``), ``what is the probability that the
golay decoder is wrong at a bit-flip rate of 1/4`` (answer
``131217889787371/281474976710656``), ``what is the probability that the
golay decoder refuses at a bit-flip rate of 1/4`` (answer
``28779856875/68719476736``), ``what is the probability that the golay
decoder is right with a bit-flip rate of 1/4`` (answer
``32374793163285/281474976710656``), ``what is the probability that the
golay decoder is wrong at a bit flip rate of 1/4`` (answer
``131217889787371/281474976710656``) and ``what is the probability that the
golay decoder refuses at a bit-flip rate of 25 percent`` (answer
``28779856875/68719476736``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and the probability questions right, wrong and refused at rates 1/10 and 1/2 (the old controls) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all eight return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` right and ``probability`` refused at rate 1/4 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 176,749 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 176,433 machine steps; all six sum to 1,058,478 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's three values at rate 1/4 (``32374793163285/281474976710656``,
``131217889787371/281474976710656`` and ``28779856875/68719476736``), the
five coset weight enumerators (coset counts 1, 24, 276, 2024 and 1771; the
weight-4 coset has 6, 64, 360, 960, 1316, 960, 360, 64 and 6 words at
weights 4..20), and that the old controls at rates 1/10 and 1/2 stay
outside the slice. No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two right questions cost 176,418 machine steps each, the two
wrong questions 176,433 each and the two refused questions 176,388 each,
so the largest is 176,433 and all six sum to 1,058,478. A lie at the last
step is refused at step 1 in all six. With the gate on and off the six
answers are identical. The eight outside-slice questions (covering radius,
closure xor and the probability questions right, wrong and refused at rates
1/10 and 1/2) return no chain. Two facts in one program (right and refused
at rate 1/4) walk the census once with one ``CALL :GOLAY``, cost 176,749
machine steps and give the two declared fractions.
``test_typed_probability_quarter.py`` 5 passed in 178.27 s.

**Not claimed.** The probability at other rates (the old controls at rates
1/10 and 1/2) stays unsaid, as do the other substrate facts (covering
radius, outcome for the even weights 4 and 20, confidence for other rates
and distances, closure xor), factorise above 10^9 and the plan search. No
held check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 379).*

### 7.24 The ``probability`` substrate fact at rate 1/2 for right, wrong and refused, said as GLM-BAT (Phase 380)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/2. The old control at rate 1/10 and the
other rates stay unsaid, as do the other substrate facts outside their
said slices.

**The rule, worked out from the definition.** At rate ``p = 1/2`` and
``q = 1/2`` every error word of weight k has probability ``p^k q^(24-k) =
(1/2)^24 = 1/2^24``, so the common denominator is ``2^24 = 16777216`` and
every error word has weight 1 in the numerator. Under complete decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 1 + 24 + 276 +
  2024 = 2325`` such error words, so the right numerator is 2325 and the
  fraction is ``2325/16777216``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. There
  are ``C(24,4) = 10626`` weight-4 words, six per weight-4 coset, so
  ``10626 / 6 = 1771`` weight-4 cosets. Each coset has 4096 error words:
  the coset of the fixed weight-4 leader ``e4`` has the weight enumerator
  6, 64, 360, 960, 1316, 960, 360, 64 and 6 at weights 4..20, which sums
  to 4096. So the refused numerator is ``1771 * 4096 = 7254016`` and the
  reduced fraction is ``1771/4096``.
* Every other error word is wrong: ``2^24 - 2325 - 7254016 = 9520875``
  and the fraction is ``9520875/16777216``.

Each chosen numerator is divided with ``2^24`` by their greatest common
divisor and written as the exact fraction: right ``2325/16777216``, wrong
``9520875/16777216`` and refused ``1771/4096``.

The machine walks the Golay census over the 4095 nonzero codewords and
computes the weight-4 coset weight ``w = weight(e4 XOR c) = YW + 4 - 2 *
overlap``, where ``overlap`` counts set bits of ``c`` among coordinates
0..3. It counts ``YF4W<w>`` for the even weights 4..20; the counter at
weight 4 starts at 1 for ``e4`` itself because the walk leaves out the
all-zero codeword. It checks the census count 4096, the minimum weight 8,
that the weight-4 coset has 6 words at weight 4, and that the coset
counters sum to 4096. It computes 2^24 by a loop and computes the binomial
coefficients C(24,k) for k = 0..3 by a loop; their sum 2325 is the right
numerator, and C(24,4) = 10626 divided by 6 gives 1771, which it checks
equals 4096 minus the 2325 unique-leader cosets. It sets the refused
numerator to 1771 * 4096, sets wrong to ``2^24`` minus the right and
refused numerators, divides both numerator and denominator by the gcd and
writes the exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 2)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/2 as numerator 1 and
  denominator 2.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome and the rate) when the outcome is ``right``, ``wrong`` or
  ``refused`` and the rate is exactly 0, 1, 1/4 or 1/2; the step detail
  carries the outcome and the rate's numerator and denominator as three
  arguments; the old control at rate 1/10 and the other facts outside the
  slice still return ``None``.
* The machine walks the census once, counts the weight-4 coset weights,
  checks them and writes the reduced fraction. A wrong claim gives a drift
  at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  weight-4 coset counters already exist from Phase 379 and are written only
  when a rule reads them, so existing programs are unchanged.

**The declared six questions.** ``what is the probability that the golay
decoder is right at a bit-flip rate of 1/2`` (answer
``2325/16777216``), ``what is the probability that the golay decoder is
wrong at a bit-flip rate of 1/2`` (answer ``9520875/16777216``), ``what is
the probability that the golay decoder refuses at a bit-flip rate of 1/2``
(answer ``1771/4096``), ``what is the probability that the golay decoder
is right with a bit-flip rate of 1/2`` (answer ``2325/16777216``), ``what
is the probability that the golay decoder is wrong at a bit flip rate of
1/2`` (answer ``9520875/16777216``) and ``what is the probability that the
golay decoder refuses at a bit-flip rate of 50 percent`` (answer
``1771/4096``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10 (the old control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` right and ``probability`` refused at rate 1/2 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 176,404 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 176,303 machine steps; all six sum to 1,057,528 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's three values at rate 1/2 (``2325/16777216``,
``9520875/16777216`` and ``1771/4096``), the five coset weight enumerators
(coset counts 1, 24, 276, 2024 and 1771; the weight-4 coset has 6, 64,
360, 960, 1316, 960, 360, 64 and 6 words at weights 4..20), and that the
old control at rate 1/10 stays outside the slice. No GLM-BAT program was
run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two right questions cost 176,228 machine steps each, the two
wrong questions 176,303 each and the two refused questions 176,233 each,
so the largest is 176,303 and all six sum to 1,057,528. A lie at the last
step is refused at step 1 in all six. With the gate on and off the six
answers are identical. The five outside-slice questions (covering radius,
closure xor and the probability questions right, wrong and refused at rate
1/10) return no chain. Two facts in one program (right and refused at rate
1/2) walk the census once with one ``CALL :GOLAY``, cost 176,404 machine
steps and give the two declared fractions.
``test_typed_probability_half.py`` 5 passed in 180.66 s.

**Not claimed.** The probability at other rates (the old control at rate
1/10) stays unsaid, as do the other substrate facts (covering radius,
outcome for the even weights 4 and 20, confidence for other rates and
distances, closure xor), factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 380).*

### 7.25 The ``probability`` substrate fact at rate 1/10 for right, wrong and refused, said as GLM-BAT (Phase 381)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/10. The control at rate 1/100 and the
other rates stay unsaid, as do the other substrate facts outside their
said slices.

**The rule, worked out from the definition.** At rate ``p = 1/10`` and
``q = 9/10`` an error word of weight k has probability ``p^k q^(24-k) =
9^(24-k) / 10^24``, so the common denominator is ``10^24`` and an error
word of weight w has weight ``9^(24-w)`` in the numerator. Under complete
decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 1 + 24 + 276 +
  2024 = 2325`` such error words, so the right numerator is ``sum_{k=0..3}
  C(24,k) * 9^(24-k) = 785737760953390251479829``. It shares no factor
  with ``10^24``, so the fraction is
  ``785737760953390251479829/1000000000000000000000000``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. There
  are ``C(24,4) = 10626`` weight-4 words, six per weight-4 coset, so
  ``10626 / 6 = 1771`` weight-4 cosets. Each coset has 4096 error words:
  the coset of the fixed weight-4 leader ``e4`` has the weight enumerator
  6, 64, 360, 960, 1316, 960, 360, 64 and 6 at weights 4..20, which sums
  to 4096. So the refused numerator is ``1771 * sum_w enum[w] * 9^(24-w)
  = 147420649466148325994496`` over ``10^24``. Its greatest common divisor
  with ``10^24`` is 4096, so the reduced fraction is
  ``35991369498571368651/244140625000000000000``.
* Every other error word is wrong: ``10^24 - 785737760953390251479829 -
  147420649466148325994496 = 66841589580461422525675``. Its greatest
  common divisor with ``10^24`` is 25, so the fraction is
  ``2673663583218456901027/40000000000000000000000``.

Each chosen numerator is divided with ``10^24`` by their greatest common
divisor and written as the exact fraction: right
``785737760953390251479829/1000000000000000000000000``, wrong
``2673663583218456901027/40000000000000000000000`` and refused
``35991369498571368651/244140625000000000000``.

The machine walks the Golay census over the 4095 nonzero codewords and
computes the weight-4 coset weight ``w = weight(e4 XOR c) = YW + 4 - 2 *
overlap``, where ``overlap`` counts set bits of ``c`` among coordinates
0..3. It counts ``YF4W<w>`` for the even weights 4..20; the counter at
weight 4 starts at 1 for ``e4`` itself because the walk leaves out the
all-zero codeword. It checks the census count 4096, the minimum weight 8,
that the weight-4 coset has 6 words at weight 4, and that the coset
counters sum to 4096. It computes 10^24 and 9^24 by one loop and the
binomial coefficients C(24,k) for k = 0..3 by a loop with a running power
of 9 that divides by 9 each step; the weighted sum is the right numerator,
and C(24,4) = 10626 divided by 6 gives 1771, which it checks equals 4096
minus the 2325 unique-leader cosets. It computes the refused numerator as
1771 times the weight-4 coset sum, sets wrong to ``10^24`` minus the right
and refused numerators, divides both numerator and denominator by the gcd
and writes the exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 10)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/10 as numerator 1 and
  denominator 10.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome and the rate) when the outcome is ``right``, ``wrong`` or
  ``refused`` and the rate is exactly 0, 1, 1/4, 1/2 or 1/10; the step
  detail carries the outcome and the rate's numerator and denominator as
  three arguments; the control at rate 1/100 and the other facts outside
  the slice still return ``None``.
* The machine walks the census once, counts the weight-4 coset weights,
  checks them and writes the reduced fraction. A wrong claim gives a drift
  at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  weight-4 coset counters already exist from Phase 379 and are written only
  when a rule reads them, so existing programs are unchanged.

**The declared six questions.** ``what is the probability that the golay
decoder is right at a bit-flip rate of 1/10`` (answer
``785737760953390251479829/1000000000000000000000000``), ``what is the
probability that the golay decoder is wrong at a bit-flip rate of 1/10``
(answer ``2673663583218456901027/40000000000000000000000``), ``what is the
probability that the golay decoder refuses at a bit-flip rate of 1/10``
(answer ``35991369498571368651/244140625000000000000``), ``what is the
probability that the golay decoder is right with a bit-flip rate of 1/10``
(answer ``785737760953390251479829/1000000000000000000000000``), ``what is
the probability that the golay decoder is wrong at a bit flip rate of
1/10`` (answer ``2673663583218456901027/40000000000000000000000``) and
``what is the probability that the golay decoder refuses at a bit-flip rate
of 10 percent`` (answer ``35991369498571368651/244140625000000000000``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and the probability questions right, wrong and refused at rate 1/100 (the control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` right and ``probability`` refused at rate 1/10 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 176,934 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 176,533 machine steps; all six sum to 1,058,958 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's three values at rate 1/10
(``785737760953390251479829/1000000000000000000000000``,
``2673663583218456901027/40000000000000000000000`` and
``35991369498571368651/244140625000000000000``), the five coset weight
enumerators (coset counts 1, 24, 276, 2024 and 1771; the weight-4 coset
has 6, 64, 360, 960, 1316, 960, 360, 64 and 6 words at weights 4..20), and
that the control at rate 1/100 returns no chain. No GLM-BAT program was
run before this declaration.

**Correction before the final run.** The first draft of this declaration
named rate 1/2 as the control. Phase 380 already says rate 1/2, so the
control is rate 1/100. The rule, the six questions and the marks do not
change.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two right questions cost 176,458 machine steps each, the two
wrong questions 176,488 each and the two refused questions 176,533 each,
so the largest is 176,533 and all six sum to 1,058,958. A lie at the last
step is refused at step 1 in all six. With the gate on and off the six
answers are identical. The five outside-slice questions (covering radius,
closure xor and the probability questions right, wrong and refused at rate
1/100) return no chain. Two facts in one program (right and refused at rate
1/10) walk the census once with one ``CALL :GOLAY``, cost 176,934 machine
steps and give the two declared fractions.
``test_typed_probability_tenth.py`` 5 passed in 157.82 s.

**Not claimed.** The probability at other rates (the control at rate
1/100) stays unsaid, as do the other substrate facts (covering radius,
outcome for the even weights 4 and 20, confidence for other rates and
distances, closure xor), factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 381).*

### 7.26 The ``confidence`` substrate fact at rate 1/10 for distances 0..3, said as GLM-BAT (Phase 382)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that a unique decoding at distance d (0..3) of a received word with
each bit flipping independently at rate 1/10 is the codeword sent. The
control at rate 1/100, the other rates and the other substrate facts stay
unsaid.

**The rule, worked out from the definition.** At rate ``p = 1/10`` and
``q = 9/10`` the received word's coset holds every error that could have
produced it, and the decoded codeword is right exactly when the error was
the coset leader of weight d. Under the uniform prior the posterior is
``p^d q^(24-d)`` over the coset's weight enumerator ``A_w(d)``:

* ``p^d q^(24-d) / sum_w A_w(d) p^w q^(24-w) =
  9^(24-d) / sum_w A_w(d) 9^(24-w)``, as the common factor ``10^24``
  cancels.
* The four coset weight enumerators (weights and counts) are: d = 0:
  0:1, 8:759, 12:2576, 16:759, 24:1; d = 1: 1:1, 7:253, 9:506, 11:1288,
  13:1288, 15:506, 17:253, 23:1; d = 2: 2:1, 6:77, 8:352, 10:946,
  12:1344, 14:946, 16:352, 18:77, 22:1; d = 3: 3:1, 5:21, 7:168, 9:640,
  11:1218, 13:1218, 15:640, 17:168, 19:21, 21:1. Each sums to 4096.
* Reducing each fraction by its greatest common divisor gives the four
  exact values: d = 0 ``79766443076872509863361/79767850246767006846976``
  (gcd 1), d = 1 ``984770902183611232881/985251660230510350336`` (gcd 9),
  d = 2 ``12157665459056928801/12308672550032183296`` (gcd 81) and d = 3
  ``150094635296999121/193036414974201856`` (gcd 729).

The machine walks the Golay census and counts the coset weights
``YC<d>W<w>`` of the fixed weight-d error word for the chosen distance
(Phase 378); it checks the census count 4096, the minimum weight 8, that
the distance lies in 0..3 and within ``(YNMIN - 1) / 2``, and that the coset
counters sum to 4096. It computes the numerator ``9^(24-d)`` and the
denominator ``sum_w A_w(d) 9^(24-w)`` with one running power of 9 over the
weights 24 down to 0, divides both by the gcd and writes the exact
fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (d, 1, 10)`` with the distance d in 0..3
  and the rate 1/10 as numerator 1 and denominator 10.
* ``_substrate_chain`` accepts ``confidence`` with two plan arguments (the
  distance and the rate) when the distance is 0..3 and the rate is exactly
  1/2, 1/4 or 1/10; the step detail carries the distance, numerator and
  denominator as three arguments; the control at rate 1/100 and the other
  facts outside the slice still return ``None``.
* The machine walks the census once, counts the coset weights, checks them
  and writes the reduced fraction. A wrong claim gives a drift at that
  step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the coset weight
  counters already exist from Phase 378 and are written only when a rule
  reads them, so existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip rate of 1/10``
(answer ``79766443076872509863361/79767850246767006846976``),
``how likely is a golay decoding at distance 1 to be right at a bit-flip rate of 1/10``
(answer ``984770902183611232881/985251660230510350336``),
``how sure is a golay decoding at distance 2 at a bit-flip rate of 1/10``
(answer ``12157665459056928801/12308672550032183296``),
``how sure is a golay decoding at distance 3 to be right at a bit-flip rate of 1/10``
(answer ``150094635296999121/193036414974201856``),
``how confident is a golay decoding at distance 0 at a bit-flip rate of 1/10``
(answer ``79766443076872509863361/79767850246767006846976``) and
``how confident is a golay decoding at distance 1 to be right at a bit-flip rate of 1/10``
(answer ``984770902183611232881/985251660230510350336``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at rate 1/100, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/100 (the control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``confidence`` at distances 0 and 1 at rate 1/10 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 188,841 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 180,404 machine steps; all six sum to 996,369 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's four values at rate 1/10
(``79766443076872509863361/79767850246767006846976``,
``984770902183611232881/985251660230510350336``,
``12157665459056928801/12308672550032183296`` and
``150094635296999121/193036414974201856``), the four coset weight
enumerators (each sums to 4096), and that the six controls return no chain.
No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two distance-0 questions cost 151,749 machine steps each,
the two distance-1 questions 168,095 each, the distance-2 question 176,277
and the distance-3 question 180,404, so the largest is 180,404 and all six
sum to 996,369. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The six
outside-slice questions (covering radius, closure xor, probability right at
rate 1/100, an outcome of 4 errors, an outcome of 20 errors and confidence
at distance 1 and rate 1/100) return no chain. Two facts in one program
(distances 0 and 1 at rate 1/10) walk the census once with one
``CALL :GOLAY``, cost 188,841 machine steps and give the two declared
fractions. ``test_typed_confidence_tenth.py`` 5 passed in 161.39 s.

**Not claimed.** The confidence at other rates and distances (the control
at rate 1/100), the probability at other rates and the other substrate
facts (covering radius, outcome for the even weights 4 and 20, closure
xor) stay unsaid, as do factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 382).*

### 7.27 The ``probability`` substrate fact at rate 1/100 for right, wrong and refused, said as GLM-BAT (Phase 383)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/100. The control at rate 1/1000 and the
other rates stay unsaid, as do the other substrate facts outside their
said slices.

**The rule, worked out from the definition.** At rate ``p = 1/100`` and
``q = 99/100`` an error word of weight k has probability ``p^k q^(24-k) =
99^(24-k) / 100^24``, so the common denominator is ``100^24 = 10^48`` and
an error word of weight w has weight ``99^(24-w)`` in the numerator. Under
complete decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 2325`` such error
  words, so the right numerator is ``sum_{k=0..3} C(24,k) * 99^(24-k) =
  999909462358253781938157482753594525284292894229``. It shares no factor
  with ``100^24``, so the fraction is
  ``999909462358253781938157482753594525284292894229/1000000000000000000000000000000000000000000000000``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. Each
  coset has 4096 error words with the weight enumerator 6, 64, 360, 960,
  1316, 960, 360, 64 and 6 at weights 4..20. So the refused numerator is
  ``1771 * sum_w enum[w] * 99^(24-w) = 87005432617173339800776151508683548125474816``
  over ``100^24``. Its greatest common divisor with ``100^24`` is 4096, so
  the reduced fraction is
  ``21241560697552084912298865114424694366571/244140625000000000000000000000000000000000000``.
* Every other error word is wrong: ``100^24 - 999909462358253781938157482753594525284292894229
  - 87005432617173339800776151508683548125474816 =
  3532209129044722041741094896791167581630955``. Its greatest common
  divisor with ``100^24`` is 5, so the fraction is
  ``706441825808944408348218979358233516326191/200000000000000000000000000000000000000000000000``.

Each chosen numerator is divided with ``100^24`` by their greatest common
divisor and written as the exact fraction: right
``999909462358253781938157482753594525284292894229/1000000000000000000000000000000000000000000000000``,
wrong ``706441825808944408348218979358233516326191/200000000000000000000000000000000000000000000000``
and refused
``21241560697552084912298865114424694366571/244140625000000000000000000000000000000000000``.

The machine walks the Golay census over the 4095 nonzero codewords with
the weight-4 coset counters ``YF4W<w>`` of Phase 379. It checks the census
count 4096, the minimum weight 8, that the weight-4 coset has 6 words at
weight 4, and that the coset counters sum to 4096. It computes 100^24 and
99^24 by one loop and the binomial coefficients C(24,k) for k = 0..3 by a
loop with a running power of 99 that divides by 99 each step; the weighted
sum is the right numerator, and C(24,4) = 10626 divided by 6 gives 1771,
which it checks equals 4096 minus the 2325 unique-leader cosets. It
computes the refused numerator as 1771 times the weight-4 coset sum with
weights 99^(24-w), sets wrong to ``100^24`` minus the right and refused
numerators, divides both numerator and denominator by the gcd and writes
the exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 100)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/100 as numerator 1 and
  denominator 100.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome and the rate) when the outcome is ``right``, ``wrong`` or
  ``refused`` and the rate is exactly 0, 1, 1/4, 1/2, 1/10 or 1/100; the
  step detail carries the outcome and the rate's numerator and denominator
  as three arguments; the control at rate 1/1000 and the other facts
  outside the slice still return ``None``.
* The machine walks the census once, counts the weight-4 coset weights,
  checks them and writes the reduced fraction. A wrong claim gives a drift
  at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  weight-4 coset counters already exist from Phase 379 and are written only
  when a rule reads them, so existing programs are unchanged.

**The declared six questions.** ``what is the probability that the golay
decoder is right at a bit-flip rate of 1/100`` (answer
``999909462358253781938157482753594525284292894229/1000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is wrong at a bit-flip
rate of 1/100`` (answer
``706441825808944408348218979358233516326191/200000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder refuses at a bit-flip
rate of 1/100`` (answer
``21241560697552084912298865114424694366571/244140625000000000000000000000000000000000000``),
``what is the probability that the golay decoder is right with a bit-flip
rate of 1/100`` (answer
``999909462358253781938157482753594525284292894229/1000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is wrong at a bit flip
rate of 1/100`` (answer
``706441825808944408348218979358233516326191/200000000000000000000000000000000000000000000000``)
and ``what is the probability that the golay decoder refuses at a
bit-flip rate of 1 percent`` (answer
``21241560697552084912298865114424694366571/244140625000000000000000000000000000000000000``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and the probability questions right, wrong and refused at rate 1/1000 (the control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` right and ``probability`` refused at rate 1/100 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 177,299 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 176,728 machine steps; all six sum to 1,060,168 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's three values at rate 1/100, the five coset weight enumerators
(coset counts 1, 24, 276, 2024 and 1771; the weight-4 coset has 6, 64,
360, 960, 1316, 960, 360, 64 and 6 words at weights 4..20), and that the
three controls at rate 1/1000 return no chain. No GLM-BAT program was run
before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two right questions cost 176,688 machine steps each, the two
wrong questions 176,728 each and the two refused questions 176,668 each,
so the largest is 176,728 and all six sum to 1,060,168. A lie at the last
step is refused at step 1 in all six. With the gate on and off the six
answers are identical. The five outside-slice questions (covering radius,
closure xor and the probability questions right, wrong and refused at rate
1/1000) return no chain. Two facts in one program (right and refused at
rate 1/100) walk the census once with one ``CALL :GOLAY``, cost 177,299
machine steps and give the two declared fractions.
``test_typed_probability_hundredth.py`` 5 passed in 172.47 s.

**Not claimed.** The probability at other rates (the control at rate
1/1000) stays unsaid, as do the other substrate facts (covering radius,
outcome for the even weights 4 and 20, confidence for other rates and
distances, closure xor), factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 383).*

### 7.28 The ``confidence`` substrate fact at rate 1/100 for distances 0..3, said as GLM-BAT (Phase 384)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that a unique decoding at distance d (0..3) is the codeword sent
when each bit flips independently at rate 1/100. The control at rate
1/1000, the other rates and the other substrate facts stay unsaid.

**The rule, worked out from the definition.** At rate ``p = 1/100`` and
``q = 99/100`` the received word's coset holds every error that could have
produced it, and the decoded codeword is right exactly when the error was
the coset leader of weight d. Under the uniform prior the posterior is
``p^d q^(24-d)`` over the coset's weight enumerator ``A_w(d)``:

* ``p^d q^(24-d) / sum_w A_w(d) p^w q^(24-w) =
  99^(24-d) / sum_w A_w(d) 99^(24-w)``, as the common factor ``100^24``
  cancels.
* The four coset weight enumerators (weights and counts) are: d = 0:
  0:1, 8:759, 12:2576, 16:759, 24:1; d = 1: 1:1, 7:253, 9:506, 11:1288,
  13:1288, 15:506, 17:253, 23:1; d = 2: 2:1, 6:77, 8:352, 10:946,
  12:1344, 14:946, 16:352, 18:77, 22:1; d = 3: 3:1, 5:21, 7:168, 9:640,
  11:1218, 13:1218, 15:640, 17:168, 19:21, 21:1. Each sums to 4096.
* Reducing each fraction by its greatest common divisor gives the four
  exact values: d = 0
  ``785678140807218961624989385416233772020578757601/785678140807283587272098813913827209872133328896``
  (gcd 1), d = 1
  ``80163058953904597655850360719950389962307801/80163058975450876260143529284169597251178496``
  (gcd 99), d = 2
  ``8179069375972308708891986605443361898001/8179075935255970042027539351822249988096``
  (gcd 9801) and d = 3
  ``834513761450087614416078625185528201/836303282829748788017582304825757696``
  (gcd 970299).

The machine walks the Golay census and counts the coset weights
``YC<d>W<w>`` of the fixed weight-d error word for the chosen distance
(Phase 378); it checks the census count 4096, the minimum weight 8, that
the distance lies in 0..3 and within ``(YNMIN - 1) / 2``, and that the coset
counters sum to 4096. It computes the numerator ``99^(24-d)`` and the
denominator ``sum_w A_w(d) 99^(24-w)`` with one running power of 99 over
the weights 24 down to 0, divides both by the gcd and writes the exact
fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (d, 1, 100)`` with the distance d in 0..3
  and the rate 1/100 as numerator 1 and denominator 100.
* ``_substrate_chain`` accepts ``confidence`` with two plan arguments (the
  distance and the rate) when the distance is 0..3 and the rate is exactly
  1/2, 1/4, 1/10 or 1/100; the step detail carries the distance, numerator
  and denominator as three arguments; the control at rate 1/1000 and the
  other facts outside the slice still return ``None``.
* The machine walks the census once, counts the coset weights, checks them
  and writes the reduced fraction. A wrong claim gives a drift at that
  step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the coset weight
  counters already exist from Phase 378 and are written only when a rule
  reads them, so existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip rate of 1/100``
(answer ``785678140807218961624989385416233772020578757601/785678140807283587272098813913827209872133328896``),
``how likely is a golay decoding at distance 1 to be right at a bit-flip rate of 1/100``
(answer ``80163058953904597655850360719950389962307801/80163058975450876260143529284169597251178496``),
``how sure is a golay decoding at distance 2 at a bit-flip rate of 1/100``
(answer ``8179069375972308708891986605443361898001/8179075935255970042027539351822249988096``),
``how sure is a golay decoding at distance 3 to be right at a bit-flip rate of 1/100``
(answer ``834513761450087614416078625185528201/836303282829748788017582304825757696``),
``how confident is a golay decoding at distance 0 at a bit-flip rate of 1/100``
(answer ``785678140807218961624989385416233772020578757601/785678140807283587272098813913827209872133328896``)
and ``how confident is a golay decoding at distance 1 to be right at a bit-flip rate of 1/100``
(answer ``80163058953904597655850360719950389962307801/80163058975450876260143529284169597251178496``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at rate 1/1000, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/1000 (the control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``confidence`` at distances 0 and 1 at rate 1/100 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 189,101 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 180,519 machine steps; all six sum to 997,164 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's four values at rate 1/100, the four coset weight enumerators
(each sums to 4096), and that the six controls return no chain. No GLM-BAT
program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two distance-0 questions cost 151,849 machine steps each,
the two distance-1 questions 168,255 each, the distance-2 question 176,437
and the distance-3 question 180,519, so the largest is 180,519 and all six
sum to 997,164. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The six
outside-slice questions (covering radius, closure xor, probability right at
rate 1/1000, an outcome of 4 errors, an outcome of 20 errors and confidence
at distance 1 and rate 1/1000) return no chain. Two facts in one program
(distances 0 and 1 at rate 1/100) walk the census once with one
``CALL :GOLAY``, cost 189,101 machine steps and give the two declared
fractions. ``test_typed_confidence_hundredth.py`` 5 passed in 160.68 s.

**Not claimed.** The confidence at other rates and distances (the control
at rate 1/1000), the probability at other rates and the other substrate
facts (covering radius, outcome for the even weights 4 and 20, closure
xor) stay unsaid, as do factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 384).*

### 7.29 The ``probability`` substrate fact at rate 1/1000 for right, wrong and refused, said as GLM-BAT (Phase 385)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/1000. The control at rate 1/10000 and
the other rates stay unsaid, as do the other substrate facts outside
their said slices.

**The rule, worked out from the definition.** At rate ``p = 1/1000`` and
``q = 999/1000`` an error word of weight k has probability ``p^k q^(24-k)
= 999^(24-k) / 1000^24``, so the common denominator is ``1000^24 =
10^72`` and an error word of weight w has weight ``999^(24-w)`` in the
numerator. Under complete decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 2325`` such error
  words, so the right numerator is ``sum_{k=0..3} C(24,k) * 999^(24-k) =
  999999989542676936411570777587642851236381010421749392969712992956958229``.
  It shares no factor with ``1000^24``, so the fraction is
  ``999999989542676936411570777587642851236381010421749392969712992956958229/1000000000000000000000000000000000000000000000000000000000000000000000000``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. Each
  coset has 4096 error words with the weight enumerator 6, 64, 360, 960,
  1316, 960, 360, 64 and 6 at weights 4..20. So the refused numerator is
  ``1771 * sum_w enum[w] * 999^(24-w) =
  10415598199363561564816518009016927972072130692986610392063062016``
  over ``1000^24``. Its greatest common divisor with ``1000^24`` is 4096,
  so the reduced fraction is
  ``2542870654141494522660282717045148430681672532467434177749771/244140625000000000000000000000000000000000000000000000000000000000000``.
* Every other error word is wrong: ``1000^24 -
  999999989542676936411570777587642851236381010421749392969712992956958229
  - 10415598199363561564816518009016927972072130692986610392063062016 =
  41724864224867657595839139746691017506119914043676614979979755``. Its
  greatest common divisor with ``1000^24`` is 5, so the fraction is
  ``8344972844973531519167827949338203501223982808735322995995951/200000000000000000000000000000000000000000000000000000000000000000000000``.

Each chosen numerator is divided with ``1000^24`` by their greatest common
divisor and written as the exact fraction: right
``999999989542676936411570777587642851236381010421749392969712992956958229/1000000000000000000000000000000000000000000000000000000000000000000000000``,
wrong ``8344972844973531519167827949338203501223982808735322995995951/200000000000000000000000000000000000000000000000000000000000000000000000``
and refused
``2542870654141494522660282717045148430681672532467434177749771/244140625000000000000000000000000000000000000000000000000000000000000``.

The machine walks the Golay census over the 4095 nonzero codewords with
the weight-4 coset counters ``YF4W<w>`` of Phase 379. It checks the census
count 4096, the minimum weight 8, that the weight-4 coset has 6 words at
weight 4, and that the coset counters sum to 4096. It computes 1000^24 and
999^24 by one loop and the binomial coefficients C(24,k) for k = 0..3 by
a loop with a running power of 999 that divides by 999 each step; the
weighted sum is the right numerator, and C(24,4) = 10626 divided by 6
gives 1771, which it checks equals 4096 minus the 2325 unique-leader
cosets. It computes the refused numerator as 1771 times the weight-4
coset sum with weights 999^(24-w), sets wrong to ``1000^24`` minus the
right and refused numerators, divides both numerator and denominator by
the gcd and writes the exact fraction. It does not copy the planner's
claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 1000)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/1000 as numerator 1
  and denominator 1000.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome and the rate) when the outcome is ``right``, ``wrong`` or
  ``refused`` and the rate is exactly 0, 1, 1/4, 1/2, 1/10, 1/100 or
  1/1000; the step detail carries the outcome and the rate's numerator and
  denominator as three arguments; the control at rate 1/10000 and the
  other facts outside the slice still return ``None``.
* The machine walks the census once, counts the weight-4 coset weights,
  checks them and writes the reduced fraction. A wrong claim gives a drift
  at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  weight-4 coset counters already exist from Phase 379 and are written only
  when a rule reads them, so existing programs are unchanged.

**The declared six questions.** ``what is the probability that the golay
decoder is right at a bit-flip rate of 1/1000`` (answer
``999999989542676936411570777587642851236381010421749392969712992956958229/1000000000000000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is wrong at a bit-flip
rate of 1/1000`` (answer
``8344972844973531519167827949338203501223982808735322995995951/200000000000000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder refuses at a bit-flip
rate of 1/1000`` (answer
``2542870654141494522660282717045148430681672532467434177749771/244140625000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is right with a bit-flip
rate of 1/1000`` (answer
``999999989542676936411570777587642851236381010421749392969712992956958229/1000000000000000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is wrong at a bit flip
rate of 1/1000`` (answer
``8344972844973531519167827949338203501223982808735322995995951/200000000000000000000000000000000000000000000000000000000000000000000000``)
and ``what is the probability that the golay decoder refuses at a
bit-flip rate of 0.1 percent`` (answer
``2542870654141494522660282717045148430681672532467434177749771/244140625000000000000000000000000000000000000000000000000000000000000``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10000 (the control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all five return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` right and ``probability`` refused at rate 1/1000 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 177,714 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 176,943 machine steps; all six sum to 1,061,428 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's three values at rate 1/1000, the five coset weight
enumerators (coset counts 1, 24, 276, 2024 and 1771; the weight-4 coset
has 6, 64, 360, 960, 1316, 960, 360, 64 and 6 words at weights 4..20), and
that the three controls at rate 1/10000 return no chain. No GLM-BAT program
was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two right questions cost 176,913 machine steps each, the two
wrong questions 176,943 each and the two refused questions 176,858 each,
so the largest is 176,943 and all six sum to 1,061,428. A lie at the last
step is refused at step 1 in all six. With the gate on and off the six
answers are identical. The five outside-slice questions (covering radius,
closure xor and the probability questions right, wrong and refused at rate
1/10000) return no chain. Two facts in one program (right and refused at
rate 1/1000) walk the census once with one ``CALL :GOLAY``, cost 177,714
machine steps and give the two declared fractions.
``test_typed_probability_thousandth.py`` 5 passed in 189.79 s.

**Not claimed.** The probability at other rates (the control at rate
1/10000) stays unsaid, as do the other substrate facts (covering radius,
outcome for the even weights 4 and 20, confidence for other rates and
distances, closure xor), factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 385).*

### 7.30 The ``confidence`` substrate fact at rate 1/1000 for distances 0..3, said as GLM-BAT (Phase 386)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that a unique decoding at distance d (0..3) is the codeword sent
when each bit flips independently at rate 1/1000. The control at rate
1/10000, the other rates and the other substrate facts stay unsaid.

**The rule, worked out from the definition.** At rate ``p = 1/1000`` and
``q = 999/1000`` the received word's coset holds every error that could
have produced it, and the decoded codeword is right exactly when the error
was the coset leader of weight d. Under the uniform prior the posterior is
``p^d q^(24-d)`` over the coset's weight enumerator ``A_w(d)``:

* ``p^d q^(24-d) / sum_w A_w(d) p^w q^(24-w) =
  999^(24-d) / sum_w A_w(d) 999^(24-w)``, as the common factor ``1000^24``
  cancels.
* The four coset weight enumerators (weights and counts) are: d = 0:
  0:1, 8:759, 12:2576, 16:759, 24:1; d = 1: 1:1, 7:253, 9:506, 11:1288,
  13:1288, 15:506, 17:253, 23:1; d = 2: 2:1, 6:77, 8:352, 10:946,
  12:1344, 14:946, 16:352, 18:77, 22:1; d = 3: 3:1, 5:21, 7:168, 9:640,
  11:1218, 13:1218, 15:640, 17:168, 19:21, 21:1. Each sums to 4096.
* Reducing each fraction by its greatest common divisor gives the four
  exact values: d = 0
  ``976273986583630250630165454762557661815949231125030553506623976275976001/976273986583630250630912401418898277830798584613280706207219994574852096``
  (gcd 1), d = 1
  ``978229467288740442775273225941214148899599530586673313460230978001/978229467288740691757990968433084776793448931650944737517522948096``
  (gcd 999), d = 2
  ``980188864829534682605802224588165892518744500843860189980001/980188864905312226730445439531596630349417766822084567044096``
  (gcd 998001) and d = 3
  ``982152187051450532219709423726194555435059184152982001/982172853725392520038775013850147798380613791707140096``
  (gcd 997002999).

The machine walks the Golay census and counts the coset weights
``YC<d>W<w>`` of the fixed weight-d error word for the chosen distance
(Phase 378); it checks the census count 4096, the minimum weight 8, that
the distance lies in 0..3 and within ``(YNMIN - 1) / 2``, and that the coset
counters sum to 4096. It computes the numerator ``999^(24-d)`` and the
denominator ``sum_w A_w(d) 999^(24-w)`` with one running power of 999 over
the weights 24 down to 0, divides both by the gcd and writes the exact
fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (d, 1, 1000)`` with the distance d in
  0..3 and the rate 1/1000 as numerator 1 and denominator 1000.
* ``_substrate_chain`` accepts ``confidence`` with two plan arguments (the
  distance and the rate) when the distance is 0..3 and the rate is exactly
  1/2, 1/4, 1/10, 1/100 or 1/1000; the step detail carries the distance,
  numerator and denominator as three arguments; the control at rate
  1/10000 and the other facts outside the slice still return ``None``.
* The machine walks the census once, counts the coset weights, checks them
  and writes the reduced fraction. A wrong claim gives a drift at that
  step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the coset weight
  counters already exist from Phase 378 and are written only when a rule
  reads them, so existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip rate of 1/1000``
(answer ``976273986583630250630165454762557661815949231125030553506623976275976001/976273986583630250630912401418898277830798584613280706207219994574852096``),
``how likely is a golay decoding at distance 1 to be right at a bit-flip rate of 1/1000``
(answer ``978229467288740442775273225941214148899599530586673313460230978001/978229467288740691757990968433084776793448931650944737517522948096``),
``how sure is a golay decoding at distance 2 at a bit-flip rate of 1/1000``
(answer ``980188864829534682605802224588165892518744500843860189980001/980188864905312226730445439531596630349417766822084567044096``),
``how sure is a golay decoding at distance 3 to be right at a bit-flip rate of 1/1000``
(answer ``982152187051450532219709423726194555435059184152982001/982172853725392520038775013850147798380613791707140096``),
``how confident is a golay decoding at distance 0 at a bit-flip rate of 1/1000``
(answer ``976273986583630250630165454762557661815949231125030553506623976275976001/976273986583630250630912401418898277830798584613280706207219994574852096``)
and ``how confident is a golay decoding at distance 1 to be right at a bit-flip rate of 1/1000``
(answer ``978229467288740442775273225941214148899599530586673313460230978001/978229467288740691757990968433084776793448931650944737517522948096``).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at rate 1/10000, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/10000 (the control) return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``confidence`` at distances 0 and 1 at rate 1/1000 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 189,476 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 180,659 machine steps; all six sum to 998,249 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question shapes,
the planner's four values at rate 1/1000, the four coset weight enumerators
(each sums to 4096), and that the six controls return no chain. No GLM-BAT
program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two distance-0 questions cost 151,999 machine steps each,
the two distance-1 questions 168,480 each, the distance-2 question 176,632
and the distance-3 question 180,659, so the largest is 180,659 and all six
sum to 998,249. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The six
outside-slice questions (covering radius, closure xor, probability right at
rate 1/10000, an outcome of 4 errors, an outcome of 20 errors and
confidence at distance 1 and rate 1/10000) return no chain. Two facts in
one program (distances 0 and 1 at rate 1/1000) walk the census once with
one ``CALL :GOLAY``, cost 189,476 machine steps and give the two declared
fractions. ``test_typed_confidence_thousandth.py`` 5 passed in 167.41 s.

**Not claimed.** The confidence at other rates and distances (the control
at rate 1/10000), the probability at other rates and the other substrate
facts (covering radius, outcome for the even weights 4 and 20, closure
xor) stay unsaid, as do factorise above 10^9 and the plan search. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 386).*

### 7.31 The ``probability`` substrate fact at rate 1/10000 for right, wrong and refused, said as GLM-BAT (Phase 387)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the Golay decoder is right, wrong or refuses, when each bit
flips independently at rate 1/10000. The ``confidence`` fact at rate
1/10000, the other rates and the other substrate facts stay unsaid.

**The rule, worked out from the definition.** At rate ``p = 1/10000`` and
``q = 9999/10000`` the 24-bit error word has ``10000^24`` equally weighted
errors, and a weight-w error word weighs ``9999^(24-w)``:

* right: the error word has weight at most 3, so
  ``R = sum_{k=0..3} C(24,k) 9999^(24-k)``.
* refused: the error word has weight 4 and is a translate of the weight-4
  Golay cosets. Each of the 759 weight-4 Golay codewords lies in 6 cosets,
  the weight-4 cosets number 1771 and the 1771 coset leaders give 1771 =
  C(24,4)/6 cosets in all, whose weight enumerator is 1 at weight 4 and
  ``{4:6, 6:64, 8:360, 10:960, 12:1316, 14:960, 16:360, 18:64, 20:6}``.
  So ``F = 1771 * sum_w A_w 9999^(24-w)``.
* wrong: the rest, ``W = 10000^24 - R - F``.
* Reducing each fraction by its greatest common divisor gives the three
  exact values: right
  ``999999999998939098814731950658353752444526669169559283737994007590878188223436367323292369598229/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000``
  (gcd 1), wrong
  ``84850879747637475549386332330681727433802935399602663250855573017734573541013551/200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000``
  (gcd 5) and refused
  ``258905500700515418522583160110272808057506652179930272413466186205699219687481771/244140625000000000000000000000000000000000000000000000000000000000000000000000000000000000000``
  (gcd 4096).

The machine walks the Golay census and counts the weight-4 coset weights
``YF4W<w>`` of the fixed weight-4 error word (Phases 367, 368 and 385).
It checks the census count 4096, the minimum weight 8, the six-word weight-4
Golay tie, the coset counter sum 4096 and the coset number 1771. It loops 24 times
multiplying by 10000 and by 9999 to get ``10000^24`` and ``9999^24``, sums
``C(24,k) 9999^(24-k)`` for weight at most 3 to get the right part, sums
the weight-4 coset enumerator with running powers of 9999, multiplies by
the 1771 cosets to get the refused part, forms the wrong part as the rest,
divides both numerator and denominator by the gcd and writes the exact
fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (which, 1, 10000)`` with ``which`` in
  right, wrong and refused.
* ``_substrate_chain`` accepts ``probability`` at rate 1/10000 as well as
  0, 1, 1/4, 1/2, 1/10, 1/100 and 1/1000; the confidence fact at rate
  1/10000 and the other facts outside the slice still return ``None``.
* A wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the weight-4 coset
  counters already exist from Phase 367 and are written only when a rule
  reads them, so existing programs are unchanged.

**The declared six questions.**
``what is the probability that the golay decoder is right at a bit-flip rate of 1/10000``
(answer ``999999999998939098814731950658353752444526669169559283737994007590878188223436367323292369598229/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is wrong at a bit-flip rate of 1/10000``
(answer ``84850879747637475549386332330681727433802935399602663250855573017734573541013551/200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder refuses at a bit-flip rate of 1/10000``
(answer ``258905500700515418522583160110272808057506652179930272413466186205699219687481771/244140625000000000000000000000000000000000000000000000000000000000000000000000000000000000000``),
``what is the probability that the golay decoder is right with a bit-flip rate of 1/10000``
(answer right),
``what is the probability that the golay decoder is wrong at a bit flip rate of 1/10000``
(answer wrong) and
``what is the probability that the golay decoder refuses at a bit-flip rate of 0.01 percent``
(answer refused; ``0.01 percent`` parses to rate 1/10000).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, confidence at distance 0 and rate 1/10000, confidence at distance 1 and rate 1/10000, an outcome of 4 errors and an outcome of 20 errors return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``probability`` right and wrong at rate 1/10000 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 178,169 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 177,123 machine steps; all six sum to 1,062,528 |

**Correction before the final run.** The C1 row first listed probability
right at rate 1/1000 as a control. That fact was already said in Phase 385
and returns a chain, so the first test run failed on it. The control is
replaced by confidence at distance 0 and rate 1/10000, which is still
unsaid, and the test is rerun.

**What was known before this was written.** An exploratory read of the
planner in Python confirmed the six answered question shapes and their
values at rate 1/10000 and that the six controls return no chain. No
GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two right questions cost 177,123 machine steps each, the two
wrong questions 177,103 each and the two refused questions 177,038 each,
so the largest is 177,123 and all six sum to 1,062,528. A lie at the last
step is refused at step 1 in all six. With the gate on and off the six
answers are identical. The six outside-slice questions (covering radius,
closure xor, confidence at distance 0 and rate 1/10000, confidence at
distance 1 and rate 1/10000, an outcome of 4 errors, an outcome of 20
errors) return no chain. Two facts in one program (right and wrong at rate
1/10000) walk the census once with one ``CALL :GOLAY``, cost 178,169
machine steps and give the two declared fractions.
``test_typed_probability_ten_thousandth.py`` 5 passed in 176.47 s.

**Not claimed.** The ``confidence`` fact at rate 1/10000, the probability
at other rates and the other substrate facts (covering radius, outcome for
the even weights 4 and 20, closure xor) stay unsaid, as do factorise above
10^9 and the plan search. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 387).*

### 7.32 The ``confidence`` substrate fact at rate 1/10000 for distances 0..3, said as GLM-BAT (Phase 388)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that a unique decoding at distance d (0..3) is the codeword sent
when each bit flips independently at rate 1/10000. The other substrate
facts (covering radius, outcome for the even weights 4 and 20, closure
xor, probability and confidence at other rates and distances) stay unsaid.

**The rule, worked out from the definition.** At rate ``p = 1/10000`` and
``q = 9999/10000`` the received word's coset holds every error that could
have produced it, and the decoded codeword is right exactly when the error
was the coset leader of weight d. Under the uniform prior the posterior is
``p^d q^(24-d)`` over the coset's weight enumerator ``A_w(d)``:

* ``p^d q^(24-d) / sum_w A_w(d) p^w q^(24-w) =
  9999^(24-d) / sum_w A_w(d) 9999^(24-w)``, as the common factor
  ``10000^24`` cancels.
* The four coset weight enumerators (weights and counts) are: d = 0:
  0:1, 8:759, 12:2576, 16:759, 24:1; d = 1: 1:1, 7:253, 9:506, 11:1288,
  13:1288, 15:506, 17:253, 23:1; d = 2: 2:1, 6:77, 8:352, 10:946,
  12:1344, 14:946, 16:352, 18:77, 22:1; d = 3: 3:1, 5:21, 7:168, 9:640,
  11:1218, 13:1218, 15:640, 17:168, 19:21, 21:1. Each sums to 4096.
* Reducing each fraction by its greatest common divisor gives the four
  exact values: d = 0
  ``997602757977062175094561396953402692100641263906405211252569543639094591749706257976027599760001/997602757977062175094561396960980557204392247527845282883993857255333599976001523740261908484096``
  (gcd 1), d = 1
  ``9978023084607312367345959487972026446575463265962611975294634610366673148460023099780001/9978023084607312367348485443057139314239015050019587082603494816121614561303756349444096``
  (gcd 9999), d = 2
  ``99800189886048434499875224925953205847392052596224838758449648448860018999800001/99800189886049203268833944619023634573065166340357455396057993637907660390404096``
  (gcd 99980001) and d = 3
  ``998201529184305914338560818037531384375481778563143230599184015299820001/998201738848574573272692765834741943120887332987759170117647974031364096``
  (gcd 999700029999).

The machine walks the Golay census and counts the coset weights
``YC<d>W<w>`` of the fixed weight-d error word for the chosen distance
(Phase 378). It checks the census count 4096, the minimum weight 8, that
the distance lies in 0..3 and within ``(YNMIN - 1) / 2``, and that the coset
counters sum to 4096. It computes the numerator ``9999^(24-d)`` and the
denominator ``sum_w A_w(d) 9999^(24-w)`` with one running power of 9999
over the weights 24 down to 0, divides both by the gcd and writes the exact
fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (d, 1, 10000)`` with the distance d in
  0..3 and the rate 1/10000 as numerator 1 and denominator 10000.
* ``_substrate_chain`` accepts ``confidence`` with two plan arguments (the
  distance and the rate) when the distance is 0..3 and the rate is exactly
  1/2, 1/4, 1/10, 1/100, 1/1000 or 1/10000; the step detail carries the
  distance, numerator and denominator as three arguments; the other rates
  and the other facts outside the slice still return ``None``.
* The machine walks the census once, counts the coset weights, checks them
  and writes the reduced fraction. A wrong claim gives a drift at that
  step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the coset weight
  counters already exist from Phase 378 and are written only when a rule
  reads them, so existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip rate of 1/10000``
(answer d0 above),
``how likely is a golay decoding at distance 1 to be right at a bit-flip rate of 1/10000``
(answer d1 above),
``how sure is a golay decoding at distance 2 at a bit-flip rate of 1/10000``
(answer d2 above),
``how sure is a golay decoding at distance 3 to be right at a bit-flip rate of 1/10000``
(answer d3 above),
``how confident is a golay decoding at distance 0 at a bit-flip rate of 1/10000``
(answer d0 above) and
``how confident is a golay decoding at distance 1 to be right at a bit-flip rate of 1/10000``
(answer d1 above).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four declared fractions) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | covering radius, closure xor, probability right at rate 1/5, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/5 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``confidence`` at distances 0 and 1 at rate 1/10000 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values equal to their declared fractions, 189,481 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 180,799 machine steps; all six sum to 998,414 |

**What was known before this was written.** An exploratory read of the
planner and the coset weight enumerators in Python confirmed the six
question shapes, the planner's four values at rate 1/10000, the four coset
weight enumerators (each sums to 4096), and that the six controls return
no chain. No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; each value equals the plan's own value and the declared
fraction. The two distance-0 questions cost 151,999 machine steps each,
the two distance-1 questions 168,485 each, the distance-2 question 176,647
and the distance-3 question 180,799, so the largest is 180,799 and all six
sum to 998,414. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The six
outside-slice questions (covering radius, closure xor, probability right at
rate 1/5, an outcome of 4 errors, an outcome of 20 errors and confidence
at distance 1 and rate 1/5) return no chain. Two facts in one program
(distances 0 and 1 at rate 1/10000) walk the census once with one
``CALL :GOLAY``, cost 189,481 machine steps and give the two declared
fractions. ``test_typed_confidence_ten_thousandth.py`` 5 passed in
165.48 s.

**Not claimed.** The confidence and probability at other rates and
distances and the other substrate facts (covering radius, outcome for the
even weights 4 and 20, closure xor) stay unsaid, as do factorise above
10^9 and the plan search. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

*Last altered 19 December 2026 (Phase 388).*

### 7.33 The ``covering-radius`` substrate fact, said as GLM-BAT (Phase 389)

**What is said now (pre-registered before code).** The ``covering-radius``
substrate fact (the covering radius of the extended binary Golay code) is
read as a chain and run by the batch machine in its reading mode
(``reasoning/typed_ladder.py``). The other substrate facts (outcome for
the even weights 4 and 20, closure xor, probability and confidence at
other rates and distances) stay unsaid.

**The rule, worked out from the definition.** The covering radius is the
least r such that every 24-bit word lies within distance r of a codeword,
that is, the heaviest coset leader over all cosets of the code:

* The code has 4096 codewords (the census) and 2^24 = 16,777,216 words,
  so it has 2^24 / 4096 = 4096 cosets.
* Radius at least 4: the fixed weight-4 word e4 (bits 0..3) has 6 codewords
  at distance 4 from it (the ``near4`` counter, YND4 = 6). No codeword lies
  closer: a codeword at distance 0..3 from e4 would give a nonzero Golay
  word of weight at most 7, and the least nonzero weight is 8 (YNMIN = 8).
  So e4 is a coset leader of weight 4.
* Radius at most 4: the cosets with a leader of weight 0..3 are represented
  by the words of weight at most 3. Two such words differ in weight at most
  6, less than the minimum weight 8, so they lie in different cosets; their
  number is C(24,0)+C(24,1)+C(24,2)+C(24,3) = 2325. Each coset whose leader
  has weight 4 holds 6 weight-4 words (YF4W4 = 6 for e4's coset, and by the
  4-transitive symmetry of the extended Golay code every 4-set gives the
  same count). The weight-4 words number C(24,4) = 10626, so the weight-4
  cosets number 10626 / 6 = 1771. Then 2325 + 1771 = 4096 is the total
  number of cosets, so every coset has a leader of weight at most 4.
* Therefore the covering radius is 4.

The machine walks the Golay census once with the minimum-weight and
weight-4 coset counters. It checks the census count 4096 and the least
nonzero weight 8, that the fixed weight-4 word's coset holds 6 weight-4
words (the six codewords at distance 4) and 4096 words in all. It computes 2^24 by 24 doublings, divides by the codeword
count to get the 4096 cosets, sums C(24,k) for k = 0..3 by the binomial
recurrence to get 2325, divides C(24,4) = 10626 by 6 to get the 1771
weight-4 cosets, and checks that the two counts sum to the coset count.
Then it writes 4. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text ``4`` as its
  claim and ``kind = substrate``, ``fact = covering-radius``, ``args = ()``.
* ``_substrate_chain`` accepts ``covering-radius`` with no argument, as it
  accepts ``min-distance``; the facts outside the slice still return
  ``None``.
* A wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  counters already exist (Phases 364 and 379) and are written only when a
  rule reads them, so existing programs are unchanged.

**The declared six questions.**
``what is the covering radius of the golay code``,
``what is the covering radius of the binary golay code``,
``what is the covering radius of the extended golay code``,
``what is the covering radius of the 24-bit golay code``,
``what is the covering radius of golay code`` and
``what is the covering radius of binary golay code``, each with answer ``4``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (4) | **met**: 6 of 6 admitted, last step value equals the plan value in all six |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | closure xor, probability right at rate 1/5, probability wrong at rate 1/5, confidence at distance 1 and rate 1/5, an outcome of 4 errors and an outcome of 20 errors return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``covering-radius`` and ``min-distance`` in one program: one ``CALL :GOLAY``, both steps computed and admitted, values 4 and 8 | **met**: one ``CALL :GOLAY``, both steps computed and admitted, values 4 and 8, 176,208 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 176,201 machine steps; all six sum to 1,057,206 |

**What was known before this was written.** An exploratory read of the
planner in Python confirmed the eight answered wordings of the covering
radius question and the answer 4, and that covering radius returned no
chain before this phase. No GLM-BAT program was run before this
declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. The first
test run failed only on the test's own C2 assertion: it read a ``chain``
key that ``check_chain`` does not return, while the two-step program was
admitted with both steps computed (176,208 machine steps after the review
below). The test now reads the two values from the run's output files;
nothing in the program changed. All six declared questions are admitted
with one certificate step computed and no carried step, value 4, and each
costs 176,201 machine steps, so the largest is 176,201 and all six sum to
1,057,206. A lie at the last step is refused at step 1 in all six. With
the gate on and off the six answers are identical. The six outside-slice
questions (closure xor, probability right at rate 1/5, probability wrong
at rate 1/5, confidence at distance 1 and rate 1/5, an outcome of 4
errors, an outcome of 20 errors) return no chain. Two facts in one
program (``covering-radius`` and ``min-distance``) walk the census once
with one ``CALL :GOLAY``, cost 176,208 machine steps and write 4 and 8.
``test_typed_covering_radius.py`` 5 passed in 176.40 s.

**Review (19 December 2026).** Fresh-eyes review found one redundancy: the
near count YND4 and the weight-4 coset count YF4W4 increment under the
same condition and always agree, so the generated program asked for and
checked both. The near-count request and its check are removed; the
program now reads only the shared weight-4 coset counters and checks
YF4W4 = 6, the coset weight sum 4096, the 4096 coset count, the exact
division C(24,4)/6 = 1771 and the sum 2325 + 1771 = 4096 before it writes
4. The weight-4 coset count is exact: two weight-4 words in one coset
differ by a codeword of weight 8 and are therefore disjoint, so a coset
holds at most six of them, and the 10626 weight-4 words fill the 1771
weight-4 cosets exactly. The six declared questions and the six controls
are as declared; the re-read costs 176,201 machine steps each (all six
sum to 1,057,206) and the two-step program 176,208; the stored run counts
are updated, and the 5 tests pass in 176.40 s. The commit is amended and
pushed.

**Not claimed.** The other substrate facts (outcome for the even weights
4 and 20, closure xor, probability and confidence at other rates and
distances) stay unsaid, as do factorise above 10^9 and the plan search.
No held check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 19 December 2026 (Phase 389).*

### 7.34 The ``outcome`` substrate fact for the even weights 4 and 20, said as GLM-BAT (Phase 390)

**What is said now (pre-registered before code).** The ``outcome`` substrate
fact is read as a chain and run by the batch machine in its reading mode
(``reasoning/typed_ladder.py``) for the even error weights 4 and 20: the
answer is ``refused`` for each. The other substrate facts (closure xor,
probability and confidence at other rates and distances) stay unsaid.

**The rule, worked out from the definition.** Complete decoding returns the
nearest codeword, or refuses when several codewords tie at the least
distance.

* Every weight-4 error word e has distance 4 to the zero codeword. No
  codeword lies within distance 3 of e: otherwise e XOR c would be a
  nonzero Golay word of weight at most 7, and the least nonzero weight is 8
  (YNMIN = 8). So the nearest distance of e is 4.
* The cosets with a leader of weight at most 3 are represented by the words
  of weight at most 3; two such words differ in weight at most 6, so they
  lie in different cosets (YNMIN = 8), and there are
  C(24,0)+...+C(24,3) = 2325 of them. The code has 4096 codewords and
  2^24 = 16,777,216 words, so 4096 cosets, leaving 4096 - 2325 = 1771
  cosets with no word of weight at most 3.
* Two weight-4 words in one coset differ by a nonzero codeword of weight
  at most 8, hence exactly 8 (YNMIN = 8), so they are disjoint 4-sets. In
  24 coordinates a coset holds at most 6 pairwise disjoint 4-sets. The
  fixed weight-4 word e4 has 6 weight-4 words in its coset (the counter
  YF4W4 = 6, the same as its six codewords at distance 4). The 10626
  weight-4 words C(24,4) lie in the 1771 cosets above, and
  1771 * 6 = 10626, so each of those 1771 cosets holds exactly 6 weight-4
  words.
* Hence every weight-4 error word lies in a coset with exactly 6 weight-4
  words. For a word y in such a coset, the weight-4 coset words are the
  words y XOR c with weight 4, one for each codeword c at distance 4 from
  y; the least weight in the coset is 4, so y has exactly 6 nearest
  codewords at distance 4. Complete decoding refuses the six-way tie.
* Weight 20: the all-ones word is a codeword (the weight-24 counter
  YNW24 = 1). Adding it flips all 24 bits and maps a weight-20 error word
  to a weight-4 word; adding a codeword keeps the coset. So every
  weight-20 error word lies in the same coset as a weight-4 word, and by
  the argument above it has exactly 6 nearest codewords at distance 4:
  complete decoding refuses the six-way tie. (Equivalently, the map
  y -> y XOR 1 is a bijection from the C(24,20) = 10626 weight-20 errors
  to the 10626 weight-4 words, and distance to a codeword is preserved.)

The machine walks the Golay census once with the minimum-weight and
weight-4 coset counters (and the weight-24 counter for weight 20). It
checks the census count 4096, the least nonzero weight 8, that the fixed
weight-4 coset holds 6 weight-4 words and 4096 words in all, and for
weight 20 that the all-ones codeword is the only word of weight 24 and
that 24 - 20 = 4. It computes 2^24 by 24 doublings, divides by the
codeword count for the 4096 cosets, sums C(24,k) for k = 0..3 to get 2325
and C(24,4) = 10626, divides by 6 for the 1771 weight-4 cosets, checks the
division is exact and that 2325 + 1771 = 4096. Then it writes ``refused``.
It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text ``refused`` as
  its claim and ``kind = substrate``, ``fact = outcome``, ``args = (k,)``
  with ``k`` equal to 4 or 20.
* ``_substrate_chain`` accepts ``outcome`` at every weight 0..24; the other
  substrate facts outside the slice still return ``None``.
* A wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  counters already exist (Phases 364 and 379) and the weight-24 counter
  exists (Phase 365); they are written only when a rule reads them, so
  existing programs are unchanged.

**The declared six questions.**
``what happens when a golay codeword has 4 errors``,
``what happens when a golay codeword has 20 errors``,
``what happens when a golay codeword has 4 bit errors``,
``what happens when a golay code word has 20 bit flips``,
``can the golay decoder correct 4 errors`` and
``can the golay code correct 20 bit errors``, each with answer ``refused``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (refused) | **met**: 6 of 6 admitted, last step value refused equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | closure xor, probability right at rate 1/5, probability wrong at rate 1/5, probability refused at rate 1/5, confidence at distance 1 and rate 1/5, confidence at distance 2 and rate 1/5 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``outcome`` at weights 4 and 20 in one program: one ``CALL :GOLAY``, both steps computed and admitted, both values refused | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values refused, 180,444 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 180,300 machine steps; all six sum to 1,069,503 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question
shapes, the planner's value ``refused`` for the even weights 4 and 20, the
decoder outcomes (weight 4 and weight 20 each have 0 right, 10626
refused, 0 wrong of 10626 = C(24,4) patterns), and that the six controls
return no chain. No GLM-BAT program was run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; the value is ``refused`` for all six and equals the plan's
own value. The three weight-4 questions cost 176,201 machine steps each
and the three weight-20 questions 180,300 each, so the largest is 180,300
and all six sum to 1,069,503. A lie at the last step is refused at step 1
in all six. With the gate on and off the six answers are identical. The
six outside-slice questions (closure xor, probability right, wrong and
refused at rate 1/5, confidence at distance 1 and rate 1/5, confidence at
distance 2 and rate 1/5) return no chain. Two facts in one program
(``outcome`` at weights 4 and 20) walk the census once with one
``CALL :GOLAY``, cost 180,444 machine steps and give the values
``refused`` and ``refused``. ``test_typed_outcome_even_refused.py``
5 passed in 185.31 s.

**Not claimed.** The other substrate facts (closure xor, probability and
confidence at other rates and distances) stay unsaid, as do factorise
above 10^9 and the plan search. No held check ran; no stored measurement
was written or retaken; no Lean verification is claimed.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the six questions or the generated program, and no redundant
program line. The outcome branch checks the census count 4096, the minimum
weight 8, the six weight-4 words in the fixed weight-4 coset and the coset
word count 4096, the weight-24 codeword and 24 - 20 = 4 for weight 20,
then computes 2^24, the 4096 cosets, 2325 + 1771 = 4096 and the exact
division C(24,4)/6 = 1771, and writes ``refused``. The docs counts agree
with the test: the weight-4 programs cost 176,201 machine steps each, the
weight-20 programs 180,300 each, the largest is 180,300, the six sum to
1,069,503 and the two-step program costs 180,444. The re-read focused test
passes (5 passed in 185.87 s); the commit is amended and pushed.

*Last altered 19 December 2026 (Phase 390 review).*

### 7.35 The ``closure`` substrate fact for XOR, said as GLM-BAT (Phase 391)

**What is said now (pre-registered before code).** One more slice of the
substrate facts is read as a chain and run by the batch machine in its
reading mode (``reasoning/typed_ladder.py``): ``closure`` for the operation
``xor``, which answers ``always``. The other substrate facts (probability
and confidence at other rates and distances) stay unsaid.

**The rule, worked out from the definition.** The Golay code is the row
span of its systematic generator ``G = [I_12 | B]``, written from the
substrate's own parity block ``B``: the machine's census starts at the
zero word, walks the 4096 12-bit messages in Gray-code order and flips one
generator row per step. So every codeword is an XOR of the twelve rows
(the zero word is the empty XOR), and all 2^12 = 4096 XOR combinations
occur:

* 1 doubled twelve times is 4096 and equals the census count YNALL, the
  number of codewords.
* The XOR of two codewords is the XOR of the symmetric difference of
their row subsets, which is another subset of the twelve rows, so another
codeword. Hence the XOR of two codewords is always a codeword.
* Concrete check of generator rows 0 and 1 from ``B``: row i is the
  identity bit i plus the parity bits where ``B[i]`` has a 1. Their XOR
  has the two identity bits and the parity bits where ``B[0]`` and
  ``B[1]`` differ: six positions (0, 3, 7, 8, 9 and 11), so weight
  2 + 6 = 8, a nonzero codeword weight.

The machine walks the Golay census with the minimum-weight counter. It
checks the census count 4096 and the least nonzero weight 8, builds the
XOR of generator rows 0 and 1 from the parity block (two identity bits
and the six differing parity bits), checks its count is 8, doubles 1
twelve times to get 2^12 = 4096 and checks it equals the census count, so
the 4096 codewords are exactly the XOR combinations of the twelve rows.
Then it writes ``always``. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text ``always`` as its
  claim and ``kind = substrate``, ``fact = closure``, ``args = ("xor",)``.
* ``_substrate_chain`` accepts ``closure`` with one string argument in
  ``xor``, ``and`` or ``or``; the other substrate facts outside the slice
  still return ``None``.
* The machine builds the XOR bits from the parity block, checks the
  weight and the 2^12 count against the census and writes ``always``. A
  wrong claim gives a drift at that step; the gate refuses it.
* ``typed_ladder.KINDS`` already includes ``substrate``; the census
  already has the optional ``minimum`` counter and the weight-8 count, so
  no new counter is needed and existing programs are unchanged.

**The declared six questions.**
``is the xor of two golay codewords a codeword``,
``is the xor of 2 golay codewords a codeword``,
``Is the xor of two golay codewords a codeword?``,
``is the xor of two Golay codewords a codeword``,
``Is the XOR of 2 golay codewords a codeword?`` and
``is the XOR of 2 Golay codewords a codeword``, each with answer
``always``.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed, no carried | **met**: 6 of 6 admitted, one certificate step computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (always) | **met**: 6 of 6 admitted, last step value always equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all six identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | probability right, wrong and refused at rate 1/5 and confidence at distances 1, 2 and 3 rate 1/5 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | ``closure`` with ``xor`` and ``closure`` with ``and`` in one program: one ``CALL :GOLAY``, both steps computed and admitted, values always and not always | **met**: one ``CALL :GOLAY``, both steps computed and admitted, both values always and not always, 131,086 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: each program 131,071 machine steps; largest 131,071 and all six sum to 786,426 |

**What was known before this was written.** An exploratory read of the
planner and the law absorption in Python confirmed the six question
shapes, the planner's value ``always`` for XOR, that generator rows 0 and
1 of the parity block differ in six positions and so XOR to weight 8, and
that the six controls return no chain. No GLM-BAT program was run before
this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed and no
carried step; the value is ``always`` for all six and equals the plan's
own value. Each question costs 131,071 machine steps, so the largest is
131,071 and all six sum to 786,426. A lie at the last step is refused at
step 1 in all six. With the gate on and off the six answers are identical.
The six outside-slice questions (probability right, wrong and refused at
rate 1/5 and confidence at distances 1, 2 and 3 rate 1/5) return no chain.
Two facts in one program (``closure`` with ``xor`` and ``closure`` with
``and``) walk the census once with one ``CALL :GOLAY``, cost 131,086
machine steps and give the values ``always`` and ``not always``.
``test_typed_closure_xor.py`` 5 passed in 126.13 s.

**Not claimed.** The other substrate facts (probability and confidence at
other rates and distances) stay unsaid, as do factorise above 10^9 and
the plan search. No held check ran; no stored measurement was written or
retaken; no Lean verification is claimed.

**Review (19 December 2026).** Fresh-eyes review found no functional gap in
the rule, the six questions or the generated program, and no redundant
program line. The XOR branch builds the bits where ``B[0]`` and ``B[1]``
differ (six positions), checks the census count 4096 and minimum weight 8,
checks the XOR weight 2 + 6 = 8, doubles 1 twelve times to 2^12 = 4096 and
checks it equals the census count, then writes ``always``. The docs counts
agree with the test: each question costs 131,071 machine steps, the largest
is 131,071, all six sum to 786,426 and the two-step program costs 131,086.
The re-read focused test passes (5 passed in 124.12 s); the commit is
amended and pushed.

*Last altered 19 December 2026 (Phase 391 review).*

### 7.36 The factorise bound raised to 10^12, with Pratt certificates above 10^9 (Phase 392)

**What is said now (pre-registered before code).** The factorise bound rises
from 10^9 to 10^12. An answered ``factorise`` plan with input at most
10^12 is said as a chain, and the machine checks its offered prime factors:
a factor at most 10^9 by trial division as before, and a factor above 10^9
by a Pratt certificate. The prime bound stays at 10^9, so prime questions
above 10^9 stay carried; the other substrate facts and the plan search stay
unsaid.

**The rule, worked out from the definition.**

* The planner's factorise certificate (``reasoning/certificates.py``, trial
division bound 10^6) splits every integer at most 10^12 completely, since
the square root of 10^12 is 10^6. So every answered ``factorise`` plan at
most 10^12 has a product of prime powers equal to n.
* Trial division of a prime p costs about six machine steps per integer from
2 to the square root of p; at 10^9 it costs at most 189,755 steps (the
Phase 366 measurement of ``factorise 999999937``), under the 200,000-step
budget. A prime factor above 10^9 would cost too much by trial division.
* A Pratt certificate (``reasoning/primality_certificate.py``, proved in
``RequestProject/GLM/PrimalityCertificate.lean`` as ``pratt_sound``) is a
chain of entries ``(p_i, a_i, [(q, e), ...])``: every ``p_i >= 2``, the
product of ``q^e`` equals ``p_i - 1``, every ``q`` is certified by an
earlier entry, ``a_i^(p_i - 1) mod p_i = 1`` and
``a_i^((p_i - 1)/q) mod p_i != 1`` for each ``q``. The last entry is the
prime p. By Pratt's theorem p is prime.
* The machine checks each entry in exact integer arithmetic: it multiplies
``q^e`` and compares it with ``p_i - 1``, checks each ``q`` appears among
earlier entries, computes each power by repeated squaring modulo ``p_i``
and tests its value, and checks the last entry is the offered factor.
* If n is at most 10^12, at most one prime factor is above 10^6 (two such
factors would multiply above 10^12). So at most one factor needs a
certificate and all other factors are cheap to check.

**The chain shape.**

* ``_certificate_chain`` accepts a factorise input at most
  ``FACTOR_LIMIT = 10^12`` (one definition in ``reasoning/carried_read.py``).
  For each offered factor p above ``PRIME_LIMIT`` (10^9), it stores a Pratt
  certificate from ``primality_certificate.certify(p)`` in the step detail
  (``proofs``) when the certificate kind is ``pratt``; if no Pratt
  certificate is found, it returns no chain.
* ``carried_read._certificate`` emits the existing trial-division loop for
  a factor p at most 10^9, and Pratt certificate checks for a factor above
  10^9. A missing or wrong proof, or a composite factor, halts the run at
exit 2.
* No new census counters are added; commands outside the slice are
unchanged.

**The declared six questions.** ``factorise 1000000007`` (1000000007^1),
``factorise 2000000014`` (2^1,1000000007^1), ``factorise 10000000019``
(10000000019^1), ``factorise 999999999989`` (999999999989^1),
``factorise 4294967297`` (641^1,6700417^1) and ``factorise
1000000000000`` (2^12,5^12).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, literal read from the question, last certificate step computed, no carried | **met**: 6 of 6 admitted, literal read (step 1), last step (2) computed, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value | **met**: 6 of 6 last step value equals the plan value |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at the last step, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 2, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the plans outside the slice stay unsaid (control) | ``factorise 2199023255552`` (answered, above 10^12), probability right at rate 1/5 and confidence at distance 1 rate 1/5 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all three return ``None`` from both |
| **C2** | a wrong witness is refused (control) | ``factorise 1000000000000`` with offered factors ``((10, 12),)`` halts at exit 2; ``factorise 1000000007`` with the base of the last certificate entry changed to 1 halts at exit 2 | **met**: the composite-factor witness and the changed-base certificate both halted at exit 2, not admitted |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 15,709 machine steps (``factorise 4294967297``); all six sum to 29,891 |

**What was known before this was written.** An exploratory read of the
planner and ``primality_certificate`` in Python confirmed the six question
answers, that ``certificate.factorise`` splits all six inputs, that
``primality_certificate.certify`` returns a Pratt certificate for
1000000007 (9 entries), 10000000019 (12 entries) and 999999999989 (14
entries), and that the three controls return no chain or stay unsaid. No
new GLM-BAT program was written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with the literal read at step 1 and the
certificate step at step 2 computed, no carried step; the values equal the
plan values: 1000000007^1, 2^1,1000000007^1, 10000000019^1,
999999999989^1, 641^1,6700417^1 and 2^12,5^12. The Pratt certificate paths
are cheap: factorise 1000000007 costs 2,807 machine steps (9-entry Pratt
chain), factorise 2000000014 2,821 (same 9-entry chain), factorise
10000000019 3,775 (12 entries) and factorise 999999999989 4,642 (14
entries); factorise 4294967297 costs 15,709 steps by trial division of its
two factors below 10^9 and factorise 1000000000000 costs 137 steps. The
largest program is 15,709 machine steps and all six sum to 29,891. A lie
at the last step is refused at step 2 in all six. With the gate on and off
the six answers are identical. The three controls (factorise
2199023255552, probability right at rate 1/5 and confidence at distance 1
rate 1/5) return no chain. The composite-factor witness and the changed
Pratt base both halt at exit 2. ``test_typed_factorise_above_10_9.py``
5 passed in 6.26 s.

**Not claimed.** The prime bound stays at 10^9: prime questions above 10^9
stay carried. The other substrate facts (probability and confidence at
other rates and distances) and the plan search stay unsaid. The Pratt
check cites ``primality_certificate`` (``pratt_sound``); the generated
machine program is not proved in Lean here. No held check ran; no stored
measurement was written or retaken; no Lean verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap
in the rule, the six questions or the Pratt chain check, and one redundant
program line: the line ``SET /A XQ={q}`` copied each prime q before the
comparisons, and the comparisons now read the literal q. Each program
with a Pratt factor falls by the number of prime bases in its chain:
factorise 1000000007 falls from 2,807 to 2,790 machine steps, factorise
2000000014 from 2,821 to 2,804, factorise 10000000019 from 3,775 to 3,749
and factorise 999999999989 from 4,642 to 4,612; factorise 4294967297
stays 15,709 and factorise 1000000000000 stays 137. The largest program
is 15,709 and all six sum to 29,801. The Pratt check matches
``primality_certificate._check_entry``: p at least 2, the product of q^e
equals p - 1, each q is an earlier certified prime, a^(p-1) mod p = 1,
a^((p-1)/q) mod p != 1, and the last entry equals the factor. The
re-read focused test passes (5 passed in 6.30 s); the commit is amended
and pushed.

*Last altered 20 December 2026 (Phase 392 review).*

### 7.37 The plan search's licence rule said as GLM-BAT (Phase 393)

**What is said now (pre-registered before code).** The typed planner's plan
search -- the rule that answers over the candidate plans it found -- is
said as a GLM-BAT certificate step. The planner offers the search record
(the verdict and the values of the licensed outcomes); the machine checks
the rule over that record and writes the verdict: the agreed value when
every licensed reading agrees, ``ambiguous`` when two licensed readings
disagree, and ``refused`` when plans ran and none was licensed. A record
that breaks the rule halts the run at exit 2. An answered plan of a said
kind keeps its own chain (``plan_chain`` and ``plan_check``); the search
certificate is used for an answered plan of another kind, for an ambiguous
verdict and for a refused verdict. The other substrate facts and prime
above 10^9 stay unsaid.

**The rule, worked out from the definition.**

* ``runtime/semantic_plan.plan_question`` runs every candidate plan and
  calls ``accept``: the verdict is ``answered`` when at least one outcome is
  licensed and every licensed outcome carries the same value (that value is
  the answer); ``ambiguous`` when two licensed outcomes carry different
  values; ``refused`` when plans ran and none is licensed; ``fallthrough``
  when no frame read the question. ``SemanticPlan.lean`` proves the rule
  order-independent (``accept_perm``) and the answer exactly the common
  value (``accept_eq_answered_iff``).
* The machine does not search for a candidate: as with a factorise or
  Bezout witness, the planner offers the record and the machine checks the
  rule over it. A record whose licensed values disagree for an answered
  verdict, whose ambiguous verdict has fewer than two licensed values or no
  two different ones, or whose refused verdict has a licensed value, stops
  the run at exit 2.
* The values are the outcome's own text (``str(o.value)``); a value with a
  character GLM-BAT cannot say (``<>|&%"^``) has no chain.
* No new census counter is added; commands outside the slice are unchanged.

**The chain shape.**

* ``typed_ladder.search_chain(planned)``: for a ``Planned`` whose verdict is
  ``answered``, ``ambiguous`` or ``refused`` and which has a candidate
  outcome, and whose licensed values are sayable, one ``certificate`` step
  with empty inputs and detail ``{"kind": "search", "verdict": ...,
  "candidates": len(outcomes), "licensed": tuple(values)}``. The step's
  value is the plan search's own verdict: the plan's answer value when
  answered, ``ambiguous`` or ``refused`` otherwise.
* ``typed_ladder.search_check(planned)``: the machine's verdict, the reading
  mode of ``planner_ladder.check_chain`` as in ``plan_check``: admitted only
  when every step is read or computed, no step is carried, and the last
  step is computed.
* ``carried_read._certificate`` branch ``kind == "search"``: for
  ``answered`` it checks there is at least one licensed value, writes the
  first to ``S<k>`` and checks every other equals it; for ``ambiguous`` it
  checks at least two licensed values and at least one differing pair of
  them, and writes ``ambiguous``; for ``refused`` it checks there is no
  licensed value and writes ``refused``.
* ``runtime/semantic_plan.ask_planned``: with ``typed_ladder.ON`` the search
  certificate gates an answered plan whose ``plan_check`` is ``None``, an
  ambiguous verdict and a refused verdict; a not-admitted result is refused
  as ``MACHINE_DRIFT`` and the payload carries the machine summary.

**The declared six questions** (from the typed planner's six declared
sets): ``does energy have the same dimensions as torque?`` (stress;
ambiguous, two licensed readings ``False`` and ``True``), ``what is 7
divided by 0?`` (adversarial; refused), ``is 3/2 prime?`` (adversarial;
refused), ``convert 3 metres to kilograms`` (adversarial; refused), ``what
is the atomic weight of carbon?`` (probe-canonical; answered, one licensed
value ``12011/1000 (= 12.011)``, a ``field`` plan) and ``describe
speed_of_light`` (probe-canonical; answered, one licensed value
``describe=speed_of_light``, a ``describe`` plan).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan search's own verdict | 6 of 6 admitted and last step value equals the plan value (the agreed value when answered, ``ambiguous`` or ``refused`` otherwise) | **met**: 6 of 6 last step values are ``ambiguous``, ``refused``, ``refused``, ``refused``, ``12011/1000 (= 12.011)`` and ``describe=speed_of_light`` |
| **T3** | a lie at the last step of each said question is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the questions outside the slice stay unsaid (control) | ``why is the sky blue?`` (fallthrough, no candidate plan) and ``what does velocity mean?`` (licensed value with ``^``, not sayable) return ``None`` from ``search_chain`` and ``search_check``; ``factorise 2199023255552`` and probability right at rate 1/5 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: the fallthrough and the unsayable value return ``None`` from both; factorise 2199023255552 and probability right at rate 1/5 return ``None`` from both plan checks |
| **C2** | a wrong record is refused (control) | the ambiguous question with only one licensed value, the answered question with two different licensed values, and the refused question with one licensed value each halt at exit 2 | **met**: all three wrong records halted at exit 2, not admitted |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: largest program 9 machine steps (the ambiguous question); all six sum to 39 |

**What was known before this was written.** An exploratory read of the
typed planner over its six declared sets in Python confirmed the six
verdicts and the licensed values: 169 answered, 6 refused and 1 ambiguous
among the 176 questions with a candidate plan; the ambiguous question is
``does energy have the same dimensions as torque?`` (``verify`` gives
``False`` and ``verify-si7``/``same-field`` gives ``True``); the two
answered questions of the slice have the values above. No new GLM-BAT
program was written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step: the ambiguous question (9 machine steps), the
three refused questions (6 each) and the answered ``what is the atomic
weight of carbon?`` (6) and ``describe speed_of_light`` (6); the largest
program is 9 machine steps and all six sum to 39. The machine writes the
plan search's own verdict: ``ambiguous``, three ``refused``, and the
agreed values ``12011/1000 (= 12.011)`` and ``describe=speed_of_light``.
A lie at the last step is refused at step 1 in all six. With the gate on
and off the six answers are identical. ``why is the sky blue?`` (no
candidate plan) and ``what does velocity mean?`` (licensed value with
``^``) return no search chain; ``factorise 2199023255552`` and
probability right at rate 1/5 return no plan chain. The three wrong
records halt at exit 2. ``test_typed_plan_search.py`` 5 passed in 10.20 s.

**Not claimed.** The offered search record (the verdict and the licensed
values) is the planner's witness, as the factorisation is a factorise
certificate's witness: the machine checks the licence rule over the
record, not the truth of the reading behind the chosen plan (that is the
plan's own chain or the session's field gate where one exists). The other
substrate facts (probability and confidence at other rates and distances)
and prime above 10^9 stay unsaid. The rule is proved in
``RequestProject/GLM/SemanticPlan.lean`` (``accept_eq_answered_iff``,
``disagreement_is_ambiguous``); the generated machine program is not
proved in Lean here. No held check ran; no stored measurement was written
or retaken; no Lean verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap
in the rule, the six questions or the gates. It removed the temporary W
variables from the search certificate: for an answered verdict the machine
writes the first licensed value to ``S<k>`` and compares every other
licensed value with it; for an ambiguous verdict it compares the pairs of
literal licensed values. The six programs fall from 11, 6, 6, 6, 7 and 7
to 9, 6, 6, 6, 6 and 6 machine steps; the largest is 9 and all six sum to
39. The verdicts, the last-step lie refused at step 1 and the three wrong
records halted at exit 2 are unchanged; the re-read focused test passes
(5 passed in 10.20 s); the commit is amended and pushed.

*Last altered 20 December 2026 (Phase 393 review).*

### 7.38 The ``probability`` substrate fact at rate 1/5 for right, wrong and refused, said as GLM-BAT (Phase 394)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/5. The other rates and the other
substrate facts stay unsaid, and the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 1/5`` and
``q = 4/5`` an error word of weight k has probability ``p^k q^(24-k) =
4^(24-k) / 5^24``, so the common denominator is ``5^24 = 59604644775390625``
and an error word of weight w has weight ``4^(24-w)`` in the numerator.
Under complete decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 1 + 24 + 276 +
  2024 = 2325`` such error words, so the right numerator is
  ``sum_{k=0..3} C(24,k) * 4^(24-k) = 15727414323707904``. It shares no
  factor with ``5^24``, so the fraction is
  ``15727414323707904/59604644775390625``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. By the
  code's symmetry all 1771 have the weight enumerator of the coset of the
  fixed weight-4 leader ``e4`` (bits 0..3 set): 6, 64, 360, 960, 1316,
  960, 360, 64 and 6 words at weights 4, 6, 8, 10, 12, 14, 16, 18 and 20.
  The refused numerator is ``1771 * sum_w enum[w] * 4^(24-w) =
  22707960082694656``. It shares no factor with ``5^24``, so the reduced
  fraction is ``22707960082694656/59604644775390625``.
* Every other error word is wrong: ``5^24 - 15727414323707904 -
  22707960082694656 = 21169270368988065``. Its greatest common divisor
  with ``5^24`` is 5, so the fraction is
  ``4233854073797613/11920928955078125``.

The machine walks the Golay census over the 4095 nonzero codewords with
the weight-4 coset counters ``YF4W<w>`` of Phase 379. It checks the census
count 4096, the minimum weight 8, that the weight-4 coset has 6 words at
weight 4, and that the coset counters sum to 4096. It computes 5^24 and
4^24 by one loop and the binomial coefficients C(24,k) for k = 0..3 by a
loop with a running power of 4 that divides by 4 each step; the weighted
sum is the right numerator, and C(24,4) = 10626 divided by 6 gives 1771,
which it checks equals 4096 minus the 2325 unique-leader cosets. It
computes the refused numerator as 1771 times the weight-4 coset sum with
weights 4^(24-w), sets wrong to ``5^24`` minus the right and refused
numerators, divides both numerator and denominator by the gcd and writes
the exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 5)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/5 as numerator 1 and
  denominator 5.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome and the rate) when the outcome is ``right``, ``wrong`` or
  ``refused`` and the rate is exactly 0, 1, 1/4, 1/5, 1/2, 1/10, 1/100,
  1/1000 or 1/10000; the step detail carries the outcome and the rate's
  numerator and denominator as three arguments; the other rates and the
  other facts outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-1/5 branch: the census walk,
the two loops and the gcd reduction as for the other rates.
* The census gains no new counter (the weight-4 coset counters are shared
  by the rates); existing programs are unchanged.

**The declared six questions.**
``what is the probability that the golay decoder is right at a bit-flip
rate of 1/5`` (right), ``what is the probability that the golay decoder is
wrong at a bit-flip rate of 1/5`` (wrong), ``what is the probability that
the golay decoder refuses at a bit-flip rate of 1/5`` (refused), ``what is
the probability that the golay decoder is right with a bit-flip rate of
1/5`` (right), ``what is the probability that the golay decoder is wrong
at a bit flip rate of 1/5`` (wrong) and ``what is the probability that the
golay decoder refuses at a bit-flip rate of 20 percent`` (refused).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three exact fractions) | **met**: 6 of 6 last step values are 15727414323707904/59604644775390625, 4233854073797613/11920928955078125 and 22707960082694656/59604644775390625 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1, 2 and 3 at rate 1/5, and probability wrong and refused at rate 1/3, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | right and wrong at rate 1/5 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 176,819 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: right programs 176,433 machine steps each and wrong and refused programs 176,443 each; largest 176,443 and all six sum to 1,058,638 |

**What was known before this was written.** An exploratory read in Python
confirmed the three exact fractions (right ``15727414323707904/59604644775390625``,
wrong ``4233854073797613/11920928955078125`` and refused
``22707960082694656/59604644775390625``), that the typed planner answers
all six declared wordings with the ``probability`` substrate plan at rate
1/5, and that the six controls (the still-unsaid ``confidence`` fact at
rate 1/5 and the still-unsaid outcomes at rate 1/3) return ``None`` from
``plan_check``. No new GLM-BAT program was written or run before this
declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the three exact fractions: right
``15727414323707904/59604644775390625``, wrong
``4233854073797613/11920928955078125`` and refused
``22707960082694656/59604644775390625``. Right programs cost 176,433
machine steps each and wrong and refused programs 176,443 each; the
largest program is 176,443 machine steps and all six sum to 1,058,638. A
lie at the last step is refused at step 1 in all six. With the gate on
and off the six answers are identical. The six controls (confidence at
distances 0..3 at rate 1/5, and probability wrong and refused at rate
1/3) return no chain. Right and wrong at rate 1/5 in one program walk the
census once at 176,819 machine steps. ``test_typed_probability_fifth.py``
5 passed in 176.94 s.

**Not claimed.** The other rates of ``probability`` and ``confidence``
(including ``confidence`` at rate 1/5) and the other substrate facts stay
unsaid, and the prime bound stays at 10^9. The generated machine program
is not proved in Lean here. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap.
The rate-1/5 branch matches the rule: the common denominator is the
product of 24 fives (5^24), each word of weight w weighs 4^(24-w), the
right numerator is the sum for k = 0..3 of C(24,k) times 4^(24-k), the
refused numerator is 1771 times the coset sum weighted by 4^(24-w), and
wrong is the rest; the gcd reduction is the same as in the other
branches. The recorded counts agree (right programs 176,433 machine steps
each, wrong and refused programs 176,443 each, largest 176,443, all six
sum to 1,058,638, C2 176,819). One extra space in the `carried_read`
module docstring is removed; no program line changes. The re-read focused
test passes (5 passed in 181.78 s); `brief --check`, `dates` and
`git diff --check` pass. The local commit is amended and pushed.

### 7.39 The ``confidence`` substrate fact at rate 1/5 for distances 0..3, said as GLM-BAT (Phase 395)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the nearest Golay codeword at distance 0, 1, 2 or 3 is the
sent codeword when each bit flips independently at rate 1/5. The other
rates, the other distances and the other substrate facts stay unsaid, and
the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 1/5`` and
``q = 4/5`` an error word of weight k has probability ``p^k q^(24-k) =
4^(24-k) / 5^24``. Given a received word at distance d (0..3) from one
codeword, the error words that could have been sent are the 4096 words of
the coset of the weight-d error word; a word of weight w in that coset
has probability proportional to ``4^(24-w)``. The posterior chance that
the nearest codeword is the sent codeword is
``4^(24-d) / sum_w count_d(w) * 4^(24-w)``, where ``count_d(w)`` counts the
words of weight w in that coset. The coset counters of the four
enumerators (each sums to 4096):

* d = 0: weights 0, 8, 12, 16, 24 with counts 1, 759, 2576, 759, 1. The
  numerator is ``4^24 = 281474976710656`` and the denominator is
  ``284778124738561``; the gcd is 1, so the fraction is
  ``281474976710656/284778124738561``.
* d = 1: weights 1, 7, 9, 11, 13, 15, 17, 23 with counts 1, 253, 506,
  1288, 1288, 506, 253, 1. The numerator is ``4^23 = 70368744177664`` and
  the denominator is ``75350539714564``; the gcd is 4, so the fraction is
  ``17592186044416/18837634928641``.
* d = 2: weights 2, 6, 8, 10, 12, 14, 16, 18, 22 with counts 1, 77, 352,
  946, 1344, 946, 352, 77, 1. The numerator is ``4^22 = 17592186044416``
  and the denominator is ``24672918097936``; the gcd is 16, so the
  fraction is ``1099511627776/1542057381121``.
* d = 3: weights 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 with counts 1, 21,
  168, 640, 1218, 1218, 640, 168, 21, 1. The numerator is
  ``4^21 = 4398046511104`` and the denominator is ``13830913152064``; the
  gcd is 64, so the fraction is ``68719476736/216108018001``.

The machine walks the Golay census with the confidence coset counters
``YC<d>W<w>`` of Phase 378. It checks the census count 4096, the minimum
weight 8, that the distance is at most 3 (the covering radius), and that
the coset counters sum to 4096. It walks the weights 24 down to 0 with a
running power of 4 (dividing by 4 each step from ``4^24``), adds
``count(w) * 4^(24-w)`` to the denominator, records the numerator at
w = d, divides both by the gcd and writes the exact fraction. It does not
copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (dist, 1, 5)`` with the distance 0..3
  and the rate 1/5 as numerator 1 and denominator 5.
* ``_substrate_chain`` accepts ``confidence`` with a distance 0..3 and a
  rate of exactly 1/2, 1/4, 1/5, 1/10, 1/100, 1/1000 or 1/10000; the step
  detail carries the distance and the rate's numerator and denominator as
  three arguments; the other rates and the other facts outside the slice
  still return ``None``.
* ``carried_read._certificate`` adds the rate-1/5 branch: the census walk,
  the weight loop and the gcd reduction as for the other rates.
* The census gains no new counter (the confidence coset counters are
  shared by the rates); existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip
rate of 1/5`` (d = 0), ``how likely is a golay decoding at distance 1 to
be right at a bit-flip rate of 1/5`` (d = 1), ``how sure is a golay
decoding at distance 2 at a bit-flip rate of 1/5`` (d = 2), ``how likely
is a golay decoding at distance 3 with a bit-flip rate of 1/5`` (d = 3),
``how confident is a golay decoding at distance 0 at a bit-flip rate of
1/5`` (d = 0) and ``how confident is a golay decoding at distance 1 to be
right at a bit-flip rate of 20 percent`` (d = 1).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four exact fractions) | **met**: 6 of 6 last step values are 281474976710656/284778124738561, 17592186044416/18837634928641, 1099511627776/1542057381121 and 68719476736/216108018001 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | probability right, wrong and refused at rate 1/3, and confidence at distances 0, 1 and 2 at rate 1/3, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | distances 0 and 1 at rate 1/5 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 188,676 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 151,644 (distance 0), 168,035 (distance 1), 176,247 (distance 2) and 180,339 (distance 3); largest 180,339 and all six sum to 995,944 |

**What was known before this was written.** An exploratory read in Python
confirmed the four exact fractions (d = 0 ``281474976710656/284778124738561``,

d = 1 ``17592186044416/18837634928641``, d = 2
``1099511627776/1542057381121`` and d = 3
``68719476736/216108018001``), that the typed planner answers all six
declared wordings with the ``confidence`` substrate plan at rate 1/5, and
that the six controls (the still-unsaid probability outcomes and
confidence at rate 1/3) are answered as substrate facts. No new GLM-BAT
program was written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the four exact fractions: d = 0
``281474976710656/284778124738561``, d = 1
``17592186044416/18837634928641``, d = 2
``1099511627776/1542057381121`` and d = 3 ``68719476736/216108018001``.
Programs cost 151,644 machine steps at distance 0, 168,035 at distance 1,
176,247 at distance 2 and 180,339 at distance 3; the largest is 180,339
and all six sum to 995,944. A lie at the last step is refused at step 1
in all six. With the gate on and off the six answers are identical. The
six controls (probability right/wrong/refused at rate 1/3 and confidence
at distances 0..2 at rate 1/3) return no chain. Distances 0 and 1 at rate
1/5 in one program walk the census once at 188,676 machine steps.
``test_typed_confidence_fifth.py`` 5 passed in 160.78 s.

**Not claimed.** The other rates of ``confidence`` and ``probability``
and the other substrate facts stay unsaid, and the prime bound stays at
10^9. The generated machine program is not proved in Lean here. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap.
The rate-1/5 branch matches the rule: the posterior is 4^(24-d) over the
coset weight sum of 4^(24-w), run from weight 24 down to 0 with one
running power of 4, the numerator is recorded at w = d, both parts are
divided by the gcd, and the census count 4096, minimum weight 8, distance
bound and coset counter sum 4096 are checked. The four exact fractions
and the recorded counts agree (programs 151,644, 168,035, 176,247,
180,339, 151,644 and 168,035, largest 180,339, all six sum to 995,944, C2
188,676). One documentation gap is fixed: the `typed_ladder` module
docstring now names rate 1/5 in the `probability` and `confidence` rate
lists it gives; no program line changes. The re-read focused test passes
(5 passed in 124.85 s); `brief --check`, `dates` and `git diff --check`
pass. The local commit is amended and pushed. No held check ran; no
stored measurement was retaken; no Lean verification is claimed.

*Last altered 20 December 2026 (Phase 395).*

### 7.40 The ``probability`` substrate fact at rate 1/3 for right, wrong and refused, said as GLM-BAT (Phase 396)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that complete Golay decoding is right, wrong or refuses when each
bit flips independently at rate 1/3. The other rates and the other
substrate facts stay unsaid, and the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 1/3`` and
``q = 2/3`` an error word of weight k has probability ``p^k q^(24-k) =
2^(24-k) / 3^24``, so the common denominator is ``3^24 = 282429536481``
and an error word of weight w has weight ``2^(24-w)`` in the numerator.
Under complete decoding:

* An error of weight k at most 3 is the unique leader of its coset, so
  decoding is right. There are ``sum_{k=0..3} C(24,k) = 1 + 24 + 276 +
  2024 = 2325`` such error words, so the right numerator is
  ``sum_{k=0..3} C(24,k) * 2^(24-k) = 5620367360``. It shares no factor
  with ``3^24``, so the fraction is ``5620367360/282429536481``.
* The remaining ``4096 - 2325 = 1771`` cosets have a weight-4 leader and
  six nearest codewords; decoding refuses every error word in them. By the
  code's symmetry all 1771 have the weight enumerator of the coset of the
  fixed weight-4 leader ``e4`` (bits 0..3 set): 6, 64, 360, 960, 1316,
  960, 360, 64 and 6 words at weights 4, 6, 8, 10, 12, 14, 16, 18 and 20.
  The coset sum with weights ``2^(24-w)`` is ``68860000``, so the refused
  numerator is ``1771 * 68860000 = 121951060000``. It shares no factor with
  ``3^24``, so the reduced fraction is
  ``121951060000/282429536481``.
* Every other error word is wrong: ``3^24 - 5620367360 - 121951060000 =
  154858109121``. Its greatest common divisor with ``3^24`` is 27, so the
  fraction is ``5735485523/10460353203``.

The machine walks the Golay census over the 4095 nonzero codewords with
the weight-4 coset counters ``YF4W<w>`` of Phase 379. It checks the census
count 4096, the minimum weight 8, that the weight-4 coset has 6 words at
weight 4, and that the coset counters sum to 4096. It computes 3^24 and
2^24 by one loop and the binomial coefficients C(24,k) for k = 0..3 by a
loop with a running power of 2 that divides by 2 each step; the weighted
sum is the right numerator, and C(24,4) = 10626 divided by 6 gives 1771,
which it checks equals 4096 minus the 2325 unique-leader cosets. It
computes the refused numerator as 1771 times the weight-4 coset sum with
weights 2^(24-w), sets wrong to ``3^24`` minus the right and refused
numerators, divides both numerator and denominator by the gcd and writes
the exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 1, 3)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 1/3 as numerator 1 and
  denominator 3.
* ``_substrate_chain`` accepts ``probability`` with two plan arguments
  (the outcome and the rate) when the outcome is ``right``, ``wrong`` or
  ``refused`` and the rate is exactly 0, 1, 1/3, 1/4, 1/5, 1/2, 1/10,
  1/100, 1/1000 or 1/10000; the step detail carries the outcome and the
  rate's numerator and denominator as three arguments; the other rates and
  the other facts outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-1/3 branch: the census walk,
  the two loops and the gcd reduction as for the other rates.
* The census gains no new counter (the weight-4 coset counters are shared
  by the rates); existing programs are unchanged.

**The declared six questions.**
``what is the probability that the golay decoder is right at a bit-flip
rate of 1/3`` (right), ``what is the probability that the golay decoder is
wrong at a bit-flip rate of 1/3`` (wrong), ``what is the probability that
the golay decoder refuses at a bit-flip rate of 1/3`` (refused), ``what is
the probability that the golay decoder is right with a bit-flip rate of
1/3`` (right), ``what is the probability that the golay decoder is wrong
at a bit flip rate of 1/3`` (wrong) and ``what is the probability that the
golay decoder refuses with a bit-flip rate of 1/3`` (refused).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three exact fractions) | **met**: 6 of 6 last step values are 5620367360/282429536481, 5735485523/10460353203 and 121951060000/282429536481 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1, 2 and 3 at rate 1/3, and probability right and wrong at rate 3/10, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | right and wrong at rate 1/3 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 176,729 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: right programs 176,358 machine steps each, wrong programs 176,428 each and refused programs 176,393 each; largest 176,428 and all six sum to 1,058,358 |

**What was known before this was written.** An exploratory read in Python
confirmed the three exact fractions (right ``5620367360/282429536481``,
wrong ``5735485523/10460353203`` and refused
``121951060000/282429536481``), that the typed planner answers all six
declared wordings with the ``probability`` substrate plan at rate 1/3, and
that the six controls (the still-unsaid confidence facts at rate 1/3 and
probability at rate 3/10) are answered as substrate facts. No new GLM-BAT
program was written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the three exact fractions: right
``5620367360/282429536481``, wrong ``5735485523/10460353203`` and refused
``121951060000/282429536481``. Right programs cost 176,358 machine steps
each, wrong programs 176,428 each and refused programs 176,393 each; the
largest program is 176,428 machine steps and all six sum to 1,058,358. A
lie at the last step is refused at step 1 in all six. With the gate on
and off the six answers are identical. The six controls (confidence at
distances 0..3 at rate 1/3, and probability right and wrong at rate
3/10) return no chain. Right and wrong at rate 1/3 in one program walk the
census once at 176,729 machine steps. ``test_typed_probability_third.py``
5 passed in 118.96 s.

**Not claimed.** The other rates of ``probability`` and ``confidence``
and the other substrate facts stay unsaid, and the prime bound stays at
10^9. The generated machine program is not proved in Lean here. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap.
The rate-1/3 branch matches the rule: the common denominator is the
product of 24 threes (3^24), each word of weight w weighs 2^(24-w), the
right numerator is the sum for k = 0..3 of C(24,k) times 2^(24-k), the
refused numerator is 1771 times the coset sum weighted by 2^(24-w), and
wrong is the rest; the gcd reduction is the same as in the other
branches. The three exact fractions and the recorded counts agree
(programs 176,358, 176,428, 176,393, 176,358, 176,428 and 176,393,
largest 176,428, all six sum to 1,058,358, C2 176,729). No program line
changes and no unnecessary part is found; the module docstrings already
name rate 1/3. The re-read focused test passes (5 passed in 125.85 s);
`brief --check`, `dates` and `git diff --check` pass. The local commit is
amended and pushed. No held check ran; no stored measurement was retaken;
no Lean verification is claimed.

*Last altered 20 December 2026 (Phase 396).*

### 7.41 The ``confidence`` substrate fact at rate 1/3 for distances 0..3, said as GLM-BAT (Phase 397)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the nearest Golay codeword at distance 0, 1, 2 or 3 is the
sent codeword when each bit flips independently at rate 1/3. The other
rates, the other distances and the other substrate facts stay unsaid, and
the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 1/3`` and
``q = 2/3`` an error word of weight k has probability ``p^k q^(24-k) =
2^(24-k) / 3^24``. Given a received word at distance d (0..3) from one
codeword, the error words that could have been sent are the 4096 words of
the coset of the weight-d error word; a word of weight w in that coset
has probability proportional to ``2^(24-w)``. The posterior chance that
the nearest codeword is the sent codeword is
``2^(24-d) / sum_w count_d(w) * 2^(24-w)``, where ``count_d(w)`` counts the
words of weight w in that coset. The coset counters of the four
enumerators (each sums to 4096):

* d = 0: weights 0, 8, 12, 16, 24 with counts 1, 759, 2576, 759, 1. The
  numerator is ``2^24 = 16777216`` and the denominator is ``77264641``;
  the gcd is 1, so the fraction is ``16777216/77264641``.
* d = 1: weights 1, 7, 9, 11, 13, 15, 17, 23 with counts 1, 253, 506,
  1288, 1288, 506, 253, 1. The numerator is ``2^23 = 8388608`` and the
  denominator is ``71611010``; the gcd is 2, so the fraction is
  ``4194304/35805505``.
* d = 2: weights 2, 6, 8, 10, 12, 14, 16, 18, 22 with counts 1, 77, 352,
  946, 1344, 946, 352, 77, 1. The numerator is ``2^22 = 4194304`` and the
  denominator is ``69516100``; the gcd is 4, so the fraction is
  ``1048576/17379025``.
* d = 3: weights 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 with counts 1, 21,
  168, 640, 1218, 1218, 640, 168, 21, 1. The numerator is
  ``2^21 = 2097152`` and the denominator is ``68921000``; the gcd is 8,
  so the fraction is ``262144/8615125``.

The machine walks the Golay census with the confidence coset counters
``YC<d>W<w>`` of Phase 378. It checks the census count 4096, the minimum
weight 8, that the distance is at most 3 (the covering radius), and that
the coset counters sum to 4096. It walks the weights 24 down to 0 with a
running power of 2 (multiplying by 2 as the weight falls), adds
``count(w) * 2^(24-w)`` to the denominator, records the numerator at
w = d, divides both by the gcd and writes the exact fraction. It does not
copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (dist, 1, 3)`` with the distance 0..3
  and the rate 1/3 as numerator 1 and denominator 3.
* ``_substrate_chain`` accepts ``confidence`` with a distance 0..3 and a
  rate of exactly 1/2, 1/3, 1/4, 1/5, 1/10, 1/100, 1/1000 or 1/10000; the
  step detail carries the distance and the rate's numerator and
  denominator as three arguments; the other rates and the other facts
  outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-1/3 branch: the census walk,
  the weight loop and the gcd reduction as for the other rates.
* The census gains no new counter (the confidence coset counters are
  shared by the rates); existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip
rate of 1/3`` (d = 0), ``how likely is a golay decoding at distance 1 to
be right at a bit-flip rate of 1/3`` (d = 1), ``how sure is a golay
decoding at distance 2 at a bit-flip rate of 1/3`` (d = 2), ``how likely
is a golay decoding at distance 3 with a bit-flip rate of 1/3`` (d = 3),
``how confident is a golay decoding at distance 0 at a bit-flip rate of
1/3`` (d = 0) and ``how confident is a golay decoding at distance 1 to be
right at a bit-flip rate of 1/3`` (d = 1).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four exact fractions) | **met**: 6 of 6 last step values are 16777216/77264641, 4194304/35805505, 1048576/17379025 and 262144/8615125 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | probability right, wrong and refused at rate 3/10, and confidence at distances 0, 1 and 2 at rate 3/10, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | distances 0 and 1 at rate 1/3 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 188,626 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 151,634 (distance 0), 167,995 (distance 1), 176,177 (distance 2) and 180,279 (distance 3); largest 180,279 and all six sum to 995,714 |

**What was known before this was written.** An exploratory read in Python
confirmed the four exact fractions (d = 0 ``16777216/77264641``, d = 1
``4194304/35805505``, d = 2 ``1048576/17379025`` and d = 3
``262144/8615125``), that the typed planner answers all six declared
wordings with the ``confidence`` substrate plan at rate 1/3, and that the six controls (the still-unsaid probability outcomes and confidence at
rate 3/10) are answered as substrate facts. No new GLM-BAT program was
written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the four exact fractions: d = 0
``16777216/77264641``, d = 1 ``4194304/35805505``, d = 2
``1048576/17379025`` and d = 3 ``262144/8615125``. Programs cost 151,634
machine steps at distance 0, 167,995 at distance 1, 176,177 at distance 2
and 180,279 at distance 3; the largest is 180,279 and all six sum to
995,714. A lie at the last step is refused at step 1 in all six. With the
gate on and off the six answers are identical. The six controls
(probability right/wrong/refused at rate 3/10 and confidence at distances
0..2 at rate 3/10) return no chain. Distances 0 and 1 at rate 1/3 in one
program walk the census once at 188,626 machine steps.
``test_typed_confidence_third.py`` 5 passed in 110.41 s.

**Not claimed.** The other rates of ``confidence`` and ``probability``
and the other substrate facts stay unsaid, and the prime bound stays at
10^9. The generated machine program is not proved in Lean here. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap.
The rate-1/3 branch matches the rule: the common denominator is 3^24, a
word of weight w weighs 2^(24-w), the numerator at distance d is
2^(24-d), the denominator is the coset weight sum of count_d(w) times
2^(24-w), and the gcd reduction is the same as in the other branches.
The four exact fractions and the recorded counts agree (programs 151,634,
167,995, 176,177, 180,279, 151,634 and 167,995, largest 180,279, all six
sum to 995,714, C2 188,626). No program line changes, no unnecessary part
is found; the module docstrings already name rate 1/3 for ``confidence``.
The re-read focused test passes (5 passed in 109.90 s); `brief --check`,
`dates` and `git diff --check` pass. The local commit is amended and
pushed. No held check ran; no stored measurement was retaken; no Lean
verification is claimed.

*Last altered 20 December 2026 (Phase 397).*

### 7.42 The ``probability`` substrate fact at rate 3/10 for right, wrong and refused, said as GLM-BAT (Phase 398)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the Golay decoder is right, is wrong or refuses when each bit
flips independently at rate 3/10. The other rates, the ``confidence`` fact
at rate 3/10 and the other substrate facts stay unsaid, and the prime
bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 3/10`` and
``q = 7/10`` an error word of weight k has probability
``p^k q^(24-k) = 3^k 7^(24-k) / 10^24``. So the common denominator is
``10^24`` and a word of weight w weighs ``3^w 7^(24-w)``.

* **right**: the error word has weight at most 3, so the numerator is the
  sum for k = 0..3 of ``C(24,k) 3^k 7^(24-k)``, namely ``10^24`` times
  ``42397540904969839119349``; the gcd with ``10^24`` is 1, so the fraction
  is ``42397540904969839119349/1000000000000000000000000``.
* **refused**: the error word lies in a weight-4 coset, so the received
  word is at distance 4 from every nearest codeword and the decoder
  refuses. The weight-4 coset of the fixed word e4 (bits 0..3 set) has
  the weight counts 4:6, 6:64, 8:360, 10:960, 12:1316, 14:960, 16:360,
  18:64, 20:6 (sum 4096), and there are ``C(24,4)/6 = 10626/6 = 1771``
  such cosets. The numerator is ``1771`` times the sum over those weights
  of ``count(w) 3^w 7^(24-w)``, namely ``429937199927415793299456``; the
  gcd with ``10^24`` is 4096, so the fraction is
  ``104965136701029246411/244140625000000000000``.
* **wrong**: the rest, ``10^24 - right - refused = 527665259167614367581195``;
  the gcd with ``10^24`` is 5, so the fraction is
  ``105533051833522873516239/200000000000000000000000``.

The machine walks the Golay census with the weight-4 coset counters
``YF4W<w>``. It checks the census count 4096 and the minimum weight 8,
builds ``10^24`` and ``7^24`` in one loop of 24 steps, sums the right
numerator with a combination recurrence and a running weight
``XW = 3^k 7^(24-k)`` (dividing by 7 and multiplying by 3 each step,
exact for k = 0..3), sums ``C(24,k)`` to check that
``C(24,4)/6 = 1771`` equals ``4096 - 2325``, checks the six weight-4
words in the coset and that the coset counters sum to 4096, walks the
weights 24 down to 0 with a running weight ``3^w 7^(24-w)`` to add
``YF4W<w> * 3^w 7^(24-w)`` to the refused numerator and multiplies it by
1771, takes the outcome's numerator (right, refused or the rest), divides
both by the gcd and writes the exact fraction. It does not copy the
planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 3, 10)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 3/10 as numerator 3 and
  denominator 10.
* ``_substrate_chain`` accepts ``probability`` with a rate of exactly 0,
  1, 3/10, 1/3, 1/4, 1/5, 1/2, 1/10, 1/100, 1/1000 or 1/10000; the step
  detail carries the outcome and the rate's numerator and denominator as
  three arguments; the other rates and the other facts outside the slice
  still return ``None``.
* ``carried_read._certificate`` adds the rate-3/10 branch: the rate check
  accepts ``10 * num == 3 * den`` and the branch does the census walk, the
  two weight loops and the gcd reduction.
* The census gains no new counter (the weight-4 coset counters are shared
  by the rates); existing programs are unchanged.

**The declared six questions.**
``what is the probability that the golay decoder is right at a bit-flip
rate of 3/10`` (right), ``what is the probability that the golay decoder
is wrong at a bit-flip rate of 3/10`` (wrong), ``what is the probability
that the golay decoder refuses at a bit-flip rate of 3/10`` (refused),
``what is the probability that the golay decoder is right with a bit-flip
rate of 3/10`` (right), ``what is the probability that the golay decoder
is wrong at a bit flip rate of 3/10`` (wrong) and ``what is the
probability that the golay decoder refuses with a bit-flip rate of 3/10``
(refused).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three exact fractions) | **met**: 6 of 6 last step values are 42397540904969839119349/1000000000000000000000000, 105533051833522873516239/200000000000000000000000 and 104965136701029246411/244140625000000000000 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1 and 2 at rate 3/10, and probability right, wrong and refused at rate 2/5, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | probability right and wrong at rate 3/10 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 177,142 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 176,597 (right), 176,602 (wrong) and 176,572 (refused); largest 176,602 and all six sum to 1,059,542 |

**What was known before this was written.** An exploratory read in Python
confirmed the three exact fractions (right
``42397540904969839119349/1000000000000000000000000``, wrong
``105533051833522873516239/200000000000000000000000`` and refused
``104965136701029246411/244140625000000000000``), that the typed planner
answers all six declared wordings with the ``probability`` substrate plan
at rate 3/10, and that the six controls (the still-unsaid confidence facts
at rate 3/10 and probability outcomes at rate 2/5) are answered as
substrate facts and return no chain. No new GLM-BAT program was written
or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the three exact fractions: right
``42397540904969839119349/1000000000000000000000000``, wrong
``105533051833522873516239/200000000000000000000000`` and refused
``104965136701029246411/244140625000000000000``. Right programs cost
176,597 machine steps each, wrong programs 176,602 each and refused
programs 176,572 each; the largest program is 176,602 machine steps and
all six sum to 1,059,542. A lie at the last step is refused at step 1 in
all six. With the gate on and off the six answers are identical. The six
controls (confidence at distances 0..2 at rate 3/10, and probability
right, wrong and refused at rate 2/5) return no chain. Right and wrong at
rate 3/10 in one program walk the census once at 177,142 machine steps.
``test_typed_probability_three_tenths.py`` 5 passed in 131.00 s.

**Not claimed.** The other rates of ``probability`` and ``confidence``
(including ``confidence`` at rate 3/10) and the other substrate facts stay
unsaid, and the prime bound stays at 10^9. The generated machine program
is not proved in Lean here. No held check ran; no stored measurement was
written or retaken; no Lean verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap.
The rate-3/10 branch matches the rule: the common denominator is 10^24, a
word of weight w weighs 3^w 7^(24-w), the right numerator is the sum for
k = 0..3 of C(24,k) 3^k 7^(24-k), the refused numerator is 1771 times
the weight-4 coset sum weighted by 3^w 7^(24-w), and wrong is the rest;
the gcd reduction is the same as in the other branches. Both weight loops
divide exactly at every step. The three exact fractions and the recorded
counts agree (programs 176,597, 176,602, 176,572, 176,597, 176,602 and
176,572, largest 176,602, all six sum to 1,059,542, C2 177,142). No
program line changes, no unnecessary part is found; the module docstrings
already name rate 3/10 for ``probability``. The re-read focused test
passes (5 passed in 143.14 s); `brief --check`, `dates` and
`git diff --check` pass. The local commit is amended and pushed. No held
check ran; no stored measurement was retaken; no Lean verification is
claimed.

*Last altered 20 December 2026 (Phase 398).*

### 7.43 The ``confidence`` substrate fact at rate 3/10 for distances 0..3, said as GLM-BAT (Phase 399)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the nearest Golay codeword at distance 0, 1, 2 or 3 is the
sent codeword when each bit flips independently at rate 3/10. The other
rates, the other distances and the other substrate facts stay unsaid, and
the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 3/10`` and
``q = 7/10`` an error word of weight k has probability ``p^k q^(24-k) =
3^k 7^(24-k) / 10^24``. Given a received word at distance d (0..3) from
one codeword, the possible sent words are the 4096 words of the coset of
the weight-d error word; a word of weight w in that coset has probability
proportional to ``3^w 7^(24-w)``. The posterior chance that the nearest
codeword is the sent codeword is
``3^d 7^(24-d) / sum_w count_d(w) * 3^w 7^(24-w)``, where ``count_d(w)``
counts the words of weight w in that coset. The coset counters of the four
enumerators (each sums to 4096):

* d = 0: weights 0, 8, 12, 16, 24 with counts 1, 759, 2576, 759, 1. The
  numerator is ``7^24 = 191581231380566414401`` and the raw denominator
  is ``376211507987119476736``; the gcd is 1, so the fraction is
  ``191581231380566414401/376211507987119476736``.
* d = 1: weights 1, 7, 9, 11, 13, 15, 17, 23 with counts 1, 253, 506,
  1288, 1288, 506, 253, 1. The numerator is ``3 * 7^23 =
  82106242020242749029`` and the raw denominator is
  ``284594095958480523264``; the gcd is 21, so the fraction is
  ``3909821048582988049/13552099807546691584``.
* d = 2: weights 2, 6, 8, 10, 12, 14, 16, 18, 22 with counts 1, 77, 352,
  946, 1344, 946, 352, 77, 1. The numerator is ``3^2 * 7^22 =
  35188389437246892441`` and the raw denominator is
  ``252487640236719476736``; the gcd is 441, so the fraction is
  ``79792266297612001/572534331602538496``.
* d = 3: weights 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 with counts 1, 21,
  168, 640, 1218, 1218, 640, 168, 21, 1. The numerator is ``3^3 * 7^21 =
  15080738330248668189`` and the raw denominator is
  ``243660939504080523264``; the gcd is 9261, so the fraction is
  ``1628413597910449/26310435104641024``.

The machine walks the Golay census with the confidence coset counters
``YC<d>W<w>`` of Phase 378. It checks the census count 4096, the minimum
weight 8, that the distance is at most 3 (the covering radius), and that
the coset counters sum to 4096. It builds ``3^24`` in a loop of 24 steps,
then walks the weights 24 down to 0: at each weight in the coset it adds
``count(w) * 3^w 7^(24-w)`` to the denominator, records the numerator at
w = d, and divides by 3 and multiplies by 7 to step to the next weight
(exact because 3^w divides the running value for w >= 1). It divides both
by the gcd and writes the exact fraction. It does not copy the planner's
claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (dist, 3, 10)`` with the distance 0..3
  and the rate 3/10 as numerator 3 and denominator 10.
* ``_substrate_chain`` accepts ``confidence`` with a distance 0..3 and a
  rate of exactly 1/2, 3/10, 1/3, 1/4, 1/5, 1/10, 1/100, 1/1000 or 1/10000;
  the step detail carries the distance and the rate's numerator and
  denominator as three arguments; the other rates and the other facts
  outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-3/10 branch: the rate check
  accepts ``10 * num == 3 * den`` and the branch does the census walk, the
  weight loop and the gcd reduction.
* The census gains no new counter (the confidence coset counters are
  shared by the rates); existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip
rate of 3/10`` (d = 0), ``how likely is a golay decoding at distance 1 to
be right at a bit-flip rate of 3/10`` (d = 1), ``how sure is a golay
decoding at distance 2 at a bit-flip rate of 3/10`` (d = 2), ``how likely
is a golay decoding at distance 3 with a bit-flip rate of 3/10`` (d = 3),
``how confident is a golay decoding at distance 0 at a bit-flip rate of
3/10`` (d = 0) and ``how confident is a golay decoding at distance 1 to be
right at a bit-flip rate of 3/10`` (d = 1).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four exact fractions) | **met**: 6 of 6 last step values are 191581231380566414401/376211507987119476736, 3909821048582988049/13552099807546691584, 79792266297612001/572534331602538496 and 1628413597910449/26310435104641024 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | probability right, wrong and refused at rate 2/5, and confidence at distances 0, 1 and 2 at rate 2/5, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | distances 0 and 1 at rate 3/10 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 189,034 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 151,823 (distance 0), 168,214 (distance 1), 176,381 (distance 2) and 180,448 (distance 3); largest 180,448 and all six sum to 996,903 |

**What was known before this was written.** An exploratory read in Python
confirmed the four exact fractions (d = 0
``191581231380566414401/376211507987119476736``, d = 1
``3909821048582988049/13552099807546691584``, d = 2
``79792266297612001/572534331602538496`` and d = 3
``1628413597910449/26310435104641024``), that the typed planner answers
all six declared wordings with the ``confidence`` substrate plan at rate
3/10, and that the six controls (probability outcomes and confidence at
distances 0..2 at rate 2/5) are answered as substrate facts and return no
chain. No new GLM-BAT program was written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the four exact fractions: d = 0
``191581231380566414401/376211507987119476736``, d = 1
``3909821048582988049/13552099807546691584``, d = 2
``79792266297612001/572534331602538496`` and d = 3
``1628413597910449/26310435104641024``. Programs cost 151,823 machine
steps at distance 0, 168,214 at distance 1, 176,381 at distance 2 and
180,448 at distance 3; the largest is 180,448 and all six sum to 996,903.
A lie at the last step is refused at step 1 in all six. With the gate on
and off the six answers are identical. The six controls (probability
right, wrong and refused at rate 2/5, and confidence at distances 0..2 at
rate 2/5) return no chain. Distances 0 and 1 at rate 3/10 in one program
walk the census once at 189,034 machine steps.
``test_typed_confidence_three_tenths.py`` 5 passed in 129.82 s.

**Not claimed.** The other rates of ``confidence`` and ``probability``
and the other substrate facts stay unsaid, and the prime bound stays at
10^9. The generated machine program is not proved in Lean here. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

**Review (20 December 2026).** Fresh-eyes review found no functional gap.
The rate-3/10 branch matches the rule: the numerator is 3^d 7^(24-d),
the denominator is the coset weight sum of count_d(w) times 3^w 7^(24-w),
and the gcd reduction is the same as in the other branches. The running
weight starts at 3^24 and divides by 3 and multiplies by 7 exactly at
every step while the weight is at least 1. The four exact fractions and
the recorded counts agree (programs 151,823, 168,214, 176,381, 180,448,
151,823 and 168,214, largest 180,448, all six sum to 996,903, C2 189,034).
No program line changes, no unnecessary part is found; the module
docstrings already name rate 3/10 for ``confidence``. The re-read focused
test passes (5 passed in 130.42 s); `brief --check`, `dates` and
`git diff --check` pass. The local commit is amended and pushed. No held
check ran; no stored measurement was retaken; no Lean verification is
claimed.

*Last altered 20 December 2026 (Phase 399).*

### 7.44 The ``probability`` substrate fact at rate 2/5 for right, wrong and refused, said as GLM-BAT (Phase 400)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the Golay decoder is right, is wrong or refuses when each bit
flips independently at rate 2/5. The other rates and the other substrate
facts stay unsaid, and the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 2/5`` and
``q = 3/5`` an error word of weight k has probability
``p^k q^(24-k) = 2^k 3^(24-k) / 5^24``. So the common denominator is
``5^24 = 59604644775390625`` and a word of weight w weighs
``2^w 3^(24-w)``.

* **right**: the error word has weight at most 3, so the numerator is the
  sum for k = 0..3 of ``C(24,k) 2^k 3^(24-k)``, namely
  ``208820030991489``; the gcd with ``5^24`` is 1, so the fraction is
  ``208820030991489/59604644775390625``.
* **refused**: the error word lies in a weight-4 coset, so the received
  word is at distance 4 from every nearest codeword and the decoder
  refuses. The weight-4 coset of the fixed word e4 (bits 0..3 set) has
  the weight counts 4:6, 6:64, 8:360, 10:960, 12:1316, 14:960, 16:360,
  18:64, 20:6 (sum 4096), and there are ``C(24,4)/6 = 10626/6 = 1771``
  such cosets. The numerator is ``1771`` times the sum over those weights
  of ``count(w) 2^w 3^(24-w)``, namely ``25770849782854176``; the gcd with
  ``5^24`` is 1, so the fraction is ``25770849782854176/59604644775390625``.
* **wrong**: the rest, ``5^24 - right - refused = 33624974961544960``; the
  gcd with ``5^24`` is 5, so the fraction is
  ``6724994992308992/11920928955078125``.

The machine walks the Golay census with the weight-4 coset counters
``YF4W<w>``. It checks the census count 4096 and the minimum weight 8,
builds ``5^24`` and ``3^24`` in one loop of 24 steps, sums the right
numerator with a combination recurrence and a running weight
``XP = 2^k 3^(24-k)`` (dividing by 3 and multiplying by 2 each step,
exact for k = 0..3), sums ``C(24,k)`` to check that ``C(24,4)/6 = 1771``
equals ``4096 - 2325``, checks the six weight-4 words in the coset and
that the coset counters sum to 4096, builds ``2^24`` in a loop of 24
steps, walks the weights 24 down to 0 with a running weight
``2^w 3^(24-w)`` to add ``YF4W<w> * 2^w 3^(24-w)`` to the refused
numerator and multiplies it by 1771, takes the outcome's numerator
(right, refused or the rest), divides both by the gcd and writes the
exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 2, 5)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 2/5 as numerator 2 and
  denominator 5.
* ``_substrate_chain`` accepts ``probability`` with a rate of exactly 0,
  1, 2/5, 3/10, 1/3, 1/4, 1/5, 1/2, 1/10, 1/100, 1/1000 or 1/10000; the
  step detail carries the outcome and the rate's numerator and denominator
  as three arguments; the other rates and the other facts outside the
  slice still return ``None``.
* ``carried_read._certificate`` adds the rate-2/5 branch: the rate check
  accepts ``5 * num == 2 * den`` and the branch does the census walk, the
  two weight loops and the gcd reduction.
* The census gains no new counter (the weight-4 coset counters are shared
  by the rates); existing programs are unchanged.

**The declared six questions.**
``what is the probability that the golay decoder is right at a bit-flip
rate of 2/5`` (right), ``what is the probability that the golay decoder is
wrong at a bit-flip rate of 2/5`` (wrong), ``what is the probability that
the golay decoder refuses at a bit-flip rate of 2/5`` (refused), ``what is
the probability that the golay decoder is right with a bit-flip rate of
2/5`` (right), ``what is the probability that the golay decoder is wrong
at a bit flip rate of 2/5`` (wrong) and ``what is the probability that the
golay decoder refuses with a bit-flip rate of 2/5`` (refused).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three exact fractions) | **met**: 6 of 6 last step values are 208820030991489/59604644775390625, 6724994992308992/11920928955078125 and 25770849782854176/59604644775390625 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1 and 2 at rate 2/5, and probability right, wrong and refused at rate 3/5, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | probability right and wrong at rate 2/5 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 177,047 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 176,517 (right), 176,587 (wrong) and 176,557 (refused); largest 176,587 and all six sum to 1,059,322 |

**What was known before this was written.** An exploratory read in Python
confirmed the three exact fractions (right
``208820030991489/59604644775390625``, wrong
``6724994992308992/11920928955078125`` and refused
``25770849782854176/59604644775390625``), that the typed planner answers
all six declared wordings with the ``probability`` substrate plan at rate
2/5, and that the six controls (confidence at distances 0..2 at rate 2/5
and probability outcomes at rate 3/5) are answered as substrate facts and
return no chain. No new GLM-BAT program was written or run before this
declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the three exact fractions: right
``208820030991489/59604644775390625``, wrong
``6724994992308992/11920928955078125`` and refused
``25770849782854176/59604644775390625``. Right programs cost 176,517
machine steps each, wrong programs 176,587 each and refused programs
176,557 each; the largest program is 176,587 machine steps and all six
sum to 1,059,322. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The six controls
(confidence at distances 0..2 at rate 2/5, and probability right, wrong
and refused at rate 3/5) return no chain. Right and wrong at rate 2/5 in
one program walk the census once at 177,047 machine steps.
``test_typed_probability_two_fifths.py`` 5 passed in 145.65 s.

**Not claimed.** The other rates of ``probability`` and ``confidence``
and the other substrate facts stay unsaid, and the prime bound stays at
10^9. The generated machine program is not proved in Lean here. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 20 December 2026 (Phase 400).*

### 7.45 The ``confidence`` substrate fact at rate 2/5 for distances 0..3, said as GLM-BAT (Phase 401)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): for each
distance 0..3, the exact chance that the nearest codeword is the one that
was sent, when each bit flips independently at rate 2/5. The other rates
and the other substrate facts stay unsaid, and the prime bound stays at
10^9.

**The rule, worked out from the definition.** At rate ``p = 2/5`` and
``q = 3/5`` an error word of weight k has probability
``p^k q^(24-k) = 2^k 3^(24-k) / 5^24``. At distance d the received word
is the leader of its coset, so the numerator is the weight of the fixed
weight-d error word, ``2^d 3^(24-d)``, and the denominator is the coset
weight sum of ``count(w) 2^w 3^(24-w)`` over the weights w that occur in
the coset. The factor ``5^24`` cancels between them.

* d = 0: weights 0, 8, 12, 16, 24 with counts 1, 759, 2576, 759, 1. The
  numerator is ``3^24 = 282429536481`` and the raw denominator is
  ``14580343795681``; the gcd is 1, so the fraction is
  ``282429536481/14580343795681``.
* d = 1: weights 1, 7, 9, 11, 13, 15, 17, 23 with counts 1, 253, 506,
  1288, 1288, 506, 253, 1. The numerator is ``2 * 3^23 =
  188286357654`` and the raw denominator is
  ``14561340188694``; the gcd is 6, so the fraction is
  ``31381059609/2426890031449``.
* d = 2: weights 2, 6, 8, 10, 12, 14, 16, 18, 22 with counts 1, 77, 352,
  946, 1344, 946, 352, 77, 1. The numerator is ``4 * 3^22 =
  125524238436`` and the raw denominator is
  ``14553957467556``; the gcd is 36, so the fraction is
  ``3486784401/404276596321``.
* d = 3: weights 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 with counts 1, 21,
  168, 640, 1218, 1218, 640, 168, 21, 1. The numerator is ``8 * 3^21 =
  83682825624`` and the raw denominator is
  ``14551803469944``; the gcd is 216, so the fraction is
  ``387420489/67369460509``.

The machine walks the Golay census with the confidence coset counters
``YC<d>W<w>`` of Phase 378. It checks the census count 4096, the minimum
weight 8, that the distance is at most 3 (the covering radius), and that
the coset counters sum to 4096. It builds ``2^24`` in a loop of 24 steps,
then walks the weights 24 down to 0: at each weight in the coset it adds
``count(w) * 2^w 3^(24-w)`` to the denominator, records the numerator at
w = d, and divides by 2 and multiplies by 3 to step to the next weight
(exact because 2^w divides the running value for w >= 1). It divides both
by the gcd and writes the exact fraction. It does not copy the planner's
claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (dist, 2, 5)`` with the distance 0..3
  and the rate 2/5 as numerator 2 and denominator 5.
* ``_substrate_chain`` accepts ``confidence`` with a distance 0..3 and a
  rate of exactly 1/2, 2/5, 3/10, 1/3, 1/4, 1/5, 1/10, 1/100, 1/1000 or
  1/10000; the step detail carries the distance and the rate's numerator
  and denominator as three arguments; the other rates and the other facts
  outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-2/5 branch: the rate check
  accepts ``5 * num == 2 * den`` and the branch does the census walk, the
  weight loop and the gcd reduction.
* The census gains no new counter (the confidence coset counters are
  shared by the rates); existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip
rate of 2/5`` (d = 0), ``how likely is a golay decoding at distance 1 to
be right at a bit-flip rate of 2/5`` (d = 1), ``how sure is a golay
decoding at distance 2 at a bit-flip rate of 2/5`` (d = 2), ``how likely
is a golay decoding at distance 3 with a bit-flip rate of 2/5`` (d = 3),
``how confident is a golay decoding at distance 0 at a bit-flip rate of
2/5`` (d = 0) and ``how confident is a golay decoding at distance 1 to be
right at a bit-flip rate of 2/5`` (d = 1).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four exact fractions) | **met**: 6 of 6 last step values are 282429536481/14580343795681, 31381059609/2426890031449, 3486784401/404276596321 and 387420489/67369460509 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1 and 2 at rate 3/5, and probability right, wrong and refused at rate 3/5, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | distances 0 and 1 at rate 2/5 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 188,889 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 151,763 (distance 0), 168,129 (distance 1), 176,296 (distance 2) and 180,418 (distance 3); largest 180,418 and all six sum to 996,498 |

**What was known before this was written.** An exploratory read in Python
confirmed the four exact fractions (d = 0
``282429536481/14580343795681``, d = 1
``31381059609/2426890031449``, d = 2
``3486784401/404276596321`` and d = 3
``387420489/67369460509``), that the typed planner answers all six
declared wordings with the ``confidence`` substrate plan at rate 2/5, and
that the six controls (confidence at distances 0..2 at rate 3/5 and
probability outcomes at rate 3/5) are answered as substrate facts and
return no chain. No new GLM-BAT program was written or run before this
declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the four exact fractions: d = 0
``282429536481/14580343795681``, d = 1
``31381059609/2426890031449``, d = 2
``3486784401/404276596321`` and d = 3
``387420489/67369460509``. Programs cost 151,763 machine steps at distance
0, 168,129 at distance 1, 176,296 at distance 2 and 180,418 at distance 3;
the largest is 180,418 and all six sum to 996,498. A lie at the last step
is refused at step 1 in all six. With the gate on and off the six answers
are identical. The six controls (confidence at distances 0..2 at rate 3/5
and probability right, wrong and refused at rate 3/5) return no chain.
Distances 0 and 1 at rate 2/5 in one program walk the census once at
188,889 machine steps. ``test_typed_confidence_two_fifths.py`` 5 passed in
111.65 s.

**Not claimed.** The other rates of ``confidence`` and ``probability``
and the other substrate facts stay unsaid, and the prime bound stays at
10^9. The generated machine program is not proved in Lean here. No held
check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

*Last altered 20 December 2026 (Phase 401).*

### 7.46 The ``probability`` substrate fact at rate 3/5 for right, wrong and refused, said as GLM-BAT (Phase 402)

**What is said now (pre-registered before code).** One more slice of the
``probability`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): the exact
chance that the Golay decoder is right, is wrong or refuses when each bit
flips independently at rate 3/5. The ``confidence`` fact at rate 3/5 and
the other rates and substrate facts stay unsaid, and the prime bound
stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 3/5`` and
``q = 2/5`` an error word of weight k has probability
``p^k q^(24-k) = 3^k 2^(24-k) / 5^24``. So the common denominator is
``5^24 = 59604644775390625`` and a word of weight w weighs
``3^w 2^(24-w)``.

* **right**: the error word has weight at most 3, so the numerator is the
  sum for k = 0..3 of ``C(24,k) 3^k 2^(24-k)``, namely ``125644570624``;
  the gcd with ``5^24`` is 1, so the fraction is
  ``125644570624/59604644775390625``.
* **refused**: the error word lies in a weight-4 coset, so the received
  word is at distance 4 from every nearest codeword and the decoder
  refuses. The weight-4 coset of the fixed word e4 (bits 0..3 set) has
  the weight counts 4:6, 6:64, 8:360, 10:960, 12:1316, 14:960, 16:360,
  18:64, 20:6 (sum 4096), and there are ``C(24,4)/6 = 10626/6 = 1771``
  such cosets. The numerator is ``1771`` times the sum over those weights
  of ``count(w) 3^w 2^(24-w)``, namely ``25770849782854176``; the counts
  are symmetric under w -> 24 - w (4 and 20 both 6, 6 and 18 both 64, 8
  and 16 both 360, 10 and 14 both 960, 12 with 1316), so this weighted
  sum equals the rate-2/5 refused numerator; the gcd with ``5^24`` is 1,
  so the fraction is ``25770849782854176/59604644775390625``.
* **wrong**: the rest, ``5^24 - right - refused = 33833669347965825``;
  the gcd with ``5^24`` is 25, so the fraction is
  ``1353346773918633/2384185791015625``.

The machine walks the Golay census with the weight-4 coset counters
``YF4W<w>``. It checks the census count 4096 and the minimum weight 8,
builds ``5^24`` and ``2^24`` in one loop of 24 steps, sums the right
numerator with a combination recurrence and a running weight
``XP = 3^k 2^(24-k)`` (dividing by 2 and multiplying by 3 each step,
exact for k = 0..3), sums ``C(24,k)`` to check that ``C(24,4)/6 = 1771``
equals ``4096 - 2325``, checks the six weight-4 words in the coset and
that the coset counters sum to 4096, builds ``3^24`` in a loop of 24
steps, walks the weights 24 down to 0 with a running weight
``3^w 2^(24-w)`` to add ``YF4W<w> * 3^w 2^(24-w)`` to the refused
numerator and multiplies it by 1771, takes the outcome's numerator
(right, refused or the rest), divides both by the gcd and writes the
exact fraction. It does not copy the planner's claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the three
  fractions above) as its claim and ``kind = substrate``,
  ``fact = probability``, ``args = (outcome, 3, 5)`` with the outcome
  ``right``, ``wrong`` or ``refused`` and the rate 3/5 as numerator 3 and
  denominator 5.
* ``_substrate_chain`` accepts ``probability`` with a rate of exactly 0,
  1, 2/5, 3/5, 3/10, 1/3, 1/4, 1/5, 1/2, 1/10, 1/100, 1/1000 or
  1/10000; the step detail carries the outcome and the rate's numerator
  and denominator as three arguments; the other rates and the other facts
  outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-3/5 branch: the rate check
  accepts ``5 * num == 3 * den`` and the branch does the census walk, the
  two weight loops and the gcd reduction.
* The census gains no new counter (the weight-4 coset counters are shared
  by the rates); existing programs are unchanged.

**The declared six questions.**
``what is the probability that the golay decoder is right at a bit-flip
rate of 3/5`` (right), ``what is the probability that the golay decoder is
wrong at a bit-flip rate of 3/5`` (wrong), ``what is the probability that
the golay decoder refuses at a bit-flip rate of 3/5`` (refused), ``what is
the probability that the golay decoder is right with a bit-flip rate of
3/5`` (right), ``what is the probability that the golay decoder is wrong
at a bit flip rate of 3/5`` (wrong) and ``what is the probability that the
golay decoder refuses with a bit-flip rate of 3/5`` (refused).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the three exact fractions) | **met**: 6 of 6 last step values are 125644570624/59604644775390625, 1353346773918633/2384185791015625 and 25770849782854176/59604644775390625 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1, 2 and 3 at rate 3/5 return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all four controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | probability right and wrong at rate 3/5 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 176,932 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 176,487 (right), 176,502 (wrong) and 176,557 (refused); largest 176,557 and all six sum to 1,059,092 |

**What was known before this was written.** An exploratory read in Python
confirmed the three exact fractions (right
``125644570624/59604644775390625``, wrong
``1353346773918633/2384185791015625`` and refused
``25770849782854176/59604644775390625``), that the typed planner answers
all six declared wordings with the ``probability`` substrate plan at rate
3/5, and that the controls (confidence at distances 0..3 at rate 3/5) are
answered as substrate facts and return no chain. No new GLM-BAT program
was written or run before this declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the three exact fractions: right
``125644570624/59604644775390625``, wrong
``1353346773918633/2384185791015625`` and refused
``25770849782854176/59604644775390625``. Right programs cost 176,487
machine steps each, wrong programs 176,502 each and refused programs
176,557 each; the largest program is 176,557 machine steps and all six
sum to 1,059,092. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The four controls
(confidence at distances 0..3 at rate 3/5) return no chain. Right and
wrong at rate 3/5 in one program walk the census once at 176,932 machine
steps. ``test_typed_probability_three_fifths.py`` 5 passed in 121.24 s.

**Not claimed.** The ``confidence`` fact at rate 3/5, the other rates and
the other substrate facts stay unsaid, and the prime bound stays at 10^9.
The generated machine program is not proved in Lean here. No held check
ran; no stored measurement was written or retaken; no Lean verification
is claimed.

*Last altered 20 December 2026 (Phase 402).*

### 7.47 The ``confidence`` substrate fact at rate 3/5 for distances 0..3, said as GLM-BAT (Phase 403)

**What is said now (pre-registered before code).** One more slice of the
``confidence`` substrate fact is read as a chain and run by the batch
machine in its reading mode (``reasoning/typed_ladder.py``): for each
distance 0..3, the exact chance that the nearest codeword is the one that
was sent, when each bit flips independently at rate 3/5. This closes the
named rate list: both ``probability`` and ``confidence`` now cover the
named rates. Other rates (such as 1/6) and the other substrate facts stay
unsaid, and the prime bound stays at 10^9.

**The rule, worked out from the definition.** At rate ``p = 3/5`` and
``q = 2/5`` an error word of weight k has probability
``p^k q^(24-k) = 3^k 2^(24-k) / 5^24``. At distance d the received word
is the leader of its coset, so the numerator is the weight of the fixed
weight-d error word, ``3^d 2^(24-d)``, and the denominator is the coset
weight sum of ``count(w) 3^w 2^(24-w)`` over the weights w that occur in
the coset. The factor ``5^24`` cancels between them. Each coset
enumerator is symmetric under w -> 24 - w, so the raw denominators equal
the rate-2/5 raw denominators.

* d = 0: weights 0, 8, 12, 16, 24 with counts 1, 759, 2576, 759, 1. The
  numerator is ``2^24 = 16777216`` and the raw denominator is
  ``14580343795681``; the gcd is 1, so the fraction is
  ``16777216/14580343795681``.
* d = 1: weights 1, 7, 9, 11, 13, 15, 17, 23 with counts 1, 253, 506,
  1288, 1288, 506, 253, 1. The numerator is ``3 * 2^23 = 25165824`` and
  the raw denominator is ``14561340188694``; the gcd is 6, so the fraction
  is ``4194304/2426890031449``.
* d = 2: weights 2, 6, 8, 10, 12, 14, 16, 18, 22 with counts 1, 77, 352,
  946, 1344, 946, 352, 77, 1. The numerator is ``9 * 2^22 = 37748736``
  and the raw denominator is ``14553957467556``; the gcd is 36, so the
  fraction is ``1048576/404276596321``.
* d = 3: weights 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 with counts 1, 21,
  168, 640, 1218, 1218, 640, 168, 21, 1. The numerator is
  ``27 * 2^21 = 56623104`` and the raw denominator is
  ``14551803469944``; the gcd is 216, so the fraction is
  ``262144/67369460509``.

The machine walks the Golay census with the confidence coset counters
``YC<d>W<w>`` of Phase 378. It checks the census count 4096, the minimum
weight 8, that the distance is at most 3 (the covering radius), and that
the coset counters sum to 4096. It builds ``3^24`` in a loop of 24 steps,
then walks the weights 24 down to 0: at each weight in the coset it adds
``count(w) * 3^w 2^(24-w)`` to the denominator, records the numerator at
w = d, and divides by 3 and multiplies by 2 to step to the next weight
(exact because 3^w divides the running value for w >= 1). It divides both
by the gcd and writes the exact fraction. It does not copy the planner's
claim.

**The chain shape.**

* One ``certificate`` step has the planner's answer text (one of the four
  fractions above) as its claim and ``kind = substrate``,
  ``fact = confidence``, ``args = (dist, 3, 5)`` with the distance 0..3
  and the rate 3/5 as numerator 3 and denominator 5.
* ``_substrate_chain`` accepts ``confidence`` with a distance 0..3 and a
  rate of exactly 1/2, 2/5, 3/5, 3/10, 1/3, 1/4, 1/5, 1/10, 1/100, 1/1000
  or 1/10000; the step detail carries the distance and the rate's
  numerator and denominator as three arguments; other rates (such as 1/6)
  and the other facts outside the slice still return ``None``.
* ``carried_read._certificate`` adds the rate-3/5 branch: the rate check
  accepts ``5 * num == 3 * den`` and the branch does the census walk, the
  weight loop and the gcd reduction.
* The census gains no new counter (the confidence coset counters are
  shared by the rates); existing programs are unchanged.

**The declared six questions.**
``how likely is a golay decoding at distance 0 to be right at a bit-flip
rate of 3/5`` (d = 0), ``how likely is a golay decoding at distance 1 to
be right at a bit-flip rate of 3/5`` (d = 1), ``how sure is a golay
decoding at distance 2 at a bit-flip rate of 3/5`` (d = 2), ``how likely
is a golay decoding at distance 3 with a bit-flip rate of 3/5`` (d = 3),
``how confident is a golay decoding at distance 0 at a bit-flip rate of
3/5`` (d = 0) and ``how confident is a golay decoding at distance 1 to be
right at a bit-flip rate of 3/5`` (d = 1).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | every one of the six declared questions is said and computed | 6 of 6 admitted, one certificate step computed at step 1, no carried | **met**: 6 of 6 admitted, one certificate step computed at step 1, no carried |
| **T2** | the machine's value is the plan's own answer value | 6 of 6 admitted and last step value equals the plan value (the four exact fractions) | **met**: 6 of 6 last step values are 16777216/14580343795681, 4194304/2426890031449, 1048576/404276596321 and 262144/67369460509 |
| **T3** | a lie at the last step of each said plan is refused at its step | 6 of 6 not admitted, first drift at step 1, nothing promoted | **met**: 6 of 6 not admitted, first drift at step 1, nothing promoted |
| **T4** | no answer moves | the six questions, asked with the gate on and off, have the same verdict, answer text and expected values | **met**: all 6 identical with the gate on and off |
| **C1** | the substrate facts outside the slice stay unsaid (control) | confidence at distances 0, 1 and 2 at rate 1/6, and probability right, wrong and refused at rate 1/6, return ``None`` from ``plan_chain`` and ``plan_check`` | **met**: all six controls return ``None`` from both |
| **C2** | two said facts in one program walk the census once (control) | distances 0 and 1 at rate 3/5 in one program: both steps computed, no carried, one census walk, admitted | **met**: both steps computed, no carried, admitted, one ``CALL :GOLAY`` at 188,784 machine steps |
| **P1** | every said program fits the stage budget | every program at most 200,000 machine steps | **met**: programs 151,693 (distance 0), 168,094 (distance 1), 176,306 (distance 2) and 180,363 (distance 3); largest 180,363 and all six sum to 996,243 |

**What was known before this was written.** An exploratory read in Python
confirmed the four exact fractions (d = 0
``16777216/14580343795681``, d = 1
``4194304/2426890031449``, d = 2
``1048576/404276596321`` and d = 3
``262144/67369460509``), that the typed planner answers all six declared
wordings with the ``confidence`` substrate plan at rate 3/5, and that the
six controls (confidence at distances 0..2 at rate 1/6 and probability
right, wrong and refused at rate 1/6) are answered as substrate facts and
return no chain. No new GLM-BAT program was written or run before this
declaration.

**What the run showed.** Marks T1-T4, C1, C2 and P1 are met. All six
declared questions are admitted with one certificate step computed at step
1 and no carried step; the values are the four exact fractions: d = 0
``16777216/14580343795681``, d = 1 ``4194304/2426890031449``, d = 2
``1048576/404276596321`` and d = 3 ``262144/67369460509``. Programs cost
151,693 machine steps at distance 0, 168,094 at distance 1, 176,306 at
distance 2 and 180,363 at distance 3; the largest is 180,363 and all six
sum to 996,243. A lie at the last step is refused at step 1 in all six.
With the gate on and off the six answers are identical. The six controls
(confidence at distances 0..2 at rate 1/6 and probability right, wrong and
refused at rate 1/6) return no chain. Distances 0 and 1 at rate 3/5 in
one program walk the census once at 188,784 machine steps.
``test_typed_confidence_three_fifths.py`` 5 passed in 114.37 s.

**Not claimed.** The named rate list is complete for ``probability`` and
``confidence``; other rates (such as 1/6) and the prime bound above 10^9
stay unsaid. The generated machine program is not proved in Lean here. No
held check ran; no stored measurement was written or retaken; no Lean
verification is claimed.

### 7.48 The rate-1/6 substrate slice, and the source-grounded reach refusal (Phase 480)

*Added 23 December 2026 (Phase 480 pre-registration, written and committed
before any code edit; directives D7 and D13).*

**Question.** Can two bounded additions be made on the machine-reading row
without moving any answered value: (A) the typed planner's `probability`
(right, wrong and refused) and `confidence` (distances 0..3) substrate facts
at bit-flip rate `1/6` said as GLM-BAT chain steps, and (B) a typed planner
frame `source-refusal` that refuses a why-shaped question which no declared
source table row names, with a message naming the source tables searched?

**Baseline, measured before any edit.** `test_typed_substrate.py` passes 4 of
5 tests and fails 1 (`test_the_substrate_facts_outside_the_slice_return_no_chain`:
its controls -- covering radius, xor closure and probability at 1/10 -- now
return chains). `semantic_plan.ask_planned(s, "why is the sky blue?")` returns
`ok False`, kind `unknown`, answer `The query was not recognised as any of
[...]`; the same holds for its paraphrase and the three held-out wordings.
The router's surface is `planner` and its reader is `grammar`. The reach probe
reads 33 of 34 correct, 0 wrong, 1 refused (`nl-unknown`); by reader
(canonical): typed planner 23 correct, 0 wrong, 0 refused, nl composition 3,
frames 7, grammar 0 correct, 0 wrong, 1 refused; paraphrased: typed planner
24 correct, 0 wrong, 0 refused, nl composition 2, frames 7; plans named are 23
canonical and 24 paraphrased. The grammar-alone probe reads 2 of 34 correct,
1 wrong and 31 refused canonical, and 2 correct, 0 wrong and 32 refused
paraphrased, with 31 stable (*correction recorded with the measurement: the
pre-registration wrote "0 wrong, 31 refused" for both sides by a slip; the
frame lives in the typed planner only and the grammar-alone probe is
unchanged*).

**Part A rule.** At `p = 1/6` the complement is `q = 5/6` and the common
denominator is `6^24`: a word of weight `w` weighs `5^(24-w)`.

* `probability`: right is `sum(C(24,k) * 5^(24-k) for k = 0..3)` over
  `6^24`; refused is the weight-4 words counted from the census (6 per
  weight-4 coset) over `6^24`; wrong is `6^24 - right - refused`; the fraction
  is divided by the gcd.
* `confidence` at distance `d`: the posterior is `5^(24-d)` over the coset
  weight sum `sum(count_d(w) * 5^(24-w))`, divided by the gcd.

| fact | declared question | declared value |
|---|---|---|
| `probability` right | `what is the probability that the golay decoder is right at a bit-flip rate of 1/6` | `1968860626220703125/4738381338321616896` |
| `probability` wrong | `what is the probability that the golay decoder is wrong at a bit-flip rate of 1/6` | `135058510117950419/526486815369068544` |
| `probability` refused | `what is the probability that the golay decoder refuses at a bit-flip rate of 1/6` | `379393095956875/1156831381426176` |
| `confidence` d = 0 | `how likely is a golay decoding at distance 0 to be right at a bit-flip rate of 1/6` | `59604644775390625/59721088187109376` |
| `confidence` d = 1 | `how sure is a golay decoding at distance 1 at a bit-flip rate of 1/6` | `2384185791015625/2426206139109376` |
| `confidence` d = 2 | `how likely is a golay decoding at distance 2 with a bit-flip rate of 1/6` | `95367431640625/109509593829376` |
| `confidence` d = 3 | `how confident is a golay decoding at distance 3 at a bit-flip rate of 1/6` | `3814697265625/8213064011776` |

The controls outside the slice are six questions at bit-flip rate `1/7`:
probability right, wrong and refused, and confidence at distances 0, 1 and 2.
They still have an answered substrate plan and must return no chain. The two
facts in one program are probability right and probability wrong at rate `1/6`,
each one certificate step.

**Part B rule.** The frame `source-refusal` reads one cleaned question
matching `^(?:explain\s+)?(?:why|what causes|what makes)\b`. Its content words
are the lowercase alphabetic tokens not in the declared stop list: `why`,
`what`, `how`, `causes`, `makes`, `explain`, `look`, `appear`, `during`,
`is`, `the`, `of`, `to`, `a`, `an`, `and`, `do`, `does`, `it`, `this`, `that`,
`so`, `as`, `by`, `with`, `from`, `in`, `on`, `at`, `for`, `or`, `but`, `if`,
`then`, `than`, `these`, `those`, `its`, `while`, `be`, `are`, `was`, `were`,
`been`, `being`, `am`, `make`, `looks`, `appears`, `seems`, `which`, `when`,
`where`, `who`. It reads every row key and alias of every table of the field
surface whose kind is `source` (four tables: `element` 118 rows, `molecule`
51 rows, `fixed_point` 14 rows, `substance_point` 1 row; 184 rows). When no
row key or alias names any content word, the frame returns one plan with
compute `source-refusal` and the message:

`no register source explains the question: the 4 declared source tables (184 rows: element, molecule, fixed_point, substance_point) were searched and no row key or alias names any of the words <content words>`

`run_plan` raises `Refusal` with that message. `ask_planned` returns it as a
named refusal: `answer = "refused: <message>"`, `ok False`, `error` the
message, payload `plan` trace, `verdict = refused`, `named_refusal = True`,
and the refusing outcome has faculty `""`. A question where any source row
names a content word gets no plan from this frame.

The declared refusal wordings are five: `why is the sky blue?` (the reach
probe's `nl-unknown` canonical question), `what makes the sky look blue?` (its
paraphrase), `what causes the blue colour of the sky?` (held-out
`p-nl-unknown-1`), `explain why the sky is blue` (held-out `p-nl-unknown-2`)
and `why does the sky appear blue during the day?` (held-out
`p-nl-unknown-3`). The grounded controls are `explain why Zr and Hf are so
hard to separate chemically.` (elements Zr and Hf) and `why is water a liquid
at room temperature?` (molecule and fixed point water); the answered control
is `what is the atomic number of gold?` (value `79`).

**The marks, declared before any edit.**

| Mark | What is measured | Met when |
|---|---|---|
| **T1** | the rate-1/6 slice is said as GLM-BAT | all seven declared questions are admitted, each one `certificate` step computed at step 1 and no carried step |
| **T2** | the machine value equals the plan value | all seven chain values equal the plan's value and the declared value of the table above |
| **T3** | a lie is refused at its step | a lie at the last step of each of the seven chains is refused at step 1 and not promoted |
| **T4** | the gate moves no answer | with `typed_ladder.ON` on and off the seven answers and expected values are identical |
| **C1** | the controls outside the slice return no chain | the six rate-1/7 controls keep an answered substrate plan and `plan_chain` and `plan_check` return `None` |
| **C2** | two said facts walk the census once | probability right and wrong at rate 1/6 in one two-step program compute both steps, carry nothing, call the census once and are admitted |
| **P1** | the program budget holds | every declared program is at most 200,000 machine steps and each count is recorded |
| **R1** | the reach refusal is source-grounded | the five declared why wordings each return `ok False`, `answer` and `error` beginning `no register source explains the question`, `named_refusal True`, `verdict refused`, plan frame `source-refusal`, and a message naming the 4 declared source tables, 184 rows, the four table names and each content word |
| **R2** | the frame moves no grounded answer | the two grounded why controls get no `source-refusal` plan; the answered control reads `79`; the reach probe reads 33 of 34 correct, 0 wrong, 1 refused canonical and paraphrased with 34 of 34 paraphrase stable; `nl-unknown` is read by the typed planner with plan `source-refusal` and faculty `""` on both sides; by reader canonical typed planner 23 correct, 0 wrong, 1 refused and the grammar key is gone; by frame `source-refusal` 1; plans named 24 canonical and 25 paraphrased; the grammar-alone probe reads 2 of 34, 1 wrong, 31 refused canonical (2 correct, 0 wrong, 32 refused paraphrased, 31 stable) |
| **R3** | the refusal names a declared cause | the refusal text contains `no register`, a word of `CAUSE_WORDS["no-register"]`, so the held-out `p-nl-unknown-*` cause stays matched |
| **E1** | exactness, records and holds | changed modules have 0 float sites and 0 float divisions; the focused tests pass; the manifest is synced and checks; `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check ran; no label, calibration gate G1-G3 or iron catch test (`55.84` against `55.845`, D-021) changed; `source_material/` bytes unchanged; no Lean verification is claimed |

No new GLM-BAT program was written or run before this declaration. No held
check is released or run: no corpus check, cache census, pinned take or
sign-off gate.

**What the run showed.** Marks T1-T4, C1, C2, R1-R3, P1 and E1 are met.
All seven declared rate-1/6 questions are admitted with one certificate step
computed at step 1 and no carried step; the values are the three probability
fractions `1968860626220703125/4738381338321616896`,
`135058510117950419/526486815369068544` and
`379393095956875/1156831381426176`, and the four confidence fractions
`59604644775390625/59721088187109376`, `2384185791015625/2426206139109376`,
`95367431640625/109509593829376` and `3814697265625/8213064011776`. The
programs cost 176,468, 176,423, 176,423, 151,719, 168,085, 176,287 and
180,324 machine steps; the largest is 180,324 and all seven sum to 1,205,729.
A lie at the last step is refused at step 1 in all seven. With the gate on
and off the seven answers are identical. The six controls at rate 1/7
(probability right, wrong and refused, and confidence at distances 0, 1 and
2) return no chain. Probability right and wrong at rate 1/6 in one program
compute both steps, carry nothing, call the census once and are admitted at
176,834 machine steps.

The source-grounded refusal holds for all five declared why wordings: each
returns `ok False`, `answer` and `error` beginning `refused: no register
source explains the question`, `named_refusal True`, `verdict refused`, plan
frame `source-refusal` with empty faculty, and the message names the 4
declared source tables (184 rows: element, molecule, fixed_point,
substance_point) and the question's content words. The two grounded why
controls get no `source-refusal` plan and `what is the atomic number of gold?`
still reads `79`. The refusal text contains `no register`, a word of
`CAUSE_WORDS["no-register"]`. The reach probe reads 33 of 34 correct, 0 wrong
and 1 refused canonical and paraphrased, with 34 of 34 stable; `nl-unknown`
is read by the typed planner with plan `source-refusal` and empty faculty on
both sides; by reader canonical is typed planner 23 correct, 0 wrong and 1
refused, nl composition 3 and frames 7, and the grammar key is gone; by frame
`source-refusal` is 1 on both sides; plans named are 24 canonical and 25
paraphrased; the plan split stays derive 14 / table 9 canonical and derive 14
/ table 10 paraphrased. The typed-plans cache is refreshed (digest
`e53e2bf8b826031fb09c9b6ba6668805fd83d04c1904f56dc3637acf1dbc2510`).

The changed modules `carried_read.py`, `typed_ladder.py` and
`semantic_plan.py` have 0 float sites and 0 float divisions. The focused
tests pass: `test_typed_rate_sixth.py` 5 passed in 194.65 s;
`test_source_refusal.py`, `test_semantic_plan.py`,
`test_derive_dashboard.py` and `test_typed_plan_search.py` 55 passed and 17
subtests passed in 111.80 s; `test_typed_confidence_three_fifths.py`,
`test_typed_certificates.py` and `test_typed_factorisations.py` 20 passed in
199.86 s; `test_typed_substrate.py` 5 passed in 168.38 s. The manifest is
synced and checks; `brief --check`, `dates`, `intake check` and
`git diff --check` pass.

**Not claimed.** Other rates (such as 1/7) and the prime bound above 10^9
stay unsaid for the substrate facts. The generated machine program is not
proved in Lean here. No held check ran (no corpus check, cache census, pinned
take or sign-off gate); no stored language or study measurement was retaken
(only the typed-plans cache is refreshed); no label, calibration gate G1-G3
or iron catch test (`55.84` against `55.845`, D-021) changed;
`source_material/` bytes are unchanged; no Lean verification is claimed.

*Correction 23 December 2026 (Phase 480 measured: the grammar-alone probe
reads 2 correct, 1 wrong and 31 refused canonical, and 2 correct, 0 wrong and
32 refused paraphrased, 31 stable; the pre-registration wrote 0 wrong and 31
refused for both sides; the probe is unchanged).*

*Last altered 23 December 2026 (Phase 480).*
