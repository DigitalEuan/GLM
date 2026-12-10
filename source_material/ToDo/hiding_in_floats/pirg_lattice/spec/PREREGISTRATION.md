# PREREGISTRATION (PIRG-X E5)
Written before the confirmatory battery run (see results/E5_gd_threshold.json).

## Event definitions
- TRUTH: with a=1, exact multiplier m = 1 - eta (eta given as exact decimal provenance).
  truth = diverge iff |m|>1; converge iff |m|<1; marginal iff |m|=1.
- f64 baseline verdict: computed by evaluating |1-f| in binary64 (single rounding of eta).
- PIRG-X verdict: exact predicate on the provenance pair; certificate mode via Stern-Brocot bracket at height N=2^16.

## Pre-registered predictions (falsifiers)
- P-A: f64 misclassifies every case whose delta = |eta-2| is below binary64 resolution.
  Falsified if f64 correct on any such case.
- P-B: PIRG-X returns 0 wrong certificates across the battery.
  Falsified by ANY single wrong certificate. Framework core claim dies with it.
- P-C: certificate mode returns a bracket that certifies the verdict whenever
  delta >= 1/boundary scale is resolvable at height N; returns razor-thin
  boundary-touching brackets (flagged honestly) otherwise.

## Seeds / battery design
delta <- {c*10^-j : j in 10..21, c in 1..9 (+/- side), all j<=15, c<=5 for j>15}, seed 0 shuffle, first 100.
Disjoint from any pilot probes (none used: E5 feeds exact values directly; no float touched except the f64 baseline).
