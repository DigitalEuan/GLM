# Phantom-hunt certificate-reproduction sequence -- gate report

Second sortie, run per the study's consolidation protocol (sec7-attacks, 'reproduce one published certificate' aside).

| gate | scope | verdict |
|---|---|---|
| 0 | exact-engine self-tests (rational Laguerre algebra, Sturm) | PASS |
| A | symbolic Fourier duality, basis element by basis element | PASS |
| B | certificate reproduction: structured LP + exact reconstruction + exact Sturm | PASS |
| C | per-lattice Poisson verification at 40 digits + E8 shells | PASS |
| D | certifier self-tests: even-multiplicity admission | PASS |
| E | the d=23 protocol gate | UNLOCKED+SMOKED |

## Comparison against the published Cohn-Elkies LP values

Centre density, min-distance-2 normalisation. 'Certified' means: exact rational certificate, every sign condition verified by Sturm sequences over Q, double contacts exactly of multiplicity 2, bound value an exact rational square root.

See `comparison_table.csv` and `certs/*.json` for the machine-readable certificates.

## Notes

- The cancellation ray (first sortie, wall ii): the unstructured grid LP is unbounded -- exhibited in `logs/gateB_reproduction.log` -- so the structured prescribed-root family with margins above the rationalisation fuzz is not cosmetic but load-bearing.
- Parity law: with the double-contact structure at the packing radius and V >= 0 everywhere, the degree m must be odd (lc(V) = (-1)^{m+1} lc(G)).
- The certified frontier sits above the published values at the certified degrees (m <= 17): matching the published 6-digit LP values is a degree-and-budget question (the W2/SDPA-GMP rung), not a correctness question -- every bound printed here is exactly certified and never below an achieved density (tripwire enforced).
