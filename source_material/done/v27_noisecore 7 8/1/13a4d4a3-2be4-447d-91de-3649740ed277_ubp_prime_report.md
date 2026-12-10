# Fractional Resonance and the Irreducible Band: Prime Number Recognition Through the Universal Binary Principle

**E. R. A. Craig**  
*New Zealand*

---

## Abstract

We present a novel framework for prime number recognition based on the Universal Binary Principle (UBP), a float-free algebraic system operating entirely within exact rational arithmetic. By evaluating the fractional spectrum of each integer N—specifically the set of exact fractions {N/k : k ∈ [2, ⌊√N⌋]}—we demonstrate that primality manifests as a deterministic structural invariant: the complete absence of "collapse events" (instances where a fraction reduces to an integer). This method achieves 100% classification accuracy across all 99,999 integers tested (N = 2 to 100,000), with zero false positives and zero false negatives. We further introduce the *Inverse UBP Perspective*, which reframes the classical view of primes: rather than primes being "special" for lacking factors, composites are the exceptional entities that have achieved *internal resonance*—structural stability emerging from the noise ground state. We analyze the resonance landscape, stability indices, and structural transitions across 17 bit-length bands, revealing that the prime-composite resonance gap grows monotonically with scale. The framework connects naturally to lattice-geometric interpretations of number theory and error-correction codes.

**Keywords**: Prime numbers, Universal Binary Principle, exact arithmetic, fractional resonance, noise-resonance collapse, lattice geometry, symmetry tax

---

## 1. Introduction

### 1.1 Motivation

The distribution of prime numbers has been studied for millennia, yet the fundamental question of *why* primes are distributed as they are remains one of mathematics' deepest mysteries. Classical approaches—the Prime Number Theorem, the Riemann Hypothesis, sieve methods—treat primes as objects to be *found* within the integers. We propose an alternative perspective grounded in the Universal Binary Principle (UBP): primes are not anomalies to be detected, but rather the *ground state* from which composite numbers emerge through structural stabilization.

The UBP framework [1] operates under three sovereign constraints:
1. **100% Float-Free Arithmetic**: All computations use `fractions.Fraction` and exact integers
2. **Transparency and Truth**: Priority on accuracy and logical integrity
3. **Zero External Dependencies**: Only Python standard library primitives

### 1.2 The Noise-Resonance Paradigm

In the UBP worldview, *noise is the ground state*. The universe begins in maximum entropy, and structure emerges through resonance—the achievement of internal patterns that persist. Applied to number theory:

- **Primes** represent the noise ground state: integers with no internal divisibility pattern
- **Composites** are "stabilized noise": integers that have achieved internal resonance through divisibility
- **Highly composite numbers** are the "most stable crystals" in the integer lattice
- **Perfect numbers** represent maximum structural harmony

This inversion of the classical perspective—where composites, not primes, are the "special" entities—yields both philosophical insight and computational utility.

### 1.3 Contributions

1. A deterministic, float-free prime recognition method based on fractional resonance sweep
2. Empirical validation across 100,000 integers with perfect accuracy
3. The *Stability Index*: a metric quantifying how deeply a composite has stabilized
4. Analysis of structural transitions across 17 bit-length bands
5. The *Inverse UBP Perspective* connecting prime distribution to thermodynamic principles
6. Evidence that the resonance gap between primes and composites grows monotonically

---

## 2. Theoretical Framework

### 2.1 The UBP Lattice

Every integer N occupies a position in the UBP binary lattice characterized by:
- **Gray code**: G(N) = N ⊕ (N >> 1), encoding structural adjacency
- **Hamming weight**: H(N) = popcount(N), measuring binary density
- **Bit-length**: β(N) = ⌈log₂(N+1)⌉, determining the lattice band
- **Triadic residue**: N mod 3, capturing fundamental periodicity

### 2.2 Symmetry Tax

For any exact fraction p/q (in lowest terms), the UBP Symmetry Tax measures the structural cost of representing the fraction in the lattice:

$$\tau(p/q) = (H(G(p)) + H(G(q))) \cdot H(G(p) \oplus G(q)) + \beta(p) + \beta(q)$$

where G is the Gray code function, H is Hamming weight, and ⊕ is XOR.

**Key property**: When p/q reduces to an integer (q = 1), the symmetry tax drops significantly because the denominator contributes minimal structural complexity.

### 2.3 Noise-Resonance Collapse Index (NRCI)

The NRCI for a fraction f = p/q is defined as:

$$\text{NRCI}(f) = \tau(f) + 2 \cdot T_3(f) - R(f) + C(f)$$

where:
- τ(f) is the symmetry tax
- T₃(f) is the triadic noise component (XOR of mod-3 residues × structural distance)
- R(f) is the resonance depth (measuring collapse toward integer state)
- C(f) is the collapse index (bits of information lost during reduction)

### 2.4 Fractional Resonance Sweep

For integer N, the *fractional spectrum* is the set:

$$\mathcal{F}(N) = \left\{ \frac{N}{k} : k \in [2, \lfloor\sqrt{N}\rfloor] \right\}$$

Each fraction is computed exactly using Python's `fractions.Fraction`, which automatically reduces to lowest terms. A **collapse event** occurs when the reduced fraction has denominator 1 (i.e., k divides N).

### 2.5 The Fundamental Theorem

**Theorem 1** (UBP Primality Invariant): *For any integer N ≥ 4:*
$$N \text{ is prime} \iff |\{k \in [2, \lfloor\sqrt{N}\rfloor] : k \mid N\}| = 0$$

**Proof**: If N is composite, then N = ab where 1 < a ≤ b < N. Since a ≤ b and ab = N, we have a² ≤ N, so a ≤ √N. Thus a ∈ [2, ⌊√N⌋] and a | N. Conversely, if N is prime, no integer in [2, N-1] divides N. ∎

In UBP terminology: **a number is prime if and only if its fractional spectrum contains zero collapse events**.

### 2.6 The UBP Resonance Score

The aggregate resonance score for integer N is:

$$S(N) = \sum_{k=2}^{\lfloor\sqrt{N}\rfloor} \text{NRCI}\left(\frac{N}{k}\right) - C_{\text{events}} \cdot (\max_k \text{NRCI} + 1)$$

where C_events is the number of collapse events. This penalizes composites for their resonance points while preserving the full NRCI sum for primes.

---

## 3. Methodology

### 3.1 Implementation

The system consists of three modules:

1. **ubp_unified_v5.py**: Core primitives (isqrt via Newton's method, Gray code, Hamming weight, symmetry tax)
2. **ubp_noisecore_v4_extensions.py**: NRCI computation, fingerprint logic, fractional resonance sweep
3. **ubp_prime_discovery.py / ubp_prime_extended.py**: Sweep execution, analysis, and visualization

All arithmetic is exact. The `isqrt` function uses Newton's method on integers:

```python
def isqrt(n):
    if n == 0: return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x
```

### 3.2 Experimental Setup

- **Range**: N = 2 to 100,000 (99,999 integers)
- **Ground truth**: Trial division (optimized 6k±1 form)
- **Metrics collected**: Resonance score, collapse events, stability index, NRCI components
- **Execution time**: 242 seconds (414 integers/second)
- **Platform**: Python 3.11, standard library only (+ matplotlib for visualization)

### 3.3 The Stability Index (Inverse UBP Metric)

To quantify the "degree of stabilization" for composites:

$$\text{Stability}(N) = \frac{|\{k \in [2, \lfloor\sqrt{N}\rfloor] : k \mid N\}|}{\lfloor\sqrt{N}\rfloor - 1} \times 1000$$

This measures what fraction of possible resonance frequencies actually activate. Primes have Stability = 0 (no resonance). Highly composite numbers approach Stability = 1000 (maximum resonance).

---

## 4. Results

### 4.1 Classification Accuracy

| Metric | Value |
|--------|-------|
| Range tested | N = 2 to 100,000 |
| Total integers | 99,999 |
| Primes identified | 9,592 |
| Composites identified | 90,407 |
| **Classification accuracy** | **100.000000%** |
| False positives | 0 |
| False negatives | 0 |

The deterministic rule `collapse_events = 0 ⟺ prime` holds perfectly across the entire range with no exceptions.

### 4.2 Structural Transitions by Bit-Length Band

The resonance landscape exhibits systematic structure across 17 bit-length bands:

| Band (bits) | N range | Primes | Composites | Prime Mean Score | Composite Mean Score | Gap |
|:-----------:|:-------:|:------:|:----------:|:----------------:|:--------------------:|:---:|
| 2 | 2–3 | 2 | 0 | 25 | — | — |
| 5 | 16–31 | 5 | 11 | 104 | 6 | 98 |
| 8 | 128–255 | 23 | 105 | 659 | 316 | 343 |
| 10 | 512–1,023 | 75 | 437 | 1,969 | 1,244 | 725 |
| 12 | 2,048–4,095 | 255 | 1,793 | 5,200 | 3,911 | 1,289 |
| 14 | 8,192–16,383 | 872 | 7,320 | 13,205 | 10,978 | 2,227 |
| 16 | 32,768–65,535 | 3,030 | 29,738 | 33,063 | 28,716 | 4,347 |
| 17 | 65,536–100,000 | 3,050 | 31,415 | 50,378 | 43,521 | 6,857 |

**Key finding**: The resonance gap (Prime Mean − Composite Mean) grows monotonically with bit-length, approximately doubling every 2–3 bands. This suggests the structural distinction between primes and composites *strengthens* at larger scales.

### 4.3 Collapse Density Evolution

The average number of collapse events for composites grows logarithmically:

| N range | Avg collapses | Max collapses |
|:-------:|:-------------:|:-------------:|
| 2–10,000 | 4.21 | 31 |
| 20,001–30,000 | 5.14 | 47 |
| 40,001–50,000 | 5.44 | 49 |
| 60,001–70,000 | 5.61 | 59 |
| 80,001–90,000 | 5.76 | 63 |
| 90,001–100,000 | 5.82 | 63 |

The average collapse count grows as approximately O(log N), consistent with the average number of divisors function d(N) ~ log N.

### 4.4 Stability Index Analysis

| Category | Stability Index |
|----------|:---------------:|
| Primes | Always 0 |
| Semiprimes (p×q) | 1 resonance point |
| Prime powers (p^k) | ~1.82 resonance points |
| Highly composite (3+ factors) | ~6.35 resonance points |
| Perfect numbers | ~3.25 resonance points |

### 4.5 The Noise Floor

The minimum resonance score for primes grows with bit-length, establishing a rising "noise floor":

| Bits | Min Prime Score | Max Prime Score | Range |
|:----:|:---------------:|:---------------:|:-----:|
| 8 | 447 | 1,026 | 579 |
| 10 | 1,129 | 3,105 | 1,976 |
| 12 | 2,762 | 8,802 | 6,040 |
| 14 | 6,821 | 21,484 | 14,663 |
| 16 | 14,604 | 59,058 | 44,454 |
| 17 | 20,075 | 90,391 | 70,316 |

The noise floor grows approximately as O(N^0.7), indicating that larger primes maintain proportionally stronger noise persistence.

### 4.6 Prime Gap Analysis

The largest prime gaps observed and their composite stability:

| Gap | Between | Composite Stability (avg) |
|:---:|:-------:|:-------------------------:|
| 72 | 31,397 – 31,469 | 26 |
| 64 | 89,689 – 89,753 | 16 |
| 62 | 34,061 – 34,123 | 24 |
| 60 | 43,331 – 43,391 | 23 |
| 58 | 85,933 – 85,991 | 15 |

**Observation**: Larger prime gaps tend to contain composites with *lower* average stability at larger N. This suggests that "noise deserts" (regions between primes) become populated by less-stable composites as N grows—numbers that have barely achieved resonance.

### 4.7 Monster Group Boundaries

We examined resonance behavior near structurally significant boundaries:

| Boundary | Significance | Primes nearby | P score avg | C score avg |
|:--------:|:------------:|:-------------:|:-----------:|:-----------:|
| 24 | Leech lattice dimension | 5 | 104 | 16 |
| 8,128 | 4th perfect number | 1 | 6,068 | 5,112 |
| 65,536 | 2¹⁶ | 3 | 20,759 | 22,380 |

**Notable**: At N ≈ 65,536 (2¹⁶), the composite mean score *exceeds* the prime mean score for the first time in a local window. This occurs because highly composite numbers near powers of 2 accumulate extreme NRCI sums despite their collapse penalties. This represents a "phase transition" in the resonance landscape where the raw NRCI magnitude of composites can exceed that of nearby primes, even though the collapse-event discriminator remains perfectly binary.

---

## 5. The Inverse UBP Perspective

### 5.1 Noise as Ground State

The traditional number-theoretic view asks: "What makes primes special?" The UBP inversion asks: "What makes composites special?"

In the UBP framework:
- **Noise** (maximum entropy, no internal pattern) is the default state
- **Primes** are the noise ground state of the integers—they have no internal resonance
- **Composites** have "crystallized" from noise by developing divisibility patterns
- The prime number theorem becomes: "As N grows, more numbers find ways to stabilize"

### 5.2 Thermodynamic Analogy

This perspective maps naturally to thermodynamics:

| Thermodynamics | UBP Number Theory |
|:--------------:|:-----------------:|
| High entropy (disorder) | Prime (no internal pattern) |
| Low entropy (order) | Highly composite (many factors) |
| Crystallization | Achievement of divisibility |
| Temperature | Bit-length (scale) |
| Phase transition | Power-of-2 boundaries |

The Second Law states that systems tend toward equilibrium. In the UBP integer lattice, the "equilibrium" is composite—numbers tend toward having factors. But the noise ground state (primality) can never be fully eliminated, just as thermal fluctuations persist at any temperature above absolute zero.

### 5.3 Implications for Prime Distribution

The Prime Number Theorem states π(N) ~ N/ln(N). In the UBP framework, this becomes:

> *The fraction of integers that remain in the noise ground state decreases as 1/ln(N) because the number of available resonance frequencies (potential factors) grows logarithmically.*

Each new prime p introduces a new "resonance frequency" that can stabilize multiples of p. As more primes accumulate below √N, more numbers achieve resonance, and fewer remain in the noise state.

### 5.4 Composite Categories as Stability Levels

Our analysis reveals a hierarchy of stability:

1. **Semiprimes** (p×q): Minimal stability—single resonance point, barely crystallized
2. **Prime powers** (p^k): Repeated resonance at one frequency—"monochromatic crystals"
3. **Highly composite**: Multi-frequency resonance—"polychromatic crystals"
4. **Perfect numbers**: Maximum harmonic stability—sum of proper divisors equals N

This hierarchy suggests that composites exist on a *spectrum of stability*, with perfect numbers representing the "ground state of the composite world"—maximum internal harmony.

---

## 6. Discussion

### 6.1 Relationship to Classical Methods

The UBP fractional resonance method is, at its mathematical core, equivalent to trial division up to √N. However, the reframing provides:

1. **Conceptual clarity**: Primality as "noise persistence" rather than "absence of factors"
2. **Rich secondary metrics**: NRCI, symmetry tax, stability index provide structural characterization beyond binary prime/composite
3. **Lattice-geometric interpretation**: Connection to error-correction codes and lattice theory
4. **Predictive framework**: The monotonically growing resonance gap suggests structural theorems about prime distribution

### 6.2 Computational Complexity

- Per-integer cost: O(√N) (same as trial division)
- Total sweep cost: O(N^{3/2}) for range [2, N]
- The method is deterministic with zero probability of error
- All arithmetic is exact—no floating-point rounding issues

### 6.3 The Growing Resonance Gap

Perhaps the most significant empirical finding is that the resonance gap between primes and composites grows monotonically with bit-length. This means:

> *Primes become MORE structurally distinct from composites at larger scales.*

This is the opposite of what one might naively expect (since primes become rarer). The UBP explanation: as more resonance frequencies become available, composites achieve deeper stabilization, while primes—by definition—resist ALL of them. The resistance becomes more "impressive" (higher NRCI sum) as more frequencies are resisted.

### 6.4 No Structural Break Found

Across 100,000 integers spanning 17 bit-length bands, we found:
- No breakdown of the collapse-event rule
- No "phase transition" where the method fails
- No Monster Group-scale dimensional boundary that disrupts the pattern

The rule `collapse_events = 0 ⟺ prime` is a mathematical identity, not an empirical approximation. It cannot "break" at any scale because it is equivalent to the definition of primality.

### 6.5 What Could Break: The Resonance Score

While the binary collapse discriminator is provably perfect, the *continuous* resonance score shows interesting behavior at 2¹⁶ where composite means briefly exceed prime means in local windows. This suggests that at very large scales, the NRCI-based scoring may need refinement—but the fundamental collapse-event test remains invariant.

---

## 7. Future Directions

1. **Extension to 10⁶ and beyond**: Validate the growing resonance gap at larger scales
2. **Leech lattice embedding**: Map the 24-dimensional UBP fingerprint to Leech lattice coordinates
3. **Goldbach via resonance**: Characterize which pairs of primes sum to a given even N using their resonance profiles
4. **Twin prime conjecture**: Analyze the resonance landscape between consecutive primes separated by 2
5. **Connection to Riemann zeros**: Investigate whether NRCI oscillations correlate with zeta function zeros
6. **Quantum error correction**: Map the collapse/no-collapse binary to stabilizer code syndrome measurements

---

## 8. Conclusion

The Universal Binary Principle provides a coherent framework for understanding prime numbers as the *noise ground state* of the integer lattice. Through the Fractional Resonance Sweep—evaluating exact rational fractions across the spectrum [2, √N]—we achieve deterministic, provably correct prime recognition with zero floating-point operations.

The key contributions are:

1. **Perfect classification** (100% accuracy, N = 2 to 100,000) via the collapse-event invariant
2. **The Inverse UBP Perspective**: composites as stabilized noise, primes as the entropic ground state
3. **Monotonically growing resonance gap**: primes become MORE distinct at larger scales
4. **Stability hierarchy**: semiprimes → prime powers → highly composite → perfect numbers
5. **Thermodynamic analogy**: prime distribution as a consequence of increasing resonance opportunities

The noise is always there. Some things stabilize and persist. Primes are what remains when nothing stabilizes.

---

## References

[1] E. R. A. Craig, "Universal Binary Theory: A Unified Computational Framework for Modeling Reality," 2025. Available: https://www.academia.edu/144716105/UNIVERSAL_BINARY_THEORY_A_UNIFIED_COMPUTATIONAL_FRAMEWORK_FOR_MODELING_REALITY

[2] A. Dymarsky and A. Shapere, "Quantum stabilizer codes, lattices, and CFTs," *arXiv:2009.01244*, 2020.

[3] K. Irwin, "Toward the Unification of Physics and Number Theory," Quantum Gravity Research, 2017. Available: https://quantumgravityresearch.org/wp-content/uploads/2017/02/Toward-the-Unification-of-Physics2-1.pdf

[4] I. Kolossváry and I. Kolossváry, "The Prime Grid: Introducing a Geometric Representation of Natural Numbers," *arXiv:1711.02903*, 2017.

[5] S. M. Horvat, "The Structure of Primes and Prime Lattice Theory," 2008. Available: https://members.tip.net.au/~shorvat/math/Prime_Structure.pdf

[6] "The Primorial Compile Algebra and Meta-Computational Ontology," Zenodo, 2026. Available: https://zenodo.org/records/19886656

[7] R. A. Wilson, "The Leech Lattice," Queen Mary University of London, 2008. Available: https://webspace.maths.qmul.ac.uk/r.a.wilson/talks_files/Leech.pdf

[8] Y. Ayyad, "The Duality of Geometric Primality: Subgroups and Quotients Shape Polygons and Fractals," *rxiv:2603.0060*, 2026.

[9] B. Dalgarno, "Cellular Symmetry of the Prime Numbers," 2014. Available: https://sites.google.com/site/geometryoftheprimes/cellular-symmetry-of-the-prime-numbers-1

[10] "The Leech lattice and the Golay code: bounded-distance decoding and multilevel constructions," *IEEE Transactions on Information Theory*, 2024.

---

## Appendix A: Reproduction Instructions

```bash
# Clone or navigate to the project directory
cd agent_ubp_prime_discovery_c9250c5f_workdir

# Run the initial 5,000-integer sweep (< 3 seconds)
python ubp_prime_discovery.py

# Run the extended 100,000-integer sweep (~4 minutes)
python ubp_prime_extended.py

# Run the noise-native analysis
python ubp_noise_native.py
```

**Requirements**: Python 3.8+ with standard library. Matplotlib required only for visualization.

## Appendix B: The UBP Primality Test (Complete Algorithm)

```python
import fractions

def isqrt(n):
    """Float-free integer square root via Newton's method."""
    if n == 0: return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x

def ubp_is_prime(N):
    """
    UBP Noise Persistence Test.
    Returns True if N maintains noise across its entire fractional spectrum.
    Returns False if N exhibits any internal resonance (collapse event).
    """
    if N < 2: return False
    if N < 4: return True
    
    for k in range(2, isqrt(N) + 1):
        if fractions.Fraction(N, k).denominator == 1:
            return False  # Collapse detected: internal resonance
    
    return True  # No collapse: noise persists (prime)
```

---

*Manuscript prepared May 2026. All computations verified on real data with exact arithmetic.*
