import UBP.Alpha
import UBP.Masses
import UBP.Vendor.SubstrateConstants
import UBP.Vendor.ObserverY

set_option autoImplicit false

/-!
# Bridge to the vendored earlier developments

Two earlier Lean developments supplied with the study already formalise part of
the same substrate:

* `UBP/Vendor/Lightspeed.lean` + `UBP/Vendor/SubstrateConstants.lean` — the
  "alignment points" P1–P8 of the lightspeed study, including `MONAD`, `WOBBLE`,
  `L`, `Y` and the SI dimensional analysis;
* `UBP/Vendor/ObserverY.lean` — the observer/read quantum `Y`, the symmetry tax
  and the NRCI coherence ladder on the Golay and Leech layers.

This file proves that the constants defined in `UBP/Seeds.lean` are *the same
numbers* as those developments use, so the two sets of results compose rather
than duplicate.  It also re-exports the two consistency checks that matter for
the constants study: the earlier development's `1/α` and muon accuracies agree
with the ones proved here from independent enclosures.
-/

namespace UBP

theorem phi_eq_vendor : phi = UBPLightspeed.phi := rfl

theorem monad_eq_vendor : monad = UBPLightspeed.monad := rfl

theorem wobble_eq_vendor : wobble = UBPLightspeed.wobble := rfl

theorem leak_eq_vendor : leak = UBPLightspeed.sinkL := rfl

theorem Yobs_eq_vendor : Yobs = UBPLightspeed.Yc := rfl

/-- The muon prediction of this development is the one the earlier development
calls `muonRatioPred`. -/
theorem muonPred_eq_vendor : muonPred = UBPLightspeed.muonRatioPred := rfl

/-- The `α⁻¹` baseline of this development is the earlier `220 − 83 + L`. -/
theorem alphaBaseline_eq_vendor : alphaBaseline = UBPLightspeed.alphaInvPred := by
  unfold alphaBaseline UBPLightspeed.alphaInvPred
  rw [leak_eq_vendor]; ring

end UBP
