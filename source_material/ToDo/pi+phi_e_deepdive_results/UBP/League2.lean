import UBP.Vendor.Decoder
import UBP.Vendor.Leech
import UBP.Vendor.ObserverY

set_option autoImplicit false

/-!
# League 2 — the kissing-sphere perturbation experiment

The League-2 report studies what happens when the "Class C vacuum" word
`[1]²⁴` (all twenty-four coordinates active) is perturbed by flipping `k` bits
and re-decoding with the Golay syndrome decoder.  Its numerical findings are

* `[1]²⁴` is a Golay codeword (weight 24);
* for `k ≤ 3` the decoder always returns `[1]²⁴` — "crossing rate 0/24";
* the first departures from Class C happen at `k = 4`, into weight-16 words;
* Class B (weight-8, "matter") states first become reachable at `k = 12`;
* the NRCI spectrum puts Class C below the `0.5` coherence horizon
  (`0.4913…`) and Class B above it (`0.6204…`).

All of these are made exact here.  The first four are theorems about the
vendored Golay code and complete decoder (`UBP/Vendor/Golay.lean`,
`UBP/Vendor/Decoder.lean`); the `k ≤ 3` and `k = 12` statements are proved for
*every* error pattern of that weight, not sampled, so they are stronger than the
report's Monte-Carlo tables.  The NRCI statements are re-exported from
`UBP/Vendor/ObserverY.lean`.

Two corrections to the report are recorded:

* the report describes `k = 4` as the "first departure" and simultaneously
  claims a correction radius of 3.  Both are right, but not for every weight-4
  pattern: a weight-4 error that happens to be the coset leader of its syndrome
  is still corrected back to `[1]²⁴` (`weight_four_can_still_be_corrected`).
  Departure at `k = 4` is a statement about *some* weight-4 patterns
  (`weight_four_can_escape`), never about all of them.
* the physical reading "vacuum fluctuations cannot produce matter" is an
  interpretation of `matter_requires_twelve_bits`, not a consequence of it.
-/

namespace UBP.League2

open LatticeShortcut

set_option maxRecDepth 10000

/-- The Class-C vacuum word `[1]²⁴`, all twenty-four coordinates active. -/
def allOnes : ℕ := 2 ^ 24 - 1

theorem allOnes_lt : allOnes < 2 ^ 24 := by norm_num [allOnes]

/-- `[1]²⁴` has Hamming weight 24. -/
theorem pop_allOnes : pop allOnes = 24 := by decide

/-- **The all-ones word is a Golay codeword.**  This is the report's "critical
finding"; it is what makes the vacuum class protected at all. -/
theorem allOnes_isGolay : IsGolay allOnes := golay_allOnes

/-! ### Hamming-weight toolkit -/

/-- Regrouping XORs: `a ^^^ d = b ^^^ ((a ^^^ b) ^^^ d)`. -/
theorem xor_shuffle (a b d : ℕ) : a ^^^ d = b ^^^ ((a ^^^ b) ^^^ d) := by
  apply Nat.eq_of_testBit_eq
  intro i
  simp only [Nat.testBit_xor]
  cases a.testBit i <;> cases b.testBit i <;> cases d.testBit i <;> simp

/-- The triangle inequality for Hamming distance, in XOR form. -/
theorem pop_xor_le (a b : ℕ) : pop (a ^^^ b) ≤ pop a + pop b := by
  have h := pop_xor_add a b
  omega

/-- Masking a 24-bit word with `[1]²⁴` does nothing. -/
theorem allOnes_and {c : ℕ} (h : c < 2 ^ 24) : allOnes &&& c = c := by
  rw [allOnes, Nat.land_comm]
  have hc := Nat.and_two_pow_sub_one_eq_mod c 24
  rw [Nat.mod_eq_of_lt h] at hc
  simpa using hc

/-- Flipping a 24-bit word against `[1]²⁴` complements its weight. -/
theorem pop_allOnes_xor {c : ℕ} (h : c < 2 ^ 24) : pop (allOnes ^^^ c) = 24 - pop c := by
  have hadd := pop_xor_add allOnes c
  rw [allOnes_and h, pop_allOnes] at hadd
  omega

/-! ### `k ≤ 3`: the vacuum is stable -/

/-- **Unique decoding inside the correction radius.**  If a codeword is
corrupted by an error pattern of weight at most `3`, the complete decoder
returns the original codeword.  (The Golay code has minimum distance `8`, so
`3 + 4 < 8` forces the decoded word to coincide with the original.) -/
theorem decode_of_pop_le_three {c e : ℕ} (hc : IsGolay c) (he : pop e ≤ 3)
    (hlt : c ^^^ e < 2 ^ 24) : decode (c ^^^ e) = c := by
  set v := c ^^^ e with hv
  have hd : IsGolay (decode v) := decode_isGolay hlt
  have hcd : IsGolay (c ^^^ decode v) := golay_xor_closed hc hd
  have hsplit : c ^^^ decode v = e ^^^ (v ^^^ decode v) := by
    rw [hv]; exact xor_shuffle c e (decode (c ^^^ e))
  have hbound : pop (c ^^^ decode v) ≤ 7 := by
    have h1 := pop_xor_le e (v ^^^ decode v)
    have h2 := decode_dist_le_four v hlt
    rw [hsplit]
    omega
  have hzero : pop (c ^^^ decode v) = 0 := by
    rcases golay_weight_mem hcd with h | h | h | h | h <;> omega
  have hltc : c ^^^ decode v < 2 ^ 24 :=
    Nat.xor_lt_two_pow (golay_lt hc) (golay_lt hd)
  have := (pop_eq_zero_iff _ hltc).1 hzero
  exact (Nat.xor_eq_zero_iff.1 this).symm

/-- **Class C is stable under any perturbation of at most three bits.**  For
every error pattern `e` of weight `≤ 3`, the decoder sends the perturbed word
back to `[1]²⁴`: the report's "crossing rate 0.0 %", proved for all patterns
rather than sampled. -/
theorem classC_stable {e : ℕ} (he : pop e ≤ 3) (hlt : e < 2 ^ 24) :
    decode (allOnes ^^^ e) = allOnes :=
  decode_of_pop_le_three allOnes_isGolay he (Nat.xor_lt_two_pow allOnes_lt hlt)

/-- Specialisation to single-bit flips: all 24 of them are corrected. -/
theorem classC_stable_one_bit {i : ℕ} (hi : i < 24) :
    decode (allOnes ^^^ 2 ^ i) = allOnes := by
  refine classC_stable ?_ (Nat.pow_lt_pow_right (by norm_num) hi)
  have : pop (2 ^ i) = 1 := by
    interval_cases i <;> decide
  omega

/-! ### `k = 4`: the first departures, and what the report gets slightly wrong -/

/-- **Some weight-4 perturbations do escape.**  Flipping the four bits of the
pattern `30 = 0b11110` sends `[1]²⁴` to a weight-16 codeword, exactly the
"transitional HW = 16" behaviour tabulated at `k = 4`. -/
theorem weight_four_can_escape :
    pop 30 = 4 ∧ decode (allOnes ^^^ 30) ≠ allOnes ∧ pop (decode (allOnes ^^^ 30)) = 16 := by
  refine ⟨by decide, ?_, by decide +kernel⟩
  decide +kernel

/-- **But not all of them.**  The weight-4 pattern `15 = 0b1111` is the coset
leader of its own syndrome, so it is corrected back to `[1]²⁴`.  "Departure at
`k = 4`" is therefore a statement about some weight-4 patterns only; the report
states it as if it held for all. -/
theorem weight_four_can_still_be_corrected :
    pop 15 = 4 ∧ decode (allOnes ^^^ 15) = allOnes := by
  refine ⟨by decide, ?_⟩
  decide +kernel

/-! ### `k = 12`: the matter threshold -/

/-- **Matter needs twelve bits.**  If perturbing `[1]²⁴` by an error pattern `e`
decodes to a Class-B (weight-8) codeword, then `e` flipped at least 12 bits.
The reason is geometric: every weight-8 codeword is at Hamming distance
`24 − 8 = 16` from `[1]²⁴`, while the decoder moves a word by at most `4`.  This
is the exact form of the report's `k = 12` threshold. -/
theorem matter_requires_twelve_bits {e : ℕ} (hlt : e < 2 ^ 24)
    (hB : pop (decode (allOnes ^^^ e)) = 8) : 12 ≤ pop e := by
  set v := allOnes ^^^ e with hv
  have hvlt : v < 2 ^ 24 := Nat.xor_lt_two_pow allOnes_lt hlt
  have hdlt : decode v < 2 ^ 24 := decode_lt hvlt
  have h16 : pop (allOnes ^^^ decode v) = 16 := by
    rw [pop_allOnes_xor hdlt, hB]
  have hsplit : allOnes ^^^ decode v = e ^^^ (v ^^^ decode v) := by
    rw [hv]; exact xor_shuffle allOnes e (decode (allOnes ^^^ e))
  have h1 := pop_xor_le e (v ^^^ decode v)
  have h2 := decode_dist_le_four v hvlt
  rw [hsplit] at h16
  omega

/-- Twelve bits really is attainable: the weight-12 pattern below drives
`[1]²⁴` onto a Class-B octad codeword.  Together with
`matter_requires_twelve_bits` this pins the threshold exactly at `k = 12`. -/
theorem matter_threshold_is_attained :
    pop 28414 = 12 ∧ pop (decode (allOnes ^^^ 28414)) = 8 := by
  refine ⟨by decide, ?_⟩
  decide +kernel

/-! ### The NRCI spectrum and the coherence horizon

On the Leech layer every minimal vector has the same norm, so its tax is
`HW·Y + 4` and its NRCI is `10/(10 + HW·Y + 4)`.  The report's two headline
values are the Class-C and Class-B coherences; the horizon claim is that they
straddle `0.5`. -/

open ObserverY

/-- Class C (`HW = 24`) sits below the coherence horizon: `NRCI = 0.4913…`. -/
theorem classC_nrci_lt_half : coh (UBPLightspeed.minimalVectorTax 24) < 1 / 2 := by
  have h := minimalVector_classC_nrci
  norm_num at h ⊢
  linarith [h.2]

/-- Class B (`HW = 8`, the octad class) sits above it: `NRCI = 0.6204…`. -/
theorem classB_nrci_bounds :
    0.6204 < coh (UBPLightspeed.minimalVectorTax 8) ∧
      coh (UBPLightspeed.minimalVectorTax 8) < 0.6205 := by
  obtain ⟨h1, h2⟩ := Y_bounds
  have hval : UBPLightspeed.minimalVectorTax 8 = 8 * Y + 4 := by
    rw [minimalVectorTax_eq]; norm_num
  have hpos : (0 : ℝ) < 10 + UBPLightspeed.minimalVectorTax 8 := by rw [hval]; nlinarith
  rw [coh]
  constructor
  · rw [lt_div_iff₀ hpos, hval]; nlinarith
  · rw [div_lt_iff₀ hpos, hval]; nlinarith

/-- **The coherence horizon separates vacuum from matter**: Class C is below
`0.5` and Class B is above it. -/
theorem coherence_horizon_separates :
    coh (UBPLightspeed.minimalVectorTax 24) < 1 / 2 ∧
      1 / 2 < coh (UBPLightspeed.minimalVectorTax 8) := by
  refine ⟨classC_nrci_lt_half, ?_⟩
  have h := classB_nrci_bounds.1
  norm_num at h ⊢
  linarith

end UBP.League2
