import UBP.Enclosure
import UBP.Seeds
import UBP.Alpha
import UBP.Masses
import UBP.OpenQuestions
import UBP.League2
import UBP.Cosmology
import UBP.Monodromy
import UBP.Redundancy
import UBP.Structural
import UBP.SeedClasses
import UBP.OpenClaims
import UBP.Bridge

set_option autoImplicit false

/-!
# Aggregate module and axiom audit

Importing `UBP.All` pulls in the whole verified development.  The `#print axioms`
lines below are the audit: every headline result depends only on Lean's three
standard axioms (`propext`, `Classical.choice`, `Quot.sound`).  No `axiom`
declaration is introduced anywhere in this project and no result is `sorry`-ed.
-/

-- Seeds and substrate
#print axioms UBP.monad_floor
#print axioms UBP.leak_thirteen
#print axioms UBP.monad_div_thirteen
#print axioms UBP.Y_enc

-- League 1
#print axioms UBP.alphaBaseline_relErr
#print axioms UBP.alphaR1_relErr
#print axioms UBP.alphaR2_relErr
#print axioms UBP.alphaR3_relErr
#print axioms UBP.r1_second_term_linear
#print axioms UBP.report_factored_form_is_wrong

-- Mass ratios
#print axioms UBP.muonPred_relErr
#print axioms UBP.muonPredR1_relErr
#print axioms UBP.muonPredR2_relErr
#print axioms UBP.protonPred_relErr
#print axioms UBP.tauPred_relErr
#print axioms UBP.tau_eq_muon_scaled

-- League 1 open questions
#print axioms UBP.rank2_c3_enc
#print axioms UBP.alpha_correction_does_not_port
#print axioms UBP.e_substitution_much_worse
#print axioms UBP.wobblePlusTwo_substitution_worse
#print axioms UBP.alphaR3_coefficient_optimal

-- League 2
#print axioms UBP.League2.allOnes_isGolay
#print axioms UBP.League2.classC_stable
#print axioms UBP.League2.matter_requires_twelve_bits
#print axioms UBP.League2.matter_threshold_is_attained
#print axioms UBP.League2.weight_four_can_escape
#print axioms UBP.League2.coherence_horizon_separates

-- League 3 and 4
#print axioms UBP.rhoLambda_scaled_enc
#print axioms UBP.rhoLambda_error_exceeds_quoted
#print axioms UBP.monodromy_eq_two_I_monad
#print axioms UBP.abs_monodromy
#print axioms UBP.winding_one

-- Redundancy table
#print axioms UBP.hull_unchanged_when_pi_replaced_by_three
#print axioms UBP.sub3phie_muon_relErr
#print axioms UBP.subPi1e_muon_relErr
#print axioms UBP.subPiPhi2_muon_relErr
#print axioms UBP.subRational_muon_relErr

-- Seed classes
#print axioms UBP.exp_one_irrational
#print axioms UBP.seeds_irrational
#print axioms UBP.phi_isAlgebraic
#print axioms UBP.phi_not_ratFunc_of_transcendental
#print axioms UBP.transcendental_not_ratFunc_of_algebraic
#print axioms UBP.Y_irrational

-- Structural arithmetic
#print axioms UBP.moonshine_difference
#print axioms UBP.kissing_not_square
