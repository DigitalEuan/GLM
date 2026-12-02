# `DesignSpec_v1.pdf`, §4 "Operational symmetry": corrected text

Source: `source_material/design-track/DesignSpec_v1.pdf`, section 4. The PDF itself is left
unchanged. This file holds the replacement text.

## The error

Section 4 gives the order of the Mathieu group \(M_{24}\) as **311,351,040**. The correct order
is

\[
|M_{24}| = 244{,}823{,}040 = 2^{10}\cdot 3^{3}\cdot 5\cdot 7\cdot 11\cdot 23 .
\]

\(M_{24}\) is the full automorphism group of the extended binary Golay code \(G_{24}\); this
order is the standard value (ATLAS of Finite Groups; Conway & Sloane, *Sphere Packings,
Lattices and Groups*). Your own design track already uses and certifies the correct value:

* `void_complex.py` builds the group by Schreier–Sims with target `M24_TARGET = 244823040`
  (VP-GAMMA);
* `census/census_base.py` reports `VP-D3 : certified permutation group: exact order =
  244823040` (reproduction log `census/reproduction/census_base_console_2026-10-12.txt`);
* `PROVENANCE-LEDGER.md` records the erratum.

No other claim in the spec depends on this number.

## Corrected text (drop-in replacement for §4)

Only the parenthesis about \(M_{24}\) changes; everything else is your original wording.

> **4 Operational symmetry**
>
> A transformation is operational only with a declared domain and executable preservation
> tests. We operationalize the cyclic shift ρ (rotate the 23 cyclic coordinates, fix the
> parity bit), a generator of C23 < Aut(G24): (i) ρ(G24) = G24 over all 4096 codewords;
> (ii) ρ²³ = id and ρ ∘ ρ⁻¹ = id over all codewords (identity, order, inverse laws);
> (iii) decoding equivariance D(ρ y) = ρ D(y) over the full 12,951-word workload; (iv) ρ
> permutes the 1771 sextets — the ambiguity partition is symmetry-invariant. Scope: one
> generator subgroup; the full group M24 = Aut(G24) (order 244,823,040 = 2¹⁰·3³·5·7·11·23,
> a literature value, not machine-checked here) is future work. Semantic boundary: code
> automorphisms preserve geometry (the code, the metric, the ambiguity partition); they are
> not meaning-preserving maps, and no semantic equivalence is claimed at this stage. The
> mapping from language to constraints (the GLM application) requires such a map explicitly
> and is deferred until the primary task is settled.

### Line-level diff

```
- Scope: one generator subgroup; the full group M24 (order 311,351,040, a literature value, not machine-
- checked here) is future work.
+ Scope: one generator subgroup; the full group M24 = Aut(G24) (order 244,823,040 = 2¹⁰·3³·5·7·11·23,
+ a literature value, not machine-checked here) is future work.
```

### Optional variants

* If the spec may refer to the later design-track work, the parenthesis can read: "(order
  244,823,040 = 2¹⁰·3³·5·7·11·23; certified by Schreier–Sims in the void-complex track,
  VP-GAMMA)". In that case "is future work" should become "is treated in the void-complex
  protocol".
* Claim (i) is now also machine-checked in Lean, so you may append to item (i): "(also
  proved in Lean: `GLM.golayRho_mem`, `GLM.golayRho_image`)".

## The same error elsewhere in your material

The erratum header of the void-complex protocol is correct, but the old number survives in
the body, in the description of map test **M2**:

| File | Line | Current text | Should read |
|---|---|---|---|
| `Void-Complex_Protocol_v1.1.md` | 91 | "…is part of this protocol; \|M₂₄\| = 311,351,040 as a literature anchor)" | "…is part of this protocol; \|M₂₄\| = 244,823,040 as a literature anchor)" |
| `census23/Void-Complex_Protocol_v1.2.md` | 95 | same | same correction |

**Applied (phase 4):** both lines now read "…|M₂₄| = 244,823,040 as a literature anchor;
corrected from v1's 311,351,040 per the erratum above)". See `REORGANISATION-LOG.md` §4.

## Status of the four §4 claims

| Claim | Status |
|---|---|
| (i) ρ(G24) = G24 | **[Lean]** `golayRho_mem` (ρ maps every codeword to a codeword) and `golayRho_image` (ρ is a bijection of the 4096 codewords), in `RequestProject/GLM/GolaySymmetry.lean`. There, ρ moves position \(j-1 \bmod 23\) to position \(j\) for \(j<23\) and fixes position 23; the opposite rotation is \(\rho^{22}\) |
| (ii) order and inverse laws | as stated in the spec (instrumented test); not formalised here |
| (iii) decoding equivariance | as stated in the spec (instrumented test); not formalised here |
| (iv) ρ permutes the sextets | as stated in the spec. It follows from (i) together with weight preservation (`golayRho_wt`), but that deduction is not formalised here |
