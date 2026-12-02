"""
EXPERIMENT 3 — Does the LIVE UBP substrate (real GolayCodeEngine +
LeechLatticeEngine, fetched fresh, no mocking, per the operating mandate)
respond DIFFERENTLY to bit patterns that carry real relational structure
than to true-random bit patterns?

This is the Focused Null Model Protocol from UBP_SKILL_2 section 5,
applied to the specific question of relational encoding:

  SET A - TRUE RANDOM: 5000 independently random 24-bit vectors.

  SET B - RELATIONALLY STRUCTURED: 5000 24-bit vectors built so that the
          bits carry an explicit pairwise relationship (a repeated
          12-bit block, i.e. bits[i] == bits[i+12] for all i - the
          simplest possible non-trivial relational constraint: "the
          second half restates a relationship with the first half").
          Only the first 12 bits are drawn randomly; the second 12 are
          FORCED by the relationship. This halves the true degrees of
          freedom (12 free bits instead of 24) while still occupying
          the full 24-bit register.

  SET C - RELATIONALLY STRUCTURED (XOR-CHAIN): 24-bit vectors generated
          by drawing 12 random "source" bits and building the other 12
          as pairwise XOR relationships between neighbouring source
          bits (a differential/Gray-style relational encoding), again
          12 true degrees of freedom inside a 24-bit register.

For every vector in every set we run it through the REAL pipeline:
  Golay snap_to_codeword -> Hamming weight of the snapped codeword
  -> Leech symmetry_tax -> NRCI = 10 / (10 + tax)
and classify into the lattice classes from UBP_SKILL_2 Section 2.

We report, per set: the empirical distribution over lattice classes,
mean NRCI, and the False-Positive rate for landing on the Octad class
(HW==8), exactly as required by the Null Model Protocol, so the three
sets can be compared on equal footing using the live system's own
numbers (not recalled or estimated values).
"""
import random
from fractions import Fraction as F
from ubp_unified_v5 import GolayCodeEngine, LeechLatticeEngine

random.seed(20260724)  # fixed seed reported for reproducibility

g = GolayCodeEngine()
l = LeechLatticeEngine(g)

N_TRIALS = 5000

def lattice_class(sw):
    if sw == 0:
        return "Identity"
    if sw == 8:
        return "Octad"
    if sw == 12:
        return "Dodecad"
    if sw == 16:
        return "Hexadecad"
    if sw == 24:
        return "Universe"
    return "Off-Lattice"

def run_vector(v24):
    snapped, meta = g.snap_to_codeword(v24)
    tax = l.symmetry_tax(snapped)
    nrci = F(10, 1) / (F(10, 1) + tax)
    sw = sum(snapped)
    return sw, float(nrci), lattice_class(sw)

def gen_random():
    return [random.randint(0, 1) for _ in range(24)]

def gen_repeated_block():
    half = [random.randint(0, 1) for _ in range(12)]
    return half + half  # bits[i] == bits[i+12], an explicit relationship

def gen_xor_chain():
    src = [random.randint(0, 1) for _ in range(12)]
    rel = [src[i] ^ src[(i + 1) % 12] for i in range(12)]
    return src + rel  # second half is a pairwise-XOR RELATIONSHIP of the first

def summarize(name, generator):
    from collections import Counter
    classes = Counter()
    nrcis = []
    for _ in range(N_TRIALS):
        v = generator()
        sw, nrci, cls = run_vector(v)
        classes[cls] += 1
        nrcis.append(nrci)
    mean_nrci = sum(nrcis) / len(nrcis)
    fp_octad = classes["Octad"] / N_TRIALS * 100
    print(f"\n--- SET {name} ({N_TRIALS} trials, LIVE engine) ---")
    for cls in ["Identity", "Octad", "Dodecad", "Hexadecad", "Universe", "Off-Lattice"]:
        if classes[cls]:
            print(f"    {cls:12s}: {classes[cls]:5d}  ({classes[cls]/N_TRIALS*100:5.2f}%)")
    print(f"    mean NRCI = {mean_nrci:.4f}")
    print(f"    Octad False-Positive rate = {fp_octad:.2f}%  -> "
          f"{'SURPRISING' if fp_octad < 5 else 'MARGINAL' if fp_octad < 20 else 'NOT SURPRISING'} "
          f"(per UBP_SKILL_2 thresholds)")
    return classes, mean_nrci, fp_octad

resA = summarize("A_TRUE_RANDOM (24 free bits)", gen_random)
resB = summarize("B_REPEATED_BLOCK (12 free bits, other 12 = copy relationship)", gen_repeated_block)
resC = summarize("C_XOR_CHAIN (12 free bits, other 12 = XOR relationship)", gen_xor_chain)

print("\n=== DIRECT COMPARISON ===")
print(f"  mean NRCI random={resA[1]:.4f}  repeated-block={resB[1]:.4f}  xor-chain={resC[1]:.4f}")
print(f"  Octad FP%  random={resA[2]:.2f}  repeated-block={resB[2]:.2f}  xor-chain={resC[2]:.2f}")
