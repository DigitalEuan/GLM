# Sortie 5 — the six-contact pinned construction, degrees 25–40

## Verdict
The rung did not certify at sandbox budget, and the sortie explains exactly why —
and what the published construction actually is.

## What was deciphered (from the primary source, read verbatim)
1. Table 3's "using m = 6" counts forced double ZEROS; the polynomial degree is 4m+2 = 26.
2. The construction lives at the self-dual width beta = 1 (the 2*pi*r^2 / 2*pi*z_i^2
   columns are literal polynomial-variable values; the contact radius is 1.9716 < 2,
   which the bound tolerates — for T_p <= 8*pi*beta the bound is r-independent).
   The sortie-3/4 anchor beta = 24.41314/(8*pi) was our own misreading.
3. The six z-values are the first six shell positions of the dual lattice Lambda_23*;
   a seventh double zero (the isodual r-contact) is forced on the dual side as well.
   The certificate is a LINEAR SOLVE in the Fourier-self-dual even sector
   (only even Laguerre indices), Sturm-verified afterwards.

## Feasibility atlas (at the printed 2-dp contact values)
- kappa=2 (structural primal double root), 6–7 contacts: infeasible, m = 25–35 —
  the forced primal double root EXCLUDES the published polynomial.
- kappa=0 (free primal), first FOUR shells: pass-one feasible, m >= 25.
- fifth shell: infeasible at every degree tried (31–39); not locally recoverable (±2.6%).
- isodual r-zero at the rounded position: kills every combination it joins.
- even-sector ray at m = 33 (nk=1): exists, fails sign conditions — the 2-dp values
  break the published construction's vanishing-determinant degeneracy.

## The measured wall
Cutting-plane loops at degrees 21+ do not converge at sandbox budget in any family
flown (k2 four-shell 17–25; k0 25–31; k1 with LP-touches pinned at 29): exact
candidates oscillate between 1 and 14 primal-side violations with the cut set
saturated (260+ points). The LP optima are degenerate; the emergent contact set must
be PRESCRIBED at full precision, not discovered cut by cut. Even-degree control
m=28 failed in 3 s (parity law). 13 ledger rows banked, zero tripwire violations.

## Engine delivered (validated)
- ph_s5.py: Bareiss fraction-free affine basis + exact active-set vertex over Q;
  fast exact condition rows (kappa 0/1/2); tie audit; pair-bracketed cuts; LP retry
  ladder; row-magnitude margins for k0/k1 (kappa=2 keeps the certified lineage).
- sortie5_sixcontact.py: driver (anchor/scout/emerge/seven/sevenE/shells/parity
  phases, idempotent ledger, tripwire).
- Selftest PASS: fast-rows == original exactly; Bareiss == Fraction elimination;
  end-to-end re-certification of a sortie-4 row; m=13 w3 record 1431.935029
  reproduced to all printed digits in <1 s.
- ph_core.to_laguerre hardened (exact-arithmetic-neutral zero-padding fix).

## Next named computation
Restore the contact degeneracy: float-optimise the seven contact positions until the
even-sector system's determinant vanishes (precisely the pre-rationalisation
optimisation the published construction performed), rationalise, and hand to the
unchanged exact Sturm arbiter. Or the SOS/SDP pass at degrees 25–40.
